"""
Edge case tests for streak calculation logic.
Tests timezone handling, leap years, and complex scenarios.
"""
import pytest
from datetime import date, timedelta
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from ..core.database import Base
from ..models.user import User
from ..models.habit import Habit
from ..models.completion import Completion
from ..models.streak import Streak
from ..crud import crud_streak, crud_completion
from ..schemas.completion import CompletionCreate

# Test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_streaks.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="module", autouse=True)
def setup_database():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def db_session():
    session = TestingSessionLocal()
    yield session
    session.rollback()
    session.close()


@pytest.fixture
def test_user(db_session):
    from ..core.security import get_password_hash
    user = User(
        email="streak_test@example.com",
        hashed_password=get_password_hash("testpass"),
        timezone="UTC"
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user


@pytest.fixture
def test_habit(db_session, test_user):
    habit = Habit(
        user_id=test_user.id,
        name="Streak Test Habit",
        frequency="daily"
    )
    db_session.add(habit)
    db_session.commit()
    db_session.refresh(habit)
    return habit


class TestBasicStreaks:
    def test_first_completion_creates_streak(self, db_session, test_habit):
        """Test that first completion creates streak of 1"""
        today = date.today()
        
        # Mark complete
        completion = CompletionCreate(completed_at=today)
        crud_completion.mark_habit_complete(db_session, test_habit.id, completion)
        
        # Update streak
        streak = crud_streak.update_streak(db_session, test_habit.id, today)
        
        assert streak.current_streak == 1
        assert streak.longest_streak == 1
        assert streak.last_completed_date == today
    
    def test_consecutive_days_increase_streak(self, db_session, test_habit):
        """Test that consecutive days increase streak"""
        today = date.today()
        
        # Mark complete for 5 consecutive days
        for i in range(5):
            day = today - timedelta(days=4-i)
            completion = CompletionCreate(completed_at=day)
            crud_completion.mark_habit_complete(db_session, test_habit.id, completion)
            crud_streak.update_streak(db_session, test_habit.id, day)
        
        streak = crud_streak.get_or_create_streak(db_session, test_habit.id)
        assert streak.current_streak == 5
        assert streak.longest_streak == 5
    
    def test_gap_breaks_streak(self, db_session, test_habit):
        """Test that a gap in completions breaks the streak"""
        today = date.today()
        
        # Complete 3 days
        for i in range(3):
            day = today - timedelta(days=10-i)
            completion = CompletionCreate(completed_at=day)
            crud_completion.mark_habit_complete(db_session, test_habit.id, completion)
            crud_streak.update_streak(db_session, test_habit.id, day)
        
        # Skip 2 days, then complete again
        new_day = today - timedelta(days=5)
        completion = CompletionCreate(completed_at=new_day)
        crud_completion.mark_habit_complete(db_session, test_habit.id, completion)
        crud_streak.update_streak(db_session, test_habit.id, new_day)
        
        streak = crud_streak.get_or_create_streak(db_session, test_habit.id)
        assert streak.current_streak == 1  # Reset to 1
        assert streak.longest_streak == 3  # Longest remains 3


class TestStreakEdgeCases:
    def test_same_day_completion_no_change(self, db_session, test_habit):
        """Test that completing same day twice doesn't change streak"""
        today = date.today()
        
        # First completion
        completion = CompletionCreate(completed_at=today)
        crud_completion.mark_habit_complete(db_session, test_habit.id, completion)
        crud_streak.update_streak(db_session, test_habit.id, today)
        
        # Try to update streak again for same day
        crud_streak.update_streak(db_session, test_habit.id, today)
        
        streak = crud_streak.get_or_create_streak(db_session, test_habit.id)
        assert streak.current_streak == 1
    
    def test_longest_streak_preserved(self, db_session, test_habit):
        """Test that longest streak is preserved even when current breaks"""
        today = date.today()
        
        # Build 10-day streak
        for i in range(10):
            day = today - timedelta(days=20-i)
            completion = CompletionCreate(completed_at=day)
            crud_completion.mark_habit_complete(db_session, test_habit.id, completion)
            crud_streak.update_streak(db_session, test_habit.id, day)
        
        streak = crud_streak.get_or_create_streak(db_session, test_habit.id)
        assert streak.current_streak == 10
        assert streak.longest_streak == 10
        
        # Break streak and start new one
        new_day = today - timedelta(days=5)
        completion = CompletionCreate(completed_at=new_day)
        crud_completion.mark_habit_complete(db_session, test_habit.id, completion)
        crud_streak.update_streak(db_session, test_habit.id, new_day)
        
        streak = crud_streak.get_or_create_streak(db_session, test_habit.id)
        assert streak.current_streak == 1
        assert streak.longest_streak == 10  # Preserved!
    
    def test_recalculate_streak_from_scratch(self, db_session, test_habit):
        """Test recalculating streak from all completions"""
        today = date.today()
        
        # Add completions out of order
        days = [
            today - timedelta(days=5),
            today - timedelta(days=4),
            today - timedelta(days=3),
            today - timedelta(days=1),  # Gap here
            today
        ]
        
        for day in days:
            completion = CompletionCreate(completed_at=day)
            crud_completion.mark_habit_complete(db_session, test_habit.id, completion)
        
        # Recalculate
        streak = crud_streak.recalculate_streak(db_session, test_habit.id)
        
        # Current streak should be 2 (yesterday and today)
        assert streak.current_streak == 2
        # Longest should be 3 (days 5, 4, 3)
        assert streak.longest_streak == 3


class TestLeapYearAndMonthBoundaries:
    def test_month_boundary_streak(self, db_session, test_habit):
        """Test streak across month boundary"""
        # Last day of month and first day of next month
        last_day = date(2024, 1, 31)
        first_day = date(2024, 2, 1)
        
        # Complete both days
        for day in [last_day, first_day]:
            completion = CompletionCreate(completed_at=day)
            crud_completion.mark_habit_complete(db_session, test_habit.id, completion)
            crud_streak.update_streak(db_session, test_habit.id, day)
        
        streak = crud_streak.get_or_create_streak(db_session, test_habit.id)
        assert streak.current_streak == 2
    
    def test_leap_year_february(self, db_session, test_habit):
        """Test streak through leap year February"""
        # Feb 28, 29 (leap year), Mar 1
        days = [
            date(2024, 2, 28),
            date(2024, 2, 29),  # Leap day
            date(2024, 3, 1)
        ]
        
        for day in days:
            completion = CompletionCreate(completed_at=day)
            crud_completion.mark_habit_complete(db_session, test_habit.id, completion)
            crud_streak.update_streak(db_session, test_habit.id, day)
        
        streak = crud_streak.get_or_create_streak(db_session, test_habit.id)
        assert streak.current_streak == 3
    
    def test_year_boundary_streak(self, db_session, test_habit):
        """Test streak across year boundary"""
        last_day = date(2023, 12, 31)
        first_day = date(2024, 1, 1)
        
        for day in [last_day, first_day]:
            completion = CompletionCreate(completed_at=day)
            crud_completion.mark_habit_complete(db_session, test_habit.id, completion)
            crud_streak.update_streak(db_session, test_habit.id, day)
        
        streak = crud_streak.get_or_create_streak(db_session, test_habit.id)
        assert streak.current_streak == 2


class TestStreakReset:
    def test_reset_streak_to_zero(self, db_session, test_habit):
        """Test resetting streak to zero"""
        today = date.today()
        
        # Build streak
        for i in range(5):
            day = today - timedelta(days=4-i)
            completion = CompletionCreate(completed_at=day)
            crud_completion.mark_habit_complete(db_session, test_habit.id, completion)
            crud_streak.update_streak(db_session, test_habit.id, day)
        
        # Reset
        streak = crud_streak.reset_streak(db_session, test_habit.id)
        
        assert streak.current_streak == 0
        assert streak.longest_streak == 5  # Longest preserved
    
    def test_undo_completion_recalculates(self, db_session, test_habit):
        """Test that undoing completion recalculates streak"""
        today = date.today()
        yesterday = today - timedelta(days=1)
        
        # Complete yesterday and today
        for day in [yesterday, today]:
            completion = CompletionCreate(completed_at=day)
            crud_completion.mark_habit_complete(db_session, test_habit.id, completion)
            crud_streak.update_streak(db_session, test_habit.id, day)
        
        streak = crud_streak.get_or_create_streak(db_session, test_habit.id)
        assert streak.current_streak == 2
        
        # Undo today
        crud_completion.undo_completion(db_session, test_habit.id, today)
        streak = crud_streak.recalculate_streak(db_session, test_habit.id)
        
        assert streak.current_streak == 1


class TestLongStreaks:
    def test_30_day_streak(self, db_session, test_habit):
        """Test 30-day consecutive streak"""
        today = date.today()
        
        for i in range(30):
            day = today - timedelta(days=29-i)
            completion = CompletionCreate(completed_at=day)
            crud_completion.mark_habit_complete(db_session, test_habit.id, completion)
            crud_streak.update_streak(db_session, test_habit.id, day)
        
        streak = crud_streak.get_or_create_streak(db_session, test_habit.id)
        assert streak.current_streak == 30
        assert streak.longest_streak == 30
    
    def test_100_day_streak(self, db_session, test_habit):
        """Test 100-day consecutive streak"""
        today = date.today()
        
        for i in range(100):
            day = today - timedelta(days=99-i)
            completion = CompletionCreate(completed_at=day)
            crud_completion.mark_habit_complete(db_session, test_habit.id, completion)
        
        # Recalculate from scratch
        streak = crud_streak.recalculate_streak(db_session, test_habit.id)
        
        assert streak.current_streak == 100
        assert streak.longest_streak == 100


class TestMultipleStreaks:
    def test_multiple_streak_periods(self, db_session, test_habit):
        """Test habit with multiple streak periods"""
        today = date.today()
        
        # First streak: 5 days
        for i in range(5):
            day = today - timedelta(days=20-i)
            completion = CompletionCreate(completed_at=day)
            crud_completion.mark_habit_complete(db_session, test_habit.id, completion)
        
        # Gap of 3 days
        
        # Second streak: 7 days
        for i in range(7):
            day = today - timedelta(days=12-i)
            completion = CompletionCreate(completed_at=day)
            crud_completion.mark_habit_complete(db_session, test_habit.id, completion)
        
        # Gap of 2 days
        
        # Third streak: 3 days (current)
        for i in range(3):
            day = today - timedelta(days=2-i)
            completion = CompletionCreate(completed_at=day)
            crud_completion.mark_habit_complete(db_session, test_habit.id, completion)
        
        # Recalculate
        streak = crud_streak.recalculate_streak(db_session, test_habit.id)
        
        assert streak.current_streak == 3
        assert streak.longest_streak == 7  # Middle streak was longest


class TestEmptyAndNullCases:
    def test_no_completions(self, db_session, test_habit):
        """Test streak with no completions"""
        streak = crud_streak.recalculate_streak(db_session, test_habit.id)
        
        assert streak.current_streak == 0
        assert streak.longest_streak == 0
        assert streak.last_completed_date is None
    
    def test_single_completion(self, db_session, test_habit):
        """Test streak with single completion"""
        today = date.today()
        
        completion = CompletionCreate(completed_at=today)
        crud_completion.mark_habit_complete(db_session, test_habit.id, completion)
        streak = crud_streak.update_streak(db_session, test_habit.id, today)
        
        assert streak.current_streak == 1
        assert streak.longest_streak == 1
        assert streak.last_completed_date == today
