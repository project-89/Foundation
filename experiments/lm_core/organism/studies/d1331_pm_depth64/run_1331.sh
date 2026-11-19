#!/bin/bash
# 11.331 (DESIGN 11.331): THE PACEMAKER AT 64 BACK, BESIDE THE EXACT CYCLE, ON FRESH SEEDS.
#   usage: run_1331.sh run-<commit> [check]      (run-<commit>: the snapshot of the commit that carries 11.331)
# Every organism run executes the code of the pacemaker test's own snapshot (run-2573cde09: the organism, the probes,
# pm_report.py, same_run.py), so the organism is 11.256's by construction, as in the retest (11.269). From the snapshot
# given come only this driver and judge_1331.py.
# Stages:
#   0  start-of-run checks: the snapshots and every file used later; no organism worker running; D-C0 (the
#      configuration is the ladder's byte for byte; exact = it + exactly cycle "exact"; pacemaker = exact + exactly
#      pacemaker 64); D-C2 (no file named with a seed of this test exists outside its own folder).
#      With "check" the driver prints the arms and the worker count and stops here.
#   1  D-C1: 11.256's smoke S_pm again (seed 105, 4 back, 6 per combination, pacemaker): the stored run bit for bit
#      (same_run.py). D-C3: S64_pm, the pacemaker at 64 back, 2 per combination, through the rung's smoke probe:
#      it completes with its trained organism and the pacemaker's report (judge_1331.py smoke).
#   2  the eight runs, 64 back, 256 per combination, checkpoints 120 and 192, trained organism, no certificate:
#      RE64_s (exact cycle) and RP64_s (pacemaker, 64 units), seeds 2301 to 2304, in the order RE, RP seed by seed.
#      After each pacemaker run its report (pm_report.py).
# Final line "11.331 done". Any line ending in "stops" means a control failed and nothing is concluded.
# The driver prints no accuracy. Workers: at most 8 on the machine, counting the lattice workers of 11.329 too.
# Launch (from foundation-runs):
#   mkdir -p d1331; nohup bash run-<commit>/experiments/lm_core/organism/studies/d1331_pm_depth64/run_1331.sh run-<commit> >> d1331/run_1331.log 2>&1 &
#   echo $! > d1331/driver.pid      and beside it: power_guard.sh <this PID>
# Judge once, after "11.331 done":
#   $PY <snapshot studies>/d1331_pm_depth64/judge_1331.py lines /Users/parzival/workspace/foundation-runs/d1331 > d1331/judge_lines.txt
unset PROBE_CERT
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16 PYTHONDONTWRITEBYTECODE=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SNAP=${1:?usage: run_1331.sh run-<commit> [check]}
CHECK=0; [ "$2" = check ] && CHECK=1
W=/Users/parzival/workspace/foundation-runs
D=$W/d1331; SM=$D/smoke; OUT=$D/runs
NEW=$W/$SNAP/experiments/lm_core/organism/studies            # this driver's snapshot: the driver and the judge
PMS=$W/run-2573cde09/experiments/lm_core/organism/studies    # the pacemaker test's snapshot: everything that runs
REF=$W/d1256                                                 # the pacemaker test's outputs (its smoke S_pm is D-C1's reference)
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
SEEDS="2301 2302 2303 2304"
UNITS=64; DEPTH=64; PER=256; CKS=120,192
LAW=../d1213_law/run_probe.py
orgs() { echo $(( $(pgrep -f "^$PY (-u )?([^ ]*/)?(probe_trace|probe_trace2|run_probe|curriculum_world)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|history_world_long|history_world_long64|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) + $(pgrep -f "^$PY -u ([^ ]*/)?(replay|key_step)\.py" | wc -l) )); }
lattice() { echo $(( $(pgrep -f "lattice_kernel (static|hebb|hebbfloor) " | wc -l) + $(pgrep -f "form_hebb2\.py (static|plain|budget|hebb|hebbfloor) " | wc -l) )); }
mine() { echo $(( $(orgs) + $(lattice) )); }
slot() { until [ "$(mine)" -lt 8 ]; do sleep 20; done; }
say() { echo "$(date '+%F %T') $*"; }
quiet() { OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 nice -n 10 "$@"; }
stops() { say "$*: stops"; exit 1; }
note() { if [ $CHECK = 1 ]; then echo "$2"; else echo "$2" > "$SM/$1"; fi; }
pmrep() {   # OUTDIR NAME: the pacemaker's report beside a trained organism (passive; niced, one thread)
  [ -s "$1/$2.final.pkl" ] && quiet $PY -B "$PMS/d1256_pacemaker_test/pm_report.py" "$PMS" "$1/$2.final.pkl" "$1/$2.pm.json" >> "$1/$2.log" 2>&1
}
probe() {   # SCRIPT OUTDIR NAME SEED DEPTH PER_COMBO CONFIG CHECKPOINTS PM: one probe run in the background, from the
            # pacemaker test's snapshot, with the trained organism and never the certificate; with PM 1 the report after it
  local sc=$1 o=$2 n=$3 s=$4 d=$5 p=$6 x=$7 ck=$8 pm=$9
  [ -e "$o/$n.json" ] && { say "$n exists: skipped"; return; }
  slot; say "$n"
  ( cd "$PMS/d388_vocab" || exit 1
    export PROBE_FINAL_PKL=$o/$n.final.pkl
    if [ -n "$ck" ]; then $PY "$sc" $s 8 $d "$o/$n.json" $p "{$x}" "$ck" > "$o/$n.log" 2>&1
    else $PY "$sc" $s 8 $d "$o/$n.json" $p "{$x}" > "$o/$n.log" 2>&1; fi
    rc=$?
    [ "$pm" = 1 ] && pmrep "$o" "$n"
    say "$n done rc $rc" ) &
  sleep 30
}
complete() {   # DIR NAME PM: every output of a run
  [ -s "$1/$2.json" ] && [ -s "$1/$2.json.law.json" ] && [ -s "$1/$2.json.trace.npz" ] && [ -s "$1/$2.final.pkl" ] \
    && { [ "$3" != 1 ] || [ -s "$1/$2.pm.json" ]; }
}
# stage 0: start-of-run checks
for d in d388_vocab d1213_law d1247_rung128 d1256_pacemaker_test d1233_keylever; do [ -d "$PMS/$d" ] || stops "$PMS/$d is missing"; done
for f in "$PMS/d1213_law/run_probe.py" "$PMS/d1247_rung128/run_probe.py" "$PMS/d1256_pacemaker_test/pm_report.py" \
  "$PMS/d1256_pacemaker_test/judge_1256.py" "$PMS/d1256_pacemaker_test/fcxp0ks_r128.json" "$PMS/d1233_keylever/same_run.py" \
  "$W/d1215/fcxp0ks_r128.json" "$REF/smoke/S_pm.json" "$REF/smoke/S_pm.final.pkl" "$HERE/judge_1331.py" "$NEW/d1331_pm_depth64/run_1331.sh"; do
  [ -s "$f" ] || stops "$f is missing"
done
[ "$HERE" = "$NEW/d1331_pm_depth64" ] || stops "this driver is not the snapshot's own ($HERE)"
[ $CHECK = 1 ] || mkdir -p "$SM" "$OUT"
if [ $CHECK = 0 ] && [ ! -e "$SM/started.txt" ]; then [ "$(orgs)" -eq 0 ] || stops "an organism worker is running at the start"; fi
# D-C0
cmp -s "$PMS/d1256_pacemaker_test/fcxp0ks_r128.json" "$W/d1215/fcxp0ks_r128.json" || { note dc0.txt "D-C0 FAILS"; stops "the configuration is not the ladder's (D-C0)"; }
X=$(cat "$PMS/d1256_pacemaker_test/fcxp0ks_r128.json"); X=${X#\{}; X=${X%\}}
XE="$X, \"cycle\": \"exact\""
XP="$XE, \"pacemaker\": $UNITS"
quiet $PY -B -c "
import json, sys
x = json.loads('{' + sys.argv[1] + '}'); e = json.loads('{' + sys.argv[2] + '}'); p = json.loads('{' + sys.argv[3] + '}')
assert e == dict(x, cycle='exact') and p == dict(e, pacemaker=64) and 'cycle' not in x and 'pacemaker' not in x
" "$X" "$XE" "$XP" || { note dc0.txt "D-C0 FAILS"; stops "the arms are not the ladder's configuration plus exactly their keys (D-C0)"; }
note dc0.txt "D-C0 HOLDS"
# D-C2: no file named with these seeds exists outside this test's own folder
for s in $SEEDS; do
  [ -z "$(find "$W" -maxdepth 5 -path "$W/run-*" -prune -o \( -name "*_$s.*" -o -name "*_${s}_*" \) -not -path "$D/*" -print 2>/dev/null | head -1)" ] \
    || { note dc2.txt "D-C2 FAILS"; stops "a file named with seed $s exists outside $D (D-C2)"; }
done
note dc2.txt "D-C2 HOLDS"
if [ $CHECK = 1 ]; then
  echo "exact:     {$XE}" | cut -c1-200; echo "pacemaker: {$XP}" | rev | cut -c1-60 | rev
  echo "workers now: organism $(orgs), lattice $(lattice)"; echo "check ends (nothing written)"; exit 0
fi
[ -e "$SM/started.txt" ] || date '+%F %T' > "$SM/started.txt"
say "D-C0 and D-C2 hold; 11.331 starts from $SNAP (runs from run-2573cde09)"
# stage 1: D-C1 and the 64-back smoke
probe $LAW "$SM" S_pm 105 4 6 "$XP" "" 1
probe ../d1247_rung128/run_probe.py "$SM" S64_pm 105 $DEPTH 2 "$XP" 1 1
wait
complete "$SM" S_pm 1 || stops "S_pm did not finish (see $SM/S_pm.log)"
quiet $PY "$PMS/d1233_keylever/same_run.py" "$PMS" "$REF/smoke" S_pm "$SM" S_pm > "$SM/dc1.txt" 2>&1
[ "$(tail -1 "$SM/dc1.txt")" = "K-C1 HOLDS" ] || stops "S_pm is not 11.256's stored run bit for bit (D-C1; see $SM/dc1.txt)"
complete "$SM" S64_pm 1 || stops "S64_pm did not finish with its trained organism and report (D-C3; see $SM/S64_pm.log)"
quiet $PY -B "$HERE/judge_1331.py" smoke "$D" > "$SM/dc3.txt" 2>&1
[ "$(tail -1 "$SM/dc3.txt")" = "D-C3 HOLDS" ] || stops "D-C3 does not hold (see $SM/dc3.txt)"
say "D-C1 and D-C3 hold: the batch starts"
# stage 2: the eight runs
for s in $SEEDS; do
  [ -s "$OUT/RP64_$s.json" ] && [ -s "$OUT/RP64_$s.final.pkl" ] && [ ! -s "$OUT/RP64_$s.pm.json" ] && { say "RP64_$s: the pacemaker's report is missing; writing it"; pmrep "$OUT" RP64_$s; }
  [ -e "$OUT/RE64_$s.json" ] && { complete "$OUT" RE64_$s 0 || stops "RE64_$s.json exists without all its outputs: move $OUT/RE64_$s.* away by hand, then start again"; }
  [ -e "$OUT/RP64_$s.json" ] && { complete "$OUT" RP64_$s 1 || stops "RP64_$s.json exists without all its outputs: move $OUT/RP64_$s.* away by hand, then start again"; }
done
for s in $SEEDS; do
  probe $LAW "$OUT" RE64_$s $s $DEPTH $PER "$XE" $CKS 0
  probe $LAW "$OUT" RP64_$s $s $DEPTH $PER "$XP" $CKS 1
done
wait
for s in $SEEDS; do
  complete "$OUT" RE64_$s 0 || stops "RE64_$s did not finish (see $OUT/RE64_$s.log)"
  complete "$OUT" RP64_$s 1 || stops "RP64_$s did not finish (see $OUT/RP64_$s.log)"
done
say "11.331 done"
