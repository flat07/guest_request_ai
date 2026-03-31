# 🧠 Guest Request AI (Guest Request Ticket Classifier)

A **machine‑learning powered FastAPI service** that automatically classifies hotel guest requests into the correct operational department.

Built end‑to‑end by a **solo developer**, designed as a **resume showcase project**, and structured for real‑world scalability.

🔗 GitHub: https://github.com/yourname/guest-request-ai
---

## 📌 Project Vision

Guest Request AI is an intelligent backend system that helps hotels route guest requests instantly and accurately.

### It solves a simple but costly problem:

* Guests send requests in natural language  
* Staff manually read and route each request  
* This causes delays, misrouting, and inconsistent service  

### With Guest Request AI:

* 🧠 ML model reads the request  
* 🏷️ Predicts the correct department  
* ⚡ Stores the ticket with confidence score  
* 📬 Staff receive the right request instantly  

---

## 🧹 Use Case

**Guest request → Auto‑classified → Routed to correct department**

Examples:

| Guest Message | Predicted Department |
|---------------|----------------------|
| “Need towels” | Housekeeping |
| “AC not working” | Engineering |
| “Someone is knocking on my door” | Security |
| “I want to order breakfast” | Food & Beverage |

### Impact

* 🚫 No manual sorting  
* ⚡ Faster response time  
* 🎯 Higher accuracy  
* 🏨 Better guest experience  

---

## 🧱 Tech Stack

* **Backend**: FastAPI  
* **Database**: PostgreSQL  
* **ORM**: SQLAlchemy  
* **Migrations**: Alembic  
* **ML**: HuggingFace Transformers (Zero‑Shot Classification)  
* **Runtime**: `uv`  
* **Environment**: python‑dotenv  

---

## ⚙️ Installation

### 1. Install dependencies

```bash
uv add fastapi uvicorn sqlalchemy psycopg2-binary python-dotenv pydantic transformers torch
uv add alembic
```

---

### 2. Run the app

```bash
uvicorn main:app --reload
```

---




---

## 📁 Project Structure

```
.
├── .env
├── Makefile
├── app
│   ├── api
│   │   └── tickets.py
│   ├── core
│   │   └── ml.py
│   ├── db
│   │   ├── deps.py
│   │   ├── models.py
│   │   ├── seed.py
│   │   └── session.py
│   └── schemas
│       └── ticket.py
├── main.py
└── pyproject.toml


---

## 🌱 Seeding System

Located in:

```
app/db/seed.py
```

Includes:

* Vendors
* Locations
* Departments
* Users
* Groups & Permissions

### Run seed:

```bash
python -m app.db.seed
```

---

## 🚀 Development Roadmap

### ✅ Completed

* [✅] Project structure
* [✅] Models
* [✅] Seeding
* [✅] ML classification pipeline
* [✅] Ticket model + API
* [✅] Pagination + filtering
* [✅] PostgreSQL integration
* [✅] Audit logs
* [✅] Alembic setup

### 🔜 Next Steps
* [x] Admin UI (React)
* [x] Department‑level analytics
* [x] Notification system (email/SMS)
* [x] Model fine‑tuning with real hotel data

---

## 🧑‍💻 Philosophy

* Keep it **simple but scalable**
* Build **real SaaS-ready architecture**
* Avoid over-engineering early
* Focus on **clean domain modeling**

---

## ⚠️ Notes

* This is a **template**, not a finished product
* Optimized for **learning + production evolution**
* Built by a **solo developer mindset**

---

## 🤝 Contribution

Currently a solo project, but structured for future collaboration.

---

## 📄 License

MIT License

---

## 💡 Final Thought

This project is designed to grow into a **full IAM backbone** for:


Build once. Reuse everywhere.
