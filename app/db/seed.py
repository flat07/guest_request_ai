from app.db.session import SessionLocal
from app.db.models import Ticket

db = SessionLocal()

tickets = [
    {
        "message": "Need extra towels",
        "department": "housekeeping",
        "confidence": 0.98,
        "status": "open"
    },
    {
        "message": "AC is not working",
        "department": "engineering",
        "confidence": 0.95,
        "status": "open"
    },
    {
        "message": "Food delivery to room",
        "department": "food and beverage",
        "confidence": 0.92,
        "status": "in_progress"
    },
]
if db.query(Ticket).count() == 0:
    for t in tickets:
        ticket = Ticket(**t)
        db.add(ticket)

    db.commit()
    db.close()
    print("✅ Seed data inserted")
else:
    print("✅ Seed data inserted")