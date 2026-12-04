-- 02_dim_date.sql | builds a calendar table for 2026 (UK weekend = Sat/Sun)
CREATE TABLE dbo.dim_date (
  [date] DATE PRIMARY KEY, [year] INT, [month] INT, month_name VARCHAR(12), day_name VARCHAR(12),
  day_of_week_num INT, week_of_year INT, is_weekend BIT, special_day VARCHAR(30));
WITH d AS (SELECT CAST('2026-01-01' AS DATE) AS dt UNION ALL SELECT DATEADD(DAY,1,dt) FROM d WHERE dt < '2026-12-31')
INSERT INTO dbo.dim_date
SELECT dt, YEAR(dt), MONTH(dt), DATENAME(MONTH,dt), DATENAME(WEEKDAY,dt),
       ((DATEPART(WEEKDAY,dt)+@@DATEFIRST-2)%7)+1, DATEPART(ISO_WEEK,dt),
       CASE WHEN DATENAME(WEEKDAY,dt) IN ('Saturday','Sunday') THEN 1 ELSE 0 END,
       CASE WHEN dt='2026-10-31' THEN 'Halloween' WHEN dt='2026-11-05' THEN 'Bonfire Night'
            WHEN dt='2026-12-25' THEN 'Christmas Day' ELSE NULL END
FROM d OPTION (MAXRECURSION 400);
