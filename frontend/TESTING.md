# Frontend Testing Guide

## Quick Test (5 Minutes)

### Prerequisites
- Backend running on http://localhost:8000
- Frontend dependencies installed (`npm install`)
- Expo app started (`npx expo start`)

### Test Flow

#### 1. Authentication ✅
**Register**:
- Open app → Should show Login screen
- Tap "Don't have an account? Register"
- Enter email: `test@example.com`
- Enter password: `test123`
- Confirm password: `test123`
- Tap "Register"
- ✓ Should show success message
- ✓ Should redirect to Login

**Login**:
- Enter email: `test@example.com`
- Enter password: `test123`
- Tap "Login"
- ✓ Should navigate to Home screen
- ✓ Should see bottom tabs (Home, Analytics, Settings)

#### 2. Home Screen ✅
**Empty State**:
- ✓ Should see "No habits yet" message
- ✓ Should see stats: 0/0, 0%
- ✓ Should see + button (FAB)

#### 3. Create Habit ✅
**Add First Habit**:
- Tap + button
- ✓ Should open Add Habit screen (modal)
- Enter name: "Morning Exercise"
- Enter description: "30 minutes of cardio"
- Select category: "Fitness"
- Select frequency: "Daily"
- Choose a color (tap any color)
- Choose an icon (tap any icon)
- Tap "Create Habit"
- ✓ Should close modal
- ✓ Should return to Home screen
- ✓ Should see new habit in list
- ✓ Stats should show 0/1, 0%

#### 4. Mark Complete ✅
**Complete Habit**:
- Tap checkbox on habit
- ✓ Should show success message "Great job! Keep it up! 🎉"
- ✓ Checkbox should be checked
- ✓ Stats should update to 1/1, 100%

**Undo Completion**:
- Tap checkbox again
- ✓ Should show "Completion removed"
- ✓ Checkbox should be unchecked
- ✓ Stats should update to 0/1, 0%

#### 5. Habit Details ✅
**View Details**:
- Tap on habit item (not checkbox)
- ✓ Should navigate to Habit Detail screen
- ✓ Should see habit icon and name
- ✓ Should see stats cards
- ✓ Should see "Recent Completions" section

**Statistics**:
- ✓ Current Streak: 0 or 1 days
- ✓ Longest Streak: 0 or 1 days
- ✓ Total Completions: 0 or 1
- ✓ Completion Rate: 0% or 100%
- ✓ Best Day: Should show day name

#### 6. Edit Habit ✅
**Edit**:
- In detail screen, tap edit icon (top right)
- ✓ Should open Add Habit screen with data filled
- Change name to "Evening Exercise"
- Change color
- Tap "Update Habit"
- ✓ Should return to detail screen
- ✓ Should see updated name and color

#### 7. Delete Habit ✅
**Delete**:
- In detail screen, tap "Delete" button
- ✓ Should show confirmation alert
- Tap "Delete" in alert
- ✓ Should return to Home screen
- ✓ Habit should be removed from list
- ✓ Stats should update

#### 8. Multiple Habits ✅
**Create Multiple**:
- Create 3 different habits:
  1. "Read Book" (Learning category)
  2. "Drink Water" (Health category)
  3. "Meditation" (Mindfulness category)
- ✓ All should appear in list
- ✓ Stats should show 0/3, 0%

**Complete Some**:
- Mark 2 habits complete
- ✓ Stats should show 2/3, 67%
- ✓ Both checkboxes checked

#### 9. Pull to Refresh ✅
**Refresh**:
- Pull down on habit list
- ✓ Should show loading indicator
- ✓ Should reload habits
- ✓ Completions should persist

#### 10. Navigation ✅
**Tabs**:
- Tap Analytics tab
- ✓ Should show Analytics screen (placeholder)
- Tap Settings tab
- ✓ Should show Settings screen
- Tap Home tab
- ✓ Should return to Home screen

**Logout**:
- Go to Settings tab
- Tap "Logout"
- ✓ Should return to Login screen
- ✓ Should clear user data

