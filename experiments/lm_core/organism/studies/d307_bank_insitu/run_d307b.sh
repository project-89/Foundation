#!/bin/bash
# d307b (DESIGN 11.85): the same probe with clean presentations (exact cue codes, nothing masked). One process.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
mkdir -p results
echo "$(date '+%F %T') d307b starting"
$PY probe.py 105 300 results/d307b_105_clean.json clean
echo "$(date '+%F %T') d307b finished"
