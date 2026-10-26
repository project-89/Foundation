#!/bin/bash
# d307c (DESIGN 11.85): retrieved context: trained organism, bank driven by the hidden units, noisy presentations. One process.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
mkdir -p results
echo "$(date '+%F %T') d307c starting"
$PY probe.py 105 300 results/d307c_105_hidden.json hidden
echo "$(date '+%F %T') d307c finished"
