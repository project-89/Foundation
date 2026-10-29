#!/bin/bash
# d367 (DESIGN 11.138): the full development battery for born open with the leaking surprise (d366). Part E: d346's runner
# (11.118's E1-E8: K = 32 on 105-108 and the diagnostic run on 106, K = 8 on 105/106/111/112, stage 2's world 105-108,
# the Gate 101-104) with ARMS=arms_E.txt and RES=results_E, judged by judge_d346.py (chosen.json). Part C: run_C.sh for
# each C_<arm> folder. Caps: Part E in cap-d367E, Part C in cap-d367C (8 together; when Part C ends, Part E gets 8).
cd "$(dirname "$0")"
R=/Users/parzival/workspace/foundation-runs
H=$(pwd)
echo "$(date '+%F %T') d367 starting"
( for d in C_*; do CAPF=$R/cap-d367C bash run_C.sh $d > $d/C.log 2>&1; done; echo 8 > $R/cap-d367E; echo "$(date '+%F %T') part C done" ) &
CAPF=$R/cap-d367E ARMS=$H/arms_E.txt RES=$H/results_E bash ../d346_sibling/run_d346.sh > E.log 2>&1
wait
echo "$(date '+%F %T') d367 finished"
