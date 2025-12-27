from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List
from datetime import date, datetime, timedelta
import uuid
from ..core.database import get_db
from ..core.dependencies import get_current_user
from ..schemas.completion import CompletionCreate, CompletionResponse
from ..crud import crud_habit, crud_completion, crud_streak
from ..models.user import User

router = APIRouter(prefix="/tracking", tags=["Tracking"])


@router.post("/habits/{habit_id}/complete", response_model=CompletionResponse, status_code=status.HTTP_201_CREATED)
def mark_habit_complete(
    habit_id: uuid.UUID,
    completion: CompletionCreate = CompletionCreate(),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Mark a habit as complete for today or a specific date"""
    # Verify habit belongs to user
    habit = crud_habit.get_habit_by_id(db, habit_id, current_user.id)
    if not habit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Habit not found"
        )
    
    # Mark complete
    db_completion = crud_completion.mark_habit_complete(db, habit_id, completion)
    
    # Update streak
    completed_date = completion.completed_at or date.today()
    crud_streak.update_streak(db, habit_id, completed_date)
    
    return db_completion


@router.delete("/habits/{habit_id}/complete")
def undo_completion(
    habit_id: uuid.UUID,
    completed_date: date = Query(default=None, description="Date to undo (defaults to today)"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Undo a habit completion"""
    # Verify habit belongs to user
    habit = crud_habit.get_habit_by_id(db, habit_id, current_user.id)
    if not habit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Habit not found"
        )
    
    # Use today if no date specified
    if completed_date is None:
        completed_date = date.today()
    
    # Undo completion
    success = crud_completion.undo_completion(db, habit_id, completed_date)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No completion found for this date"
        )
    
    # Recalculate streak
    crud_streak.recalculate_streak(db, habit_id)
    
    return {"message": "Completion undone successfully"}


@router.get("/habits/{habit_id}/history", response_model=List[CompletionResponse])
def get_habit_history(
    habit_id: uuid.UUID,
    limit: int = Query(default=100, ge=1, le=365, description="Number of completions to return"),
    offset: int = Query(default=0, ge=0, description="Number of completions to skip"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get completion history for a habit with pagination"""
    # Verify habit belongs to user
    habit = crud_habit.get_habit_by_id(db, habit_id, current_user.id)
    if not habit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Habit not found"
        )
    
    completions = crud_completion.get_completions_by_habit(
        db,
        habit_id=habit_id,
        limit=limit,
        offset=offset
    )
    return completions


@router.get("/habits/{habit_id}/calendar")
def get_habit_calendar(
    habit_id: uuid.UUID,
    year: int = Query(default=None, description="Year (defaults to current year)"),
    month: int = Query(default=None, ge=1, le=12, description="Month (defaults to current month)"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get calendar view of completions for a specific month"""
    # Verify habit belongs to user
    habit = crud_habit.get_habit_by_id(db, habit_id, current_user.id)
    if not habit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Habit not found"
        )
    
    # Use current year/month if not specified
    now = datetime.now()
    if year is None:
        year = now.year
    if month is None:
        month = now.month
    
    # Get first and last day of month
    first_day = date(year, month, 1)
    if month == 12:
        last_day = date(year + 1, 1, 1) - timedelta(days=1)
    else:
        last_day = date(year, month + 1, 1) - timedelta(days=1)
    
    # Get all completions for the month
    completions = crud_completion.get_completions_by_habit(db, habit_id, limit=31)
    
    # Filter completions for the specified month
    month_completions = [
        c for c in completions
        if first_day <= c.completed_at <= last_day
    ]
    
    # Create calendar data
    calendar_data = {
        "year": year,
        "month": month,
        "completions": [
            {
                "date": c.completed_at.isoformat(),
                "note": c.note,
                "mood": c.mood
            }
            for c in month_completions
        ],
        "total_completions": len(month_completions),
        "days_in_month": last_day.day
    }
    
    return calendar_data
