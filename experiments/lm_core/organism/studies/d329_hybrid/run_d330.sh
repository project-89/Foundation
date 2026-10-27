#!/bin/bash
# d330 (DESIGN 11.109): the hybrid on FRESH seeds 377-384, the arm d329's preregistered rule chose (chosen.json; if
# none qualified this script stops). (1) The context world exactly as d325 (192 per combination; frozen evaluation;
# SHUFFLED and FROZEN nulls), 8 processes. (2) The Gate's life and controls with the context on (ctxH) and off (ctx0).
# (3) The judges: C1-C5 (d320's judge.py, 11.99's claims unchanged) and C6 (judge_c6h.py, the physical audit).
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
W=../d318_context/context_world.py
SEEDS="377 378 379 380 381 382 383 384"
EXTRA=$($PY -c "import json; c = json.load(open('chosen.json')); print(json.dumps(c['extra'])[1:-1] if c.get('chosen') else '')")
if [ -z "$EXTRA" ]; then echo "no arm qualified in d329: d330 does not run"; exit 1; fi
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
PHYS="$BASE, $EXTRA"
mkdir -p results330/world results330/gate
echo "$(date '+%F %T') d330 starting: {$PHYS}"
for s in $SEEDS; do $PY $W $s 5.0 results330/world/ctxH_$s.json -0.3 192 0.0 "{$PHYS}" > results330/world/ctxH_$s.log 2>&1 & done
wait
echo "$(date '+%F %T') context world done"
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CJ="{\"ctx0\": {$CORE}, \"ctxH\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $PHYS}}"
echo "$CJ" > results330/gate.config.json
$PY ../../run_experiments.py --config-json "$CJ" --configs ctx0,ctxH --parts life,controls --seeds $(echo $SEEDS | tr ' ' ',') --workers 8 --out results330/gate
for c in ctx0 ctxH; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds $(echo $SEEDS | tr ' ' ',') --out results330/gate; done
echo "== judge C1-C5 (DESIGN 11.99's claims)"
$PY ../d320_eligibility/judge.py results330/world ctxH results330/gate ctxH $(echo $SEEDS | tr ' ' ',')
echo "== judge C6 (the physical audit, 11.109's forms)"
$PY judge_c6h.py results330/world ctxH results330/gate ctxH $(echo $SEEDS | tr ' ' ',')
echo "$(date '+%F %T') d330 finished"
