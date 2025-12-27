import AsyncStorage from '@react-native-async-storage/async-storage';
import api from './api';
import { ENDPOINTS, STORAGE_KEYS } from '../constants/config';

export const authService = {
  // Register new user
  register: async (email, password) => {
    const response = await api.post(ENDPOINTS.REGISTER, {
      email,
      password,
    });
    return response.data;
  },

  // Login user
  login: async (email, password) => {
    const response = await api.post(ENDPOINTS.LOGIN, {
      email,
      password,
    });

    const { access_token, refresh_token } = response.data;

    // Save tokens
    await AsyncStorage.setItem(STORAGE_KEYS.ACCESS_TOKEN, access_token);
    await AsyncStorage.setItem(STORAGE_KEYS.REFRESH_TOKEN, refresh_token);

    // Get user data
    const user = await authService.getCurrentUser();

    // Save user data
    await AsyncStorage.setItem(STORAGE_KEYS.USER_DATA, JSON.stringify(user));

    return { user, accessToken: access_token, refreshToken: refresh_token };
  },

  // Get current user
  getCurrentUser: async () => {
    const response = await api.get(ENDPOINTS.ME);
    return response.data;
  },

  // Logout user
  logout: async () => {
    await AsyncStorage.multiRemove([
      STORAGE_KEYS.ACCESS_TOKEN,
      STORAGE_KEYS.REFRESH_TOKEN,
      STORAGE_KEYS.USER_DATA,
    ]);
  },

  // Check if user is logged in
  isLoggedIn: async () => {
    const token = await AsyncStorage.getItem(STORAGE_KEYS.ACCESS_TOKEN);
    return !!token;
  },

  // Get stored user data
  getStoredUser: async () => {
    const userData = await AsyncStorage.getItem(STORAGE_KEYS.USER_DATA);
    return userData ? JSON.parse(userData) : null;
  },

  // Get stored tokens
  getStoredTokens: async () => {
    const accessToken = await AsyncStorage.getItem(STORAGE_KEYS.ACCESS_TOKEN);
    const refreshToken = await AsyncStorage.getItem(STORAGE_KEYS.REFRESH_TOKEN);
    return { accessToken, refreshToken };
  },
};
