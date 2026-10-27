#!/bin/bash
# d319 trace (diagnosis only): replay training on two missed seeds (353, 356) and two passing seeds (354, 358).
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
mkdir -p results/trace
for s in 353 356 354 358; do $PY trace_cascade.py $s results/trace/trace_$s.json > results/trace/trace_$s.log 2>&1 & done
wait
echo "$(date '+%F %T') trace finished"
