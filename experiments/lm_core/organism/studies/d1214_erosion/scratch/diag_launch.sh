#!/bin/bash
# diag_launch.sh: the spill diagnostic (d1214/diag/run_probe.py, L16 106 tag 0 replayed with recorders) in the
# ladder's next free lane. The ladder driver is paused (SIGSTOP: it launches nothing; its running jobs go on) until a
# ladder run finishes; the diagnostic then starts in that lane, and the driver is resumed once the diagnostic shows in
# the driver's own worker count (it is named run_probe.py), so the machine stays at 8 workers. Under the power guard.
D=/Users/parzival/workspace/foundation-runs/d1213
S=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/d1214
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
DRV=$(cat $D/runner_a.pid 2>/dev/null)
c=$(ps -o command= -p "$DRV")
case "$c" in *run_1213a.sh*) ;; *) echo "$(date '+%T') $DRV is not the ladder driver: $c"; exit 1 ;; esac
n0=$(grep -c " done:" $D/run_1213a.log)
kill -STOP "$DRV" && echo "$(date '+%T') driver $DRV paused at $n0 done lines"
until [ "$(grep -c ' done:' $D/run_1213a.log)" -gt "$n0" ]; do sleep 20; done
echo "$(date '+%T') $(grep ' done:' $D/run_1213a.log | tail -1 | cut -c1-40): the diagnostic takes the lane"
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16
cd /Users/parzival/workspace/foundation-runs/run-5b55b83a2/experiments/lm_core/organism/studies/d388_vocab || { kill -CONT "$DRV"; exit 1; }
$PY $S/diag/run_probe.py > $S/diag/diag.log 2>&1 &
P=$!
nohup /Users/parzival/workspace/foundation-runs/power_guard.sh $P > $S/diag/power_guard.log 2>&1 &
echo "$(date '+%T') diagnostic pid $P"
mine() { echo $(pgrep -f "^$PY (-u )?([^ ]*/)?(probe_trace|probe_trace2|run_probe|curriculum_world)\.py" | wc -l); }
for i in 1 2 3 4 5 6; do pgrep -f "^$PY $S/diag/run_probe\.py" >/dev/null && break; sleep 5; done
echo "$(date '+%T') workers counted by the driver's pattern: $(mine)"
if pmset -g batt | head -1 | grep -q "AC Power"; then kill -CONT "$DRV" && echo "$(date '+%T') driver resumed"; else echo "$(date '+%T') on battery: driver left to its power guard"; fi
wait $P
echo "$(date '+%T') diagnostic exited $?"
tail -3 $S/diag/diag.log
