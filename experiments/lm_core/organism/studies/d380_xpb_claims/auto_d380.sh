#!/bin/bash
# DESIGN 11.163: when 11.159's KEEP guards and 11.159 (b)'s Gate have all reported, run choose_d380.py (the preregistered
# lines), record its verdict in DESIGN, and, only if it says go, commit the decision, snapshot that commit and launch
# run_d380.sh from the snapshot under the power guard, capped so the machine stays at 8 of my organism processes.
set -u
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
G=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/p1159
W=/Users/parzival/workspace/foundation-organism
R=/Users/parzival/workspace/foundation-runs
STUDY=experiments/lm_core/organism/studies/d380_xpb_claims
need() { for d in 2 4 6 8; do for s in 105 106 107 108; do [ -f $G/XPB_H${d}_$s.json ] || return 1; done; done
         for K in 32 8; do for s in 105 106 107 108; do [ -f $G/XPB_K${K}_$s.json ] || return 1; done; done
         [ -s $G/gate_clip_score.txt ] || return 1; return 0; }
until need; do sleep 60; done
echo "$(date '+%T') all guards in; choosing"
cd $W/$STUDY && $PY choose_d380.py $G > $G/choose_d380.out 2>&1; cat $G/choose_d380.out
GO=$($PY -c "import json; print(json.load(open('$W/$STUDY/decision_d380.json'))['go'])")
T=$(date '+%H:%M')
{ echo ""; echo "**11.163, the decision ($T; choose_d380.py, automatic).** $(tr '\n' ' ' < $G/choose_d380.out)"; } >> $W/experiments/lm_core/nursery_gate_v0/v15/DESIGN.md
cd $W && git add experiments/lm_core/nursery_gate_v0/v15/DESIGN.md $STUDY/decision_d380.json && git commit -q -m "11.163: the decision (choose_d380.py): go $GO

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XW1c2fokzMMzogTPSyykAL"
echo "$(date '+%T') committed $(git rev-parse --short=9 HEAD)"
if [ "$GO" != "True" ]; then echo "$(date '+%T') no go: d380 waits"; exit 0; fi
H=$(git rev-parse --short=9 HEAD)
mkdir -p $R/run-$H && git archive $H | tar -x -C $R/run-$H
others() { echo $(( $(pgrep -f "^$PY -u ([^ ]*/)?(probe_trace|probe_trace2|run_probe)\.py" | wc -l) + $(pgrep -f "pytest -q lm_core" | wc -l) + 2 * $(pgrep -f "run_experiments.py .*p1159/gate" | wc -l) )); }
others=$(others)
echo $(( 8 - others )) > $R/cap-d380
echo "$(date '+%T') snapshot run-$H; cap-d380 $(cat $R/cap-d380) (others $others)"
cd $R/run-$H/$STUDY && nohup bash run_d380.sh > d380.out 2>&1 &
DRV=$!
nohup $R/power_guard.sh $DRV > $R/power_guard_d380.log 2>&1 &
echo "$(date '+%T') d380 launched (driver $DRV) from run-$H"
while kill -0 $DRV 2>/dev/null; do          # the cap keeper: d380 gets every lane my other jobs leave
  c=$(( 8 - $(others) )); [ "$c" -lt 1 ] && c=1
  [ "$(cat $R/cap-d380)" != "$c" ] && { echo $c > $R/cap-d380; echo "$(date '+%T') cap-d380 $c"; }
  sleep 60
done
echo "$(date '+%T') d380's driver has exited"
