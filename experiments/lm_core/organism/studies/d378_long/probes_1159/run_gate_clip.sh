#!/bin/bash
# DESIGN 11.159 (b): the Gate with XPBC (XPB + recency_break clip), seeds 105-108, 2 workers, from the snapshot SNAP.
SNAP=$1
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
OUT=$(cd "$(dirname "$0")"; pwd)
ST=$SNAP/experiments/lm_core/organism/studies
mine() { echo $(( $(pgrep -f "^$PY -u ([^ ]*/)?(probe_trace|probe_trace2|run_probe)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) )); }
until [ "$(mine)" -lt 7 ]; do sleep 30; done
echo "$(date '+%T') the Gate XPBC (2 workers)"
CJ=$(cat $OUT/gate_clip.config.json)
cd $ST/d377_exact_claims && $PY ../../run_experiments.py --config-json "$CJ" --configs XPBC --parts life,controls --seeds 105,106,107,108 --workers 2 --out $OUT/gate_clip > $OUT/gate_clip.log 2>&1
$PY ../../run_experiments.py --config-json "$CJ" --score --configs XPBC --seeds 105,106,107,108 --out $OUT/gate_clip > $OUT/gate_clip_score.txt 2>&1
echo "$(date '+%T') the Gate XPBC done"
