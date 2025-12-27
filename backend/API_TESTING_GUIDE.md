# API Testing Guide

## Quick Start

After starting the server (`uvicorn app.main:app --reload`), visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Complete API Endpoint Reference

### Authentication Endpoints

#### 1. Register User
```http
POST /auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepass123"
}
```

**Response (201)**:
```json
{
  "id": "uuid",
  "email": "user@example.com",
  "is_active": true,
  "is_verified": false,
  "timezone": "UTC",
  "created_at": "2024-01-01T00:00:00Z"
}
```

#### 2. Login
```http
POST /auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepass123"
}
```

**Response (200)**:
```json
{
  "access_token": "eyJ...",
  "refresh_token": "eyJ...",
  "token_type": "bearer"
}
```

#### 3. Refresh Token
```http
POST /auth/refresh
Content-Type: application/json

{
  "refresh_token": "eyJ..."
}
```

#### 4. Get Current User
```http
GET /auth/me
Authorization: Bearer <access_token>
```

---

### Habit Management Endpoints

#### 1. Create Habit
```http
POST /habits
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "name": "Morning Exercise",
  "description": "30 minutes of cardio",
  "frequency": "daily",
  "category": "Health",
  "color": "#FF5733",
  "icon": "fitness"
}
```

**Response (201)**:
```json
{
  "id": "uuid",
  "user_id": "uuid",
  "name": "Morning Exercise",
  "description": "30 minutes of cardio",
  "frequency": "daily",
  "category": "Health",
  "color": "#FF5733",
  "icon": "fitness",
  "is_archived": false,
  "created_at": "2024-01-01T00:00:00Z"
}
```

#### 2. List Habits
```http
GET /habits
Authorization: Bearer <access_token>

# With filters:
GET /habits?archived=false
GET /habits?category=Health
GET /habits?archived=false&category=Health
```

#### 3. Get Habit by ID
```http
GET /habits/{habit_id}
Authorization: Bearer <access_token>
```

#### 4. Update Habit
```http
PUT /habits/{habit_id}
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "name": "Updated Name",
  "color": "#00FF00"
}
```

#### 5. Archive Habit
```http
POST /habits/{habit_id}/archive
Authorization: Bearer <access_token>
```

#### 6. Unarchive Habit
```http
POST /habits/{habit_id}/unarchive
Authorization: Bearer <access_token>
```

#### 7. Delete Habit
```http
DELETE /habits/{habit_id}
Authorization: Bearer <access_token>
```

**Response (204)**: No content

---

### Tracking Endpoints

#### 1. Mark Habit Complete (Today)
```http
POST /tracking/habits/{habit_id}/complete
Authorization: Bearer <access_token>
Content-Type: application/json

{}
```

#### 2. Mark Habit Complete (Specific Date)
```http
POST /tracking/habits/{habit_id}/complete
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "completed_at": "2024-01-15",
  "note": "Felt great!",
  "mood": "happy"
}
```

**Response (201)**:
```json
{
  "id": "uuid",
  "habit_id": "uuid",
  "completed_at": "2024-01-15",
  "note": "Felt great!",
  "mood": "happy",
  "created_at": "2024-01-15T10:30:00Z"
}
```

#### 3. Undo Completion (Today)
```http
DELETE /tracking/habits/{habit_id}/complete
Authorization: Bearer <access_token>
```

#### 4. Undo Completion (Specific Date)
```http
DELETE /tracking/habits/{habit_id}/complete?completed_date=2024-01-15
Authorization: Bearer <access_token>
```

#### 5. Get Completion History
```http
GET /tracking/habits/{habit_id}/history
Authorization: Bearer <access_token>

# With pagination:
GET /tracking/habits/{habit_id}/history?limit=50&offset=0
```

**Response (200)**:
```json
[
  {
    "id": "uuid",
    "habit_id": "uuid",
    "completed_at": "2024-01-15",
    "note": "Felt great!",
    "mood": "happy",
    "created_at": "2024-01-15T10:30:00Z"
  }
]
```

#### 6. Get Calendar View
```http
GET /tracking/habits/{habit_id}/calendar
Authorization: Bearer <access_token>

# For specific month:
GET /tracking/habits/{habit_id}/calendar?year=2024&month=1
```

**Response (200)**:
```json
{
  "year": 2024,
  "month": 1,
  "completions": [
    {
      "date": "2024-01-15",
      "note": "Felt great!",
      "mood": "happy"
    }
  ],
  "total_completions": 15,
  "days_in_month": 31
}
```

---

### Analytics Endpoints

#### 1. Get Habit Statistics
```http
GET /analytics/habits/{habit_id}/stats
Authorization: Bearer <access_token>
```

**Response (200)**:
```json
{
  "habit_id": "uuid",
  "habit_name": "Morning Exercise",
  "total_completions": 45,
  "completion_rate": 75.5,
  "current_streak": 7,
  "longest_streak": 21,
  "best_day_of_week": "Monday"
}
```

