#!/bin/bash
# d315 (DESIGN 11.94): the slow bank in a changing world, three wirings, seed 105, 300 events each. 3 processes.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
mkdir -p results
echo "$(date '+%F %T') d315 starting"
for arm in mix96 mix768 rows768; do
  $PY probe.py 105 300 results/d315_105_$arm.json $arm > results/d315_105_$arm.log 2>&1 &
done
wait
for arm in mix96 mix768 rows768; do echo "== $arm"; tail -5 results/d315_105_$arm.log; done
echo "$(date '+%F %T') d315 finished"
