# Chapter 14: Enterprise retail data warehouse and BI platform

## Aim
Create a Hive warehouse, load retail records and calculate revenue by product category and month.

## Requirements
Hive configured with Hadoop. A Python local fallback is included.

## Run steps
**Hive**
```bash
hive -f code/retail_warehouse.hql
```
**Local fallback**
```bash
python3 code/retail_warehouse_local.py data/retail.csv | tee output/run_output.txt
```

## Notes
The simplified Hive demonstration covers staging and revenue queries. ORC, ARRAY/STRUCT, dynamic partitions, bucketing and HiveServer2 require additional configuration.
