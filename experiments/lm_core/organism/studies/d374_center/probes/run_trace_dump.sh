#!/bin/bash
# bit-identical replay of a knob.sh run with trace_dump.py hooks. args: SEED DEPTH TAG FRAGMENT PER_COMBO START STOP
export ORGANISM_SPARSE=reduced OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
S=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/ll
O=/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/studies
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
FRAG=$4
[ -n "$FRAG" ] && FRAG=", $FRAG"
cd $O/d369_history && $PY $S/trace_dump.py $1 $2 $S/td_$3 "{$BASE, $EXTRA$FRAG, \"registers\": 64, \"bank\": 384}" ${5:-384} $6 $7 > $S/td_$3.log 2>&1
echo "td_$3 done $(date '+%T')" >> $S/knob_done.txt
