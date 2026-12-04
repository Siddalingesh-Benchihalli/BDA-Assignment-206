# Chapter 3: University assignment storage using HDFS

## Aim
Create department folders in HDFS, upload assignment files, list/read them, move, download and delete a sample file.

## Requirements
A configured Hadoop HDFS installation (`hdfs`, `start-dfs.sh`, `jps`).

## Run steps
```bash
bash code/run_hdfs_demo.sh
```

## Notes
This chapter requires real HDFS for HDFS operations. The script uses only its dedicated `/bda_demo_university` folder; it does not remove other HDFS data.
