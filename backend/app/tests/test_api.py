"""
Integration tests for all API endpoints.
Run with: pytest app/tests/test_api.py -v
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import date, timedelta

from ..main import app
from ..core.database import Base, get_db

# Test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Override dependency
def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

# Create test client
client = TestClient(app)


@pytest.fixture(scope="module", autouse=True)
def setup_database():
    """Create tables before tests and drop after"""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def test_user():
    """Create a test user and return credentials"""
    user_data = {
        "email": "test@example.com",
        "password": "testpass123"
    }
    response = client.post("/auth/register", json=user_data)
    assert response.status_code == 201
    return user_data


@pytest.fixture
def auth_headers(test_user):
    """Get authentication headers"""
    response = client.post("/auth/login", json=test_user)
    assert response.status_code == 200
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


class TestAuthentication:
    def test_register_user(self):
        response = client.post("/auth/register", json={
            "email": "newuser@example.com",
            "password": "password123"
        })
        assert response.status_code == 201
        data = response.json()
        assert data["email"] == "newuser@example.com"
        assert "id" in data
    
    def test_register_duplicate_email(self, test_user):
        response = client.post("/auth/register", json=test_user)
        assert response.status_code == 400
    
    def test_login_success(self, test_user):
        response = client.post("/auth/login", json=test_user)
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert "refresh_token" in data
    
    def test_login_wrong_password(self, test_user):
        response = client.post("/auth/login", json={
            "email": test_user["email"],
            "password": "wrongpassword"
        })
        assert response.status_code == 401
    
    def test_get_current_user(self, auth_headers):
        response = client.get("/auth/me", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert "email" in data


class TestHabits:
    def test_create_habit(self, auth_headers):
        habit_data = {
            "name": "Morning Exercise",
            "description": "30 minutes of exercise",
            "frequency": "daily",
            "category": "Health",
            "color": "#FF5733",
            "icon": "fitness"
        }
        response = client.post("/habits", json=habit_data, headers=auth_headers)
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "Morning Exercise"
        assert "id" in data
        return data["id"]
    
    def test_list_habits(self, auth_headers):
        # Create a habit first
        self.test_create_habit(auth_headers)
        
        response = client.get("/habits", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0
    
    def test_get_habit_by_id(self, auth_headers):
        # Create a habit
        habit_id = self.test_create_habit(auth_headers)
        
        response = client.get(f"/habits/{habit_id}", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == habit_id
    
    def test_update_habit(self, auth_headers):
        # Create a habit
        habit_id = self.test_create_habit(auth_headers)
        
        update_data = {"name": "Updated Habit Name"}
        response = client.put(f"/habits/{habit_id}", json=update_data, headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Updated Habit Name"
    
    def test_archive_habit(self, auth_headers):
        # Create a habit
        habit_id = self.test_create_habit(auth_headers)
        
        response = client.post(f"/habits/{habit_id}/archive", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["is_archived"] == True
    
    def test_delete_habit(self, auth_headers):
        # Create a habit
        habit_id = self.test_create_habit(auth_headers)
        
        response = client.delete(f"/habits/{habit_id}", headers=auth_headers)
        assert response.status_code == 204


class TestTracking:
    @pytest.fixture
    def habit_id(self, auth_headers):
        """Create a test habit"""
        habit_data = {
            "name": "Test Habit",
            "frequency": "daily"
        }
        response = client.post("/habits", json=habit_data, headers=auth_headers)
        return response.json()["id"]
    
    def test_mark_complete(self, auth_headers, habit_id):
        response = client.post(
            f"/tracking/habits/{habit_id}/complete",
            json={},
            headers=auth_headers
        )
        assert response.status_code == 201
        data = response.json()
        assert "id" in data
        assert data["habit_id"] == habit_id
    
    def test_undo_completion(self, auth_headers, habit_id):
        # Mark complete first
        client.post(f"/tracking/habits/{habit_id}/complete", json={}, headers=auth_headers)
        
        # Undo
        response = client.delete(
            f"/tracking/habits/{habit_id}/complete",
            headers=auth_headers
        )
        assert response.status_code == 200
    
    def test_get_history(self, auth_headers, habit_id):
        # Mark complete
        client.post(f"/tracking/habits/{habit_id}/complete", json={}, headers=auth_headers)
        
        response = client.get(
            f"/tracking/habits/{habit_id}/history",
            headers=auth_headers
        )
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
    
    def test_get_calendar(self, auth_headers, habit_id):
        response = client.get(
            f"/tracking/habits/{habit_id}/calendar",
            headers=auth_headers
        )
        assert response.status_code == 200
        data = response.json()
        assert "year" in data
        assert "month" in data
        assert "completions" in data


class TestAnalytics:
    @pytest.fixture
    def habit_with_completions(self, auth_headers):
        """Create a habit and mark it complete"""
        habit_data = {"name": "Analytics Test Habit", "frequency": "daily"}
        response = client.post("/habits", json=habit_data, headers=auth_headers)
        habit_id = response.json()["id"]
        
        # Mark complete
        client.post(f"/tracking/habits/{habit_id}/complete", json={}, headers=auth_headers)
        
        return habit_id
    
    def test_get_habit_stats(self, auth_headers, habit_with_completions):
        response = client.get(
            f"/analytics/habits/{habit_with_completions}/stats",
            headers=auth_headers
        )
        assert response.status_code == 200
        data = response.json()
        assert "total_completions" in data
        assert "current_streak" in data
        assert "longest_streak" in data
    
    def test_get_dashboard(self, auth_headers, habit_with_completions):
        response = client.get("/analytics/dashboard", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert "total_active_habits" in data
        assert "overall_completion_rate" in data
        assert "weekly_chart_data" in data


class TestReminders:
    @pytest.fixture
    def habit_id(self, auth_headers):
        """Create a test habit"""
        habit_data = {"name": "Reminder Test Habit"}
        response = client.post("/habits", json=habit_data, headers=auth_headers)
        return response.json()["id"]
    
    def test_create_reminder(self, auth_headers, habit_id):
        reminder_data = {
            "time": "08:00:00",
            "days_of_week": [0, 1, 2, 3, 4],
            "is_enabled": True
        }
        response = client.post(
            f"/reminders/habits/{habit_id}/reminders",
            json=reminder_data,
            headers=auth_headers
        )
        assert response.status_code == 201
        data = response.json()
        assert "id" in data
        return data["id"]
    
    def test_list_reminders(self, auth_headers, habit_id):
        # Create a reminder first
        self.test_create_reminder(auth_headers, habit_id)
        
        response = client.get(
            f"/reminders/habits/{habit_id}/reminders",
            headers=auth_headers
        )
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
    
    def test_update_reminder(self, auth_headers, habit_id):
        # Create a reminder
        reminder_id = self.test_create_reminder(auth_headers, habit_id)
        
        update_data = {"is_enabled": False}
        response = client.put(
            f"/reminders/{reminder_id}",
            json=update_data,
            headers=auth_headers
        )
        assert response.status_code == 200
        data = response.json()
        assert data["is_enabled"] == False
    
    def test_delete_reminder(self, auth_headers, habit_id):
        # Create a reminder
        reminder_id = self.test_create_reminder(auth_headers, habit_id)
        
        response = client.delete(
            f"/reminders/{reminder_id}",
            headers=auth_headers
        )
        assert response.status_code == 204
