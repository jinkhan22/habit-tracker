# Frontend Quick Start

## Setup (5 Minutes)

### 1. Install Dependencies
```bash
cd frontend
npm install
```

### 2. Configure API URL

Edit `src/constants/config.js` and update the API_URL:

```javascript
export const API_URL = __DEV__ 
  ? 'http://192.168.1.100:8000'  // Replace with YOUR computer's IP
  : 'https://your-production-api.com';
```

**Find your IP**:
- Windows: Open CMD and run `ipconfig`
- Mac: Open Terminal and run `ifconfig | grep "inet "`
- Look for your local network IP (usually starts with 192.168 or 10.0)

### 3. Start Backend

In a separate terminal:
```bash
cd backend
venv\Scripts\activate
docker-compose up -d
uvicorn app.main:app --reload
```

Verify backend is running: http://localhost:8000/docs

### 4. Start Frontend

```bash
cd frontend
npx expo start
```

### 5. Run on Device/Simulator

**iOS Simulator** (Mac only):
- Press `i` in terminal

**Android Emulator**:
- Press `a` in terminal

**Physical Device**:
- Install "Expo Go" app from App Store/Play Store
- Scan QR code from terminal

## Testing the App

### 1. Register
1. App opens to Login screen
2. Click "Don't have an account? Register"
3. Enter email: `test@example.com`
4. Enter password: `test123`
5. Confirm password: `test123`
6. Click "Register"
7. Should show success message and redirect to Login

### 2. Login
1. Enter email: `test@example.com`
2. Enter password: `test123`
3. Click "Login"
4. Should navigate to Home screen with bottom tabs

### 3. Navigate
- Click Home tab - see placeholder
- Click Analytics tab - see placeholder
- Click Settings tab - see logout button

### 4. Logout
1. Go to Settings tab
2. Click "Logout"
3. Should return to Login screen

## Troubleshooting

### Can't Connect to Backend

**Problem**: "Network Error" or "Request failed"

**Solutions**:
1. Make sure backend is running (`uvicorn app.main:app --reload`)
2. Use your computer's IP address, not `localhost`
3. Make sure phone/simulator is on same WiFi network
4. Check firewall isn't blocking port 8000

### Module Not Found

**Problem**: "Unable to resolve module"

**Solution**:
```bash
npm install
npx expo start -c  # Clear cache
```

### Simulator Won't Open

**iOS**:
- Make sure Xcode is installed
- Run: `xcode-select --install`

**Android**:
- Make sure Android Studio is installed
- Create an AVD (Android Virtual Device)
- Start emulator before running `npx expo start`

### App Crashes on Start

**Solution**:
```bash
# Clear cache and restart
npx expo start -c
```

## Development Workflow

### Making Changes

1. Edit files in `src/`
2. Save file
3. App reloads automatically
4. See changes instantly

### Debugging

**View Logs**:
- Check Metro bundler terminal
- Use `console.log()` in code
- Shake device to open dev menu

**Common Commands**:
- `r` - Reload app
- `d` - Open dev menu
- `j` - Open debugger

## Next Steps

Now that the foundation is working:

1. **Build Home Screen** - Display habits list
2. **Add Habit Creation** - Form to create new habits
3. **Implement Tracking** - Mark habits complete
4. **Add Analytics** - Show stats and charts
5. **Polish UI** - Animations and styling

See `FRONTEND_STARTED.md` for detailed roadmap!

## Quick Reference

### File Structure
```
src/
├── constants/config.js    # API URL, colors
├── redux/                 # State management
├── services/              # API calls
├── navigation/            # Navigation
├── screens/               # Screen components
└── theme/                 # Theme config
```

### Key Files
- `App.js` - Root component
- `src/navigation/AppNavigator.js` - Main navigation
- `src/services/api.js` - API configuration
- `src/constants/config.js` - App configuration

### Useful Commands
```bash
# Start app
npx expo start

# Start with cache clear
npx expo start -c

# Start on specific platform
npx expo start --ios
npx expo start --android

# Install new package
npm install package-name
```

## Success Checklist

- [ ] Backend running on http://localhost:8000
- [ ] Frontend dependencies installed
- [ ] API_URL configured with your IP
- [ ] Expo app started
- [ ] Can register new user
- [ ] Can login
- [ ] Can see Home/Analytics/Settings tabs
- [ ] Can logout

If all checked, you're ready to build! 🚀
