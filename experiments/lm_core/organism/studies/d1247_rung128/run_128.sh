#!/bin/bash
# 11.247 (DRAFT; the entry number is the lead's): THE 128-BACK RUNG of the stage-2 depth law, approved by Michael on
# 2026-11-12 ("128 back now"; DESIGN 11.245). Arm: FCXP0KS as built (d1215/fcxp0ks_r128.json, the ladder's and C64d's
# configuration), the C64d design moved to 128 back. Lever pair: the same plus "write_keys": "none" (11.233), described
# only. Stages, every launch waiting for a free slot under the cap of 8 organism workers (mine(), as 11.244's driver
# counts them: a Gate counts 2; replays and key-step passes count 1):
#   0  start-of-run checks: the snapshots, every file used later, R-C1c (the checkpoint and certificate code is the
#      ladder snapshot's byte for byte: the short runs reach neither), d1247/snapshot.txt, no earlier start still alive.
#   1  R-C0, configurations: the configuration file is the ladder's byte for byte; the as-built configuration holds no
#      write_keys key; the lever configuration is it plus exactly write_keys "none"; registers 128, the soft answer bound.
#   2  three short runs: S_old (the ladder's snapshot run-4d4a32cce, which also ran C64d) and S_new (this snapshot), as
#      built, seed 105, 4 back, 6 per combination; S128, the smoke: as built, seed 105, 128 back, 2 per combination,
#      checkpoint 1, with the trained organism and the certificate, through d1247_rung128/run_probe.py (run_probe.py
#      with one evaluation trial per combination). R-C1: S_old and S_new are the same run bit for bit (same_run.py).
#      R-C2: judge_128.py smoke (S128 completed and recorded 128 back; no accuracy is read).
#   3  the six: C128d_{105,106}_t{0,1,2}, 128 back to 120 per combination, checkpoints 48 and 96, each with the trained
#      organism and the certificate.
#   4  the lever pair: C128L_{105,106}_t0, the same budget and checkpoints, launched right after the six under the same
#      cap of 8 (LATE_CAP 8; DESIGN 11.247 replaces 11.245's arrangement). Then the line "the eight are launched" and
#      the file d1247/eight_launched.
#   5  wait for every run; every output present; "11.247 done".
# The driver stops at the first control that does not hold, and for a set-up fault (a missing file, a crash, outputs of
# another snapshot, an earlier start still alive), each with its own "stops" line. It prints no accuracy: nothing is
# read on a part. Outputs that exist are not run again (a run by its JSON); a JSON without its other outputs stops it.
# usage: run_128.sh run-<commit> [check]   (the snapshot's folder name under foundation-runs; "check" runs stages 0
#        and 1 only, prints the configurations and the worker count, and writes nothing)
# Launch (from foundation-runs), after the bridge has ended and BEFORE 11.244's driver, which starts only on the line
# "the eight are launched" (or the file d1247/eight_launched). If 11.244's driver were already running, the two drivers
# would poll the same cap of 8 and could reach nine together: never start them side by side.
#   mkdir -p d1247; nohup bash run-<commit>/experiments/lm_core/organism/studies/d1247_rung128/run_128.sh run-<commit> > d1247/run_128.log 2>&1 &
#   and beside it: power_guard.sh <this PID>
# Judge once, after "11.247 done":  /Users/parzival/.pyenv/versions/3.11.2/bin/python3 <studies>/d1247_rung128/judge_128.py lines d1247 > d1247/judge_lines.txt
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SNAP=${1:?usage: run_128.sh run-<commit> [check]}
CHECK=0; [ "$2" = check ] && CHECK=1
LATE=${LATE_CAP:-8}
case "$LATE" in 7|8) ;; *) echo "LATE_CAP must be 7 or 8"; exit 1;; esac
W=/Users/parzival/workspace/foundation-runs
D=$W/d1247; OUT=$D/runs; SM=$D/smoke
ST=$W/$SNAP/experiments/lm_core/organism/studies
OLD=$W/run-4d4a32cce/experiments/lm_core/organism/studies    # the ladder's snapshot; it also ran C64d (d1215/arm.txt)
HERE=$ST/d1247_rung128
SEEDS="105 106"
mine() { echo $(( $(pgrep -f "^$PY (-u )?([^ ]*/)?(probe_trace|probe_trace2|run_probe|curriculum_world)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|history_world_long|history_world_long64|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) + $(pgrep -f "^$PY -u ([^ ]*/)?(replay|key_step)\.py" | wc -l) )); }
slot() { until [ "$(mine)" -lt 8 ]; do sleep 20; done; }              # the rung's first launches
slot_late() { until [ "$(mine)" -lt "$LATE" ]; do sleep 20; done; }   # its later launches (DESIGN 11.245)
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
MAIN=$(for t in 0 1 2; do for s in $SEEDS; do printf "C128d_%s_t%s " $s $t; done; done)
LEVER=$(for s in $SEEDS; do printf "C128L_%s_t0 " $s; done)
# stage 0: start-of-run checks
[ -d "$ST/d388_vocab" ] && [ -d "$ST/d1213_law" ] && [ -d "$ST/d1215_homeostasis" ] && [ -d "$ST/d1233_keylever" ] \
  && [ -d "$ST/d1225_replay" ] && [ -d "$OLD/d388_vocab" ] && [ -d "$HERE" ] || stops "a snapshot is missing"
for f in "$ST/d1213_law/run_probe.py" "$ST/d1213_law/judge_c6k.py" "$ST/d1215_homeostasis/read_cert.py" \
  "$ST/d1215_homeostasis/judge_c6s.py" "$ST/d1233_keylever/same_run.py" "$ST/d1225_replay/replay.py" \
  "$HERE/run_probe.py" "$HERE/judge_128.py" "$HERE/fcxp0ks_r128.json" "$W/d1215/fcxp0ks_r128.json" \
  "$OLD/d1213_law/run_probe.py" "$OLD/d1215_homeostasis/read_cert.py"; do
  [ -s "$f" ] || stops "$f is missing"
done
for s in $SEEDS; do for t in 0 1 2; do for e in .json .json.law.json .json.trace.npz .json.cert.json; do
  [ -s "$W/d1215/runs64_ks/C64d_${s}_t$t$e" ] || stops "C64d_${s}_t$t$e (the 64-back cell the judge pairs with) is missing"
done; done; done
# outputs of one snapshot only, and no earlier start still alive (a restart would launch its runs twice)
if [ -s "$D/snapshot.txt" ] && [ "$(cat "$D/snapshot.txt")" != "$SNAP" ]; then
  stops "d1247 holds outputs made from $(cat "$D/snapshot.txt"), not $SNAP: move d1247 aside first"
fi
[ $CHECK = 1 ] || ! pgrep -f "^$PY .*\.py .*$D/" > /dev/null \
  || stops "processes of an earlier start still write into d1247 (PIDs $(pgrep -f "^$PY .*\.py .*$D/" | tr '\n' ' ')): let them end first"
[ $CHECK = 1 ] || mkdir -p "$OUT" "$SM"
# R-C1c: the short runs reach neither the checkpoints nor the certificate; that code is the ladder snapshot's, byte for byte
for f in d1213_law/run_probe.py d1215_homeostasis/read_cert.py; do
  cmp -s "$OLD/$f" "$ST/$f" || { note rc1c.txt "R-C1c FAILS"; stops "$f differs from the ladder's snapshot (R-C1c)"; }
done
note rc1c.txt "R-C1c HOLDS"
# stage 1: R-C0
cmp -s "$HERE/fcxp0ks_r128.json" "$W/d1215/fcxp0ks_r128.json" || { note rc0.txt "R-C0 FAILS"; stops "the configuration is not the ladder's (R-C0)"; }
X=$(cat "$HERE/fcxp0ks_r128.json"); X=${X#\{}; X=${X%\}}
XL="$X, \"write_keys\": \"none\""
$PY -c "
import json, sys
x, xl = json.loads('{' + sys.argv[1] + '}'), json.loads('{' + sys.argv[2] + '}')
assert 'write_keys' not in x and 'noise_tag' not in x and 'cycle' not in x, 'the as-built configuration holds write_keys, noise_tag or cycle'
assert xl == dict(x, write_keys='none'), 'the lever configuration is not as built + write_keys none'
assert x['registers'] == 128 and x['bank'] == 768 and x['answer_bound'] == 2.0 and x['answer_bound_form'] == 'gain'
assert x['read_pool_prior'] == 0.0 and x['in_use_source'] == 'trace' and x['answer_bound_power'] == 2
" "$X" "$XL" || { note rc0.txt "R-C0 FAILS"; stops "bad configurations (R-C0)"; }
note rc0.txt "R-C0 HOLDS"
if [ $CHECK = 1 ]; then echo "AS BUILT {$X}"; echo "LEVER {$XL}"; echo "workers now $(mine)"; echo "R-C1c and R-C0 hold"; exit 0; fi
[ -s "$D/snapshot.txt" ] || echo "$SNAP" > "$D/snapshot.txt"
say "R-C1c and R-C0 hold; 11.247 starts from $SNAP"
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
say "R-C1 and R-C2 hold: the six start"
# stage 3: the six. A run whose JSON exists without its other outputs would be skipped: stop now, not after a day
for n in $MAIN $LEVER; do
  [ -e "$OUT/$n.json" ] && { complete "$OUT" "$n" || stops "$n.json exists without all its outputs: delete $OUT/$n.* by hand, then start again"; }
done
for n in $MAIN; do
  s=${n#C128d_}; s=${s%_t*}; t=${n##*_t}
  x="$X"; [ "$t" -gt 0 ] && x="$X, \"noise_tag\": $t"
  probe slot "$ST" ../d1213_law/run_probe.py "$OUT" "$n" "$s" 128 120 "$x" 48,96 1
done
# stage 4: the lever pair, later launches
for n in $LEVER; do
  s=${n#C128L_}; s=${s%_t0}
  probe slot_late "$ST" ../d1213_law/run_probe.py "$OUT" "$n" "$s" 128 120 "$XL" 48,96 1
done
say "the lever pair is launched"
say "the eight are launched"
touch "$D/eight_launched"
wait
for n in $MAIN $LEVER; do complete "$OUT" "$n" || stops "$n did not finish (see $OUT/$n.log)"; done
say "11.247 done"
