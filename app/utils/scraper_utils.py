from scrapers.high_court import fetch_high_court_case
from scrapers.district_court import fetch_district_court_case

def fetch_case_details_and_raw(court_type: str, case_type: str, case_no: str, year: str):
    ct = court_type.strip().lower()
    if ct == "high":
        parsed, raw = fetch_high_court_case(case_type, case_no, year)
        return parsed, raw, "high_court"
    elif ct == "district":
        parsed, raw = fetch_district_court_case(case_type, case_no, year)
        return parsed, raw, "district_court"
    else:
        # Fallback dummy
        parsed = {
            "parties": "Unknown vs Unknown",
            "filing_date": "NA",
            "next_hearing_date": "NA",
            "status": "NA"
        }
        return parsed, "<html>invalid court type</html>", "unknown"
