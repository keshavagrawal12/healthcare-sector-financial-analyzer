-- Schema for Sector Financial Health & Valuation Analyzer
-- Applied automatically by scripts/load_to_db.py against
-- data/processed/financials.db (not tracked in git — regenerate locally).

CREATE TABLE IF NOT EXISTS companies (
    ticker          TEXT PRIMARY KEY,
    name            TEXT NOT NULL,
    sub_industry    TEXT
);

CREATE TABLE IF NOT EXISTS income_statement (
    ticker              TEXT NOT NULL,
    fiscal_year         INTEGER NOT NULL,
    period              TEXT,
    revenue             REAL,
    cost_of_revenue     REAL,
    gross_profit        REAL,
    operating_income    REAL,
    interest_expense    REAL,
    ebitda              REAL,
    net_income          REAL,
    eps                 REAL,
    PRIMARY KEY (ticker, fiscal_year),
    FOREIGN KEY (ticker) REFERENCES companies(ticker)
);

CREATE TABLE IF NOT EXISTS balance_sheet (
    ticker                      TEXT NOT NULL,
    fiscal_year                 INTEGER NOT NULL,
    period                      TEXT,
    cash_and_equivalents        REAL,
    total_current_assets        REAL,
    inventory                   REAL,
    net_receivables             REAL,
    total_assets                REAL,
    total_current_liabilities   REAL,
    total_debt                  REAL,
    total_liabilities           REAL,
    total_equity                REAL,
    PRIMARY KEY (ticker, fiscal_year),
    FOREIGN KEY (ticker) REFERENCES companies(ticker)
);

CREATE TABLE IF NOT EXISTS cash_flow (
    ticker                  TEXT NOT NULL,
    fiscal_year             INTEGER NOT NULL,
    period                  TEXT,
    operating_cash_flow     REAL,
    capital_expenditure     REAL,
    free_cash_flow          REAL,
    dividends_paid          REAL,
    PRIMARY KEY (ticker, fiscal_year),
    FOREIGN KEY (ticker) REFERENCES companies(ticker)
);
