import React, { useEffect, useState } from 'react';
import {
  View,
  StyleSheet,
  ScrollView,
  TouchableOpacity,
  Alert,
} from 'react-native';
import {
  Text,
  Button,
  ActivityIndicator,
  Snackbar,
} from 'react-native-paper';
import { MaterialIcons } from '@expo/vector-icons';
import { useDispatch } from 'react-redux';
import { habitService } from '../services/habitService';
import { analyticsService } from '../services/analyticsService';
import { trackingService } from '../services/trackingService';
import { removeHabit } from '../redux/slices/habitsSlice';
import StatsCard from '../components/StatsCard';
import CalendarHeatmap from '../components/CalendarHeatmap';
import { COLORS } from '../constants/config';

export default function HabitDetailScreen({ navigation, route }) {
  const { habitId } = route.params;
  const dispatch = useDispatch();
  
  const [habit, setHabit] = useState(null);
  const [stats, setStats] = useState(null);
  const [history, setHistory] = useState([]);
  const [calendar, setCalendar] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    loadHabitData();
  }, [habitId]);

  const loadHabitData = async () => {
    try {
      setLoading(true);
      const now = new Date();
      const [habitData, statsData, historyData, calendarData] = await Promise.all([
        habitService.getHabit(habitId),
        analyticsService.getHabitStats(habitId),
        trackingService.getHistory(habitId, 10),
        trackingService.getCalendar(habitId, now.getFullYear(), now.getMonth() + 1),
      ]);
      
      setHabit(habitData);
      setStats(statsData);
      setHistory(historyData);
      setCalendar(calendarData);
    } catch (err) {
      setError('Failed to load habit details');
    } finally {
      setLoading(false);
    }
  };

  const handleEdit = () => {
    navigation.navigate('AddHabit', { habit });
  };

  const handleDelete = () => {
    Alert.alert(
      'Delete Habit',
      'Are you sure you want to delete this habit? This action cannot be undone.',
      [
        { text: 'Cancel', style: 'cancel' },
        {
          text: 'Delete',
          style: 'destructive',
          onPress: async () => {
            try {
              await habitService.deleteHabit(habitId);
              dispatch(removeHabit(habitId));
              navigation.goBack();
            } catch (err) {
              setError('Failed to delete habit');
            }
          },
        },
      ]
    );
  };

  const handleArchive = async () => {
    try {
      if (habit.is_archived) {
        await habitService.unarchiveHabit(habitId);
      } else {
        await habitService.archiveHabit(habitId);
      }
      navigation.goBack();
    } catch (err) {
      setError('Failed to archive habit');
    }
  };

  if (loading) {
    return (
      <View style={styles.loadingContainer}>
        <ActivityIndicator size="large" color={COLORS.primary} />
      </View>
    );
  }

  if (!habit || !stats) {
    return (
      <View style={styles.errorContainer}>
        <Text>Failed to load habit</Text>
      </View>
    );
  }

  return (
    <View style={styles.container}>
      <View style={styles.header}>
        <TouchableOpacity onPress={() => navigation.goBack()}>
          <MaterialIcons name="arrow-back" size={24} color={COLORS.text} />
        </TouchableOpacity>
        <Text style={styles.headerTitle}>Habit Details</Text>
        <TouchableOpacity onPress={handleEdit}>
          <MaterialIcons name="edit" size={24} color={COLORS.text} />
        </TouchableOpacity>
      </View>

      <ScrollView style={styles.content}>
        <View style={[styles.habitHeader, { backgroundColor: habit.color + '20' }]}>
          <View style={[styles.iconContainer, { backgroundColor: habit.color }]}>
            <MaterialIcons name={habit.icon || 'star'} size={40} color="#FFF" />
          </View>
          <Text style={styles.habitName}>{habit.name}</Text>
          {habit.description && (
            <Text style={styles.habitDescription}>{habit.description}</Text>
          )}
        </View>

        <View style={styles.statsGrid}>
          <StatsCard
            title="Current Streak"
            value={`${stats.current_streak} days`}
            color={COLORS.warning}
          />
          <StatsCard
            title="Longest Streak"
            value={`${stats.longest_streak} days`}
            color={COLORS.primary}
          />
        </View>

        <View style={styles.statsGrid}>
          <StatsCard
            title="Total Completions"
            value={stats.total_completions}
            color={COLORS.success}
          />
          <StatsCard
            title="Completion Rate"
            value={`${stats.completion_rate}%`}
            color={COLORS.secondary}
          />
        </View>

        <View style={styles.section}>
          <Text style={styles.sectionTitle}>Best Day</Text>
          <Text style={styles.bestDay}>{stats.best_day_of_week}</Text>
        </View>

        {calendar && (
          <View style={styles.section}>
            <CalendarHeatmap
              completions={calendar.completions}
              year={calendar.year}
              month={calendar.month}
            />
          </View>
        )}

        <View style={styles.section}>
          <Text style={styles.sectionTitle}>Recent Completions</Text>
          {history.length > 0 ? (
            history.map((completion) => (
              <View key={completion.id} style={styles.historyItem}>
                <MaterialIcons name="check-circle" size={20} color={COLORS.success} />
                <Text style={styles.historyDate}>{completion.completed_at}</Text>
                {completion.note && (
                  <Text style={styles.historyNote}>{completion.note}</Text>
                )}
              </View>
            ))
          ) : (
            <Text style={styles.emptyText}>No completions yet</Text>
          )}
        </View>

        <View style={styles.actions}>
          <Button
            mode="outlined"
            onPress={handleArchive}
            style={styles.actionButton}
          >
            {habit.is_archived ? 'Unarchive' : 'Archive'}
          </Button>
          <Button
            mode="outlined"
            onPress={handleDelete}
            textColor={COLORS.error}
            style={styles.actionButton}
          >
            Delete
          </Button>
        </View>
      </ScrollView>

      <Snackbar
        visible={!!error}
        onDismiss={() => setError('')}
        duration={3000}
      >
        {error}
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
  errorContainer: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    backgroundColor: COLORS.background,
  },
  header: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    padding: 16,
    paddingTop: 60,
    backgroundColor: COLORS.surface,
    borderBottomWidth: 1,
    borderBottomColor: COLORS.border,
  },
  headerTitle: {
    fontSize: 18,
    fontWeight: '600',
    color: COLORS.text,
  },
  content: {
    flex: 1,
  },
  habitHeader: {
    padding: 24,
    alignItems: 'center',
    marginBottom: 20,
  },
  iconContainer: {
    width: 80,
    height: 80,
    borderRadius: 40,
    justifyContent: 'center',
    alignItems: 'center',
    marginBottom: 16,
  },
  habitName: {
    fontSize: 24,
    fontWeight: 'bold',
    color: COLORS.text,
    marginBottom: 8,
    textAlign: 'center',
  },
  habitDescription: {
    fontSize: 16,
    color: COLORS.textSecondary,
    textAlign: 'center',
  },
  statsGrid: {
    flexDirection: 'row',
    gap: 12,
    paddingHorizontal: 20,
    marginBottom: 12,
  },
  section: {
    padding: 20,
  },
  sectionTitle: {
    fontSize: 18,
    fontWeight: '600',
    color: COLORS.text,
    marginBottom: 12,
  },
  bestDay: {
    fontSize: 20,
    color: COLORS.primary,
    fontWeight: '600',
  },
  historyItem: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 12,
    paddingVertical: 12,
    borderBottomWidth: 1,
    borderBottomColor: COLORS.border,
  },
  historyDate: {
    fontSize: 16,
    color: COLORS.text,
  },
  historyNote: {
    fontSize: 14,
    color: COLORS.textSecondary,
    flex: 1,
  },
  emptyText: {
    fontSize: 16,
    color: COLORS.textSecondary,
    textAlign: 'center',
    paddingVertical: 20,
  },
  actions: {
    padding: 20,
    gap: 12,
  },
  actionButton: {
    borderColor: COLORS.border,
  },
});
