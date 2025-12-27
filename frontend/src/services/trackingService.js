import api from './api';
import { ENDPOINTS } from '../constants/config';

export const trackingService = {
  // Mark habit as complete
  markComplete: async (habitId, data = {}) => {
    const response = await api.post(ENDPOINTS.COMPLETE_HABIT(habitId), data);
    return response.data;
  },

  // Undo completion
  undoComplete: async (habitId, date = null) => {
    const params = date ? { completed_date: date } : {};
    const response = await api.delete(ENDPOINTS.COMPLETE_HABIT(habitId), { params });
    return response.data;
  },

  // Get completion history
  getHistory: async (habitId, limit = 100, offset = 0) => {
    const response = await api.get(ENDPOINTS.HABIT_HISTORY(habitId), {
      params: { limit, offset },
    });
    return response.data;
  },

  // Get calendar view
  getCalendar: async (habitId, year = null, month = null) => {
    const params = {};
    if (year) params.year = year;
    if (month) params.month = month;
    
    const response = await api.get(ENDPOINTS.HABIT_CALENDAR(habitId), { params });
    return response.data;
  },
};
