# Afficionado Coffee Roasters — Product Optimization & Revenue Contribution Analysis

## Project overview
This project analyzes the supplied coffee shop transaction workbook to understand product popularity, revenue contribution, category mix, and store performance.

## Dataset facts (from the uploaded workbook)
- Source sheet: `Transactions`
- Rows: 149,116
- Unique transaction IDs: 149,116
- Product IDs: 80
- Store locations: 3
- Date range: 2023-01-01 to 2023-06-30
- Total units: 214,470
- Recalculated revenue: $698,812.33

**Important:** The uploaded file covers January–June 2023, not 2025. The workbook has 17 transaction columns, including an existing `Revenue` field and derived calendar fields. It does not contain a `Balance` column. This repository follows the uploaded file rather than the brief's inconsistent description.

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Run `pip install -r requirements.txt`.
4. Run the dashboard with `streamlit run app.py`.

## Files
- `app.py` — interactive Streamlit dashboard
- `analysis.py` — reproducible product and category aggregations
- `data/transactions_clean.csv` — cleaned transaction-level data
- `data/product_performance.csv` — product-level KPIs and rankings
- `data/category_performance.csv` — category revenue and unit summary
- `data/product_type_performance.csv` — product-type performance
- `data/store_performance.csv` — store-level summary
- `data/pareto_product_contribution.csv` — cumulative revenue contribution
- `research_paper.pdf` — project research-style report
- `charts/` — charts used in the report

## Metric definitions
- Revenue = transaction quantity × unit price
- Product revenue contribution (%) = product revenue ÷ total revenue × 100
- Category revenue share (%) = category revenue ÷ total revenue × 100
- Product efficiency (operational definition) = product revenue per product ID/SKU

## Notes
The workbook is transaction-line data. Product-level totals are grouped by product ID and descriptive product fields. No cost, margin, or expense columns are present, so this project measures revenue contribution, not profit or profitability.
