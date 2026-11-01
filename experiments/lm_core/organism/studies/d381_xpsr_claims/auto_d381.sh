#!/bin/bash
# DESIGN 11.165: when every run of 11.164's re-screen has reported, run choose_d381.py (11.164's preregistered lines),
# record its verdict in DESIGN and commit the decision; only if it says go, snapshot that commit and launch run_d381.sh
# from the snapshot under the power guard, capped so the machine stays at 8 of my organism processes.
set -u
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
G=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/p1164
W=/Users/parzival/workspace/foundation-organism
R=/Users/parzival/workspace/foundation-runs
STUDY=experiments/lm_core/organism/studies/d381_xpsr_claims
need() { for d in 2 4 6 8; do for s in 105 106 107 108; do [ -f $G/XPSR_H${d}_$s.json ] || return 1; done; done
         for s in 105 106 107; do [ -f $G/XPSR_L16_$s.json ] || return 1; done
         for K in 32 8; do for s in 105 106 107 108; do [ -f $G/XPSR_K${K}_$s.json ] || return 1; done; done
         [ -s $G/gate_score.txt ] || return 1; return 0; }
until need; do sleep 60; done
echo "$(date '+%T') 11.164 complete; choosing"
cd $W/$STUDY && $PY choose_d381.py $G > $G/choose_d381.out 2>&1; cat $G/choose_d381.out
GO=$($PY -c "import json; print(json.load(open('$W/$STUDY/decision_d381.json'))['go'])")
T=$(date '+%H:%M')
{ echo ""; echo "**11.165, the decision ($T; choose_d381.py, automatic).** $(tr '\n' ' ' < $G/choose_d381.out)"; } >> $W/experiments/lm_core/nursery_gate_v0/v15/DESIGN.md
cd $W && git add experiments/lm_core/nursery_gate_v0/v15/DESIGN.md $STUDY/decision_d381.json && git commit -q -m "11.165: the decision (choose_d381.py): go $GO

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XW1c2fokzMMzogTPSyykAL"
echo "$(date '+%T') committed $(git rev-parse --short=9 HEAD)"
if [ "$GO" != "True" ]; then echo "$(date '+%T') no go: d381 waits"; exit 0; fi
H=$(git rev-parse --short=9 HEAD)
mkdir -p $R/run-$H && git archive $H | tar -x -C $R/run-$H
others() { echo $(( $(pgrep -f "^$PY -u ([^ ]*/)?(probe_trace|probe_trace2|run_probe)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + 2 * $(pgrep -f "run_experiments.py .*p11[56][0-9]/gate" | wc -l) )); }
echo $(( 8 - $(others) )) > $R/cap-d381
echo "$(date '+%T') snapshot run-$H; cap-d381 $(cat $R/cap-d381)"
cd $R/run-$H/$STUDY && nohup bash run_d381.sh > d381.out 2>&1 &
DRV=$!
nohup $R/power_guard.sh $DRV > $R/power_guard_d381.log 2>&1 &
echo "$(date '+%T') d381 launched (driver $DRV) from run-$H"
while kill -0 $DRV 2>/dev/null; do          # the cap keeper: d381 gets every lane my other jobs leave
  c=$(( 8 - $(others) )); [ "$c" -lt 1 ] && c=1
  [ "$(cat $R/cap-d381)" != "$c" ] && { echo $c > $R/cap-d381; echo "$(date '+%T') cap-d381 $c"; }
  sleep 60
done
echo "$(date '+%T') d381's driver has exited"
