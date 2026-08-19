-- Leverage & Efficiency Ratios by ticker and fiscal year
--
-- Debt-to-Equity      = Total Debt / Total Equity
--   How much of the balance sheet is funded by debt vs. shareholders'
--   capital. Cross-check against Day 5's ROE vs. ROA: a high D/E paired
--   with a high ROE usually means leverage, not operating strength, is
--   driving the return.
--
-- Interest Coverage   = Operating Income / Interest Expense
--   How many times over operating income covers interest obligations.
--   Below roughly 2-3x is generally read as a warning sign. A very high
--   number can reflect genuinely low debt rather than exceptional
--   performance — check it alongside debt-to-equity, not alone.
--
-- Asset Turnover       = Revenue / Total Assets
--   How efficiently the asset base generates revenue. Expect this lower
--   for asset-heavy device/diagnostics manufacturers (TMO, ABT) than for
--   asset-light branded pharma.
--
-- Receivables Turnover = Revenue / Net Receivables
--   How quickly the company collects what it's owed. UNH's receivables
--   dynamics with healthcare providers differ structurally from a
--   manufacturer's trade receivables with distributors, so don't compare
--   it to the others at face value.
--
-- Inventory Turnover   = Cost of Revenue / Inventory
--   How many times inventory is sold and replaced per year. Not
--   meaningful for UNH — an insurer holds little to no physical
--   inventory, so expect NULL or a distorted figure there. That's a
--   business-model difference, not a data error.
--
-- Note: this uses year-end balance sheet figures rather than year-average
-- balances (which would require the prior year's ending balance too).
-- That's a simplification worth stating explicitly — a full equity-
-- research treatment would average beginning/ending balances for the
-- turnover ratios in particular.

SELECT
    c.ticker,
    c.name,
    c.sub_industry,
    i.fiscal_year,
    i.revenue,
    i.cost_of_revenue,
    i.operating_income,
    i.interest_expense,
    b.total_debt,
    b.total_equity,
    b.total_assets,
    b.net_receivables,
    b.inventory,
    ROUND(b.total_debt * 1.0 / NULLIF(b.total_equity, 0), 2) AS debt_to_equity,
    ROUND(i.operating_income * 1.0 / NULLIF(i.interest_expense, 0), 2) AS interest_coverage,
    ROUND(i.revenue * 1.0 / NULLIF(b.total_assets, 0), 2) AS asset_turnover,
    ROUND(i.revenue * 1.0 / NULLIF(b.net_receivables, 0), 2) AS receivables_turnover,
    ROUND(i.cost_of_revenue * 1.0 / NULLIF(b.inventory, 0), 2) AS inventory_turnover
FROM income_statement i
JOIN balance_sheet b ON b.ticker = i.ticker AND b.fiscal_year = i.fiscal_year
JOIN companies c ON c.ticker = i.ticker
ORDER BY c.ticker, i.fiscal_year;
