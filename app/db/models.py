# app/core/models.py
from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from app.db.session import Base

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True)
    message = Column(String)
    department = Column(String)
    confidence = Column(Float)
    status = Column(String, default="open")
    created_at = Column(DateTime(timezone=True), server_default=func.now())