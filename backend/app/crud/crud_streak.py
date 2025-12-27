from sqlalchemy.orm import Session
from typing import Optional
from datetime import date, timedelta
import uuid
from ..models.streak import Streak
from ..models.completion import Completion


def get_or_create_streak(db: Session, habit_id: uuid.UUID) -> Streak:
    streak = db.query(Streak).filter(Streak.habit_id == habit_id).first()
    if not streak:
        streak = Streak(habit_id=habit_id)
        db.add(streak)
        db.commit()
        db.refresh(streak)
    return streak


def update_streak(db: Session, habit_id: uuid.UUID, completed_date: date) -> Streak:
    streak = get_or_create_streak(db, habit_id)
    
    # If first completion
    if streak.last_completed_date is None:
        streak.current_streak = 1
        streak.longest_streak = 1
        streak.last_completed_date = completed_date
    else:
        # Calculate days difference
        days_diff = (completed_date - streak.last_completed_date).days
        
        if days_diff == 1:
            # Consecutive day
            streak.current_streak += 1
            streak.last_completed_date = completed_date
            
            # Update longest streak if needed
            if streak.current_streak > streak.longest_streak:
                streak.longest_streak = streak.current_streak
        elif days_diff == 0:
            # Same day, no change
            pass
        else:
            # Streak broken
            streak.current_streak = 1
            streak.last_completed_date = completed_date
    
    db.commit()
    db.refresh(streak)
    return streak


def recalculate_streak(db: Session, habit_id: uuid.UUID) -> Streak:
    """Recalculate streak from scratch based on all completions"""
    streak = get_or_create_streak(db, habit_id)
    
    # Get all completions ordered by date
    completions = db.query(Completion).filter(
        Completion.habit_id == habit_id
    ).order_by(Completion.completed_at.desc()).all()
    
    if not completions:
        streak.current_streak = 0
        streak.longest_streak = 0
        streak.last_completed_date = None
        db.commit()
        db.refresh(streak)
        return streak
    
    # Calculate current streak
    current_streak = 1
    longest_streak = 1
    last_date = completions[0].completed_at
    
    for i in range(1, len(completions)):
        prev_date = completions[i].completed_at
        days_diff = (last_date - prev_date).days
        
        if days_diff == 1:
            current_streak += 1
            if current_streak > longest_streak:
                longest_streak = current_streak
        else:
            break
        
        last_date = prev_date
    
    # Check all streaks for longest
    temp_streak = 1
    for i in range(1, len(completions)):
        days_diff = (completions[i-1].completed_at - completions[i].completed_at).days
        if days_diff == 1:
            temp_streak += 1
            if temp_streak > longest_streak:
                longest_streak = temp_streak
        else:
            temp_streak = 1
    
    streak.current_streak = current_streak
    streak.longest_streak = longest_streak
    streak.last_completed_date = completions[0].completed_at
    
    db.commit()
    db.refresh(streak)
    return streak


def reset_streak(db: Session, habit_id: uuid.UUID) -> Streak:
    streak = get_or_create_streak(db, habit_id)
    streak.current_streak = 0
    db.commit()
    db.refresh(streak)
    return streak
