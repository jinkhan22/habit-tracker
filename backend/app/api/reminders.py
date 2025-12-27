from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import uuid
from ..core.database import get_db
from ..core.dependencies import get_current_user
from ..schemas.reminder import ReminderCreate, ReminderUpdate, ReminderResponse
from ..crud import crud_habit, crud_reminder
from ..models.user import User

router = APIRouter(prefix="/reminders", tags=["Reminders"])


@router.post("/habits/{habit_id}/reminders", response_model=ReminderResponse, status_code=status.HTTP_201_CREATED)
def create_reminder(
    habit_id: uuid.UUID,
    reminder: ReminderCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a reminder for a habit"""
    # Verify habit belongs to user
    habit = crud_habit.get_habit_by_id(db, habit_id, current_user.id)
    if not habit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Habit not found"
        )
    
    new_reminder = crud_reminder.create_reminder(db, reminder, habit_id)
    return new_reminder


@router.get("/habits/{habit_id}/reminders", response_model=List[ReminderResponse])
def list_reminders(
    habit_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all reminders for a habit"""
    # Verify habit belongs to user
    habit = crud_habit.get_habit_by_id(db, habit_id, current_user.id)
    if not habit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Habit not found"
        )
    
    reminders = crud_reminder.get_reminders_by_habit(db, habit_id)
    return reminders


@router.put("/{reminder_id}", response_model=ReminderResponse)
def update_reminder(
    reminder_id: uuid.UUID,
    reminder_update: ReminderUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update a reminder"""
    # Get reminder and verify ownership through habit
    db_reminder = crud_reminder.get_reminder_by_id(db, reminder_id)
    if not db_reminder:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Reminder not found"
        )
    
    # Verify habit belongs to user
    habit = crud_habit.get_habit_by_id(db, db_reminder.habit_id, current_user.id)
    if not habit:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this reminder"
        )
    
    updated_reminder = crud_reminder.update_reminder(db, reminder_id, reminder_update)
    return updated_reminder


@router.delete("/{reminder_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_reminder(
    reminder_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a reminder"""
    # Get reminder and verify ownership through habit
    db_reminder = crud_reminder.get_reminder_by_id(db, reminder_id)
    if not db_reminder:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Reminder not found"
        )
    
    # Verify habit belongs to user
    habit = crud_habit.get_habit_by_id(db, db_reminder.habit_id, current_user.id)
    if not habit:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this reminder"
        )
    
    crud_reminder.delete_reminder(db, reminder_id)
    return None
