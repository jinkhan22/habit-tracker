from pydantic import BaseModel
from typing import List, Dict
import uuid


class HabitStats(BaseModel):
    habit_id: uuid.UUID
    habit_name: str
    total_completions: int
    completion_rate: float
    current_streak: int
    longest_streak: int
    best_day_of_week: str


class WeeklyData(BaseModel):
    date: str
    completions: int


class DashboardData(BaseModel):
    total_active_habits: int
    total_archived_habits: int
    overall_completion_rate: float
    habits_completed_today: int
    current_week_completions: int
    weekly_chart_data: List[WeeklyData]
    top_habits: List[Dict]
