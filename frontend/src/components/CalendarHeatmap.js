import React from 'react';
import { View, StyleSheet, TouchableOpacity } from 'react-native';
import { Text } from 'react-native-paper';
import { format, startOfMonth, endOfMonth, eachDayOfInterval, isSameDay, startOfWeek, endOfWeek } from 'date-fns';
import { COLORS } from '../constants/config';

export default function CalendarHeatmap({ completions = [], year, month }) {
  const currentDate = new Date(year, month - 1, 1);
  const monthStart = startOfMonth(currentDate);
  const monthEnd = endOfMonth(currentDate);
  
  // Get all days in the month
  const daysInMonth = eachDayOfInterval({ start: monthStart, end: monthEnd });
  
  // Get calendar grid (including days from previous/next month to fill weeks)
  const calendarStart = startOfWeek(monthStart);
  const calendarEnd = endOfWeek(monthEnd);
  const calendarDays = eachDayOfInterval({ start: calendarStart, end: calendarEnd });
  
  // Check if a day is completed
  const isCompleted = (day) => {
    return completions.some(c => {
      const completionDate = new Date(c.date);
      return isSameDay(completionDate, day);
    });
  };
  
  // Check if day is in current month
  const isCurrentMonth = (day) => {
    return day.getMonth() === currentDate.getMonth();
  };
  
  // Render day cell
  const renderDay = (day, index) => {
    const completed = isCompleted(day);
    const inMonth = isCurrentMonth(day);
    const isToday = isSameDay(day, new Date());
    
    return (
      <View
        key={index}
        style={[
          styles.dayCell,
          !inMonth && styles.dayCellOutside,
          completed && styles.dayCellCompleted,
          isToday && styles.dayCellToday,
        ]}
      >
        <Text
          style={[
            styles.dayText,
            !inMonth && styles.dayTextOutside,
            completed && styles.dayTextCompleted,
            isToday && styles.dayTextToday,
          ]}
        >
          {format(day, 'd')}
        </Text>
      </View>
    );
  };
  
  // Week day headers
  const weekDays = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
  
  // Split days into weeks
  const weeks = [];
  for (let i = 0; i < calendarDays.length; i += 7) {
    weeks.push(calendarDays.slice(i, i + 7));
  }
  
  return (
    <View style={styles.container}>
      <Text style={styles.monthTitle}>
        {format(currentDate, 'MMMM yyyy')}
      </Text>
      
      {/* Week day headers */}
      <View style={styles.weekRow}>
        {weekDays.map((day, index) => (
          <View key={index} style={styles.headerCell}>
            <Text style={styles.headerText}>{day}</Text>
          </View>
        ))}
      </View>
      
      {/* Calendar grid */}
      {weeks.map((week, weekIndex) => (
        <View key={weekIndex} style={styles.weekRow}>
          {week.map((day, dayIndex) => renderDay(day, `${weekIndex}-${dayIndex}`))}
        </View>
      ))}
      
      {/* Legend */}
      <View style={styles.legend}>
        <View style={styles.legendItem}>
          <View style={[styles.legendBox, styles.legendBoxEmpty]} />
          <Text style={styles.legendText}>Not completed</Text>
        </View>
        <View style={styles.legendItem}>
          <View style={[styles.legendBox, styles.legendBoxCompleted]} />
          <Text style={styles.legendText}>Completed</Text>
        </View>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    backgroundColor: COLORS.surface,
    borderRadius: 12,
    padding: 16,
  },
  monthTitle: {
    fontSize: 18,
    fontWeight: '600',
    color: COLORS.text,
    marginBottom: 16,
    textAlign: 'center',
  },
  weekRow: {
    flexDirection: 'row',
    justifyContent: 'space-around',
    marginBottom: 4,
  },
  headerCell: {
    width: 40,
    alignItems: 'center',
    paddingVertical: 8,
  },
  headerText: {
    fontSize: 12,
    fontWeight: '600',
    color: COLORS.textSecondary,
  },
  dayCell: {
    width: 40,
    height: 40,
    justifyContent: 'center',
    alignItems: 'center',
    borderRadius: 8,
    backgroundColor: COLORS.background,
  },
  dayCellOutside: {
    opacity: 0.3,
  },
  dayCellCompleted: {
    backgroundColor: COLORS.success,
  },
  dayCellToday: {
    borderWidth: 2,
    borderColor: COLORS.primary,
  },
  dayText: {
    fontSize: 14,
    color: COLORS.text,
  },
  dayTextOutside: {
    color: COLORS.textSecondary,
  },
  dayTextCompleted: {
    color: '#FFF',
    fontWeight: '600',
  },
  dayTextToday: {
    fontWeight: 'bold',
  },
  legend: {
    flexDirection: 'row',
    justifyContent: 'center',
    gap: 20,
    marginTop: 16,
    paddingTop: 16,
    borderTopWidth: 1,
    borderTopColor: COLORS.border,
  },
  legendItem: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 8,
  },
  legendBox: {
    width: 20,
    height: 20,
    borderRadius: 4,
  },
  legendBoxEmpty: {
    backgroundColor: COLORS.background,
    borderWidth: 1,
    borderColor: COLORS.border,
  },
  legendBoxCompleted: {
    backgroundColor: COLORS.success,
  },
  legendText: {
    fontSize: 12,
    color: COLORS.textSecondary,
  },
});