#### 2. Get Dashboard Data
```http
GET /analytics/dashboard
Authorization: Bearer <access_token>
```

**Response (200)**:
```json
{
  "total_active_habits": 5,
  "total_archived_habits": 2,
  "overall_completion_rate": 68.5,
  "habits_completed_today": 3,
  "current_week_completions": 18,
  "weekly_chart_data": [
    {"date": "2024-01-15", "completions": 3},
    {"date": "2024-01-16", "completions": 4}
  ],
  "top_habits": [
    {
      "id": "uuid",
      "name": "Morning Exercise",
      "completion_rate": 85.5,
      "color": "#FF5733"
    }
  ]
}
```

---

### Reminder Endpoints

#### 1. Create Reminder
```http
POST /reminders/habits/{habit_id}/reminders
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "time": "08:00:00",
  "days_of_week": [0, 1, 2, 3, 4],
  "is_enabled": true
}
```

**Note**: `days_of_week` uses 0=Monday, 6=Sunday

**Response (201)**:
```json
{
  "id": "uuid",
  "habit_id": "uuid",
  "time": "08:00:00",
  "days_of_week": [0, 1, 2, 3, 4],
  "is_enabled": true
}
```

#### 2. List Reminders for Habit
```http
GET /reminders/habits/{habit_id}/reminders
Authorization: Bearer <access_token>
```

#### 3. Update Reminder
```http
PUT /reminders/{reminder_id}
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "time": "09:00:00",
  "is_enabled": false
}
```

#### 4. Delete Reminder
```http
DELETE /reminders/{reminder_id}
Authorization: Bearer <access_token>
```

**Response (204)**: No content

---

## Testing with cURL

### 1. Register and Login
```bash
# Register
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"testpass123"}'

# Login
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"testpass123"}'

# Save the access_token from response
TOKEN="your_access_token_here"
```

### 2. Create and Track a Habit
```bash
# Create habit
curl -X POST "http://localhost:8000/habits" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name":"Morning Run","frequency":"daily","category":"Health"}'

# Save the habit ID from response
HABIT_ID="your_habit_id_here"

# Mark complete
curl -X POST "http://localhost:8000/tracking/habits/$HABIT_ID/complete" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{}'

# Get stats
curl -X GET "http://localhost:8000/analytics/habits/$HABIT_ID/stats" \
  -H "Authorization: Bearer $TOKEN"
```

---

## Testing with Python

```python
import requests

BASE_URL = "http://localhost:8000"

# Register and login
response = requests.post(f"{BASE_URL}/auth/register", json={
    "email": "test@example.com",
    "password": "testpass123"
})

response = requests.post(f"{BASE_URL}/auth/login", json={
    "email": "test@example.com",
    "password": "testpass123"
})
token = response.json()["access_token"]

headers = {"Authorization": f"Bearer {token}"}

# Create habit
response = requests.post(f"{BASE_URL}/habits", 
    headers=headers,
    json={"name": "Morning Run", "frequency": "daily"}
)
habit_id = response.json()["id"]

# Mark complete
response = requests.post(
    f"{BASE_URL}/tracking/habits/{habit_id}/complete",
    headers=headers,
    json={}
)

# Get dashboard
response = requests.get(f"{BASE_URL}/analytics/dashboard", headers=headers)
print(response.json())
```

---

## Running Automated Tests

```bash
# Install test dependencies
pip install pytest pytest-cov httpx

# Run all tests
pytest app/tests/ -v

# Run with coverage
pytest app/tests/ --cov=app --cov-report=html

# Run specific test class
pytest app/tests/test_api.py::TestHabits -v

# Run specific test
pytest app/tests/test_api.py::TestHabits::test_create_habit -v
```

---

## Common Response Codes

- **200 OK**: Successful GET, PUT, DELETE
- **201 Created**: Successful POST (resource created)
- **204 No Content**: Successful DELETE (no response body)
- **400 Bad Request**: Invalid input data
- **401 Unauthorized**: Missing or invalid token
- **403 Forbidden**: Valid token but insufficient permissions
- **404 Not Found**: Resource doesn't exist
- **422 Unprocessable Entity**: Validation error

---

## Tips for Testing

1. **Use Swagger UI** for interactive testing: http://localhost:8000/docs
2. **Authorize once**: Click "Authorize" button and paste your token
3. **Test in order**: Register → Login → Create Habit → Track → Analytics
4. **Check streak logic**: Mark complete for consecutive days
5. **Test filters**: Try different query parameters
6. **Test edge cases**: Invalid IDs, missing fields, etc.

---

## Example Testing Flow

```
1. Register user
2. Login and get token
3. Create 3 habits
4. Mark 2 habits complete today
5. Check dashboard (should show 2/3 completed)
6. Get habit stats
7. Create reminder for one habit
8. Archive one habit
9. List habits (should show 2 active, 1 archived)
10. Get calendar view
```

This flow tests all major functionality!
