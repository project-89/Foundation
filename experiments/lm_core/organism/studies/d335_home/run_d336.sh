#!/bin/bash
# d336 (DESIGN 11.114): the arm d335's preregistered rule chose (chosen.json; if none qualified this script stops), on
# FRESH seeds 385-392. (1) The K-context world, K = 8, 384 per combination. (2) Stage 2's own world exactly as d330
# (192 per combination). (3) The Gate's life and controls with the context on (ctxH) and off (ctx0). (4) The judges:
# S1 (judge_s1.py), C1-C5 (d320's judge.py), C6 (d329's judge_c6h.py). Worker cap as run_d335.sh.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
KW=../d326_context_scale/context_world_k.py
W=../d318_context/context_world.py
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d335}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-6}"; }
busy() { pgrep -f 'context_world' | wc -l | tr -d ' '; }
SEEDS="385 386 387 388 389 390 391 392"
EXTRA=$($PY -c "import json; c = json.load(open('chosen.json')); print(json.dumps(c['extra'])[1:-1] if c.get('chosen') else '')")
if [ -z "$EXTRA" ]; then echo "no arm qualified in d335: d336 does not run"; exit 1; fi
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
PHYS="$BASE, $EXTRA"
mkdir -p results336/kworld results336/world results336/gate
echo "$(date '+%F %T') d336 starting: {$PHYS}"
for s in $SEEDS; do
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  $PY $KW $s 8 results336/kworld/ctxH_K8_$s.json 384 "{$PHYS}" > results336/kworld/ctxH_K8_$s.log 2>&1 &
  sleep 2
done
for s in $SEEDS; do
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  $PY $W $s 5.0 results336/world/ctxH_$s.json -0.3 192 0.0 "{$PHYS}" > results336/world/ctxH_$s.log 2>&1 &
  sleep 2
done
wait
echo "$(date '+%F %T') worlds done"
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CJ="{\"ctx0\": {$CORE}, \"ctxH\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $PHYS}}"
echo "$CJ" > results336/gate.config.json
while [ "$(busy)" -gt 0 ]; do sleep 10; done
$PY ../../run_experiments.py --config-json "$CJ" --configs ctx0,ctxH --parts life,controls --seeds $(echo $SEEDS | tr ' ' ',') --workers "$(cap)" --out results336/gate
for c in ctx0 ctxH; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds $(echo $SEEDS | tr ' ' ',') --out results336/gate; done
echo "== judge S1 (DESIGN 11.114)"
$PY judge_s1.py results336/kworld ctxH $(echo $SEEDS | tr ' ' ',')
echo "== judge C1-C5 (DESIGN 11.99's claims)"
$PY ../d320_eligibility/judge.py results336/world ctxH results336/gate ctxH $(echo $SEEDS | tr ' ' ',')
echo "== judge C6 (the physical audit, 11.109's forms)"
$PY ../d329_hybrid/judge_c6h.py results336/world ctxH results336/gate ctxH $(echo $SEEDS | tr ' ' ',')
echo "$(date '+%F %T') d336 finished"
