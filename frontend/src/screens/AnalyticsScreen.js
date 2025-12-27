import React, { useEffect, useState } from 'react';
import { View, StyleSheet, ScrollView, Dimensions, RefreshControl } from 'react-native';
import { Text, ActivityIndicator } from 'react-native-paper';
import { LineChart, BarChart } from 'react-native-chart-kit';
import { format, subDays } from 'date-fns';
import { analyticsService } from '../services/analyticsService';
import StatsCard from '../components/StatsCard';
import { COLORS } from '../constants/config';

const screenWidth = Dimensions.get('window').width;

export default function AnalyticsScreen() {
  const [dashboard, setDashboard] = useState(null);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  useEffect(() => {
    loadDashboard();
  }, []);

  const loadDashboard = async () => {
    try {
      setLoading(true);
      const data = await analyticsService.getDashboard();
      setDashboard(data);
    } catch (err) {
      console.error('Failed to load dashboard:', err);
    } finally {
      setLoading(false);
    }
  };

  const onRefresh = async () => {
    setRefreshing(true);
    await loadDashboard();
    setRefreshing(false);
  };

  if (loading) {
    return (
      <View style={styles.loadingContainer}>
        <ActivityIndicator size="large" color={COLORS.primary} />
      </View>
    );
  }

  if (!dashboard) {
    return (
      <View style={styles.emptyContainer}>
        <Text style={styles.emptyText}>No data available</Text>
      </View>
    );
  }

  // Prepare chart data
  const weeklyLabels = dashboard.weekly_chart_data.map(d => 
    format(new Date(d.date), 'EEE')
  );
  const weeklyData = dashboard.weekly_chart_data.map(d => d.completions);

  const chartConfig = {
    backgroundColor: COLORS.surface,
    backgroundGradientFrom: COLORS.surface,
    backgroundGradientTo: COLORS.surface,
    decimalPlaces: 0,
    color: (opacity = 1) => `rgba(99, 102, 241, ${opacity})`,
    labelColor: (opacity = 1) => `rgba(107, 114, 128, ${opacity})`,
    style: {
      borderRadius: 16,
    },
    propsForDots: {
      r: '6',
      strokeWidth: '2',
      stroke: COLORS.primary,
    },
  };

  return (
    <ScrollView
      style={styles.container}
      refreshControl={
        <RefreshControl refreshing={refreshing} onRefresh={onRefresh} />
      }
    >
      <View style={styles.header}>
        <Text style={styles.title}>Analytics</Text>
        <Text style={styles.subtitle}>Your progress overview</Text>
      </View>

      {/* Overall Stats */}
      <View style={styles.statsGrid}>
        <StatsCard
          title="Active Habits"
          value={dashboard.total_active_habits}
          color={COLORS.primary}
        />
        <StatsCard
          title="Completion Rate"
          value={`${dashboard.overall_completion_rate.toFixed(0)}%`}
          color={COLORS.success}
        />
      </View>

      <View style={styles.statsGrid}>
        <StatsCard
          title="Completed Today"
          value={dashboard.habits_completed_today}
          color={COLORS.warning}
        />
        <StatsCard
          title="This Week"
          value={dashboard.current_week_completions}
          color={COLORS.secondary}
        />
      </View>

      {/* Weekly Chart */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>Weekly Progress</Text>
        <View style={styles.chartContainer}>
          <LineChart
            data={{
              labels: weeklyLabels,
              datasets: [{ data: weeklyData.length > 0 ? weeklyData : [0] }],
            }}
            width={screenWidth - 40}
            height={220}
            chartConfig={chartConfig}
            bezier
            style={styles.chart}
          />
        </View>
      </View>

      {/* Top Habits */}
      {dashboard.top_habits.length > 0 && (
        <View style={styles.section}>
          <Text style={styles.sectionTitle}>Top Performing Habits</Text>
          {dashboard.top_habits.map((habit, index) => (
            <View key={habit.id} style={styles.habitItem}>
              <View style={styles.habitRank}>
                <Text style={styles.rankText}>#{index + 1}</Text>
              </View>
              <View style={[styles.habitColor, { backgroundColor: habit.color }]} />
              <View style={styles.habitInfo}>
                <Text style={styles.habitName}>{habit.name}</Text>
                <Text style={styles.habitRate}>
                  {habit.completion_rate.toFixed(0)}% completion rate
                </Text>
              </View>
            </View>
          ))}
        </View>
      )}

      {/* Motivational Message */}
      <View style={styles.motivationCard}>
        <Text style={styles.motivationText}>
          {dashboard.overall_completion_rate >= 80
            ? "🎉 Amazing work! You're crushing your goals!"
            : dashboard.overall_completion_rate >= 50
            ? "💪 Great progress! Keep it up!"
            : "🌟 Every day is a new opportunity!"}
        </Text>
      </View>
    </ScrollView>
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
  emptyContainer: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    backgroundColor: COLORS.background,
  },
  emptyText: {
    fontSize: 16,
    color: COLORS.textSecondary,
  },
  header: {
    padding: 20,
    paddingTop: 60,
  },
  title: {
    fontSize: 32,
    fontWeight: 'bold',
    color: COLORS.text,
  },
  subtitle: {
    fontSize: 16,
    color: COLORS.textSecondary,
    marginTop: 4,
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
    fontSize: 20,
    fontWeight: '600',
    color: COLORS.text,
    marginBottom: 16,
  },
  chartContainer: {
    alignItems: 'center',
  },
  chart: {
    borderRadius: 16,
  },
  habitItem: {
    flexDirection: 'row',
    alignItems: 'center',
    backgroundColor: COLORS.surface,
    padding: 16,
    borderRadius: 12,
    marginBottom: 12,
  },
  habitRank: {
    width: 32,
    height: 32,
    borderRadius: 16,
    backgroundColor: COLORS.primary + '20',
    justifyContent: 'center',
    alignItems: 'center',
    marginRight: 12,
  },
  rankText: {
    fontSize: 14,
    fontWeight: 'bold',
    color: COLORS.primary,
  },
  habitColor: {
    width: 4,
    height: 40,
    borderRadius: 2,
    marginRight: 12,
  },
  habitInfo: {
    flex: 1,
  },
  habitName: {
    fontSize: 16,
    fontWeight: '600',
    color: COLORS.text,
    marginBottom: 4,
  },
  habitRate: {
    fontSize: 14,
    color: COLORS.textSecondary,
  },
  motivationCard: {
    margin: 20,
    padding: 20,
    backgroundColor: COLORS.primary + '20',
    borderRadius: 12,
    borderLeftWidth: 4,
    borderLeftColor: COLORS.primary,
  },
  motivationText: {
    fontSize: 16,
    color: COLORS.text,
    textAlign: 'center',
    fontWeight: '600',
  },
});
