-- 01_create_tables.sql  |  Slice Street Pizza (fictional) | Azure SQL Database
-- Run once in the Query editor. Dimensions = descriptive tables. Facts = event tables.

CREATE TABLE dbo.dim_store (
  store_id VARCHAR(10) PRIMARY KEY, store_name NVARCHAR(100), area NVARCHAR(50),
  postcode_district VARCHAR(10), opened_date DATE);

CREATE TABLE dbo.dim_item (
  item_id VARCHAR(10) PRIMARY KEY, item_name NVARCHAR(100), category NVARCHAR(30), size NVARCHAR(20),
  price_gbp DECIMAL(8,2), is_vegetarian CHAR(1), contains_gluten CHAR(1), contains_dairy CHAR(1));

CREATE TABLE dbo.dim_customer (
  customer_id VARCHAR(12) PRIMARY KEY, first_name NVARCHAR(50), last_initial CHAR(1),
  mobile_masked VARCHAR(20), email_hash VARCHAR(64), postcode_district VARCHAR(10),
  signup_date DATE, marketing_opt_in CHAR(1));
INSERT INTO dbo.dim_customer (customer_id, first_name) VALUES ('GUEST','Guest');

CREATE TABLE dbo.dim_driver (
  driver_id VARCHAR(10) PRIMARY KEY, driver_name NVARCHAR(50), vehicle_type VARCHAR(20),
  start_date DATE, store_id VARCHAR(10));

CREATE TABLE dbo.dim_promo (
  promo_code VARCHAR(20) PRIMARY KEY, description NVARCHAR(100), discount_type VARCHAR(10),
  value DECIMAL(8,2), valid_from DATE, valid_to DATE);

CREATE TABLE dbo.fact_order (
  order_id VARCHAR(30) PRIMARY KEY, order_datetime DATETIME2, store_id VARCHAR(10), customer_id VARCHAR(12),
  channel VARCHAR(20), order_type VARCHAR(15), delivery_district VARCHAR(10), driver_id VARCHAR(10),
  promo_code VARCHAR(20), payment_method VARCHAR(30), order_status VARCHAR(15),
  dispatched_datetime DATETIME2, delivered_datetime DATETIME2,
  discount_gbp DECIMAL(8,2), delivery_fee_gbp DECIMAL(8,2), tip_gbp DECIMAL(8,2));

CREATE TABLE dbo.fact_order_line (
  order_id VARCHAR(30), line_no INT, item_id VARCHAR(10), quantity INT, unit_price_gbp DECIMAL(8,2),
  line_total_gbp DECIMAL(10,2), line_net_gbp DECIMAL(10,2), line_vat_gbp DECIMAL(10,2),
  CONSTRAINT pk_fact_order_line PRIMARY KEY (order_id, line_no));

CREATE TABLE dbo.fact_complaint (
  complaint_id VARCHAR(20) PRIMARY KEY, order_id VARCHAR(30), created_at DATETIME2,
  category NVARCHAR(30), status VARCHAR(15), resolution_type VARCHAR(20), resolution_amount_gbp DECIMAL(8,2));

CREATE TABLE dbo.etl_run_log (
  log_id INT IDENTITY(1,1) PRIMARY KEY, run_id VARCHAR(60), pipeline_name VARCHAR(100),
  status VARCHAR(20), logged_at_utc DATETIME2 DEFAULT SYSUTCDATETIME());
