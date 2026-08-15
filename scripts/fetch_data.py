"""
Day 2 — Data Pull

Pulls annual income statement, balance sheet, and cash flow statement
data from the Financial Modeling Prep (FMP) API for every ticker in the
sector, and saves the raw JSON responses to data/raw/.

Usage:
    python scripts/fetch_data.py

Requires:
    - FMP_API_KEY set in a .env file at the project root (copy .env.example)
    - `pip install -r requirements.txt`
"""

import os
import json
import time
from pathlib import Path

import requests
from dotenv import load_dotenv

# ---- Config ----------------------------------------------------------

load_dotenv()  # reads .env in the project root

API_KEY = os.getenv("FMP_API_KEY")
BASE_URL = "https://financialmodelingprep.com/stable"

TICKERS = ["UNH", "JNJ", "PFE", "MRK", "ABBV", "TMO", "ABT", "ISRG"]

STATEMENTS = {
    "income": "income-statement",
    "balance": "balance-sheet-statement",
    "cashflow": "cash-flow-statement",
}

YEARS = 5          # how many annual periods to pull per statement
SLEEP_SECONDS = 0.5  # small delay between calls to be polite to the API

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"


# ---- Core fetch logic --------------------------------------------------

def fetch_statement(symbol: str, statement_key: str, endpoint: str) -> list | None:
    """Fetch one statement type for one ticker. Returns parsed JSON or None on failure."""
    params = {
        "symbol": symbol,
        "period": "annual",
        "limit": YEARS,
        "apikey": API_KEY,
    }
    resp = requests.get(f"{BASE_URL}/{endpoint}", params=params, timeout=15)

    if resp.status_code != 200:
        print(f"  [FAIL] {symbol} {statement_key}: HTTP {resp.status_code} — {resp.text[:200]}")
        return None

    data = resp.json()

    # FMP returns an empty list or an error dict for bad tickers / plan limits
    if not data or isinstance(data, dict):
        print(f"  [WARN] {symbol} {statement_key}: empty or unexpected response — {str(data)[:200]}")
        return None

    return data


def save_raw(symbol: str, statement_key: str, data: list) -> None:
    out_path = RAW_DIR / f"{symbol}_{statement_key}.json"
    with open(out_path, "w") as f:
        json.dump(data, f, indent=2)
    print(f"  [OK]   {symbol} {statement_key}: {len(data)} periods -> {out_path.name}")


# ---- Main ---------------------------------------------------------------

def main():
    if not API_KEY:
        raise SystemExit(
            "FMP_API_KEY not found. Copy .env.example to .env and add your key."
        )

    RAW_DIR.mkdir(parents=True, exist_ok=True)

    print(f"Pulling {len(TICKERS)} tickers x {len(STATEMENTS)} statements "
          f"({len(TICKERS) * len(STATEMENTS)} API calls total)\n")

    failures = []

    for symbol in TICKERS:
        print(f"{symbol}:")
        for statement_key, endpoint in STATEMENTS.items():
            data = fetch_statement(symbol, statement_key, endpoint)
            if data:
                save_raw(symbol, statement_key, data)
            else:
                failures.append(f"{symbol}/{statement_key}")
            time.sleep(SLEEP_SECONDS)
        print()

    print("Done.")
    if failures:
        print(f"\n{len(failures)} call(s) failed or returned empty — check these before Day 3:")
        for f in failures:
            print(f"  - {f}")
    else:
        print("All statements pulled successfully.")


if __name__ == "__main__":
    main()
