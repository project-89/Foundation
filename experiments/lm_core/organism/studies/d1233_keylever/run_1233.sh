#!/bin/bash
# 11.233: THE KEY-WRITE LEVER (the learning write leaves a home's couplings with the senses alone: write_keys "none").
# Stages, each waiting for a free slot under the cap of 8 organism workers (replays count):
#   0  K-C2, static: one write under "none" leaves the key rows untouched and writes the rest as built.
#   1  three short runs (seed 105, 4 back, 6 per combination): the ladder's snapshot as built, this snapshot as built,
#      this snapshot with the lever. K-C1: the first two are the same run bit for bit. K-C1b: the third is not.
#   2  the launch guard: the lever at 16 back to 48 per combination on seeds 105 and 106 (judge_1233.py guard).
#   3  the batch: the lever at 32 back to 512 per combination, seeds 105 and 106, noise paths 3, 4, 5; and the arm as
#      built on a new path 4 (HZ32_{105,106}_t4), from this same snapshot.
#   4  passive: key_wear.py on the eight trained organisms, one after another, niced.
#   5  K-C3: key_step.py's 16-per-combination pass on each lever organism; replay.py plain and compare on two.
# The driver stops at the first control or guard that does not hold. It prints no accuracy: nothing is read on a part.
# usage: run_1233.sh run-<commit>     (the snapshot's folder name under foundation-runs)
# Launch: nohup bash run_1233.sh run-<commit> > d1233/run_1233.log 2>&1 &   and beside it: power_guard.sh <this PID>
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SNAP=${1:?usage: run_1233.sh run-<commit>}
W=/Users/parzival/workspace/foundation-runs
D=$W/d1233; OUT=$D/runs; SM=$D/smoke; K=$D/ks; PW=$D/wear
ST=$W/$SNAP/experiments/lm_core/organism/studies
OLD=$W/run-4d4a32cce/experiments/lm_core/organism/studies
HERE=$ST/d1233_keylever
RP=$ST/d1225_replay
mine() { echo $(( $(pgrep -f "^$PY (-u )?([^ ]*/)?(probe_trace|probe_trace2|run_probe|curriculum_world)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|history_world_long|history_world_long64|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) + $(pgrep -f "^$PY -u ([^ ]*/)?(replay|key_step)\.py" | wc -l) )); }
slot() { until [ "$(mine)" -lt 8 ]; do sleep 20; done; }
say() { echo "$(date '+%F %T') $*"; }
quiet() { OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 nice -n 10 "$@"; }   # passive work: niced, one thread
probe() {   # STUDIES OUTDIR NAME SEED DEPTH PER_COMBO CONFIG CHECKPOINTS CERT: one run_probe.py run in the background
  local st=$1 o=$2 n=$3 s=$4 d=$5 p=$6 x=$7 ck=$8 cert=$9
  [ -e "$o/$n.json" ] && { say "$n exists: skipped"; return; }
  slot; say "$n"
  ( cd "$st/d388_vocab" || exit 1
    export PROBE_FINAL_PKL=$o/$n.final.pkl
    [ "$cert" = 1 ] && export PROBE_CERT=1
    if [ -n "$ck" ]; then $PY ../d1213_law/run_probe.py $s 8 $d "$o/$n.json" $p "{$x}" "$ck" > "$o/$n.log" 2>&1
    else $PY ../d1213_law/run_probe.py $s 8 $d "$o/$n.json" $p "{$x}" > "$o/$n.log" 2>&1; fi
    say "$n done rc $?" ) &
  sleep 30
}
mkdir -p "$OUT" "$SM" "$K" "$PW"
[ -d "$ST/d388_vocab" ] && [ -d "$OLD/d388_vocab" ] && [ -d "$HERE" ] || { say "a snapshot is missing: stops"; exit 1; }
cmp -s "$HERE/fcxp0ks_r128.json" "$W/d1215/fcxp0ks_r128.json" || { say "the configuration is not the ladder's: stops"; exit 1; }
X=$(cat "$HERE/fcxp0ks_r128.json"); X=${X#\{}; X=${X%\}}
XL="$X, \"write_keys\": \"none\""
if [ "$2" = check ]; then echo "AS BUILT {$X}"; echo "LEVER {$XL}"; echo "workers now $(mine)"; exit 0; fi
say "11.233 starts from $SNAP"
# stage 0: K-C2
if [ ! -s "$SM/kc2.txt" ] || [ "$(tail -1 "$SM/kc2.txt")" != "K-C2 HOLDS" ]; then
  ( cd "$ST/d388_vocab" && quiet $PY "$HERE/check_write_keys.py" "$ST" "$HERE/fcxp0ks_r128.json" > "$SM/kc2.txt" 2>&1 )
fi
[ "$(tail -1 "$SM/kc2.txt")" = "K-C2 HOLDS" ] || { say "K-C2 does not hold: stops"; exit 1; }
say "K-C2 holds"
# stage 1: K-C1 and K-C1b
probe "$OLD" "$SM" S_old 105 4 6 "$X" "" 0
probe "$ST" "$SM" S_new 105 4 6 "$X" "" 0
probe "$ST" "$SM" S_lever 105 4 6 "$XL" "" 0
wait
for n in S_old S_new S_lever; do [ -s "$SM/$n.json" ] && [ -s "$SM/$n.final.pkl" ] || { say "$n did not finish: stops"; exit 1; }; done
( cd "$ST/d388_vocab" && quiet $PY "$HERE/same_run.py" "$ST" "$SM" S_old "$SM" S_new > "$SM/kc1.txt" 2>&1 )
[ "$(tail -1 "$SM/kc1.txt")" = "K-C1 HOLDS" ] || { say "K-C1 does not hold (the default is not the ladder's code): stops"; exit 1; }
( cd "$ST/d388_vocab" && quiet $PY "$HERE/same_run.py" "$ST" "$SM" S_new "$SM" S_lever > "$SM/kc1b.txt" 2>&1 )
[ "$(tail -1 "$SM/kc1b.txt")" = "K-C1 FAILS" ] && grep -q "organism C: DIFFERENT" "$SM/kc1b.txt" || { say "K-C1b does not hold (the lever changed nothing): stops"; exit 1; }
say "K-C1 and K-C1b hold"
# stage 2: the launch guard
for s in 105 106; do probe "$ST" "$OUT" KG16_${s}_t0 $s 16 48 "$XL" 24 0; done
wait
quiet $PY "$HERE/judge_1233.py" guard "$D" > "$D/guard.txt" 2>&1
if [ $? -ne 0 ]; then say "the launch guard does not hold: the batch is not launched"; exit 1; fi
say "the launch guard holds: the batch starts"
# stage 3: the batch
for t in 3 4 5; do for s in 105 106; do
  probe "$ST" "$OUT" KL32_${s}_t$t $s 32 512 "$XL, \"noise_tag\": $t" 24,48,96,160,256,384 1
  [ $t = 4 ] && probe "$ST" "$OUT" HZ32_${s}_t4 $s 32 512 "$X, \"noise_tag\": 4" 24,48,96,160,256,384 1
done; done
wait
BATCH="KL32_105_t3 KL32_105_t4 KL32_105_t5 KL32_106_t3 KL32_106_t4 KL32_106_t5 HZ32_105_t4 HZ32_106_t4"
for n in $BATCH; do
  [ -s "$OUT/$n.json" ] && [ -s "$OUT/$n.final.pkl" ] && [ -s "$OUT/$n.json.cert.json" ] || { say "$n did not finish: stops"; exit 1; }
done
say "the batch is done; the passive wear tables start"
# stage 4: passive wear tables, one after another
for n in $BATCH; do
  ( cd "$ST/d388_vocab" && quiet $PY "$RP/key_wear.py" "$OUT" $n "$ST" "$PW/W_$n.json" > "$PW/W_$n.log" 2>&1 )
  say "wear table $n rc $?"
done
# stage 5: K-C3
cd "$ST/d388_vocab" || exit 1
for n in KL32_105_t3 KL32_106_t3; do
  slot
  ( $PY -u "$RP/replay.py" plain "$OUT" $n "$ST" "$K/$n" 16 > "$K/$n.plain.log" 2>&1; say "$n plain done rc $?" ) &
  sleep 20
done
for n in KL32_105_t3 KL32_105_t4 KL32_105_t5 KL32_106_t3 KL32_106_t4 KL32_106_t5; do
  slot
  ( $PY -u "$RP/key_step.py" "$OUT" $n "$ST" "$K/$n" 16 > "$K/$n.keystep.log" 2>&1; say "$n key step done rc $?" ) &
  sleep 20
done
wait
for n in KL32_105_t3 KL32_106_t3; do
  $PY -u "$RP/replay.py" compare "$K/$n" > "$K/$n.compare.log" 2>&1
  say "$n compare rc $?"
done
say "11.233 done"
