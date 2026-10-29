#!/bin/bash
# d350 feasibility smoke (seen, no claim): FS9R + readiness_echo on the transfer world, K = 8, seed 101, one at a time.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
for b in 1.0 0.5; do for p in same other; do
  $PY ../../d348_transfer/transfer_world.py 101 8 E${b}_${p}_101.json 384 '{"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false, "context_mode": "gain", "gain_split": "sibling", "gain_rule": "bar", "imprint": "recruited", "context_gain": 0.9, "context_leak": 0.7, "gain_dead": 0.4, "gain_up": 0.4, "fit_dead": 0.3, "failure_home": "gate", "row_rule": "delta", "gain_bar": 0.15, "gain_ramp": 0.15, "row_fail": "sure", "sibling_recency": true, "readiness_echo": '$b', "registers": 64, "bank": 384}' $p > E${b}_${p}_101.log 2>&1
  echo "$(date '+%F %T') echo $b $p 101: $(tail -1 E${b}_${p}_101.log | cut -c1-200)"
done; done
echo "smoke finished"
