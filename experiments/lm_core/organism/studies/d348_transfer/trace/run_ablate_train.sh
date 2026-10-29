#!/bin/bash
cd "$(dirname "$0")/.."
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
for tm in lift bells; do
  for p in same other; do
    $PY trace_ablate.py 105 8 $p 384 '{"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false, "context_mode": "gain", "gain_split": "sibling", "gain_rule": "bar", "imprint": "recruited", "context_gain": 0.9, "context_leak": 0.7, "gain_dead": 0.4, "gain_up": 0.4, "fit_dead": 0.3, "failure_home": "gate", "row_rule": "delta", "gain_bar": 0.15, "gain_ramp": 0.15, "row_fail": "sure", "sibling_recency": true, "registers": 64, "bank": 384}' trace/ABT_${tm}_FS9R_${p}_105.json $tm > trace/ABT_${tm}_FS9R_${p}_105.log 2>&1 &
  done
  wait
done
echo "ablate-train finished"
