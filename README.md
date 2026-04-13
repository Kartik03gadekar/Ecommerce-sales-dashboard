# 🛒 E-Commerce Sales Dashboard

**Author:** Kartik Gadekar  
**Tools:** Python · SQL · SQLite · Power BI  
**Dataset:** 5,000 orders across 15 Indian cities (2023–2024)

---

## 📌 Project Overview

An end-to-end data analytics project that simulates a real Indian e-commerce business. Raw transactional data is processed using Python and SQL, and the results are visualised in an interactive Power BI dashboard.

The project covers the full analyst workflow:
1. Data generation & ingestion
2. SQL-based analysis (15 queries)
3. Export to Power BI-ready CSVs
4. Dashboard design with KPIs, trends, and drill-downs

---

## 📂 Project Structure

```
ecommerce-sales-dashboard/
│
├── data/
│   └── ecommerce_sales.csv       # 5,000 orders, 21 columns
│
├── outputs/                      # Query results (import into Power BI)
│   ├── 01_overall_kpis.csv
│   ├── 02_monthly_trend.csv
│   ├── 03_category_performance.csv
│   ├── 04_top_brands.csv
│   ├── 05_city_performance.csv
│   ├── 06_payment_methods.csv
│   ├── 07_channel_performance.csv
│   ├── 08_order_status.csv
│   ├── 09_discount_impact.csv
│   ├── 10_shipping_efficiency.csv
│   ├── 11_yoy_comparison.csv
│   ├── 12_festive_analysis.csv
│   ├── 13_top_subcategories.csv
│   ├── 14_satisfaction_heatmap.csv
│   └── 15_returns_analysis.csv
│
├── generate_data.py              # Generates the dataset
├── run_queries.py                # Runs all SQL queries → exports CSVs
├── sql_queries.sql               # All 15 SQL queries (raw)
└── README.md
```

---

## 🗃️ Dataset Schema

| Column | Type | Description |
|--------|------|-------------|
| order_id | TEXT | Unique order identifier |
| order_date | DATE | Date of order placement |
| ship_date | DATE | Date of shipment |
| category | TEXT | Electronics, Fashion, Home & Kitchen, etc. |
| sub_category | TEXT | Specific product type |
| brand | TEXT | Brand name |
| unit_price | REAL | Price per unit (INR) |
| quantity | INT | Units ordered |
| discount_pct | INT | Discount percentage applied |
| revenue | REAL | Net revenue after discount |
| profit | REAL | Gross profit |
| profit_margin | REAL | Profit margin % |
| city / state | TEXT | Delivery location |
| payment_method | TEXT | UPI, Credit Card, COD, etc. |
| channel | TEXT | Mobile App or Website |
| order_status | TEXT | Delivered / Returned / Cancelled |
| customer_rating | REAL | 1–5 star rating (Delivered orders only) |
| shipping_days | INT | Days from order to shipment |

---

## 📊 SQL Analyses (15 Queries)

| # | Query | Purpose |
|---|-------|---------|
| 01 | Overall KPIs | Revenue, profit, AOV, discount totals |
| 02 | Monthly Trend | 24-month revenue & profit trend |
| 03 | Category Performance | Revenue share and margin by category |
| 04 | Top 10 Brands | Brand-level revenue ranking |
| 05 | City-wise Sales | Geographic revenue distribution |
| 06 | Payment Methods | UPI vs Card vs COD breakdown |
| 07 | Channel Performance | App vs Website comparison |
| 08 | Order Status | Delivered / Returned / Cancelled rates |
| 09 | Discount Impact | How discounts affect margin & rating |
| 10 | Shipping Efficiency | Avg shipping days by category |
| 11 | YoY Comparison | 2023 vs 2024 growth |
| 12 | Festive Analysis | Oct–Dec vs rest of year |
| 13 | Top Sub-categories | Product-level performance |
| 14 | Satisfaction Heatmap | Rating by category × channel |
| 15 | Returns Analysis | Return & cancellation rate by category |

---

## 🚀 How to Run

### Prerequisites
```bash
pip install pandas numpy
```

### Step 1 — Generate Dataset
```bash
python generate_data.py
```

### Step 2 — Run SQL Queries & Export CSVs
```bash
python run_queries.py
```

### Step 3 — Import into Power BI
1. Open Power BI Desktop
2. **Home → Get Data → Text/CSV**
3. Import each CSV from the `/outputs` folder
4. Build visuals using the guide below

---

## 📈 Power BI Dashboard Guide

### Recommended Pages

**Page 1 — Executive Summary**
- KPI cards: Total Revenue, Total Profit, Avg Margin, Total Orders
- Line chart: Monthly Revenue Trend (`02_monthly_trend.csv`)
- Donut chart: Revenue by Category (`03_category_performance.csv`)

**Page 2 — Product & Brand**
- Bar chart: Top 10 Brands by Revenue (`04_top_brands.csv`)
- Table: Top Sub-categories (`13_top_subcategories.csv`)
- Scatter: Revenue vs Margin by Category

**Page 3 — Geography**
- Map / Bar chart: City-wise Revenue (`05_city_performance.csv`)
- Stacked bar: Category mix by city

**Page 4 — Operations**
- Bar: Payment Method Usage (`06_payment_methods.csv`)
- Bar: Channel Performance (`07_channel_performance.csv`)
- Table: Order Status Summary (`08_order_status.csv`)
- Line: Discount Impact on Margin (`09_discount_impact.csv`)

**Page 5 — Seasonal Insights**
- Column chart: YoY Comparison (`11_yoy_comparison.csv`)
- Card: Festive vs Off-season Revenue (`12_festive_analysis.csv`)
- Heatmap: Customer Satisfaction (`14_satisfaction_heatmap.csv`)

---

## 💡 Key Insights

- **Electronics** is the highest-revenue category; **Home & Kitchen** has the best profit margin
- **UPI** accounts for the largest share of payment transactions
- **Festive season (Oct–Dec)** drives ~35% of annual revenue
- Orders with **>20% discount** show diminishing margin returns
- **Mobile App** orders have higher avg ratings than Website orders

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python (Pandas, NumPy) | Data generation & processing |
| SQLite | In-memory SQL execution |
| SQL | 15 analytical queries |
| Power BI | Dashboard visualisation |

---

## 📧 Contact

**Kartik Gadekar**  
[LinkedIn](https://www.linkedin.com/in/kartik-gadekar-649671259/) · [GitHub](https://github.com/Kartik03gadekar) · [Twitter/X](https://x.com/kartik_gadekar1)
