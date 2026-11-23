"""Post hoc, part 8 of the look at 11.352's runs: the effective settings and the final counters of the six stored
organisms, read from their pickles. usage: posthoc_353_pkl.py RUNS_ROOT SNAPSHOT_STUDIES. Unpickles only; no dynamics."""
import os
import pickle
import sys

import numpy as np

R, S = sys.argv[1], sys.argv[2]
sys.path[:0] = [os.path.join(S, "d1213_law")]
import run_probe  # noqa: E402,F401  (its imports put the organism package on the path, as pm_report.py does)

print("PART 8. effective settings (the first organism's, B107_t0; the six agree) and the final counters of the six organisms")
first = True
for n in [f"{a}107_t{t}" for a in "BF" for t in (0, 1, 2)]:
    org = pickle.load(open(f"{R}/d1352/runs/{n}.final.pkl", "rb"))
    if first:
        first = False
        for k in ("evidence", "evidence_address", "write_target", "failure_credit", "failure_write", "protect", "failure_cut",
                  "failure_rule", "gain_split", "context_mode", "selection", "cycle", "nudge", "learning_rate"):
            print(f"   {k}: {getattr(org, k, 'no attribute')!r}")
        print("   registers:", org.body.registers)
    st, c = org.filing.stats, np.asarray(org.filing.confidence)
    print(f"   {n}: measure_first {getattr(org, 'measure_first', None)}; lit set read for the write {st.get('lit_writes', 0)} times, none lit "
          f"{st.get('lit_writes_none', 0)}, more than one {st.get('lit_writes_multi', 0)}, routed home not among them {st.get('lit_writes_not_routed', 0)}; "
          f"outcome's address read {st.get('outcome_lit', 0)} times, none lit {st.get('outcome_lit_none', 0)}, more than one {st.get('outcome_lit_multi', 0)}; "
          f"homes with confidence at least 0.9: {int((c >= 0.9).sum())}, 0.5 to 0.9: {int(((c >= 0.5) & (c < 0.9)).sum())}")
