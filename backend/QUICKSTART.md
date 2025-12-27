# Quick Start Guide

## Automated Setup (Windows)

Run the setup script:
```cmd
setup.bat
```

This will:
- Create virtual environment
- Install dependencies
- Create .env file
- Start PostgreSQL with Docker

## Manual Setup

### 1. Create and activate virtual environment
```cmd
python -m venv venv
venv\Scripts\activate
```

### 2. Install dependencies
```cmd
pip install -r requirements.txt
```

### 3. Start PostgreSQL
```cmd
docker-compose up -d
```

### 4. Configure environment
```cmd
copy .env.example .env
```

Edit `.env` and generate a secure SECRET_KEY:
```python
# In Python:
import secrets
print(secrets.token_urlsafe(32))
```

### 5. Run database migrations
```cmd
alembic revision --autogenerate -m "Initial models"
alembic upgrade head
```

### 6. Start the server
```cmd
uvicorn app.main:app --reload
```

## Testing the API

Visit http://localhost:8000/docs for interactive API documentation.

### Test Registration
```bash
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"test@example.com\",\"password\":\"testpass123\"}"
```

### Test Login
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"test@example.com\",\"password\":\"testpass123\"}"
```

## Useful Commands

### Check database status
```cmd
docker-compose ps
```

### View database logs
```cmd
docker-compose logs postgres
```

### Stop database
```cmd
docker-compose down
```

### Reset database (WARNING: Deletes all data)
```cmd
docker-compose down -v
docker-compose up -d
alembic upgrade head
```

## Troubleshooting

### Port 5432 already in use
If you have PostgreSQL installed locally, either:
1. Stop the local PostgreSQL service
2. Change the port in docker-compose.yml (e.g., "5433:5432")

### Import errors
Make sure you're in the backend directory and virtual environment is activated.

### Alembic can't find models
Check that alembic/env.py imports all models correctly.
