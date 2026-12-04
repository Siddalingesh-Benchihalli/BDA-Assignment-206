# Chapter 13: High-volume financial clickstream ETL pipeline

## Aim
Parse web access logs, retain successful requests, exclude bots and hash IP addresses.

## Requirements
Python 3 standard library. Hadoop/HDFS is optional for upload.

## Run steps
```bash
python3 code/clickstream_etl.py data/access.log | tee output/run_output.txt
```
Optional HDFS upload after Hadoop setup:
```bash
bash code/upload_to_hdfs.sh
```

## Notes
This local parser demonstrates ETL preparation. It does not run Pig, a Java UDF or a distributed ETL cluster.
