#!/bin/bash
# d307 (DESIGN 11.85): the slow bank inside the organism, history separation (development, no claim). One process.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
mkdir -p results
echo "$(date '+%F %T') d307 starting"
$PY probe.py 105 300 results/d307_105.json
echo "$(date '+%F %T') d307 finished"
