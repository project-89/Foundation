#!/bin/bash
# d377's judges (DESIGN 11.148), after run_d377.sh: Part S as d368 (the Gate's rungs, S32, S8, C1-C5, C6 with the arm's
# forms), Part C (d353's rule), Part G (judge_g.py against FS4RX_CBP), Part H (judge_h377.py).
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SS="701,702,703,704,705,706,707,708"; CS="711 712 713 714 715 716 717 718"; GS="721 722 723 724 725 726 727 728"
ARM=$($PY -c "import json; print(json.load(open('decision_d380.json'))['arm'])")
CJ=$(cat S/gate.config.json)
{
  for c in ctx0 $ARM; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds $SS --out S/gate; done
  echo "== judge S32 (DESIGN 11.127's claims)"; $PY ../d346_sibling/judge_s32.py S/kworld $ARM $SS
  echo "== judge S8 (d336's S1)"; $PY ../d335_home/judge_s1.py S/kworld $ARM $SS
  echo "== judge C1-C5 (DESIGN 11.99's claims)"; $PY ../d320_eligibility/judge.py S/world $ARM S/gate $ARM $SS
  echo "== judge C6 (the physical audit with the arm's forms)"; $PY judge_c6p380.py S/world $ARM S/gate $ARM $SS
} > S.log 2>&1
CC=$(cat C/results/gate.config.json)
names=$(cut -d'|' -f1 C/arms.txt | tr '\n' ' ')
{
  for a in $names; do echo "== $a"; $PY ../../run_experiments.py --config-json "$CC" --score --configs $a --seeds ${CS// /,} --out C/results/gate; done
  echo "== the rule (d353's C1-C6 on 8 seeds)"
  PYTHONPATH=$(cd ../../../.. && pwd) $PY C/judge_d353.py C/results "$CS" "$CS"
} > C.log 2>&1
{ echo "== the rule (Part G)"; $PY ../d368_fresh/judge_g.py G/trace "$GS" ${ARM}_CBP; } > G.log 2>&1
$PY judge_h380.py H decision_d380.json > H.log 2>&1
cat S.log C.log G.log H.log
