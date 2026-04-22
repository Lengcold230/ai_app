from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import FortuneRecord
from ..schemas import FortuneResponse

router = APIRouter()

@router.get("/history", response_model=List[FortuneResponse])
def get_history(db: Session = Depends(get_db)):
    records = db.query(FortuneRecord).order_by(FortuneRecord.created_at.desc()).all()
    return records
