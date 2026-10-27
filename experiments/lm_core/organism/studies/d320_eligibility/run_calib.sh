#!/bin/bash
# d320 calibration runs (DESIGN 11.100; development, dev seeds only, no claim). usage: run_calib.sh TAG "ARM=JSON;ARM=JSON..." "SEEDS"
# Each arm: the context world (d318's context_world.py; w 5, split bar -0.3, 192 per combination, consistency 2) with
# the arm's extra Organism options. At most 8 processes at once.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
W=../d318_context/context_world.py
TAG=$1; ARMS=$2; SEEDS=$3
mkdir -p results/$TAG
echo "$(date '+%F %T') $TAG starting"
IFS=';' read -ra A <<< "$ARMS"
todo=()
for a in "${A[@]}"; do name=${a%%=*}; js=${a#*=}; for s in $SEEDS; do todo+=("$name|$s|$js"); done; done
for j in "${todo[@]}"; do
  IFS='|' read -r name s js <<< "$j"
  while [ "$(jobs -r | wc -l)" -ge 8 ]; do sleep 5; done
  $PY $W $s 5.0 results/$TAG/${name}_$s.json -0.3 192 2.0 "$js" > results/$TAG/${name}_$s.log 2>&1 &
done
wait
echo "$(date '+%F %T') $TAG finished"
