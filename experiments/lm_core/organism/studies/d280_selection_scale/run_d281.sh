#!/bin/bash
# d281 (DESIGN 11.60): physical selection with the decoupled gap, 448 registers, width 64.
#   wave 1, development (seeds 101-104, no claim); then the gate (score_d281.py gate);
#   wave 2, the preregistered fresh-seed test (seeds 281-288: the claim arm and its shuffled-reward null), only if the
#   gate opens; then score_d281.py claims.
# Run from a snapshot of the commit that holds the preregistration, under power_guard.sh. At most 8 workers.
# usage: run_d281.sh [PID to wait for before starting]
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
mkdir -p logs results
if [ -n "$1" ]; then
  until ! kill -0 "$1" 2>/dev/null; do sleep 30; done
fi
echo "$(date '+%F %T') wave 1 (development) starting"
T="train --selection physical --gap decoupled"
cat > logs/wave1.jobs <<EOF
$PY measure.py $T --gap-every --seed 101 --cues 96 --log > logs/dev_A96_101.log 2>&1
$PY measure.py $T --gap-every --seed 102 --cues 96 > logs/dev_A96_102.log 2>&1
$PY measure.py $T --gap-every --seed 103 --cues 96 > logs/dev_A96_103.log 2>&1
$PY measure.py $T --gap-every --seed 104 --cues 96 > logs/dev_A96_104.log 2>&1
$PY measure.py $T --gap-every --gain 0 --seed 101 --cues 96 > logs/dev_noff_A96_101.log 2>&1
$PY measure.py $T --gap-every --shuffled --seed 101 --cues 96 > logs/dev_null_A96_101.log 2>&1
$PY measure.py $T --gap-every --seed 101 --cues 24 --log > logs/dev_A24_101.log 2>&1
$PY measure.py $T --gap-every --seed 102 --cues 24 > logs/dev_A24_102.log 2>&1
$PY measure.py $T --gap-every --seed 103 --cues 24 > logs/dev_A24_103.log 2>&1
$PY measure.py $T --gap-every --seed 104 --cues 24 > logs/dev_A24_104.log 2>&1
$PY measure.py $T --gap-every --registers 64 --seed 101 --cues 24 > logs/dev_R64_A24_101.log 2>&1
$PY measure.py $T --gap-every --registers 64 --seed 102 --cues 24 > logs/dev_R64_A24_102.log 2>&1
EOF
xargs -P 8 -I{} sh -c '{}' < logs/wave1.jobs
echo "$(date '+%F %T') wave 1 done"
$PY score_d281.py report
if ! $PY score_d281.py gate; then
  echo "$(date '+%F %T') gate CLOSED: no fresh wave"
  exit 0
fi
echo "$(date '+%F %T') gate OPEN: wave 2 (fresh seeds 281-288) starting"
: > logs/wave2.jobs
for s in 281 282 283 284 285 286 287 288; do
  echo "$PY measure.py $T --gap-every --seed $s --cues 96 > logs/fresh_A96_$s.log 2>&1" >> logs/wave2.jobs
  echo "$PY measure.py $T --gap-every --shuffled --seed $s --cues 96 > logs/fresh_null_A96_$s.log 2>&1" >> logs/wave2.jobs
done
xargs -P 8 -I{} sh -c '{}' < logs/wave2.jobs
echo "$(date '+%F %T') wave 2 done"
$PY score_d281.py report
$PY score_d281.py claims
echo "$(date '+%F %T') finished"
