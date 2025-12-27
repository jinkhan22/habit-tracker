# Background Scheduler Guide

## Overview

The Habit Tracker API includes automated background tasks for:
- **Reminder Notifications** - Check every minute for due reminders
- **Streak Reset** - Reset broken streaks daily at midnight
- **Streak Warnings** - Warn users at 8 PM about incomplete habits
- **Data Cleanup** - Optional weekly cleanup (Sundays at 2 AM)

## How It Works

### 1. Reminder Notifications (Every Minute)

**What it does**:
- Checks all enabled reminders
- Compares current time with reminder time
- Checks if today is in the reminder's days_of_week
- Logs due reminders (ready for push notifications)

**Example**:
```
User creates reminder for 8:00 AM on weekdays
→ Every minute, scheduler checks if it's 8:00 AM on a weekday
→ If yes, logs reminder (ready to send notification)
```

### 2. Streak Reset (Daily at Midnight)

**What it does**:
- Gets all active (non-archived) habits
- Checks if each habit was completed yesterday
- If not completed and has active streak, resets current_streak to 0
- Keeps longest_streak intact

**Example**:
```
User has 7-day streak
→ Forgets to complete habit yesterday
→ At midnight, scheduler resets current_streak to 0
→ longest_streak remains 7
```

### 3. Streak Warnings (Daily at 8 PM)

**What it does**:
- Gets all active habits
- Checks if completed today
- If not completed and has active streak, logs warning
- Ready to send "Don't break your streak!" notification

**Example**:
```
User has 10-day streak
→ At 8 PM, habit not completed yet
→ Scheduler logs warning
→ User gets notification: "Don't break your 10-day streak!"
```

### 4. Data Cleanup (Weekly on Sundays at 2 AM)

**What it does**:
- Optional cleanup of old data
- Currently just logs old completions
- Can be enabled to delete data older than 1 year

## Testing the Scheduler

### Method 1: Check Scheduler Status

```bash
# Start server
uvicorn app.main:app --reload

# Check scheduler status
curl http://localhost:8000/scheduler/status
```

**Response**:
```json
{
  "running": true,
  "jobs": [
    {
      "id": "reminder_notifications",
      "name": "Send reminder notifications",
      "next_run": "2024-01-15 10:31:00"
    },
    {
      "id": "reset_streaks",
      "name": "Reset broken streaks",
      "next_run": "2024-01-16 00:00:00"
    },
    {
      "id": "streak_warnings",
      "name": "Send streak warnings",
      "next_run": "2024-01-15 20:00:00"
    }
  ]
}
```

### Method 2: Manually Trigger Jobs

```bash
# Trigger reminder check
curl -X POST http://localhost:8000/scheduler/trigger/reminders

# Trigger streak reset
curl -X POST http://localhost:8000/scheduler/trigger/streak_reset

# Trigger streak warnings
curl -X POST http://localhost:8000/scheduler/trigger/streak_warnings
```

### Method 3: Watch Server Logs

Start the server and watch the logs:

```bash
uvicorn app.main:app --reload
```

You'll see:
```
INFO:     Starting Habit Tracker API...
INFO:     Scheduled: Reminder notifications (every minute)
INFO:     Scheduled: Reset broken streaks (daily at midnight)
INFO:     Scheduled: Streak warnings (daily at 8 PM)
INFO:     Scheduled: Data cleanup (weekly on Sunday at 2 AM)
INFO:     ✓ Scheduler started successfully
INFO:     ✓ Application started successfully
```

Every minute:
```
INFO:     Found 0 due reminders
```

Or if reminders are due:
```
INFO:     Found 2 due reminders
INFO:     Reminder: 'Morning Exercise' for user abc-123 at 08:00:00
INFO:     Reminder: 'Read Book' for user abc-123 at 08:00:00
```

### Method 4: Run Automated Tests

