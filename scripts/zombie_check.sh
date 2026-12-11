#!/usr/bin/env bash
set -euo pipefail
make -s all
./bin/process_approach_checked
ps -eo pid,ppid,stat,cmd | awk 'NR==1 || $3 ~ /Z/'
