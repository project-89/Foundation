#!/bin/bash
# args: SEED DEPTH TAG ROW_CENTER [PER_COMBO]
export ORGANISM_SPARSE=reduced OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
S=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/ll
O=/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/studies
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
cd $S && $PY trace_rc.py $1 $2 $S/tr_$3 "{$BASE, $EXTRA, \"row_center\": $4, \"registers\": 64, \"bank\": 384}" ${5:-384} > $S/tr_$3.log 2>&1
echo "tr_$3 done $(date '+%T')" >> $S/trace_done.txt
