#!/bin/bash
# 11.225's K6 lines (passive; runs no dynamics): key_wear.py and noisy_keys.py (2,000 draws, last stretch from 96),
# both unchanged, on the fourteen 64-back organisms, then k6_judge.py. Launched only after H-CONFIRM and the frozen
# link lines have been judged (the order recorded in DESIGN 11.226).
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SN=/Users/parzival/workspace/foundation-runs/run-4d4a32cce/experiments/lm_core/organism/studies
RUNS=/Users/parzival/workspace/foundation-runs/d1215/runs64_ks
D5=/Users/parzival/workspace/foundation-runs/d1225
OUT=$D5/k6
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 HISTORY_VOCAB=16 ORGANISM_SPARSE=0
mkdir -p "$OUT"
cp "$D5/forecast_64.json" "$OUT/forecast_64.json"
cd "$SN/d388_vocab" || exit 1
LOG="$OUT/run_k6.log"
echo "$(date '+%F %T') K6 starts" >> "$LOG"
NAMES="C64d_105_t0 C64d_105_t1 C64d_105_t2 C64d_106_t0 C64d_106_t1 C64d_106_t2 C64f_1301 C64f_1302 C64f_1303 C64f_1304 C64f_1305 C64f_1306 C64f_1307 C64f_1308"
for n in $NAMES; do
  nice -n 10 "$PY" "$D5/key_wear.py" "$RUNS" "$n" "$SN" "$OUT/W_$n.json" 50 >> "$LOG" 2>&1 || echo "FAIL wear $n" >> "$LOG"
done
for n in $NAMES; do
  nice -n 10 "$PY" "$D5/noisy_keys.py" "$RUNS" "$n" "$SN" "$OUT/P_$n.json" 2000 96 >> "$LOG" 2>&1 || echo "FAIL noisy $n" >> "$LOG"
done
nice -n 10 "$PY" "$D5/k6_judge.py" "$OUT" "$RUNS" "$OUT/k6_result.json" > "$OUT/k6_report.txt" 2>> "$LOG"
echo "$(date '+%F %T') K6 done rc $?" >> "$LOG"
