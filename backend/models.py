from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
from .database import Base

class FortuneRecord(Base):
    __tablename__ = "fortune_records"

    id = Column(Integer, primary_key=True, index=True)
    result = Column(String(20), nullable=False)
    poem = Column(Text, nullable=False)
    details = Column(Text, nullable=False)  # Stored as JSON string
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
