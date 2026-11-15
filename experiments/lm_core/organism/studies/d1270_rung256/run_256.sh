#!/bin/bash
# 11.270: THE 256-BACK RUNG (DESIGN 11.270): six bands against seven on the lever organism, seeds 1301 to 1304.
# Derived from the fresh-seed leg's driver (d1255_fresh128/run_128f.sh) by the smallest set of changes. Eight runs at 256 back,
# K 8, T 2, the 16-filler vocabulary, 128 registers, noise path 0, to 120 per combination with a checkpoint at 96, with the
# trained organism and the certificate:
#   S6_256_s   X6 = X + "write_keys": "none"                                (six bands, 768 bank units)
#   S7_256_s   X7 = X6 + "bank_bells": 7, "bank": 896                       (a seventh band at a third of the sixth's rate)
# X is the ladder's configuration (d1247_rung128/fcxp0ks_r128.json, byte for byte the ladder's). Everything that computes is
# the rung's snapshot's (run-e26a50dc3): organism code, probe, certificate, configuration, smoke wrapper, same_run.py,
# check_write_keys.py. This file is read from a later snapshot (the commit that adds it) and takes run-e26a50dc3 as its
# argument; its own folder (HERE) supplies only judge_256.py, share.py and prereg_256.out (and, beside it, handoff_look.out).
# Stages: 0 start-of-run checks, F-C0 (11.244 done; no other driver alive; an empty machine; no S6_256_*/S7_256_* file outside
#   d1270/runs), R-C1c, R-C0, SH-C1 (SH-C1 is passive; "check" prints the arms and stops here);
#   2 S_old, S_new (as built, 4 back, 6 per combination), S256_6 and S256_7 (256 back, 2 per combination, checkpoint 1, with the
#   certificate), then R-C1 (same_run.py), L-C2 on X and on X7 (check_write_keys.py; it uses a few seconds of dynamics), R-C2 and B-C0 (judge_256.py smoke);
#   3 the eight, under the cap of 8 workers; 4 wait; a run that did not finish is moved aside (to d1270/failed/NAME.first/) and run once more,
#   with a marker NAME.retried (a restart never retries it again); a run still incomplete is listed in d1270/failed_runs.txt; then "11.270 done".
# It stops at the first control that does not hold and prints no accuracy: nothing is read on a part.
# usage: run_256.sh run-e26a50dc3 [check]    ("check" runs stages 0 and 1 only and writes nothing; it runs no organism)
# Launch (from foundation-runs), only after the fresh-seed leg and the K = 32 retest (11.269) and never beside another driver:
#   mkdir -p d1270; nohup bash run-<later commit>/experiments/lm_core/organism/studies/d1270_rung256/run_256.sh run-e26a50dc3 >> d1270/run_256.log 2>&1 & echo $! > d1270/driver.pid
#   and beside it: power_guard.sh <this PID>
# Judge once, after "11.270 done": STUDIES_DIR=<run-e26a50dc3 studies folder> $PY <HERE>/judge_256.py lines /Users/parzival/workspace/foundation-runs/d1270
#   (<HERE> = this file's folder in the later snapshot).
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SNAP=${1:?usage: run_256.sh run-e26a50dc3 [check]}
[ "$SNAP" = run-e26a50dc3 ] || { echo "11.270 runs from the rung's snapshot, run-e26a50dc3"; exit 1; }
CHECK=0; [ "$2" = check ] && CHECK=1
W=/Users/parzival/workspace/foundation-runs
D=$W/d1270; OUT=$D/runs; SM=$D/smoke
ST=$W/$SNAP/experiments/lm_core/organism/studies
OLD=$W/run-4d4a32cce/experiments/lm_core/organism/studies    # the ladder's snapshot; it also ran C64d (d1215/arm.txt)
RUNG=$ST/d1247_rung128      # the rung's folder in the rung's snapshot: configuration, smoke probe
HERE=$(cd "$(dirname "$0")" && pwd)     # this file's folder in the later snapshot: judge_256.py, share.py, prereg_256.out
HL=$(dirname "$HERE")/d1266_handoff/handoff_look.out     # 11.266's printed numbers, which SH-C1 compares
SEEDS="1301 1302 1303 1304"
# note: mine() does not count the numpy-only hole test (hole2d.py); it is passive and light.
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
MAIN=$(for s in $SEEDS; do printf "S6_256_%s S7_256_%s " $s $s; done)
# stage 0: start-of-run checks
[ -d "$ST/d388_vocab" ] && [ -d "$ST/d1213_law" ] && [ -d "$ST/d1215_homeostasis" ] && [ -d "$ST/d1233_keylever" ] \
  && [ -d "$ST/d1244_confirm" ] && [ -d "$OLD/d388_vocab" ] && [ -d "$RUNG" ] && [ -d "$HERE" ] || stops "a snapshot is missing"
