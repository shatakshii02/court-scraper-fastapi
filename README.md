# Court Data Fetcher & Judgement Downloader  
_A FastAPI-based project for scraping, storing, and generating case and causelist data._

---

## Overview
This project automates the process of:
- Fetching case details from **High Court** and **District Court** portals  
- Managing a **case watchlist**  
- Generating a **daily causelist digest (PDF/TXT)**  
- Handling failures gracefully with fallback demo data  

---

## Tech Stack
| Layer | Tools |
|-------|-------|
| Framework | FastAPI |
| Database | SQLite (via SQLAlchemy ORM) |
| Web Scraping | Playwright + BeautifulSoup4 |
| PDF/Text Output | WeasyPrint / TXT generation |
| Environment | Python 3.10+ |
| Others | Pydantic v2, dotenv, Uvicorn (server) |

---

## Project Structure
court-scraper/
├── app/
│ ├── main.py
│ ├── database.py
│ ├── models.py
│ ├── schemas.py
│ ├── utils/
│ │ └── scraper_utils.py
│ └── routes/
│ ├── case.py
│ ├── watchlist.py
│ └── causelist.py
├── scrapers/
│ ├── high_court.py
│ └── district_court.py
├── store/
│ ├── files/
│ └── court.db
├── .env
├── requirements.txt
└── README.md

---

## Environment Variables (.env)
```env
DATABASE_URL=sqlite:///./store/court.db
DEBUG=True
SCRAPER_MODE=FALLBACK     # FALLBACK = demo data only, REAL = try Playwright then fallback

📦 Installation & Setup
Create & Activate virtual environment

python -m venv venv
venv\Scripts\activate        # Windows
# or
source venv/bin/activate     # Mac/Linux

Install dependencies
pip install -r requirements.txt
playwright install chromium

Run FastAPI server
uvicorn app.main:app --reload
Open browser → http://127.0.0.1:8000/docs

🚀 API Endpoints Summary
 Case Routes (/case)
Method	Endpoint	Description
POST	/case/search	Fetch case details (real or fallback) and store in DB
GET	/case/latest	Get the most recent case added
GET	/case/{query_id}	Retrieve case details by ID

 Watchlist Routes (/watchlist)
Method	Endpoint	Description
POST	/watchlist/add	Add case to watchlist
GET	/watchlist/all	View all watchlisted cases
GET	/watchlist/latest	(optional) Get latest watchlisted case

 Causelist Routes (/causelist)
Method	Endpoint	Description
GET	/causelist	View causelist entries for a court/date
GET	/causelist/pdf	Generate causelist digest (PDF/TXT)
POST	/causelist/seed	Insert dummy entries for demo purposes

- How It Works
User searches a case → scraper (Playwright + BeautifulSoup) fetches data.

Fallback mode returns demo data if scraping fails (captcha or network issue).

Data is stored in SQLite (queries, raw HTML, parsed details).

Watchlist keeps cases to monitor.

Causelist shows daily listings & generates digest highlighting watchlisted cases.

🧩 Database Tables
Table	Purpose
queries	Stores case search inputs
raw_responses	Saves HTML payloads from scraper
cases	Parsed case details
documents	Judgement / Order files
watchlist	Tracked cases
causelist_entries	Daily case listings with watchlist flag

📋 Step-by-Step Demo Instructions (Using Swagger UI)
Start Server
uvicorn app.main:app --reload
Open http://127.0.0.1:8000/docs

Search a Case

Open POST /case/search

Example body:

json
{
  "court_type": "high",
  "case_type": "CIV",
  "case_no": "123",
  "year": "2024"
}

Expected Output:
json
{
  "message": "Case search successful",
  "query_id": 1,
  "case": {
    "parties": "Demo HC Parties for CIV-123/2024",
    "filing_date": "2022-01-10",
    "next_hearing_date": "2025-10-05",
    "status": "Active (Fallback)"
  }
}
Get Latest Case

Execute GET /case/latest

Shows same case from DB.

Add to Watchlist

Execute POST /watchlist/add
json
{
  "court_type": "high",
  "case_type": "CIV",
  "case_no": "123",
  "year": "2024",
  "notes": "My case"
}
View Watchlist

GET /watchlist/all

Expected Output:
json
[
  {
    "court_type": "high",
    "case_type": "CIV",
    "case_no": "123",
    "year": "2024",
    "notes": "My case"
  }
]

Seed Causelist (for demo)
POST /causelist/seed
Response:
json
{"message": "Seeded 2 entries for Bombay HC on 2025-10-02"}

View Causelist
GET /causelist?court=Bombay HC&date=2025-10-02

Generate Causelist Digest

GET /causelist/pdf?court=Bombay HC&date=2025-10-02

Output:
json
{"pdf_path": "store/files/causelist_Bombay_HC_2025-10-02.txt"}