#!/bin/bash
# Calibration 15 (DESIGN 11.100): the Gate check, then the context world on more dev seeds.
cd "$(dirname "$0")"
./run_gate.sh calib15gate 'elig="context_learning": "eligibility";elig_d5="context_learning": "eligibility", "context_depression": 0.5' "101 102 103 104"
./run_calib.sh calib15world 'elig={"context_learning": "eligibility"};elig_d3={"context_learning": "eligibility", "context_depression": 0.3};elig_d5={"context_learning": "eligibility", "context_depression": 0.5}' "105 106 107 108 109 110 111 112"
echo "$(date '+%F %T') calibration 15 finished"
