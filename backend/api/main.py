from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
# upar add karo
from api import routes  # ya jo tumhara routes.py ka path hai

from pydantic import BaseModel
from database.db_connection import get_db
from fastapi.middleware.cors import CORSMiddleware
import datetime

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic model for request body
class DefenseRequest(BaseModel):
    defense_status: str

@app.get("/")
def home():
    return {"message": "NEO AI API is running"}



@app.post("/log_event")
def log_event(event_type: str, description: str, severity: str, db: Session = Depends(get_db)):
    try:
        db.execute(
            text("INSERT INTO security_logs (event_type, description, severity, created_at) VALUES (:event_type, :description, :severity, :created_at)"),
            {
                "event_type": event_type,
                "description": description,
                "severity": severity,
                "created_at": datetime.datetime.now()
            }
        )
        db.commit()
        return {"status": "success", "message": "Event logged successfully"}
    except Exception as e:
        db.rollback()
        return {"status": "error", "message": str(e)}


@app.post("/defense")
def activate_defense(request: DefenseRequest, db: Session = Depends(get_db)):
    db.execute(
        text("INSERT INTO defense_logs (status, created_at) VALUES (:status, :created_at)"),
        {"status": request.defense_status, "created_at": datetime.datetime.now()}
    )
    db.commit()
    return {"message": f"Defense status set to: {request.defense_status}"}

@app.get("/get_events")
def get_events(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT * FROM security_logs ORDER BY created_at DESC"))
    return {"events": [dict(row) for row in result.mappings()]}



# Routes include karna
app.include_router(routes.router)

