"""
Day 4 — Liquidity Ratios

Runs sql/liquidity_ratios.sql against the SQLite database and exports the
full result to data/processed/liquidity_ratios.csv. Also prints a
most-recent-year summary per ticker to the console, to eyeball outliers
before writing up findings in NOTES.md.

Usage:
    python scripts/compute_liquidity_ratios.py
"""

import sqlite3
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "processed" / "financials.db"
SQL_PATH = ROOT / "sql" / "liquidity_ratios.sql"
OUT_PATH = ROOT / "data" / "processed" / "liquidity_ratios.csv"


def main():
    if not DB_PATH.exists():
        raise SystemExit(f"{DB_PATH} not found — run scripts/load_to_db.py first.")

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute(SQL_PATH.read_text())
    rows = cur.fetchall()
    columns = [d[0] for d in cur.description]
    conn.close()

    if not rows:
        print("No rows returned — check that balance_sheet has data (Day 3).")
        return

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_PATH, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {OUT_PATH}\n")

    # Most recent fiscal year per ticker (rows are ordered ticker, year asc,
    # so the last occurrence per ticker is the latest year)
    latest_by_ticker = {}
    for row in rows:
        rec = dict(zip(columns, row))
        latest_by_ticker[rec["ticker"]] = rec

    print(f"{'Ticker':<7}{'Year':<6}{'Current':<10}{'Quick':<8}{'Working Capital':<18}")
    print("-" * 49)
    for ticker, rec in latest_by_ticker.items():
        print(
            f"{ticker:<7}{str(rec['fiscal_year']):<6}"
            f"{str(rec['current_ratio']):<10}{str(rec['quick_ratio']):<8}"
            f"{str(rec['working_capital']):<18}"
        )


if __name__ == "__main__":
    main()
