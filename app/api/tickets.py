# app/core/tickets.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Optional

from app.core.ml import classify_ticket
from app.db.deps import get_db
from app.db.models import Ticket
from app.schemas.ticket import TicketCreate, TicketResponse, TicketUpdate

router = APIRouter(prefix="/tickets", tags=["Tickets"])


@router.get("/", response_model=list[TicketResponse])
def list_tickets(
    department: Optional[str] = None,
    status: Optional[str] = None,
    page: int = 1,
    page_size: int = 10,
    db: Session = Depends(get_db)
):
    query = db.query(Ticket)

    # Apply filters only if provided
    if department:
        query = query.filter(Ticket.department == department)

    if status:
        query = query.filter(Ticket.status == status)

    # Always order by latest
    query = query.order_by(Ticket.created_at.desc())

    # Pagination
    offset = (page - 1) * page_size
    tickets = query.offset(offset).limit(page_size).all()

    return tickets


@router.post("/", response_model=TicketResponse)
def create_ticket(payload: TicketCreate, db: Session = Depends(get_db)):
    result = classify_ticket(payload.message)
    print("DEBUG ### result", result)

    ticket = Ticket(
        message=payload.message,
        department=result["department"],
        confidence=result["confidence"],
    )
    print("DEBUG ### ticket", ticket)

    db.add(ticket)
    db.commit()
    db.refresh(ticket)

    return ticket




@router.patch("/{ticket_id}", response_model=TicketResponse)
def update_ticket(
    ticket_id: int,
    payload: TicketUpdate,
    db: Session = Depends(get_db)
):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()

    if not ticket:
        return {"error": "Ticket not found"}

    ticket.status = payload.status

    db.commit()
    db.refresh(ticket)

    return ticket
