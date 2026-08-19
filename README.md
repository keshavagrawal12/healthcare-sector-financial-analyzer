# Sector Financial Health & Valuation Analyzer

An end-to-end pipeline that evaluates the financial health and relative valuation
of companies within a single sector, using fundamental data, SQL-based ratio
analysis, a DCF model, and a scoring framework to identify the strongest
investment candidate.

## Objective

Given a set of companies in the same sector, answer: **which company is in the
best financial shape, and is it fairly valued relative to its peers?**

This is answered in three layers:
1. **Financial health** — liquidity, profitability, leverage, and efficiency
   ratios, trended over multiple years and benchmarked against sector peers.
2. **Valuation** — trading multiples (P/E, EV/EBITDA, P/B, PEG) vs. sector,
   plus a DCF for the top candidates.
3. **Synthesis** — a composite score ranking all companies, backed by a short
   investment memo on the top pick.

## Sector & Companies

**Sector: Healthcare (S&P 500)**

Chosen because it isn't one business model wearing a sector label — it's
several very different ones (insurance, branded pharma, diagnostics/tools,
medical devices) sitting under the same GICS sector, each with distinct
margin structures, leverage profiles, and growth drivers. That makes the
ratio and valuation comparisons genuinely informative rather than just
restating "they're all similar companies." Patent cliffs, PBM/reimbursement
dynamics, and device-cycle capex should show up clearly in the numbers.

| Ticker | Company | Sub-industry | Notes |
|---|---|---|---|
| UNH | UnitedHealth Group | Managed Health Care | Insurer — different margin/leverage profile vs. the rest of the set |
| JNJ | Johnson & Johnson | Pharmaceuticals | Diversified pharma, post-Kenvue spin-off, high leverage of scale |
| PFE | Pfizer | Pharmaceuticals | Post-COVID revenue normalization, patent cliff exposure |
| MRK | Merck & Co. | Pharmaceuticals | Concentrated revenue (Keytruda), useful for testing sensitivity |
| ABBV | AbbVie | Biotechnology | Post-Humira biosimilar erosion — good stress case for margins |
| TMO | Thermo Fisher Scientific | Life Sciences Tools | Diagnostics/tools, more cyclical, different revenue driver entirely |
| ABT | Abbott Laboratories | Health Care Equipment | Diversified devices + diagnostics, steadier growth profile |
| ISRG | Intuitive Surgical | Health Care Equipment | High-growth, high-multiple device maker — valuation outlier by design |

This mix deliberately includes at least one company under real margin
pressure (ABBV, PFE) and one high-multiple grower (ISRG), so the sector
benchmarking on Day 7 and scoring on Day 12 won't just rank near-identical
companies — there should be real dispersion to explain.

## Data Source

Financial Modeling Prep (FMP) API — income statement, balance sheet, and cash
flow statement, 3–5 years of history per company.

## Tech Stack

- **Python / pandas** — data pull, cleaning, ratio calculations
- **SQLite** — storage + window-function-based ratio and ranking queries
- **Excel** — DCF model and sensitivity analysis
- **Tableau** — sector benchmarking dashboard

## Setup & Usage

```bash
pip install -r requirements.txt
cp .env.example .env        # then add your FMP API key
python scripts/fetch_data.py
python scripts/load_to_db.py
python scripts/compute_liquidity_ratios.py
python scripts/compute_profitability_ratios.py
python scripts/compute_leverage_efficiency_ratios.py
```

This pulls 5 years of annual income statement, balance sheet, and cash flow
data for all 8 tickers into `data/raw/` as JSON (24 API calls total — well
within the free tier's daily limit), loads it into a normalized SQLite
database at `data/processed/financials.db` using the schema in
`sql/schema.sql`, then computes liquidity, profitability, and leverage/
efficiency ratios and exports each to its own CSV in `data/processed/`. The
`.db` file itself isn't tracked in git — it's a generated artifact,
regenerate it locally by re-running the scripts in order.

## Ratios & Metrics

Formulas used are documented as SQL comments in `sql/*.sql`, and duplicated
here as a running reference as they're added.

**Liquidity**
- Current Ratio = Total Current Assets / Total Current Liabilities
- Quick Ratio = (Total Current Assets − Inventory) / Total Current Liabilities
- Working Capital = Total Current Assets − Total Current Liabilities

**Profitability**
- Gross Margin = Gross Profit / Revenue
- Operating Margin = Operating Income / Revenue
- Net Margin = Net Income / Revenue
- ROE = Net Income / Total Equity
- ROA = Net Income / Total Assets

**Leverage & Efficiency**
- Debt-to-Equity = Total Debt / Total Equity
- Interest Coverage = Operating Income / Interest Expense
- Asset Turnover = Revenue / Total Assets
- Receivables Turnover = Revenue / Net Receivables
- Inventory Turnover = Cost of Revenue / Inventory

*(Turnover ratios use year-end balances rather than year-average balances —
a stated simplification, not an oversight.)*

## Project Structure

```
sector-financial-health-analyzer/
├── data/
│   ├── raw/            # unmodified API pulls (CSV/JSON)
│   └── processed/       # cleaned, structured data ready for SQLite
├── scripts/              # Python scripts (data pull, cleaning, ratio calcs)
├── sql/                  # schema + ratio/ranking queries
├── notebooks/            # exploratory analysis, scoring, charts
├── dashboards/           # Tableau workbook / exported dashboard images
├── docs/                 # DCF model (Excel), investment memo (PDF/MD)
└── NOTES.md              # daily build log — the reasoning behind the numbers
```

## Methodology Log (14-Day Build)

| Day | Focus |
|---|---|
| 1 | Setup, scope, sector + company selection |
| 2 | Data pull from FMP API |
| 3 | SQLite schema design + data load |
| 4 | Liquidity ratios |
| 5 | Profitability ratios |
| 6 | Leverage & efficiency ratios |
| 7 | Sector benchmarking (percentile ranks) |
| 8 | Valuation multiples |
| 9 | DCF model (Excel) |
| 10 | Sensitivity analysis |
| 11 | Dashboard (Tableau/Excel) |
| 12 | Composite scoring & ranking |
| 13 | Investment memo |
| 14 | Final polish, README + docs cleanup |

See `NOTES.md` for the day-by-day reasoning log — what each finding actually
means, not just what was computed.

## Key Findings

*(Filled in as the project progresses — summary added Day 12–13.)*

## Disclaimer

Built for educational and portfolio purposes. Not investment advice.
