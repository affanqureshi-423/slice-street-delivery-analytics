# Slice Street Pizza: Delivery Analytics Platform (Azure Data Factory + Power BI)

> Personal portfolio project built on **synthetic (made-up) data** for a fictional London pizza-delivery brand. Not affiliated with any real company.

![CI](https://github.com/YOUR-USERNAME/slice-street-delivery-analytics/actions/workflows/ci.yml/badge.svg)

## 1. Business problem
A three-branch pizza business (Eltham, Woolwich, Bexleyheath) receives messy order files from its till system and delivery apps. Managers need trusted daily numbers on revenue, delivery speed, driver performance, promotions and complaints.

## 2. Architecture
```mermaid
flowchart LR
  A[Raw CSV/JSON files] --> B[ADLS Gen2: landing]
  B -->|ADF Copy + ForEach| C[bronze: Parquet]
  C -->|ADF Mapping Data Flows| D[silver: cleaned]
  C -->|rejects| Q[silver/quarantine]
  D -->|ADF Copy upsert| E[(Azure SQL: star schema)]
  E --> F[Power BI dashboards]
  G[ADF schedule trigger + alerts + run log] -.-> B
```

## 3. Key results (fill in with YOUR numbers)
- Processed **X** orders / **Y** order lines across 3 branches
- Removed **N** duplicate orders and quarantined **M** invalid delivery timelines
- Dashboard insight: *(for example, one driver per branch is slower than the rest)*

## 4. Tech stack
Azure Data Factory, ADLS Gen2, Mapping Data Flows, Azure SQL Database, Key Vault (optional), Power BI, GitHub Actions, Python, SQL.

## 5. Data model (star schema)
Facts: `fact_order`, `fact_order_line`, `fact_complaint`. Dimensions: `dim_store`, `dim_item`, `dim_customer`, `dim_driver`, `dim_promo`, `dim_date`. Add a diagram image in `docs/images/`.

## 6. Data quality and testing
List the problems found (duplicates, mixed date formats, negative quantities, impossible delivery times...) and how each is handled. Mention SQL checks in `sql/04_data_quality_checks.sql` and the automated tests in `tests/`.

## 7. Security and privacy (UK GDPR)
Mobile numbers masked, emails hashed, surnames reduced to initials, secrets kept out of Git.

## 8. How to run
1. Run `python scripts/generate_data.py` to recreate the data.  2. Follow the guide in `docs/`.

## 9. Dashboard screenshots
Add 3 to 4 images from `docs/images/`.

## 10. What I learned / next steps
Incremental loads with upsert, cost control, CI. Next: Databricks version of the same pipeline.
