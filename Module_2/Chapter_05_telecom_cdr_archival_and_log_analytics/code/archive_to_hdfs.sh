#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")/.." && pwd)"
hadoop version
start-dfs.sh
TARGET="/bda_telecom_cdr/2026/10"
hdfs dfs -mkdir -p "$TARGET"
hdfs dfs -put -f "$HERE/data/cdr.csv" "$TARGET/"
hdfs dfs -ls "$TARGET"
hdfs dfs -du -h "$TARGET"
