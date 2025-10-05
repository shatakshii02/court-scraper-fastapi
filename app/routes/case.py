from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models
from app.schemas import SearchRequest, SearchResponse, CaseOut
from app.utils.scraper_utils import fetch_case_details_and_raw

router = APIRouter(prefix="/case", tags=["Cases"])

@router.post("/search", response_model=SearchResponse)
def search_case(req: SearchRequest, db: Session = Depends(get_db)):
    # Save the search query
    q = models.Query(
        court_type=req.court_type.lower().strip(),
        case_type=req.case_type.strip(),
        case_no=req.case_no.strip(),
        year=req.year.strip()
    )
    db.add(q)
    db.commit()
    db.refresh(q)

    # Fetch details via scraper (real or fallback)
    parsed, raw_payload, source = fetch_case_details_and_raw(
        court_type=req.court_type,
        case_type=req.case_type,
        case_no=req.case_no,
        year=req.year
    )

    # Save raw HTML
    raw = models.RawResponse(query_id=q.id, source=source, payload=raw_payload)
    db.add(raw)
    db.commit()

    # Save parsed case details
    c = models.Case(
        query_id=q.id,
        parties=parsed.get("parties"),
        filing_date=parsed.get("filing_date"),
        next_hearing_date=parsed.get("next_hearing_date"),
        status=parsed.get("status"),
    )
    db.add(c)
    db.commit()
    db.refresh(c)

    # Return the structured response
    return SearchResponse(
        message="Case search successful",
        query_id=q.id,
        case=CaseOut(
            parties=c.parties,
            filing_date=c.filing_date,
            next_hearing_date=c.next_hearing_date,
            status=c.status
        )
    )

@router.get("/latest", response_model=CaseOut)
def latest_case(db: Session = Depends(get_db)):
    c = db.query(models.Case).order_by(models.Case.id.desc()).first()
    if not c:
        raise HTTPException(404, "No cases found")
    return CaseOut(
        parties=c.parties,
        filing_date=c.filing_date,
        next_hearing_date=c.next_hearing_date,
        status=c.status
    )

@router.get("/{query_id}", response_model=CaseOut)
def get_case(query_id: int, db: Session = Depends(get_db)):
    c = db.query(models.Case).filter(models.Case.query_id == query_id).first()
    if not c:
        raise HTTPException(404, "Case not found")
    return CaseOut(
        parties=c.parties,
        filing_date=c.filing_date,
        next_hearing_date=c.next_hearing_date,
        status=c.status
    )
