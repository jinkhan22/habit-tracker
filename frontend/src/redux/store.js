import { configureStore } from '@reduxjs/toolkit';
import authReducer from './slices/authSlice';
import habitsReducer from './slices/habitsSlice';
import completionsReducer from './slices/completionsSlice';

const store = configureStore({
  reducer: {
    auth: authReducer,
    habits: habitsReducer,
    completions: completionsReducer,
  },
  middleware: (getDefaultMiddleware) =>
    getDefaultMiddleware({
      serializableCheck: {
        // Ignore these action types
        ignoredActions: ['auth/setUser'],
      },
    }),
});

export default store;
