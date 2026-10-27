#!/bin/bash
# d325 (DESIGN 11.105): stage 2 on FRESH seeds 369-376 with every stage-2 mechanism in its physical form.
# (1) The context world (d318's context_world.py; w 5, 192 per combination, consistency gain off) for ctxP, 8 processes.
# (2) The Gate's life and controls with the context on (ctxP) and off (ctx0), 8 workers. (3) The judges: C1-C5
# (d320's judge.py, 11.99's claims unchanged) and C6 (judge_c6.py, the physical audit).
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
W=../d318_context/context_world.py
LEAK=0.7
SEEDS="369 370 371 372 373 374 375 376"
PHYS="\"context_learning\": \"eligibility\", \"context_depression\": 0.5, \"evidence_address\": \"lit\", \"split_recency\": \"unit\", \"split_records\": false, \"split_inherit\": false, \"merge\": false, \"context_rule\": \"leaky\", \"context_leak\": $LEAK"
mkdir -p results/world results/gate
echo "$(date '+%F %T') d325 starting (leak $LEAK)"
for s in $SEEDS; do $PY $W $s 5.0 results/world/ctxP_$s.json -0.3 192 0.0 "{$PHYS}" > results/world/ctxP_$s.log 2>&1 & done
wait
echo "$(date '+%F %T') context world done"
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CJ="{\"ctx0\": {$CORE}, \"ctxP\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $PHYS}}"
echo "$CJ" > results/gate.config.json
$PY ../../run_experiments.py --config-json "$CJ" --configs ctx0,ctxP --parts life,controls --seeds $(echo $SEEDS | tr ' ' ',') --workers 8 --out results/gate
for c in ctx0 ctxP; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds $(echo $SEEDS | tr ' ' ',') --out results/gate; done
echo "== judge C1-C5 (DESIGN 11.99's claims)"
$PY ../d320_eligibility/judge.py results/world ctxP results/gate ctxP $(echo $SEEDS | tr ' ' ',')
echo "== judge C6 (the physical audit)"
$PY judge_c6.py results/world ctxP results/gate ctxP $(echo $SEEDS | tr ' ' ',')
echo "$(date '+%F %T') d325 finished"
