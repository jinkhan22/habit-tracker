import api from './api';
import { ENDPOINTS } from '../constants/config';

export const habitService = {
  // Get all habits
  getHabits: async (params = {}) => {
    const response = await api.get(ENDPOINTS.HABITS, { params });
    return response.data;
  },

  // Get habit by ID
  getHabit: async (habitId) => {
    const response = await api.get(ENDPOINTS.HABIT_DETAIL(habitId));
    return response.data;
  },

  // Create new habit
  createHabit: async (habitData) => {
    const response = await api.post(ENDPOINTS.HABITS, habitData);
    return response.data;
  },

  // Update habit
  updateHabit: async (habitId, habitData) => {
    const response = await api.put(ENDPOINTS.HABIT_DETAIL(habitId), habitData);
    return response.data;
  },

  // Delete habit
  deleteHabit: async (habitId) => {
    await api.delete(ENDPOINTS.HABIT_DETAIL(habitId));
  },

  // Archive habit
  archiveHabit: async (habitId) => {
    const response = await api.post(ENDPOINTS.HABIT_ARCHIVE(habitId));
    return response.data;
  },

  // Unarchive habit
  unarchiveHabit: async (habitId) => {
    const response = await api.post(ENDPOINTS.HABIT_UNARCHIVE(habitId));
    return response.data;
  },
};
