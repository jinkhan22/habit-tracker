import uuid
from sqlalchemy import Column, String, Date, DateTime, ForeignKey, UniqueConstraint, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..core.database import Base


class Completion(Base):
    __tablename__ = "completions"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    habit_id = Column(UUID(as_uuid=True), ForeignKey("habits.id"), nullable=False)
    completed_at = Column(Date, nullable=False, index=True)
    note = Column(Text)
    mood = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    habit = relationship("Habit", back_populates="completions")
    
    __table_args__ = (
        UniqueConstraint('habit_id', 'completed_at', name='unique_habit_completion_date'),
    )
