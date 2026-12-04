# Chapter 18: Intelligent search engine and core authority indexer

## Aim
Rank a small set of documents by query keyword relevance using a Spark DataFrame.

## Requirements
Java JDK and PySpark installed (`pip install -r requirements.txt`).

## Run steps
Run from this chapter folder:
```bash
python3 code/search_rank.py | tee output/run_output.txt
```
Or use `spark-submit code/search_rank.py`.

## Notes
These programs use Spark local mode (`local[*]`), not a multi-node Spark cluster. This transparent keyword-presence score is not full TF-IDF or PageRank/link authority.
