from pydantic import BaseModel
from typing import Optional, List
from datetime import time
import uuid


class ReminderCreate(BaseModel):
    time: time
    days_of_week: List[int] = []
    is_enabled: bool = True


class ReminderUpdate(BaseModel):
    time: Optional[time] = None
    days_of_week: Optional[List[int]] = None
    is_enabled: Optional[bool] = None


class ReminderResponse(BaseModel):
    id: uuid.UUID
    habit_id: uuid.UUID
    time: time
    days_of_week: List[int]
    is_enabled: bool
    
    class Config:
        from_attributes = True
