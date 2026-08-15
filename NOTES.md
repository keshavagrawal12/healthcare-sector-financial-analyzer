# Build Notes

Daily log of what was done and — more importantly — what it means. The goal
of this file is to show financial reasoning, not just record code changes.

Format per day: what I built, what I found, what it might mean, what to check
next.

---

## Day 1 — Setup & Scope

**Built:** Repo structure, README, sector + company shortlist.

**Findings:** Healthcare sector chosen — 8 companies spanning managed care
(UNH), branded pharma (JNJ, PFE, MRK), biotech under patent-cliff pressure
(ABBV), life sciences tools (TMO), diversified devices/diagnostics (ABT),
and a high-growth device maker (ISRG).

**Interpretation:** Picking a sector with genuinely different business
models inside it (insurer vs. pharma vs. device maker) means the ratio
comparison won't collapse into "everyone looks about the same" — leverage,
margin, and growth profiles should diverge enough to be worth explaining,
not just reporting.

**Next:** Confirm all 8 tickers return clean data from the FMP free tier
before building the pull script (Day 2) — some tools/diagnostics companies
have less complete historical coverage than large pharma.

---

## Day 2 — Data Pull

**Built:** `scripts/fetch_data.py` — pulls 5 years of annual income statement,
balance sheet, and cash flow data for all 8 tickers from the FMP `/stable/`
API, saves raw JSON to `data/raw/`.

**Findings:** *(fill in after running — note any tickers/statements that
came back empty or short on history, e.g. newer spin-offs like JNJ
post-Kenvue may have fewer clean years pre-split)*

**Interpretation:** *(fill in — does the data actually support 5 years of
trend analysis for every company, or will some need to start from a later
base year?)*

**Next:** Design the SQLite schema around whatever the actual data shape
turned out to be (Day 3).

---

## Day 3 — Database Setup

**Built:** `sql/schema.sql` (companies, income_statement, balance_sheet,
cash_flow tables, keyed on ticker + fiscal_year) and `scripts/load_to_db.py`,
which parses the raw JSON from Day 2 into that schema.

**Findings:** *(fill in after running — check the row counts printed at the
end; each table should show 8 tickers × 5 years = 40 rows if Day 2 pulled
cleanly. If any column looks suspiciously empty, open the matching raw JSON
file and confirm the field name matches what the script expects.)*

**Interpretation:** *(fill in — does every company actually have 5 full
years, or did any (e.g. JNJ post-Kenvue spin-off) end up with fewer usable
periods? That affects how far back the ratio trends in Day 4 onward can go.)*

**Next:** Start computing liquidity ratios directly against this schema
with SQL (Day 4).

---

## Day 4 — Liquidity Ratios

**Built:** —

**Findings:** —

**Interpretation:** —

**Next:** —

---

## Day 5 — Profitability Ratios

**Built:** —

**Findings:** —

**Interpretation:** —

**Next:** —

---

## Day 6 — Leverage & Efficiency Ratios

**Built:** —

**Findings:** —

**Interpretation:** —

**Next:** —

---

## Day 7 — Sector Benchmarking

**Built:** —

**Findings:** —

**Interpretation:** —

**Next:** —

---

## Day 8 — Valuation Multiples

**Built:** —

**Findings:** —

**Interpretation:** —

**Next:** —

---

## Day 9 — DCF Model

**Built:** —

**Findings:** —

**Interpretation:** —

**Next:** —

---

## Day 10 — Sensitivity Analysis

**Built:** —

**Findings:** —

**Interpretation:** —

**Next:** —

---

## Day 11 — Dashboard

**Built:** —

**Findings:** —

**Interpretation:** —

**Next:** —

---

## Day 12 — Composite Scoring

**Built:** —

**Findings:** —

**Interpretation:** —

**Next:** —

---

## Day 13 — Investment Memo

**Built:** —

**Findings:** —

**Interpretation:** —

**Next:** —

---

## Day 14 — Final Polish

**Built:** —

**Findings:** —

**Interpretation:** —

**Next:** —
