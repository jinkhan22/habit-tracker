# Frontend Setup Guide

## Prerequisites

- Node.js 18+ installed
- npm or yarn
- Expo CLI
- iOS Simulator (Mac) or Android Studio (Windows/Mac/Linux)

## Quick Setup

### 1. Initialize React Native Project

```bash
# Navigate to frontend directory
cd frontend

# Create Expo app
npx create-expo-app habit-tracker-app
cd habit-tracker-app

# Install dependencies
npm install
```

### 2. Install Required Packages

```bash
# Navigation
npx expo install @react-navigation/native @react-navigation/stack @react-navigation/bottom-tabs
npx expo install react-native-screens react-native-safe-area-context

# State Management
npm install @reduxjs/toolkit react-redux

# HTTP Client
npm install axios

# UI Components
npm install react-native-paper

# Storage
npm install @react-native-async-storage/async-storage

# Notifications
npx expo install expo-notifications

# Charts
npm install react-native-chart-kit react-native-svg

# Date handling
npm install date-fns

# Icons
npx expo install @expo/vector-icons
```

### 3. Start Development Server

```bash
npx expo start
```

Then:
- Press `i` for iOS simulator
- Press `a` for Android emulator
- Scan QR code with Expo Go app on your phone

## Project Structure

```
frontend/habit-tracker-app/
├── src/
│   ├── components/       # Reusable components
│   ├── screens/          # Screen components
│   ├── navigation/       # Navigation setup
│   ├── redux/            # State management
│   ├── services/         # API services
│   ├── utils/            # Utility functions
│   ├── constants/        # Constants and config
│   └── theme/            # Theme configuration
├── assets/               # Images, fonts, etc.
├── App.js               # Root component
└── package.json
```

## Configuration

### Update API URL

Create `src/constants/config.js`:

```javascript
export const API_URL = __DEV__ 
  ? 'http://localhost:8000'  // Development
  : 'https://your-api.com';   // Production
```

### Configure App.json

Update `app.json` with your app details:

```json
{
  "expo": {
    "name": "Habit Tracker",
    "slug": "habit-tracker",
    "version": "1.0.0",
    "orientation": "portrait",
    "icon": "./assets/icon.png",
    "splash": {
      "image": "./assets/splash.png",
      "resizeMode": "contain",
      "backgroundColor": "#ffffff"
    },
    "updates": {
      "fallbackToCacheTimeout": 0
    },
    "assetBundlePatterns": [
      "**/*"
    ],
    "ios": {
      "supportsTablet": true,
      "bundleIdentifier": "com.yourcompany.habittracker"
    },
    "android": {
      "adaptiveIcon": {
        "foregroundImage": "./assets/adaptive-icon.png",
        "backgroundColor": "#FFFFFF"
      },
      "package": "com.yourcompany.habittracker"
    }
  }
}
```

## Troubleshooting

### Metro Bundler Issues
```bash
npx expo start -c  # Clear cache
```

### iOS Simulator Not Opening
```bash
# Install iOS simulator
xcode-select --install
```

### Android Emulator Issues
- Make sure Android Studio is installed
- Create an AVD (Android Virtual Device)
- Start emulator before running `npx expo start`

### Network Issues
- Make sure backend is running on `http://localhost:8000`
- For physical device testing, use your computer's IP address instead of localhost

## Next Steps

1. Set up Redux store
2. Create API service layer
3. Build authentication screens
4. Create navigation structure
5. Build main app screens

See `FRONTEND_GUIDE.md` for detailed development instructions.
