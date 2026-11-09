#!/bin/bash
# cont_launch.sh: when the spill diagnostic's training is done (diag.log "trained"), pause the ladder driver so it does
# not take the diagnostic's lane; when the diagnostic exits with its replay IDENTICAL, run the continuation C0 (as built,
# path 0, from org_P160.pkl; named run_probe.py so the driver counts it) in that lane, then resume the driver. If the
# replay differs or the pickle is missing, nothing is launched and the driver is resumed.
S=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/d1214
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
DRV=91824
DIAG=16212
LOG=$S/cont_launch.log
ts() { date '+%T'; }
resume() {
  if pmset -g batt | head -1 | grep -q "AC Power"; then kill -CONT $DRV && echo "$(ts) driver resumed" >> $LOG
  else echo "$(ts) on battery: driver left stopped for the power guard" >> $LOG; fi
}
case "$(ps -o command= -p $DRV)" in *run_1213a.sh*) ;; *) echo "$(ts) $DRV is not the ladder driver" >> $LOG; exit 1 ;; esac
echo "$(ts) waiting for the diagnostic's training to end" >> $LOG
until grep -q "^trained " $S/diag/diag.log 2>/dev/null || ! kill -0 $DIAG 2>/dev/null; do sleep 20; done
kill -STOP $DRV && echo "$(ts) driver $DRV paused (diagnostic in its final evaluation)" >> $LOG
while kill -0 $DIAG 2>/dev/null; do sleep 10; done
echo "$(ts) diagnostic exited: $(grep -E 'DIAG REPLAY' $S/diag/diag.log | tail -1)" >> $LOG
if ! grep -q "DIAG REPLAY IDENTICAL" $S/diag/diag.log || [ ! -s $S/diag/org_P160.pkl ]; then
  echo "$(ts) replay not identical or pickle missing: no continuation" >> $LOG; resume; exit 0
fi
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16
cd /Users/parzival/workspace/foundation-runs/run-5b55b83a2/experiments/lm_core/organism/studies/d388_vocab || { resume; exit 1; }
$PY $S/cont/run_probe.py $S/diag/org_P160.pkl asbuilt 0 $S/cont/C0_P160_asbuilt_p0.json > $S/cont/C0.log 2>&1 &
C0=$!
nohup /Users/parzival/workspace/foundation-runs/power_guard.sh $C0 > $S/cont/power_guard_C0.log 2>&1 &
echo "$(ts) C0 pid $C0" >> $LOG
for k in $(seq 1 30); do pgrep -f "^$PY (-u )?([^ ]*/)?run_probe\.py .*C0_P160" > /dev/null && break; sleep 1; done
echo "$(ts) workers counted by the driver's pattern: $(pgrep -f "^$PY (-u )?([^ ]*/)?run_probe\.py" | wc -l)" >> $LOG
resume
wait $C0
echo "$(ts) C0 exited $?: $(tail -1 $S/cont/C0.log)" >> $LOG
