from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import date, datetime, timedelta
from collections import Counter
import uuid
from ..core.database import get_db
from ..core.dependencies import get_current_user
from ..schemas.analytics import HabitStats, DashboardData, WeeklyData
from ..crud import crud_habit, crud_completion, crud_streak
from ..models.user import User
from ..models.completion import Completion

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/habits/{habit_id}/stats", response_model=HabitStats)
def get_habit_stats(
    habit_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get detailed statistics for a specific habit"""
    # Verify habit belongs to user
    habit = crud_habit.get_habit_by_id(db, habit_id, current_user.id)
    if not habit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Habit not found"
        )
    
    # Get all completions
    completions = crud_completion.get_completions_by_habit(db, habit_id, limit=1000)
    
    # Calculate total completions
    total_completions = len(completions)
    
    # Calculate completion rate (last 30 days)
    thirty_days_ago = date.today() - timedelta(days=30)
    recent_completions = [c for c in completions if c.completed_at >= thirty_days_ago]
    completion_rate = (len(recent_completions) / 30) * 100 if recent_completions else 0
    
    # Get streak data
    streak = crud_streak.get_or_create_streak(db, habit_id)
    
    # Calculate best day of week
    day_names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    if completions:
        weekdays = [c.completed_at.weekday() for c in completions]
        most_common_day = Counter(weekdays).most_common(1)[0][0]
        best_day_of_week = day_names[most_common_day]
    else:
        best_day_of_week = "N/A"
    
    return HabitStats(
        habit_id=habit.id,
        habit_name=habit.name,
        total_completions=total_completions,
        completion_rate=round(completion_rate, 2),
        current_streak=streak.current_streak,
        longest_streak=streak.longest_streak,
        best_day_of_week=best_day_of_week
    )


@router.get("/dashboard", response_model=DashboardData)
def get_dashboard(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get dashboard overview with overall statistics"""
    # Get all habits
    all_habits = crud_habit.get_habits_by_user(db, current_user.id)
    active_habits = [h for h in all_habits if not h.is_archived]
    archived_habits = [h for h in all_habits if h.is_archived]
    
    # Count habits completed today
    today = date.today()
    habits_completed_today = 0
    for habit in active_habits:
        completion = crud_completion.get_completion_for_date(db, habit.id, today)
        if completion:
            habits_completed_today += 1
    
    # Calculate overall completion rate (last 30 days)
    thirty_days_ago = today - timedelta(days=30)
    total_possible = len(active_habits) * 30
    total_completions = 0
    
    for habit in active_habits:
        completions = crud_completion.get_completions_by_habit(db, habit.id, limit=30)
        recent = [c for c in completions if c.completed_at >= thirty_days_ago]
        total_completions += len(recent)
    
    overall_completion_rate = (total_completions / total_possible * 100) if total_possible > 0 else 0
    
    # Get current week completions (last 7 days)
    seven_days_ago = today - timedelta(days=7)
    current_week_completions = 0
    
    for habit in active_habits:
        completions = crud_completion.get_completions_by_habit(db, habit.id, limit=7)
        recent = [c for c in completions if c.completed_at >= seven_days_ago]
        current_week_completions += len(recent)
    
    # Generate weekly chart data (last 7 days)
    weekly_chart_data = []
    for i in range(6, -1, -1):
        day = today - timedelta(days=i)
        day_completions = 0
        
        for habit in active_habits:
            completion = crud_completion.get_completion_for_date(db, habit.id, day)
            if completion:
                day_completions += 1
        
        weekly_chart_data.append(WeeklyData(
            date=day.isoformat(),
            completions=day_completions
        ))
    
    # Get top habits by completion rate
    top_habits = []
    for habit in active_habits[:5]:  # Top 5 habits
        completions = crud_completion.get_completions_by_habit(db, habit.id, limit=30)
        recent = [c for c in completions if c.completed_at >= thirty_days_ago]
        rate = (len(recent) / 30) * 100
        
        top_habits.append({
            "id": str(habit.id),
            "name": habit.name,
            "completion_rate": round(rate, 2),
            "color": habit.color
        })
    
    # Sort by completion rate
    top_habits.sort(key=lambda x: x["completion_rate"], reverse=True)
    
    return DashboardData(
        total_active_habits=len(active_habits),
        total_archived_habits=len(archived_habits),
        overall_completion_rate=round(overall_completion_rate, 2),
        habits_completed_today=habits_completed_today,
        current_week_completions=current_week_completions,
        weekly_chart_data=weekly_chart_data,
        top_habits=top_habits
    )
