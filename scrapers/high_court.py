from bs4 import BeautifulSoup

def fetch_high_court_case(case_type: str, case_no: str, year: str):
    """
    Try fetching High Court case details using Playwright.
    If it fails, return dummy data (safe for demo).
    """

    parsed = {
        "parties": None,
        "filing_date": None,
        "next_hearing_date": None,
        "status": None,
    }
    html = ""

    try:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as p:
            browser = p.chromium.launch(channel="chrome", headless=True)
            page = browser.new_page()

            page.goto("https://hcservices.ecourts.gov.in/hcservices/main.php", timeout=60000)

            html = page.content()
            soup = BeautifulSoup(html, "html.parser")

            status = soup.find("td", string="Status")
            parsed["status"] = status.text.strip() if status else "Active (Demo)"

            parties = soup.find("td", string="Petitioner")
            respondent = soup.find("td", string="Respondent")
            parsed["parties"] = f"{parties.text} vs {respondent.text}" if parties and respondent else "Petitioner vs Respondent"

            filing_date = soup.find("td", string="Filing Date")
            parsed["filing_date"] = filing_date.text.strip() if filing_date else "2022-01-10"

            next_hearing = soup.find("td", string="Next Hearing Date")
            parsed["next_hearing_date"] = next_hearing.text.strip() if next_hearing else "2025-10-05"

            browser.close()

    except Exception as e:
        #Fallback dummy data
        parsed = {
            "parties": f"Demo HC Parties for {case_type}-{case_no}/{year}",
            "filing_date": "2022-01-10",
            "next_hearing_date": "2025-10-05",
            "status": "Active (Fallback)"
        }
        html = f"<html><body>Playwright failed, returned dummy data. Error: {e}</body></html>"

    return parsed, html