```bash
# Run scheduler tests
pytest app/tests/test_scheduler.py -v

# Expected output:
# test_scheduler.py::TestReminderNotifications::test_reminder_creation PASSED
# test_scheduler.py::TestStreakReset::test_streak_reset_broken_streak PASSED
# test_scheduler.py::TestStreakWarnings::test_streak_warnings_no_errors PASSED
```

## Testing Reminders End-to-End

### 1. Create a Test Reminder

```bash
# Login and get token
TOKEN="your_access_token"

# Create a habit
HABIT_ID=$(curl -X POST "http://localhost:8000/habits" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name":"Test Habit","frequency":"daily"}' \
  | jq -r '.id')

# Create reminder for 1 minute from now
# Get current time + 1 minute
CURRENT_HOUR=$(date +%H)
CURRENT_MINUTE=$(date +%M)
NEXT_MINUTE=$((CURRENT_MINUTE + 1))

curl -X POST "http://localhost:8000/reminders/habits/$HABIT_ID/reminders" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d "{
    \"time\": \"$CURRENT_HOUR:$NEXT_MINUTE:00\",
    \"days_of_week\": [0,1,2,3,4,5,6],
    \"is_enabled\": true
  }"
```

### 2. Wait and Check Logs

Wait 1 minute and check the server logs. You should see:
```
INFO:     Found 1 due reminders
INFO:     Reminder: 'Test Habit' for user abc-123 at 10:31:00
```

## Testing Streak Reset

### 1. Create Habit with Old Streak

```python
import requests
from datetime import date, timedelta

BASE_URL = "http://localhost:8000"
TOKEN = "your_access_token"
headers = {"Authorization": f"Bearer {TOKEN}"}

# Create habit
response = requests.post(f"{BASE_URL}/habits", 
    headers=headers,
    json={"name": "Test Streak", "frequency": "daily"}
)
habit_id = response.json()["id"]

# Mark complete 3 days ago (to create old streak)
three_days_ago = (date.today() - timedelta(days=3)).isoformat()
requests.post(
    f"{BASE_URL}/tracking/habits/{habit_id}/complete",
    headers=headers,
    json={"completed_at": three_days_ago}
)

# Check stats - should have streak of 1
response = requests.get(
    f"{BASE_URL}/analytics/habits/{habit_id}/stats",
    headers=headers
)
print(response.json())  # current_streak should be 1
```

### 2. Trigger Streak Reset

```bash
# Manually trigger reset
curl -X POST http://localhost:8000/scheduler/trigger/streak_reset
```

### 3. Check Logs

```
INFO:     Manually triggering streak reset...
INFO:     Breaking streak for habit 'Test Streak' (was 1 days)
INFO:     Reset 1 broken streaks
```

### 4. Verify Streak is Reset

```python
# Check stats again
response = requests.get(
    f"{BASE_URL}/analytics/habits/{habit_id}/stats",
    headers=headers
)
print(response.json())  # current_streak should now be 0
```

## Testing Streak Warnings

### 1. Create Habit with Active Streak

```python
# Create habit
response = requests.post(f"{BASE_URL}/habits", 
    headers=headers,
    json={"name": "Warning Test", "frequency": "daily"}
)
habit_id = response.json()["id"]

# Mark complete yesterday (creates streak)
yesterday = (date.today() - timedelta(days=1)).isoformat()
requests.post(
    f"{BASE_URL}/tracking/habits/{habit_id}/complete",
    headers=headers,
    json={"completed_at": yesterday}
)

# Don't complete today!
```

### 2. Trigger Warning Check

```bash
curl -X POST http://localhost:8000/scheduler/trigger/streak_warnings
```

### 3. Check Logs

```
INFO:     Manually triggering streak warnings...
INFO:     Warning: 'Warning Test' not completed today (streak: 1 days)
INFO:     Sent 1 streak warnings
```

## Scheduler Configuration

### Changing Schedule Times

Edit `app/core/scheduler.py`:

