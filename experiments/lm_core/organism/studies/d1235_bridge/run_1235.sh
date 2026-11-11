#!/bin/bash
# 11.235: THE BRIDGE. The stage-2 arm FCXP0KS on cycle "exact" (FCXP0KSE = FCXP0KS + "cycle": "exact"), against itself
# as built. Stages, each waiting for a free slot under the cap of 8 organism workers:
#   0  B-C2, static: what cycle "exact" sets on this arm (check_cycle.py).
#   1  seven short runs. S_old (the ladder's snapshot, as built), S_new (this snapshot, as built), S_exact (this
#      snapshot, exact): seed 105, 4 back, 6 per combination. C_new, C_exact: the same two with the certificate.
#      KS_new, KS_exact: the K-context world at K = 8, 8 per combination, with the traced probe and race_k32.py.
#      B-C1: S_old and S_new are the same run bit for bit. B-C1b: S_exact is not S_new. B-C3: judge_1235.py smoke.
#   2  the batch: the Gate (seeds 101-104, 2 workers), six runs at 32 back to 256 per combination (seeds 105 and 106,
#      noise paths 0, 1, 2), and the K = 32 world with the traced probe on 1401-1404 as slots free.
# The driver stops at the first control that does not hold. It prints no accuracy: nothing is read on a part.
# usage: run_1235.sh run-<commit> [check]     (the snapshot's folder name under foundation-runs)
# Launch: nohup bash run_1235.sh run-<commit> > d1235/run_1235.log 2>&1 &   and beside it: power_guard.sh <this PID>
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SNAP=${1:?usage: run_1235.sh run-<commit>}
W=/Users/parzival/workspace/foundation-runs
D=$W/d1235; OUT=$D/runs; SM=$D/smoke; KO=$D/runs_k32
ST=$W/$SNAP/experiments/lm_core/organism/studies
OLD=$W/run-4d4a32cce/experiments/lm_core/organism/studies
HERE=$ST/d1235_bridge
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
kworld() {   # OUTDIR NAME SEED K PER_COMBO CONFIG: the K-context world with the traced probe, then its measures
  local o=$1 n=$2 s=$3 k=$4 p=$5 x=$6
  [ -e "$o/$n.json" ] && { say "$n exists: skipped"; return; }
  slot; say "$n"
  ( cd "$ST/d385_fcx_claims" || exit 1
    PROBE_FINAL_PKL=$o/$n.final.pkl $PY ../d1215_k32/run_probe.py $s $k "$o/$n.json" $p "{$x}" > "$o/$n.log" 2>&1
    rc=$?
    $PY ../d1215_k32/race_k32.py "$o/$n.json" >> "$o/$n.log" 2>&1
    say "$n done rc $rc, its measures rc $?" ) &
  sleep 30
}
gate_cj() {   # NAME EXTRA_KEYS: the Gate's config, built as run_1215s.sh built FCXP0KS's (the snapshot's own files)
  local EXTRA BASE CORE
  EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('../d385_fcx_claims/decision_d385.json'))['extra'])[1:-1])")
  BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
  CORE=$(grep "^CORE=" ../d381_xpsr_claims/run_d381.sh | sed "s/^CORE='//; s/'$//")
  echo "{\"$1\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $BASE, $EXTRA, \"read_pool_prior\": 0.0, \"adapt_clock\": 0.3333333333333333, \"count_births\": true, \"in_use_source\": \"trace\", $2}}"
}
gate() {   # the Gate on FCXP0KSE (life and controls, seeds 101-104; counted as 2 workers), then its scores
  [ -s "$D/gate_e_score.txt" ] && { say "the Gate exists: skipped"; return; }
  until [ "$(mine)" -lt 7 ]; do sleep 20; done; say "the Gate (FCXP0KSE; 101-104; 2 workers)"
  ( cd "$ST/d385_fcx_claims" || exit 1
    $PY ../../run_experiments.py --config-json "$CJE" --configs FCXP0KSE --parts life,controls --seeds 101,102,103,104 --workers 2 --out "$D/gate_e" > "$D/gate_e.log" 2>&1
    rc=$?
    for s in 101 102 103 104; do echo "== FCXP0KSE $s"; $PY ../../run_experiments.py --config-json "$CJE" --score --configs FCXP0KSE --seeds $s --out "$D/gate_e"; done > "$D/gate_e_score.txt" 2>&1
    say "the Gate done rc $rc" ) &
  sleep 30
}
mkdir -p "$OUT" "$SM" "$KO"
[ -d "$ST/d388_vocab" ] && [ -d "$ST/d385_fcx_claims" ] && [ -d "$OLD/d388_vocab" ] && [ -d "$HERE" ] || { say "a snapshot is missing: stops"; exit 1; }
cmp -s "$HERE/fcxp0ks_r128.json" "$W/d1215/fcxp0ks_r128.json" || { say "the configuration is not the ladder's: stops"; exit 1; }
X=$(cat "$HERE/fcxp0ks_r128.json"); X=${X#\{}; X=${X%\}}
XE="$X, \"cycle\": \"exact\""
cd "$ST/d388_vocab" || exit 1
CJK=$(gate_cj FCXP0KS '"answer_bound": 2.0, "answer_bound_form": "gain", "answer_bound_power": 2')
CJE=$(gate_cj FCXP0KSE '"answer_bound": 2.0, "answer_bound_form": "gain", "answer_bound_power": 2, "cycle": "exact"')
$PY -c "
import json, sys
x, xe = json.loads('{' + sys.argv[1] + '}'), json.loads('{' + sys.argv[2] + '}')
k, e = json.loads(sys.argv[3])['FCXP0KS'], json.loads(sys.argv[4])['FCXP0KSE']
assert 'cycle' not in x and 'cycle' not in k, 'the arm as built holds a cycle key'
assert xe == dict(x, cycle='exact') and e == dict(k, cycle='exact'), 'FCXP0KSE is not FCXP0KS + cycle exact'
assert k['answer_bound'] == 2.0 and k['answer_bound_form'] == 'gain' and k['read_pool_prior'] == 0.0 and k['in_use_source'] == 'trace'
" "$X" "$XE" "$CJK" "$CJE" || { say "bad configurations: stops"; exit 1; }
if [ "$2" = check ]; then echo "AS BUILT {$X}"; echo "EXACT {$XE}"; echo "GATE $CJE"; echo "workers now $(mine)"; exit 0; fi
say "11.235 starts from $SNAP"
# stage 0: B-C2
if [ ! -s "$SM/bc2.txt" ] || [ "$(tail -1 "$SM/bc2.txt")" != "B-C2 HOLDS" ]; then
  quiet $PY "$HERE/check_cycle.py" "$ST" "$HERE/fcxp0ks_r128.json" > "$SM/bc2.txt" 2>&1
fi
[ "$(tail -1 "$SM/bc2.txt")" = "B-C2 HOLDS" ] || { say "B-C2 does not hold: stops"; exit 1; }
say "B-C2 holds"
# stage 1: the seven short runs, then B-C1, B-C1b, B-C3
probe "$OLD" "$SM" S_old 105 4 6 "$X" "" 0
probe "$ST" "$SM" S_new 105 4 6 "$X" "" 0
probe "$ST" "$SM" S_exact 105 4 6 "$XE" "" 0
probe "$ST" "$SM" C_new 105 4 6 "$X" "" 1
probe "$ST" "$SM" C_exact 105 4 6 "$XE" "" 1
kworld "$SM" KS_new 105 8 8 "$X"
kworld "$SM" KS_exact 105 8 8 "$XE"
wait
for n in S_old S_new S_exact KS_new KS_exact; do [ -s "$SM/$n.json" ] && [ -s "$SM/$n.final.pkl" ] || { say "$n did not finish: stops"; exit 1; }; done
quiet $PY "$ST/d1233_keylever/same_run.py" "$ST" "$SM" S_old "$SM" S_new > "$SM/bc1.txt" 2>&1
[ "$(tail -1 "$SM/bc1.txt")" = "K-C1 HOLDS" ] || { say "B-C1 does not hold (as built, this snapshot is not the ladder's code): stops"; exit 1; }
quiet $PY "$ST/d1233_keylever/same_run.py" "$ST" "$SM" S_new "$SM" S_exact > "$SM/bc1b.txt" 2>&1
[ "$(tail -1 "$SM/bc1b.txt")" = "K-C1 FAILS" ] && grep -q "organism C: DIFFERENT" "$SM/bc1b.txt" || { say "B-C1b does not hold (the cycle changed nothing): stops"; exit 1; }
quiet $PY "$HERE/judge_1235.py" smoke "$D" > "$SM/bc3.txt" 2>&1
[ $? -eq 0 ] || { say "B-C3 does not hold (the probes or the audit do not carry over to the exact cycle): stops"; exit 1; }
say "B-C1, B-C1b and B-C3 hold: the batch starts"
# stage 2: the batch
gate
for t in 0 1 2; do for s in 105 106; do
  x="$XE"; [ $t -gt 0 ] && x="$XE, \"noise_tag\": $t"
  probe "$ST" "$OUT" BE32_${s}_t$t $s 32 256 "$x" 24,48,96,160 1
done; done
for s in 1401 1402 1403 1404; do kworld "$KO" BE_K32_$s $s 32 512 "$XE"; done
wait
for t in 0 1 2; do for s in 105 106; do n=BE32_${s}_t$t
  [ -s "$OUT/$n.json" ] && [ -s "$OUT/$n.final.pkl" ] && [ -s "$OUT/$n.json.cert.json" ] || { say "$n did not finish: stops"; exit 1; }
done; done
for s in 1401 1402 1403 1404; do n=BE_K32_$s
  [ -s "$KO/$n.json" ] && [ -s "$KO/$n.json.pg.json" ] && [ -s "$KO/$n.json.probe.json" ] || { say "$n did not finish: stops"; exit 1; }
done
[ "$(ls "$D/gate_e" 2>/dev/null | grep -c "FCXP0KSE_R64_W64_life_10[1-4].json")" -eq 4 ] && [ -s "$D/gate_e_score.txt" ] || { say "the Gate did not finish: stops"; exit 1; }
say "11.235 done"
