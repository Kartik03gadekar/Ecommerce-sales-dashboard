-- ============================================================
--  E-Commerce Sales Dashboard  |  SQL Queries
--  Author : Kartik Gadekar
--  Dataset : ecommerce_sales.csv  (5,000 orders, 2023-2024)
-- ============================================================

-- ── TABLE DEFINITION ──────────────────────────────────────
CREATE TABLE IF NOT EXISTS ecommerce_sales (
    order_id        TEXT PRIMARY KEY,
    order_date      DATE,
    ship_date       DATE,
    category        TEXT,
    sub_category    TEXT,
    brand           TEXT,
    unit_price      REAL,
    quantity        INTEGER,
    discount_pct    INTEGER,
    discount_amt    REAL,
    revenue         REAL,
    cost            REAL,
    profit          REAL,
    profit_margin   REAL,
    city            TEXT,
    state           TEXT,
    payment_method  TEXT,
    channel         TEXT,
    order_status    TEXT,
    customer_rating REAL,
    shipping_days   INTEGER
);


-- ══════════════════════════════════════════════════════════
--  1. OVERALL KPIs
-- ══════════════════════════════════════════════════════════

-- Total Revenue, Profit, Orders, Avg Order Value
SELECT
    COUNT(*)                          AS total_orders,
    ROUND(SUM(revenue), 2)            AS total_revenue,
    ROUND(SUM(profit), 2)             AS total_profit,
    ROUND(AVG(profit_margin), 2)      AS avg_profit_margin_pct,
    ROUND(SUM(revenue)/COUNT(*), 2)   AS avg_order_value,
    ROUND(SUM(discount_amt), 2)       AS total_discounts_given
FROM ecommerce_sales
WHERE order_status = 'Delivered';


-- ══════════════════════════════════════════════════════════
--  2. MONTHLY REVENUE TREND
-- ══════════════════════════════════════════════════════════

SELECT
    strftime('%Y', order_date)        AS year,
    strftime('%m', order_date)        AS month,
    strftime('%Y-%m', order_date)     AS year_month,
    COUNT(*)                          AS total_orders,
    ROUND(SUM(revenue), 2)            AS monthly_revenue,
    ROUND(SUM(profit), 2)             AS monthly_profit,
    ROUND(AVG(profit_margin), 2)      AS avg_margin
FROM ecommerce_sales
WHERE order_status = 'Delivered'
GROUP BY year_month
ORDER BY year_month;


-- ══════════════════════════════════════════════════════════
--  3. REVENUE & PROFIT BY CATEGORY
-- ══════════════════════════════════════════════════════════

SELECT
    category,
    COUNT(*)                          AS orders,
    ROUND(SUM(revenue), 2)            AS revenue,
    ROUND(SUM(profit), 2)             AS profit,
    ROUND(AVG(profit_margin), 2)      AS avg_margin_pct,
    ROUND(SUM(revenue)*100.0/
        (SELECT SUM(revenue) FROM ecommerce_sales
         WHERE order_status='Delivered'), 2) AS revenue_share_pct
FROM ecommerce_sales
WHERE order_status = 'Delivered'
GROUP BY category
ORDER BY revenue DESC;


-- ══════════════════════════════════════════════════════════
--  4. TOP 10 BRANDS BY REVENUE
-- ══════════════════════════════════════════════════════════

SELECT
    brand,
    category,
    COUNT(*)                AS orders,
    ROUND(SUM(revenue), 2)  AS total_revenue,
    ROUND(SUM(profit), 2)   AS total_profit,
    ROUND(AVG(profit_margin),2) AS avg_margin
FROM ecommerce_sales
WHERE order_status = 'Delivered'
GROUP BY brand
ORDER BY total_revenue DESC
LIMIT 10;


-- ══════════════════════════════════════════════════════════
--  5. CITY-WISE SALES PERFORMANCE
-- ══════════════════════════════════════════════════════════

SELECT
    city,
    state,
    COUNT(*)                AS orders,
    ROUND(SUM(revenue), 2)  AS revenue,
    ROUND(SUM(profit), 2)   AS profit,
    ROUND(AVG(customer_rating), 2) AS avg_rating
FROM ecommerce_sales
WHERE order_status = 'Delivered'
GROUP BY city
ORDER BY revenue DESC;


-- ══════════════════════════════════════════════════════════
--  6. PAYMENT METHOD BREAKDOWN
-- ══════════════════════════════════════════════════════════

SELECT
    payment_method,
    COUNT(*)                                    AS orders,
    ROUND(SUM(revenue), 2)                      AS revenue,
    ROUND(COUNT(*)*100.0/
        (SELECT COUNT(*) FROM ecommerce_sales), 2) AS usage_pct
FROM ecommerce_sales
GROUP BY payment_method
ORDER BY orders DESC;


-- ══════════════════════════════════════════════════════════
--  7. CHANNEL PERFORMANCE (App vs Website)
-- ══════════════════════════════════════════════════════════

