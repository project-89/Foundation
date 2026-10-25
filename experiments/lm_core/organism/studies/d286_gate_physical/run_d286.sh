#!/bin/bash
# d286 (DESIGN 11.66): the Gate's life with the physical stack (development, no claim).
#   Configs, all physical selection at 64 registers, width 64, decoupled gap before every competition, encoding
#   feedback 0: phys_computed (computed keys), phys_hebb (Hebbian keys), phys_full (Hebbian keys + race-decided
#   familiarity + trace maturity + lit writes). Parts: life (R1-R6) and controls; dev seeds 101-104.
#   TIMING_JSON: the Timing list for every config, e.g. [50,200,800,800,200,4,200] ("" = v15's).
# Run from a snapshot, under power_guard.sh, after the previous driver has exited. At most 8 workers.
# usage: run_d286.sh 'TIMING_JSON' [PID to wait for]
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
TJ="$1"
if [ -n "$2" ]; then
  until ! kill -0 "$2" 2>/dev/null; do sleep 30; done
fi
T=""
[ -n "$TJ" ] && T=", \"timing\": $TJ"
BASE="\"selection\": \"physical\", \"registers\": 64, \"width\": 64, \"gap\": \"decoupled\", \"gap_every_competition\": true, \"encoding_feedback\": 0.0$T"
CJ="{\"phys_computed\": {$BASE}, \"phys_hebb\": {$BASE, \"tuning\": \"hebbian\"}, \"phys_full\": {$BASE, \"tuning\": \"hebbian\", \"familiarity\": \"race\", \"maturity\": \"trace\", \"write_target\": \"lit\"}}"
echo "$(date '+%F %T') d286 starting; configs: $CJ"
$PY ../../run_experiments.py --config-json "$CJ" --configs phys_computed,phys_hebb,phys_full --parts life,controls \
  --seeds 101,102,103,104 --workers 8 --out results
echo "$(date '+%F %T') d286 done"
for c in phys_computed phys_hebb phys_full; do
  echo "== $c"
  $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds 101,102,103,104 --out results
done
echo "$(date '+%F %T') d286 finished"
