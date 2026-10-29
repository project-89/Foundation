#!/bin/bash
# d346 (DESIGN 11.118): the sibling search, development; no claim. Arms FS9 and FS4 (arms.txt; FG's options with the
# bar gain, delta rows, the sibling search and row_fail "sure"; context gain 0.9 or 0.4). Active-set simulation.
# (1) The K-context world at K = 32 (128 registers, bank 768, 512 per combination), seeds 105-108;
# (2) diag_sib.py at K = 32, seed 106, 512 per combination (the same run as (1)'s seed 106, with the records);
# (3) the K-context world at K = 8 (64 registers, bank 384, 384 per combination), seeds 105, 106, 111, 112;
# (4) stage 2's own world (d318's context_world.py, 192 per combination), seeds 105-108;
# (5) the Gate's life and controls, seeds 101-104. Then judge_d346.py (the preregistered rule) writes chosen.json.
# Worker cap: the number in $CAPF (default 6), counted over this script's own children.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
KW=../d326_context_scale/context_world_k.py
W=../d318_context/context_world.py
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d346}
ARMS=${ARMS:-arms.txt}      # d346b: ARMS=arms_d346b.txt RES=results_d346b
RES=${RES:-results}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-6}"; }
busy() { jobs -rp | wc -l | tr -d ' '; }
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
mkdir -p $RES/kworld $RES/world $RES/gate $RES/diag
echo "$(date '+%F %T') d346 starting ($ARMS -> $RES)"
todo=()
for s in 105 106 107 108; do while IFS='|' read -r arm extra; do [ -n "$arm" ] && todo+=("K32|$arm|$s|$extra"); done < "$ARMS"; done
while IFS='|' read -r arm extra; do [ -n "$arm" ] && todo+=("D32|$arm|106|$extra"); done < "$ARMS"
for s in 105 106 111 112; do while IFS='|' read -r arm extra; do [ -n "$arm" ] && todo+=("K8|$arm|$s|$extra"); done < "$ARMS"; done
for s in 105 106 107 108; do while IFS='|' read -r arm extra; do [ -n "$arm" ] && todo+=("W|$arm|$s|$extra"); done < "$ARMS"; done
for j in "${todo[@]}"; do
  IFS='|' read -r kind arm s extra <<< "$j"
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  case $kind in
    K32) $PY $KW $s 32 $RES/kworld/${arm}_K32_$s.json 512 "{$BASE, $extra, \"registers\": 128, \"bank\": 768}" > $RES/kworld/${arm}_K32_$s.log 2>&1 & ;;
    D32) $PY diag_sib.py $s 32 $RES/diag/${arm}_K32_$s 512 "{$BASE, $extra, \"registers\": 128, \"bank\": 768}" > $RES/diag/${arm}_K32_$s.log 2>&1 & ;;
    K8)  $PY $KW $s 8 $RES/kworld/${arm}_K8_$s.json 384 "{$BASE, $extra, \"registers\": 64, \"bank\": 384}" > $RES/kworld/${arm}_K8_$s.log 2>&1 & ;;
    W)   $PY $W $s 5.0 $RES/world/${arm}_$s.json -0.3 192 0.0 "{$BASE, $extra}" > $RES/world/${arm}_$s.log 2>&1 & ;;
  esac
  echo "$(date '+%F %T') started $kind $arm $s"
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
done < "$ARMS"
CJ="${CJ%,}}"; names="${names%,}"
echo "$CJ" > $RES/gate.config.json
$PY ../../run_experiments.py --config-json "$CJ" --configs $names --parts life,controls --seeds 101,102,103,104 --workers "$(cap)" --out $RES/gate
for a in ${names//,/ }; do echo "== $a"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $a --seeds 101,102,103,104 --out $RES/gate; done
echo "== the diagnostic records (K = 32, seed 106)"
$PY diag_sib.py --summary $RES/diag/*_K32_106.json
echo "== the rule (DESIGN 11.118)"
$PY judge_d346.py $RES "$ARMS"
echo "$(date '+%F %T') d346 finished"
