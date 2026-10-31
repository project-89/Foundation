#!/bin/bash
# DESIGN 11.146 development batch 4 (no claim), from the snapshot run-2dbe59f56, exact kernel. 3 slots of the 8
# (cap-d376 5 meanwhile; the probes run as "python3 -u ..." so d376's slot count does not see them).
# First the twin suite for bank_copies (off = as built) from the working tree (= 2dbe59f56; no code edits meanwhile).
# (A) DEPTH 8, d369's world, PER_COMBO 96, 64 registers: X1 + write_gate and X1 alone, seeds 106-108.
# (B) DEPTH 16, d378's long world, PER_COMBO 96, 64 registers, seed 105: X1 + gate, X1, X1 + gate + bank_copies 2.
# (C) DEPTH 32, the long world, PER_COMBO 96, 128 registers, seed 105: X1 + gate, X1 + gate + bank_copies 2.
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
S=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/ll
O=/Users/parzival/workspace/foundation-runs/run-2dbe59f56/experiments/lm_core/organism/studies
CAPF=/Users/parzival/workspace/foundation-runs/cap-d376
EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('$O/d368_fresh/decision_d367.json'))['extra'])[1:-1])")
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
X1="$BASE, $EXTRA, \"recency_period\": 6"
GATE='"write_gate": "successor"'
X1_64="{$X1, \"registers\": 64, \"bank\": 384}"
G_64="{$X1, $GATE, \"registers\": 64, \"bank\": 384}"
GC2_64="{$X1, $GATE, \"bank_copies\": 2, \"registers\": 64, \"bank\": 768}"
G_128="{$X1, $GATE, \"registers\": 128, \"bank\": 768}"
GC2_128="{$X1, $GATE, \"bank_copies\": 2, \"registers\": 128, \"bank\": 1536}"
mine() { echo $(( $(pgrep -f "^$PY -u (history_world|history_world_long)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) )); }
d376n() { pgrep -f "^$PY (\.\./d369_history/history_world|\.\./d326_context_scale/context_world_k)\.py" | wc -l; }
slot() { until [ "$(mine)" -lt 3 ] && [ $(( $(d376n) + $(mine) )) -lt 8 ]; do sleep 10; done; }
echo 5 > $CAPF
echo "$(date '+%T') batch 4 (cap-d376 5)"
slot
(cd /Users/parzival/workspace/foundation-organism/experiments && /usr/local/bin/python3 -m pytest -q lm_core/organism/tests/test_twin.py lm_core/organism/tests/test_harness_twin.py > $S/twin_copies.log 2>&1
 echo "$(date '+%T') twin (bank_copies off): $(tail -1 $S/twin_copies.log)") &
echo "$(date '+%T') started twin"; sleep 20
hw() {  # NAME SEED DEPTH CFG
  slot
  (cd $O/d369_history && $PY -u history_world.py $2 8 $3 $S/$1.json 96 "$4" > $S/$1.log 2>&1) &
  echo "$(date '+%T') started $1"; sleep 20
}
lw() {  # NAME SEED DEPTH CFG
  slot
  (cd $O/d378_long && $PY -u history_world_long.py $2 8 $3 $S/$1.json 96 "$4" > $S/$1.log 2>&1) &
  echo "$(date '+%T') started $1"; sleep 20
}
for s in 106 107 108; do hw wg_d8_$s $s 8 "$G_64"; hw x1q_d8_$s $s 8 "$X1_64"; done
lw lw_wg_d16_105 105 16 "$G_64"
lw lw_x1_d16_105 105 16 "$X1_64"
lw lw_wgc2_d16_105 105 16 "$GC2_64"
lw lw_wg_d32_105 105 32 "$G_128"
lw lw_wgc2_d32_105 105 32 "$GC2_128"
wait
echo 8 > $CAPF
echo "$(date '+%T') batch 4 done; cap 8 restored"
python3 $S/summ.py $S/wg_d8_106.json $S/x1q_d8_106.json $S/wg_d8_107.json $S/x1q_d8_107.json $S/wg_d8_108.json \
  $S/x1q_d8_108.json $S/lw_wg_d16_105.json $S/lw_x1_d16_105.json $S/lw_wgc2_d16_105.json $S/lw_wg_d32_105.json \
  $S/lw_wgc2_d32_105.json
