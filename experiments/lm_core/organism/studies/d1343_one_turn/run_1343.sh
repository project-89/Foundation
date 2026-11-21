#!/bin/bash
# 11.343 (DESIGN 11.343): EVERY ITEM ONE TURN OF THE CLOCK, AT 64 BACK, BESIDE THE STORED PACEMAKER RUNS OF 11.331.
#   usage: run_1343.sh run-<commit> [check]      (run-<commit>: the snapshot of the commit that carries 11.343)
# Every run executes the code of that one snapshot. The reference arm is not run again: it is the four stored
# pacemaker runs of 11.331 (foundation-runs/d1331/runs/RP64_<seed>), made by the snapshot run-2573cde09.
# Stages:
#   0  start-of-run checks: the snapshot and every file used later; the instruments this test borrows are the pacemaker
#      test's byte for byte (run_probe.py, pm_report.py, judge_1256.py, same_run.py, the configuration); the stored
#      reference runs are all there (their SHA-256 is written down); no organism worker is running; O-C0 (the arm is
#      the ladder's configuration + exactly cycle "exact", pacemaker 64, one_turn true); no RT64 file exists elsewhere.
#      With "check" the driver prints the arm and the worker count and stops here.
#   1  the twins, six short runs (seed 105, 4 back, 6 per combination): A, B, T, E, N, Z of twin_turn.py; the turn
#      reports; twin_turn.py must end "T-TWINS HOLD". Then O-C3: S64_t, the arm at 64 back, 2 per combination, one
#      checkpoint: it completes with its trained organism, both reports and its item record (judge_1343.py smoke).
#      Beside it O-C6 (11.345): 11.331's stored 64-back smoke S64_pm (the pacemaker arm as adopted, the rung's smoke
#      probe) run again from this snapshot must be the stored run bit for bit (same_run.py).
#   2  the four runs RT64_<seed>, seeds 2301 to 2304, 64 back, 256 per combination, checkpoints 120 and 192, through
#      run_turn.py; after each, the pacemaker's report and the turn's report.
# Final line "11.343 done". Any line ending in "stops" means a control failed and nothing is concluded.
# The driver prints no accuracy. Workers: at most 6 at once in stage 1, 4 in stage 2.
# Launch (from foundation-runs):
#   mkdir -p d1343; nohup bash run-<commit>/experiments/lm_core/organism/studies/d1343_one_turn/run_1343.sh run-<commit> >> d1343/run_1343.log 2>&1 &
#   echo $! > d1343/driver.pid      and beside it: power_guard.sh <this PID>
# Judge once, after "11.343 done":
#   $PY -B <snapshot studies>/d1343_one_turn/judge_1343.py lines /Users/parzival/workspace/foundation-runs/d1343 > d1343/judge_lines.txt
unset PROBE_CERT TURN_EVAL_PER_COMBO PROBE_FINAL_PKL
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16 PYTHONDONTWRITEBYTECODE=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SNAP=${1:?usage: run_1343.sh run-<commit> [check]}
CHECK=0; [ "$2" = check ] && CHECK=1
W=/Users/parzival/workspace/foundation-runs
D=$W/d1343; SM=$D/smoke; OUT=$D/runs
S=$W/$SNAP/experiments/lm_core/organism/studies            # this test's snapshot: everything that runs
OLD=$W/run-2573cde09/experiments/lm_core/organism/studies  # the pacemaker test's snapshot: the instruments are compared with it
REF=$W/d1331/runs                                          # the stored reference arm (11.331)
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
SEEDS="2301 2302 2303 2304"
DEPTH=64; PER=256; CKS=120,192
LAW=../d1213_law/run_probe.py; TURN=../d1343_one_turn/run_turn.py
orgs() { echo $(( $(pgrep -f "^$PY (-u )?(-B )?([^ ]*/)?(probe_trace|probe_trace2|run_probe|run_turn|run_stream|curriculum_world)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (-B )?(\.\./[a-z0-9_]+/)?(history_world|history_world_long|history_world_long64|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) + $(pgrep -f "^$PY -u ([^ ]*/)?(replay|key_step)\.py" | wc -l) )); }
lattice() { echo $(( $(pgrep -f "lattice_kernel (static|hebb|hebbfloor) " | wc -l) + $(pgrep -f "form_hebb2\.py (static|plain|budget|hebb|hebbfloor) " | wc -l) )); }
mine() { echo $(( $(orgs) + $(lattice) )); }
slot() { until [ "$(mine)" -lt "$1" ]; do sleep 20; done; }
say() { echo "$(date '+%F %T') $*"; }
quiet() { OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 nice -n 10 "$@"; }
stops() { say "$*: stops"; exit 1; }
note() { if [ $CHECK = 1 ]; then echo "$2"; else echo "$2" > "$SM/$1"; fi; }
reports() {   # OUTDIR NAME: the pacemaker's report (if it has one) and the turn's report beside a trained organism (passive)
  [ -s "$1/$2.final.pkl" ] || return
  quiet $PY -B "$S/d1256_pacemaker_test/pm_report.py" "$S" "$1/$2.final.pkl" "$1/$2.pm.json" >> "$1/$2.log" 2>&1
  quiet $PY -B "$S/d1343_one_turn/turn_report.py" "$S" "$1/$2.final.pkl" "$1/$2.turn.json" >> "$1/$2.log" 2>&1
}
probe() {   # CAP SCRIPT OUTDIR NAME SEED DEPTH PER_COMBO CONFIG CHECKPOINTS: one run in the background, with its trained
            # organism and never the certificate; its reports after it
  local cap=$1 sc=$2 o=$3 n=$4 s=$5 d=$6 p=$7 x=$8 ck=$9
  [ -e "$o/$n.json" ] && { say "$n exists: skipped"; return; }
  slot "$cap"; say "$n"
  ( cd "$S/d388_vocab" || exit 1
    export PROBE_FINAL_PKL=$o/$n.final.pkl
    if [ -n "$ck" ]; then $PY -B "$sc" $s 8 $d "$o/$n.json" $p "{$x}" "$ck" > "$o/$n.log" 2>&1
    else $PY -B "$sc" $s 8 $d "$o/$n.json" $p "{$x}" > "$o/$n.log" 2>&1; fi
    rc=$?
    reports "$o" "$n"
    say "$n done rc $rc" ) &
  sleep 30
}
complete() {   # DIR NAME ITEMS PM: every output of a run (ITEMS 1: its item record; PM 1: the pacemaker's report)
  [ -s "$1/$2.json" ] && [ -s "$1/$2.json.law.json" ] && [ -s "$1/$2.json.trace.npz" ] && [ -s "$1/$2.final.pkl" ] && [ -s "$1/$2.turn.json" ] \
    && { [ "$3" != 1 ] || [ -s "$1/$2.json.items.npz" ]; } && { [ "$4" != 1 ] || [ -s "$1/$2.pm.json" ]; }
}
# stage 0: start-of-run checks
for f in S64_pm.json S64_pm.json.law.json S64_pm.json.trace.npz S64_pm.final.pkl; do [ -s "$W/d1331/smoke/$f" ] || stops "the stored smoke $W/d1331/smoke/$f is missing"; done
cmp -s "$S/d1247_rung128/run_probe.py" "$OLD/d1247_rung128/run_probe.py" || stops "the rung's smoke probe is not the pacemaker test's byte for byte"
for d in d388_vocab d1213_law d1247_rung128 d1256_pacemaker_test d1233_keylever d1225_replay d326_context_scale d1343_one_turn; do [ -d "$S/$d" ] || stops "$S/$d is missing"; done
for f in d1213_law/run_probe.py d1213_law/judge_1214.py d1256_pacemaker_test/pm_report.py d1256_pacemaker_test/judge_1256.py d1233_keylever/same_run.py d1225_replay/replay.py d1256_pacemaker_test/fcxp0ks_r128.json; do
  cmp -s "$S/$f" "$OLD/$f" || stops "$f is not the pacemaker test's byte for byte"
done
for f in "$S/d1343_one_turn/run_turn.py" "$S/d1343_one_turn/turn_report.py" "$S/d1343_one_turn/twin_turn.py" "$S/d1343_one_turn/judge_1343.py" \
  "$W/d1215/fcxp0ks_r128.json" "$W/d1256/smoke/S_pm.json" "$W/d1256/smoke/S_pm.final.pkl"; do
  [ -s "$f" ] || stops "$f is missing"
done
[ "$HERE" = "$S/d1343_one_turn" ] || stops "this driver is not the snapshot's own ($HERE)"
for s in $SEEDS; do for e in .json .json.law.json .json.trace.npz .final.pkl .pm.json; do [ -s "$REF/RP64_$s$e" ] || stops "the stored reference $REF/RP64_$s$e is missing"; done; done
[ $CHECK = 1 ] || mkdir -p "$SM" "$OUT"
if [ $CHECK = 0 ] && [ ! -e "$SM/started.txt" ]; then [ "$(mine)" -eq 0 ] || stops "a worker is running at the start"; fi
if [ $CHECK = 0 ]; then [ -z "$(pgrep -f "^$PY .*$D/" | head -1)" ] || stops "a run of an earlier start of this test is still alive: wait for it to end, then start again"; fi
# O-C0
cmp -s "$S/d1256_pacemaker_test/fcxp0ks_r128.json" "$W/d1215/fcxp0ks_r128.json" || { note oc0.txt "O-C0 FAILS"; stops "the configuration is not the ladder's (O-C0)"; }
X=$(cat "$S/d1256_pacemaker_test/fcxp0ks_r128.json"); X=${X#\{}; X=${X%\}}
XE="$X, \"cycle\": \"exact\""
XP="$XE, \"pacemaker\": 64"
XT="$XP, \"one_turn\": true"
quiet $PY -B -c "
import json, sys
x, e, p, t = (json.loads('{' + a + '}') for a in sys.argv[1:5])
assert e == dict(x, cycle='exact') and p == dict(e, pacemaker=64) and t == dict(p, one_turn=True)
assert not any(k in x for k in ('cycle', 'pacemaker', 'one_turn'))
" "$X" "$XE" "$XP" "$XT" || { note oc0.txt "O-C0 FAILS"; stops "the arm is not the ladder's configuration plus exactly its keys (O-C0)"; }
note oc0.txt "O-C0 HOLDS"
[ -z "$(find "$W" -maxdepth 5 -path "$W/run-*" -prune -o -name "RT64_*" -not -path "$D/*" -print 2>/dev/null | head -1)" ] || stops "a file named RT64_* exists outside $D"
if [ $CHECK = 1 ]; then
  echo "one_turn arm: {$XT}" | rev | cut -c1-80 | rev
  echo "workers now: organism $(orgs), lattice $(lattice)"; echo "check ends (nothing written)"; exit 0
fi
[ -e "$SM/started.txt" ] || date '+%F %T' > "$SM/started.txt"
[ -e "$SM/ref_sha256.txt" ] || ( cd "$REF" && { for s in $SEEDS; do shasum -a 256 RP64_$s.json RP64_$s.json.law.json RP64_$s.json.trace.npz RP64_$s.final.pkl RP64_$s.pm.json; done
  shasum -a 256 ../smoke/S64_pm.json ../smoke/S64_pm.json.law.json ../smoke/S64_pm.json.trace.npz ../smoke/S64_pm.final.pkl; } ) > "$SM/ref_sha256.txt"
say "O-C0 holds; the instruments are the pacemaker test's; 11.343 starts from $SNAP"
# stage 1: the twins, then the 64-back smoke
probe 6 $LAW  "$SM" A 105 4 6 "$XP" ""
probe 6 $TURN "$SM" B 105 4 6 "$XP" ""
probe 6 $TURN "$SM" T 105 4 6 "$XT" ""
probe 6 $TURN "$SM" E 105 4 6 "$XE" ""
probe 6 $TURN "$SM" N 105 4 6 "$XE, \"one_turn\": true" ""
probe 6 $TURN "$SM" Z 105 4 6 "$XE, \"pacemaker\": 64, \"pacemaker_noise\": false, \"one_turn\": true" ""
wait
complete "$SM" A 0 1 || stops "A did not finish (see $SM/A.log)"
for n in B T Z; do complete "$SM" $n 1 1 || stops "$n did not finish (see $SM/$n.log)"; done
for n in E N; do complete "$SM" $n 1 0 || stops "$n did not finish (see $SM/$n.log)"; done
quiet $PY -B "$S/d1343_one_turn/twin_turn.py" "$S" "$SM" "$W/d1256/smoke" > "$SM/twin.txt" 2>&1
[ "$(tail -1 "$SM/twin.txt")" = "T-TWINS HOLD" ] || stops "the twins do not hold (see $SM/twin.txt)"
say "the twins hold"
export TURN_EVAL_PER_COMBO=1          # the smoke's evaluation: one trial per combination (run_turn.py), as 11.331's smoke probe
probe 6 $TURN "$SM" S64_t 105 $DEPTH 2 "$XT" 1
unset TURN_EVAL_PER_COMBO
probe 6 ../d1247_rung128/run_probe.py "$SM" S64_pm 105 $DEPTH 2 "$XP" 1      # O-C6: 11.331's own smoke, from this snapshot
wait
complete "$SM" S64_pm 0 1 || stops "S64_pm did not finish (O-C6; see $SM/S64_pm.log)"
quiet $PY -B "$S/d1233_keylever/same_run.py" "$S" "$W/d1331/smoke" S64_pm "$SM" S64_pm > "$SM/oc6.txt" 2>&1
[ "$(tail -1 "$SM/oc6.txt")" = "K-C1 HOLDS" ] || stops "the code at its defaults is not 11.331's at 64 back (O-C6; see $SM/oc6.txt)"
say "O-C6 holds"
complete "$SM" S64_t 1 1 || stops "S64_t did not finish with its trained organism, reports and item record (O-C3; see $SM/S64_t.log)"
quiet $PY -B "$HERE/judge_1343.py" smoke "$D" > "$SM/oc3.txt" 2>&1
[ "$(tail -1 "$SM/oc3.txt")" = "O-C3 HOLDS" ] || stops "O-C3 does not hold (see $SM/oc3.txt)"
say "O-C3 holds: the batch starts"
# stage 2: the four runs
for s in $SEEDS; do
  if [ -s "$OUT/RT64_$s.json" ] && [ -s "$OUT/RT64_$s.final.pkl" ] && [ -s "$OUT/RT64_$s.json.items.npz" ] \
     && { [ ! -s "$OUT/RT64_$s.pm.json" ] || [ ! -s "$OUT/RT64_$s.turn.json" ]; }; then
    say "RT64_$s: a report is missing; writing it"; reports "$OUT" RT64_$s      # a finished run is never thrown away
  fi
  [ -e "$OUT/RT64_$s.json" ] && { complete "$OUT" RT64_$s 1 1 || stops "RT64_$s.json exists without all its outputs: move $OUT/RT64_$s.* away by hand, then start again"; }
done
for s in $SEEDS; do probe 4 $TURN "$OUT" RT64_$s $s $DEPTH $PER "$XT" $CKS; done
wait
for s in $SEEDS; do complete "$OUT" RT64_$s 1 1 || stops "RT64_$s did not finish (see $OUT/RT64_$s.log)"; done
( cd "$REF" && shasum -a 256 -c "$SM/ref_sha256.txt" > "$SM/ref_sha256_end.txt" 2>&1 ) || stops "a stored reference file changed during the test (see $SM/ref_sha256_end.txt)"
say "11.343 done"
