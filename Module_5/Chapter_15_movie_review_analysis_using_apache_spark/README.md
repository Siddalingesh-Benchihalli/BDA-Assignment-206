# Chapter 15: Movie review analysis using Apache Spark

## Aim
Count positive and negative movie reviews using a Spark DataFrame and Spark SQL.

## Requirements
Java JDK and PySpark installed (`pip install -r requirements.txt`).

## Run steps
Run from this chapter folder:
```bash
python3 code/movie_reviews.py | tee output/run_output.txt
```
Or use `spark-submit code/movie_reviews.py`.

## Notes
These programs use Spark local mode (`local[*]`), not a multi-node Spark cluster. Positive = 6; Negative = 4.
