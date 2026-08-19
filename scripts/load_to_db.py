"""
Day 3 — Load raw FMP JSON into SQLite

Reads the JSON files pulled by scripts/fetch_data.py (data/raw/) and loads
them into a normalized SQLite database at data/processed/financials.db,
using the schema in sql/schema.sql.

Usage:
    python scripts/load_to_db.py

Note: FMP occasionally renames JSON fields between API versions. This
script tries a couple of common field-name variants for each column, but
if a column comes back all NULL after loading, open one of the raw JSON
files in data/raw/ and check the actual key names, then add the correct
key to the relevant g(...) call below.
"""

import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
DB_PATH = ROOT / "data" / "processed" / "financials.db"
SCHEMA_PATH = ROOT / "sql" / "schema.sql"

# Keep this in sync with the table in README.md
COMPANIES = [
    ("UNH", "UnitedHealth Group", "Managed Health Care"),
    ("JNJ", "Johnson & Johnson", "Pharmaceuticals"),
    ("PFE", "Pfizer", "Pharmaceuticals"),
    ("MRK", "Merck & Co.", "Pharmaceuticals"),
    ("ABBV", "AbbVie", "Biotechnology"),
    ("TMO", "Thermo Fisher Scientific", "Life Sciences Tools"),
    ("ABT", "Abbott Laboratories", "Health Care Equipment"),
    ("ISRG", "Intuitive Surgical", "Health Care Equipment"),
]


def g(record: dict, *keys, default=None):
    """Return the first present, non-None value among `keys` in `record`."""
    for k in keys:
        if k in record and record[k] is not None:
            return record[k]
    return default


def load_json(ticker: str, statement_key: str) -> list:
    path = RAW_DIR / f"{ticker}_{statement_key}.json"
    if not path.exists():
        print(f"  [MISSING] {path.name} — run fetch_data.py first")
        return []
    with open(path) as f:
        return json.load(f)


def main():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    with open(SCHEMA_PATH) as f:
        cur.executescript(f.read())

    cur.executemany(
        "INSERT OR REPLACE INTO companies (ticker, name, sub_industry) VALUES (?, ?, ?)",
        COMPANIES,
    )

    for ticker, _, _ in COMPANIES:
        # ---- Income statement ----
        for rec in load_json(ticker, "income"):
            cur.execute(
                """INSERT OR REPLACE INTO income_statement
                   (ticker, fiscal_year, period, revenue, cost_of_revenue,
                    gross_profit, operating_income, interest_expense,
                    ebitda, net_income, eps)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    ticker,
                    g(rec, "calendarYear", "fiscalYear"),
                    g(rec, "period"),
                    g(rec, "revenue"),
                    g(rec, "costOfRevenue"),
                    g(rec, "grossProfit"),
                    g(rec, "operatingIncome"),
                    g(rec, "interestExpense"),
                    g(rec, "ebitda"),
                    g(rec, "netIncome"),
                    g(rec, "eps", "epsdiluted"),
                ),
            )

        # ---- Balance sheet ----
        for rec in load_json(ticker, "balance"):
            cur.execute(
                """INSERT OR REPLACE INTO balance_sheet
                   (ticker, fiscal_year, period, cash_and_equivalents,
                    total_current_assets, inventory, net_receivables,
                    total_assets, total_current_liabilities, total_debt,
                    total_liabilities, total_equity)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    ticker,
                    g(rec, "calendarYear", "fiscalYear"),
                    g(rec, "period"),
                    g(rec, "cashAndCashEquivalents"),
                    g(rec, "totalCurrentAssets"),
                    g(rec, "inventory"),
                    g(rec, "netReceivables"),
                    g(rec, "totalAssets"),
                    g(rec, "totalCurrentLiabilities"),
                    g(rec, "totalDebt"),
                    g(rec, "totalLiabilities"),
                    g(rec, "totalStockholdersEquity", "totalEquity"),
                ),
            )

        # ---- Cash flow ----
        for rec in load_json(ticker, "cashflow"):
            cur.execute(
                """INSERT OR REPLACE INTO cash_flow
                   (ticker, fiscal_year, period, operating_cash_flow,
                    capital_expenditure, free_cash_flow, dividends_paid)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (
                    ticker,
                    g(rec, "calendarYear", "fiscalYear"),
                    g(rec, "period"),
                    g(rec, "operatingCashFlow", "netCashProvidedByOperatingActivities"),
                    g(rec, "capitalExpenditure"),
                    g(rec, "freeCashFlow"),
                    g(rec, "dividendsPaid"),
                ),
            )

    conn.commit()

    print("\nRow counts:")
    for table in ("companies", "income_statement", "balance_sheet", "cash_flow"):
        count = cur.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        print(f"  {table}: {count}")

    conn.close()
    print(f"\nDatabase written to {DB_PATH}")


if __name__ == "__main__":
    main()
