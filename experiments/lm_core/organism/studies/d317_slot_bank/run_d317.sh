#!/bin/bash
# d317 in the organism (DESIGN 11.96): slots6 and slots10, 4 shards of 150 events each, seed 105; 8 workers. Then pool
# and decode each arm.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
mkdir -p results
echo "$(date '+%F %T') d317 starting"
for arm in slots6 slots10; do
  for shard in 0 1 2 3; do
    $PY probe.py 105 150 $shard results/d317_105_${arm}_s${shard}.npz $arm > results/d317_105_${arm}_s${shard}.log 2>&1 &
  done
done
wait
for arm in slots6 slots10; do $PY decode.py $arm results/d317_105_${arm}_s{0,1,2,3}.npz; done
echo "$(date '+%F %T') d317 finished"
