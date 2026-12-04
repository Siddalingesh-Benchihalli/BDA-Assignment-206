# Installation notes

## Python
Chapters using Python standard-library modules need only Python 3.

## MySQL (Chapter 2)
```bash
sudo apt install -y mysql-server
sudo systemctl start mysql
```

## MongoDB (Chapters 2 and 6–10)
Install MongoDB Community Server and `mongosh` using the official MongoDB instructions for your Ubuntu release. Check:
```bash
sudo systemctl status mongod
mongosh
```
Run a JavaScript file from the Ubuntu terminal, for example:
```bash
mongosh library_db code/library.js
```

## Hadoop/HDFS (Chapters 3–5 and optional Chapter 13)
Hadoop requires Java and separate configuration of HDFS/YARN. Check `hadoop version`, `hdfs version`, `start-dfs.sh` and `jps` after setup.

## Hive and Pig (Chapters 11–14)
Hive and Pig require compatible Hadoop installations and configuration. They are not installed by Ubuntu's basic Python setup.

## PySpark (Chapters 15–18)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
The Spark examples use local mode (`local[*]`), not a multi-node cluster.
