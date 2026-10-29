#!/bin/bash
# Repair smoke (development, SEEN; DESIGN 11.125): claim bells k = 0.15 with claim_center "population". (1) The Gate's
# R5 trace on seed 421 (seen in d353). (2) The transfer world on dev seeds 105 and 106, both partitions. In sequence.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
until [ $(ps -eo command | grep -cE "python3 .*(context_world_k|transfer_world|diag_sib|run_experiments|sequence_world)") -lt 8 ]; do sleep 20; done
$PY ../trace_r5c.py gate.config.json FS9R_CBP 421 r5c_CBP_421.json > r5c_CBP_421.log 2>&1
echo "$(date '+%F %T') gate 421: $(head -1 r5c_CBP_421.log)"
for s in 105 106; do for p in same other; do
  $PY ../../d348_transfer/transfer_world.py $s 8 TW_CBP_${p}_$s.json 384 '{"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false, "context_mode": "gain", "gain_split": "sibling", "gain_rule": "bar", "imprint": "recruited", "context_gain": 0.9, "context_leak": 0.7, "gain_dead": 0.4, "gain_up": 0.4, "fit_dead": 0.3, "failure_home": "gate", "row_rule": "delta", "gain_bar": 0.15, "gain_ramp": 0.15, "row_fail": "sure", "sibling_recency": true, "claim_bells": 0.15, "claim_center": "population", "registers": 64, "bank": 384}' $p > TW_CBP_${p}_$s.log 2>&1
  echo "$(date '+%F %T') transfer $p $s: $(tail -1 TW_CBP_${p}_$s.log | cut -c1-200)"
done; done
echo "repair smoke finished"