for f in "$ST/d1213_law/run_probe.py" "$ST/d1213_law/judge_c6k.py" "$ST/d1215_homeostasis/read_cert.py" \
  "$ST/d1215_homeostasis/judge_c6s.py" "$ST/d1233_keylever/same_run.py" "$ST/d1244_confirm/check_write_keys.py" \
  "$RUNG/run_probe.py" "$RUNG/judge_128.py" "$RUNG/fcxp0ks_r128.json" "$W/d1215/fcxp0ks_r128.json" \
  "$OLD/d1213_law/run_probe.py" "$OLD/d1215_homeostasis/read_cert.py" \
  "$HERE/judge_256.py" "$HERE/share.py" "$HERE/prereg_256.out" "$HL"; do
  [ -s "$f" ] || stops "$f is missing"
done
# F-C0: 11.244 is done, no other driver is alive and no organism worker is running (two drivers are never side by side),
# and no file of this rung exists outside d1270/runs
grep -q "11.244 done" "$W/d1244/run_1244.log" 2>/dev/null || stops "11.244 is not done (F-C0)"
[ $CHECK = 1 ] || [ "$(mine)" -eq 0 ] || stops "organism workers are running ($(mine)): this driver starts on an empty machine (F-C0)"
F=$(find "$W" -maxdepth 6 -path "$W/run-*" -prune -o \( -name 'S6_256_*' -o -name 'S7_256_*' \) -not -path "$OUT/*" -print 2>/dev/null | head -1)
[ -z "$F" ] || stops "$F exists outside d1270/runs (F-C0)"
# a first start finds no run of this rung; a restart (snapshot.txt present) may find finished ones, which are skipped
[ -s "$D/snapshot.txt" ] || [ -z "$(ls "$OUT"/S6_256_* "$OUT"/S7_256_* 2>/dev/null | head -1)" ] \
  || stops "d1270/runs holds S6_256_ or S7_256_ files but d1270 has no snapshot.txt: not this driver's outputs (F-C0)"
# no other driver alive, whether or not it has a worker running at this moment
for o in d1244 d1247 d1255 d1256 d1256_128 d1269; do
  op=$(cat "$W/$o/driver.pid" 2>/dev/null)
  [ -n "$op" ] && kill -0 "$op" 2>/dev/null && ps -p "$op" -o command= | grep -q 'run_[0-9a-z_]*\.sh' \
    && { [ $CHECK = 1 ] && echo "note: the driver of $o (PID $op) is alive" || stops "the driver of $o (PID $op) is alive: two drivers are never side by side (F-C0)"; }
done
# outputs of one snapshot only, and no earlier start still alive (a restart would launch its runs twice)
if [ -s "$D/snapshot.txt" ] && [ "$(cat "$D/snapshot.txt")" != "$SNAP" ]; then
  stops "d1270 holds outputs made from $(cat "$D/snapshot.txt"), not $SNAP: move d1270 aside first"
fi
[ $CHECK = 1 ] || ! pgrep -f "^$PY .*\.py .*$D/" > /dev/null \
  || stops "processes of an earlier start still write into d1270 (PIDs $(pgrep -f "^$PY .*\.py .*$D/" | tr '\n' ' ')): let them end first"
[ $CHECK = 1 ] || mkdir -p "$OUT" "$SM"
# R-C1c: the short runs reach neither the checkpoints nor the certificate; that code is the ladder snapshot's, byte for byte
for f in d1213_law/run_probe.py d1215_homeostasis/read_cert.py; do
  cmp -s "$OLD/$f" "$ST/$f" || { note rc1c.txt "R-C1c FAILS"; stops "$f differs from the ladder's snapshot (R-C1c)"; }
