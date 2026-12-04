#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")/.." && pwd)"
HDFS="/bda_demo_university"
hadoop version
start-dfs.sh
jps
hdfs dfs -mkdir -p "$HDFS/assignments/CSE" "$HDFS/assignments/ECE" "$HDFS/assignments/ISE" "$HDFS/archive"
hdfs dfs -put -f "$HERE/data/cse_assignment.txt" "$HDFS/assignments/CSE/"
hdfs dfs -put -f "$HERE/data/ece_assignment.txt" "$HDFS/assignments/ECE/"
hdfs dfs -ls -R "$HDFS"
hdfs dfs -cat "$HDFS/assignments/CSE/cse_assignment.txt"
hdfs dfs -du -h "$HDFS"
hdfs dfs -mv "$HDFS/assignments/CSE/cse_assignment.txt" "$HDFS/archive/"
mkdir -p "$HERE/output"
hdfs dfs -get -f "$HDFS/archive/cse_assignment.txt" "$HERE/output/"
hdfs dfs -rm -f "$HDFS/archive/cse_assignment.txt"
hdfs dfs -ls "$HDFS/archive"
