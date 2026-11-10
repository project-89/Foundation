#!/bin/bash
# 11.225 part R: the replay on copies of the two horizon organisms (32 back, seeds 105 and 106).
# Per organism: the evaluation control, a plain learning pass, the same pass with read-only hooks, then the hook control.
# Replays count as organism work: each start waits for a free slot under the cap of 8 workers (the drivers' own count
# plus this script's own processes). Environment and working folder are the drivers', so the arithmetic is the same.
# Launch: nohup run_replay.sh > run_replay.log 2>&1 &   and beside it: power_guard.sh <this script's PID>
D=/Users/parzival/workspace/foundation-runs/d1225
RUNS=/Users/parzival/workspace/foundation-runs/d1215/runs_ks
SN=/Users/parzival/workspace/foundation-runs/run-4d4a32cce/experiments/lm_core/organism/studies
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16
mine() { echo $(( $(pgrep -f "^$PY (-u )?([^ ]*/)?(probe_trace|probe_trace2|run_probe|curriculum_world)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|history_world_long|history_world_long64|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) + $(pgrep -f "^$PY -u $D/replay\.py (eval|plain|hooked)" | wc -l) )); }
slot() { until [ "$(mine)" -lt 8 ]; do sleep 20; done; }
cd "$SN/d388_vocab" || exit 1
echo "$(date '+%F %T') 11.225 replay starts (waits for free slots)"
for n in HZ32_105_t3 HZ32_106_t3; do
  for m in eval plain hooked; do
    slot
    ( "$PY" -u "$D/replay.py" "$m" "$RUNS" "$n" "$SN" "$D/$n" 16 > "$D/$n.$m.log" 2>&1
      echo "$(date '+%F %T') $n $m done rc $?" ) &
    sleep 20
  done
done
wait
for n in HZ32_105_t3 HZ32_106_t3; do
  "$PY" -u "$D/replay.py" compare "$D/$n" > "$D/$n.compare.log" 2>&1
  echo "$(date '+%F %T') $n compare done rc $?"
done
echo "$(date '+%F %T') 11.225 replay done"
