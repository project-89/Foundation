#!/bin/bash
# post_1215.sh RUN: the per-run analyses of one 11.215 ladder run (R: d1215/runs_ks for FCXP0KS, d1215/runs for FCXP0KH): the physics audit (judge_c6h),
# the bound and read certificate (RUN.json.cert.json, H-BOUND/H-READ inputs), the answer column at each checkpoint,
# then 11.214's per-run tools (churn, cascade_ladder, eval_winners, answer_chain at CHAIN_SHARE 0.15).
# Output: scratchpad d1215/post_RUN.txt; prints the short lines.
set -u
N=$1
SP=/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad
R=${R:-/Users/parzival/workspace/foundation-runs/d1215/runs_ks}
case "$R" in *runs_ks*) AUD=judge_c6s.py;; *) AUD=judge_c6h.py;; esac   # the arm's own audit (11.215 amended)
J=/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/studies/d1215_homeostasis
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
F=$R/$N.json
O=$SP/d1215/post_$N.txt
[ -s $F ] || { echo "no $F"; exit 1; }
cd $SP/d1214
$PY $J/$AUD $F > $O 2>&1; echo "${AUD%.py} rc $?" >> $O
echo "== cert" >> $O
$PY - "$F" >> $O 2>&1 <<'EOF'
import json, sys
f = sys.argv[1]
try:
    c = json.load(open(f + ".cert.json"))
except Exception as e:
    print("no cert:", e); raise SystemExit
b = c.get("bound", {})
print("bound holds", b.get("holds"), "max column", round(b.get("max_column", float("nan")), 4),
      "units at bound", b.get("units_at_bound"), "by role", {k: round(v, 3) for k, v in (b.get("max_column_by_role") or {}).items()})
print("filler sum sq by action", [round(x, 1) for x in (b.get("filler_sum_sq_by_action") or [])])
for k in ("owner_recalls", "owner_right", "share_no_filler_lit", "share_other_lit_at_end", "share_certified",
          "share_certified_loose", "min_margin", "winner_power_5pct", "mouth_norm_95pct", "seconds"):
    v = c.get(k)
    print(k, round(v, 4) if isinstance(v, float) else v)
law = json.load(open(f + ".law.json"))
print("max answer column by checkpoint (the last is the trained organism)",
      [(ck["P"], round(ck.get("max_answer_column", float("nan")), 4)) for ck in law["checkpoints"]])
st = law["checkpoints"][-1]["stats"] if law["checkpoints"] else {}
print("answer_bounds", st.get("answer_bounds"), "answer_gain_cut", st.get("answer_gain_cut"), "answer_gain_stops", st.get("answer_gain_stops"))
EOF
for x in churn cascade_ladder eval_winners; do echo "== $x" >> $O; $PY $SP/d1214/$x.py $F >> $O 2>&1; done
echo "== answer_chain 0.15" >> $O; CHAIN_SHARE=0.15 $PY $SP/d1214/answer_chain.py $F >> $O 2>&1
grep -E "C6H|C6S|judge_c6[hs] rc|bound holds|share_no_filler|share_certified |min_margin|max answer column|loss episodes [0-9]+; |largest fall" $O | head -12
grep -A8 "answer_chain 0.15" $O | tail -6
