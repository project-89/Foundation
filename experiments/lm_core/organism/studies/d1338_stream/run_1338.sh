#!/bin/bash
# 11.338 driver: THE STREAM'S TWIN. usage: run_1338.sh run-<old commit> run-<new commit>
# OLD = the snapshot of the commit before Organism.live was added; NEW = the snapshot of this entry's commit.
# Six short runs (seed 105, 4 back, 6 per combination, one checkpoint at 3), one worker each, then the comparisons.
# It refuses a second start. It prints no accuracy.
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OLD=${1:?usage: run_1338.sh run-<old> run-<new>}; NEW=${2:?usage: run_1338.sh run-<old> run-<new>}
W=/Users/parzival/workspace/foundation-runs
D=$W/d1338; mkdir -p "$D"
[ -e "$D/started.txt" ] && { echo "already started: stops"; exit 1; }
date '+%F %T' > "$D/started.txt"
unset PROBE_CERT STREAM_FLIP
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMBA_NUM_THREADS=1
export ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16 PYTHONDONTWRITEBYTECODE=1
SO=$W/$OLD/experiments/lm_core/organism/studies; SN=$W/$NEW/experiments/lm_core/organism/studies
say() { echo "$(date '+%F %T') $*"; }
stops() { say "$*: stops"; exit 1; }
X=$(cat "$SN/d1256_pacemaker_test/fcxp0ks_r128.json"); X=${X#\{}; X=${X%\}}
XP="$X, \"cycle\": \"exact\", \"pacemaker\": 64"
cmp -s "$SO/d1256_pacemaker_test/fcxp0ks_r128.json" "$SN/d1256_pacemaker_test/fcxp0ks_r128.json" || stops "the two snapshots' configurations differ"
cmp -s "$SO/d1213_law/run_probe.py" "$SN/d1213_law/run_probe.py" || stops "run_probe.py differs between the snapshots"
has_live() { ( cd "$1/d388_vocab" && $PY -B -c "
import sys; sys.path.insert(0, '../d1213_law')
import run_probe
from lm_core.organism import organism as o
print(hasattr(o.Organism, 'live'), o.__file__.startswith('$W/$2/'))" 2>/dev/null | tail -1 ); }
[ "$(has_live "$SO" "$OLD")" = "False True" ] || stops "the old snapshot does not load its own organism without live"
[ "$(has_live "$SN" "$NEW")" = "True True" ] || stops "the new snapshot does not load its own organism with live"
say "S-C0 holds: each snapshot loads its own organism; the old one has no live, the new one has; 11.338 starts"
run() {   # NAME STUDIES SCRIPT CONFIG [FLIP]: one run in the background
  local n=$1 s=$2 sc=$3 x=$4 flip=$5
  say "$n"
  ( cd "$s/d388_vocab" || exit 1
    export PROBE_FINAL_PKL=$D/$n.final.pkl
    [ -n "$flip" ] && export STREAM_FLIP=$flip
    nice -n 5 $PY -B "$sc" 105 8 4 "$D/$n.json" 6 "{$x}" 3 > "$D/$n.log" 2>&1
    say "$n done rc $?" ) &
}
run O_pm "$SO" ../d1213_law/run_probe.py "$XP"
run A_pm "$SN" ../d1213_law/run_probe.py "$XP"
run B_pm "$SN" ../d1338_stream/run_stream.py "$XP"
run C_pm "$SN" ../d1338_stream/run_stream.py "$XP" 40
run A_ab "$SN" ../d1213_law/run_probe.py "$X"
run B_ab "$SN" ../d1338_stream/run_stream.py "$X"
wait
for n in O_pm A_pm B_pm C_pm A_ab B_ab; do
  [ -s "$D/$n.json" ] && [ -s "$D/$n.json.law.json" ] && [ -s "$D/$n.json.trace.npz" ] && [ -s "$D/$n.final.pkl" ] \
    || stops "$n did not finish (see $D/$n.log)"
done
for n in O_pm A_pm B_pm C_pm; do
  nice -n 10 $PY -B "$SN/d1256_pacemaker_test/pm_report.py" "$SN" "$D/$n.final.pkl" "$D/$n.pm.json" >> "$D/$n.log" 2>&1 \
    || stops "no pacemaker report for $n"
done
twin() { nice -n 10 $PY -B "$SN/d1338_stream/twin_stream.py" "$SN" "$D" "$1" "$2" > "$D/twin_$1_$2.txt" 2>&1; tail -1 "$D/twin_$1_$2.txt"; }
say "S-C1 (old code and new code, the calling harness, pacemaker): $(twin O_pm A_pm)"
say "S-TWIN-PM (the calling harness and the stream, pacemaker): $(twin A_pm B_pm)"
say "S-TWIN-AB (the calling harness and the stream, as built): $(twin A_ab B_ab)"
say "S-C3 (one answer inverted on turn 40; the tool must say FAILS): $(twin B_pm C_pm)"
say "11.338 done"
