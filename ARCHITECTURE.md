# Habit Tracker - Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     FRONTEND (Future)                        │
│                   React Native Mobile App                    │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │  Login   │  │   Home   │  │ Analytics│  │ Settings │   │
│  │  Screen  │  │  Screen  │  │  Screen  │  │  Screen  │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
└─────────────────────────────────────────────────────────────┘
                            │
                            │ HTTP/REST API
                            │ JWT Authentication
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    BACKEND (Current) ✅                      │
│                      FastAPI Server                          │
│  ┌──────────────────────────────────────────────────────┐  │
│  │                   API Layer                           │  │
│  │  ┌────────┐  ┌────────┐  ┌────────┐  ┌────────┐    │  │
│  │  │  Auth  │  │ Habits │  │Tracking│  │Analytics│    │  │
│  │  │  /auth │  │/habits │  │/track  │  │/analytics│   │  │
│  │  └────────┘  └────────┘  └────────┘  └────────┘    │  │
│  └──────────────────────────────────────────────────────┘  │
│                            │                                 │
│  ┌──────────────────────────────────────────────────────┐  │
│  │                  Business Logic                       │  │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐          │  │
│  │  │   CRUD   │  │ Security │  │  Streak  │          │  │
│  │  │Operations│  │JWT/Hash  │  │Calculator│          │  │
│  │  └──────────┘  └──────────┘  └──────────┘          │  │
│  └──────────────────────────────────────────────────────┘  │
│                            │                                 │
│  ┌──────────────────────────────────────────────────────┐  │
│  │                  Data Layer                           │  │
│  │  ┌──────────────────────────────────────────────┐   │  │
│  │  │         SQLAlchemy ORM Models                 │   │  │
│  │  │  User │ Habit │ Completion │ Streak │ Reminder│   │  │
│  │  └──────────────────────────────────────────────┘   │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            │
                            │ SQL Queries
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                       DATABASE                               │
│                    PostgreSQL 15                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Tables: users, habits, completions, streaks,        │  │
│  │          reminders                                    │  │
│  │  Relationships: Foreign keys, cascading deletes      │  │
│  │  Indexes: Email, user_id, habit_id, dates           │  │
│  └──────────────────────────────────────────────────────┘  │
│                    (Docker Container)                        │
└─────────────────────────────────────────────────────────────┘
```

## Database Schema

```
┌─────────────────┐
│     USERS       │
├─────────────────┤
│ id (PK)         │◄─────┐
│ email (unique)  │      │
│ hashed_password │      │
│ is_active       │      │
│ is_verified     │      │
│ timezone        │      │
│ created_at      │      │
│ updated_at      │      │
└─────────────────┘      │
                         │
                         │ user_id (FK)
                         │
┌─────────────────┐      │
│     HABITS      │      │
├─────────────────┤      │
│ id (PK)         │◄─────┤
│ user_id (FK)    │──────┘
│ name            │
│ description     │
│ frequency       │
│ category        │
│ color           │
│ icon            │
│ is_archived     │
│ created_at      │
└─────────────────┘
        │
        │ habit_id (FK)
        │
        ├──────────────────────┬──────────────────────┐
        │                      │                      │
        ▼                      ▼                      ▼
┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
│  COMPLETIONS    │  │    STREAKS      │  │   REMINDERS     │
├─────────────────┤  ├─────────────────┤  ├─────────────────┤
│ id (PK)         │  │ id (PK)         │  │ id (PK)         │
│ habit_id (FK)   │  │ habit_id (FK)   │  │ habit_id (FK)   │
│ completed_at    │  │ current_streak  │  │ time            │
│ note            │  │ longest_streak  │  │ days_of_week    │
│ mood            │  │ last_completed  │  │ is_enabled      │
│ created_at      │  │ updated_at      │  └─────────────────┘
└─────────────────┘  └─────────────────┘
```

## Request Flow

### Example: Mark Habit Complete

```
1. Mobile App
   │
   │ POST /habits/{id}/complete
   │ Authorization: Bearer <token>
   │
   ▼
2. FastAPI Router (tracking.py)
   │
   │ Validate JWT token
   │ Extract user_id
   │
   ▼
3. CRUD Layer (crud_completion.py)
   │
   │ Check if already completed
   │ Create completion record
   │
   ▼
4. Streak Calculator (crud_streak.py)
   │
   │ Get or create streak
   │ Calculate consecutive days
   │ Update current_streak
   │ Update longest_streak if needed
   │
   ▼
5. Database (PostgreSQL)
   │
   │ INSERT INTO completions
   │ UPDATE streaks
   │ COMMIT transaction
   │
   ▼
6. Response
   │
   │ Return completion + updated streak
   │ Status: 201 Created
   │
   ▼
7. Mobile App
   │
   │ Update UI
   │ Show confetti animation
   │ Display new streak count
```

## Authentication Flow

```
┌──────────────┐
│  Register    │
│              │
│ POST /auth/  │
│   register   │
└──────┬───────┘
       │
       │ 1. Validate email format
       │ 2. Check email not exists
       │ 3. Hash password (bcrypt)
       │ 4. Create user record
       │
       ▼