SELECT
    channel,
    COUNT(*)                AS orders,
    ROUND(SUM(revenue), 2)  AS revenue,
    ROUND(AVG(profit_margin), 2) AS avg_margin,
    ROUND(AVG(customer_rating), 2) AS avg_rating
FROM ecommerce_sales
WHERE order_status = 'Delivered'
GROUP BY channel;


-- ══════════════════════════════════════════════════════════
--  8. ORDER STATUS SUMMARY (Delivered / Returned / Cancelled)
-- ══════════════════════════════════════════════════════════

SELECT
    order_status,
    COUNT(*)   AS orders,
    ROUND(COUNT(*)*100.0/(SELECT COUNT(*) FROM ecommerce_sales), 2) AS pct
FROM ecommerce_sales
GROUP BY order_status
ORDER BY orders DESC;


-- ══════════════════════════════════════════════════════════
--  9. DISCOUNT IMPACT ANALYSIS
-- ══════════════════════════════════════════════════════════

SELECT
    discount_pct,
    COUNT(*)                          AS orders,
    ROUND(AVG(revenue), 2)            AS avg_order_value,
    ROUND(AVG(profit_margin), 2)      AS avg_margin,
    ROUND(AVG(customer_rating), 2)    AS avg_rating
FROM ecommerce_sales
WHERE order_status = 'Delivered'
GROUP BY discount_pct
ORDER BY discount_pct;


-- ══════════════════════════════════════════════════════════
--  10. SHIPPING EFFICIENCY
-- ══════════════════════════════════════════════════════════

SELECT
    category,
    ROUND(AVG(shipping_days), 2)     AS avg_shipping_days,
    MIN(shipping_days)               AS fastest,
    MAX(shipping_days)               AS slowest,
    ROUND(AVG(customer_rating), 2)   AS avg_rating
FROM ecommerce_sales
WHERE order_status = 'Delivered'
GROUP BY category
ORDER BY avg_shipping_days;


-- ══════════════════════════════════════════════════════════
--  11. YEAR-OVER-YEAR COMPARISON (2023 vs 2024)
-- ══════════════════════════════════════════════════════════

SELECT
    strftime('%Y', order_date)   AS year,
    COUNT(*)                     AS orders,
    ROUND(SUM(revenue), 2)       AS revenue,
    ROUND(SUM(profit), 2)        AS profit,
    ROUND(AVG(profit_margin), 2) AS avg_margin,
    ROUND(AVG(customer_rating), 2) AS avg_rating
FROM ecommerce_sales
WHERE order_status = 'Delivered'
GROUP BY year
ORDER BY year;


-- ══════════════════════════════════════════════════════════
--  12. FESTIVE SEASON ANALYSIS (Oct-Dec vs Rest of Year)
-- ══════════════════════════════════════════════════════════

SELECT
    CASE
        WHEN CAST(strftime('%m', order_date) AS INTEGER) BETWEEN 10 AND 12
        THEN 'Festive Season (Oct-Dec)'
        ELSE 'Off Season (Jan-Sep)'
    END AS season,
    COUNT(*)                     AS orders,
    ROUND(SUM(revenue), 2)       AS revenue,
    ROUND(SUM(profit), 2)        AS profit,
    ROUND(AVG(profit_margin), 2) AS avg_margin
FROM ecommerce_sales
WHERE order_status = 'Delivered'
GROUP BY season;


-- ══════════════════════════════════════════════════════════
--  13. TOP PERFORMING SUB-CATEGORIES
-- ══════════════════════════════════════════════════════════

SELECT
    category,
    sub_category,
    COUNT(*)                AS orders,
    ROUND(SUM(revenue), 2)  AS revenue,
    ROUND(SUM(profit), 2)   AS profit,
    ROUND(AVG(profit_margin),2) AS avg_margin
FROM ecommerce_sales
WHERE order_status = 'Delivered'
GROUP BY sub_category
ORDER BY revenue DESC
LIMIT 15;


-- ══════════════════════════════════════════════════════════
--  14. CUSTOMER SATISFACTION HEATMAP BY CATEGORY + CHANNEL
-- ══════════════════════════════════════════════════════════

SELECT
    category,
    channel,
    ROUND(AVG(customer_rating), 2) AS avg_rating,
    COUNT(*)                       AS rated_orders
FROM ecommerce_sales
WHERE order_status = 'Delivered'
  AND customer_rating IS NOT NULL
GROUP BY category, channel
ORDER BY category, channel;


-- ══════════════════════════════════════════════════════════
--  15. RETURNS ANALYSIS BY CATEGORY
-- ══════════════════════════════════════════════════════════

SELECT
    category,
    COUNT(*) AS total_orders,
    SUM(CASE WHEN order_status = 'Returned'  THEN 1 ELSE 0 END) AS returns,
    SUM(CASE WHEN order_status = 'Cancelled' THEN 1 ELSE 0 END) AS cancellations,
    ROUND(SUM(CASE WHEN order_status='Returned' THEN 1.0 ELSE 0 END)/COUNT(*)*100, 2) AS return_rate_pct
FROM ecommerce_sales
GROUP BY category
ORDER BY return_rate_pct DESC;
