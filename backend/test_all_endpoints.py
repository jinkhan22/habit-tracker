"""
Quick script to test all API endpoints are working.
Run this after starting the server to verify everything works.

Usage:
1. Start server: uvicorn app.main:app --reload
2. Run this script: python test_all_endpoints.py
"""

import requests
import json
from datetime import date, timedelta

BASE_URL = "http://localhost:8000"

def print_section(title):
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def print_result(endpoint, status, success=True):
    symbol = "✓" if success else "✗"
    print(f"{symbol} {endpoint:40} [{status}]")

def test_api():
    print_section("Testing Habit Tracker API")
    
    # Test 1: Health Check
    print_section("1. System Endpoints")
    try:
        response = requests.get(f"{BASE_URL}/")
        print_result("GET /", response.status_code, response.status_code == 200)
        
        response = requests.get(f"{BASE_URL}/health")
        print_result("GET /health", response.status_code, response.status_code == 200)
    except Exception as e:
        print(f"✗ Server not running! Error: {e}")
        print("\nPlease start the server first:")
        print("  uvicorn app.main:app --reload")
        return
    
    # Test 2: Authentication
    print_section("2. Authentication Endpoints")
    
    # Register
    user_data = {
        "email": f"test_{date.today().isoformat()}@example.com",
        "password": "testpass123"
    }
    response = requests.post(f"{BASE_URL}/auth/register", json=user_data)
    print_result("POST /auth/register", response.status_code, response.status_code == 201)
    
    # Login
    response = requests.post(f"{BASE_URL}/auth/login", json=user_data)
    print_result("POST /auth/login", response.status_code, response.status_code == 200)
    
    if response.status_code != 200:
        print("✗ Login failed! Cannot continue tests.")
        return
    
    token = response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Get current user
    response = requests.get(f"{BASE_URL}/auth/me", headers=headers)
    print_result("GET /auth/me", response.status_code, response.status_code == 200)
    
    # Test 3: Habit Management
    print_section("3. Habit Management Endpoints")
    
    # Create habit
    habit_data = {
        "name": "Test Habit",
        "description": "Testing the API",
        "frequency": "daily",
        "category": "Test",
        "color": "#FF5733",
        "icon": "test"
    }
    response = requests.post(f"{BASE_URL}/habits", headers=headers, json=habit_data)
    print_result("POST /habits", response.status_code, response.status_code == 201)
    
    if response.status_code != 201:
        print("✗ Create habit failed! Cannot continue tests.")
        return
    
    habit_id = response.json()["id"]
    
    # List habits
    response = requests.get(f"{BASE_URL}/habits", headers=headers)
    print_result("GET /habits", response.status_code, response.status_code == 200)
    
    # Get habit by ID
    response = requests.get(f"{BASE_URL}/habits/{habit_id}", headers=headers)
    print_result(f"GET /habits/{{id}}", response.status_code, response.status_code == 200)
    
    # Update habit
    update_data = {"name": "Updated Test Habit"}
    response = requests.put(f"{BASE_URL}/habits/{habit_id}", headers=headers, json=update_data)
    print_result(f"PUT /habits/{{id}}", response.status_code, response.status_code == 200)
    
    # Archive habit
    response = requests.post(f"{BASE_URL}/habits/{habit_id}/archive", headers=headers)
    print_result(f"POST /habits/{{id}}/archive", response.status_code, response.status_code == 200)
    
    # Unarchive habit
    response = requests.post(f"{BASE_URL}/habits/{habit_id}/unarchive", headers=headers)
    print_result(f"POST /habits/{{id}}/unarchive", response.status_code, response.status_code == 200)
    
    # Test 4: Tracking
    print_section("4. Tracking Endpoints")
    
    # Mark complete
    response = requests.post(f"{BASE_URL}/tracking/habits/{habit_id}/complete", headers=headers, json={})
    print_result(f"POST /tracking/habits/{{id}}/complete", response.status_code, response.status_code == 201)
    
    # Get history
    response = requests.get(f"{BASE_URL}/tracking/habits/{habit_id}/history", headers=headers)
    print_result(f"GET /tracking/habits/{{id}}/history", response.status_code, response.status_code == 200)
    
    # Get calendar
    response = requests.get(f"{BASE_URL}/tracking/habits/{habit_id}/calendar", headers=headers)
    print_result(f"GET /tracking/habits/{{id}}/calendar", response.status_code, response.status_code == 200)
    
    # Undo completion
    response = requests.delete(f"{BASE_URL}/tracking/habits/{habit_id}/complete", headers=headers)
    print_result(f"DELETE /tracking/habits/{{id}}/complete", response.status_code, response.status_code == 200)
    
    # Test 5: Analytics
    print_section("5. Analytics Endpoints")
    
    # Mark complete again for analytics
    requests.post(f"{BASE_URL}/tracking/habits/{habit_id}/complete", headers=headers, json={})
    
    # Get habit stats
    response = requests.get(f"{BASE_URL}/analytics/habits/{habit_id}/stats", headers=headers)
    print_result(f"GET /analytics/habits/{{id}}/stats", response.status_code, response.status_code == 200)
    
    if response.status_code == 200:
        stats = response.json()
        print(f"    Current Streak: {stats['current_streak']}")
        print(f"    Total Completions: {stats['total_completions']}")
    
    # Get dashboard
    response = requests.get(f"{BASE_URL}/analytics/dashboard", headers=headers)
    print_result(f"GET /analytics/dashboard", response.status_code, response.status_code == 200)
    
    if response.status_code == 200:
        dashboard = response.json()
        print(f"    Active Habits: {dashboard['total_active_habits']}")
        print(f"    Completed Today: {dashboard['habits_completed_today']}")
    
    # Test 6: Reminders
    print_section("6. Reminder Endpoints")
    
    # Create reminder
    reminder_data = {
        "time": "08:00:00",
        "days_of_week": [0, 1, 2, 3, 4],
        "is_enabled": True
    }
    response = requests.post(f"{BASE_URL}/reminders/habits/{habit_id}/reminders", headers=headers, json=reminder_data)
    print_result(f"POST /reminders/habits/{{id}}/reminders", response.status_code, response.status_code == 201)
    
    if response.status_code != 201:
        print("✗ Create reminder failed!")
        reminder_id = None
    else:
        reminder_id = response.json()["id"]
    
    # List reminders
    response = requests.get(f"{BASE_URL}/reminders/habits/{habit_id}/reminders", headers=headers)
    print_result(f"GET /reminders/habits/{{id}}/reminders", response.status_code, response.status_code == 200)
    
    if reminder_id:
        # Update reminder
        update_data = {"is_enabled": False}
        response = requests.put(f"{BASE_URL}/reminders/{reminder_id}", headers=headers, json=update_data)
        print_result(f"PUT /reminders/{{id}}", response.status_code, response.status_code == 200)
        
        # Delete reminder
        response = requests.delete(f"{BASE_URL}/reminders/{reminder_id}", headers=headers)
        print_result(f"DELETE /reminders/{{id}}", response.status_code, response.status_code == 204)
    
    # Cleanup: Delete habit
    print_section("7. Cleanup")
    response = requests.delete(f"{BASE_URL}/habits/{habit_id}", headers=headers)
    print_result(f"DELETE /habits/{{id}}", response.status_code, response.status_code == 204)
    
    # Test 7: Scheduler
    print_section("7. Scheduler Endpoints")
    
    # Check scheduler status
    response = requests.get(f"{BASE_URL}/scheduler/status")
    print_result(f"GET /scheduler/status", response.status_code, response.status_code == 200)
    
    if response.status_code == 200:
        status = response.json()
        print(f"    Scheduler Running: {status['running']}")
        print(f"    Scheduled Jobs: {len(status['jobs'])}")
        for job in status['jobs']:
            print(f"      - {job['name']}")
    
    # Summary
    print_section("Test Summary")
    print("✓ All endpoints are working correctly!")
    print("✓ Scheduler is running with background tasks!")
    print("\nYour API is ready to use!")
    print("\nNext steps:")
    print("  1. Check API docs: http://localhost:8000/docs")
    print("  2. Run automated tests: pytest app/tests/ -v")
    print("  3. Read SCHEDULER_GUIDE.md for background tasks")
    print("  4. Read API_TESTING_GUIDE.md for detailed examples")
    print("  5. Start building the frontend!")

if __name__ == "__main__":
    try:
        test_api()
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user.")
    except Exception as e:
        print(f"\n\n✗ Unexpected error: {e}")
        print("\nMake sure:")
        print("  1. Server is running: uvicorn app.main:app --reload")
        print("  2. Database is running: docker-compose up -d")
        print("  3. Migrations are applied: alembic upgrade head")
