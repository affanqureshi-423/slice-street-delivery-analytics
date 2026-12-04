-- 03_views.sql | enriched views used by the dashboard (run after the data is loaded)
GO
CREATE OR ALTER VIEW dbo.vw_order_enriched AS
SELECT o.*,
  CAST(o.order_datetime AS DATE) AS order_date,
  DATEPART(HOUR, o.order_datetime) AS order_hour,
  CASE WHEN DATEPART(HOUR, o.order_datetime) BETWEEN 17 AND 20 THEN 1 ELSE 0 END AS is_peak_hour,
  ISNULL(l.subtotal_gbp,0) AS subtotal_gbp,
  ISNULL(l.subtotal_gbp,0) - o.discount_gbp + o.delivery_fee_gbp + o.tip_gbp AS total_paid_gbp,
  CASE WHEN o.order_status='Delivered' THEN DATEDIFF(MINUTE, o.order_datetime, o.delivered_datetime) END AS delivery_minutes,
  CASE WHEN o.order_status='Delivered' AND DATEDIFF(MINUTE, o.order_datetime, o.delivered_datetime) <= 30 THEN 1 ELSE 0 END AS is_on_time
FROM dbo.fact_order o
LEFT JOIN (SELECT order_id, SUM(line_total_gbp) AS subtotal_gbp FROM dbo.fact_order_line GROUP BY order_id) l
  ON l.order_id = o.order_id;
GO
CREATE OR ALTER VIEW dbo.vw_line_enriched AS
SELECT l.*, i.item_name, i.category, i.size, i.is_vegetarian
FROM dbo.fact_order_line l JOIN dbo.dim_item i ON i.item_id = l.item_id;
GO
CREATE OR ALTER VIEW dbo.gold_daily_store_kpi AS
SELECT order_date, store_id, COUNT(*) AS orders, SUM(total_paid_gbp) AS revenue_gbp,
       AVG(delivery_minutes*1.0) AS avg_delivery_minutes,
       SUM(is_on_time)*100.0/NULLIF(SUM(CASE WHEN order_status='Delivered' THEN 1 ELSE 0 END),0) AS on_time_pct
FROM dbo.vw_order_enriched WHERE order_status IN ('Delivered','Collected') GROUP BY order_date, store_id;
GO
CREATE OR ALTER VIEW dbo.gold_district_delivery AS
SELECT store_id, delivery_district, COUNT(*) AS delivered_orders, AVG(delivery_minutes*1.0) AS avg_minutes,
       SUM(is_on_time)*100.0/COUNT(*) AS on_time_pct
FROM dbo.vw_order_enriched WHERE order_status='Delivered' GROUP BY store_id, delivery_district;
GO
CREATE OR ALTER VIEW dbo.gold_driver_scorecard AS
SELECT d.driver_id, d.driver_name, d.store_id, COUNT(*) AS deliveries, AVG(o.delivery_minutes*1.0) AS avg_minutes,
       SUM(o.is_on_time)*100.0/COUNT(*) AS on_time_pct
FROM dbo.vw_order_enriched o JOIN dbo.dim_driver d ON d.driver_id=o.driver_id
WHERE o.order_status='Delivered' GROUP BY d.driver_id, d.driver_name, d.store_id;
GO
CREATE OR ALTER VIEW dbo.gold_item_performance AS
SELECT item_name, category, SUM(quantity) AS units, SUM(line_net_gbp) AS net_revenue_gbp
FROM dbo.vw_line_enriched GROUP BY item_name, category;
GO
