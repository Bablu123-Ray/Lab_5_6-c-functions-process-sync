#!/usr/bin/env bash
set -euo pipefail
COUNT="${1:-25}"
make -s all
for i in $(seq 1 "$COUNT"); do
    ./bin/process_approach | grep "Child Process" | sed -E 's/.*Child Process ([0-9]+).*/\1/' | paste -sd '->' -
done | sort | uniq -c | sort -nr
