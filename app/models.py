from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Query(Base):
    __tablename__ = "queries"
    id = Column(Integer, primary_key=True, index=True)
    court_type = Column(String, nullable=False)    
    case_type = Column(String, nullable=False)
    case_no = Column(String, nullable=False)
    year = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    raw_responses = relationship("RawResponse", backref="query", cascade="all, delete-orphan")
    case = relationship("Case", uselist=False, backref="query", cascade="all, delete-orphan")

class RawResponse(Base):
    __tablename__ = "raw_responses"
    id = Column(Integer, primary_key=True, index=True)
    query_id = Column(Integer, ForeignKey("queries.id"))
    source = Column(String)        
    payload = Column(Text)        
    fetched_at = Column(DateTime, default=datetime.utcnow)

class Case(Base):
    __tablename__ = "cases"
    id = Column(Integer, primary_key=True, index=True)
    query_id = Column(Integer, ForeignKey("queries.id"))
    parties = Column(String)
    filing_date = Column(String)
    next_hearing_date = Column(String)
    status = Column(String)
    last_seen = Column(DateTime, default=datetime.utcnow)

    documents = relationship("Document", backref="case", cascade="all, delete-orphan")

class Document(Base):
    __tablename__ = "documents"
    id = Column(Integer, primary_key=True, index=True)
    case_id = Column(Integer, ForeignKey("cases.id"))
    doc_type = Column(String)     
    title = Column(String)
    file_path = Column(String)
    source_url = Column(String)
    downloaded_at = Column(DateTime, default=datetime.utcnow)

class Watchlist(Base):
    __tablename__ = "watchlist"
    id = Column(Integer, primary_key=True, index=True)
    court_type = Column(String)
    case_type = Column(String)
    case_no = Column(String)
    year = Column(String)
    notes = Column(String)

class CauselistEntry(Base):
    __tablename__ = "causelist_entries"
    id = Column(Integer, primary_key=True, index=True)
    court = Column(String)        
    bench = Column(String)         
    date = Column(String)           
    case_type = Column(String)
    case_no = Column(String)
    parties = Column(String)
    item_no = Column(String)
    time_slot = Column(String, nullable=True)
    is_watchlisted = Column(Boolean, default=False)
