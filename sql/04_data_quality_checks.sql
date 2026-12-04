-- 04_data_quality_checks.sql | every query should return the "expected" result
SELECT 'duplicate orders' AS test, COUNT(*)-COUNT(DISTINCT order_id) AS result, 0 AS expected FROM dbo.fact_order;
SELECT 'bad quantity/price lines', COUNT(*), 0 FROM dbo.fact_order_line WHERE quantity<=0 OR unit_price_gbp IS NULL;
SELECT 'orphan lines (no order)', COUNT(*), 0 FROM dbo.fact_order_line l LEFT JOIN dbo.fact_order o ON o.order_id=l.order_id WHERE o.order_id IS NULL;
SELECT 'delivered before dispatched', COUNT(*), 0 FROM dbo.fact_order WHERE delivered_datetime < dispatched_datetime;
SELECT 'unknown stores', COUNT(*), 0 FROM dbo.fact_order WHERE store_id NOT IN (SELECT store_id FROM dbo.dim_store);
SELECT 'VAT check (vat = total - total/1.2)', COUNT(*), 0 FROM dbo.fact_order_line WHERE ABS(line_vat_gbp - (line_total_gbp - ROUND(line_total_gbp/1.2,2))) > 0.01;
SELECT 'unmasked mobile numbers', COUNT(*), 0 FROM dbo.dim_customer WHERE mobile_masked NOT LIKE '%*%' AND customer_id <> 'GUEST';
SELECT channel, COUNT(*) FROM dbo.fact_order GROUP BY channel;   -- expect 6 values (App, Website, Just Eat, Uber Eats, Phone, In-Store) plus Unknown
