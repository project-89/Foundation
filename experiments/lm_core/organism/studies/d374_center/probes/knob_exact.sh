#!/bin/bash
# development knob test on the EXACT kernel (ORGANISM_SPARSE=0) (after d374): d369's world, FS4RXOST + a JSON fragment. args: SEED DEPTH TAG 'FRAGMENT' [PER_COMBO]
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
S=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/ll
O=/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/studies
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
FRAG=$4
[ -n "$FRAG" ] && FRAG=", $FRAG"
cd $O/d369_history && $PY history_world.py $1 8 $2 $S/kx_$3.json ${5:-384} "{$BASE, $EXTRA$FRAG, \"registers\": 64, \"bank\": 384}" > $S/kx_$3.log 2>&1
echo "kx_$3 done $(date '+%T')" >> $S/knob_done.txt
