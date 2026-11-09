#!/bin/bash
# post_1214.sh RUN...: the per-run analyses of as-built 11.214 ladder runs (d1213/runs/RUN.json), as for L24_105_t2:
# the physics audit (judge_c6k), churn, cascade_ladder, eval_winners, answer_chain at CHAIN_SHARE 0.15.
# Output: scratchpad d1214/post_RUN.txt; prints the short lines.
set -u
SP=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad
R=/Users/parzival/workspace/foundation-runs/d1213/runs
J=/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/studies/d1213_law
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
export OMP_NUM_THREADS=1
cd $SP/d1214
for N in "$@"; do
  F=$R/$N.json; O=$SP/d1214/post_$N.txt
  [ -s $F ] || { echo "no $F"; continue; }
  $PY $J/judge_c6k.py $F > $O 2>&1; echo "c6k rc $?" >> $O
  for x in churn cascade_ladder eval_winners; do echo "== $x" >> $O; $PY $SP/d1214/$x.py $F >> $O 2>&1; done
  echo "== answer_chain 0.15" >> $O; CHAIN_SHARE=0.15 $PY $SP/d1214/answer_chain.py $F >> $O 2>&1
  echo "#### $N"
  grep -E "C6K|c6k rc|loss episodes [0-9]+; |largest fall" $O | head -6
  grep -A8 "answer_chain 0.15" $O | tail -6
done
