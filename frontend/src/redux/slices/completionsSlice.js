import { createSlice } from '@reduxjs/toolkit';

const initialState = {
  todayCompletions: {},  // { habitId: completion }
  loading: false,
  error: null,
};

const completionsSlice = createSlice({
  name: 'completions',
  initialState,
  reducers: {
    setLoading: (state, action) => {
      state.loading = action.payload;
    },
    setError: (state, action) => {
      state.error = action.payload;
      state.loading = false;
    },
    setTodayCompletions: (state, action) => {
      state.todayCompletions = action.payload;
      state.loading = false;
    },
    addCompletion: (state, action) => {
      const { habitId, completion } = action.payload;
      state.todayCompletions[habitId] = completion;
    },
    removeCompletion: (state, action) => {
      const habitId = action.payload;
      delete state.todayCompletions[habitId];
    },
    clearError: (state) => {
      state.error = null;
    },
  },
});

export const {
  setLoading,
  setError,
  setTodayCompletions,
  addCompletion,
  removeCompletion,
  clearError,
} = completionsSlice.actions;

export default completionsSlice.reducer;
