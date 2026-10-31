#!/bin/bash
# Give the XPBC Gate (2 workers) its two lanes: when a lane frees, hold the guard launchers until the Gate has started.
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
S=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad
mine() { echo $(( $(pgrep -f "^$PY -u ([^ ]*/)?(probe_trace|probe_trace2|run_probe)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) )); }
until [ "$(mine)" -lt 8 ]; do sleep 5; done
kill -STOP 374 31874 && echo "$(date '+%T') launchers held for the XPBC Gate (mine $(mine))"
until grep -q "the Gate XPBC (2 workers)" $S/p1159/run_gate_clip.log; do sleep 5; done
kill -CONT 374 31874 && echo "$(date '+%T') launchers released (the Gate started)"
