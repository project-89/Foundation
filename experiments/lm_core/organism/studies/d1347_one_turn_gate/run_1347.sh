#!/bin/bash
# 11.347 (DESIGN 11.347): THE GATE'S RUNGS WITH THE FURTHER WINDOWS TIMED INSIDE THE TURN (`one_turn`).
#   usage: run_1347.sh run-<commit> [check]      (run-<commit>: the snapshot of the commit that carries 11.347)
# Every run executes the code of that one snapshot. Two arms on the Gate's seeds 101 to 104, life and controls:
#   PM64  the pacemaker's Gate configuration, read from the stored lives of 11.267 (foundation-runs/d1256/gate_p)
#   PT64  that configuration plus exactly "one_turn": true
# Stages:
#   0  start-of-run checks: the snapshot and every file used later; the Gate's code is the bridge snapshot's byte for
#      byte (gate.py, run_experiments.py, worlds.py: run-48957fc51, as 11.256 pinned it); the organism and the clock are
#      the code 11.343 tested (organism.py, pacemaker.py: run-bd0b9c0ff); the borrowed tools are that snapshot's
#      (pm_report.py, turn_report.py, judge_c6s.py, judge_c6k.py); the stored lives, controls and smoke are there (their
#      SHA-256 is written down); no worker is running; G-C0 at the source (the eight stored records hold one
#      configuration, without one_turn; the two configuration files are written from it). With "check" the driver
#      prints the arm's added key and the worker count and stops here.
#   1  G-C2 (the comparison tool on stored records, and on a stored life against copies of itself with one nested
#      number moved by its last digit and with one nested key removed: 11.348). The stored Gate smoke of 11.256 (PM64, seed 101, 4 presentations
#      a cue, 2 evaluation presentations) made again through gate_turn.py: it must be the stored record field for field
#      (an early G-C1, on the smoke). The arm's smoke: PT64 on seed 105, the same short counts, life and controls, its
#      score and its reports; judge_1347.py smoke must end "G-C3 HOLDS". No rung is read.
#   2  the sixteen jobs (two arms, life and controls, seeds 101 to 104), at most eight at once; the reports of each
#      life; each arm's score by the Gate's own --score, one block a seed.
# Final line "11.347 done". Any line ending in "stops" means a control failed and nothing is concluded.
# Amended by 11.348 before any run: every module of the organism is pinned, not only organism.py and pacemaker.py; the
# kernel and noise switches are unset; one driver at a time (a lock folder); a life's reports are removed before they
# are written again and a failing report tool stops the driver; G-C2 has two more comparisons; the SHA list holds
# G-C2's file. A job that crashes before its record exists is run again from scratch on a restart (the runs are
# deterministic, so this is not a re-seed); a record without a clean end stops the driver.
# The driver prints no rung and no accuracy.
# Launch (from foundation-runs):
#   mkdir -p d1347; nohup bash run-<commit>/experiments/lm_core/organism/studies/d1347_one_turn_gate/run_1347.sh run-<commit> >> d1347/run_1347.log 2>&1 &
#   echo $! > d1347/driver.pid      and beside it: power_guard.sh <this PID>
# Judge once, after "11.347 done":
#   $PY -B <snapshot studies>/d1347_one_turn_gate/judge_1347.py lines /Users/parzival/workspace/foundation-runs/d1347 > d1347/judge_lines.txt
unset PROBE_CERT TURN_EVAL_PER_COMBO PROBE_FINAL_PKL ORGANISM_KERNEL ORGANISM_NOISE
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16 PYTHONDONTWRITEBYTECODE=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SNAP=${1:?usage: run_1347.sh run-<commit> [check]}
CHECK=0; [ "$2" = check ] && CHECK=1
W=/Users/parzival/workspace/foundation-runs
D=$W/d1347; SM=$D/smoke; GT=$D/gate_t; GR=$D/gate_ref
SO=$W/$SNAP/experiments/lm_core/organism                   # this test's snapshot: everything that runs
S=$SO/studies
BRO=$W/run-48957fc51/experiments/lm_core/organism          # the bridge's snapshot: the Gate's code is pinned to it (11.256)
T43=$W/run-bd0b9c0ff/experiments/lm_core/organism          # the snapshot 11.343 ran: the organism and the clock it tested
STORED=$W/d1256/gate_p; STSM=$W/d1256/smoke/gate_smoke; EXACT=$W/d1235/gate_e
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
SEEDS="101 102 103 104"
ARM=PT64; REF=PM64
GATE=../d1347_one_turn_gate/gate_turn.py
orgs() { echo $(( $(pgrep -f "^$PY (-u )?(-B )?([^ ]*/)?(probe_trace|probe_trace2|run_probe|run_turn|run_stream|curriculum_world|gate_turn)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (-B )?(\.\./[a-z0-9_]+/)?(history_world|history_world_long|history_world_long64|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) + $(pgrep -f "^$PY -u ([^ ]*/)?(replay|key_step)\.py" | wc -l) )); }
lattice() { echo $(( $(pgrep -f "lattice_kernel (static|hebb|hebbfloor) " | wc -l) + $(pgrep -f "form_hebb2\.py (static|plain|budget|hebb|hebbfloor) " | wc -l) )); }
mine() { echo $(( $(orgs) + $(lattice) )); }
slot() { until [ "$(mine)" -lt "$1" ]; do sleep 20; done; }
say() { echo "$(date '+%F %T') $*"; }
quiet() { OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 nice -n 10 "$@"; }
stops() { say "$*: stops"; exit 1; }
note() { if [ $CHECK = 1 ]; then echo "$2"; else echo "$2" > "$SM/$1"; fi; }
file_of() { echo "$1/$2_R64_W64_$3_$4.json"; }             # FOLDER NAME PART SEED: the Gate's own result file name
job() {   # CAP FOLDER NAME CONFIG PART SEED [PER_CUE EVAL_REPS]: one job of the Gate in the background
  local cap=$1 o=$2 n=$3 cfg=$4 part=$5 s=$6
  [ -e "$(file_of "$o" "$n" "$part" "$s")" ] && { say "$n $part $s exists: skipped"; return; }
  slot "$cap"; say "$n $part $s"
  ( cd "$S/d385_fcx_claims" || exit 1
    $PY -B $GATE "$n" "$cfg" "$part" "$s" "$o" $7 $8 > "$o/${n}_${part}_$s.log" 2>&1
    rc=$?
    echo $rc > "$o/${n}_${part}_$s.rc"
    say "$n $part $s done rc $rc" ) &
  sleep 5
}
reports() {   # FOLDER NAME SEED: the pacemaker's report and the turn's report of a life's organism (passive)
  local f; f=$(file_of "$1" "$2" life "$3")
  [ -s "$f.final.pkl" ] || return 1
  mkdir -p "$1/reports"
  rm -f "$1/reports/$2_life_$3.pm.json" "$1/reports/$2_life_$3.turn.json"      # never an earlier life's report (11.348)
  quiet $PY -B "$S/d1256_pacemaker_test/pm_report.py" "$S" "$f.final.pkl" "$1/reports/$2_life_$3.pm.json" >> "$1/reports/$2_life_$3.log" 2>&1 || return 1
  quiet $PY -B "$S/d1343_one_turn/turn_report.py" "$S" "$f.final.pkl" "$1/reports/$2_life_$3.turn.json" >> "$1/reports/$2_life_$3.log" 2>&1 || return 1
  [ -s "$1/reports/$2_life_$3.pm.json" ] && [ -s "$1/reports/$2_life_$3.turn.json" ]
}
score() {   # FOLDER NAME CONFIG OUT_FILE SEEDS [PER_CUE EVAL_REPS]: the Gate's own scores, one block a seed (as 11.256's gate_score)
  local cj; cj=$(quiet $PY -B -c "import json, sys; print(json.dumps({sys.argv[1]: json.load(open(sys.argv[2]))}))" "$2" "$3") || return 1
  ( cd "$S/d385_fcx_claims" || exit 1
    for s in $5; do echo "== $2 $s"; quiet $PY -B ../../run_experiments.py --config-json "$cj" --score --configs "$2" --seeds $s ${6:+--per-cue $6} ${7:+--eval-reps $7} --out "$1" || exit 1; done > "$4" 2>&1 )
}
# stage 0: start-of-run checks
[ "$HERE" = "$S/d1347_one_turn_gate" ] || stops "this driver is not the snapshot's own ($HERE)"
for d in d385_fcx_claims d1213_law d1215_homeostasis d1256_pacemaker_test d1343_one_turn d1347_one_turn_gate; do [ -d "$S/$d" ] || stops "$S/$d is missing"; done
for f in gate.py run_experiments.py worlds.py; do cmp -s "$SO/$f" "$BRO/$f" || stops "organism/$f is not the bridge snapshot's (the Gate's code is pinned)"; done
for f in "$SO"/*.py; do cmp -s "$f" "$T43/$(basename "$f")" || stops "organism/$(basename "$f") is not the one 11.343 ran (run-bd0b9c0ff)"; done
[ "$(ls "$SO"/*.py | wc -l)" -eq "$(ls "$T43"/*.py | wc -l)" ] || stops "the organism's modules are not the set 11.343 ran"
for f in organism.py pacemaker.py studies/d385_fcx_claims/decision_d385.json studies/d1256_pacemaker_test/pm_report.py studies/d1343_one_turn/turn_report.py studies/d1215_homeostasis/judge_c6s.py studies/d1213_law/judge_c6k.py studies/d1213_law/run_probe.py; do
  cmp -s "$SO/$f" "$T43/$f" || stops "organism/$f is not the one 11.343 ran (run-bd0b9c0ff)"
done
for f in gate_turn.py same_gate.py judge_1347.py; do [ -s "$S/d1347_one_turn_gate/$f" ] || stops "$f is missing"; done
for s in $SEEDS; do for p in life controls; do [ -s "$(file_of "$STORED" $REF $p $s)" ] || stops "the stored $(file_of "$STORED" $REF $p $s) is missing"; done; done
for p in life controls; do [ -s "$(file_of "$STSM" $REF $p 101)" ] || stops "the stored smoke $(file_of "$STSM" $REF $p 101) is missing"; done
[ -s "$(file_of "$EXACT" FCXP0KSE life 101)" ] || stops "the exact cycle's stored life (for G-C2) is missing"
[ $CHECK = 1 ] || mkdir -p "$SM" "$GT" "$GR" "$SM/gate_smoke" "$SM/gate_ref_smoke"
if [ $CHECK = 0 ]; then
  mkdir "$D/lock" 2>/dev/null || stops "another driver holds $D/lock (if none is alive, remove the folder by hand)"
  trap 'rmdir "$D/lock" 2>/dev/null' EXIT
fi
if [ $CHECK = 0 ] && [ ! -e "$SM/started.txt" ]; then [ "$(mine)" -eq 0 ] || stops "a worker is running at the start"; fi
if [ $CHECK = 0 ]; then [ -z "$(pgrep -f "^$PY .*$D/" | head -1)" ] || stops "a run of an earlier start of this test is still alive: wait for it to end, then start again"; fi
# G-C0 at the source: one stored configuration, without one_turn; the two configuration files
CFG=$D; [ $CHECK = 1 ] && CFG=-          # with "check" nothing is written
quiet $PY -B -c "
import json, sys
stored, smoke, out = sys.argv[1:4]
recs = [json.load(open(f'{stored}/PM64_R64_W64_{p}_{s}.json')) for s in (101, 102, 103, 104) for p in ('life', 'controls')]
recs += [json.load(open(f'{smoke}/PM64_R64_W64_{p}_101.json')) for p in ('life', 'controls')]
base = recs[0]['config']
assert all(r['config'] == base and r['name'] == 'PM64' for r in recs), 'the stored records do not hold one configuration'
assert all(r['per_cue'] == 96 and r['eval_reps'] == 24 for r in recs[:8]) and all(r['per_cue'] == 4 and r['eval_reps'] == 2 for r in recs[8:])
assert base.get('cycle') == 'exact' and base.get('pacemaker') == 64 and type(base['pacemaker']) is int
assert not any(k in base for k in ('one_turn', 'pacemaker_noise', 'noise_tag'))
arm = dict(base, one_turn=True)
assert {k: v for k, v in arm.items() if k != 'one_turn'} == base and arm['one_turn'] is True and len(arm) == len(base) + 1
print('the arm adds', {k: v for k, v in arm.items() if k not in base}, 'to the', len(base), 'keys of the stored configuration')
if out != '-':
    json.dump(base, open(f'{out}/pm64.json', 'w'))
    json.dump(arm, open(f'{out}/pt64.json', 'w'))
" "$STORED" "$STSM" "$CFG" || { note gc0.txt "G-C0 FAILS"; stops "the configurations are not the stored one and the stored one plus one_turn (G-C0)"; }
note gc0.txt "G-C0 HOLDS at the source"
[ -z "$(find "$W" -maxdepth 5 -path "$W/run-*" -prune -o -name "${ARM}_R64_*" -not -path "$D/*" -print 2>/dev/null | head -1)" ] || stops "a file named ${ARM}_R64_* exists outside $D"
if [ $CHECK = 1 ]; then
  echo "workers now: organism $(orgs), lattice $(lattice)"; echo "check ends (nothing written in $D)"; exit 0
fi
[ -e "$SM/started.txt" ] || date '+%F %T' > "$SM/started.txt"
[ -e "$SM/ref_sha256.txt" ] || ( cd "$W/d1256" && shasum -a 256 gate_p/PM64_R64_W64_*.json gate_p_score.txt smoke/gate_smoke/PM64_R64_W64_*.json ../d1235/gate_e/FCXP0KSE_R64_W64_life_101.json ) > "$SM/ref_sha256.txt"
say "G-C0 holds at the source; the Gate's code is the bridge's and the organism is the one 11.343 ran; 11.347 starts from $SNAP"
# stage 1: G-C2, the stored smoke made again, the arm's smoke
{ quiet $PY -B "$HERE/same_gate.py" "$(file_of "$STORED" $REF life 101)" "$(file_of "$STORED" $REF life 101)" | head -1
  quiet $PY -B "$HERE/same_gate.py" "$(file_of "$STORED" $REF life 101)" "$(file_of "$EXACT" FCXP0KSE life 101)" | head -1
  quiet $PY -B -c "
import json, math, sys
x = json.load(open(sys.argv[1]))
v = x['routing']['leak']['train']['own_mean']
x['routing']['leak']['train']['own_mean'] = math.nextafter(v, math.inf)
json.dump(x, open(sys.argv[2] + '/gc2_last_digit.json', 'w'), indent=1)
x = json.load(open(sys.argv[1]))
del x['routing']['address']['avoid_writes']
json.dump(x, open(sys.argv[2] + '/gc2_key_removed.json', 'w'), indent=1)
" "$(file_of "$STORED" $REF life 101)" "$SM"
  quiet $PY -B "$HERE/same_gate.py" "$(file_of "$STORED" $REF life 101)" "$SM/gc2_last_digit.json" | head -1
  quiet $PY -B "$HERE/same_gate.py" "$(file_of "$STORED" $REF life 101)" "$SM/gc2_key_removed.json" | head -1; } > "$SM/gc2.txt" 2>&1
[ "$(tr '\n' ' ' < "$SM/gc2.txt")" = "same different different different " ] || stops "the comparison tool does not say same of a record against itself and different of the three pairs known to differ (G-C2; see $SM/gc2.txt)"
say "G-C2 holds"
for p in life controls; do job 8 "$SM/gate_ref_smoke" $REF "$D/pm64.json" $p 101 4 2; done
for p in life controls; do job 8 "$SM/gate_smoke" $ARM "$D/pt64.json" $p 105 4 2; done
wait
: > "$SM/gc1s.txt"
for p in life controls; do
  [ "$(cat "$SM/gate_ref_smoke/${REF}_${p}_101.rc" 2>/dev/null)" = 0 ] || stops "the stored smoke made again did not finish ($p; see $SM/gate_ref_smoke)"
  echo "$p: $(quiet $PY -B "$HERE/same_gate.py" "$(file_of "$STSM" $REF $p 101)" "$(file_of "$SM/gate_ref_smoke" $REF $p 101)" | tr '\n' ' ')" >> "$SM/gc1s.txt"
done
[ "$(grep -c ': same $' "$SM/gc1s.txt")" -eq 2 ] || stops "the code at its defaults does not make the stored Gate smoke again (see $SM/gc1s.txt)"
say "the stored smoke is made again field for field"
rcl=$(cat "$SM/gate_smoke/${ARM}_life_105.rc" 2>/dev/null); rcc=$(cat "$SM/gate_smoke/${ARM}_controls_105.rc" 2>/dev/null)
score "$SM/gate_smoke" $ARM "$D/pt64.json" "$SM/gate_smoke_score.txt" 105 4 2; rcs=$?
echo "life $rcl controls $rcc score $rcs" > "$SM/gate_smoke.rc"
reports "$SM/gate_smoke" $ARM 105 || stops "the smoke's reports were not written (G-C3; see $SM/gate_smoke/reports)"
quiet $PY -B "$HERE/judge_1347.py" smoke "$D" > "$SM/gc3.txt" 2>&1
[ "$(tail -1 "$SM/gc3.txt")" = "G-C3 HOLDS" ] || stops "G-C3 does not hold (see $SM/gc3.txt)"
say "G-C3 holds: the batch starts"
# stage 2: the sixteen jobs, the reports, the scores
for s in $SEEDS; do for p in life controls; do
  for pair in "$GT $ARM" "$GR $REF"; do set -- $pair
    f=$(file_of "$1" "$2" $p $s)
    if [ -e "$f" ]; then { [ "$(cat "$1/${2}_${p}_$s.rc" 2>/dev/null)" = 0 ] && { [ $p != life ] || [ -s "$f.final.pkl" ]; }; } || stops "$f exists without a clean end: move $1/${2}_R64_W64_${p}_$s.* and its .rc away by hand, then start again"; fi
  done
done; done
for s in $SEEDS; do
  job 8 "$GT" $ARM "$D/pt64.json" life $s
  job 8 "$GR" $REF "$D/pm64.json" life $s
done
for s in $SEEDS; do
  job 8 "$GT" $ARM "$D/pt64.json" controls $s
  job 8 "$GR" $REF "$D/pm64.json" controls $s
done
wait
for s in $SEEDS; do for p in life controls; do
  [ "$(cat "$GT/${ARM}_${p}_$s.rc" 2>/dev/null)" = 0 ] && [ -s "$(file_of "$GT" $ARM $p $s)" ] || stops "$ARM $p $s did not finish (see $GT/${ARM}_${p}_$s.log)"
  [ "$(cat "$GR/${REF}_${p}_$s.rc" 2>/dev/null)" = 0 ] && [ -s "$(file_of "$GR" $REF $p $s)" ] || stops "$REF $p $s did not finish (see $GR/${REF}_${p}_$s.log)"
done; done
for s in $SEEDS; do
  reports "$GT" $ARM $s || stops "the reports of $ARM life $s were not written (see $GT/reports)"
  reports "$GR" $REF $s || stops "the reports of $REF life $s were not written (see $GR/reports)"
done
score "$GT" $ARM "$D/pt64.json" "$D/gate_t_score.txt" "$SEEDS" || stops "the Gate's score of the arm returned non-zero (see $D/gate_t_score.txt)"
score "$GR" $REF "$D/pm64.json" "$D/gate_ref_score.txt" "$SEEDS" || stops "the Gate's score of the reference returned non-zero (see $D/gate_ref_score.txt)"
( cd "$W/d1256" && shasum -a 256 -c "$SM/ref_sha256.txt" > "$SM/ref_sha256_end.txt" 2>&1 ) || stops "a stored reference file changed during the test (see $SM/ref_sha256_end.txt)"
say "11.347 done"
