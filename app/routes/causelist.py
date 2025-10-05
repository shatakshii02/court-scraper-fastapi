from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app import models
from app.schemas import CauselistEntryOut
from app.utils.pdf_utils import render_causelist_pdf

router = APIRouter(prefix="/causelist", tags=["Causelist"])

@router.get("/", response_model=List[CauselistEntryOut])
def list_causelist(court: str, date: str, db: Session = Depends(get_db)):
    rows = db.query(models.CauselistEntry)\
             .filter(models.CauselistEntry.court == court,
                     models.CauselistEntry.date == date)\
             .all()
    return [CauselistEntryOut(
        court=r.court, bench=r.bench, date=r.date, case_type=r.case_type,
        case_no=r.case_no, parties=r.parties, item_no=r.item_no,
        time_slot=r.time_slot, is_watchlisted=r.is_watchlisted
    ) for r in rows]

@router.get("/pdf")
def get_causelist_pdf(court: str, date: str, db: Session = Depends(get_db)):
    rows = db.query(models.CauselistEntry)\
             .filter(models.CauselistEntry.court == court,
                     models.CauselistEntry.date == date)\
             .all()
    pdf_path = render_causelist_pdf(court=court, date=date, entries=rows)
    return {"pdf_path": pdf_path}
