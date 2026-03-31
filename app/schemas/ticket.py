from pydantic import BaseModel
from typing import Optional
from enum import Enum

class TicketCreate(BaseModel):
    message: str


class TicketResponse(BaseModel):
    id: int
    message: str
    department: str
    confidence: float
    status: str

    class Config:
        from_attributes = True  # for SQLAlchemy

class StatusEnum(str, Enum):
    open = "open"
    in_progress = "in_progress"
    done = "done"


class TicketUpdate(BaseModel):
    status: StatusEnum