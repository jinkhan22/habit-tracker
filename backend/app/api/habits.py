from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
import uuid
from ..core.database import get_db
from ..core.dependencies import get_current_user
from ..schemas.habit import HabitCreate, HabitUpdate, HabitResponse
from ..crud import crud_habit
from ..models.user import User

router = APIRouter(prefix="/habits", tags=["Habits"])


@router.post("", response_model=HabitResponse, status_code=status.HTTP_201_CREATED)
def create_habit(
    habit: HabitCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new habit for the current user"""
    new_habit = crud_habit.create_habit(db, habit, current_user.id)
    return new_habit


@router.get("", response_model=List[HabitResponse])
def list_habits(
    archived: Optional[bool] = Query(None, description="Filter by archived status"),
    category: Optional[str] = Query(None, description="Filter by category"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all habits for the current user with optional filters"""
    habits = crud_habit.get_habits_by_user(
        db,
        user_id=current_user.id,
        archived=archived,
        category=category
    )
    return habits


@router.get("/{habit_id}", response_model=HabitResponse)
def get_habit(
    habit_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific habit by ID"""
    habit = crud_habit.get_habit_by_id(db, habit_id, current_user.id)
    if not habit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Habit not found"
        )
    return habit


@router.put("/{habit_id}", response_model=HabitResponse)
def update_habit(
    habit_id: uuid.UUID,
    habit_update: HabitUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update a habit"""
    updated_habit = crud_habit.update_habit(
        db,
        habit_id=habit_id,
        user_id=current_user.id,
        habit_update=habit_update
    )
    if not updated_habit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Habit not found"
        )
    return updated_habit


@router.delete("/{habit_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_habit(
    habit_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a habit"""
    success = crud_habit.delete_habit(db, habit_id, current_user.id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Habit not found"
        )
    return None


@router.post("/{habit_id}/archive", response_model=HabitResponse)
def archive_habit(
    habit_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Archive a habit"""
    habit_update = HabitUpdate(is_archived=True)
    updated_habit = crud_habit.update_habit(
        db,
        habit_id=habit_id,
        user_id=current_user.id,
        habit_update=habit_update
    )
    if not updated_habit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Habit not found"
        )
    return updated_habit


@router.post("/{habit_id}/unarchive", response_model=HabitResponse)
def unarchive_habit(
    habit_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Unarchive a habit"""
    habit_update = HabitUpdate(is_archived=False)
    updated_habit = crud_habit.update_habit(
        db,
        habit_id=habit_id,
        user_id=current_user.id,
        habit_update=habit_update
    )
    if not updated_habit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Habit not found"
        )
    return updated_habit
