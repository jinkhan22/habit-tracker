from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import uuid


class HabitBase(BaseModel):
    name: str
    description: Optional[str] = None
    frequency: str = "daily"
    category: Optional[str] = None
    color: str = "#3B82F6"
    icon: str = "star"


class HabitCreate(HabitBase):
    pass


class HabitUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    frequency: Optional[str] = None
    category: Optional[str] = None
    color: Optional[str] = None
    icon: Optional[str] = None
    is_archived: Optional[bool] = None


class HabitResponse(HabitBase):
    id: uuid.UUID
    user_id: uuid.UUID
    is_archived: bool
    created_at: datetime
    
    class Config:
        from_attributes = True
