#!/bin/bash
# after the row_average probes: the learned write gate at DEPTH 8 (seed 105, PER_COMBO 96, X1 + write_gate, with and
# without row_average 0.02) from the snapshot run-838fe1b98, and the write gate's smoke + twin suite (working tree =
# 838fe1b98); cap-d376 at 5 meanwhile so the machine stays at 8.
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
S=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/ll
O=/Users/parzival/workspace/foundation-runs/run-838fe1b98/experiments/lm_core/organism/studies
CAPF=/Users/parzival/workspace/foundation-runs/cap-d376
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
G1="{$BASE, $EXTRA, \"recency_period\": 6, \"write_gate\": \"successor\", \"registers\": 64, \"bank\": 384}"
G2="{$BASE, $EXTRA, \"recency_period\": 6, \"write_gate\": \"successor\", \"row_average\": 0.02, \"registers\": 64, \"bank\": 384}"
total() { echo $(( $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|probe_oracle)\.py" | wc -l) + $(pgrep -f "^$PY .*probe_oracle\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) )); }
until grep -q "cap 8 restored" $S/run_oracle2.log 2>/dev/null; do sleep 5; done
echo 5 > $CAPF
echo "$(date '+%T') batch 3 (cap-d376 5)"
cd $O/d369_history
until [ "$(total)" -lt 8 ]; do sleep 10; done
$PY history_world.py 105 8 8 $S/wg_d8_105.json 96 "$G1" > $S/wg_d8_105.log 2>&1 &
echo "$(date '+%T') started learned gate"; sleep 20
until [ "$(total)" -lt 8 ]; do sleep 10; done
$PY history_world.py 105 8 8 $S/wgra_d8_105.json 96 "$G2" > $S/wgra_d8_105.log 2>&1 &
echo "$(date '+%T') started learned gate + row_average"; sleep 20
until [ "$(total)" -lt 8 ]; do sleep 10; done
(cd /Users/parzival/workspace/foundation-organism/experiments && ORGANISM_SPARSE=0 $PY $S/smoke_wgate.py > $S/smoke_wgate.log 2>&1
 echo "$(date '+%T') smoke: $(tail -1 $S/smoke_wgate.log)"
 /usr/local/bin/python3 -m pytest -q lm_core/organism/tests/test_twin.py lm_core/organism/tests/test_harness_twin.py > $S/twin_wgate.log 2>&1
 echo "$(date '+%T') twin: $(tail -1 $S/twin_wgate.log)")
wait
echo 8 > $CAPF
echo "$(date '+%T') batch 3 done; cap 8 restored"
python3 $S/summ.py $S/wg_d8_105.json $S/wgra_d8_105.json
