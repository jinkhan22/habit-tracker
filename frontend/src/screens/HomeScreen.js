import React, { useEffect, useState } from 'react';
import {
  View,
  StyleSheet,
  FlatList,
  RefreshControl,
  TouchableOpacity,
} from 'react-native';
import { Text, FAB, Snackbar, ActivityIndicator } from 'react-native-paper';
import { useSelector, useDispatch } from 'react-redux';
import { format } from 'date-fns';
import { habitService } from '../services/habitService';
import { trackingService } from '../services/trackingService';
import { setHabits, setLoading, setError } from '../redux/slices/habitsSlice';
import { setTodayCompletions, addCompletion, removeCompletion } from '../redux/slices/completionsSlice';
import HabitItem from '../components/HabitItem';
import StatsCard from '../components/StatsCard';
import { HabitItemSkeleton, StatsCardSkeleton } from '../components/LoadingSkeleton';
import { haptics } from '../utils/animations';
import { COLORS } from '../constants/config';

export default function HomeScreen({ navigation }) {
  const dispatch = useDispatch();
  const { habits, loading, error } = useSelector((state) => state.habits);
  const { todayCompletions } = useSelector((state) => state.completions);
  const [refreshing, setRefreshing] = useState(false);
  const [snackbarVisible, setSnackbarVisible] = useState(false);
  const [snackbarMessage, setSnackbarMessage] = useState('');

  useEffect(() => {
    loadHabits();
  }, []);

  const loadHabits = async () => {
    try {
      dispatch(setLoading(true));
      const data = await habitService.getHabits({ archived: false });
      dispatch(setHabits(data));
      
      // Load today's completions
      const today = format(new Date(), 'yyyy-MM-dd');
      const completionsMap = {};
      
      for (const habit of data) {
        try {
          const history = await trackingService.getHistory(habit.id, 1);
          if (history.length > 0 && history[0].completed_at === today) {
            completionsMap[habit.id] = history[0];
          }
        } catch (err) {
          // Habit not completed today
        }
      }
      
      dispatch(setTodayCompletions(completionsMap));
    } catch (err) {
      dispatch(setError(err.message));
      showSnackbar('Failed to load habits');
    }
  };

  const onRefresh = async () => {
    setRefreshing(true);
    await loadHabits();
    setRefreshing(false);
  };

  const handleToggleComplete = async (habit) => {
    const isCompleted = !!todayCompletions[habit.id];

    // Haptic feedback
    haptics.light();

    try {
      if (isCompleted) {
        // Undo completion
        await trackingService.undoComplete(habit.id);
        dispatch(removeCompletion(habit.id));
        showSnackbar('Completion removed');
      } else {
        // Mark complete
        const completion = await trackingService.markComplete(habit.id);
        dispatch(addCompletion({ habitId: habit.id, completion }));
        
        // Success haptic
        haptics.success();
        showSnackbar('Great job! Keep it up! 🎉');
      }
    } catch (err) {
      // Error haptic
      haptics.error();
      showSnackbar('Failed to update habit');
    }
  };

  const showSnackbar = (message) => {
    setSnackbarMessage(message);
    setSnackbarVisible(true);
  };

  const activeHabits = habits.filter(h => !h.is_archived);
  const completedToday = Object.keys(todayCompletions).length;
  const completionRate = activeHabits.length > 0 
    ? Math.round((completedToday / activeHabits.length) * 100) 
    : 0;

  const renderHeader = () => (
    <View style={styles.header}>
      <View style={styles.headerTop}>
        <View>
          <Text style={styles.greeting}>Hello! 👋</Text>
          <Text style={styles.date}>{format(new Date(), 'EEEE, MMMM d')}</Text>
        </View>
      </View>

      <View style={styles.statsContainer}>
        <StatsCard
          title="Completed"
          value={`${completedToday}/${activeHabits.length}`}
          color={COLORS.success}
        />
        <StatsCard
          title="Rate"
          value={`${completionRate}%`}
          color={COLORS.primary}
        />
      </View>

      <Text style={styles.sectionTitle}>Today's Habits</Text>
    </View>
  );

  const renderEmpty = () => (
    <View style={styles.emptyContainer}>
      <Text style={styles.emptyText}>No habits yet</Text>
      <Text style={styles.emptySubtext}>
        Tap the + button to create your first habit
      </Text>
    </View>
  );

  if (loading && habits.length === 0) {
    return (
      <View style={styles.container}>
        <View style={styles.header}>
          <View>
            <Text style={styles.greeting}>Hello! 👋</Text>
            <Text style={styles.date}>{format(new Date(), 'EEEE, MMMM d')}</Text>
          </View>
        </View>
        <View style={styles.statsContainer}>
          <StatsCardSkeleton />
          <StatsCardSkeleton />
        </View>
        <Text style={styles.sectionTitle}>Today's Habits</Text>
        <HabitItemSkeleton />
        <HabitItemSkeleton />
        <HabitItemSkeleton />
      </View>
    );
  }

  return (
    <View style={styles.container}>
      <FlatList
        data={activeHabits}
        keyExtractor={(item) => item.id}
        renderItem={({ item }) => (
          <HabitItem
            habit={item}
            isCompleted={!!todayCompletions[item.id]}
            onToggleComplete={() => handleToggleComplete(item)}
            onPress={() => navigation.navigate('HabitDetail', { habitId: item.id })}
          />
        )}
        ListHeaderComponent={renderHeader}
        ListEmptyComponent={renderEmpty}
        refreshControl={
          <RefreshControl refreshing={refreshing} onRefresh={onRefresh} />
        }
        contentContainerStyle={styles.listContent}
      />

      <FAB
        icon="plus"
        style={styles.fab}
        onPress={() => navigation.navigate('AddHabit')}
      />

      <Snackbar
        visible={snackbarVisible}
        onDismiss={() => setSnackbarVisible(false)}
        duration={2000}
      >
        {snackbarMessage}
      </Snackbar>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: COLORS.background,
  },
  loadingContainer: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    backgroundColor: COLORS.background,
  },
  listContent: {
    flexGrow: 1,
  },
  header: {
    padding: 20,
    paddingTop: 60,
  },
  headerTop: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: 20,
  },
  greeting: {
    fontSize: 28,
    fontWeight: 'bold',
    color: COLORS.text,
  },
  date: {
    fontSize: 16,
    color: COLORS.textSecondary,
    marginTop: 4,
  },
  statsContainer: {
    flexDirection: 'row',
    gap: 12,
    marginBottom: 24,
  },
  sectionTitle: {
    fontSize: 20,
    fontWeight: '600',
    color: COLORS.text,
    marginBottom: 12,
  },
  emptyContainer: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    padding: 40,
    marginTop: 60,
  },
  emptyText: {
    fontSize: 20,
    fontWeight: '600',
    color: COLORS.text,
    marginBottom: 8,
  },
  emptySubtext: {
    fontSize: 16,
    color: COLORS.textSecondary,
    textAlign: 'center',
  },
  fab: {
    position: 'absolute',
    right: 20,
    bottom: 20,
    backgroundColor: COLORS.primary,
  },
});
