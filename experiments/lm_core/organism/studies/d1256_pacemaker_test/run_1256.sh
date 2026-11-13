#!/bin/bash
# 11.256 (as amended): CONTINUOUS OPERATION, STEP 3: LEARNING UNDER THE PACEMAKER. PM64 (env UNITS=128: PM128, folder d1256_128) = FCXP0KSE (FCXP0KS on cycle "exact") + "pacemaker": 64,
# against itself on the exact cycle (the bridge's six 32-back runs, four K = 32 runs and Gate, judged in 11.248, are the
# reference and are not run again). Derived from run_1235.sh (the bridge's driver), run_128.sh (the rung's) and d1247's smoke.
# Stages, each launch waiting for a free slot under the cap of 8 organism workers (mine(), as the bridge's driver counts them):
#   0  start-of-run checks: the snapshots, every file used later, P-C1c (the probe and certificate code, and the other
#      instruments this driver reads, are the ladder's / the bridge's snapshot's byte for byte), and at a real start:
#      the line "11.244 done" in d1244/run_1244.log, and no organism worker running (mine = 0).
#   1  P-C0, configurations: the ladder's file byte for byte; exact = it + exactly cycle "exact"; PM64 = exact + exactly
#      pacemaker 64; the twin = PM64 + exactly pacemaker_noise false; the same for the Gate's configuration.
#   2  the short runs (seed 105): A_old (ladder snapshot run-4d4a32cce), A_new (this snapshot), as built; E_old (the
#      bridge's snapshot run-48957fc51), E_new, exact; S_twin, S_pm (PM64 with the noise off, PM64): all 4 back, 6 per
#      combination; S32_pm: PM64 at 32 back, 2 per combination, checkpoint 1, trained organism and NO certificate, through the
#      rung's smoke probe (d1247_rung128/run_probe.py); KS_exact, KS_pm:
#      the K = 8 world, 8 per combination, traced. After each PM run with a trained organism: pm_report.py -> NAME.pm.json.
#      P-C1 (A and E twins, bit for bit), P-C2 (S_twin = E_new), P-C2b (S_pm differs from E_new), P-C3 + P-C4 (judge_1256.py smoke).
#   3  the batch: the Gate (arm PM64, seeds 101-104, counts 2 workers), the six PM32 runs (seeds 105, 106; noise paths 0, 1,
#      2; 32 back to 256 per combination; checkpoints 24, 48, 96, 160; trained organism, NO certificate), then the four
#      PM_K32 runs (1401-1404, 512 per combination, traced) as slots free; pm_report.py after each run.
#   4  wait for every run; every output present; "11.256 done".
# The driver stops at the first control that does not hold, and for a set-up fault, each with its own "stops" line. It
# prints no accuracy: nothing is read on a part.
# usage: run_1256.sh run-<commit> [check]   (the snapshot's folder name under foundation-runs; "check" runs the static
#        parts only, prints the configurations and the worker count, and writes nothing)
# Launch (from foundation-runs), only after 11.244's driver has printed "11.244 done" and nothing else runs:
#   mkdir -p d1256; nohup bash run-<commit>/experiments/lm_core/organism/studies/d1256_pacemaker_test/run_1256.sh run-<commit> > d1256/run_1256.log 2>&1 &
#   and beside it: power_guard.sh <this PID>
# Judge once, after "11.256 done":  $PY <studies>/d1256_pacemaker_test/judge_1256.py lines d1256 > d1256/judge_lines.txt
unset PROBE_CERT   # no certificate is measured on a pacemaker organism in this test (11.256, corrected)
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16 PYTHONDONTWRITEBYTECODE=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SNAP=${1:?usage: run_1256.sh run-<commit> [check]}
CHECK=0; [ "$2" = check ] && CHECK=1
W=/Users/parzival/workspace/foundation-runs
UNITS=${UNITS:-64}                                            # the pacemaker's size: 64 (the test) or 128 (the named fallback)
case "$UNITS" in 64) D=$W/d1256;; 128) D=$W/d1256_128;; *) echo "UNITS must be 64 or 128: stops"; exit 1;; esac
ARM=PM$UNITS                                                  # the arm's name (the Gate's configuration name and files)
OUT=$D/runs; SM=$D/smoke; KO=$D/runs_k32; GP=$D/gate_p
ST=$W/$SNAP/experiments/lm_core/organism/studies
OLD=$W/run-4d4a32cce/experiments/lm_core/organism/studies    # the ladder's snapshot
BR=$W/run-48957fc51/experiments/lm_core/organism/studies     # the bridge's snapshot (exact, no pacemaker code)
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)           # this script's own folder (the snapshot's d1256_pacemaker_test)
mine() { echo $(( $(pgrep -f "^$PY (-u )?([^ ]*/)?(probe_trace|probe_trace2|run_probe|curriculum_world)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|history_world_long|history_world_long64|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) + $(pgrep -f "^$PY -u ([^ ]*/)?(replay|key_step)\.py" | wc -l) )); }
gate_rc_ok() { [ ! -s "$D/gate_p.rc" ] || [ "$(cat "$D/gate_p.rc")" = 0 ]; }
slot() { gate_rc_ok || stops "the Gate returned non-zero (see $D/gate_p.log)"; until [ "$(mine)" -lt 8 ]; do sleep 20; done; gate_rc_ok || stops "the Gate returned non-zero (see $D/gate_p.log)"; }
say() { echo "$(date '+%F %T') $*"; }
quiet() { OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 nice -n 10 "$@"; }   # passive work: niced, one thread
stops() { say "$*: stops"; exit 1; }
note() { if [ $CHECK = 1 ]; then echo "$2"; else echo "$2" > "$SM/$1"; fi; }   # a control's verdict, kept for the judge
pmrep() {   # STUDIES OUTDIR NAME: the pacemaker's report beside a trained organism (passive; niced, one thread)
  [ -s "$2/$3.final.pkl" ] && quiet $PY -B "$HERE/pm_report.py" "$1" "$2/$3.final.pkl" "$2/$3.pm.json" >> "$2/$3.log" 2>&1
}
probe() {   # WAITER STUDIES SCRIPT OUTDIR NAME SEED DEPTH PER_COMBO CONFIG CHECKPOINTS PM: one probe run in the background,
            # always with the trained organism (PROBE_FINAL_PKL) and never with the certificate (it cannot run on a
            # pacemaker organism); with PM 1 the pacemaker's report after it
  local wt=$1 st=$2 sc=$3 o=$4 n=$5 s=$6 d=$7 p=$8 x=$9 ck=${10} pm=${11}
  [ -e "$o/$n.json" ] && { say "$n exists: skipped"; return; }
  $wt; say "$n"
  ( cd "$st/d388_vocab" || exit 1
    export PROBE_FINAL_PKL=$o/$n.final.pkl
    if [ -n "$ck" ]; then $PY "$sc" $s 8 $d "$o/$n.json" $p "{$x}" "$ck" > "$o/$n.log" 2>&1
    else $PY "$sc" $s 8 $d "$o/$n.json" $p "{$x}" > "$o/$n.log" 2>&1; fi
    rc=$?
    [ "$pm" = 1 ] && pmrep "$st" "$o" "$n"
    say "$n done rc $rc" ) &
  sleep 30
}
kworld() {   # OUTDIR NAME SEED K PER_COMBO CONFIG PM: the K-context world with the traced probe, then its measures
  local o=$1 n=$2 s=$3 k=$4 p=$5 x=$6 pm=$7
  [ -e "$o/$n.json" ] && { say "$n exists: skipped"; return; }
  slot; say "$n"
  ( cd "$ST/d385_fcx_claims" || exit 1
    PROBE_FINAL_PKL=$o/$n.final.pkl $PY ../d1215_k32/run_probe.py $s $k "$o/$n.json" $p "{$x}" > "$o/$n.log" 2>&1
    rc=$?
    $PY ../d1215_k32/race_k32.py "$o/$n.json" >> "$o/$n.log" 2>&1
    rc2=$?
    [ "$pm" = 1 ] && pmrep "$ST" "$o" "$n"
    say "$n done rc $rc, its measures rc $rc2" ) &
  sleep 30
}
gate_cj() {   # NAME EXTRA_KEYS: the Gate's config, built as run_1215s.sh and run_1235.sh built it (the snapshot's own files)
  local EXTRA BASE CORE
  EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('../d385_fcx_claims/decision_d385.json'))['extra'])[1:-1])")
  BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
  CORE=$(grep "^CORE=" ../d381_xpsr_claims/run_d381.sh | sed "s/^CORE='//; s/'$//")
  echo "{\"$1\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $BASE, $EXTRA, \"read_pool_prior\": 0.0, \"adapt_clock\": 0.3333333333333333, \"count_births\": true, \"in_use_source\": \"trace\", $2}}"
}
gate_score() {   # the Gate's scores, one block a seed, each headed by the arm's name
  ( cd "$ST/d385_fcx_claims" || exit 1
    for s in 101 102 103 104; do echo "== $ARM $s"; $PY ../../run_experiments.py --config-json "$CJP" --score --configs $ARM --seeds $s --out "$GP"; done > "$D/gate_p_score.txt" 2>&1 )
}
gate_files() { ls "$GP" 2>/dev/null | grep -Ec "^${ARM}_R64_W64_(life|controls)_10[1-4]\.json$"; }   # a .json.tmp is not a finished file
gate() {   # the Gate on the arm (life and controls, seeds 101-104; counted as 2 workers), then its scores
  if [ "$(gate_files)" -eq 8 ]; then
    [ "$(grep -c "^== $ARM 10[1-4]$" "$D/gate_p_score.txt" 2>/dev/null)" -eq 4 ] && { say "the Gate exists: skipped"; return; }
    say "the Gate's eight files exist; scoring"; gate_score; return
  fi
  rm -f "$D/gate_p.rc"
  until [ "$(mine)" -lt 7 ]; do sleep 20; done; say "the Gate ($ARM; 101-104; 2 workers)"
  ( cd "$ST/d385_fcx_claims" || exit 1
    $PY ../../run_experiments.py --config-json "$CJP" --configs $ARM --parts life,controls --seeds 101,102,103,104 --workers 2 --out "$GP" > "$D/gate_p.log" 2>&1
    rc=$?
    gate_score; rc2=$?
    [ $rc -ne 0 ] || rc=$rc2
    echo $rc > "$D/gate_p.rc"
    say "the Gate done rc $rc" ) &
  sleep 30
}
gate_smoke() {   # S1: the Gate on seed 101, short (--per-cue 4 --eval-reps 2), life and controls; counted as 2 workers; no rung is read
  [ "$(cat "$SM/gate_smoke.rc" 2>/dev/null)" = "run 0 score 0" ] && { say "the Gate smoke exists: skipped"; return; }
  rm -rf "$SM/gate_smoke" "$SM/gate_smoke.rc"
  until [ "$(mine)" -lt 7 ]; do sleep 20; done; say "the Gate smoke ($ARM; seed 101; 2 workers)"
  ( cd "$ST/d385_fcx_claims" || exit 1
    $PY ../../run_experiments.py --config-json "$CJP" --configs $ARM --parts life,controls --seeds 101 --per-cue 4 --eval-reps 2 --workers 2 --out "$SM/gate_smoke" > "$SM/gate_smoke.log" 2>&1
    rc=$?
    $PY ../../run_experiments.py --config-json "$CJP" --score --configs $ARM --seeds 101 --per-cue 4 --eval-reps 2 --out "$SM/gate_smoke" > "$SM/gate_smoke_score.txt" 2>&1
    echo "run $rc score $?" > "$SM/gate_smoke.rc"
    say "the Gate smoke done rc $rc" ) &
  sleep 30
}
repair_pm() {   # STUDIES DIR NAME...: a finished run whose passive report is missing gets the report again, not a stop (S2)
  local st=$1 o=$2 n; shift 2
  for n in "$@"; do
    [ -s "$o/$n.json" ] && [ -s "$o/$n.final.pkl" ] && [ ! -s "$o/$n.pm.json" ] && { say "$n: the pacemaker's report is missing; writing it"; pmrep "$st" "$o" "$n"; }
  done
}
complete() {   # DIR NAME: every output of a 32-back run: the trained organism and the pacemaker's report (no certificate)
  [ -s "$1/$2.json" ] && [ -s "$1/$2.json.law.json" ] && [ -s "$1/$2.json.trace.npz" ] && [ -s "$1/$2.final.pkl" ] \
    && [ -s "$1/$2.pm.json" ]
}
# stage 0: start-of-run checks
[ -d "$ST/d388_vocab" ] && [ -d "$ST/d385_fcx_claims" ] && [ -d "$ST/d1213_law" ] && [ -d "$ST/d1215_homeostasis" ] && [ -d "$ST/d1215_k32" ] \
  && [ -d "$ST/d1233_keylever" ] && [ -d "$ST/d1225_replay" ] && [ -d "$ST/d1247_rung128" ] && [ -d "$OLD/d388_vocab" ] && [ -d "$BR/d388_vocab" ] \
  && [ -d "$HERE" ] || stops "a snapshot is missing"
for f in "$ST/d1213_law/run_probe.py" "$ST/d1213_law/judge_c6k.py" "$ST/d1213_law/judge_1214.py" "$ST/d1215_homeostasis/read_cert.py" \
  "$ST/d1215_homeostasis/judge_c6s.py" "$ST/d1215_k32/run_probe.py" "$ST/d1215_k32/race_k32.py" "$ST/d1215_k32/judge_pg.py" \
  "$ST/d1233_keylever/same_run.py" "$ST/d1225_replay/replay.py" "$ST/d1247_rung128/run_probe.py" "$ST/../pacemaker.py" \
  "$HERE/run_1256.sh" "$HERE/judge_1256.py" "$HERE/pm_report.py" "$HERE/twin_run.py" "$HERE/fcxp0ks_r128.json" \
  "$W/d1215/fcxp0ks_r128.json" "$OLD/d1213_law/run_probe.py" "$OLD/d1215_homeostasis/read_cert.py" \
  "$BR/d1213_law/run_probe.py" "$BR/d1233_keylever/same_run.py"; do
  [ -s "$f" ] || stops "$f is missing"
done
for n in BE32_105_t0 BE32_106_t2; do for e in .json .json.law.json; do
  [ -s "$W/d1235/runs/$n$e" ] || stops "d1235/runs/$n$e (the reference side) is missing"
done; done
# S3: the reviewed bytes. The organism and the clock are run-e26a50dc3's; the Gate's own code and its configuration sources are the bridge's snapshot's
SO=$W/$SNAP/experiments/lm_core/organism; E26=$W/run-e26a50dc3/experiments/lm_core/organism; BRO=$W/run-48957fc51/experiments/lm_core/organism
for f in pacemaker.py organism.py; do cmp -s "$E26/$f" "$SO/$f" || stops "organism/$f is not the reviewed one (run-e26a50dc3's)"; done
for f in gate.py run_experiments.py worlds.py studies/d385_fcx_claims/decision_d385.json studies/d381_xpsr_claims/run_d381.sh; do
  cmp -s "$BRO/$f" "$SO/$f" || stops "organism/$f is not the bridge snapshot's (the Gate's code and configuration sources are pinned)"
done
# S6: another driver alive (pid files, not pgrep: a driver's own subshells share its command line)
other_driver() {
  local dir f pid
  for dir in ${D1256_PIDDIRS:-$W/d1244 $W/d1247 $W/d1255}; do
    f=$dir/driver.pid; [ -s "$f" ] || continue
    pid=$(cat "$f")
    case "$pid" in ''|*[!0-9]*) continue;; esac
    if kill -0 "$pid" 2>/dev/null && ps -p "$pid" -o command= 2>/dev/null | grep -q 'run_[A-Za-z0-9_]*\.sh'; then echo "$f (PID $pid)"; return 0; fi
  done
  return 1
}
if [ $CHECK = 0 ]; then
  o=$(other_driver) && stops "another driver is alive: $o"
  [ "$HERE" = "$ST/d1256_pacemaker_test" ] || stops "this driver is not the snapshot's own ($HERE, not $ST/d1256_pacemaker_test)"
  grep -q "11.244 done" "$W/d1244/run_1244.log" 2>/dev/null || stops "11.244 has not printed \"11.244 done\""
  [ "$(mine)" -eq 0 ] || stops "organism workers are running (mine = $(mine)); two drivers are never started side by side"
  if [ -s "$D/snapshot.txt" ] && [ "$(cat "$D/snapshot.txt")" != "$SNAP" ]; then
    stops "d1256 holds outputs made from $(cat "$D/snapshot.txt"), not $SNAP: move d1256 aside first"
  fi
  ! pgrep -f "^$PY .*\.py .*$D/" > /dev/null \
    || stops "processes of an earlier start still write into d1256 (PIDs $(pgrep -f "^$PY .*\.py .*$D/" | tr '\n' ' ')): let them end first"
  mkdir -p "$OUT" "$SM" "$KO" "$GP"
  echo $$ > "$D/driver.pid"
