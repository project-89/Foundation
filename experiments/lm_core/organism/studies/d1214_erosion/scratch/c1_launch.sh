#!/bin/bash
# c1_launch.sh: C1 (the continuation `anscap`, path 0, from the diagnostic's P160 pickle) in the ladder's next free
# lane. The ladder driver is paused (SIGSTOP) until a ladder run finishes; C1 then starts in that lane, and the driver
# is resumed once C1 shows in the driver's own worker count (it is named run_probe.py). Under the power guard.
D=/Users/parzival/workspace/foundation-runs/d1213
S=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/d1214
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
LOG=$S/c1_launch.log
DRV=$(cat $D/runner_a.pid 2>/dev/null)
c=$(ps -o command= -p "$DRV")
case "$c" in *run_1213a.sh*) ;; *) echo "$(date '+%T') $DRV is not the ladder driver: $c" >> $LOG; exit 1 ;; esac
n0=$(grep -c " done:" $D/run_1213a.log)
kill -STOP "$DRV" && echo "$(date '+%T') driver $DRV paused at $n0 done lines" >> $LOG
until [ "$(grep -c ' done:' $D/run_1213a.log)" -gt "$n0" ]; do sleep 20; done
echo "$(date '+%T') $(grep ' done:' $D/run_1213a.log | tail -1 | cut -c1-40): C1 takes the lane" >> $LOG
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16 ANSCAP=3.0
cd /Users/parzival/workspace/foundation-runs/run-5b55b83a2/experiments/lm_core/organism/studies/d388_vocab || { kill -CONT "$DRV"; exit 1; }
$PY $S/cont/run_probe.py $S/diag/org_P160.pkl anscap 0 $S/cont/C1_P160_anscap_p0.json > $S/cont/C1.log 2>&1 &
P=$!
nohup /Users/parzival/workspace/foundation-runs/power_guard.sh $P > $S/cont/power_guard_C1.log 2>&1 &
echo "$(date '+%T') C1 pid $P" >> $LOG
for i in 1 2 3 4 5 6; do pgrep -f "^$PY $S/cont/run_probe\.py .*anscap" >/dev/null && break; sleep 5; done
echo "$(date '+%T') workers counted by the driver's pattern: $(pgrep -f "^$PY (-u )?([^ ]*/)?run_probe\.py" | wc -l)" >> $LOG
if pmset -g batt | head -1 | grep -q "AC Power"; then kill -CONT "$DRV" && echo "$(date '+%T') driver resumed" >> $LOG; else echo "$(date '+%T') on battery: driver left stopped" >> $LOG; fi
wait $P
echo "$(date '+%T') C1 exited $?: $(tail -1 $S/cont/C1.log)" >> $LOG
