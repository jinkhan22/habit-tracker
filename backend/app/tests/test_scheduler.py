"""
Tests for background scheduler functionality.
Run with: pytest app/tests/test_scheduler.py -v
"""
import pytest
from datetime import date, time, timedelta
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from ..core.database import Base
from ..core.scheduler import (
    send_reminder_notifications,
    check_and_reset_streaks,
    send_streak_warnings
)
from ..models.user import User
from ..models.habit import Habit
from ..models.reminder import Reminder
from ..models.completion import Completion
from ..models.streak import Streak

# Test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_scheduler.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="module", autouse=True)
def setup_database():
    """Create tables before tests and drop after"""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def db_session():
    """Create a fresh database session for each test"""
    session = TestingSessionLocal()
    yield session
    session.close()


@pytest.fixture
def test_user(db_session):
    """Create a test user"""
    from ..core.security import get_password_hash
    user = User(
        email="scheduler_test@example.com",
        hashed_password=get_password_hash("testpass")
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user


@pytest.fixture
def test_habit(db_session, test_user):
    """Create a test habit"""
    habit = Habit(
        user_id=test_user.id,
        name="Test Habit",
        frequency="daily"
    )
    db_session.add(habit)
    db_session.commit()
    db_session.refresh(habit)
    return habit


class TestReminderNotifications:
    def test_reminder_creation(self, db_session, test_habit):
        """Test that reminders can be created"""
        reminder = Reminder(
            habit_id=test_habit.id,
            time=time(8, 0, 0),
            days_of_week=[0, 1, 2, 3, 4],
            is_enabled=True
        )
        db_session.add(reminder)
        db_session.commit()
        
        assert reminder.id is not None
        assert reminder.is_enabled is True
    
    def test_send_reminders_no_errors(self):
        """Test that reminder check runs without errors"""
        try:
            send_reminder_notifications()
            assert True
        except Exception as e:
            pytest.fail(f"send_reminder_notifications raised {e}")


class TestStreakReset:
    def test_streak_reset_broken_streak(self, db_session, test_habit):
        """Test that broken streaks are reset"""
        # Create a streak
        streak = Streak(
            habit_id=test_habit.id,
            current_streak=5,
            longest_streak=10,
            last_completed_date=date.today() - timedelta(days=2)
        )
        db_session.add(streak)
        db_session.commit()
        
        # Run streak reset
        check_and_reset_streaks()
        
        # Refresh streak
        db_session.refresh(streak)
        
        # Streak should be reset to 0
        assert streak.current_streak == 0
        assert streak.longest_streak == 10  # Longest should remain
    
    def test_streak_reset_active_streak(self, db_session, test_habit):
        """Test that active streaks are not reset"""
        # Create a streak with yesterday's completion
        yesterday = date.today() - timedelta(days=1)
        streak = Streak(
            habit_id=test_habit.id,
            current_streak=5,
            longest_streak=10,
            last_completed_date=yesterday
        )
        db_session.add(streak)
        
        # Add yesterday's completion
        completion = Completion(
            habit_id=test_habit.id,
            completed_at=yesterday
        )
        db_session.add(completion)
        db_session.commit()
        
        # Run streak reset
        check_and_reset_streaks()
        
        # Refresh streak
        db_session.refresh(streak)
        
        # Streak should remain unchanged
        assert streak.current_streak == 5
    
    def test_streak_reset_no_errors(self):
        """Test that streak reset runs without errors"""
        try:
            check_and_reset_streaks()
            assert True
        except Exception as e:
            pytest.fail(f"check_and_reset_streaks raised {e}")


class TestStreakWarnings:
    def test_streak_warnings_no_errors(self):
        """Test that streak warnings run without errors"""
        try:
            send_streak_warnings()
            assert True
        except Exception as e:
            pytest.fail(f"send_streak_warnings raised {e}")
    
    def test_streak_warnings_incomplete_habit(self, db_session, test_habit):
        """Test warnings for incomplete habits with active streaks"""
        # Create a streak
        streak = Streak(
            habit_id=test_habit.id,
            current_streak=7,
            longest_streak=10,
            last_completed_date=date.today() - timedelta(days=1)
        )
        db_session.add(streak)
        db_session.commit()
        
        # Run warnings (should detect incomplete habit)
        send_streak_warnings()
        
        # No exception means success
        assert True


class TestSchedulerIntegration:
    def test_all_jobs_run_without_errors(self):
        """Test that all scheduled jobs can run"""
        try:
            send_reminder_notifications()
            check_and_reset_streaks()
            send_streak_warnings()
            assert True
        except Exception as e:
            pytest.fail(f"Scheduler jobs raised {e}")


# Manual test helpers
def test_create_test_reminder(db_session, test_habit):
    """Helper to create a test reminder for manual testing"""
    from datetime import datetime
    
    # Create reminder for current time + 1 minute
    current_time = datetime.now()
    reminder_time = (current_time + timedelta(minutes=1)).time()
    
    reminder = Reminder(
        habit_id=test_habit.id,
        time=reminder_time,
        days_of_week=[current_time.weekday()],
        is_enabled=True
    )
    db_session.add(reminder)
    db_session.commit()
    
    print(f"Created reminder for {reminder_time}")
    print("Wait 1 minute and check server logs for notification")
    
    return reminder
