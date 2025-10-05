from pydantic import BaseModel
from typing import Optional, List

class SearchRequest(BaseModel):
    court_type: str  
    case_type: str
    case_no: str
    year: str

class CaseOut(BaseModel):
    parties: Optional[str] = None
    filing_date: Optional[str] = None
    next_hearing_date: Optional[str] = None
    status: Optional[str] = None

class SearchResponse(BaseModel):
    message: str
    query_id: int
    case: CaseOut

class WatchAdd(BaseModel):
    court_type: str
    case_type: str
    case_no: str
    year: str
    notes: Optional[str] = None

class CauselistQuery(BaseModel):
    court: str
    date: str  

class CauselistEntryOut(BaseModel):
    court: str
    bench: str
    date: str
    case_type: str
    case_no: str
    parties: str
    item_no: str
    time_slot: Optional[str] = None
    is_watchlisted: bool
