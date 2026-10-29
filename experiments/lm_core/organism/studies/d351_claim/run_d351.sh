#!/bin/bash
# d351 (DESIGN 11.123): claim bells (the readiness echo as physics), development; no claim. Arms in arms_*.txt.
# Part A: the transfer world (../d348_transfer/transfer_world.py), K = 8, 384 per trained combination, both partitions,
#   seeds 105-108, arms_transfer.txt.
# Part S: many cues in sequence (../d352_sequence/sequence_world.py), K = 16, T = 6, target 0 256 per context, then
#   blocks of one pair per context (at most 12 per target), seeds 105-108, arms_seq.txt (d352's FS4R is the arm
#   without).
# Part G: the Gate's life and controls (../../run_experiments.py), seeds 101-104, arms_gate.txt, with d346's Gate
#   organism (CORE below, context on).
# Then judge_d351.py. Worker cap: the number in $CAPF (default 3), counted over this script's own children.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
TW=../d348_transfer/transfer_world.py
KW=../d326_context_scale/context_world_k.py
SQ=../d352_sequence/sequence_world.py
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d351}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-3}"; }
busy() { jobs -rp | wc -l | tr -d ' '; }
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p results/transfer results/seq results/gate
echo "$(date '+%F %T') d351 starting"
todo=()
for s in 105 106 107 108; do for p in same other; do while IFS='|' read -r arm extra; do [ -n "$arm" ] && todo+=("TW|$arm|$s|$extra|$p"); done < arms_transfer.txt; done; done
for s in 105 106 107 108; do while IFS='|' read -r arm extra; do [ -n "$arm" ] && todo+=("SQ|$arm|$s|$extra|-"); done < arms_seq.txt; done
for j in "${todo[@]}"; do
  IFS='|' read -r kind arm s extra p <<< "$j"
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  case $kind in
    TW)  $PY $TW $s 8 results/transfer/${arm}_${p}_$s.json 384 "{$BASE, $extra, \"registers\": 64, \"bank\": 384}" $p > results/transfer/${arm}_${p}_$s.log 2>&1 & ;;
    SQ)  $PY $SQ $s 16 6 results/seq/${arm}_$s.json 256 12 "{$BASE, $extra, \"registers\": 64, \"bank\": 384}" > results/seq/${arm}_$s.log 2>&1 & ;;
  esac
  echo "$(date '+%F %T') started $kind $arm $p $s"
  sleep 2
done
wait
echo "$(date '+%F %T') worlds done"
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CJ="{"; names=""
while IFS='|' read -r arm extra; do
  [ -z "$arm" ] && continue
  CJ="$CJ\"$arm\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $BASE, $extra},"
  names="$names$arm,"
done < arms_gate.txt
CJ="${CJ%,}}"; names="${names%,}"
echo "$CJ" > results/gate.config.json
$PY ../../run_experiments.py --config-json "$CJ" --configs $names --parts life,controls --seeds 101,102,103,104 --workers "$(cap)" --out results/gate
for a in ${names//,/ }; do echo "== $a"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $a --seeds 101,102,103,104 --out results/gate; done
echo "== the rule (DESIGN 11.123)"
$PY judge_d351.py results
echo "$(date '+%F %T') d351 finished"
