# Habit Tracker Backend

FastAPI backend for the Habit Tracker application.

## Setup Instructions

### 1. Create Virtual Environment

```bash
cd backend
python -m venv venv
```

### 2. Activate Virtual Environment

Windows (CMD):
```cmd
venv\Scripts\activate
```

Windows (PowerShell):
```powershell
venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Database

Start PostgreSQL with Docker:
```bash
docker-compose up -d
```

### 5. Configure Environment

Copy the example environment file:
```bash
copy .env.example .env
```

Edit `.env` and update the values (especially SECRET_KEY).

### 6. Initialize Alembic

```bash
alembic init alembic
```

Then edit `alembic.ini` and `alembic/env.py` as needed.

### 7. Run Migrations

```bash
alembic revision --autogenerate -m "Initial models"
alembic upgrade head
```

### 8. Start Development Server

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Project Structure

```
backend/
├── app/
│   ├── api/          # API endpoints
│   ├── core/         # Core configuration
│   ├── crud/         # Database operations
│   ├── models/       # SQLAlchemy models
│   ├── schemas/      # Pydantic schemas
│   └── main.py       # FastAPI app
├── alembic/          # Database migrations
├── requirements.txt
└── docker-compose.yml
```
