#!/bin/bash
# d329 (DESIGN 11.109): the hybrid (d325's physical organism with the context as a GAIN on the cue's input and the
# crossing split), calibration on development seeds; no claim.
# (1) The context world (d318's context_world.py, w 5, 192 per combination, consistency gain off) for arms HA and HB
#     (arms.txt) on development seeds 105-112, plus seed 370 (d325's spent fresh seed, the traced C3 failure; reported
#     only), at most 7 processes (the twin tests run beside it). (2) Each arm on the Gate, seeds 101-104 (life, controls). (3) The preregistered choice
#     rule (choose_d329.py), which writes chosen.json for d330.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
W=../d318_context/context_world.py
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p results/world results/gate
echo "$(date '+%F %T') d329 starting"
todo=()
while IFS='|' read -r arm extra; do
  [ -z "$arm" ] && continue
  for s in 105 106 107 108 109 110 111 112 370; do todo+=("$arm|$s|$extra"); done
done < arms.txt
for j in "${todo[@]}"; do
  IFS='|' read -r arm s extra <<< "$j"
  while [ "$(jobs -r | wc -l)" -ge 7 ]; do sleep 5; done      # 7: the twin tests take the eighth slot
  $PY $W $s 5.0 results/world/${arm}_$s.json -0.3 192 0.0 "{$BASE, $extra}" > results/world/${arm}_$s.log 2>&1 &
done
wait
echo "$(date '+%F %T') context world done"
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CJ="{"
names=""
while IFS='|' read -r arm extra; do
  [ -z "$arm" ] && continue
  CJ="$CJ\"$arm\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $BASE, $extra},"
  names="$names$arm,"
done < arms.txt
CJ="${CJ%,}}"
names="${names%,}"
echo "$CJ" > results/gate.config.json
$PY ../../run_experiments.py --config-json "$CJ" --configs $names --parts life,controls --seeds 101,102,103,104 --workers 8 --out results/gate
for a in ${names//,/ }; do echo "== $a"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $a --seeds 101,102,103,104 --out results/gate; done
echo "== the choice rule (DESIGN 11.109)"
$PY choose_d329.py results arms.txt
echo "$(date '+%F %T') d329 finished"
