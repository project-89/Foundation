#!/bin/bash
# 11.305 (DESIGN 11.305): THE ANSWER COUPLINGS AT A FIXED LENGTH, ON THE GATE. Development; nothing is claimed.
#   usage: run_1305.sh run-<commit> [check]     (run-<commit>: the lean snapshot of the commit that carries 11.305,
#                                                experiments/lm_core/__init__.py and experiments/lm_core/organism)
# Stages:
#   0  guards (no other driver of mine, no worker), the configurations (make_configs.py: the reference arm must be
#      11.235's stored FCXP0KSE config) and the static check (check_length.py). With "check" the driver stops here.
#   A  the depth-16 probe of 11.215's smoke 3 (seed 105, K 8, 48 per combination, 128 registers, certified) for the
#      arms KS (its own arm again), KO (the form "length") and KOW (that with clear_form "whole"), one worker each;
#      beside them the Gate (life, controls) for the six arms on the development seeds 101 to 104, five workers.
#      Then judge_1305.py A, once.
#   B  the Gate on the fresh seeds 2101 to 2108 for the reference arm and every arm judge A carried (carry.txt),
#      eight workers.
# Final line "11.305 done". Any line ending in "stops" means a control failed and nothing is concluded.
# The driver prints no accuracy. Judge B once, after "11.305 done":
#   $PY <snapshot studies>/d1305_answer_length/judge_1305.py B /Users/parzival/workspace/foundation-runs/d1305 > d1305/judge_b.txt
# Launch (from foundation-runs), never beside another driver: nohup bash run-<commit>/.../d1305_answer_length/run_1305.sh
#   run-<commit> >> d1305/run_1305.log 2>&1 &   then  echo $! > d1305/driver.pid  and beside it power_guard.sh <this PID>
#   (d1305/chain.sh does this once 11.304's driver has ended).
# Y-C1 failing stops the driver (the code would not be inert when off). Y-C2 failing does not: it leaves Y-DEPTH
# unreadable and the Gate's arms as they are. With "check" stage 0 still writes d1305/configs.txt and runs the static
# check (about half a minute).
unset PROBE_CERT
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16 PYTHONDONTWRITEBYTECODE=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SNAP=${1:?usage: run_1305.sh run-<commit> [check]}
CHECK=0; [ "$2" = check ] && CHECK=1
W=/Users/parzival/workspace/foundation-runs
D=$W/d1305
ST=$W/$SNAP/experiments/lm_core/organism/studies
HERE=$ST/d1305_answer_length
REF=$W/d1235/gate_e                    # 11.235's stored Gate of FCXP0KSE on 101 to 104 (the reference for Y-C1)
DEV=101,102,103,104; FRESH=2101,2102,2103,2104,2105,2106,2107,2108
ARMS=FCXP0KSE,FCXP0KSE_C0,FCXP0KOE,FCXP0KOE_C0,FCXP0KOEW,FCXP0KOEW_C0
say() { echo "$(date '+%F %T') $*"; }
stops() { say "11.305: $* : stops"; exit 1; }
mine() { ps -axo command | grep -c -e "[r]un_experiments.py" -e "[r]un_probe.py" -e "[f]orm_hebb2.py" -e "[f]orm_hebb.py"; }
[ -d "$HERE" ] && [ -d "$ST/d388_vocab" ] && [ -d "$ST/d385_fcx_claims" ] && [ -d "$ST/d1213_law" ] && [ -d "$ST/d369_history" ] \
  && [ -d "$ST/d378_long" ] && [ -d "$ST/d326_context_scale" ] && [ -d "$ST/d1215_homeostasis" ] && [ -s "$ST/d381_xpsr_claims/run_d381.sh" ] \
  && [ -s "$ST/d1244_confirm/fcxp0ks_r128.json" ] || stops "the snapshot is missing a folder or a file"
[ "$HERE" = "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)" ] || stops "this driver is not the snapshot's own"
[ -s "$REF/FCXP0KSE_R64_W64_life_101.json" ] || stops "11.235's stored Gate is missing"
for d in d1270 d1295 d1296 d1300 d1302 d1304; do
  if [ $CHECK = 0 ] && [ -f $W/$d/driver.pid ] && kill -0 "$(cat $W/$d/driver.pid)" 2>/dev/null; then stops "the driver of $d is alive"; fi
