#!/bin/bash
cd "$(dirname "$0")/.."
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
for s in 102 101; do
  for p in other same; do
    $PY trace_transfer.py $s 8 $p 384 '{"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false, "context_mode": "gain", "gain_split": "sibling", "gain_rule": "bar", "imprint": "recruited", "context_gain": 0.4, "context_leak": 0.7, "gain_dead": 0.4, "gain_up": 0.4, "fit_dead": 0.3, "failure_home": "gate", "row_rule": "delta", "gain_bar": 0.15, "gain_ramp": 0.15, "row_fail": "sure", "sibling_recency": true, "registers": 64, "bank": 384}' trace/FS4R_${p}_$s.json > trace/FS4R_${p}_$s.log 2>&1 &
  done
  wait
done
echo "trace finished"
