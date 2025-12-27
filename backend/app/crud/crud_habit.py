from sqlalchemy.orm import Session
from typing import List, Optional
import uuid
from ..models.habit import Habit
from ..schemas.habit import HabitCreate, HabitUpdate


def create_habit(db: Session, habit: HabitCreate, user_id: uuid.UUID) -> Habit:
    db_habit = Habit(
        **habit.model_dump(),
        user_id=user_id
    )
    db.add(db_habit)
    db.commit()
    db.refresh(db_habit)
    return db_habit


def get_habits_by_user(
    db: Session,
    user_id: uuid.UUID,
    archived: Optional[bool] = None,
    category: Optional[str] = None
) -> List[Habit]:
    query = db.query(Habit).filter(Habit.user_id == user_id)
    
    if archived is not None:
        query = query.filter(Habit.is_archived == archived)
    
    if category:
        query = query.filter(Habit.category == category)
    
    return query.order_by(Habit.created_at.desc()).all()


def get_habit_by_id(db: Session, habit_id: uuid.UUID, user_id: uuid.UUID) -> Optional[Habit]:
    return db.query(Habit).filter(
        Habit.id == habit_id,
        Habit.user_id == user_id
    ).first()


def update_habit(
    db: Session,
    habit_id: uuid.UUID,
    user_id: uuid.UUID,
    habit_update: HabitUpdate
) -> Optional[Habit]:
    db_habit = get_habit_by_id(db, habit_id, user_id)
    if not db_habit:
        return None
    
    update_data = habit_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_habit, key, value)
    
    db.commit()
    db.refresh(db_habit)
    return db_habit


def delete_habit(db: Session, habit_id: uuid.UUID, user_id: uuid.UUID) -> bool:
    db_habit = get_habit_by_id(db, habit_id, user_id)
    if not db_habit:
        return False
    
    db.delete(db_habit)
    db.commit()
    return True
