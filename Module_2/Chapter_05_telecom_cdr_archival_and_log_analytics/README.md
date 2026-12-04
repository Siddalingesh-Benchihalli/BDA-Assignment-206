# Chapter 5: Distributed telecom CDR archival and log analytics

## Aim
Archive call-detail records in year/month folders and count dropped calls by telecom tower.

## Requirements
Python 3 standard library. Hadoop HDFS is optional for archival.

## Run steps
**Local analytics**
```bash
python3 code/cdr_analysis.py data/cdr.csv | tee output/run_output.txt
```
**Optional HDFS upload**
```bash
bash code/archive_to_hdfs.sh
```

## Notes
The local script analyses the supplied sample. The HDFS archive is real only when run against a configured Hadoop cluster.
