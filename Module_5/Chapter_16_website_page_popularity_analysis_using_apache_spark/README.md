# Chapter 16: Website page popularity analysis using Apache Spark

## Aim
Count page visits and display the five most visited pages.

## Requirements
Java JDK and PySpark installed (`pip install -r requirements.txt`).

## Run steps
Run from this chapter folder:
```bash
python3 code/page_popularity.py | tee output/run_output.txt
```
Or use `spark-submit code/page_popularity.py`.

## Notes
These programs use Spark local mode (`local[*]`), not a multi-node Spark cluster. `groupBy` groups pages, `count` counts visits, `orderBy` sorts and `limit(5)` displays the top five.