┌──────────────┐
│  User Created│
└──────────────┘

┌──────────────┐
│    Login     │
│              │
│ POST /auth/  │
│    login     │
└──────┬───────┘
       │
       │ 1. Find user by email
       │ 2. Verify password
       │ 3. Generate access token (30 min)
       │ 4. Generate refresh token (7 days)
       │
       ▼
┌──────────────┐
│ Return Tokens│
└──────────────┘

┌──────────────┐
│ Authenticated│
│   Request    │
│              │
│ GET /auth/me │
│ Bearer token │
└──────┬───────┘
       │
       │ 1. Extract token from header
       │ 2. Decode JWT
       │ 3. Verify signature
       │ 4. Check expiration
       │ 5. Load user from DB
       │
       ▼
┌──────────────┐
│ Return User  │
└──────────────┘
```

## Technology Stack

### Backend (Current)
- **Framework**: FastAPI 0.109.0
- **Database**: PostgreSQL 15
- **ORM**: SQLAlchemy 2.0
- **Migrations**: Alembic 1.13
- **Authentication**: JWT (python-jose)
- **Password Hashing**: bcrypt (passlib)
- **Validation**: Pydantic 2.5
- **Server**: Uvicorn (ASGI)
- **Container**: Docker

### Frontend (Planned)
- **Framework**: React Native (Expo)
- **State Management**: Redux Toolkit
- **Navigation**: React Navigation
- **HTTP Client**: Axios
- **UI Library**: React Native Paper
- **Charts**: react-native-chart-kit
- **Notifications**: Expo Notifications

## Security Features

✅ **Password Security**
- Bcrypt hashing with salt
- Never store plain passwords
- Minimum password requirements

✅ **JWT Authentication**
- Short-lived access tokens (30 min)
- Long-lived refresh tokens (7 days)
- Token type validation
- Signature verification

✅ **API Security**
- CORS configuration
- SQL injection protection (ORM)
- Input validation (Pydantic)
- Authentication middleware

✅ **Database Security**
- Connection pooling
- Prepared statements
- Foreign key constraints
- Unique constraints

## Scalability Considerations

### Current Setup
- Connection pooling (10 connections, 20 overflow)
- Indexed columns (email, user_id, dates)
- Efficient queries with ORM
- Stateless authentication (JWT)

### Future Enhancements
- Redis for caching
- Background job queue (Celery)
- Rate limiting
- Database read replicas
- CDN for static assets
- Horizontal scaling with load balancer

## Development Workflow

```
1. Write Code
   │
   ▼
2. Create Migration
   alembic revision --autogenerate
   │
   ▼
3. Review Migration
   Check alembic/versions/*.py
   │
   ▼
4. Apply Migration
   alembic upgrade head
   │
   ▼
5. Test Locally
   uvicorn app.main:app --reload
   │
   ▼
6. Write Tests
   pytest tests/
   │
   ▼
7. Commit & Push
   git commit -m "Feature"
   │
   ▼
8. Deploy
   Railway/Render auto-deploy
```

## File Organization

```
backend/
├── app/
│   ├── api/              # 🔵 API Endpoints (Routes)
│   │   └── auth.py       # Authentication routes
│   │
│   ├── core/             # 🟢 Core Configuration
│   │   ├── config.py     # Environment settings
│   │   ├── database.py   # DB connection
│   │   ├── security.py   # JWT & hashing
│   │   └── dependencies.py # FastAPI dependencies
│   │
│   ├── crud/             # 🟡 Database Operations
│   │   ├── crud_user.py
│   │   ├── crud_habit.py
│   │   ├── crud_completion.py
│   │   └── crud_streak.py
│   │
│   ├── models/           # 🔴 Database Models (Tables)
│   │   ├── user.py
│   │   ├── habit.py
│   │   ├── completion.py
│   │   ├── streak.py
│   │   └── reminder.py
│   │
│   ├── schemas/          # 🟣 Request/Response Schemas
│   │   ├── user.py
│   │   ├── habit.py
│   │   ├── completion.py
│   │   └── reminder.py
│   │
│   └── main.py           # 🚀 FastAPI Application
│
├── alembic/              # Database Migrations
├── tests/                # Unit & Integration Tests
└── docker-compose.yml    # PostgreSQL Container
```

## Key Design Decisions

1. **UUID Primary Keys**: Better for distributed systems, no sequential leaks
2. **Timezone Support**: Store user timezone for accurate streak calculations
3. **Soft Deletes**: Archive habits instead of deleting (is_archived flag)
4. **Unique Constraints**: Prevent duplicate completions on same date
5. **Cascade Deletes**: Remove related data when parent is deleted
6. **Separate Streak Table**: Optimize streak queries, avoid recalculation
7. **JWT Tokens**: Stateless authentication, scalable
8. **Pydantic Validation**: Type safety and automatic API docs

This architecture provides a solid, scalable foundation for the habit tracker app! 🏗️
