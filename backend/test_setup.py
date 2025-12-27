"""
Quick test script to verify the setup is working correctly.
Run this after setting up the database.
"""
import sys
from pathlib import Path

# Add app to path
sys.path.insert(0, str(Path(__file__).parent))

def test_imports():
    """Test that all modules can be imported"""
    print("Testing imports...")
    try:
        from app.core import config, database, security, dependencies
        from app.models import User, Habit, Completion, Streak, Reminder
        from app.schemas import user, habit, completion, reminder
        from app.crud import crud_user, crud_habit, crud_completion, crud_streak
        from app.api import auth
        from app import main
        print("✓ All imports successful!")
        return True
    except Exception as e:
        print(f"✗ Import failed: {e}")
        return False


def test_config():
    """Test configuration loading"""
    print("\nTesting configuration...")
    try:
        from app.core.config import settings
        print(f"✓ Database URL: {settings.DATABASE_URL[:30]}...")
        print(f"✓ Algorithm: {settings.ALGORITHM}")
        print(f"✓ Environment: {settings.ENVIRONMENT}")
        return True
    except Exception as e:
        print(f"✗ Config test failed: {e}")
        return False


def test_security():
    """Test password hashing"""
    print("\nTesting security functions...")
    try:
        from app.core.security import get_password_hash, verify_password
        password = "testpassword123"
        hashed = get_password_hash(password)
        verified = verify_password(password, hashed)
        
        if verified:
            print("✓ Password hashing works!")
            return True
        else:
            print("✗ Password verification failed")
            return False
    except Exception as e:
        print(f"✗ Security test failed: {e}")
        return False


def test_database_connection():
    """Test database connection"""
    print("\nTesting database connection...")
    try:
        from app.core.database import engine
        with engine.connect() as conn:
            print("✓ Database connection successful!")
            return True
    except Exception as e:
        print(f"✗ Database connection failed: {e}")
        print("  Make sure PostgreSQL is running (docker-compose up -d)")
        return False


if __name__ == "__main__":
    print("=" * 50)
    print("Habit Tracker Backend - Setup Verification")
    print("=" * 50)
    
    results = []
    results.append(test_imports())
    results.append(test_config())
    results.append(test_security())
    results.append(test_database_connection())
    
    print("\n" + "=" * 50)
    if all(results):
        print("✓ All tests passed! Setup is complete.")
        print("\nNext steps:")
        print("1. Run migrations: alembic revision --autogenerate -m 'Initial models'")
        print("2. Apply migrations: alembic upgrade head")
        print("3. Start server: uvicorn app.main:app --reload")
    else:
        print("✗ Some tests failed. Please check the errors above.")
    print("=" * 50)