else
  o=$(other_driver) && echo "note: another driver is alive ($o); a real start refuses that"
  echo "check mode: writes nothing; 11.244's line and the worker count at a real start are not tested here; HERE=$HERE"
  [ "$HERE" = "$ST/d1256_pacemaker_test" ] || echo "note: this script is not inside the snapshot's d1256_pacemaker_test (a real start refuses that)"
fi
# P-C1c: the probe and certificate code is the ladder's snapshot's, byte for byte (the short runs do not reach the checkpoint
# and certificate code, so no twin can show it); the other instruments this driver and judge read are the bridge's snapshot's
for f in d1213_law/run_probe.py d1215_homeostasis/read_cert.py; do
  cmp -s "$OLD/$f" "$ST/$f" || { note pc1c.txt "P-C1c FAILS"; stops "$f differs from the ladder's snapshot (P-C1c)"; }
done
for f in d1215_k32/run_probe.py d1215_k32/race_k32.py d1215_k32/judge_pg.py d1215_homeostasis/judge_c6s.py d1233_keylever/same_run.py d1225_replay/replay.py; do
  cmp -s "$BR/$f" "$ST/$f" || { note pc1c.txt "P-C1c FAILS"; stops "$f differs from the bridge's snapshot (P-C1c, the instruments the bridge ran)"; }
