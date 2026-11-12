#!/bin/bash
# 11.244: THE LEVER'S CONFIRMATION (DESIGN 11.244, preregistered before any of its runs exists). As built: FCXP0KS on its
# own cycle (d1215/fcxp0ks_r128.json). Lever: the same plus "write_keys": "none" (11.233). Stages, each waiting for a
# free slot under the cap of 8 organism workers (the Gate counts 2; replays and key-step passes count 1):
#   0  the seeds: no file in the run folders names 1701-1704 or 1801-1808, and only C64f's files name 1301-1308
#      (not searched: d1235, the snapshots run-*, this run's own folder d1244, the builder's stand-ins build_1244, and
#      the workers' report folders workers_*, research_*, rulings_*, lean_*, which hold reports and no runs).
#   1  L-C0, configurations: every lever configuration (probe, K world, Gate) is its as-built twin plus exactly
#      write_keys "none"; no as-built configuration holds write_keys; the configuration file is the ladder's byte for
#      byte; the Gate's as-built configuration is the one the Gate recorded when it earned 20 of 20 (d1215/gate_ks).
#   2  L-C2, static (check_write_keys.py): one write under "none" leaves the key rows alone and writes the rest as
#      under "all"; on identical states one tuning call gives the same key rows under both (a few seconds of dynamics).
#   3  eight short runs. S_old (the ladder's snapshot run-4d4a32cce) and S_new: as built, seed 105, 4 back, 6 per
#      combination. S64_old (run-4d4a32cce, the snapshot that ran C64f) and S64_new: as built, 64 back, 2 per
#      combination. SL_old (11.233's snapshot run-d8bfa76f1) and SL_new: the lever, 4 back, 6 per combination. KS_b,
#      KS_l: the K-context world at K = 8, 8 per combination, traced and measured, as built and lever.
#      L-C1, L-C1D, L-C1L: same_run.py, bit for bit. L-C1b: SL_new is not S_new in its couplings. Then judge_1244.py
#      smoke (records, audit, K-world probe and measures, answer bound on the short runs).
#   4  the launch guard: the lever on the Gate (life and controls), seeds 101-104: R1-R5 pass on 20 of 20.
#   5  the batch, all from this snapshot, noise path 0: part B (B64l_s, the lever at 64 back to 120 per combination,
#      checkpoints 48,96) and part A (A32b_s and A32l_s, 32 back to 256, checkpoints 24,48,96,160) for s in 1301-1308,
#      every one with the trained organism and the certificate; then part C (CKb_s, CKl_s: K = 32 to 512, traced, then
#      race_k32.py) for s in 1701-1704, and the Gate on 1801-1808 for both arms, as slots free.
#   6  passive: key_wear.py on the 24 trained organisms of parts A and B.
#   7  L-C3: key_step.py's 16-per-combination pass on A32l_1301 and B64l_1301; replay.py plain and compare on A32l_1301.
#   8  (only with SIMILAR=1; off by default, DESIGN 11.245) the Gate's similar part for both arms on 101-104 and 1801-1808 (described only, no line), after
#      every control and every input of the lines.
# Before stage 0: every file the driver and the judge use exists (both snapshots, the tools, C64f's files, gate_ks), and
# the checkpoint and certificate code (run_probe.py, read_cert.py) is the C64f snapshot's byte for byte (L-C1D's runs
# have no checkpoint and no certificate); d1244 holds no outputs of another snapshot (d1244/snapshot.txt); no process of
# an earlier start still writes into d1244.
# The driver stops at the first control that does not hold. It prints no accuracy: nothing is read on a part.
# A set-up fault that is not a control (a crash, a missing output) also stops it, with its own "stops" line.
# Outputs that exist are not run again (a run by its JSON, the Gate by its score file, a pass by its output); they all
# come from the one snapshot named in d1244/snapshot.txt.
# usage: run_1244.sh run-<commit> [check]     (the snapshot's folder name under foundation-runs; "check" runs the
#        start-of-run checks and stages 0 and 1 only, prints the configurations and writes nothing)
# Launch (from foundation-runs): mkdir -p d1244; nohup bash run-<commit>/experiments/lm_core/organism/studies/d1244_confirm/run_1244.sh run-<commit> > d1244/run_1244.log 2>&1 &
#         and beside it: power_guard.sh <this PID>
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SNAP=${1:?usage: run_1244.sh run-<commit> [check]}
CHECK=0; [ "$2" = check ] && CHECK=1
W=/Users/parzival/workspace/foundation-runs
D=$W/d1244; R32=$D/runs32; R64=$D/runs64; KO=$D/runs_k32; SM=$D/smoke; KS=$D/ks; PW=$D/wear
ST=$W/$SNAP/experiments/lm_core/organism/studies
OLD=$W/run-4d4a32cce/experiments/lm_core/organism/studies    # the ladder's snapshot; it also ran C64f (d1215/arm.txt)
OLDL=$W/run-d8bfa76f1/experiments/lm_core/organism/studies   # 11.233's snapshot (the lever's runs)
HERE=$ST/d1244_confirm
RP=$ST/d1225_replay
SEEDS="1301 1302 1303 1304 1305 1306 1307 1308"
KSEEDS="1701 1702 1703 1704"
DEV=101,102,103,104
FRESH=1801,1802,1803,1804,1805,1806,1807,1808
mine() { echo $(( $(pgrep -f "^$PY (-u )?([^ ]*/)?(probe_trace|probe_trace2|run_probe|curriculum_world)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + $(pgrep -f "^$PY (\.\./[a-z0-9_]+/)?(history_world|history_world_long|history_world_long64|context_world_k|context_world|transfer_world|trace_seq)\.py" | wc -l) + 2 * $(pgrep -f "run_experiments.py --config-json" | wc -l) + $(pgrep -f "^$PY -u ([^ ]*/)?(replay|key_step)\.py" | wc -l) )); }
slot() { until [ "$(mine)" -lt 8 ]; do sleep 20; done; }
say() { echo "$(date '+%F %T') $*"; }
quiet() { OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 nice -n 10 "$@"; }   # passive work: niced, one thread
stops() { say "$*: stops"; exit 1; }
note() { if [ $CHECK = 1 ]; then echo "$2"; else echo "$2" > "$SM/$1"; fi; }   # a control's verdict, kept for the judge
probe() {   # STUDIES OUTDIR NAME SEED DEPTH PER_COMBO CONFIG CHECKPOINTS CERT: one run_probe.py run in the background
  local st=$1 o=$2 n=$3 s=$4 d=$5 p=$6 x=$7 ck=$8 cert=$9
  [ -e "$o/$n.json" ] && { say "$n exists: skipped"; return; }
  slot; say "$n"
  ( cd "$st/d388_vocab" || exit 1
    export PROBE_FINAL_PKL=$o/$n.final.pkl
    [ "$cert" = 1 ] && export PROBE_CERT=1
    if [ -n "$ck" ]; then $PY ../d1213_law/run_probe.py $s 8 $d "$o/$n.json" $p "{$x}" "$ck" > "$o/$n.log" 2>&1
    else $PY ../d1213_law/run_probe.py $s 8 $d "$o/$n.json" $p "{$x}" > "$o/$n.log" 2>&1; fi
    say "$n done rc $?" ) &
  sleep 30
}
kworld() {   # OUTDIR NAME SEED K PER_COMBO CONFIG: the K-context world with the traced probe, then its measures
  local o=$1 n=$2 s=$3 k=$4 p=$5 x=$6
  [ -e "$o/$n.json" ] && { say "$n exists: skipped"; return; }
  slot; say "$n"
  ( cd "$ST/d385_fcx_claims" || exit 1
    PROBE_FINAL_PKL=$o/$n.final.pkl $PY ../d1215_k32/run_probe.py $s $k "$o/$n.json" $p "{$x}" > "$o/$n.log" 2>&1
    rc=$?
    $PY ../d1215_k32/race_k32.py "$o/$n.json" >> "$o/$n.log" 2>&1
    say "$n done rc $rc, its measures rc $?" ) &
  sleep 30
}
gate_cj() {   # NAME EXTRA_KEYS: the Gate's config, built as run_1215s.sh built FCXP0KS's (the snapshot's own files)
  local EXTRA BASE CORE
  EXTRA=$($PY -c "import json; print(json.dumps(json.load(open('../d385_fcx_claims/decision_d385.json'))['extra'])[1:-1])")
  BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
  CORE=$(grep "^CORE=" ../d381_xpsr_claims/run_d381.sh | sed "s/^CORE='//; s/'$//")
  echo "{\"$1\": {$CORE, \"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 0.0, $BASE, $EXTRA, \"read_pool_prior\": 0.0, \"adapt_clock\": 0.3333333333333333, \"count_births\": true, \"in_use_source\": \"trace\", $2}}"
}
gate() {   # NAME CONFIG_JSON SEEDS FOLDER PARTS: the Gate in the background (counted as 2 workers), then its scores
  local nm=$1 cj=$2 seeds=$3 g=$4 parts=$5
  [ -s "${g}_score.txt" ] && { say "$(basename "$g") exists: skipped"; return; }
  until [ "$(mine)" -lt 7 ]; do sleep 20; done; say "the Gate $(basename "$g") ($nm; $parts; $seeds; 2 workers)"
  ( cd "$ST/d385_fcx_claims" || exit 1
    $PY ../../run_experiments.py --config-json "$cj" --configs "$nm" --parts "$parts" --seeds "$seeds" --workers 2 --out "$g" > "$g.log" 2>&1
    rc=$?
    if [ $rc -eq 0 ]; then   # scored only when every part ran (a score file marks the Gate done)
      for s in ${seeds//,/ }; do echo "== $nm $s"; $PY ../../run_experiments.py --config-json "$cj" --score --configs "$nm" --seeds $s --out "$g"; done > "${g}_score.txt.part" 2>&1
      mv "${g}_score.txt.part" "${g}_score.txt"
    fi
    say "the Gate $(basename "$g") done rc $rc" ) &
  sleep 30
}
[ -d "$ST/d388_vocab" ] && [ -d "$ST/d385_fcx_claims" ] && [ -d "$ST/d1225_replay" ] && [ -d "$ST/d1233_keylever" ] \
  && [ -d "$OLD/d388_vocab" ] && [ -d "$OLDL/d388_vocab" ] && [ -d "$HERE" ] || stops "a snapshot is missing"
# every file used later, found now rather than after the batch (about 35 h)
for f in "$ST/d1213_law/run_probe.py" "$ST/d1213_law/judge_1214.py" "$ST/d1213_law/judge_c6k.py" \
  "$ST/d1215_homeostasis/read_cert.py" "$ST/d1215_homeostasis/judge_c6s.py" \
  "$ST/d1215_k32/run_probe.py" "$ST/d1215_k32/race_k32.py" "$ST/d1215_k32/judge_pg.py" \
  "$ST/d385_fcx_claims/decision_d385.json" "$ST/d381_xpsr_claims/run_d381.sh" "$ST/d1233_keylever/same_run.py" \
  "$RP/key_wear.py" "$RP/key_step.py" "$RP/replay.py" "$HERE/judge_1244.py" "$HERE/check_write_keys.py" \
  "$HERE/fcxp0ks_r128.json" "$W/d1215/fcxp0ks_r128.json" "$W/d1215/gate_ks/FCXP0KS_R64_W64_life_101.json" \
  "$OLD/d1213_law/run_probe.py" "$OLD/d1215_homeostasis/read_cert.py" "$OLDL/d1213_law/run_probe.py"; do
  [ -s "$f" ] || stops "$f is missing"
done
for s in $SEEDS; do for e in .json .json.law.json .json.cert.json; do
  [ -s "$W/d1215/runs64_ks/C64f_$s$e" ] || stops "C64f_$s$e (part B's as-built side) is missing"
done; done
# L-C1D's short runs have no checkpoint and no certificate: that code is tied to C64f's snapshot here, byte for byte
for f in d1213_law/run_probe.py d1215_homeostasis/read_cert.py; do
  cmp -s "$OLD/$f" "$ST/$f" || stops "$f differs from the snapshot that ran C64f (L-C1D does not reach the checkpoints or the certificate)"
done
[ $CHECK = 1 ] || mkdir -p "$R32" "$R64" "$KO" "$SM" "$KS" "$PW"
# outputs of one snapshot only: after a repair, a new snapshot starts in an empty d1244
if [ -s "$D/snapshot.txt" ] && [ "$(cat "$D/snapshot.txt")" != "$SNAP" ]; then
  stops "d1244 holds outputs made from $(cat "$D/snapshot.txt"), not $SNAP: move d1244 aside first (out of foundation-runs, whose run names the seed check reads)"
fi
# no process of an earlier start may still write into d1244 (a restart would launch its runs twice)
[ $CHECK = 1 ] || ! pgrep -f "^$PY .*\.py .*$D/" > /dev/null \
  || stops "processes of an earlier start still write into d1244 (PIDs $(pgrep -f "^$PY .*\.py .*$D/" | tr '\n' ' ')): let them end first"
# stage 0: the seeds
HITS=$(find "$W" \( -path "$W/d1235" -o -path "$W/run-*" -o -path "$D" -o -path "$W/build_1244" -o -path "$W/workers_*" -o -path "$W/research_*" -o -path "$W/rulings_*" -o -path "$W/lean_*" \) -prune -o \
  \( -name '*_130[1-8][._]*' -o -name '*_170[1-4][._]*' -o -name '*_180[1-8][._]*' \) -print 2>/dev/null \
  | grep -vE '/(W_|P_)?C64f_130[1-8](\.[^/]*)?$')
if [ -n "$HITS" ]; then
  echo "$HITS" | head -20
  note seeds.txt "SEEDS USED"; stops "$(echo "$HITS" | wc -l | tr -d ' ') files in the run folders name a seed of this run"
fi
note seeds.txt "SEEDS UNUSED"
say "the seeds are unused (1301-1308 appear only in C64f's files)"
# stage 1: L-C0
cmp -s "$HERE/fcxp0ks_r128.json" "$W/d1215/fcxp0ks_r128.json" || stops "the configuration is not the ladder's (L-C0)"
X=$(cat "$HERE/fcxp0ks_r128.json"); X=${X#\{}; X=${X%\}}
XL="$X, \"write_keys\": \"none\""
cd "$ST/d388_vocab" || stops "no folder $ST/d388_vocab"
CJB=$(gate_cj FCXP0KS '"answer_bound": 2.0, "answer_bound_form": "gain", "answer_bound_power": 2')
CJL=$(gate_cj FCXP0KSL '"answer_bound": 2.0, "answer_bound_form": "gain", "answer_bound_power": 2, "write_keys": "none"')
$PY -c "
import json, sys
x, xl = json.loads('{' + sys.argv[1] + '}'), json.loads('{' + sys.argv[2] + '}')
b, l = json.loads(sys.argv[3])['FCXP0KS'], json.loads(sys.argv[4])['FCXP0KSL']
ref = json.load(open(sys.argv[5]))['config']
assert 'write_keys' not in x and 'write_keys' not in b, 'an as-built configuration holds write_keys'
assert xl == dict(x, write_keys='none'), 'the lever probe (and K world) configuration is not as built + write_keys none'
assert l == dict(b, write_keys='none'), 'the lever Gate configuration is not as built + write_keys none'
assert b['answer_bound'] == 2.0 and b['answer_bound_form'] == 'gain' and b['read_pool_prior'] == 0.0 and b['in_use_source'] == 'trace'
assert x['registers'] == 128 and x['answer_bound'] == 2.0 and x['answer_bound_form'] == 'gain'
assert b == ref, 'the Gate as built is not the configuration recorded by d1215/gate_ks: ' + str({k: (b.get(k), ref.get(k)) for k in set(b) | set(ref) if b.get(k) != ref.get(k)})
" "$X" "$XL" "$CJB" "$CJL" "$W/d1215/gate_ks/FCXP0KS_R64_W64_life_101.json" || { note lc0.txt "L-C0 FAILS"; stops "bad configurations (L-C0)"; }
note lc0.txt "L-C0 HOLDS"
if [ $CHECK = 1 ]; then echo "AS BUILT {$X}"; echo "LEVER {$XL}"; echo "GATE AS BUILT $CJB"; echo "GATE LEVER $CJL"; echo "workers now $(mine)"; exit 0; fi
say "L-C0 holds; 11.244 starts from $SNAP"
[ -s "$D/snapshot.txt" ] || echo "$SNAP" > "$D/snapshot.txt"
# stage 2: L-C2
if [ ! -s "$SM/lc2.txt" ] || [ "$(tail -1 "$SM/lc2.txt")" != "L-C2 HOLDS" ]; then
  slot
  quiet $PY "$HERE/check_write_keys.py" "$ST" "$HERE/fcxp0ks_r128.json" > "$SM/lc2.txt" 2>&1
fi
[ "$(tail -1 "$SM/lc2.txt")" = "L-C2 HOLDS" ] || stops "L-C2 does not hold"
say "L-C2 holds"
# stage 3: the short runs, L-C1, L-C1D, L-C1L, L-C1b and the smoke check
probe "$OLD" "$SM" S_old 105 4 6 "$X" "" 0
probe "$ST" "$SM" S_new 105 4 6 "$X" "" 0
probe "$OLD" "$SM" S64_old 105 64 2 "$X" "" 0
probe "$ST" "$SM" S64_new 105 64 2 "$X" "" 0
probe "$OLDL" "$SM" SL_old 105 4 6 "$XL" "" 0
probe "$ST" "$SM" SL_new 105 4 6 "$XL" "" 0
kworld "$SM" KS_b 105 8 8 "$X"
kworld "$SM" KS_l 105 8 8 "$XL"
wait
for n in S_old S_new S64_old S64_new SL_old SL_new; do
  [ -s "$SM/$n.json" ] && [ -s "$SM/$n.json.law.json" ] && [ -s "$SM/$n.json.trace.npz" ] && [ -s "$SM/$n.final.pkl" ] || stops "$n did not finish (see $SM/$n.log)"
done
for n in KS_b KS_l; do
  [ -s "$SM/$n.json" ] && [ -s "$SM/$n.json.probe.json" ] && [ -s "$SM/$n.json.pg.json" ] && [ -s "$SM/$n.final.pkl" ] || stops "$n did not finish (see $SM/$n.log)"
done
cd "$ST/d388_vocab" || stops "no folder $ST/d388_vocab"
quiet $PY "$ST/d1233_keylever/same_run.py" "$ST" "$SM" S_old "$SM" S_new > "$SM/lc1.txt" 2>&1
[ "$(tail -1 "$SM/lc1.txt")" = "K-C1 HOLDS" ] || stops "L-C1 does not hold (as built, this snapshot is not the ladder's code)"
quiet $PY "$ST/d1233_keylever/same_run.py" "$ST" "$SM" S64_old "$SM" S64_new > "$SM/lc1d.txt" 2>&1
[ "$(tail -1 "$SM/lc1d.txt")" = "K-C1 HOLDS" ] || stops "L-C1D does not hold (at 64 back, this snapshot is not the code that ran C64f)"
quiet $PY "$ST/d1233_keylever/same_run.py" "$ST" "$SM" SL_old "$SM" SL_new > "$SM/lc1l.txt" 2>&1
[ "$(tail -1 "$SM/lc1l.txt")" = "K-C1 HOLDS" ] || stops "L-C1L does not hold (the lever is not 11.233's lever)"
quiet $PY "$ST/d1233_keylever/same_run.py" "$ST" "$SM" S_new "$SM" SL_new > "$SM/lc1b.txt" 2>&1
[ "$(tail -1 "$SM/lc1b.txt")" = "K-C1 FAILS" ] && grep -q "organism C: DIFFERENT" "$SM/lc1b.txt" || stops "L-C1b does not hold (the switch changed nothing)"
quiet $PY "$HERE/judge_1244.py" smoke "$D" > "$SM/smoke.txt" 2>&1
[ $? -eq 0 ] || stops "the smoke check does not hold (the records, the audit or the K-world measures do not carry over to the lever)"
say "L-C1, L-C1D, L-C1L, L-C1b and the smoke check hold"
# stage 4: the launch guard
gate FCXP0KSL "$CJL" $DEV "$D/gate_l" life,controls
wait
# a Gate that crashed or was not scored on all four seeds is a set-up fault, not the guard's verdict
[ -s "$D/gate_l_score.txt" ] && [ "$(grep -cE "R[1-5]: [01]/1 seeds pass" "$D/gate_l_score.txt")" = 20 ] \
  || stops "the launch guard's Gate did not finish or was not scored on all four seeds (see $D/gate_l.log; to score again, remove $D/gate_l_score.txt): a set-up fault, no verdict"
nk=$(grep -cE "R[1-5]: 1/1 seeds pass -> PASSES" "$D/gate_l_score.txt")
if [ "$nk" != 20 ]; then note guard.txt "LAUNCH GUARD DOES NOT HOLD"; stops "the launch guard does not hold (the lever breaks a standing rung): the batch is not launched"; fi
# L-C5 on the guard's records, before the batch: every lever Gate record holds write_keys "none"
$PY -c "
import json, sys
bad = [f'{p} {s}' for s in (101, 102, 103, 104) for p in ('life', 'controls')
       if json.load(open(f'{sys.argv[1]}/FCXP0KSL_R64_W64_{p}_{s}.json'))['config'].get('write_keys') != 'none']
assert not bad, 'without write_keys none: ' + ', '.join(bad)
" "$D/gate_l" || stops "the lever's Gate records do not all record write_keys none (L-C5): a set-up fault"
note guard.txt "LAUNCH GUARD HOLDS"
say "the launch guard holds: the batch starts"
# stage 5: the batch. A run whose JSON exists without its later outputs would be skipped: stop now, not after the batch
for n in $(for s in $SEEDS; do echo runs64/B64l_$s runs32/A32b_$s runs32/A32l_$s; done); do
  [ -e "$D/$n.json" ] && { [ -s "$D/$n.json.law.json" ] && [ -s "$D/$n.json.cert.json" ] && [ -s "$D/$n.final.pkl" ] \
    || stops "$n.json exists without all its outputs: delete $D/$n.* by hand, then start again"; }
done
for s in $KSEEDS; do for n in CKb_$s CKl_$s; do
  [ -e "$KO/$n.json" ] && { [ -s "$KO/$n.json.pg.json" ] && [ -s "$KO/$n.json.probe.json" ] \
    || stops "$n.json exists without its measures: delete $KO/$n.* by hand, then start again"; }
done; done
for s in $SEEDS; do probe "$ST" "$R64" B64l_$s $s 64 120 "$XL" 48,96 1; done
for s in $SEEDS; do
  probe "$ST" "$R32" A32b_$s $s 32 256 "$X" 24,48,96,160 1
  probe "$ST" "$R32" A32l_$s $s 32 256 "$XL" 24,48,96,160 1
done
for s in $KSEEDS; do kworld "$KO" CKb_$s $s 32 512 "$X"; kworld "$KO" CKl_$s $s 32 512 "$XL"; done
gate FCXP0KS "$CJB" $FRESH "$D/gate_bf" life,controls
gate FCXP0KSL "$CJL" $FRESH "$D/gate_lf" life,controls
wait
for s in $SEEDS; do
  for n in A32b_$s A32l_$s; do
    [ -s "$R32/$n.json" ] && [ -s "$R32/$n.json.law.json" ] && [ -s "$R32/$n.final.pkl" ] && [ -s "$R32/$n.json.cert.json" ] || stops "$n did not finish"
  done
  n=B64l_$s
  [ -s "$R64/$n.json" ] && [ -s "$R64/$n.json.law.json" ] && [ -s "$R64/$n.final.pkl" ] && [ -s "$R64/$n.json.cert.json" ] || stops "$n did not finish"
done
for s in $KSEEDS; do for n in CKb_$s CKl_$s; do
  [ -s "$KO/$n.json" ] && [ -s "$KO/$n.json.pg.json" ] && [ -s "$KO/$n.json.probe.json" ] || stops "$n did not finish"
done; done
for g in gate_bf:FCXP0KS gate_lf:FCXP0KSL; do
  f=${g%%:*}; nm=${g##*:}
  [ "$(ls "$D/$f" 2>/dev/null | grep -cE "^${nm}_R64_W64_(life|controls)_18(0[1-8])\.json$")" -eq 16 ] && [ -s "$D/${f}_score.txt" ] || stops "the Gate $f did not finish"
done
say "the batch is done; the passive wear tables start"
# stage 6: passive wear tables, one after another
cd "$ST/d388_vocab" || stops "no folder $ST/d388_vocab"
for s in $SEEDS; do for n in A32b_$s A32l_$s B64l_$s; do
  o=$R32; [ "${n:0:1}" = B ] && o=$R64
  quiet $PY "$RP/key_wear.py" "$o" $n "$ST" "$PW/W_$n.json" > "$PW/W_$n.log" 2>&1
  say "wear table $n rc $?"
done; done
# stage 7: L-C3
if [ ! -s "$KS/A32l_1301.plain.json" ]; then
  slot
  ( $PY -u "$RP/replay.py" plain "$R32" A32l_1301 "$ST" "$KS/A32l_1301" 16 > "$KS/A32l_1301.plain.log" 2>&1; say "A32l_1301 plain done rc $?" ) &
  sleep 20
fi
for x in "$R32:A32l_1301" "$R64:B64l_1301"; do
  o=${x%%:*}; n=${x##*:}
  [ -s "$KS/$n.steps.npz" ] && { say "$n key step exists: skipped"; continue; }
  slot
  ( $PY -u "$RP/key_step.py" "$o" $n "$ST" "$KS/$n" 16 > "$KS/$n.keystep.log" 2>&1; say "$n key step done rc $?" ) &
  sleep 20
done
wait
$PY -u "$RP/replay.py" compare "$KS/A32l_1301" > "$KS/A32l_1301.compare.log" 2>&1
say "A32l_1301 compare rc $?"
# a crashed replay or key-step pass is a set-up fault, not L-C3's verdict
for f in A32l_1301.plain.json A32l_1301.hooked.json A32l_1301.steps.npz B64l_1301.steps.npz A32l_1301.compare.json; do
  [ -s "$KS/$f" ] || stops "$f is missing (a replay or key-step pass failed; see $KS/*.log): a set-up fault, not L-C3"
done
quiet $PY "$HERE/judge_1244.py" lc3 "$D" > "$KS/lc3.txt" 2>&1
[ $? -eq 0 ] || stops "L-C3 does not hold (the switch is not live in a trained lever organism)"
say "L-C3 holds"
# stage 8: the Gate's similar part (described only, no line; 11.244: "if its cost allows"), after every control and
# every input of the lines, so that it holds up nothing they need. Off unless SIMILAR=1.
if [ "${SIMILAR:-0}" != 0 ]; then
  gate FCXP0KS "$CJB" $DEV,$FRESH "$D/gate_sim_b" similar
  gate FCXP0KSL "$CJL" $DEV,$FRESH "$D/gate_sim_l" similar
  wait
fi
# completeness
for s in $SEEDS; do for n in A32b_$s A32l_$s B64l_$s; do [ -s "$PW/W_$n.json" ] || stops "the wear table of $n is missing"; done; done
for f in A32l_1301.steps.npz B64l_1301.steps.npz A32l_1301.compare.json; do [ -s "$KS/$f" ] || stops "$f is missing"; done
for f in seeds.txt lc0.txt lc2.txt lc1.txt lc1d.txt lc1l.txt lc1b.txt smoke.txt guard.txt; do [ -s "$SM/$f" ] || stops "the control file $f is missing"; done
if [ "${SIMILAR:-0}" != 0 ]; then
  for g in gate_sim_b gate_sim_l; do [ -s "$D/${g}_score.txt" ] || say "the Gate's similar part $g did not finish (described only; the run goes on)"; done
fi
say "11.244 done"
