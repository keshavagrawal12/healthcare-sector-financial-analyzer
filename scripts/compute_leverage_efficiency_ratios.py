"""
Day 6 — Leverage & Efficiency Ratios

Runs sql/leverage_efficiency_ratios.sql against the SQLite database and
exports the full result to data/processed/leverage_efficiency_ratios.csv.
Also prints a most-recent-year summary per ticker to the console.

Usage:
    python scripts/compute_leverage_efficiency_ratios.py
"""

import sqlite3
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "processed" / "financials.db"
SQL_PATH = ROOT / "sql" / "leverage_efficiency_ratios.sql"
OUT_PATH = ROOT / "data" / "processed" / "leverage_efficiency_ratios.csv"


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

    # Note: if interest_expense came back NULL for a ticker (some FMP plans
    # report it inconsistently), interest_coverage will show as None — that's
    # a data-availability gap worth a line in NOTES.md, not a bug to silently
    # ignore.
    latest_by_ticker = {}
    for row in rows:
        rec = dict(zip(columns, row))
        latest_by_ticker[rec["ticker"]] = rec

    print(f"{'Ticker':<7}{'Year':<6}{'D/E':<7}{'IntCov':<9}{'AssetTO':<9}{'RecvTO':<8}{'InvTO':<8}")
    print("-" * 54)
    for ticker, rec in latest_by_ticker.items():
        def val(v):
            return str(v) if v is not None else "n/a"

        print(
            f"{ticker:<7}{str(rec['fiscal_year']):<6}"
            f"{val(rec['debt_to_equity']):<7}{val(rec['interest_coverage']):<9}"
            f"{val(rec['asset_turnover']):<9}{val(rec['receivables_turnover']):<8}"
            f"{val(rec['inventory_turnover']):<8}"
        )


if __name__ == "__main__":
    main()
