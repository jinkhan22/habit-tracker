import { createSlice } from '@reduxjs/toolkit';

const initialState = {
  habits: [],
  selectedHabit: null,
  loading: false,
  error: null,
  filter: 'active', // 'active', 'archived', 'all'
};

const habitsSlice = createSlice({
  name: 'habits',
  initialState,
  reducers: {
    setLoading: (state, action) => {
      state.loading = action.payload;
    },
    setError: (state, action) => {
      state.error = action.payload;
      state.loading = false;
    },
    setHabits: (state, action) => {
      state.habits = action.payload;
      state.loading = false;
      state.error = null;
    },
    addHabit: (state, action) => {
      state.habits.unshift(action.payload);
    },
    updateHabit: (state, action) => {
      const index = state.habits.findIndex(h => h.id === action.payload.id);
      if (index !== -1) {
        state.habits[index] = action.payload;
      }
    },
    removeHabit: (state, action) => {
      state.habits = state.habits.filter(h => h.id !== action.payload);
    },
    setSelectedHabit: (state, action) => {
      state.selectedHabit = action.payload;
    },
    setFilter: (state, action) => {
      state.filter = action.payload;
    },
    clearError: (state) => {
      state.error = null;
    },
  },
});

export const {
  setLoading,
  setError,
  setHabits,
  addHabit,
  updateHabit,
  removeHabit,
  setSelectedHabit,
  setFilter,
  clearError,
} = habitsSlice.actions;

export default habitsSlice.reducer;
