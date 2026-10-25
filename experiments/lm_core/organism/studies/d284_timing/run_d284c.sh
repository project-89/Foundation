#!/bin/bash
# d284 (DESIGN 11.63): how long must each phase of a trial be? Development only, no claim.
#   wave A, the read-side probe on bodies that have already learned (settle on 8 bodies; read with 7 timings on the 4
#   Hebbian dev bodies); wave B, training with shorter windows (Hebbian keys, A96, 448 registers, seeds 101-102):
#   T1 gap 50 + race 200; T2 = T1 + recall 400; T4 = T1 + learning runs 400 at learning rate 0.10; T3c = T2 + learning
#   runs 400 at learning rate 0.10 (smoke tests: uncompensated learning runs of 400 learn far slower).
# Run from a snapshot of the commit holding 11.63, under power_guard.sh, after d283's driver has exited. At most 8 workers.
# usage: run_d284c.sh  (7 workers via ../pool.sh; starts when at most one d283 job runs)
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
B=~/workspace/foundation-runs/d280_bodies
mkdir -p logs results
# start when at most one d283 job is still running (7 workers here + 1 = the 8-worker cap)
until [ "$(pgrep -f 'logs/d283_fresh' | wc -l | tr -d ' ')" -le 1 ]; do sleep 30; done
echo "$(date '+%F %T') d284 wave A (probe) starting"
: > logs/d284_waveA.jobs
for s in 101 102 103 104; do
  for arm in physical-decoupled-every-fb0 physical-decoupled-every-fb0-hebb; do
    echo "$PY probe.py settle --body $B/${arm}_A96_${s}_final.pkl --seed $s --cues 96 > logs/settle_${arm}_${s}.log 2>&1" >> logs/d284_waveA.jobs
  done
done
for s in 101 102 103 104; do
  for t in "50 800 800" "100 200 800" "100 100 800" "100 800 400" "100 800 200" "50 200 400" "50 100 200"; do
    set -- $t
    echo "$PY probe.py read --body $B/physical-decoupled-every-fb0-hebb_A96_${s}_final.pkl --seed $s --cues 96 --gap-steps $1 --race $2 --recall $3 > logs/read_${s}_$1.$2.$3.log 2>&1" >> logs/d284_waveA.jobs
  done
done
../pool.sh 7 logs/d284_waveA.jobs
echo "$(date '+%F %T') d284 wave A done"
grep -h "acc" logs/settle_*.log logs/read_*.log
echo "$(date '+%F %T') d284 wave B (training) starting"
M=../d280_selection_scale/measure.py
T="train --selection physical --gap decoupled --gap-every --feedback 0 --tuning hebbian --cues 96"
cat > logs/d284_waveB.jobs <<EOJ
$PY $M $T --seed 101 --gap-steps 50 --race 200 > logs/d284_T1_101.log 2>&1
$PY $M $T --seed 102 --gap-steps 50 --race 200 > logs/d284_T1_102.log 2>&1
$PY $M $T --seed 101 --gap-steps 50 --race 200 --recall 400 > logs/d284_T2_101.log 2>&1
$PY $M $T --seed 102 --gap-steps 50 --race 200 --recall 400 > logs/d284_T2_102.log 2>&1
$PY $M $T --seed 101 --gap-steps 50 --race 200 --learn 400 --learning-rate 0.10 > logs/d284_T4_101.log 2>&1
$PY $M $T --seed 102 --gap-steps 50 --race 200 --learn 400 --learning-rate 0.10 > logs/d284_T4_102.log 2>&1
$PY $M $T --seed 101 --gap-steps 50 --race 200 --recall 400 --learn 400 --learning-rate 0.10 > logs/d284_T3c_101.log 2>&1
$PY $M $T --seed 102 --gap-steps 50 --race 200 --recall 400 --learn 400 --learning-rate 0.10 > logs/d284_T3c_102.log 2>&1
EOJ
../pool.sh 7 logs/d284_waveB.jobs
echo "$(date '+%F %T') d284 wave B done"
grep -h ": done " logs/d284_T*.log
echo "$(date '+%F %T') d284 finished"
