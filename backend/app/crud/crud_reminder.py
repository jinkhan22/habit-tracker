from sqlalchemy.orm import Session
from typing import List, Optional
import uuid
from ..models.reminder import Reminder
from ..schemas.reminder import ReminderCreate, ReminderUpdate


def create_reminder(db: Session, reminder: ReminderCreate, habit_id: uuid.UUID) -> Reminder:
    db_reminder = Reminder(
        **reminder.model_dump(),
        habit_id=habit_id
    )
    db.add(db_reminder)
    db.commit()
    db.refresh(db_reminder)
    return db_reminder


def get_reminders_by_habit(db: Session, habit_id: uuid.UUID) -> List[Reminder]:
    return db.query(Reminder).filter(Reminder.habit_id == habit_id).all()


def get_reminder_by_id(db: Session, reminder_id: uuid.UUID) -> Optional[Reminder]:
    return db.query(Reminder).filter(Reminder.id == reminder_id).first()


def update_reminder(
    db: Session,
    reminder_id: uuid.UUID,
    reminder_update: ReminderUpdate
) -> Optional[Reminder]:
    db_reminder = get_reminder_by_id(db, reminder_id)
    if not db_reminder:
        return None
    
    update_data = reminder_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_reminder, key, value)
    
    db.commit()
    db.refresh(db_reminder)
    return db_reminder


def delete_reminder(db: Session, reminder_id: uuid.UUID) -> bool:
    db_reminder = get_reminder_by_id(db, reminder_id)
    if not db_reminder:
        return False
    
    db.delete(db_reminder)
    db.commit()
    return True


def get_all_enabled_reminders(db: Session) -> List[Reminder]:
    """Get all enabled reminders across all users"""
    return db.query(Reminder).filter(Reminder.is_enabled == True).all()
