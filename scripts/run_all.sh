#!/usr/bin/env bash
set -euo pipefail

make all

echo "Lab 5 outputs:"
for t in type1 type2 type3 type4 lab5_overview; do
    echo ""
    echo "--- $t ---"
    ./bin/"$t"
done

echo ""
echo "Lab 6 outputs:"
for t in process_approach process_approach_checked fork_exit_codes fork_staggered; do
    echo ""
    echo "--- $t ---"
    ./bin/"$t"
done
