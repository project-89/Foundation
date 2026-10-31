#!/bin/bash
# Development check (no claim): the Gate's life, seed 106, X1 + write_gate "successor_distinct" (no self-succession),
# from the working tree; d379's X2 ("successor") lost R5's revision on this seed (new rule 0.50).
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
W=/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/studies/d379_write_gate
cd $W
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('../d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CTX='"context_weight": 5.0, "context_split_bar": -0.3, "context_consistency": 0.0'
CJ="{\"X2D\": {$CORE, $CTX, $BASE, $EXTRA, \"recency_period\": 6, \"write_gate\": \"successor_distinct\"}}"
$PY ../../run_experiments.py --config-json "$CJ" --configs X2D --parts life --seeds 106 --workers 1 --out $OUT/gate > $OUT/gate.log 2>&1
$PY ../../run_experiments.py --config-json "$CJ" --score --configs X2D --seeds 106 --out $OUT/gate > $OUT/score.txt 2>&1
