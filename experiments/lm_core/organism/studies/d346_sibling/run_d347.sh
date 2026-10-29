#!/bin/bash
# d347 (DESIGN 11.127): FS4R, the arm d346b's preregistered rule chose (results_d346b/chosen.json), on FRESH seeds
# 431-438. (1) The K-context world at K = 32 (128 registers, bank 768, 512 per combination). (2) K = 8 (64 registers,
# bank 384, 384 per combination). (3) Stage 2's own world exactly as d330 (192 per combination). (4) The Gate's life and
# controls with the context on (ctxH) and off (ctx0). (5) The judges: S32 (judge_s32.py), S8 (d335's judge_s1.py),
# C1-C5 (d320's judge.py), C6 (judge_c6s.py: d330's audit with FS4R's physical forms). Cap in $CAPF (default 4).
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
KW=../d326_context_scale/context_world_k.py
W=../d318_context/context_world.py
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d347}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-4}"; }
busy() { jobs -rp | wc -l | tr -d ' '; }
SEEDS="431 432 433 434 435 436 437 438"
EXTRA=$($PY -c "import json; c = json.load(open('results_d346b/chosen.json')); print(json.dumps(c['extra'])[1:-1] if c.get('chosen') else '')")
if [ -z "$EXTRA" ]; then echo "no arm qualified in d346b: d347 does not run"; exit 1; fi
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
PHYS="$BASE, $EXTRA"
mkdir -p results347/kworld results347/world results347/gate
echo "$(date '+%F %T') d347 starting: {$PHYS}"
for s in $SEEDS; do
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  $PY $KW $s 32 results347/kworld/ctxH_K32_$s.json 512 "{$PHYS, \"registers\": 128, \"bank\": 768}" > results347/kworld/ctxH_K32_$s.log 2>&1 &
  echo "$(date '+%F %T') started K32 $s"; sleep 2
done
for s in $SEEDS; do
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  $PY $KW $s 8 results347/kworld/ctxH_K8_$s.json 384 "{$PHYS, \"registers\": 64, \"bank\": 384}" > results347/kworld/ctxH_K8_$s.log 2>&1 &
  echo "$(date '+%F %T') started K8 $s"; sleep 2
done
for s in $SEEDS; do
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  $PY $W $s 5.0 results347/world/ctxH_$s.json -0.3 192 0.0 "{$PHYS}" > results347/world/ctxH_$s.log 2>&1 &
  echo "$(date '+%F %T') started W $s"; sleep 2
done
wait
echo "$(date '+%F %T') worlds done"
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CJ="{\"ctx0\": {$CORE}, \"ctxH\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $PHYS}}"
echo "$CJ" > results347/gate.config.json
$PY ../../run_experiments.py --config-json "$CJ" --configs ctx0,ctxH --parts life,controls --seeds $(echo $SEEDS | tr ' ' ',') --workers "$(cap)" --out results347/gate
for c in ctx0 ctxH; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds $(echo $SEEDS | tr ' ' ',') --out results347/gate; done
echo "== judge S32 (DESIGN 11.127)"
$PY judge_s32.py results347/kworld ctxH $(echo $SEEDS | tr ' ' ',')
echo "== judge S8 (d336's S1)"
$PY ../d335_home/judge_s1.py results347/kworld ctxH $(echo $SEEDS | tr ' ' ',')
echo "== judge C1-C5 (DESIGN 11.99's claims)"
$PY ../d320_eligibility/judge.py results347/world ctxH results347/gate ctxH $(echo $SEEDS | tr ' ' ',')
echo "== judge C6 (the physical audit with FS4R's forms)"
$PY judge_c6s.py results347/world ctxH results347/gate ctxH $(echo $SEEDS | tr ' ' ',')
echo "$(date '+%F %T') d347 finished"
