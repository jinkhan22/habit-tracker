from sqlalchemy.orm import Session
from sqlalchemy import and_
from typing import List, Optional
from datetime import date, datetime
import uuid
from ..models.completion import Completion
from ..schemas.completion import CompletionCreate


def mark_habit_complete(
    db: Session,
    habit_id: uuid.UUID,
    completion: CompletionCreate
) -> Completion:
    completed_date = completion.completed_at or date.today()
    
    # Check if already completed
    existing = get_completion_for_date(db, habit_id, completed_date)
    if existing:
        return existing
    
    db_completion = Completion(
        habit_id=habit_id,
        completed_at=completed_date,
        note=completion.note,
        mood=completion.mood
    )
    db.add(db_completion)
    db.commit()
    db.refresh(db_completion)
    return db_completion


def undo_completion(db: Session, habit_id: uuid.UUID, completed_date: date) -> bool:
    completion = get_completion_for_date(db, habit_id, completed_date)
    if not completion:
        return False
    
    db.delete(completion)
    db.commit()
    return True


def get_completions_by_habit(
    db: Session,
    habit_id: uuid.UUID,
    limit: int = 100,
    offset: int = 0
) -> List[Completion]:
    return db.query(Completion).filter(
        Completion.habit_id == habit_id
    ).order_by(
        Completion.completed_at.desc()
    ).limit(limit).offset(offset).all()


def get_completion_for_date(
    db: Session,
    habit_id: uuid.UUID,
    completed_date: date
) -> Optional[Completion]:
    return db.query(Completion).filter(
        and_(
            Completion.habit_id == habit_id,
            Completion.completed_at == completed_date
        )
    ).first()
