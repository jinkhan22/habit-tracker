import AsyncStorage from '@react-native-async-storage/async-storage';

const QUEUE_KEY = '@habit_tracker_offline_queue';

export const offlineQueue = {
  // Add action to queue
  addToQueue: async (action) => {
    try {
      const queue = await offlineQueue.getQueue();
      queue.push({
        ...action,
        timestamp: Date.now(),
        id: `${Date.now()}_${Math.random()}`,
      });
      await AsyncStorage.setItem(QUEUE_KEY, JSON.stringify(queue));
      return true;
    } catch (error) {
      console.error('Error adding to queue:', error);
      return false;
    }
  },

  // Get queue
  getQueue: async () => {
    try {
      const queueStr = await AsyncStorage.getItem(QUEUE_KEY);
      return queueStr ? JSON.parse(queueStr) : [];
    } catch (error) {
      console.error('Error getting queue:', error);
      return [];
    }
  },

  // Clear queue
  clearQueue: async () => {
    try {
      await AsyncStorage.removeItem(QUEUE_KEY);
      return true;
    } catch (error) {
      console.error('Error clearing queue:', error);
      return false;
    }
  },

  // Remove item from queue
  removeFromQueue: async (itemId) => {
    try {
      const queue = await offlineQueue.getQueue();
      const newQueue = queue.filter(item => item.id !== itemId);
      await AsyncStorage.setItem(QUEUE_KEY, JSON.stringify(newQueue));
      return true;
    } catch (error) {
      console.error('Error removing from queue:', error);
      return false;
    }
  },

  // Process queue
  processQueue: async (apiService) => {
    try {
      const queue = await offlineQueue.getQueue();
      const results = [];

      for (const item of queue) {
        try {
          // Execute the queued action
          let result;
          switch (item.type) {
            case 'MARK_COMPLETE':
              result = await apiService.markComplete(item.habitId, item.data);
              break;
            case 'UNDO_COMPLETE':
              result = await apiService.undoComplete(item.habitId, item.date);
              break;
            case 'CREATE_HABIT':
              result = await apiService.createHabit(item.data);
              break;
            case 'UPDATE_HABIT':
              result = await apiService.updateHabit(item.habitId, item.data);
              break;
            case 'DELETE_HABIT':
              result = await apiService.deleteHabit(item.habitId);
              break;
            default:
              console.warn('Unknown action type:', item.type);
          }

          // Remove from queue if successful
          await offlineQueue.removeFromQueue(item.id);
          results.push({ success: true, item });
        } catch (error) {
          console.error('Error processing queue item:', error);
          results.push({ success: false, item, error });
        }
      }

      return results;
    } catch (error) {
      console.error('Error processing queue:', error);
      return [];
    }
  },
};
