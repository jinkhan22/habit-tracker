from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime
import uuid


class CompletionCreate(BaseModel):
    completed_at: Optional[date] = None
    note: Optional[str] = None
    mood: Optional[str] = None


class CompletionResponse(BaseModel):
    id: uuid.UUID
    habit_id: uuid.UUID
    completed_at: date
    note: Optional[str]
    mood: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True
