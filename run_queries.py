"""
run_queries.py
──────────────
Loads ecommerce_sales.csv into SQLite, runs all 15 SQL analyses,
exports each result as a CSV inside /outputs — ready to import into Power BI.
"""

import sqlite3
import pandas as pd
import os

DB_PATH  = "ecommerce.db"
CSV_PATH = "data/ecommerce_sales.csv"
OUT_DIR  = "outputs"
SQL_FILE = "sql_queries.sql"

os.makedirs(OUT_DIR, exist_ok=True)

# ── Load CSV into SQLite ──────────────────────────────────
print("Loading dataset into SQLite...")
df = pd.read_csv(CSV_PATH)
conn = sqlite3.connect(DB_PATH)
df.to_sql("ecommerce_sales", conn, if_exists="replace", index=False)
print(f"  {len(df)} rows loaded.\n")

# ── Named queries dict ────────────────────────────────────
QUERIES = {
    "01_overall_kpis": """
        SELECT
            COUNT(*)                          AS total_orders,
            ROUND(SUM(revenue), 2)            AS total_revenue,
            ROUND(SUM(profit), 2)             AS total_profit,
            ROUND(AVG(profit_margin), 2)      AS avg_profit_margin_pct,
            ROUND(SUM(revenue)/COUNT(*), 2)   AS avg_order_value,
            ROUND(SUM(discount_amt), 2)       AS total_discounts_given
        FROM ecommerce_sales WHERE order_status = 'Delivered'
    """,
    "02_monthly_trend": """
        SELECT strftime('%Y-%m', order_date) AS year_month,
               COUNT(*) AS orders,
               ROUND(SUM(revenue),2) AS revenue,
               ROUND(SUM(profit),2)  AS profit,
               ROUND(AVG(profit_margin),2) AS avg_margin
        FROM ecommerce_sales WHERE order_status='Delivered'
        GROUP BY year_month ORDER BY year_month
    """,
    "03_category_performance": """
        SELECT category, COUNT(*) AS orders,
               ROUND(SUM(revenue),2) AS revenue,
               ROUND(SUM(profit),2)  AS profit,
               ROUND(AVG(profit_margin),2) AS avg_margin_pct
        FROM ecommerce_sales WHERE order_status='Delivered'
        GROUP BY category ORDER BY revenue DESC
    """,
    "04_top_brands": """
        SELECT brand, category, COUNT(*) AS orders,
               ROUND(SUM(revenue),2) AS revenue,
               ROUND(SUM(profit),2)  AS profit,
               ROUND(AVG(profit_margin),2) AS avg_margin
        FROM ecommerce_sales WHERE order_status='Delivered'
        GROUP BY brand ORDER BY revenue DESC LIMIT 10
    """,
    "05_city_performance": """
        SELECT city, state, COUNT(*) AS orders,
               ROUND(SUM(revenue),2) AS revenue,
               ROUND(SUM(profit),2)  AS profit,
               ROUND(AVG(customer_rating),2) AS avg_rating
        FROM ecommerce_sales WHERE order_status='Delivered'
        GROUP BY city ORDER BY revenue DESC
    """,
    "06_payment_methods": """
        SELECT payment_method, COUNT(*) AS orders,
               ROUND(SUM(revenue),2) AS revenue,
               ROUND(COUNT(*)*100.0/(SELECT COUNT(*) FROM ecommerce_sales),2) AS usage_pct
        FROM ecommerce_sales
        GROUP BY payment_method ORDER BY orders DESC
    """,
    "07_channel_performance": """
        SELECT channel, COUNT(*) AS orders,
               ROUND(SUM(revenue),2) AS revenue,
               ROUND(AVG(profit_margin),2) AS avg_margin,
               ROUND(AVG(customer_rating),2) AS avg_rating
        FROM ecommerce_sales WHERE order_status='Delivered'
        GROUP BY channel
    """,
    "08_order_status": """
        SELECT order_status, COUNT(*) AS orders,
               ROUND(COUNT(*)*100.0/(SELECT COUNT(*) FROM ecommerce_sales),2) AS pct
        FROM ecommerce_sales GROUP BY order_status ORDER BY orders DESC
    """,
    "09_discount_impact": """
        SELECT discount_pct, COUNT(*) AS orders,
               ROUND(AVG(revenue),2)         AS avg_order_value,
               ROUND(AVG(profit_margin),2)   AS avg_margin,
               ROUND(AVG(customer_rating),2) AS avg_rating
        FROM ecommerce_sales WHERE order_status='Delivered'
        GROUP BY discount_pct ORDER BY discount_pct
    """,
    "10_shipping_efficiency": """
        SELECT category,
               ROUND(AVG(shipping_days),2)   AS avg_shipping_days,
               MIN(shipping_days)            AS fastest,
               MAX(shipping_days)            AS slowest,
               ROUND(AVG(customer_rating),2) AS avg_rating
        FROM ecommerce_sales WHERE order_status='Delivered'
        GROUP BY category ORDER BY avg_shipping_days
    """,
    "11_yoy_comparison": """
        SELECT strftime('%Y', order_date) AS year,
               COUNT(*) AS orders,
               ROUND(SUM(revenue),2) AS revenue,
               ROUND(SUM(profit),2)  AS profit,
               ROUND(AVG(profit_margin),2) AS avg_margin
        FROM ecommerce_sales WHERE order_status='Delivered'
        GROUP BY year ORDER BY year
    """,
    "12_festive_analysis": """
        SELECT
            CASE WHEN CAST(strftime('%m',order_date) AS INTEGER) BETWEEN 10 AND 12
                 THEN 'Festive (Oct-Dec)' ELSE 'Off-Season (Jan-Sep)' END AS season,
            COUNT(*) AS orders,
            ROUND(SUM(revenue),2) AS revenue,
            ROUND(SUM(profit),2)  AS profit
        FROM ecommerce_sales WHERE order_status='Delivered'
        GROUP BY season
    """,
    "13_top_subcategories": """
        SELECT category, sub_category,
               COUNT(*) AS orders,
               ROUND(SUM(revenue),2) AS revenue,
               ROUND(SUM(profit),2)  AS profit,
               ROUND(AVG(profit_margin),2) AS avg_margin
        FROM ecommerce_sales WHERE order_status='Delivered'
        GROUP BY sub_category ORDER BY revenue DESC LIMIT 15
    """,
    "14_satisfaction_heatmap": """
        SELECT category, channel,
               ROUND(AVG(customer_rating),2) AS avg_rating,
               COUNT(*) AS rated_orders
        FROM ecommerce_sales
        WHERE order_status='Delivered' AND customer_rating IS NOT NULL
        GROUP BY category, channel ORDER BY category, channel
    """,
    "15_returns_analysis": """
        SELECT category, COUNT(*) AS total_orders,
               SUM(CASE WHEN order_status='Returned'  THEN 1 ELSE 0 END) AS returns,
               SUM(CASE WHEN order_status='Cancelled' THEN 1 ELSE 0 END) AS cancellations,
               ROUND(SUM(CASE WHEN order_status='Returned' THEN 1.0 ELSE 0 END)/COUNT(*)*100,2) AS return_rate_pct
        FROM ecommerce_sales GROUP BY category ORDER BY return_rate_pct DESC
    """,
}

# ── Run all queries and export ────────────────────────────
print("Running queries and exporting CSVs...\n")
for name, query in QUERIES.items():
    result = pd.read_sql_query(query, conn)
    out_path = os.path.join(OUT_DIR, f"{name}.csv")
    result.to_csv(out_path, index=False)
    print(f"  ✓  {name}.csv  ({len(result)} rows)")

conn.close()
print("\nAll done! Import CSVs from /outputs into Power BI.")
