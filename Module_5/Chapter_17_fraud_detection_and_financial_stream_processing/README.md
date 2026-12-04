# Chapter 17: Real-time fraud detection and financial stream processing

## Aim
Demonstrate a sample fraud-risk rule by joining transactions with card profiles and flagging amounts above a spending threshold.

## Requirements
Java JDK and PySpark installed (`pip install -r requirements.txt`).

## Run steps
Run from this chapter folder:
```bash
python3 code/fraud_demo.py | tee output/run_output.txt
```
Or use `spark-submit code/fraud_demo.py`.

## Notes
These programs use Spark local mode (`local[*]`), not a multi-node Spark cluster. This is a local Spark batch demonstration only. The complete report design uses Spark Structured Streaming, Kafka, stream-static joins, sliding windows, geographic distance and an alert topic.
