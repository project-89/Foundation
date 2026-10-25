#!/bin/bash
# d283 (DESIGN 11.62): keys learned by the Hebbian trace, in the d282 configuration, 448 registers, width 64.
#   wave 1, development (seeds 101-104, no claim); then the gate (score_d283.py gate);
#   wave 2, the preregistered fresh-seed test (seeds 289-296: the Hebbian arm, its shuffled-reward null, and the
#   computed-key control on the same seeds), only if the gate opens; then score_d283.py claims.
# Run from a snapshot of the commit that holds the preregistration, under power_guard.sh. At most 8 workers.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
mkdir -p logs results
echo "$(date '+%F %T') d283 wave 1 (development) starting"
T="train --selection physical --gap decoupled --gap-every --feedback 0"
cat > logs/d283_wave1.jobs <<EOJ
$PY measure.py $T --tuning hebbian --seed 101 --cues 96 > logs/d283_dev_A96_101.log 2>&1
$PY measure.py $T --tuning hebbian --seed 102 --cues 96 > logs/d283_dev_A96_102.log 2>&1
$PY measure.py $T --tuning hebbian --seed 103 --cues 96 > logs/d283_dev_A96_103.log 2>&1
$PY measure.py $T --tuning hebbian --seed 104 --cues 96 > logs/d283_dev_A96_104.log 2>&1
$PY measure.py $T --tuning hebbian --shuffled --seed 101 --cues 96 > logs/d283_dev_null_A96_101.log 2>&1
$PY measure.py $T --tuning hebbian_always --seed 101 --cues 96 > logs/d283_dev_always_A96_101.log 2>&1
$PY measure.py $T --tuning hebbian_always --seed 102 --cues 96 > logs/d283_dev_always_A96_102.log 2>&1
$PY measure.py $T --tuning hebbian --seed 101 --cues 24 > logs/d283_dev_A24_101.log 2>&1
EOJ
xargs -P 8 -I{} sh -c '{}' < logs/d283_wave1.jobs
echo "$(date '+%F %T') d283 wave 1 done"
$PY score_d283.py report
if ! $PY score_d283.py gate; then
  echo "$(date '+%F %T') d283 gate CLOSED: no fresh wave"
  exit 0
fi
echo "$(date '+%F %T') d283 gate OPEN: wave 2 (fresh seeds 289-296) starting"
: > logs/d283_wave2.jobs
for s in 289 290 291 292 293 294 295 296; do
  echo "$PY measure.py $T --tuning hebbian --seed $s --cues 96 > logs/d283_fresh_A96_$s.log 2>&1" >> logs/d283_wave2.jobs
  echo "$PY measure.py $T --tuning hebbian --shuffled --seed $s --cues 96 > logs/d283_fresh_null_A96_$s.log 2>&1" >> logs/d283_wave2.jobs
done
for s in 289 290 291 292 293 294 295 296; do
  echo "$PY measure.py $T --seed $s --cues 96 > logs/d283_fresh_computed_A96_$s.log 2>&1" >> logs/d283_wave2.jobs
done
xargs -P 8 -I{} sh -c '{}' < logs/d283_wave2.jobs
echo "$(date '+%F %T') d283 wave 2 done"
$PY score_d283.py report
$PY score_d283.py claims
echo "$(date '+%F %T') d283 finished"
