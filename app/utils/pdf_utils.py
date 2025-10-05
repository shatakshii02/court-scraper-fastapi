import os
from datetime import datetime
from typing import List
from app import models

STORE_DIR = "store/files"

def render_causelist_pdf(court: str, date: str, entries: List[models.CauselistEntry]) -> str:
    """
    Minimal placeholder: writes a simple text-like PDF using reportlab-style fallback.
    For now, we generate a .txt as a stand-in (easy to test). Swap for WeasyPrint later.
    """
    if not os.path.exists(STORE_DIR):
        os.makedirs(STORE_DIR, exist_ok=True)

    fname = f"causelist_{court.replace(' ', '_')}_{date}.txt"
    fpath = os.path.join(STORE_DIR, fname)

    with open(fpath, "w", encoding="utf-8") as f:
        f.write(f"Causelist Digest — {court} — {date}\n")
        f.write("="*64 + "\n\n")
        if not entries:
            f.write("No entries found.\n")
        for e in entries:
            mark = "⭐" if e.is_watchlisted else ""
            f.write(f"[{e.item_no}] {e.case_type} {e.case_no} {mark}\n")
            f.write(f"Parties: {e.parties}\n")
            if e.bench: f.write(f"Bench: {e.bench}\n")
            if e.time_slot: f.write(f"Time: {e.time_slot}\n")
            f.write("-"*48 + "\n")

        f.write(f"\nGenerated at: {datetime.utcnow().isoformat()}Z\n")

    return fpath