done
note rc1c.txt "R-C1c HOLDS"
# stage 1: R-C0. X6 and X7 are built by a small Python call (X already holds "bank": 768, so X7 is X6 with that key replaced,
# not a string with a second "bank" appended); every configuration is then re-read from its string and compared
cmp -s "$RUNG/fcxp0ks_r128.json" "$W/d1215/fcxp0ks_r128.json" || { note rc0.txt "R-C0 FAILS"; stops "the configuration is not the ladder's (R-C0)"; }
X=$(cat "$RUNG/fcxp0ks_r128.json"); X=${X#\{}; X=${X%\}}
XS=$($PY -c "
import json, sys
x = json.loads('{' + sys.argv[1] + '}')
assert 'write_keys' not in x and 'noise_tag' not in x and 'cycle' not in x and 'bank_bells' not in x, 'the as-built configuration holds write_keys, noise_tag, cycle or bank_bells'
assert x['registers'] == 128 and x['bank'] == 768 and x['answer_bound'] == 2.0 and x['answer_bound_form'] == 'gain'
assert x['read_pool_prior'] == 0.0 and x['in_use_source'] == 'trace' and x['answer_bound_power'] == 2
x6 = dict(x, write_keys='none')
x7 = dict(x6, bank_bells=7, bank=896)
print(json.dumps(x6)[1:-1])
print(json.dumps(x7)[1:-1])
" "$X") || { note rc0.txt "R-C0 FAILS"; stops "bad configurations (R-C0)"; }
X6=$(echo "$XS" | sed -n 1p); X7=$(echo "$XS" | sed -n 2p)
$PY -c "
import json, sys
x, s6, s7 = json.loads('{' + sys.argv[1] + '}'), sys.argv[2], sys.argv[3]
x6, x7 = json.loads('{' + s6 + '}'), json.loads('{' + s7 + '}')
assert x6 == dict(x, write_keys='none'), 'X6 is not X + write_keys none'
assert x7 == dict(x6, bank_bells=7, bank=896), 'X7 is not X6 + bank_bells 7 + bank 896'
assert s6.count('\"bank\":') == 1 and s7.count('\"bank\":') == 1 and s6.count('\"write_keys\":') == 1 and s7.count('\"write_keys\":') == 1 and s7.count('\"bank_bells\":') == 1, 'a key is written twice'
assert x6['bank'] == 768 and x7['bank'] == 896 and x7['bank_bells'] == 7 and 'bank_bells' not in x6
assert set(x7) - set(x) == {'write_keys', 'bank_bells'} and all(x7[k] == x[k] for k in x if k != 'bank')
" "$X" "$X6" "$X7" || { note rc0.txt "R-C0 FAILS"; stops "bad arms (R-C0)"; }
note rc0.txt "R-C0 HOLDS"
# SH-C1 (static): the share reader reproduces 11.266's stored numbers for C64f and C128d
SHOUT=$(quiet $PY "$HERE/share.py" --check "$W" "$HL" 2>&1)
if [ "$(echo "$SHOUT" | tail -1)" != "SH-C1 HOLDS" ]; then note shc1.txt "SH-C1 FAILS"; echo "$SHOUT" | tail -6; stops "the share reader does not reproduce 11.266's numbers (SH-C1)"; fi
note shc1.txt "SH-C1 HOLDS"
if [ $CHECK = 1 ]; then echo "AS BUILT {$X}"; echo "X6 {$X6}"; echo "X7 {$X7}"; echo "RUNS $MAIN"; echo "workers now $(mine)"; echo "R-C1c, R-C0, SH-C1 and F-C0 hold"; exit 0; fi
[ -s "$D/snapshot.txt" ] || echo "$SNAP" > "$D/snapshot.txt"
say "R-C1c, R-C0, SH-C1 and F-C0 hold; 11.270 starts from $SNAP"
say "driver $0"                 # ties the judged run to the reviewed file
# stage 2: the short runs and the smokes, then R-C1, L-C2, R-C2 and B-C0
for n in S_old S_new; do
  [ -e "$SM/$n.json" ] && { [ -s "$SM/$n.json.law.json" ] && [ -s "$SM/$n.json.trace.npz" ] && [ -s "$SM/$n.final.pkl" ] \
    || stops "$SM/$n.json exists without its other outputs: delete $SM/$n.* by hand, then start again"; }
done
for n in S256_6 S256_7; do
  [ -e "$SM/$n.json" ] && { complete "$SM" $n || stops "$SM/$n.json exists without its other outputs: delete $SM/$n.* by hand, then start again"; }
done
probe slot "$OLD" ../d1213_law/run_probe.py "$SM" S_old 105 4 6 "$X" "" 0
probe slot "$ST" ../d1213_law/run_probe.py "$SM" S_new 105 4 6 "$X" "" 0
probe slot "$ST" ../d1247_rung128/run_probe.py "$SM" S256_6 105 256 2 "$X6" 1 1
probe slot "$ST" ../d1247_rung128/run_probe.py "$SM" S256_7 105 256 2 "$X7" 1 1
wait
for n in S_old S_new; do
  [ -s "$SM/$n.json" ] && [ -s "$SM/$n.json.law.json" ] && [ -s "$SM/$n.json.trace.npz" ] && [ -s "$SM/$n.final.pkl" ] \
    || stops "$n did not finish (see $SM/$n.log)"
done
for n in S256_6 S256_7; do complete "$SM" $n || stops "$n did not finish (see $SM/$n.log): R-C2 does not hold"; done
cd "$ST/d388_vocab" || stops "no folder $ST/d388_vocab"
quiet $PY "$ST/d1233_keylever/same_run.py" "$ST" "$SM" S_old "$SM" S_new > "$SM/rc1.txt" 2>&1
[ "$(tail -1 "$SM/rc1.txt")" = "K-C1 HOLDS" ] || stops "R-C1 does not hold (as built, this snapshot is not the ladder's code)"
# L-C2 (it uses a few seconds of dynamics, as its own header says), as run_1244.sh stage 2 invokes it (a restart skips it once it holds)
if [ ! -s "$SM/lc2.txt" ] || [ "$(tail -1 "$SM/lc2.txt")" != "L-C2 HOLDS" ]; then
  slot
  quiet $PY "$ST/d1244_confirm/check_write_keys.py" "$ST" "$RUNG/fcxp0ks_r128.json" > "$SM/lc2.txt" 2>&1
fi
[ "$(tail -1 "$SM/lc2.txt")" = "L-C2 HOLDS" ] || stops "L-C2 does not hold (the lever's switch is not what it was)"
# L-C2 on the seven-band arm's configuration too (X7 as a JSON object; it also uses a few seconds of dynamics)
echo "{$X7}" > "$SM/x7.json"
if [ ! -s "$SM/lc2_7.txt" ] || [ "$(tail -1 "$SM/lc2_7.txt")" != "L-C2 HOLDS" ]; then
  slot
  quiet $PY "$ST/d1244_confirm/check_write_keys.py" "$ST" "$SM/x7.json" > "$SM/lc2_7.txt" 2>&1
fi
[ "$(tail -1 "$SM/lc2_7.txt")" = "L-C2 HOLDS" ] || stops "L-C2 does not hold on the seven-band configuration (see $SM/lc2_7.txt)"
STUDIES_DIR="$ST" quiet $PY "$HERE/judge_256.py" smoke "$D" > "$SM/rc2.txt" 2>&1
[ "$(tail -1 "$SM/rc2.txt")" = "R-C2 and B-C0 HOLD" ] || stops "R-C2 and B-C0 do not hold (the 256-back smokes did not complete as they should, or the seven-band bank is not what it should be; see $SM/rc2.txt)"
say "R-C1, L-C2, R-C2 and B-C0 hold: the eight start"
# stage 3: the eight. A run whose JSON exists without its other outputs would be skipped: stop now, not after a day
for n in $MAIN; do
  [ -e "$OUT/$n.json" ] && { complete "$OUT" "$n" || stops "$n.json exists without all its outputs: delete $OUT/$n.* by hand, then start again"; }
done
for s in $SEEDS; do
  probe slot "$ST" ../d1213_law/run_probe.py "$OUT" "S6_256_$s" "$s" 256 120 "$X6" 96 1
  probe slot "$ST" ../d1213_law/run_probe.py "$OUT" "S7_256_$s" "$s" 256 120 "$X7" 96 1
done
say "the eight are launched"
touch "$D/eight_launched"
wait
# one rerun of a run that did not finish: its partial files are moved aside (never removed), the run is launched again with
# the same inputs, once; a restart never retries a run that has its .retried marker. A run still incomplete is listed.
for n in $MAIN; do
  complete "$OUT" "$n" && continue
  if [ -e "$OUT/$n.retried" ]; then say "$n did not finish and was retried already: not again"; continue; fi
  say "$n did not finish (see $OUT/$n.log): moved to $D/failed/$n.first and run once more"
  mkdir -p "$D/failed/$n.first"
  for f in "$OUT/$n".*; do [ -e "$f" ] && mv "$f" "$D/failed/$n.first/"; done
  touch "$OUT/$n.retried"
  s=${n##*_}
  if [ "${n:0:2}" = S6 ]; then xr="$X6"; else xr="$X7"; fi
  probe slot "$ST" ../d1213_law/run_probe.py "$OUT" "$n" "$s" 256 120 "$xr" 96 1
done
wait
: > "$D/failed_runs.new"
for n in $MAIN; do
  complete "$OUT" "$n" || { echo "$n" >> "$D/failed_runs.new"; say "$n did not finish after one rerun (see $OUT/$n.log)"; }
done
if [ -s "$D/failed_runs.new" ]; then mv "$D/failed_runs.new" "$D/failed_runs.txt"; else rm -f "$D/failed_runs.new" "$D/failed_runs.txt"; fi
say "11.270 done"
