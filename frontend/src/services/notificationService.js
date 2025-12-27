import * as Notifications from 'expo-notifications';
import * as Device from 'expo-device';
import { Platform } from 'react-native';

// Configure notification behavior
Notifications.setNotificationHandler({
  handleNotification: async () => ({
    shouldShowAlert: true,
    shouldPlaySound: true,
    shouldSetBadge: true,
  }),
});

export const notificationService = {
  // Request notification permissions
  requestPermissions: async () => {
    if (!Device.isDevice) {
      console.log('Notifications only work on physical devices');
      return false;
    }

    const { status: existingStatus } = await Notifications.getPermissionsAsync();
    let finalStatus = existingStatus;

    if (existingStatus !== 'granted') {
      const { status } = await Notifications.requestPermissionsAsync();
      finalStatus = status;
    }

    if (finalStatus !== 'granted') {
      console.log('Failed to get push token for push notification!');
      return false;
    }

    return true;
  },

  // Get push notification token
  getPushToken: async () => {
    try {
      const token = await Notifications.getExpoPushTokenAsync();
      return token.data;
    } catch (error) {
      console.error('Error getting push token:', error);
      return null;
    }
  },

  // Schedule a local notification
  scheduleNotification: async (title, body, trigger) => {
    try {
      const id = await Notifications.scheduleNotificationAsync({
        content: {
          title,
          body,
          sound: true,
          priority: Notifications.AndroidNotificationPriority.HIGH,
        },
        trigger,
      });
      return id;
    } catch (error) {
      console.error('Error scheduling notification:', error);
      return null;
    }
  },

  // Schedule daily reminder
  scheduleDailyReminder: async (habitName, hour, minute) => {
    const trigger = {
      hour,
      minute,
      repeats: true,
    };

    return await notificationService.scheduleNotification(
      `Time for ${habitName}!`,
      'Don\'t forget to complete your habit today 💪',
      trigger
    );
  },

  // Cancel notification
  cancelNotification: async (notificationId) => {
    try {
      await Notifications.cancelScheduledNotificationAsync(notificationId);
    } catch (error) {
      console.error('Error canceling notification:', error);
    }
  },

  // Cancel all notifications
  cancelAllNotifications: async () => {
    try {
      await Notifications.cancelAllScheduledNotificationsAsync();
    } catch (error) {
      console.error('Error canceling all notifications:', error);
    }
  },

  // Send immediate notification
  sendImmediateNotification: async (title, body) => {
    return await notificationService.scheduleNotification(
      title,
      body,
      null // null trigger means immediate
    );
  },

  // Listen for notifications
  addNotificationListener: (callback) => {
    return Notifications.addNotificationReceivedListener(callback);
  },

  // Listen for notification responses (when user taps notification)
  addNotificationResponseListener: (callback) => {
    return Notifications.addNotificationResponseReceivedListener(callback);
  },

  // Remove listener
  removeNotificationListener: (subscription) => {
    if (subscription) {
      subscription.remove();
    }
  },
};
