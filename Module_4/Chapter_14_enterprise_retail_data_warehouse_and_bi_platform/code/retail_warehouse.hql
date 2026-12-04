CREATE DATABASE IF NOT EXISTS retail_warehouse;
USE retail_warehouse;
CREATE TABLE IF NOT EXISTS retail_staging(txn_id INT,product_category STRING,region STRING,quantity INT,unit_price DOUBLE,year INT,month INT)
ROW FORMAT DELIMITED FIELDS TERMINATED BY ',' STORED AS TEXTFILE;
LOAD DATA LOCAL INPATH 'data/retail.csv'
OVERWRITE INTO TABLE retail_staging;
SELECT product_category,SUM(quantity*unit_price) AS revenue FROM retail_staging GROUP BY product_category;
SELECT year,month,SUM(quantity*unit_price) AS monthly_revenue FROM retail_staging GROUP BY year,month ORDER BY year,month;
