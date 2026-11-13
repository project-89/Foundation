#!/bin/bash
# 11.255: THE FRESH-SEED LEG AT 128 BACK (Michael, 2026-11-13: "the fresh 128 seed leg next after the current run").
# Derived from the rung's driver (d1247_rung128/run_128.sh) by exact replacements only: the eight runs are
# C128f_{1301..1308}, as built, noise path 0, 128 back to 120 per combination, checkpoints 48 and 96, with the trained
# organism and the certificate; no lever pair. Everything that computes is the rung's snapshot's (run-e26a50dc3):
# organism code, probe, certificate, configuration, smoke probe and smoke judge. This file itself is read from a later
# snapshot (the commit that adds it) and takes run-e26a50dc3 as its argument.
# Stages: 0 start-of-run checks, R-C1c, F-C0 (11.244 done; an empty machine; no C128f file outside d1255/runs);
#   1 R-C0; 2 S_old, S_new, S128 and R-C1, R-C2 (as the rung's); 3 the eight, under the cap of 8 workers;
#   4 wait; every output present; "11.255 done".
# It stops at the first control that does not hold and prints no accuracy: nothing is read on a part.
# usage: run_128f.sh run-e26a50dc3 [check]    ("check" runs stages 0 and 1 only and writes nothing)
# Launch (from foundation-runs), only after "11.244 done" and never beside another driver:
#   mkdir -p d1255; nohup bash run-<later commit>/experiments/lm_core/organism/studies/d1255_fresh128/run_128f.sh run-e26a50dc3 > d1255/run_128f.log 2>&1 &
#   and beside it: power_guard.sh <this PID>
# Judge once, after "11.255 done": judge_128f.py lines d1255 (in this folder).
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SNAP=${1:?usage: run_128f.sh run-e26a50dc3 [check]}
[ "$SNAP" = run-e26a50dc3 ] || { echo "11.255 runs from the rung's snapshot, run-e26a50dc3"; exit 1; }
CHECK=0; [ "$2" = check ] && CHECK=1
W=/Users/parzival/workspace/foundation-runs
D=$W/d1255; OUT=$D/runs; SM=$D/smoke
ST=$W/$SNAP/experiments/lm_core/organism/studies
OLD=$W/run-4d4a32cce/experiments/lm_core/organism/studies    # the ladder's snapshot; it also ran C64d (d1215/arm.txt)
HERE=$ST/d1247_rung128      # the rung's folder in the rung's snapshot: configuration, smoke probe, smoke judge
SEEDS="1301 1302 1303 1304 1305 1306 1307 1308"
mine() { echo $(( $(pgrep -f "^$PY (-u )?([^ ]*/)?(probe_trace|probe_trace2|run_probe|curriculum_world)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|history_world_long|history_world_long64|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) + $(pgrep -f "^$PY -u ([^ ]*/)?(replay|key_step)\.py" | wc -l) )); }
slot() { until [ "$(mine)" -lt 8 ]; do sleep 20; done; }              # the rung's first launches
say() { echo "$(date '+%F %T') $*"; }
quiet() { OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 nice -n 10 "$@"; }   # passive work: niced, one thread
stops() { say "$*: stops"; exit 1; }
note() { if [ $CHECK = 1 ]; then echo "$2"; else echo "$2" > "$SM/$1"; fi; }   # a control's verdict, kept for the judge
probe() {   # WAITER STUDIES SCRIPT OUTDIR NAME SEED DEPTH PER_COMBO CONFIG CHECKPOINTS CERT: one probe run in the
            # background, always with the trained organism (PROBE_FINAL_PKL); with CERT 1 also the certificate
  local wt=$1 st=$2 sc=$3 o=$4 n=$5 s=$6 d=$7 p=$8 x=$9 ck=${10} cert=${11}
  [ -e "$o/$n.json" ] && { say "$n exists: skipped"; return; }
  $wt; say "$n"
  ( cd "$st/d388_vocab" || exit 1
    export PROBE_FINAL_PKL=$o/$n.final.pkl
    [ "$cert" = 1 ] && export PROBE_CERT=1
    if [ -n "$ck" ]; then $PY "$sc" $s 8 $d "$o/$n.json" $p "{$x}" "$ck" > "$o/$n.log" 2>&1
    else $PY "$sc" $s 8 $d "$o/$n.json" $p "{$x}" > "$o/$n.log" 2>&1; fi
    say "$n done rc $?" ) &
  sleep 30
}
complete() {   # DIR NAME: every output of a run with the certificate
  [ -s "$1/$2.json" ] && [ -s "$1/$2.json.law.json" ] && [ -s "$1/$2.json.trace.npz" ] && [ -s "$1/$2.final.pkl" ] \
    && [ -s "$1/$2.json.cert.json" ]
}
MAIN=$(for s in $SEEDS; do printf "C128f_%s " $s; done)
# stage 0: start-of-run checks
[ -d "$ST/d388_vocab" ] && [ -d "$ST/d1213_law" ] && [ -d "$ST/d1215_homeostasis" ] && [ -d "$ST/d1233_keylever" ] \
  && [ -d "$ST/d1225_replay" ] && [ -d "$OLD/d388_vocab" ] && [ -d "$HERE" ] || stops "a snapshot is missing"
for f in "$ST/d1213_law/run_probe.py" "$ST/d1213_law/judge_c6k.py" "$ST/d1215_homeostasis/read_cert.py" \
  "$ST/d1215_homeostasis/judge_c6s.py" "$ST/d1233_keylever/same_run.py" "$ST/d1225_replay/replay.py" \
  "$HERE/run_probe.py" "$HERE/judge_128.py" "$HERE/fcxp0ks_r128.json" "$W/d1215/fcxp0ks_r128.json" \
  "$OLD/d1213_law/run_probe.py" "$OLD/d1215_homeostasis/read_cert.py"; do
  [ -s "$f" ] || stops "$f is missing"
done
for s in $SEEDS; do for e in .json .json.law.json .json.cert.json; do
  [ -s "$W/d1215/runs64_ks/C64f_$s$e" ] || stops "C64f_$s$e (the 64-back run the judge pairs with) is missing"
done; done
# the development runs the judge's interval is recomputed from (review of 11.255)
for s in 105 106; do for t in 0 1 2; do
  [ -s "$W/d1215/runs64_ks/C64d_${s}_t$t.json.law.json" ] || stops "C64d_${s}_t$t.json.law.json (the judge needs it) is missing"
  [ -s "$W/d1247/runs/C128d_${s}_t$t.json.law.json" ] || stops "C128d_${s}_t$t.json.law.json (the judge needs it) is missing"
done; done
# F-C0: 11.244 is done, no organism worker is running (two drivers are never side by side), and no 128-back file
# named with these seeds exists outside this run's folder
grep -q "11.244 done" "$W/d1244/run_1244.log" 2>/dev/null || stops "11.244 is not done (F-C0)"
[ $CHECK = 1 ] || [ "$(mine)" -eq 0 ] || stops "organism workers are running ($(mine)): this driver starts on an empty machine (F-C0)"
F=$(find "$W" -maxdepth 6 -path "$W/run-*" -prune -o -name 'C128f_*' -not -path "$OUT/*" -print 2>/dev/null | head -1)
[ -z "$F" ] || stops "$F exists outside d1255/runs (F-C0)"
# a first start finds no run of this leg; a restart (snapshot.txt present) may find finished ones, which are skipped
[ -s "$D/snapshot.txt" ] || [ -z "$(ls "$OUT"/C128f_* 2>/dev/null | head -1)" ] \
  || stops "d1255/runs holds C128f files but d1255 has no snapshot.txt: not this driver's outputs (F-C0)"
# no other driver alive, whether or not it has a worker running at this moment (review of 11.255)
for o in d1244 d1247 d1256 d1256_128; do
  op=$(cat "$W/$o/driver.pid" 2>/dev/null)
  [ -n "$op" ] && kill -0 "$op" 2>/dev/null && ps -p "$op" -o command= | grep -q 'run_[0-9a-z]*\.sh' \
    && { [ $CHECK = 1 ] && echo "note: the driver of $o (PID $op) is alive" || stops "the driver of $o (PID $op) is alive: two drivers are never side by side (F-C0)"; }
done
# outputs of one snapshot only, and no earlier start still alive (a restart would launch its runs twice)
if [ -s "$D/snapshot.txt" ] && [ "$(cat "$D/snapshot.txt")" != "$SNAP" ]; then
  stops "d1255 holds outputs made from $(cat "$D/snapshot.txt"), not $SNAP: move d1255 aside first"
fi
[ $CHECK = 1 ] || ! pgrep -f "^$PY .*\.py .*$D/" > /dev/null \
  || stops "processes of an earlier start still write into d1255 (PIDs $(pgrep -f "^$PY .*\.py .*$D/" | tr '\n' ' ')): let them end first"
[ $CHECK = 1 ] || mkdir -p "$OUT" "$SM"
# R-C1c: the short runs reach neither the checkpoints nor the certificate; that code is the ladder snapshot's, byte for byte
for f in d1213_law/run_probe.py d1215_homeostasis/read_cert.py; do
  cmp -s "$OLD/$f" "$ST/$f" || { note rc1c.txt "R-C1c FAILS"; stops "$f differs from the ladder's snapshot (R-C1c)"; }
done
note rc1c.txt "R-C1c HOLDS"
# stage 1: R-C0
cmp -s "$HERE/fcxp0ks_r128.json" "$W/d1215/fcxp0ks_r128.json" || { note rc0.txt "R-C0 FAILS"; stops "the configuration is not the ladder's (R-C0)"; }
X=$(cat "$HERE/fcxp0ks_r128.json"); X=${X#\{}; X=${X%\}}
$PY -c "
import json, sys
x = json.loads('{' + sys.argv[1] + '}')
assert 'write_keys' not in x and 'noise_tag' not in x and 'cycle' not in x, 'the as-built configuration holds write_keys, noise_tag or cycle'
assert x['registers'] == 128 and x['bank'] == 768 and x['answer_bound'] == 2.0 and x['answer_bound_form'] == 'gain'
assert x['read_pool_prior'] == 0.0 and x['in_use_source'] == 'trace' and x['answer_bound_power'] == 2
" "$X" || { note rc0.txt "R-C0 FAILS"; stops "bad configurations (R-C0)"; }
note rc0.txt "R-C0 HOLDS"
if [ $CHECK = 1 ]; then echo "AS BUILT {$X}"; echo "RUNS $MAIN"; echo "workers now $(mine)"; echo "R-C1c, R-C0 and F-C0 hold"; exit 0; fi
[ -s "$D/snapshot.txt" ] || echo "$SNAP" > "$D/snapshot.txt"
say "R-C1c, R-C0 and F-C0 hold; 11.255 starts from $SNAP"
say "driver $0"                 # ties the judged run to the reviewed file (review of 11.255)
# stage 2: the short runs and the smoke, then R-C1 and R-C2
for n in S_old S_new; do
  [ -e "$SM/$n.json" ] && { [ -s "$SM/$n.json.law.json" ] && [ -s "$SM/$n.json.trace.npz" ] && [ -s "$SM/$n.final.pkl" ] \
    || stops "$SM/$n.json exists without its other outputs: delete $SM/$n.* by hand, then start again"; }
done
[ -e "$SM/S128.json" ] && { complete "$SM" S128 || stops "$SM/S128.json exists without its other outputs: delete $SM/S128.* by hand, then start again"; }
probe slot "$OLD" ../d1213_law/run_probe.py "$SM" S_old 105 4 6 "$X" "" 0
probe slot "$ST" ../d1213_law/run_probe.py "$SM" S_new 105 4 6 "$X" "" 0
probe slot "$ST" ../d1247_rung128/run_probe.py "$SM" S128 105 128 2 "$X" 1 1
wait
for n in S_old S_new; do
  [ -s "$SM/$n.json" ] && [ -s "$SM/$n.json.law.json" ] && [ -s "$SM/$n.json.trace.npz" ] && [ -s "$SM/$n.final.pkl" ] \
    || stops "$n did not finish (see $SM/$n.log)"
done
complete "$SM" S128 || stops "S128 did not finish (see $SM/S128.log): R-C2 does not hold"
cd "$ST/d388_vocab" || stops "no folder $ST/d388_vocab"
quiet $PY "$ST/d1233_keylever/same_run.py" "$ST" "$SM" S_old "$SM" S_new > "$SM/rc1.txt" 2>&1
[ "$(tail -1 "$SM/rc1.txt")" = "K-C1 HOLDS" ] || stops "R-C1 does not hold (as built, this snapshot is not the ladder's code)"
quiet $PY "$HERE/judge_128.py" smoke "$D" > "$SM/rc2.txt" 2>&1
[ "$(tail -1 "$SM/rc2.txt")" = "R-C2 HOLDS" ] || stops "R-C2 does not hold (the 128-back smoke did not complete as it should; see $SM/rc2.txt)"
say "R-C1 and R-C2 hold: the eight start"
# stage 3: the eight. A run whose JSON exists without its other outputs would be skipped: stop now, not after a day
for n in $MAIN; do
  [ -e "$OUT/$n.json" ] && { complete "$OUT" "$n" || stops "$n.json exists without all its outputs: delete $OUT/$n.* by hand, then start again"; }
done
for n in $MAIN; do
  s=${n#C128f_}
  probe slot "$ST" ../d1213_law/run_probe.py "$OUT" "$n" "$s" 128 120 "$X" 48,96 1
done
say "the eight are launched"
touch "$D/eight_launched"
wait
for n in $MAIN; do complete "$OUT" "$n" || stops "$n did not finish (see $OUT/$n.log)"; done
say "11.255 done"