done
note pc1c.txt "P-C1c HOLDS"
# stage 1: P-C0
cmp -s "$HERE/fcxp0ks_r128.json" "$W/d1215/fcxp0ks_r128.json" || { note pc0.txt "P-C0 FAILS"; stops "the configuration is not the ladder's (P-C0)"; }
X=$(cat "$HERE/fcxp0ks_r128.json"); X=${X#\{}; X=${X%\}}
XE="$X, \"cycle\": \"exact\""
XP="$XE, \"pacemaker\": $UNITS"
XT="$XP, \"pacemaker_noise\": false"
cd "$ST/d388_vocab" || stops "no folder $ST/d388_vocab"
CJK=$(gate_cj FCXP0KS '"answer_bound": 2.0, "answer_bound_form": "gain", "answer_bound_power": 2')
CJE=$(gate_cj FCXP0KSE '"answer_bound": 2.0, "answer_bound_form": "gain", "answer_bound_power": 2, "cycle": "exact"')
CJP=$(gate_cj $ARM "\"answer_bound\": 2.0, \"answer_bound_form\": \"gain\", \"answer_bound_power\": 2, \"cycle\": \"exact\", \"pacemaker\": $UNITS")
CJT=$(gate_cj ${ARM}T "\"answer_bound\": 2.0, \"answer_bound_form\": \"gain\", \"answer_bound_power\": 2, \"cycle\": \"exact\", \"pacemaker\": $UNITS, \"pacemaker_noise\": false")
$PY -c "
import json, sys
units = int(sys.argv[9]); assert units in (64, 128), 'UNITS must be 64 or 128'
x, xe, xp, xt = (json.loads('{' + a + '}') for a in sys.argv[1:5])
k, e, p, t = (list(json.loads(a).values())[0] for a in sys.argv[5:9])
assert not any(key in x for key in ('cycle', 'pacemaker', 'pacemaker_noise', 'noise_tag')), 'the ladder configuration holds a cycle, pacemaker or noise_tag key'
assert not any(key in k for key in ('cycle', 'pacemaker', 'pacemaker_noise')), 'the Gate as built holds a cycle or pacemaker key'
assert xe == dict(x, cycle='exact'), 'the exact arm is not the ladder + cycle exact'
assert xp == dict(xe, pacemaker=units) and type(xp['pacemaker']) is int, 'the PM arm is not exact + pacemaker UNITS'
assert xt == dict(xp, pacemaker_noise=False), 'the twin is not PM64 + pacemaker_noise false'
assert e == dict(k, cycle='exact'), 'the Gate: exact is not as built + cycle exact'
assert p == dict(e, pacemaker=units) and type(p['pacemaker']) is int, 'the Gate: the PM arm is not exact + pacemaker UNITS'
assert t == dict(p, pacemaker_noise=False), 'the Gate: the twin is not PM64 + pacemaker_noise false'
assert k['answer_bound'] == 2.0 and k['answer_bound_form'] == 'gain' and k['read_pool_prior'] == 0.0 and k['in_use_source'] == 'trace'
assert x['registers'] == 128 and x['answer_bound'] == 2.0 and x['answer_bound_form'] == 'gain' and x['in_use_source'] == 'trace'
" "$X" "$XE" "$XP" "$XT" "$CJK" "$CJE" "$CJP" "$CJT" "$UNITS" || { note pc0.txt "P-C0 FAILS"; stops "bad configurations (P-C0)"; }
note pc0.txt "P-C0 HOLDS"
if [ $CHECK = 1 ]; then
  echo "AS BUILT {$X}"; echo "EXACT {$XE}"; echo "$ARM {$XP}"; echo "TWIN {$XT}"; echo "GATE ($ARM) $CJP"; echo "output folder $D"
  echo "workers now $(mine)"; echo "P-C1c and P-C0 hold"; exit 0
fi
[ -s "$D/snapshot.txt" ] || echo "$SNAP" > "$D/snapshot.txt"
say "P-C1c and P-C0 hold; 11.256 starts from $SNAP"
# stage 2: the short runs, the Gate smoke, then P-C1, P-C2, P-C2b, P-C3 and P-C4
repair_pm "$ST" "$SM" S_twin S_pm S32_pm KS_pm      # S2: a finished run without its report gets the report again
for n in A_old A_new E_old E_new S_twin S_pm S32_pm; do      # N4: the four files of a law probe
  [ -e "$SM/$n.json" ] && { [ -s "$SM/$n.json.law.json" ] && [ -s "$SM/$n.json.trace.npz" ] && [ -s "$SM/$n.final.pkl" ] \
    || stops "$SM/$n.json exists without its other outputs: delete $SM/$n.* by hand, then start again"; }
done
for n in KS_exact KS_pm; do      # and of the K-world probe
  [ -e "$SM/$n.json" ] && { [ -s "$SM/$n.json.pg.json" ] && [ -s "$SM/$n.json.probe.json" ] && [ -s "$SM/$n.json.trace.npz" ] && [ -s "$SM/$n.final.pkl" ] \
    || stops "$SM/$n.json exists without its other outputs: delete $SM/$n.* by hand, then start again"; }
done
[ -e "$SM/S32_pm.json" ] && { complete "$SM" S32_pm || stops "$SM/S32_pm.json exists without all its outputs: delete $SM/S32_pm.* by hand, then start again"; }
LAW=../d1213_law/run_probe.py
gate_smoke
probe slot "$OLD" $LAW "$SM" A_old 105 4 6 "$X" "" 0
probe slot "$ST" $LAW "$SM" A_new 105 4 6 "$X" "" 0
probe slot "$BR" $LAW "$SM" E_old 105 4 6 "$XE" "" 0
probe slot "$ST" $LAW "$SM" E_new 105 4 6 "$XE" "" 0
probe slot "$ST" $LAW "$SM" S_twin 105 4 6 "$XT" "" 1
probe slot "$ST" $LAW "$SM" S_pm 105 4 6 "$XP" "" 1
probe slot "$ST" ../d1247_rung128/run_probe.py "$SM" S32_pm 105 32 2 "$XP" 1 1
kworld "$SM" KS_exact 105 8 8 "$XE" 0
kworld "$SM" KS_pm 105 8 8 "$XP" 1
wait
for n in A_old A_new E_old E_new S_twin S_pm KS_exact KS_pm; do
  [ -s "$SM/$n.json" ] && [ -s "$SM/$n.final.pkl" ] || stops "$n did not finish (see $SM/$n.log)"
done
for n in S_twin S_pm KS_pm; do [ -s "$SM/$n.pm.json" ] || stops "$n has no pacemaker report (see $SM/$n.log)"; done
complete "$SM" S32_pm || stops "S32_pm did not finish with its trained organism and report (see $SM/S32_pm.log): P-C4 does not hold"
[ "$(cat "$SM/gate_smoke.rc" 2>/dev/null)" = "run 0 score 0" ] || stops "the Gate smoke did not finish cleanly (see $SM/gate_smoke.log): P-C4 does not hold"
cd "$ST/d388_vocab" || stops "no folder $ST/d388_vocab"
quiet $PY "$ST/d1233_keylever/same_run.py" "$ST" "$SM" A_old "$SM" A_new > "$SM/pc1a.txt" 2>&1
[ "$(tail -1 "$SM/pc1a.txt")" = "K-C1 HOLDS" ] || stops "P-C1 does not hold (as built, this snapshot is not the ladder's code)"
quiet $PY "$ST/d1233_keylever/same_run.py" "$ST" "$SM" E_old "$SM" E_new > "$SM/pc1e.txt" 2>&1
[ "$(tail -1 "$SM/pc1e.txt")" = "K-C1 HOLDS" ] || stops "P-C1 does not hold (on the exact cycle, this snapshot is not the bridge's code)"
quiet $PY "$HERE/twin_run.py" "$ST" "$SM" S_twin "$SM" E_new > "$SM/pc2.txt" 2>&1
[ "$(tail -1 "$SM/pc2.txt")" = "P-C2 HOLDS" ] || stops "P-C2 does not hold (the twin is not the exact cycle's run; see $SM/pc2.txt)"
quiet $PY "$ST/d1233_keylever/same_run.py" "$ST" "$SM" S_pm "$SM" E_new > "$SM/pc2b.txt" 2>&1
[ "$(tail -1 "$SM/pc2b.txt")" = "K-C1 FAILS" ] && grep -q "organism C: DIFFERENT" "$SM/pc2b.txt" || stops "P-C2b does not hold (the pacemaker changed no coupling)"
quiet $PY -B "$HERE/judge_1256.py" smoke "$D" > "$SM/pc4.txt" 2>&1
grep -q "^P-C3 HOLDS" "$SM/pc4.txt" || stops "P-C3 does not hold (the pacemaker's counts; see $SM/pc4.txt)"
[ "$(tail -1 "$SM/pc4.txt")" = "P-C4 HOLDS" ] || stops "P-C4 does not hold (the probes or the audit do not carry over; see $SM/pc4.txt)"
say "P-C1, P-C2, P-C2b, P-C3 and P-C4 hold: the batch starts"
# stage 3: the batch
for t in 0 1 2; do for s in 105 106; do repair_pm "$ST" "$OUT" PM32_${s}_t$t; done; done
for s in 1401 1402 1403 1404; do repair_pm "$ST" "$KO" PM_K32_$s; done
for t in 0 1 2; do for s in 105 106; do
  [ -e "$OUT/PM32_${s}_t$t.json" ] && { complete "$OUT" "PM32_${s}_t$t" || stops "PM32_${s}_t$t.json exists without all its outputs: delete $OUT/PM32_${s}_t$t.* by hand, then start again"; }
done; done
gate
for t in 0 1 2; do for s in 105 106; do
  x="$XP"; [ $t -gt 0 ] && x="$XP, \"noise_tag\": $t"
  probe slot "$ST" $LAW "$OUT" PM32_${s}_t$t $s 32 256 "$x" 24,48,96,160 1
done; done
for s in 1401 1402 1403 1404; do kworld "$KO" PM_K32_$s $s 32 512 "$XP" 1; done
wait
for t in 0 1 2; do for s in 105 106; do n=PM32_${s}_t$t
  complete "$OUT" "$n" || stops "$n did not finish (see $OUT/$n.log)"
done; done
for s in 1401 1402 1403 1404; do n=PM_K32_$s
  [ -s "$KO/$n.json" ] && [ -s "$KO/$n.json.pg.json" ] && [ -s "$KO/$n.json.probe.json" ] && [ -s "$KO/$n.pm.json" ] || stops "$n did not finish (see $KO/$n.log)"
done
[ "$(gate_files)" -eq 8 ] && [ "$(grep -c "^== $ARM 10[1-4]$" "$D/gate_p_score.txt" 2>/dev/null)" -eq 4 ] || stops "the Gate did not finish (see $D/gate_p.log)"
gate_rc_ok || stops "the Gate returned non-zero (see $D/gate_p.log)"
say "11.256 done"
