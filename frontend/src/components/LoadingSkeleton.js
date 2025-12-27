import React, { useEffect, useRef } from 'react';
import { View, StyleSheet, Animated } from 'react-native';
import { COLORS } from '../constants/config';

export default function LoadingSkeleton({ width = '100%', height = 60, borderRadius = 12, style }) {
  const animatedValue = useRef(new Animated.Value(0)).current;

  useEffect(() => {
    Animated.loop(
      Animated.sequence([
        Animated.timing(animatedValue, {
          toValue: 1,
          duration: 1000,
          useNativeDriver: true,
        }),
        Animated.timing(animatedValue, {
          toValue: 0,
          duration: 1000,
          useNativeDriver: true,
        }),
      ])
    ).start();
  }, []);

  const opacity = animatedValue.interpolate({
    inputRange: [0, 1],
    outputRange: [0.3, 0.7],
  });

  return (
    <Animated.View
      style={[
        styles.skeleton,
        {
          width,
          height,
          borderRadius,
          opacity,
        },
        style,
      ]}
    />
  );
}

export function HabitItemSkeleton() {
  return (
    <View style={styles.habitItemContainer}>
      <LoadingSkeleton width={48} height={48} borderRadius={24} />
      <View style={styles.habitItemContent}>
        <LoadingSkeleton width="60%" height={20} borderRadius={4} style={{ marginBottom: 8 }} />
        <LoadingSkeleton width="40%" height={16} borderRadius={4} />
      </View>
      <LoadingSkeleton width={24} height={24} borderRadius={12} />
    </View>
  );
}

export function StatsCardSkeleton() {
  return (
    <View style={styles.statsCard}>
      <LoadingSkeleton width="50%" height={16} borderRadius={4} style={{ marginBottom: 8 }} />
      <LoadingSkeleton width="70%" height={24} borderRadius={4} />
    </View>
  );
}

const styles = StyleSheet.create({
  skeleton: {
    backgroundColor: COLORS.border,
  },
  habitItemContainer: {
    flexDirection: 'row',
    alignItems: 'center',
    backgroundColor: COLORS.surface,
    padding: 16,
    borderRadius: 12,
    marginHorizontal: 20,
    marginBottom: 12,
  },
  habitItemContent: {
    flex: 1,
    marginLeft: 12,
  },
  statsCard: {
    flex: 1,
    backgroundColor: COLORS.surface,
    padding: 16,
    borderRadius: 12,
    borderLeftWidth: 4,
    borderLeftColor: COLORS.border,
  },
});