done
[ $CHECK = 1 ] || [ "$(mine)" = 0 ] || stops "workers are running"
mkdir -p $D/gate_a $D/gate_b $D/depth
if [ -s $D/snapshot.txt ] && [ "$(cat $D/snapshot.txt)" != "$SNAP" ]; then stops "d1305 was started from $(cat $D/snapshot.txt), not $SNAP"; fi
[ $CHECK = 1 ] || echo "$SNAP" > $D/snapshot.txt
# stage 0
( cd "$HERE" && $PY -B make_configs.py "$REF/FCXP0KSE_R64_W64_life_101.json" ) > $D/configs.txt 2>&1 || stops "the configurations (see configs.txt)"
cp "$HERE/gate_configs.json" "$HERE/depth_KS.json" "$HERE/depth_KO.json" "$HERE/depth_KOW.json" $D/
( cd "$ST/d385_fcx_claims" && nice -n 10 $PY -B ../d1305_answer_length/check_length.py 8 ) > $D/check_length.txt 2>&1
grep -q "check_length: ALL HOLD" $D/check_length.txt || stops "the static check (see check_length.txt)"
say "stage 0 holds (configurations, static check)"
[ $CHECK = 1 ] && { cat $D/configs.txt; say "check only: nothing run"; exit 0; }
CJ=$(cat $D/gate_configs.json)
# stage A: the depth-16 probes
for a in KS KO KOW; do
  o=$D/depth/${a}_D16_P48_105
  [ -s "$o.json.cert.json" ] && { say "depth $a exists: skipped"; continue; }
  ( cd "$ST/d388_vocab" && env PROBE_FINAL_PKL=$o.final.pkl PROBE_CERT=1 nice -n 10 $PY ../d1213_law/run_probe.py 105 8 16 $o.json 48 "$(cat $D/depth_$a.json)" "" > $o.log 2>&1
    say "depth $a done rc $?" ) &
done
# stage A: the Gate on the development seeds
if [ ! -s $D/gate_a_done.txt ]; then
  say "the Gate, development seeds ($ARMS; life,controls; $DEV; 5 workers)"
  ( cd "$ST/d385_fcx_claims" && nice -n 10 $PY ../../run_experiments.py --config-json "$CJ" --configs "$ARMS" --parts life,controls --seeds "$DEV" --workers 5 --out $D/gate_a > $D/gate_a.log 2>&1 )
  rc=$?; say "the Gate, development seeds: rc $rc"
  [ $rc = 0 ] || stops "the Gate on the development seeds did not finish"
  echo done > $D/gate_a_done.txt
fi
wait
[ -s $D/depth/KS_D16_P48_105.json.cert.json ] && [ -s $D/depth/KO_D16_P48_105.json.cert.json ] \
  && [ -s $D/depth/KOW_D16_P48_105.json.cert.json ] || stops "a depth probe did not finish"
( cd "$ST/d385_fcx_claims" && $PY -B ../d1305_answer_length/judge_1305.py A $D ) > $D/judge_a.txt 2> $D/judge_a.err
say "judge A ran once (rc $?); carried: $(tr '\n' ' ' < $D/carry.txt 2>/dev/null)"
[ -s $D/carry.txt ] || stops "judge A wrote no list of arms to carry"
grep -q "^Y-C1 .*HOLDS" $D/judge_a.txt || stops "the reference arm is not 11.235's (Y-C1): the code is not inert when off"
# stage B: the Gate on fresh seeds
CARRY=$(paste -sd, - < $D/carry.txt)
if [ "$(grep -c . $D/carry.txt)" -le 1 ]; then say "no arm was carried beside the reference: stage B is not run"; say "11.305 done"; exit 0; fi
if [ ! -s $D/gate_b_done.txt ]; then
  say "the Gate, fresh seeds ($CARRY; life,controls; $FRESH; 8 workers)"
  ( cd "$ST/d385_fcx_claims" && nice -n 10 $PY ../../run_experiments.py --config-json "$CJ" --configs "$CARRY" --parts life,controls --seeds "$FRESH" --workers 8 --out $D/gate_b > $D/gate_b.log 2>&1 )
  rc=$?; say "the Gate, fresh seeds: rc $rc"
  [ $rc = 0 ] || stops "the Gate on the fresh seeds did not finish"
  echo done > $D/gate_b_done.txt
fi
say "11.305 done"
