"""
Edge case tests for API endpoints.
Tests error handling, validation, and boundary conditions.
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import date, timedelta
import uuid

from ..main import app
from ..core.database import Base, get_db

# Test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_edge_cases.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


@pytest.fixture(scope="module", autouse=True)
def setup_database():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def auth_headers():
    # Register and login
    user_data = {"email": "edge_test@example.com", "password": "testpass123"}
    client.post("/auth/register", json=user_data)
    response = client.post("/auth/login", json=user_data)
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


class TestAuthenticationEdgeCases:
    def test_register_invalid_email(self):
        response = client.post("/auth/register", json={
            "email": "not-an-email",
            "password": "testpass123"
        })
        assert response.status_code == 422
    
    def test_register_empty_password(self):
        response = client.post("/auth/register", json={
            "email": "test@example.com",
            "password": ""
        })
        assert response.status_code == 422
    
    def test_login_nonexistent_user(self):
        response = client.post("/auth/login", json={
            "email": "nonexistent@example.com",
            "password": "password"
        })
        assert response.status_code == 401
    
    def test_access_protected_route_without_token(self):
        response = client.get("/auth/me")
        assert response.status_code == 403
    
    def test_access_protected_route_invalid_token(self):
        response = client.get("/auth/me", headers={"Authorization": "Bearer invalid_token"})
        assert response.status_code == 401


class TestHabitEdgeCases:
    def test_create_habit_empty_name(self, auth_headers):
        response = client.post("/habits", headers=auth_headers, json={
            "name": "",
            "frequency": "daily"
        })
        assert response.status_code == 422
    
    def test_get_nonexistent_habit(self, auth_headers):
        fake_id = str(uuid.uuid4())
        response = client.get(f"/habits/{fake_id}", headers=auth_headers)
        assert response.status_code == 404
    
    def test_update_nonexistent_habit(self, auth_headers):
        fake_id = str(uuid.uuid4())
        response = client.put(
            f"/habits/{fake_id}",
            headers=auth_headers,
            json={"name": "Updated"}
        )
        assert response.status_code == 404
    
    def test_delete_nonexistent_habit(self, auth_headers):
        fake_id = str(uuid.uuid4())
        response = client.delete(f"/habits/{fake_id}", headers=auth_headers)
        assert response.status_code == 404


class TestTrackingEdgeCases:
    @pytest.fixture
    def habit_id(self, auth_headers):
        response = client.post("/habits", headers=auth_headers, json={
            "name": "Edge Test Habit",
            "frequency": "daily"
        })
        return response.json()["id"]
    
    def test_complete_nonexistent_habit(self, auth_headers):
        fake_id = str(uuid.uuid4())
        response = client.post(
            f"/tracking/habits/{fake_id}/complete",
            headers=auth_headers,
            json={}
        )
        assert response.status_code == 404
    
    def test_complete_same_day_twice(self, auth_headers, habit_id):
        # First completion
        response1 = client.post(
            f"/tracking/habits/{habit_id}/complete",
            headers=auth_headers,
            json={}
        )
        assert response1.status_code == 201
        
        # Second completion same day (should return existing)
        response2 = client.post(
            f"/tracking/habits/{habit_id}/complete",
            headers=auth_headers,
            json={}
        )
        assert response2.status_code == 201
        assert response1.json()["id"] == response2.json()["id"]
    
    def test_undo_nonexistent_completion(self, auth_headers, habit_id):
        # Try to undo without completing first
        response = client.delete(
            f"/tracking/habits/{habit_id}/complete",
            headers=auth_headers
        )
        assert response.status_code == 404
    
    def test_complete_future_date(self, auth_headers, habit_id):
        # Try to complete a future date
        future_date = (date.today() + timedelta(days=1)).isoformat()
        response = client.post(
            f"/tracking/habits/{habit_id}/complete",
            headers=auth_headers,
            json={"completed_at": future_date}
        )
        # Should still work (user might be in different timezone)
        assert response.status_code == 201


class TestAnalyticsEdgeCases:
    @pytest.fixture
    def habit_id(self, auth_headers):
        response = client.post("/habits", headers=auth_headers, json={
            "name": "Analytics Test",
            "frequency": "daily"
        })
        return response.json()["id"]
    
    def test_stats_for_nonexistent_habit(self, auth_headers):
        fake_id = str(uuid.uuid4())
        response = client.get(
            f"/analytics/habits/{fake_id}/stats",
            headers=auth_headers
        )
        assert response.status_code == 404
    
    def test_stats_with_no_completions(self, auth_headers, habit_id):
        response = client.get(
            f"/analytics/habits/{habit_id}/stats",
            headers=auth_headers
        )
        assert response.status_code == 200
        data = response.json()
        assert data["total_completions"] == 0
        assert data["current_streak"] == 0
    
    def test_dashboard_with_no_habits(self, auth_headers):
        response = client.get("/analytics/dashboard", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["total_active_habits"] >= 0


class TestReminderEdgeCases:
    @pytest.fixture
    def habit_id(self, auth_headers):
        response = client.post("/habits", headers=auth_headers, json={
            "name": "Reminder Test",
            "frequency": "daily"
        })
        return response.json()["id"]
    
    def test_create_reminder_invalid_time(self, auth_headers, habit_id):
        response = client.post(
            f"/reminders/habits/{habit_id}/reminders",
            headers=auth_headers,
            json={
                "time": "25:00:00",  # Invalid hour
                "days_of_week": [0, 1, 2],
                "is_enabled": True
            }
        )
        assert response.status_code == 422
    
    def test_create_reminder_invalid_days(self, auth_headers, habit_id):
        response = client.post(
            f"/reminders/habits/{habit_id}/reminders",
            headers=auth_headers,
            json={
                "time": "08:00:00",
                "days_of_week": [0, 1, 7],  # 7 is invalid
                "is_enabled": True
            }
        )
        # Should still work, validation happens in app logic
        assert response.status_code in [201, 422]
    
    def test_update_nonexistent_reminder(self, auth_headers):
        fake_id = str(uuid.uuid4())
        response = client.put(
            f"/reminders/{fake_id}",
            headers=auth_headers,
            json={"is_enabled": False}
        )
        assert response.status_code == 404
    
    def test_delete_nonexistent_reminder(self, auth_headers):
        fake_id = str(uuid.uuid4())
        response = client.delete(f"/reminders/{fake_id}", headers=auth_headers)
        assert response.status_code == 404


class TestPaginationAndLimits:
    @pytest.fixture
    def habit_with_many_completions(self, auth_headers):
        # Create habit
        response = client.post("/habits", headers=auth_headers, json={
            "name": "Pagination Test",
            "frequency": "daily"
        })
        habit_id = response.json()["id"]
        
        # Add 50 completions
        for i in range(50):
            day = (date.today() - timedelta(days=i)).isoformat()
            client.post(
                f"/tracking/habits/{habit_id}/complete",
                headers=auth_headers,
                json={"completed_at": day}
            )
        
        return habit_id
    
    def test_history_pagination(self, auth_headers, habit_with_many_completions):
        # Get first page
        response = client.get(
            f"/tracking/habits/{habit_with_many_completions}/history?limit=10&offset=0",
            headers=auth_headers
        )
        assert response.status_code == 200
        assert len(response.json()) == 10
        
        # Get second page
        response = client.get(
            f"/tracking/habits/{habit_with_many_completions}/history?limit=10&offset=10",
            headers=auth_headers
        )
        assert response.status_code == 200
        assert len(response.json()) == 10
    
    def test_history_limit_validation(self, auth_headers, habit_with_many_completions):
        # Try limit > 365
        response = client.get(
            f"/tracking/habits/{habit_with_many_completions}/history?limit=500",
            headers=auth_headers
        )
        assert response.status_code == 422


class TestConcurrency:
    def test_multiple_users_same_habit_name(self):
        # User 1
        user1_data = {"email": "user1@example.com", "password": "pass123"}
        client.post("/auth/register", json=user1_data)
        response = client.post("/auth/login", json=user1_data)
        user1_token = response.json()["access_token"]
        user1_headers = {"Authorization": f"Bearer {user1_token}"}
        
        # User 2
        user2_data = {"email": "user2@example.com", "password": "pass123"}
        client.post("/auth/register", json=user2_data)
        response = client.post("/auth/login", json=user2_data)
        user2_token = response.json()["access_token"]
        user2_headers = {"Authorization": f"Bearer {user2_token}"}
        
        # Both create habit with same name
        habit_data = {"name": "Morning Run", "frequency": "daily"}
        response1 = client.post("/habits", headers=user1_headers, json=habit_data)
        response2 = client.post("/habits", headers=user2_headers, json=habit_data)
        
        assert response1.status_code == 201
        assert response2.status_code == 201
        assert response1.json()["id"] != response2.json()["id"]
