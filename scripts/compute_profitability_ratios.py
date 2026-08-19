"""
Day 5 — Profitability Ratios

Runs sql/profitability_ratios.sql against the SQLite database and exports
the full result to data/processed/profitability_ratios.csv. Also prints a
most-recent-year summary per ticker to the console, to eyeball outliers
before writing up findings in NOTES.md.

Usage:
    python scripts/compute_profitability_ratios.py
"""

import sqlite3
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "processed" / "financials.db"
SQL_PATH = ROOT / "sql" / "profitability_ratios.sql"
OUT_PATH = ROOT / "data" / "processed" / "profitability_ratios.csv"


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
        print("No rows returned — check that income_statement/balance_sheet have data (Day 3).")
        return

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_PATH, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {OUT_PATH}\n")

    # Most recent fiscal year per ticker (rows ordered ticker, year asc, so
    # the last occurrence per ticker is the latest year)
    latest_by_ticker = {}
    for row in rows:
        rec = dict(zip(columns, row))
        latest_by_ticker[rec["ticker"]] = rec

    print(f"{'Ticker':<7}{'Year':<6}{'Gross%':<9}{'Oper%':<8}{'Net%':<8}{'ROE%':<8}{'ROA%':<8}")
    print("-" * 54)
    for ticker, rec in latest_by_ticker.items():
        def pct(v):
            return f"{v * 100:.1f}" if v is not None else "n/a"

        print(
            f"{ticker:<7}{str(rec['fiscal_year']):<6}"
            f"{pct(rec['gross_margin']):<9}{pct(rec['operating_margin']):<8}"
            f"{pct(rec['net_margin']):<8}{pct(rec['roe']):<8}{pct(rec['roa']):<8}"
        )


if __name__ == "__main__":
    main()
