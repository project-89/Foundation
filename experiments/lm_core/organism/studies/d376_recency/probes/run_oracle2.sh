#!/bin/bash
# row_average 0.02 probes (alone: eps 1; with the oracle gate: eps 0) at DEPTH 8, seed 105, PER_COMBO 96 (a quarter), X1's organism (recency_period 6), exact kernel,
# from the snapshot run-026335dff; cap-d376 lowered to 6 meanwhile so the machine stays at 8.
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
S=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/ll
O=/Users/parzival/workspace/foundation-runs/run-026335dff/experiments/lm_core/organism/studies
CAPF=/Users/parzival/workspace/foundation-runs/cap-d376
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
X1="{$BASE, $EXTRA, \"recency_period\": 6, \"row_average\": 0.02, \"registers\": 64, \"bank\": 384}"
total() { echo $(( $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k)\.py" | wc -l) + $(pgrep -f "^$PY .*probe_oracle\.py" | wc -l) )); }
echo 6 > $CAPF
cd $O/d369_history
until [ "$(total)" -lt 8 ]; do sleep 20; done
echo "$(date '+%T') start oracle eps 0"
$PY $S/probe_oracle.py 105 8 $S/ra_e0_d8_105.json 96 0.0 "$X1" > $S/ra_e0_d8_105.log 2>&1 &
sleep 30
until [ "$(total)" -lt 8 ]; do sleep 20; done
echo "$(date '+%T') start control (no oracle: eps 1)"
$PY $S/probe_oracle.py 105 8 $S/ra_e1_d8_105.json 96 1.0 "$X1" > $S/ra_e1_d8_105.log 2>&1 &
wait
echo 8 > $CAPF
echo "$(date '+%T') done; cap 8 restored"
python3 $S/summ.py $S/ra_e0_d8_105.json $S/ra_e1_d8_105.json
