# Chapter 12: Sales data processing using Apache Pig

## Aim
Load supermarket sales CSV, filter sales above Rs. 10,000 and display selected rows.

## Requirements
Apache Pig for Pig Latin execution. Python local fallback included.

## Run steps
**Pig**
```bash
pig -x local code/sales_filter.pig
```
**Local fallback**
```bash
python3 code/sales_filter_local.py data/sales.csv | tee output/run_output.txt
```

## Notes
The `.pig` file is the Apache Pig practical. The Python fallback is not Pig execution.
