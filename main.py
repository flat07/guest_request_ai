from fastapi import FastAPI
from app.api import tickets



app = FastAPI(title="Guest Request AI")

app.include_router(tickets.router)

@app.get("/")
def root():
    return {"message": "API is running"}