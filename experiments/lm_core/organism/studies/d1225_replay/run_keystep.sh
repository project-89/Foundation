#!/bin/bash
# 11.227: the key-step passes (the direct test of the wear hypothesis). Replays count as organism work: every start
# waits for a free slot under the cap of 8 workers. Part R's driver (run_replay.sh) does not count key_step.py, so
# this driver starts NOTHING until part R's log says it is done; from then on it counts organism workers, replay.py
# and key_step.py together. Smoke first; the driver stops if the smoke fails. Reports are written only if every hook
# control holds. Launch: nohup run_keystep.sh > run_keystep.log 2>&1 &   and beside it: power_guard.sh <this PID>
D=/Users/parzival/workspace/foundation-runs/d1225
K=$D/ks
RUNS=/Users/parzival/workspace/foundation-runs/d1215/runs_ks
SN=/Users/parzival/workspace/foundation-runs/run-4d4a32cce/experiments/lm_core/organism/studies
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16
mine() { echo $(( $(pgrep -f "^$PY (-u )?([^ ]*/)?(probe_trace|probe_trace2|run_probe|curriculum_world)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|history_world_long|history_world_long64|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) + $(pgrep -f "^$PY -u $D/(replay|key_step)\.py" | wc -l) )); }
slot() { until [ "$(mine)" -lt 8 ]; do sleep 20; done; }
say() { echo "$(date '+%F %T') $*"; }
holds() { "$PY" -c "import json,sys; sys.exit(0 if json.load(open(sys.argv[1]))['hooks_read_only'] else 1)" "$1.compare.json"; }
mkdir -p "$K"
cd "$SN/d388_vocab" || exit 1
say "11.227 key-step waits for part R"
until grep -q '11.225 replay done' "$D/run_replay.log"; do sleep 60; done
say "part R is done; smoke starts"
S=$K/smoke_L16_105_t0
slot; "$PY" -u "$D/replay.py" plain "$RUNS" L16_105_t0 "$SN" "$S" 1 > "$S.plain.log" 2>&1 || { say "smoke plain failed; stops"; exit 1; }
slot; "$PY" -u "$D/key_step.py" "$RUNS" L16_105_t0 "$SN" "$S" 1 > "$S.keystep.log" 2>&1 || { say "smoke key step failed; stops"; exit 1; }
"$PY" -u "$D/replay.py" compare "$S" > "$S.compare.log" 2>&1 && holds "$S" || { say "smoke: the hooks are not read-only; stops"; exit 1; }
KS_MIN_WINDOWS=1 "$PY" "$D/key_step_report.py" "$S.report.json" "$S" > "$S.report.txt" 2>&1 || { say "smoke report failed; stops"; exit 1; }
"$PY" -c "import json,sys; sys.exit(0 if json.load(open(sys.argv[1]))['pooled']['book_max'] <= 1e-9 else 1)" "$S.report.json" || { say "smoke: the books do not close; stops"; exit 1; }
say "smoke holds (hooks read-only, books close); the passes start"
for n in L32_105_t0 L32_106_t0; do
  slot
  ( "$PY" -u "$D/replay.py" plain "$RUNS" "$n" "$SN" "$K/$n" 16 > "$K/$n.plain.log" 2>&1; say "$n plain done rc $?" ) &
  sleep 20
done
for n in L32_105_t0 L32_106_t0 L32_105_t1 L32_106_t1 L32_105_t2 L32_106_t2 HZ32_105_t3 HZ32_106_t3; do
  slot
  ( "$PY" -u "$D/key_step.py" "$RUNS" "$n" "$SN" "$K/$n" 16 > "$K/$n.keystep.log" 2>&1; say "$n key step done rc $?" ) &
  sleep 20
done
wait
ok=1
for n in HZ32_105_t3 HZ32_106_t3; do cp "$D/$n.plain.npz" "$D/$n.plain.json" "$K/" || ok=0; done
for n in L32_105_t0 L32_106_t0 HZ32_105_t3 HZ32_106_t3; do
  "$PY" -u "$D/replay.py" compare "$K/$n" > "$K/$n.compare.log" 2>&1 && holds "$K/$n" || ok=0
  say "$n compare: $(tail -1 "$K/$n.compare.log")"
done
for n in L32_105_t0 L32_106_t0 L32_105_t1 L32_106_t1 L32_105_t2 L32_106_t2 HZ32_105_t3 HZ32_106_t3; do [ -s "$K/$n.steps.npz" ] || ok=0; done
if [ "$ok" = 1 ]; then
  "$PY" "$D/key_step_report.py" "$K/report_primary.json" "$K"/L32_105_t0 "$K"/L32_105_t1 "$K"/L32_105_t2 "$K"/L32_106_t0 "$K"/L32_106_t1 "$K"/L32_106_t2 > "$K/report_primary.txt" 2>&1
  "$PY" "$D/key_step_report.py" "$K/report_105.json" "$K"/L32_105_t0 "$K"/L32_105_t1 "$K"/L32_105_t2 > "$K/report_105.txt" 2>&1
  "$PY" "$D/key_step_report.py" "$K/report_106.json" "$K"/L32_106_t0 "$K"/L32_106_t1 "$K"/L32_106_t2 > "$K/report_106.txt" 2>&1
  "$PY" "$D/key_step_report.py" "$K/report_hz_range.json" "$K"/HZ32_105_t3 "$K"/HZ32_106_t3 > "$K/report_hz_range.txt" 2>&1
  KS_N_LO=14000.001 KS_N_HI=1e12 "$PY" "$D/key_step_report.py" "$K/report_hz_above.json" "$K"/HZ32_105_t3 "$K"/HZ32_106_t3 > "$K/report_hz_above.txt" 2>&1
  say "controls hold; reports written"
else
  say "a control or an output is missing; no report written"
fi
say "11.227 key-step done"
