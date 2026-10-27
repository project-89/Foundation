#!/bin/bash
# d319 (DESIGN 11.99): stage 2 on FRESH seeds 353-360. (1) The context world (d318's context_world.py; w 5, split bar
#   -0.3, 192 per combination, consistency 2), 8 processes. (2) The Gate's life and controls with the context on
#   (ctx5ac) and off (ctx0: the same body and slots bank, no context), 8 workers. Then the scores.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
W=../d318_context/context_world.py
SEEDS="353 354 355 356 357 358 359 360"
mkdir -p results/world results/gate
echo "$(date '+%F %T') d319 starting"
for s in $SEEDS; do $PY $W $s 5.0 results/world/d319_world_$s.json -0.3 192 2.0 > results/world/d319_world_$s.log 2>&1 & done
wait
echo "$(date '+%F %T') context world done"
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CJ="{\"ctx0\": {$CORE}, \"ctx5ac\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 2.0}}"
$PY ../../run_experiments.py --config-json "$CJ" --configs ctx0,ctx5ac --parts life,controls --seeds $(echo $SEEDS | tr ' ' ',') --workers 8 --out results/gate
for c in ctx0 ctx5ac; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds $(echo $SEEDS | tr ' ' ',') --out results/gate; done
echo "$(date '+%F %T') d319 finished"
