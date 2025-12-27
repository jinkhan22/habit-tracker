# 🎯 Habit Tracker - Full Stack Application

A comprehensive habit tracking application with FastAPI backend and React Native mobile frontend.

## 📊 Project Status

**Current Phase**: ✅ Backend Foundation Complete (Steps 1-7 of 30)  
**Progress**: 23% Complete  
**Next Phase**: 🚀 Backend API Development (Steps 8-14)

## 🚀 Quick Start

### Get Started in 5 Minutes

```cmd
cd backend
setup.bat
python generate_secret_key.py
```

Copy the SECRET_KEY to `.env`, then:

```cmd
alembic revision --autogenerate -m "Initial models"
alembic upgrade head
python test_setup.py
uvicorn app.main:app --reload
```

Visit: http://localhost:8000/docs

**📖 Detailed Guide**: See [GETTING_STARTED.md](GETTING_STARTED.md)

## 📁 Project Structure

```
habit-tracker/
│
├── 📚 Documentation
│   ├── GETTING_STARTED.md    ⭐ Start here!
│   ├── NEXT_STEPS.md         🎯 Your action plan
│   ├── PROJECT_STATUS.md     📊 Detailed progress
│   └── ARCHITECTURE.md       🏗️ System design
│
├── 🔧 Backend (FastAPI) ✅ COMPLETE
│   ├── app/
│   │   ├── api/              # API endpoints
│   │   │   └── auth.py       # ✅ Authentication
│   │   ├── core/             # Configuration
│   │   │   ├── config.py     # ✅ Settings
│   │   │   ├── database.py   # ✅ DB connection
│   │   │   ├── security.py   # ✅ JWT & hashing
│   │   │   └── dependencies.py # ✅ Auth middleware
│   │   ├── crud/             # Database operations
│   │   │   ├── crud_user.py      # ✅ User CRUD
│   │   │   ├── crud_habit.py     # ✅ Habit CRUD
│   │   │   ├── crud_completion.py # ✅ Tracking
│   │   │   └── crud_streak.py    # ✅ Streak logic
│   │   ├── models/           # Database models
│   │   │   ├── user.py       # ✅ User table
│   │   │   ├── habit.py      # ✅ Habit table
│   │   │   ├── completion.py # ✅ Completion table
│   │   │   ├── streak.py     # ✅ Streak table
│   │   │   └── reminder.py   # ✅ Reminder table
│   │   ├── schemas/          # Request/response schemas
│   │   │   ├── user.py       # ✅ User schemas
│   │   │   ├── habit.py      # ✅ Habit schemas
│   │   │   ├── completion.py # ✅ Completion schemas
│   │   │   └── reminder.py   # ✅ Reminder schemas
│   │   └── main.py           # ✅ FastAPI app
│   ├── alembic/              # ✅ Database migrations
│   ├── docker-compose.yml    # ✅ PostgreSQL setup
│   ├── requirements.txt      # ✅ Dependencies
│   ├── setup.bat            # ✅ Automated setup
│   └── test_setup.py        # ✅ Verification script
│
└── 📱 Frontend (React Native) 🔜 COMING NEXT
    └── (To be created in Steps 15-29)
```

## ✨ What's Built

### ✅ Backend Foundation (Complete)

**Authentication System**
- User registration with email validation
- Login with JWT tokens (access + refresh)
- Password hashing with bcrypt
- Token-based authentication middleware
- Secure token refresh mechanism

**Database Models**
- Users (with timezone support)
- Habits (with categories, colors, icons)
- Completions (with notes and mood tracking)
- Streaks (automatic calculation)
- Reminders (time-based scheduling)

**CRUD Operations**
- User management (create, authenticate, update)
- Habit management (create, read, update, delete, filter)
- Completion tracking (mark complete, undo, history)
- Streak calculation (automatic updates, recalculation)

**Development Tools**
- Docker Compose for PostgreSQL
- Alembic for database migrations
- Automated setup script
- Test verification script
- Comprehensive documentation
- API documentation (Swagger/ReDoc)

### 🔜 Coming Next (Steps 8-14)

- Habit Management API endpoints
- Tracking API with calendar views
- Analytics API with statistics
- Reminders API
- Background task scheduler
- Comprehensive test suite

## 🛠️ Technology Stack

### Backend
- **Framework**: FastAPI 0.109.0
- **Database**: PostgreSQL 15 (Docker)
- **ORM**: SQLAlchemy 2.0
- **Migrations**: Alembic 1.13
- **Authentication**: JWT (python-jose)
- **Password**: bcrypt (passlib)
- **Validation**: Pydantic 2.5
- **Server**: Uvicorn (ASGI)

### Frontend (Planned)
- **Framework**: React Native (Expo)
- **State**: Redux Toolkit
- **Navigation**: React Navigation
- **HTTP**: Axios
- **UI**: React Native Paper
- **Charts**: react-native-chart-kit

## 📖 Documentation

| Document | Purpose |
|----------|---------|
| [GETTING_STARTED.md](GETTING_STARTED.md) | ⭐ Quick start guide - Start here! |
| [NEXT_STEPS.md](NEXT_STEPS.md) | 🎯 Your action plan and next steps |
| [PROJECT_STATUS.md](PROJECT_STATUS.md) | 📊 Detailed progress tracker |
| [ARCHITECTURE.md](ARCHITECTURE.md) | 🏗️ System architecture and design |
| [backend/README.md](backend/README.md) | 🔧 Backend documentation |
| [backend/QUICKSTART.md](backend/QUICKSTART.md) | ⚡ Backend quick reference |

