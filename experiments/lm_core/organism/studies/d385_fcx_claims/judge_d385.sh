#!/bin/bash
# d385's judges (DESIGN 11.189), after run_d385.sh: Part S as d381 (the Gate's rungs, S32, S8, C1-C5, C6 with the arm's
# forms, family credit among them), Part H (judge_h385.py), Part L (judge_l385.py).
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SS="701,702,703,704,705,706,707,708"
ARM=$($PY -c "import json; print(json.load(open('decision_d385.json'))['arm'])")
CJ=$(cat S/gate.config.json)
{
  for c in ctx0 $ARM; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds $SS --out S/gate; done
  echo "== judge S32 (DESIGN 11.127's claims)"; $PY ../d346_sibling/judge_s32.py S/kworld $ARM $SS
  echo "== judge S8 (d336's S1)"; $PY ../d335_home/judge_s1.py S/kworld $ARM $SS
  echo "== judge C1-C5 (DESIGN 11.99's claims)"; $PY ../d320_eligibility/judge.py S/world $ARM S/gate $ARM $SS
  echo "== judge C6 (the physical audit with the arm's forms)"; $PY judge_c6p385.py S/world $ARM S/gate $ARM $SS
} > S.log 2>&1
$PY judge_h385.py H decision_d385.json > H.log 2>&1
$PY judge_l385.py L decision_d385.json > L.log 2>&1
cat S.log H.log L.log
