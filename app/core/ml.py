# app/core/ml.py
from transformers import pipeline

classifier = pipeline(
    "zero-shot-classification",
    model="typeform/distilbert-base-uncased-mnli"
)

LABELS = [
    "housekeeping",
    "engineering",
    "front desk",
    "food and beverage",
    "security"
]

def classify_ticket(text: str):
    result = classifier(text, LABELS)

    return {
        "department": result["labels"][0],
        "confidence": float(result["scores"][0])
    }