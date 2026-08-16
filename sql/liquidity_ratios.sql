-- Liquidity Ratios by ticker and fiscal year
--
-- Current Ratio   = Total Current Assets / Total Current Liabilities
--   Measures ability to cover short-term obligations with short-term assets.
--   Below 1.0 means current liabilities exceed current assets.
--
-- Quick Ratio     = (Total Current Assets - Inventory) / Total Current Liabilities
--   Same idea, but excludes inventory (least liquid current asset) — a
--   stricter test of near-term solvency. Most relevant for companies
--   holding meaningful inventory; less differentiating for insurers (UNH)
--   which hold little to none.
--
-- Working Capital = Total Current Assets - Total Current Liabilities
--   Absolute dollar cushion, not a ratio — useful alongside the ratios
--   since a "healthy" ratio on a small asset base means less in practice
--   than the same ratio on a large one.

SELECT
    c.ticker,
    c.name,
    c.sub_industry,
    b.fiscal_year,
    b.total_current_assets,
    b.total_current_liabilities,
    b.inventory,
    ROUND(b.total_current_assets * 1.0 / NULLIF(b.total_current_liabilities, 0), 2)
        AS current_ratio,
    ROUND((b.total_current_assets - b.inventory) * 1.0 / NULLIF(b.total_current_liabilities, 0), 2)
        AS quick_ratio,
    ROUND(b.total_current_assets - b.total_current_liabilities, 0)
        AS working_capital
FROM balance_sheet b
JOIN companies c ON c.ticker = b.ticker
ORDER BY c.ticker, b.fiscal_year;
