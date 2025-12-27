// API Configuration
export const API_URL = __DEV__ 
  ? 'http://localhost:8000'  // Development - use your computer's IP for physical device
  : 'https://your-production-api.com';  // Production

// App Configuration
export const APP_NAME = 'Habit Tracker';
export const APP_VERSION = '1.0.0';

// Storage Keys
export const STORAGE_KEYS = {
  ACCESS_TOKEN: '@habit_tracker_access_token',
  REFRESH_TOKEN: '@habit_tracker_refresh_token',
  USER_DATA: '@habit_tracker_user_data',
};

// API Endpoints
export const ENDPOINTS = {
  // Auth
  REGISTER: '/auth/register',
  LOGIN: '/auth/login',
  REFRESH: '/auth/refresh',
  ME: '/auth/me',
  
  // Habits
  HABITS: '/habits',
  HABIT_DETAIL: (id) => `/habits/${id}`,
  HABIT_ARCHIVE: (id) => `/habits/${id}/archive`,
  HABIT_UNARCHIVE: (id) => `/habits/${id}/unarchive`,
  
  // Tracking
  COMPLETE_HABIT: (id) => `/tracking/habits/${id}/complete`,
  HABIT_HISTORY: (id) => `/tracking/habits/${id}/history`,
  HABIT_CALENDAR: (id) => `/tracking/habits/${id}/calendar`,
  
  // Analytics
  HABIT_STATS: (id) => `/analytics/habits/${id}/stats`,
  DASHBOARD: '/analytics/dashboard',
  
  // Reminders
  HABIT_REMINDERS: (id) => `/reminders/habits/${id}/reminders`,
  REMINDER_DETAIL: (id) => `/reminders/${id}`,
};

// Theme Colors
export const COLORS = {
  primary: '#6366F1',
  secondary: '#8B5CF6',
  success: '#10B981',
  warning: '#F59E0B',
  error: '#EF4444',
  background: '#F9FAFB',
  surface: '#FFFFFF',
  text: '#111827',
  textSecondary: '#6B7280',
  border: '#E5E7EB',
};

// Habit Categories
export const CATEGORIES = [
  { id: 'health', name: 'Health', icon: 'heart', color: '#EF4444' },
  { id: 'fitness', name: 'Fitness', icon: 'dumbbell', color: '#F59E0B' },
  { id: 'productivity', name: 'Productivity', icon: 'briefcase', color: '#3B82F6' },
  { id: 'learning', name: 'Learning', icon: 'book', color: '#8B5CF6' },
  { id: 'mindfulness', name: 'Mindfulness', icon: 'spa', color: '#10B981' },
  { id: 'social', name: 'Social', icon: 'people', color: '#EC4899' },
  { id: 'creativity', name: 'Creativity', icon: 'palette', color: '#F97316' },
  { id: 'other', name: 'Other', icon: 'more-horiz', color: '#6B7280' },
];

// Habit Colors
export const HABIT_COLORS = [
  '#EF4444', '#F59E0B', '#10B981', '#3B82F6',
  '#8B5CF6', '#EC4899', '#F97316', '#6366F1',
];

// Habit Icons
export const HABIT_ICONS = [
  'fitness', 'book', 'water', 'bed', 'restaurant',
  'directions-run', 'self-improvement', 'music-note',
  'brush', 'code', 'language', 'pets',
];

// Frequency Options
export const FREQUENCIES = [
  { value: 'daily', label: 'Daily' },
  { value: 'weekly', label: 'Weekly' },
  { value: 'custom', label: 'Custom' },
];

// Days of Week
export const DAYS_OF_WEEK = [
  { value: 0, label: 'Mon', short: 'M' },
  { value: 1, label: 'Tue', short: 'T' },
  { value: 2, label: 'Wed', short: 'W' },
  { value: 3, label: 'Thu', short: 'T' },
  { value: 4, label: 'Fri', short: 'F' },
  { value: 5, label: 'Sat', short: 'S' },
  { value: 6, label: 'Sun', short: 'S' },
];
