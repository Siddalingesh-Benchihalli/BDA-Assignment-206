#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")/.." && pwd)"
hadoop version
start-dfs.sh
hdfs dfs -mkdir -p /bda_clickstream_input
hdfs dfs -put -f "$HERE/data/access.log" /bda_clickstream_input/
hdfs dfs -ls /bda_clickstream_input
