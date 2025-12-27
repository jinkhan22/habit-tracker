import { DefaultTheme } from 'react-native-paper';
import { COLORS } from '../constants/config';

const theme = {
  ...DefaultTheme,
  colors: {
    ...DefaultTheme.colors,
    primary: COLORS.primary,
    accent: COLORS.secondary,
    background: COLORS.background,
    surface: COLORS.surface,
    text: COLORS.text,
    error: COLORS.error,
    success: COLORS.success,
    warning: COLORS.warning,
  },
  roundness: 12,
};

export default theme;
