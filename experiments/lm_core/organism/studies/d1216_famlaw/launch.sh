#!/bin/bash
# launch.sh (famlaw birth trace, development): pause L16_106_t2 (PID 85305, verified by its command line; off the
# ladder's critical path), replay L24_105_t1 with the birth recorder (smoke STOP 4 + identity check, then STOP 1344 =
# P84 + identity check), then resume the worker (on AC; on battery it is left to its own power guard).
B=${B:-$(dirname "$0")}
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
LOG=$B/launch.log
W=85305
c=$(ps -o command= -p $W 2>/dev/null)
case "$c" in *d1213_law/run_probe.py*L16_106_t2.json*) ;; *) echo "$(date '+%T') $W is not the L16_106_t2 worker: stop" >> $LOG; exit 1 ;; esac
resume() {
  if pmset -g batt | head -1 | grep -q "AC Power"; then kill -CONT $W && echo "$(date '+%T') resumed $W" >> $LOG
  else echo "$(date '+%T') on battery: $W left to its power guard" >> $LOG; fi
}
trap resume EXIT
kill -STOP $W && echo "$(date '+%T') paused $W: $(echo $c | cut -c1-120)" >> $LOG
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16
SNAP=/Users/parzival/workspace/foundation-runs/run-4d4a32cce/experiments/lm_core/organism/studies
X=$(cat /Users/parzival/workspace/foundation-runs/d1215/fcxp0ks_r128.json); X=${X#\{}; X=${X%\}}
x="$X, \"noise_tag\": 1"
RUN=/Users/parzival/workspace/foundation-runs/d1215/runs_ks/L24_105_t1.json
cd $SNAP/d388_vocab || exit 1
$PY $B/run_probe.py 105 8 24 $B/smoke.npz 256 "{$x}" 4 >> $LOG 2>&1 || { echo "$(date '+%T') smoke failed: stop" >> $LOG; exit 1; }
$PY $B/check_identity.py $B/smoke.npz $RUN >> $LOG 2>&1 || { echo "$(date '+%T') smoke not identical: stop" >> $LOG; exit 1; }
$PY $B/run_probe.py 105 8 24 $B/L24_105_t1_birth.npz 256 "{$x}" 1344 >> $LOG 2>&1
echo "$(date '+%T') replay rc $?" >> $LOG
$PY $B/check_identity.py $B/L24_105_t1_birth.npz $RUN >> $LOG 2>&1
echo "$(date '+%T') birth trace finished" >> $LOG
