#!/bin/bash
# 11.309 (DESIGN 11.309): THE WHOLE CLEAR BY ITSELF IN THE STANDING ARM, ON THE GATE. Development; nothing is claimed.
#   usage: run_1309.sh run-<commit>     (run-<commit>: the lean snapshot of the commit that carries 11.309,
#                                        experiments/lm_core/__init__.py and experiments/lm_core/organism)
# Stages:
#   0  guards (no other driver of mine, no worker) and the configurations (make_configs_wc.py: the standing arm must
#      be 11.305's registered FCXP0KSE).
#   R  the standing arm on 2101 to 2104 again (life, controls), and control W-C1 against 11.305's stored Gate. If it
#      does not hold the driver stops: the code or the harness is not what 11.305 ran.
#   G  the Gate (life, controls) for FCXP0KSE, FCXP0KSEW, FCXP0KSEW_C0 on the fresh seeds 2201 to 2232, eight workers.
# Final line "11.309 done". Any line ending in "stops" means a control failed and nothing is concluded.
# The driver prints no accuracy. Judge once, after "11.309 done":
#   (cd <snapshot studies>/d385_fcx_claims && $PY -B ../d1309_whole_clear/judge_1309.py J foundation-runs/d1309 > d1309/judge.txt)
unset PROBE_CERT
export ORGANISM_SPARSE=0 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 ORGANISM_NOISE_THREAD=1 HISTORY_VOCAB=16 PYTHONDONTWRITEBYTECODE=1
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SNAP=${1:?usage: run_1309.sh run-<commit>}
W=/Users/parzival/workspace/foundation-runs
D=$W/d1309
ST=$W/$SNAP/experiments/lm_core/organism/studies
HERE=$ST/d1309_whole_clear
REF=$W/d1305/gate_b                    # 11.305's stored Gate on the fresh seeds 2101 to 2108 (the reference for W-C1)
OLD=2101,2102,2103,2104
FRESH=$(seq 2201 2232 | paste -sd, -)
ARMS=FCXP0KSE,FCXP0KSEW,FCXP0KSEW_C0
say() { echo "$(date '+%F %T') $*"; }
stops() { say "11.309: $* : stops"; exit 1; }
mine() { ps -axo command | grep -c -e "[r]un_experiments.py" -e "[r]un_probe.py" -e "[f]orm_hebb2.py" -e "[f]e_mc.py"; }
[ -d "$HERE" ] && [ -d "$ST/d385_fcx_claims" ] && [ -d "$ST/d1305_answer_length" ] && [ -s "$ST/d381_xpsr_claims/run_d381.sh" ] \
  && [ -s "$ST/d385_fcx_claims/decision_d385.json" ] || stops "the snapshot is missing a folder or a file"
[ "$HERE" = "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)" ] || stops "this driver is not the snapshot's own"
[ -s "$REF/FCXP0KSE_R64_W64_life_2101.json" ] || stops "11.305's stored Gate is missing"
for d in d1304 d1305 d1308; do
  for f in driver.pid stage2.pid; do
    if [ -f $W/$d/$f ] && kill -0 "$(cat $W/$d/$f)" 2>/dev/null; then stops "a driver of $d is alive"; fi
  done
done
[ "$(mine)" = 0 ] || stops "workers are running"
mkdir -p $D/gate_ref $D/gate
if [ -s $D/snapshot.txt ] && [ "$(cat $D/snapshot.txt)" != "$SNAP" ]; then stops "d1309 was started from $(cat $D/snapshot.txt), not $SNAP"; fi
echo "$SNAP" > $D/snapshot.txt
( cd "$HERE" && $PY -B make_configs_wc.py ) > $D/configs.txt 2>&1 || stops "the configurations (see configs.txt)"
cp "$HERE/gate_configs_wc.json" $D/
CJ=$(cat $D/gate_configs_wc.json)
say "stage 0 holds (guards, configurations)"
if [ ! -s $D/gate_ref_done.txt ]; then
  ( cd "$ST/d385_fcx_claims" && nice -n 10 $PY ../../run_experiments.py --config-json "$CJ" --configs FCXP0KSE --parts life,controls --seeds "$OLD" --workers 8 --out $D/gate_ref > $D/gate_ref.log 2>&1 )
  rc=$?; say "the standing arm on 2101 to 2104: rc $rc"
  [ $rc = 0 ] || stops "the reference run did not finish"
  echo done > $D/gate_ref_done.txt
fi
c1=$( cd "$ST/d385_fcx_claims" && $PY -B ../d1309_whole_clear/judge_1309.py C $D 2> $D/judge_c.err )
say "control: $c1"
[ "$c1" = "W-C1 HOLDS" ] || stops "the standing arm is not 11.305's (W-C1)"
if [ ! -s $D/gate_done.txt ]; then
  say "the Gate, fresh seeds ($ARMS; life,controls; 2201 to 2232; 8 workers)"
  ( cd "$ST/d385_fcx_claims" && nice -n 10 $PY ../../run_experiments.py --config-json "$CJ" --configs "$ARMS" --parts life,controls --seeds "$FRESH" --workers 8 --out $D/gate > $D/gate.log 2>&1 )
  rc=$?; say "the Gate, fresh seeds: rc $rc"
  [ $rc = 0 ] || stops "the Gate on the fresh seeds did not finish"
  echo done > $D/gate_done.txt
fi
say "11.309 done"
