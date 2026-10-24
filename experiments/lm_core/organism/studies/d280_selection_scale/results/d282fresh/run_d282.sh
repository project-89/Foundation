#!/bin/bash
# d282 (DESIGN 11.61): physical selection with the decoupled gap AND the encoding feedback gate, 448 registers, width 64.
#   wave 1, development (seeds 101-104, no claim), 7 workers while d281's last job finishes; then the gate
#   (score_d282.py gate); wave 2, the preregistered fresh-seed test (seeds 281-288: the claim arm and its shuffled-reward
#   null), 8 workers, only if the gate opens and after d281's driver has ended; then score_d282.py claims.
# Run from a snapshot of the commit that holds the preregistration, under power_guard.sh. At most 8 workers.
# usage: run_d282.sh D281_DRIVER_PID
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
mkdir -p logs results
echo "$(date '+%F %T') d282 wave 1 (development) starting"
T="train --selection physical --gap decoupled --gap-every --feedback 0"
cat > logs/d282_wave1.jobs <<EOJ
$PY measure.py $T --seed 101 --cues 96 --log > logs/d282_dev_A96_101.log 2>&1
$PY measure.py $T --seed 102 --cues 96 > logs/d282_dev_A96_102.log 2>&1
$PY measure.py $T --seed 103 --cues 96 > logs/d282_dev_A96_103.log 2>&1
$PY measure.py $T --seed 104 --cues 96 > logs/d282_dev_A96_104.log 2>&1
$PY measure.py $T --shuffled --seed 101 --cues 96 > logs/d282_dev_null_A96_101.log 2>&1
$PY measure.py $T --seed 101 --cues 24 > logs/d282_dev_A24_101.log 2>&1
$PY measure.py $T --seed 102 --cues 24 > logs/d282_dev_A24_102.log 2>&1
$PY measure.py $T --gain 0 --seed 101 --cues 96 > logs/d282_dev_noff_A96_101.log 2>&1
EOJ
xargs -P 7 -I{} sh -c '{}' < logs/d282_wave1.jobs
echo "$(date '+%F %T') d282 wave 1 done"
$PY score_d282.py report
if ! $PY score_d282.py gate; then
  echo "$(date '+%F %T') d282 gate CLOSED: no fresh wave"
  exit 0
fi
if [ -n "$1" ]; then
  until ! kill -0 "$1" 2>/dev/null; do sleep 30; done
fi
echo "$(date '+%F %T') d282 gate OPEN: wave 2 (fresh seeds 281-288) starting"
: > logs/d282_wave2.jobs
for s in 281 282 283 284 285 286 287 288; do
  echo "$PY measure.py $T --seed $s --cues 96 > logs/d282_fresh_A96_$s.log 2>&1" >> logs/d282_wave2.jobs
  echo "$PY measure.py $T --shuffled --seed $s --cues 96 > logs/d282_fresh_null_A96_$s.log 2>&1" >> logs/d282_wave2.jobs
done
xargs -P 8 -I{} sh -c '{}' < logs/d282_wave2.jobs
echo "$(date '+%F %T') d282 wave 2 done"
$PY score_d282.py report
$PY score_d282.py claims
echo "$(date '+%F %T') d282 finished"
