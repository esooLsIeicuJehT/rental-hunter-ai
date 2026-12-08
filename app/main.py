from pathlib import Path
import json
import os
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from app.scoring import score_listing

ROOT = Path(__file__).resolve().parent.parent
app = FastAPI(title=os.getenv("APP_NAME", "Rental Hunter AI"), version="0.1.0")
app.mount("/static", StaticFiles(directory=ROOT / "web"), name="static")

with open(ROOT / "config" / "defaults.json", encoding="utf-8") as f:
    DEFAULTS = json.load(f)

# Demo data only. Replace with a licensed provider adapter before relying on listings.
DEMO_LISTINGS = [
    {"id": "demo-001", "title": "Example 3-bedroom home", "location": "Example City", "rent": 2500,
     "bedrooms": 3, "pet_policy": "considered", "fenced_yard": True,
     "amenities": ["parks"], "source": "DEMO DATA - NOT A REAL LISTING"},
    {"id": "demo-002", "title": "Example 2-bedroom townhouse", "location": "Example City", "rent": 2100,
     "bedrooms": 2, "pet_policy": "unknown", "fenced_yard": None,
     "amenities": ["transit"], "source": "DEMO DATA - NOT A REAL LISTING"},
]

@app.get("/api/health")
def health():
    return {"status": "ok", "app": app.title, "mode": "starter-demo"}

@app.get("/api/config")
def config():
    return DEFAULTS

@app.get("/api/listings")
def listings():
    prefs = DEFAULTS.get("preferences", {})
    return [
        {**item, "match": score_listing(item, prefs)}
        for item in DEMO_LISTINGS
    ]

@app.get("/")
def home():
    return FileResponse(ROOT / "web" / "index.html")
