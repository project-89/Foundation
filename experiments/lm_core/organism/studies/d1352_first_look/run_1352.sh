#!/bin/bash
# 11.352 (DESIGN 11.352): A DEVELOPMENT LOOK AT THE MEASUREMENT BEFORE THE OUTCOME, AT 32 BACK. Not a registered test.
#   usage: run_1352.sh run-<commit>        (the snapshot of the commit that carries 11.352)
# Six runs of the depth law's probe (studies/d1213_law/run_probe.py, unchanged), seed 107, 32 back, 256 per
# combination, checkpoints 24, 48, 96, 160, noise paths 0, 1, 2:
#   B107_t<p>   the standing configuration of 11.256 with cycle "exact" and pacemaker 64 (as built)
#   F107_t<p>   the same plus "measure_first": true
# After each run the pacemaker's report. Final line "11.352 done". The driver prints no accuracy.
# Read once, after "11.352 done":  $PY -B <snapshot studies>/d1352_first_look/read_1352.py /Users/parzival/workspace/foundation-runs/d1352
unset PROBE_CERT TURN_EVAL_PER_COMBO PROBE_FINAL_PKL ORGANISM_KERNEL ORGANISM_NOISE FIRST_ALWAYS
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16 PYTHONDONTWRITEBYTECODE=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SNAP=${1:?usage: run_1352.sh run-<commit>}
W=/Users/parzival/workspace/foundation-runs
D=$W/d1352; OUT=$D/runs
S=$W/$SNAP/experiments/lm_core/organism/studies
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
SEED=107; DEPTH=32; PER=256; CKS=24,48,96,160
say() { echo "$(date '+%F %T') $*"; }
quiet() { OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 nice -n 10 "$@"; }
stops() { say "$*: stops"; exit 1; }
[ "$HERE" = "$S/d1352_first_look" ] || stops "this driver is not the snapshot's own ($HERE)"
for d in d388_vocab d1213_law d1256_pacemaker_test d1352_first_look; do [ -d "$S/$d" ] || stops "$S/$d is missing"; done
cmp -s "$S/d1256_pacemaker_test/fcxp0ks_r128.json" "$W/d1215/fcxp0ks_r128.json" || stops "the configuration is not the ladder's"
mkdir -p "$OUT"
mkdir "$D/lock" 2>/dev/null || stops "another driver holds $D/lock (if none is alive, remove the folder by hand)"
trap 'rmdir "$D/lock" 2>/dev/null' EXIT
[ -z "$(pgrep -f "^$PY .*$D/" | head -1)" ] || stops "a run of an earlier start is still alive"
X=$(cat "$S/d1256_pacemaker_test/fcxp0ks_r128.json"); X=${X#\{}; X=${X%\}}
XP="$X, \"cycle\": \"exact\", \"pacemaker\": 64"
XF="$XP, \"measure_first\": true"
quiet $PY -B -c "
import json, sys
x, p, f = (json.loads('{' + a + '}') for a in sys.argv[1:4])
assert p == dict(x, cycle='exact', pacemaker=64) and f == dict(p, measure_first=True)
assert not any(k in x for k in ('cycle', 'pacemaker', 'one_turn', 'measure_first', 'noise_tag'))
" "$X" "$XP" "$XF" || stops "the arms are not the ladder's configuration plus exactly their keys"
[ -e "$D/started.txt" ] || date '+%F %T' > "$D/started.txt"
say "11.352 starts from $SNAP"
probe() {   # NAME CONFIG: one run in the background, with its trained organism; the pacemaker's report after it
  local n=$1 x=$2
  [ -e "$OUT/$n.json" ] && { say "$n exists: skipped"; return; }
  say "$n"
  ( cd "$S/d388_vocab" || exit 1
    export PROBE_FINAL_PKL=$OUT/$n.final.pkl
    $PY -B ../d1213_law/run_probe.py $SEED 8 $DEPTH "$OUT/$n.json" $PER "{$x}" "$CKS" > "$OUT/$n.log" 2>&1
    rc=$?
    [ -s "$OUT/$n.final.pkl" ] && quiet $PY -B "$S/d1256_pacemaker_test/pm_report.py" "$S" "$OUT/$n.final.pkl" "$OUT/$n.pm.json" >> "$OUT/$n.log" 2>&1
    say "$n done rc $rc" ) &
  sleep 30
}
for t in 0 1 2; do
  xb="$XP"; xf="$XF"; [ $t -gt 0 ] && { xb="$XP, \"noise_tag\": $t"; xf="$XF, \"noise_tag\": $t"; }
  probe B107_t$t "$xb"
  probe F107_t$t "$xf"
done
wait
for t in 0 1 2; do for a in B F; do
  n=${a}107_t$t
  [ -s "$OUT/$n.json" ] && [ -s "$OUT/$n.json.law.json" ] && [ -s "$OUT/$n.final.pkl" ] && [ -s "$OUT/$n.pm.json" ] || stops "$n did not finish (see $OUT/$n.log)"
done; done
say "11.352 done"
