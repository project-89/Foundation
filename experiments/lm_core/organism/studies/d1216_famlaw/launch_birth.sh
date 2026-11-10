#!/bin/bash
# launch_birth.sh NAME SEED DEPTH TAG WORKER_PID WORKER_RUN STOP (famlaw birth trace, development): wait until the
# worker WORKER_PID (a ladder run_probe.py whose command line names WORKER_RUN.json) is running (not stopped), pause it,
# replay ladder run NAME (seed, depth, noise tag) with the birth recorder to STOP trials (smoke 4 + identity check first),
# check identity, then resume the worker (on AC; on battery it is left to its own power guard). Log: NAME.launch.log.
B=${B:-$(dirname "$0")}
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
N=$1; S=$2; D=$3; TAG=$4; W=$5; WR=$6; STOP=$7
LOG=$B/$N.launch.log
c=$(ps -o command= -p $W 2>/dev/null)
case "$c" in *d1213_law/run_probe.py*$WR.json*) ;; *) echo "$(date '+%T') $W is not the $WR worker: stop" >> $LOG; exit 1 ;; esac
until [ -n "$(ps -o stat= -p $W 2>/dev/null | grep -v T)" ]; do
  ps -p $W > /dev/null 2>&1 || { echo "$(date '+%T') $W gone: stop" >> $LOG; exit 1; }
  sleep 20
done
resume() {
  if pmset -g batt | head -1 | grep -q "AC Power"; then kill -CONT $W && echo "$(date '+%T') resumed $W" >> $LOG
  else echo "$(date '+%T') on battery: $W left to its power guard" >> $LOG; fi
}
trap resume EXIT
kill -STOP $W && echo "$(date '+%T') paused $W: $(echo $c | cut -c1-120)" >> $LOG
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16
SNAP=/Users/parzival/workspace/foundation-runs/run-4d4a32cce/experiments/lm_core/organism/studies
X=$(cat /Users/parzival/workspace/foundation-runs/d1215/fcxp0ks_r128.json); X=${X#\{}; X=${X%\}}
x="$X"; [ "$TAG" -gt 0 ] && x="$X, \"noise_tag\": $TAG"
RUN=/Users/parzival/workspace/foundation-runs/d1215/runs_ks/$N.json
cd $SNAP/d388_vocab || exit 1
$PY $B/run_probe.py $S 8 $D $B/$N.smoke.npz 256 "{$x}" 4 >> $LOG 2>&1 || { echo "$(date '+%T') smoke failed: stop" >> $LOG; exit 1; }
$PY $B/check_identity.py $B/$N.smoke.npz $RUN >> $LOG 2>&1 || { echo "$(date '+%T') smoke not identical: stop" >> $LOG; exit 1; }
$PY $B/run_probe.py $S 8 $D $B/${N}_birth.npz 256 "{$x}" $STOP >> $LOG 2>&1
echo "$(date '+%T') replay rc $?" >> $LOG
$PY $B/check_identity.py $B/${N}_birth.npz $RUN >> $LOG 2>&1
echo "$(date '+%T') birth trace finished" >> $LOG
