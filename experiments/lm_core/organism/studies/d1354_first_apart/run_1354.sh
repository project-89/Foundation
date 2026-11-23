#!/bin/bash
# 11.354 (DESIGN 11.354): THE MEASUREMENT BEFORE THE OUTCOME, TAKEN APART. A development look, not a registered test.
#   usage: run_1354.sh run-<commit>        (the snapshot of the commit that carries 11.354)
# Fifteen runs of the depth law's probe on seed 107, 32 back, 256 per combination, at most eight at once:
#   KT107_t2      `keep_recall` alone on noise path 2, run exactly as 11.352 ran B107_t2 (run_probe.py, checkpoints
#                 24, 48, 96, 160): the twin of a whole life
#   FK107_t<p>    the standing configuration with cycle "exact", pacemaker 64, `measure_first` and `keep_recall`; p 0 to 5
#   PK107_t<p>    the same with `measure_first` "peek" (the control that is not physics); p 0 to 5
#   B107_t<p>     as built (cycle "exact", pacemaker 64); p 3 and 4 (paths 0 to 2 are 11.352's stored runs)
# The fourteen runs other than the twin make no evaluation before the end: run_look.py copies the organism's counters
# after 384, 768, 1,536 and 2,560 sequences. After each run the pacemaker's report. Final line "11.354 done".
# The driver prints no accuracy. Read once, after "11.354 done":
#   $PY -B <snapshot studies>/d1354_first_apart/read_1354.py /Users/parzival/workspace/foundation-runs/d1354 /Users/parzival/workspace/foundation-runs/d1352
unset PROBE_CERT TURN_EVAL_PER_COMBO PROBE_FINAL_PKL ORGANISM_KERNEL ORGANISM_NOISE FIRST_ALWAYS LOOK_SNAPS
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16 PYTHONDONTWRITEBYTECODE=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SNAP=${1:?usage: run_1354.sh run-<commit>}
W=/Users/parzival/workspace/foundation-runs
D=$W/d1354; OUT=$D/runs
S=$W/$SNAP/experiments/lm_core/organism/studies
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
SEED=107; DEPTH=32; PER=256; CKS=24,48,96,160; CAP=8
say() { echo "$(date '+%F %T') $*"; }
quiet() { OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 nice -n 10 "$@"; }
stops() { say "$*: stops"; exit 1; }
[ "$HERE" = "$S/d1354_first_apart" ] || stops "this driver is not the snapshot's own ($HERE)"
for d in d388_vocab d369_history d1213_law d1225_replay d1233_keylever d1256_pacemaker_test d1354_first_apart; do
  [ -d "$S/$d" ] || stops "$S/$d is missing"
done
cmp -s "$S/d1256_pacemaker_test/fcxp0ks_r128.json" "$W/d1215/fcxp0ks_r128.json" || stops "the configuration is not the ladder's"
for n in B107_t0 B107_t1 B107_t2 F107_t0 F107_t1 F107_t2; do
  [ -s "$W/d1352/runs/$n.json" ] && [ -s "$W/d1352/runs/$n.final.pkl" ] || stops "11.352's stored run $n is missing"
done
mkdir -p "$OUT"
mkdir "$D/lock" 2>/dev/null || stops "another driver holds $D/lock (if none is alive, remove the folder by hand)"
trap 'rmdir "$D/lock" 2>/dev/null' EXIT
[ -z "$(pgrep -f "^$PY .*$D/" | head -1)" ] || stops "a run of an earlier start is still alive"
rm -f "$OUT"/*.running
X=$(cat "$S/d1256_pacemaker_test/fcxp0ks_r128.json"); X=${X#\{}; X=${X%\}}
XP="$X, \"cycle\": \"exact\", \"pacemaker\": 64"
XK="$XP, \"keep_recall\": true"
XF="$XP, \"measure_first\": true, \"keep_recall\": true"
XC="$XP, \"measure_first\": \"peek\", \"keep_recall\": true"
quiet $PY -B -c "
import json, sys
x, p, k, f, c = (json.loads('{' + a + '}') for a in sys.argv[1:6])
assert p == dict(x, cycle='exact', pacemaker=64) and k == dict(p, keep_recall=True)
assert f == dict(p, measure_first=True, keep_recall=True) and c == dict(p, measure_first='peek', keep_recall=True)
assert not any(key in x for key in ('cycle', 'pacemaker', 'one_turn', 'measure_first', 'keep_recall', 'noise_tag'))
" "$X" "$XP" "$XK" "$XF" "$XC" || stops "the arms are not the ladder's configuration plus exactly their keys"
[ -e "$D/started.txt" ] || date '+%F %T' > "$D/started.txt"
say "11.354 starts from $SNAP"
slot() { until [ "$(ls "$OUT"/*.running 2>/dev/null | wc -l)" -lt "$CAP" ]; do sleep 30; done; }
probe() {   # NAME SCRIPT CONFIG PATH [CHECKPOINTS]: one run in the background; the pacemaker's report after it
  local n=$1 script=$2 x=$3 t=$4 cks=$5
  [ -e "$OUT/$n.json" ] && { say "$n exists: skipped"; return; }
  [ "$t" -gt 0 ] && x="$x, \"noise_tag\": $t"
  slot
  : > "$OUT/$n.running"
  say "$n"
  ( cd "$S/d388_vocab" || exit 1
    export PROBE_FINAL_PKL=$OUT/$n.final.pkl
    if [ -n "$cks" ]; then
      $PY -B "$script" $SEED 8 $DEPTH "$OUT/$n.json" $PER "{$x}" "$cks" > "$OUT/$n.log" 2>&1
    else
      $PY -B "$script" $SEED 8 $DEPTH "$OUT/$n.json" $PER "{$x}" > "$OUT/$n.log" 2>&1
    fi
    rc=$?
    [ -s "$OUT/$n.final.pkl" ] && quiet $PY -B "$S/d1256_pacemaker_test/pm_report.py" "$S" "$OUT/$n.final.pkl" "$OUT/$n.pm.json" >> "$OUT/$n.log" 2>&1
    say "$n done rc $rc"
    rm -f "$OUT/$n.running" ) &
  sleep 30
}
LOOK=../d1354_first_apart/run_look.py
probe KT107_t2 ../d1213_law/run_probe.py "$XK" 2 "$CKS"
for t in 0 1 2; do probe FK107_t$t $LOOK "$XF" $t; probe PK107_t$t $LOOK "$XC" $t; done
probe B107_t3 $LOOK "$XP" 3
for t in 3 4 5; do probe FK107_t$t $LOOK "$XF" $t; probe PK107_t$t $LOOK "$XC" $t; done
probe B107_t4 $LOOK "$XP" 4
wait
NAMES="KT107_t2 B107_t3 B107_t4"
for t in 0 1 2 3 4 5; do NAMES="$NAMES FK107_t$t PK107_t$t"; done
for n in $NAMES; do
  [ -s "$OUT/$n.json" ] && [ -s "$OUT/$n.json.law.json" ] && [ -s "$OUT/$n.final.pkl" ] && [ -s "$OUT/$n.pm.json" ] || stops "$n did not finish (see $OUT/$n.log)"
  [ "$n" = KT107_t2 ] || [ -s "$OUT/$n.json.snaps.json" ] || stops "$n has no record of its counters"
done
say "11.354 done"
