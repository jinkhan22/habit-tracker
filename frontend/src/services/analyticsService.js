import api from './api';
import { ENDPOINTS } from '../constants/config';

export const analyticsService = {
  // Get habit statistics
  getHabitStats: async (habitId) => {
    const response = await api.get(ENDPOINTS.HABIT_STATS(habitId));
    return response.data;
  },

  // Get dashboard data
  getDashboard: async () => {
    const response = await api.get(ENDPOINTS.DASHBOARD);
    return response.data;
  },
};
