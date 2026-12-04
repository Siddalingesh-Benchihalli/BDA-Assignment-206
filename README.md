# Big Data Analytics Laboratory Assignment

**Student name:** YOUR NAME  
**USN:** YOUR USN  
**Course:** B.E. – YOUR BRANCH  
**Subject:** Big Data Analytics  
**Academic year:** 2026–2027  
**Environment:** Ubuntu Linux

This repository follows the supplied Big Data Analytics Ubuntu Practical Demonstration Guide: Modules 1–5 and Chapters 1–18.

## Modules
1. Module 1 – Data classification and database migration (Chapters 1–2)
2. Module 2 – HDFS, MapReduce and telecom log analytics (Chapters 3–5)
3. Module 3 – MongoDB case studies (Chapters 6–10)
4. Module 4 – Hive, Pig and data warehousing (Chapters 11–14)
5. Module 5 – Apache Spark applications (Chapters 15–18)

## Important execution note
Some practicals need MySQL, MongoDB, Hadoop/HDFS, Hive, Pig or Spark installed and configured. Where suitable, a small local Python demonstration is also included. A local demonstration is **not** the same as running a distributed Hadoop/Hive/Pig/Kafka cluster. Every chapter README explains the execution mode. Do not claim that a framework ran unless you actually ran it.

## Ubuntu basic setup
```bash
sudo apt update
sudo apt install -y python3 python3-pip python3-venv default-jdk git unzip
python3 --version
java -version
```

## PySpark setup (Chapters 15–18)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

For MySQL/MongoDB/Hadoop/Hive/Pig, follow the chapter README and the official installation instructions suitable for your Ubuntu release.

## Repository layout
Each chapter has `README.md`, `code/`, `data/` and `output/`. Run the program, save your real output in `output/`, and take a screenshot showing the command and result before submitting.
