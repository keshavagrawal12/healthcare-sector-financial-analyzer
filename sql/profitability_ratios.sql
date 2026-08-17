-- Profitability Ratios by ticker and fiscal year
--
-- Gross Margin     = Gross Profit / Revenue
--   Pricing power and direct cost efficiency. Expect a sharp split between
--   capital-light branded pharma (typically high) and device/diagnostics
--   makers with heavier COGS exposure — and a structurally different
--   picture again for UNH, where "cost of revenue" (medical claims paid)
--   isn't really analogous to a manufacturer's COGS.
--
-- Operating Margin = Operating Income / Revenue
--   Profitability after operating costs (R&D, SG&A) but before interest and
--   tax — a cleaner read on core business efficiency than net margin.
--
-- Net Margin       = Net Income / Revenue
--   Bottom-line profitability; more exposed to one-off items (litigation
--   charges, impairments, tax events) than the other two, so a dip here
--   without a matching dip in operating margin is worth a second look.
--
-- Return on Equity (ROE) = Net Income / Total Equity
--   Profitability relative to shareholders' capital. Can be inflated by
--   heavy leverage (a small equity base) rather than genuinely strong
--   operations — cross-check against Day 6's leverage ratios before
--   treating a high ROE as a pure quality signal.
--
-- Return on Assets (ROA) = Net Income / Total Assets
--   Profitability relative to the full asset base, independent of how
--   it's financed — a useful counter-check against ROE for the same reason.

SELECT
    c.ticker,
    c.name,
    c.sub_industry,
    i.fiscal_year,
    i.revenue,
    i.gross_profit,
    i.operating_income,
    i.net_income,
    b.total_equity,
    b.total_assets,
    ROUND(i.gross_profit * 1.0 / NULLIF(i.revenue, 0), 4) AS gross_margin,
    ROUND(i.operating_income * 1.0 / NULLIF(i.revenue, 0), 4) AS operating_margin,
    ROUND(i.net_income * 1.0 / NULLIF(i.revenue, 0), 4) AS net_margin,
    ROUND(i.net_income * 1.0 / NULLIF(b.total_equity, 0), 4) AS roe,
    ROUND(i.net_income * 1.0 / NULLIF(b.total_assets, 0), 4) AS roa
FROM income_statement i
JOIN balance_sheet b ON b.ticker = i.ticker AND b.fiscal_year = i.fiscal_year
JOIN companies c ON c.ticker = i.ticker
ORDER BY c.ticker, i.fiscal_year;