## 🎯 Development Roadmap

### ✅ Phase 1: Backend Foundation (Days 1-7) - COMPLETE
- [x] Project setup and structure
- [x] Database models and migrations
- [x] Authentication system
- [x] CRUD operations
- [x] Streak calculation logic
- [x] Docker setup
- [x] Documentation

### 🚀 Phase 2: Backend API (Days 8-14) - NEXT
- [ ] Habit Management API
- [ ] Tracking API
- [ ] Analytics API
- [ ] Reminders API
- [ ] Background tasks
- [ ] Comprehensive tests

### 📱 Phase 3: Frontend (Days 15-29)
- [ ] React Native setup
- [ ] Authentication screens
- [ ] Home screen with habits
- [ ] Habit detail and calendar
- [ ] Analytics dashboard
- [ ] Settings and profile
- [ ] Notifications
- [ ] Offline mode

### 🚢 Phase 4: Deployment (Days 30-40)
- [ ] Backend deployment (Railway/Render)
- [ ] Production database setup
- [ ] Mobile app builds
- [ ] App Store submission
- [ ] Google Play submission
- [ ] Monitoring and analytics

## 🔥 Key Features

### Current (Backend)
✅ Secure authentication with JWT  
✅ Password hashing and validation  
✅ Database with relationships  
✅ Automatic streak calculation  
✅ Docker-based development  
✅ Database migrations  
✅ API documentation  

### Planned (Full App)
🔜 Daily habit tracking  
🔜 Streak visualization  
🔜 Analytics and insights  
🔜 Custom categories and colors  
🔜 Reminder notifications  
🔜 Calendar heatmap  
🔜 Offline support  
🔜 Data export  

## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- Docker Desktop
- Git

### Installation

1. **Clone the repository**
   ```cmd
   git clone <your-repo>
   cd habit-tracker
   ```

2. **Run automated setup**
   ```cmd
   cd backend
   setup.bat
   ```

3. **Configure environment**
   ```cmd
   python generate_secret_key.py
   ```
   Copy the key to `.env`

4. **Initialize database**
   ```cmd
   alembic revision --autogenerate -m "Initial models"
   alembic upgrade head
   ```

5. **Start the server**
   ```cmd
   uvicorn app.main:app --reload
   ```

6. **Test the API**
   Open http://localhost:8000/docs

**📖 Full Guide**: See [GETTING_STARTED.md](GETTING_STARTED.md)

## 📝 API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get tokens
- `POST /auth/refresh` - Refresh access token
- `GET /auth/me` - Get current user

### Coming Soon
- Habit Management (`/habits`)
- Tracking (`/habits/{id}/complete`)
- Analytics (`/analytics`)
- Reminders (`/reminders`)

## 🧪 Testing

```cmd
# Verify setup
python test_setup.py

# Run tests (when implemented)
pytest

# Run with coverage
pytest --cov=app tests/
```

## 🐛 Troubleshooting

### Port 5432 already in use
```cmd
# Stop local PostgreSQL or change port in docker-compose.yml
docker-compose down
```

### Import errors
```cmd
# Make sure virtual environment is activated
venv\Scripts\activate
```

### Database connection failed
```cmd
# Start PostgreSQL
docker-compose up -d

# Check status
docker-compose ps
```

**More help**: See [backend/QUICKSTART.md](backend/QUICKSTART.md)

## 📊 Project Metrics

- **Lines of Code**: ~1,500+
- **Files Created**: 35+
- **Database Tables**: 5
- **API Endpoints**: 4 (more coming)
- **Test Coverage**: TBD
- **Documentation Pages**: 7

## 🤝 Contributing

This is a learning project following a 30-day development plan. Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Improve documentation

## 📄 License

MIT License - Feel free to use this project for learning or as a template.

## 🎓 Learning Resources

This project demonstrates:
- FastAPI best practices
- SQLAlchemy ORM patterns
- JWT authentication
- Database migrations
- Docker containerization
- RESTful API design
- Pydantic validation
- Project structure

## 🌟 What Makes This Special

✅ **Production-Ready Architecture**: Proper separation of concerns  
✅ **Security First**: JWT, password hashing, SQL injection protection  
✅ **Type Safety**: Pydantic schemas throughout  
✅ **Developer Experience**: Auto-reload, API docs, clear structure  
✅ **Scalable**: Connection pooling, indexes, efficient queries  
✅ **Well Documented**: 7 documentation files, inline comments  
✅ **Easy Setup**: One-command installation with setup.bat  

## 📞 Support

- **Documentation**: Check the docs folder
- **API Docs**: http://localhost:8000/docs
- **Issues**: Create a GitHub issue

## 🎉 Acknowledgments

Built following modern FastAPI and React Native best practices.

---

**Ready to build?** Start with [GETTING_STARTED.md](GETTING_STARTED.md)

**Need the roadmap?** Check [NEXT_STEPS.md](NEXT_STEPS.md)

**Want details?** Read [PROJECT_STATUS.md](PROJECT_STATUS.md)

**Curious about design?** See [ARCHITECTURE.md](ARCHITECTURE.md)

---

