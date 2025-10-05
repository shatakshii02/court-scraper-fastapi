from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app import models
from app.schemas import WatchAdd
from typing import List
from pydantic import BaseModel

router = APIRouter(prefix="/watchlist", tags=["Watchlist"])

# Response schema
class WatchOut(BaseModel):
    court_type: str
    case_type: str
    case_no: str
    year: str
    notes: str | None = None

    class Config:
        orm_mode = True

@router.post("/add")
def add_watch(req: WatchAdd, db: Session = Depends(get_db)):
    w = models.Watchlist(
        court_type=req.court_type.strip().lower(),
        case_type=req.case_type.strip(),
        case_no=req.case_no.strip(),
        year=req.year.strip(),
        notes=req.notes
    )
    db.add(w)
    db.commit()
    return {"message": "Added to watchlist"}

@router.get("/all", response_model=List[WatchOut])
def all_watch(db: Session = Depends(get_db)):
    rows = db.query(models.Watchlist).all()
    return rows