#!/bin/bash
# 11.269 (DESIGN 11.269): THE PACEMAKER'S K = 32 LINE RETESTED ON FRESH SEEDS, WITH THE RACE CLAUSE OF race_own.py.
#   usage: run_1269.sh run-<commit> [check]      (run-<commit>: the snapshot of the commit that carries 11.269)
# Every organism run executes the code of the pacemaker test's own snapshot (run-2573cde09: the organism, the probe,
# race_k32.py, judge_c6s.py, pm_report.py), so the organism is 11.256's by construction. From the snapshot given come
# only this driver, race_own.py (the new measure), same_k.py and judge_1269.py.
# Stages:
#   0  F-C0 (the fresh-seed leg is read, no other driver, an empty machine), T-C0 (the configurations; the frozen
#      instruments byte for byte in both snapshots), T-C3 (the seeds are unused), T-C2 (race_own.py with --family old
#      gives the stored .pg.json race blocks of twenty-three judged runs exactly), T-C5 (static teeth on a trained run).
#      With "check" the driver prints the arms and stops here.
#   1  the two K-world smokes of 11.256 again (seed 105, K 8, 8 per combination): T-C1 (they are 11.256's, bit for
#      bit) and T-C4 (the new clause fails on both, as it must on organisms this young).
#   2  the eight runs, K 32, 512 per combination, traced, seeds 1901 to 1904: RE_K32_s (exact cycle) and RP_K32_s
#      (pacemaker, 64 units). After each: race_k32.py (11.215's, as in 11.256), the pacemaker's report, race_own.py.
# Final line "11.269 done". Any line ending in "stops" means a control failed and nothing is concluded.
# The driver prints no accuracy.
# Launch (from foundation-runs), only after the fresh-seed leg has been read and never beside another driver:
#   mkdir -p d1269; nohup bash run-<commit>/experiments/lm_core/organism/studies/d1269_pm_retest/run_1269.sh run-<commit> >> d1269/run_1269.log 2>&1 &
#   echo $! > d1269/driver.pid      and beside it: power_guard.sh <this PID>
# Judge once, after "11.269 done" (the log's last line):
#   $PY <snapshot studies>/d1269_pm_retest/judge_1269.py lines /Users/parzival/workspace/foundation-runs/d1269 > d1269/judge_lines.txt
# Amended after the review (DESIGN 11.274): the start-of-run guards, T-C5, the wider T-C0 and T-C3, the repair of a missing
# .pgo.json (static) in place of a stop.
unset PROBE_CERT
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16 PYTHONDONTWRITEBYTECODE=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SNAP=${1:?usage: run_1269.sh run-<commit> [check]}
CHECK=0; [ "$2" = check ] && CHECK=1
W=/Users/parzival/workspace/foundation-runs
D=$W/d1269; SM=$D/smoke; KO=$D/runs_k32
NEW=$W/$SNAP/experiments/lm_core/organism/studies            # this driver's snapshot: the new measure and the judge
PMS=$W/run-2573cde09/experiments/lm_core/organism/studies    # the pacemaker test's snapshot: everything that runs
REF=$W/d1256                                                 # the pacemaker test's outputs (its smokes are T-C1's reference)
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
SEEDS="1901 1902 1903 1904"
UNITS=64
mine() { echo $(( $(pgrep -f "^$PY (-u )?([^ ]*/)?(probe_trace|probe_trace2|run_probe|curriculum_world)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|history_world_long|history_world_long64|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) + $(pgrep -f "^$PY -u ([^ ]*/)?(replay|key_step)\.py" | wc -l) )); }
slot() { until [ "$(mine)" -lt 8 ]; do sleep 20; done; }
say() { echo "$(date '+%F %T') $*"; }
quiet() { OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 nice -n 10 "$@"; }      # passive work: niced, one thread
stops() { say "$*: stops"; exit 1; }
note() { if [ $CHECK = 1 ]; then echo "$2"; else echo "$2" > "$SM/$1"; fi; }      # a control's verdict, kept for the judge
kworld() {   # OUTDIR NAME SEED K PER_COMBO CONFIG PM: the K-context world with the traced probe, then its measures
  local o=$1 n=$2 s=$3 k=$4 p=$5 x=$6 pm=$7
  [ -e "$o/$n.json" ] && { say "$n exists: skipped"; return; }
  slot; say "$n"
  ( cd "$PMS/d385_fcx_claims" || exit 1
    PROBE_FINAL_PKL=$o/$n.final.pkl $PY ../d1215_k32/run_probe.py $s $k "$o/$n.json" $p "{$x}" > "$o/$n.log" 2>&1
    rc=$?
    $PY ../d1215_k32/race_k32.py "$o/$n.json" >> "$o/$n.log" 2>&1
    rc2=$?
    [ "$pm" = 1 ] && [ -s "$o/$n.final.pkl" ] && quiet $PY -B "$PMS/d1256_pacemaker_test/pm_report.py" "$PMS" "$o/$n.final.pkl" "$o/$n.pm.json" >> "$o/$n.log" 2>&1
    ORGANISM_PARENT=$W/run-2573cde09/experiments quiet $PY -B "$HERE/race_own.py" "$o/$n.json" >> "$o/$n.log" 2>&1
    rc3=$?
    say "$n done rc $rc, its measures rc $rc2 and $rc3" ) &
  sleep 30
}
repair_pgo() {   # OUTDIR NAME: a finished run without its new measure gets it again (static; never reruns the organism)
  [ -s "$1/$2.json" ] && [ -s "$1/$2.json.trace.npz" ] && [ -s "$1/$2.json.probe.json" ] && [ -s "$1/$2.final.pkl" ] \
    && [ ! -s "$1/$2.json.pgo.json" ] && { say "$2: the new measure is missing; computed again";
      ORGANISM_PARENT=$W/run-2573cde09/experiments quiet $PY -B "$HERE/race_own.py" "$1/$2.json" >> "$1/$2.log" 2>&1; }
  return 0
}
finished() {   # OUTDIR NAME PM: every output of one K-world run is there
  [ -s "$1/$2.json" ] && [ -s "$1/$2.json.pg.json" ] && [ -s "$1/$2.json.pgo.json" ] && [ -s "$1/$2.json.probe.json" ] \
    && [ -s "$1/$2.json.trace.npz" ] && [ -s "$1/$2.final.pkl" ] && { [ "$3" = 0 ] || [ -s "$1/$2.pm.json" ]; }
}
[ $CHECK = 1 ] || mkdir -p "$SM" "$KO"
# stage 0: start-of-run checks
[ -d "$PMS/d385_fcx_claims" ] && [ -d "$PMS/d1215_k32" ] && [ -d "$PMS/d1215_homeostasis" ] && [ -d "$PMS/d1256_pacemaker_test" ] \
  && [ -d "$NEW/d1269_pm_retest" ] && [ -d "$REF/smoke" ] && [ -d "$HERE" ] || stops "a snapshot or the reference folder is missing"
for f in "$PMS/d1215_k32/run_probe.py" "$PMS/d1215_k32/race_k32.py" "$PMS/d1215_k32/judge_pg.py" "$PMS/d1215_homeostasis/judge_c6s.py" \
  "$PMS/d1256_pacemaker_test/pm_report.py" "$PMS/d1256_pacemaker_test/fcxp0ks_r128.json" "$W/d1215/fcxp0ks_r128.json" \
  "$HERE/race_own.py" "$HERE/same_k.py" "$HERE/judge_1269.py" "$HERE/stored_runs.txt"; do
  [ -s "$f" ] || stops "missing $f"
done
[ "$HERE" = "$NEW/d1269_pm_retest" ] || stops "this driver does not run from the snapshot given ($HERE)"
# F-C0: the fresh-seed leg is done and read; no other driver is alive; the machine is empty; outputs of one snapshot only
for o in d1244 d1247 d1255 d1256 d1256_128 d1270; do
  op=$(cat "$W/$o/driver.pid" 2>/dev/null)
  [ -n "$op" ] && kill -0 "$op" 2>/dev/null && ps -p "$op" -o command= | grep -q 'run_[0-9a-z_]*\.sh' \
    && { [ $CHECK = 1 ] && echo "note: the driver of $o (PID $op) is alive" || stops "the driver of $o (PID $op) is alive: two drivers are never side by side (F-C0)"; }
done
if [ $CHECK = 0 ]; then
  grep -q "11.255 done" "$W/d1255/run_128f.log" 2>/dev/null && [ -s "$W/d1255/judge_lines.txt" ] \
    || stops "the fresh-seed leg is not done and read (no final line in d1255/run_128f.log, or no d1255/judge_lines.txt) (F-C0)"
  [ "$(mine)" -eq 0 ] || stops "organism workers are running ($(mine)): this driver starts on an empty machine (F-C0)"
  if [ -s "$D/snapshot.txt" ] && [ "$(cat "$D/snapshot.txt")" != "$SNAP" ]; then
    stops "d1269 holds outputs made from $(cat "$D/snapshot.txt"), not $SNAP: move d1269 aside first"
  fi
  ! pgrep -f "^$PY .*\.py .*$D/" > /dev/null || stops "processes of an earlier start still write into d1269: let them end first"
fi
# T-C0: the instruments the new measure imports or the judge calls are 11.215's, byte for byte, in this snapshot too;
# the configuration is the ladder's; the arms are the ladder's plus the stated keys
for f in d1215_k32/run_probe.py d1215_k32/race_k32.py d1215_k32/judge_pg.py d1215_homeostasis/judge_c6s.py \
  d1256_pacemaker_test/judge_1256.py d1256_pacemaker_test/pm_report.py d1213_law/judge_1214.py d1213_law/judge_c6k.py; do
  cmp -s "$PMS/$f" "$NEW/$f" || { note tc0.txt "T-C0 FAILS"; stops "$f differs between the two snapshots (T-C0)"; }
done
cmp -s "$PMS/d1256_pacemaker_test/fcxp0ks_r128.json" "$W/d1215/fcxp0ks_r128.json" || { note tc0.txt "T-C0 FAILS"; stops "the configuration is not the ladder's (T-C0)"; }
X=$(cat "$PMS/d1256_pacemaker_test/fcxp0ks_r128.json"); X=${X#\{}; X=${X%\}}
XE="$X, \"cycle\": \"exact\""
XP="$XE, \"pacemaker\": $UNITS"
$PY -c "
import json, sys
x, xe, xp = (json.loads('{' + a + '}') for a in sys.argv[1:4])
assert not any(k in x for k in ('cycle', 'pacemaker', 'pacemaker_noise', 'noise_tag', 'write_keys')), 'the ladder configuration holds a cycle, pacemaker, noise_tag or write_keys key'
assert xe == dict(x, cycle='exact'), 'the exact arm is not the ladder + cycle exact'
assert xp == dict(xe, pacemaker=64) and type(xp['pacemaker']) is int, 'the pacemaker arm is not exact + pacemaker 64'
assert x['registers'] == 128 and x['answer_bound'] == 2.0 and x['answer_bound_form'] == 'gain' and x['in_use_source'] == 'trace'
" "$X" "$XE" "$XP" || { note tc0.txt "T-C0 FAILS"; stops "bad configurations (T-C0)"; }
note tc0.txt "T-C0 HOLDS"
# T-C3: no file named with these seeds exists outside this test's own folder
for s in $SEEDS; do
  [ -z "$(find "$W" -maxdepth 5 -path "$W/run-*" -prune -o \( -name "*_$s.*" -o -name "*_${s}_*" \) -not -path "$D/*" -print 2>/dev/null | head -1)" ] \
    || { note tc3.txt "T-C3 FAILS"; stops "a file named with seed $s exists outside $D (T-C3)"; }
done
note tc3.txt "T-C3 HOLDS"
# T-C2: with the 11.215 family rule the new tool gives the stored race blocks exactly (static; writes nothing)
if [ $CHECK = 1 ]; then quiet $PY -B "$HERE/judge_1269.py" old "$HERE/stored_runs.txt" | tail -1
else
  quiet $PY -B "$HERE/judge_1269.py" old "$HERE/stored_runs.txt" > "$SM/tc2.txt" 2>&1
  [ "$(tail -1 "$SM/tc2.txt")" = "T-C2 HOLDS" ] || stops "T-C2 does not hold (see $SM/tc2.txt)"
fi
# T-C5: static teeth on a stored, trained run with strays (the pacemaker test's seed 1402); writes nothing
T5=$W/d1256/runs_k32/PM_K32_1402.json
if [ $CHECK = 1 ]; then ORGANISM_PARENT=$W/run-2573cde09/experiments quiet $PY -B "$HERE/judge_1269.py" teeth_static "$T5" | tail -1
else
  ORGANISM_PARENT=$W/run-2573cde09/experiments quiet $PY -B "$HERE/judge_1269.py" teeth_static "$T5" > "$SM/tc5.txt" 2>&1
  [ "$(tail -1 "$SM/tc5.txt")" = "T-C5 HOLDS" ] || stops "T-C5 does not hold (see $SM/tc5.txt)"
fi
if [ $CHECK = 1 ]; then
  echo "EXACT {$XE}"; echo "PACEMAKER {$XP}"; echo "seeds $SEEDS; output folder $D"
  echo "runs execute from $PMS; the new measure and the judge from $NEW"
  echo "workers now $(mine)"; echo "T-C0 and T-C3 hold (the last lines of T-C2 and T-C5 are above)"; exit 0
fi
[ -s "$D/snapshot.txt" ] || echo "$SNAP" > "$D/snapshot.txt"
say "T-C0, T-C3, T-C2 and T-C5 hold; 11.269 starts from $SNAP (runs from run-2573cde09)"
say "driver $0"
# stage 1: the two K-world smokes of 11.256 again; T-C1 and T-C4
kworld "$SM" KS_exact 105 8 8 "$XE" 0
kworld "$SM" KS_pm 105 8 8 "$XP" 1
wait
repair_pgo "$SM" KS_exact; repair_pgo "$SM" KS_pm
finished "$SM" KS_exact 0 || stops "KS_exact did not finish (see $SM/KS_exact.log)"
finished "$SM" KS_pm 1 || stops "KS_pm did not finish (see $SM/KS_pm.log)"
quiet $PY -B "$HERE/same_k.py" "$W/run-2573cde09/experiments" "$REF/smoke/KS_exact" "$SM/KS_exact" "$REF/smoke/KS_pm" "$SM/KS_pm" > "$SM/tc1.txt" 2>&1
[ "$(tail -1 "$SM/tc1.txt")" = "T-C1 HOLDS" ] || stops "T-C1 does not hold (the smokes are not 11.256's, bit for bit; see $SM/tc1.txt)"
quiet $PY -B "$HERE/judge_1269.py" teeth "$SM/KS_exact.json" "$SM/KS_pm.json" > "$SM/tc4.txt" 2>&1
[ "$(tail -1 "$SM/tc4.txt")" = "T-C4 HOLDS" ] || stops "T-C4 does not hold (the new clause passes an organism trained for eight per combination; see $SM/tc4.txt)"
say "T-C1 and T-C4 hold: the batch starts"
# stage 2: the eight runs
for s in $SEEDS; do
  for n in RE_K32_$s RP_K32_$s; do
    pm=0; [ "${n:0:2}" = RP ] && pm=1
    repair_pgo "$KO" "$n"
    [ -e "$KO/$n.json" ] && { finished "$KO" "$n" $pm || stops "$KO/$n.json exists without all its outputs: delete $KO/$n.* by hand, then start again"; }
  done
done
for s in $SEEDS; do kworld "$KO" RE_K32_$s $s 32 512 "$XE" 0; kworld "$KO" RP_K32_$s $s 32 512 "$XP" 1; done
wait
for s in $SEEDS; do repair_pgo "$KO" RE_K32_$s; repair_pgo "$KO" RP_K32_$s; done
for s in $SEEDS; do
  finished "$KO" RE_K32_$s 0 || stops "RE_K32_$s did not finish (see $KO/RE_K32_$s.log)"
  finished "$KO" RP_K32_$s 1 || stops "RP_K32_$s did not finish (see $KO/RP_K32_$s.log)"
done
say "11.269 done"
