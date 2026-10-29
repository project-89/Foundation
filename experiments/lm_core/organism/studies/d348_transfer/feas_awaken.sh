#!/bin/bash
# Feasibility smoke for `awaken` (11.120; development, seen, no claim): FS4R on the transfer world, K = 8, seeds 101
# and 102 (not d348's), PARTITION same and other, awaken 0 and 1. One worker, in sequence.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
X=$(grep '^FS4R|' ../d346_sibling/arms_d346b.txt | cut -d'|' -f2)
mkdir -p feas
for s in 101 102; do for p in same other; do for aw in 1.0 0.0; do
  $PY transfer_world.py $s 8 feas/FS4R_aw${aw}_${p}_$s.json 384 "{$BASE, $X, \"awaken\": $aw, \"registers\": 64, \"bank\": 384}" $p > feas/FS4R_aw${aw}_${p}_$s.log 2>&1
  echo "$(date '+%F %T') done aw $aw $p $s: $(tail -1 feas/FS4R_aw${aw}_${p}_$s.log | cut -c1-200)"
done; done; done
echo "feasibility finished"
