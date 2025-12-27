# 🚀 Getting Started with Habit Tracker

## What We've Built

A solid backend foundation for your habit tracking app with:
- ✅ FastAPI REST API
- ✅ PostgreSQL database with Docker
- ✅ JWT authentication
- ✅ Complete database models
- ✅ CRUD operations
- ✅ Streak calculation logic
- ✅ Database migrations with Alembic

## Quick Start (5 minutes)

### 1. Navigate to backend
```cmd
cd backend
```

### 2. Run automated setup
```cmd
setup.bat
```

This will:
- Create Python virtual environment
- Install all dependencies
- Create `.env` configuration file
- Start PostgreSQL with Docker

### 3. Generate a secure SECRET_KEY
```cmd
python generate_secret_key.py
```

Copy the output and paste it into your `.env` file.

### 4. Run database migrations
```cmd
alembic revision --autogenerate -m "Initial models"
alembic upgrade head
```

### 5. Verify setup
```cmd
python test_setup.py
```

You should see all tests pass ✓

### 6. Start the server
```cmd
uvicorn app.main:app --reload
```

### 7. Test the API
Open your browser to: http://localhost:8000/docs

You'll see interactive API documentation where you can:
- Register a new user
- Login and get JWT tokens
- Test authenticated endpoints

## Testing the Authentication Flow

### 1. Register a User
```bash
POST http://localhost:8000/auth/register
{
  "email": "test@example.com",
  "password": "securepassword123"
}
```

### 2. Login
```bash
POST http://localhost:8000/auth/login
{
  "email": "test@example.com",
  "password": "securepassword123"
}
```

You'll receive:
```json
{
  "access_token": "eyJ...",
  "refresh_token": "eyJ...",
  "token_type": "bearer"
}
```

### 3. Get Current User
```bash
GET http://localhost:8000/auth/me
Authorization: Bearer <your_access_token>
```

## Project Structure

```
habit-tracker/
├── backend/                    # ✅ COMPLETE
│   ├── app/
│   │   ├── api/               # API endpoints
│   │   ├── core/              # Configuration
│   │   ├── crud/              # Database operations
│   │   ├── models/            # Database models
│   │   ├── schemas/           # Request/response schemas
│   │   └── main.py            # FastAPI app
│   ├── alembic/               # Database migrations
│   ├── docker-compose.yml     # PostgreSQL setup
│   └── requirements.txt       # Dependencies
│
├── frontend/                   # 🔜 NEXT PHASE
│   └── (React Native app)
│
└── PROJECT_STATUS.md          # Detailed progress tracker
```

## What's Working Right Now

1. **User Registration & Authentication**
   - Email/password registration
   - Secure password hashing
   - JWT token generation
   - Token refresh mechanism

2. **Database Models**
   - Users with timezone support
   - Habits with categories, colors, icons
   - Completions with notes and mood
   - Streaks with automatic calculation
   - Reminders with scheduling

3. **CRUD Operations**
   - User management
   - Habit CRUD
   - Completion tracking
   - Streak updates

4. **Development Environment**
   - Docker for PostgreSQL
   - Hot reload with uvicorn
   - API documentation
   - Database migrations

## Next Steps

Now that the foundation is solid, you can:

1. **Continue Backend Development** (Steps 8-14)
   - Build Habit Management API
   - Build Tracking API
   - Build Analytics API
   - Add background tasks
   - Write tests

2. **Start Frontend Development** (Steps 15-29)
   - Initialize React Native project
   - Build authentication screens
   - Create habit tracking UI
   - Add analytics dashboard

3. **Deploy** (Steps 30-40)
   - Deploy backend to Railway/Render
   - Build mobile apps
   - Submit to app stores

## Useful Commands

### Database
```cmd
# Start PostgreSQL
docker-compose up -d

# Stop PostgreSQL
docker-compose down

# View logs
docker-compose logs -f postgres

# Reset database (WARNING: deletes all data)
docker-compose down -v
docker-compose up -d
alembic upgrade head
```

### Development
```cmd
# Activate virtual environment
venv\Scripts\activate

# Install new package
pip install package-name
pip freeze > requirements.txt

# Create migration
alembic revision --autogenerate -m "Description"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1

# Start server with auto-reload
uvicorn app.main:app --reload

# Start on different port
uvicorn app.main:app --reload --port 8001
```

## Need Help?

- **API Documentation**: http://localhost:8000/docs
- **Project Status**: See `PROJECT_STATUS.md`
- **Quick Reference**: See `backend/QUICKSTART.md`
- **Troubleshooting**: See `backend/README.md`

## What Makes This Foundation Solid?

✅ **Security First**: JWT tokens, password hashing, SQL injection protection
✅ **Scalable**: Proper separation of concerns, modular architecture
✅ **Type Safe**: Pydantic schemas for validation
✅ **Database Ready**: Migrations, relationships, indexes
✅ **Developer Friendly**: Auto-reload, API docs, clear structure
✅ **Production Ready**: Environment configs, error handling, CORS

You're all set to build an amazing habit tracking app! 🎉
