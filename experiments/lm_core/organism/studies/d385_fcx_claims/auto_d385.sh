#!/bin/bash
# DESIGN 11.189: when every development run choose_d385.py reads has reported (11.184's guards, 11.185's re-screen), run
# it (11.164's lines), record its verdict in DESIGN and commit the decision; only if it says go, take a slim snapshot of
# that commit and launch run_d385.sh from it under the power guard (shared cap of 8, counted in run_d385.sh).
set -u
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SP=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad
P84=$SP/p1184; P85=$SP/p1185
W=/Users/parzival/workspace/foundation-organism
R=/Users/parzival/workspace/foundation-runs
STUDY=experiments/lm_core/organism/studies/d385_fcx_claims
need() { for d in 2 4 6; do for s in 105 106 107 108; do [ -f $P85/FCX_H${d}_$s.json ] || return 1; done; done
         for s in 107 108; do [ -f $P85/FCX_H8_$s.json ] || return 1; done
         for s in 105 106; do [ -f $P84/FC_H8_${s}_t0.json ] || return 1; done
         for s in 105 106 107 108; do [ -f $P84/FC_L16_$s.json ] || return 1; done
         for K in 32 8; do for s in 105 106 107 108; do [ -f $P85/FCX_K${K}_$s.json ] || return 1; done; done
         [ -s $P84/gate_score.txt ] || return 1; return 0; }
until need; do sleep 60; done
echo "$(date '+%T') 11.184 and 11.185 complete; choosing"
cd $W/$STUDY && $PY choose_d385.py $P84 $P85 > $SP/choose_d385.out 2>&1; cat $SP/choose_d385.out
GO=$($PY -c "import json; print(json.load(open('$W/$STUDY/decision_d385.json'))['go'])")
T=$(date '+%H:%M')
{ echo ""; echo "**11.189, the decision ($T; choose_d385.py, automatic).** $(tr '\n' ' ' < $SP/choose_d385.out)"; } >> $W/experiments/lm_core/nursery_gate_v0/v15/DESIGN.md
cd $W && git add experiments/lm_core/nursery_gate_v0/v15/DESIGN.md $STUDY/decision_d385.json && git commit -q -m "11.189: the decision (choose_d385.py): go $GO

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
echo "$(date '+%T') committed $(git rev-parse --short=9 HEAD)"
if [ "$GO" != "True" ]; then echo "$(date '+%T') no go: d385 waits"; exit 0; fi
H=$(git rev-parse --short=9 HEAD)
mkdir -p $R/run-$H && git archive $H experiments/lm_core/__init__.py experiments/lm_core/organism experiments/lm_core/nursery_gate_v0 | tar -x -C $R/run-$H
echo "$(date '+%T') slim snapshot run-$H ($(du -sh $R/run-$H | cut -f1))"
cd $R/run-$H/$STUDY && nohup bash run_d385.sh > d385.out 2>&1 &
DRV=$!
nohup $R/power_guard.sh $DRV > $SP/power_guard_d385.log 2>&1 &
echo "$(date '+%T') d385 launched (driver $DRV) from run-$H"
