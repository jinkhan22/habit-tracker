import uuid
from sqlalchemy import Column, String, Boolean, Time, ForeignKey, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from ..core.database import Base


class Reminder(Base):
    __tablename__ = "reminders"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    habit_id = Column(UUID(as_uuid=True), ForeignKey("habits.id"), nullable=False)
    time = Column(Time, nullable=False)
    days_of_week = Column(JSON, default=list)  # [0,1,2,3,4,5,6] for Mon-Sun
    is_enabled = Column(Boolean, default=True)
    
    # Relationships
    habit = relationship("Habit", back_populates="reminders")