---

## Detailed Testing

### Authentication Tests

**Valid Registration**:
- ✓ Email validation (must be valid format)
- ✓ Password validation (min 6 characters)
- ✓ Password match validation
- ✓ Success message shown
- ✓ Auto-redirect to login

**Invalid Registration**:
- Try invalid email → Should show error
- Try short password → Should show error
- Try mismatched passwords → Should show error
- Try duplicate email → Should show "Email already registered"

**Valid Login**:
- ✓ Correct credentials → Navigate to app
- ✓ Token stored in AsyncStorage
- ✓ User data stored

**Invalid Login**:
- Wrong password → Should show "Incorrect email or password"
- Non-existent email → Should show error
- Empty fields → Should show "Please fill in all fields"

### Habit Management Tests

**Create Habit**:
- ✓ Required name field
- ✓ Optional description
- ✓ Category selection
- ✓ Frequency selection
- ✓ Color selection
- ✓ Icon selection
- ✓ Loading state during save
- ✓ Success feedback
- ✓ Error handling

**Edit Habit**:
- ✓ Pre-filled form
- ✓ Update any field
- ✓ Save changes
- ✓ Reflect in list

**Delete Habit**:
- ✓ Confirmation dialog
- ✓ Remove from list
- ✓ Update stats
- ✓ Cannot undo (permanent)

**Archive Habit**:
- ✓ Archive button works
- ✓ Removed from active list
- ✓ Can unarchive

### Tracking Tests

**Mark Complete**:
- ✓ Checkbox toggles
- ✓ API call made
- ✓ Stats update
- ✓ Success message
- ✓ Optimistic UI update

**Undo Complete**:
- ✓ Checkbox untoggled
- ✓ API call made
- ✓ Stats update
- ✓ Feedback message

**Multiple Completions**:
- ✓ Can complete multiple habits
- ✓ Stats calculate correctly
- ✓ Each habit independent

### UI/UX Tests

**Loading States**:
- ✓ Initial load shows spinner
- ✓ Button shows loading during save
- ✓ Pull-to-refresh shows indicator

**Empty States**:
- ✓ No habits message
- ✓ No completions message
- ✓ Helpful text

**Error States**:
- ✓ Network errors caught
- ✓ User-friendly messages
- ✓ Snackbar dismissible

**Responsive**:
- ✓ Works on different screen sizes
- ✓ Scrollable content
- ✓ Touch targets adequate

---

## Performance Tests

**Load Time**:
- ✓ App starts in < 3 seconds
- ✓ Screens navigate smoothly
- ✓ No lag on interactions

**API Calls**:
- ✓ Habits load quickly
- ✓ Completions update fast
- ✓ No unnecessary calls

**Memory**:
- ✓ No memory leaks
- ✓ Images load efficiently
- ✓ Smooth scrolling

---

## Edge Cases

**Network Issues**:
- Turn off WiFi → Should show error
- Turn on WiFi → Pull to refresh works
- Slow connection → Loading states shown

**Data Issues**:
- Empty habit name → Validation error
- Very long name → Truncated properly
- Special characters → Handled correctly

**State Issues**:
- Logout → State cleared
- Login again → Fresh state
- Multiple tabs → State consistent

---

## Regression Tests

After making changes, test:
- [ ] Authentication still works
- [ ] Can create habits
- [ ] Can mark complete
- [ ] Stats calculate correctly
- [ ] Navigation works
- [ ] No console errors
- [ ] No crashes

---

## Bug Reporting

If you find a bug:
1. Note the steps to reproduce
2. Check console for errors
3. Check network tab for API errors
4. Note device/simulator used
5. Take screenshot if visual bug

---

## Success Criteria

All tests passing means:
✅ Authentication works
✅ Habit CRUD works
✅ Tracking works
✅ Navigation works
✅ UI/UX is smooth
✅ Errors handled gracefully
✅ Performance is good

**Your app is ready for the next phase!** 🎉
