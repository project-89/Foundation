#!/bin/bash
# d322 (DESIGN 11.102): the stage-closure audit's knock-outs; development seeds, no claim. Each arm is the d321
# organism with ONE change. (1) The context world (d318's context_world.py, 192 per combination) on 105-112, at most 8
# processes. (2) The Gate's life and controls for KO-2, KO-3, KO-4 on 101-104, 8 workers. Baselines: calibration 15's
# elig_d5 rows (d320_eligibility/results/calib15world, calib15gate; same organism code).
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
W=../d318_context/context_world.py
E='"context_learning": "eligibility", "context_depression": 0.5'
mkdir -p results/world results/gate
echo "$(date '+%F %T') d322 starting"
# name | split bar | consistency | extra options
ARMS=("ko1|-2.0|2.0|{$E}"
      "ko2|-0.3|2.0|{$E, \"split_inherit\": false}"
      "ko3|-0.3|2.0|{$E, \"split_recent\": null}"
      "ko4|-0.3|0.0|{$E}"
      "ko5|-0.3|2.0|{$E, \"merge_context\": false}")
todo=()
for a in "${ARMS[@]}"; do for s in 105 106 107 108 109 110 111 112; do todo+=("$a|$s"); done; done
for j in "${todo[@]}"; do
  IFS='|' read -r name bar cons js s <<< "$j"
  while [ "$(jobs -r | wc -l)" -ge 8 ]; do sleep 5; done
  $PY $W $s 5.0 results/world/${name}_$s.json $bar 192 $cons "$js" > results/world/${name}_$s.log 2>&1 &
done
wait
echo "$(date '+%F %T') context world done"
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CTX='"context_weight": 5.0, "context_split_bar": -0.3, "context_learning": "eligibility", "context_depression": 0.5'
CJ="{\"ko2\": {$CORE, $CTX, \"context_consistency\": 2.0, \"split_inherit\": false}, \"ko3\": {$CORE, $CTX, \"context_consistency\": 2.0, \"split_recent\": null}, \"ko4\": {$CORE, $CTX, \"context_consistency\": 0.0}}"
echo "$CJ" > results/gate.config.json
$PY ../../run_experiments.py --config-json "$CJ" --configs ko2,ko3,ko4 --parts life,controls --seeds 101,102,103,104 --workers 8 --out results/gate
for c in ko2 ko3 ko4; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds 101,102,103,104 --out results/gate; done
echo "$(date '+%F %T') d322 finished"