```python
# Change reminder check interval (default: every minute)
scheduler.add_job(
    send_reminder_notifications,
    trigger='interval',
    minutes=5,  # Change to 5 minutes
    ...
)

# Change streak reset time (default: midnight)
scheduler.add_job(
    check_and_reset_streaks,
    trigger=CronTrigger(hour=1, minute=0),  # Change to 1 AM
    ...
)

# Change warning time (default: 8 PM)
scheduler.add_job(
    send_streak_warnings,
    trigger=CronTrigger(hour=19, minute=0),  # Change to 7 PM
    ...
)
```

### Disabling Jobs

Comment out jobs you don't want:

```python
# Disable data cleanup
# scheduler.add_job(
#     cleanup_old_data,
#     ...
# )
```

## Implementing Push Notifications

The scheduler is ready for push notifications. To implement:

### 1. Install Firebase Admin SDK

```bash
pip install firebase-admin
```

### 2. Add to `app/core/notifications.py`

```python
import firebase_admin
from firebase_admin import credentials, messaging

# Initialize Firebase
cred = credentials.Certificate("path/to/serviceAccountKey.json")
firebase_admin.initialize_app(cred)

def send_push_notification(user_id: str, title: str, body: str):
    """Send push notification to user's device"""
    # Get user's FCM token from database
    # token = get_user_fcm_token(user_id)
    
    message = messaging.Message(
        notification=messaging.Notification(
            title=title,
            body=body
        ),
        token=token
    )
    
    response = messaging.send(message)
    return response
```

### 3. Update Scheduler

```python
# In send_reminder_notifications()
from ..core.notifications import send_push_notification

if habit:
    send_push_notification(
        str(habit.user_id),
        f"Reminder: {habit.name}",
        f"Time to complete your habit!"
    )
```

## Production Considerations

### 1. Timezone Handling

Currently uses server timezone. For user-specific timezones:

```python
from pytz import timezone

def check_and_reset_streaks():
    # Get all users
    users = db.query(User).all()
    
    for user in users:
        # Convert to user's timezone
        user_tz = timezone(user.timezone)
        user_now = datetime.now(user_tz)
        
        # Check if it's midnight in user's timezone
        if user_now.hour == 0 and user_now.minute == 0:
            # Reset streaks for this user
            pass
```

### 2. Error Handling

All jobs have try-except blocks to prevent crashes:

```python
try:
    # Job logic
    pass
except Exception as e:
    logger.error(f"Error in job: {e}")
    # Job continues running
```

### 3. Monitoring

Add monitoring for production:

```python
# Track job execution
from prometheus_client import Counter

job_executions = Counter('scheduler_job_executions', 'Job executions', ['job_name'])
job_errors = Counter('scheduler_job_errors', 'Job errors', ['job_name'])

def send_reminder_notifications():
    job_executions.labels(job_name='reminders').inc()
    try:
        # Job logic
        pass
    except Exception as e:
        job_errors.labels(job_name='reminders').inc()
        raise
```

## Troubleshooting

### Scheduler Not Starting

**Check logs**:
```
INFO:     ✓ Scheduler started successfully
```

If not present, check for errors in startup.

### Jobs Not Running

**Check status**:
```bash
curl http://localhost:8000/scheduler/status
```

Verify `"running": true` and jobs are listed.

### Reminders Not Firing

1. Check reminder is enabled
2. Check time matches exactly (hour and minute)
3. Check day_of_week includes today
4. Check server logs for "Found X due reminders"

### Streaks Not Resetting

1. Manually trigger: `POST /scheduler/trigger/streak_reset`
2. Check logs for "Breaking streak" messages
3. Verify habit was not completed yesterday

## Summary

The scheduler provides:
- ✅ Automated reminder checks
- ✅ Automatic streak management
- ✅ Warning notifications
- ✅ Optional data cleanup
- ✅ Manual trigger endpoints for testing
- ✅ Status monitoring
- ✅ Comprehensive logging

Ready for production with push notification integration!
