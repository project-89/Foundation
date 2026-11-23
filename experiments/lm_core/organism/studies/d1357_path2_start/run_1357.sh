#!/bin/bash
# 11.357 (a development probe; one seed, one noise path; no line): the start of path 2 replayed.
# Three replays of the depth law's probe on seed 107, 32 back, 256 per combination, noise path 2, each STOPPED after
# 384 sequences by run_start.py, which keeps a passive record of every item: B (as built), PK (the control with
# keep_recall), FK (measure_first with keep_recall). All three at once. The stored lives they replay are 11.352's
# B107_t2 and 11.354's PK107_t2 and FK107_t2; the reader's control compares each replay with its stored life.
# usage: run_1357.sh run-<commit>     (the snapshot under foundation-runs that holds this very driver)
SNAP=$1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
export ORGANISM_SPARSE=0 HISTORY_VOCAB=16 ORGANISM_NOISE_THREAD=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export START_N=384 START_WATCH=22,120
W=/Users/parzival/workspace/foundation-runs
D=$W/d1357; OUT=$D/runs
S=$W/$SNAP/experiments/lm_core/organism/studies
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
say() { echo "$(date '+%F %T') $*"; }
stops() { say "$*: stops"; exit 1; }
[ "$HERE" = "$S/d1357_path2_start" ] || stops "this driver is not the snapshot's own ($HERE)"
for d in d388_vocab d369_history d1213_law d1256_pacemaker_test d1357_path2_start; do
  [ -d "$S/$d" ] || stops "$S/$d is missing"
done
cmp -s "$S/d1256_pacemaker_test/fcxp0ks_r128.json" "$W/d1215/fcxp0ks_r128.json" || stops "the configuration is not the ladder's"
cmp -s "$S/../organism.py" "$W/run-4f76e7088/experiments/lm_core/organism/organism.py" || stops "the organism is not the one 11.354 ran"
cmp -s "$S/../dynamics.py" "$W/run-4f76e7088/experiments/lm_core/organism/dynamics.py" || stops "the dynamics are not the ones 11.354 ran"
for f in d1352/runs/B107_t2 d1354/runs/PK107_t2 d1354/runs/FK107_t2; do
  [ -s "$W/$f.json" ] && [ -s "$W/$f.json.trace.npz" ] || stops "the stored life $f is missing"
done
mkdir -p "$OUT"
mkdir "$D/lock" 2>/dev/null || stops "another driver holds $D/lock (if none is alive, remove the folder by hand)"
trap 'rmdir "$D/lock" 2>/dev/null' EXIT
X=$(cat "$S/d1256_pacemaker_test/fcxp0ks_r128.json"); X=${X#\{}; X=${X%\}}
XP="$X, \"cycle\": \"exact\", \"pacemaker\": 64, \"noise_tag\": 2"
XF="$XP, \"measure_first\": true, \"keep_recall\": true"
XC="$XP, \"measure_first\": \"peek\", \"keep_recall\": true"
say "11.357 starts from $SNAP"
replay() {   # NAME CONFIG
  local n=$1 x=$2
  [ -e "$OUT/$n.json.start.pkl" ] && { say "$n exists: skipped"; return; }
  say "$n"
  ( cd "$S/d388_vocab" || exit 1
    nice -n 10 $PY -B ../d1357_path2_start/run_start.py 107 8 32 "$OUT/$n.json" 256 "{$x}" > "$OUT/$n.log" 2>&1
    say "$n done rc $?" ) &
}
replay B "$XP"
replay PK "$XC"
replay FK "$XF"
wait
say "11.357 done"
