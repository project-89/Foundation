"""11.317: writes chain1d_fine.py from 11.315's chain1d.py (unchanged) with two lines altered: the step is 0.003
in place of 0.02, and the number of sites is read from the environment (CHAIN_N, 1800 if not set). Also writes
pred_new.json: the predicted curves at three pinnings never run (statics and quadrature only).
usage: make_fine.py            run BEFORE any run of this study; the files it writes are committed with it."""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "d1315_conserve1d")
s = open(os.path.join(SRC, "chain1d.py")).read()
old = "N, X0, DT, K0, HALF = 1800, 300, 0.02, 1.0, 250"
new = 'N, X0, DT, K0, HALF = int(os.environ.get("CHAIN_N", "1800")), 300, 0.003, 1.0, 250'
old2 = 'sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))'
new2 = 'sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "d1315_conserve1d"))'
assert s.count(old) == 1 and s.count(old2) == 1
s = s.replace(old, new).replace(old2, new2)
s = s.replace('"""11.315 instrument:', '"""11.317: WRITTEN BY make_fine.py FROM 11.315\'s chain1d.py, do not edit. Step 0.003; sites from CHAIN_N.\n11.315 instrument:', 1)
open(os.path.join(HERE, "chain1d_fine.py"), "w").write(s)
import sys
sys.path.insert(0, SRC)
import predict_static as ps  # noqa: E402
res = {}
for h in (0.01, 0.025, 0.06):
    fx, ln = ps.sums(h, "har", False), ps.sums(h, "har", True)
    top = float(np.sqrt(1.0 - np.sqrt(12.0 * h)))
    vs = [1e-4] + [round(0.02 * k, 2) for k in range(1, 49)]
    c_sp, c_cov = ps.curve("har", "space0", h, vs + [0.999 * top]), ps.curve("har", "cov0", h, vs)
    ex = sorted([r for r in c_sp if r["exists"]], key=lambda r: r["v"])
    res[f"{h:g}"] = dict(h=h, fix=fx, learn=ln, top_closed_form=top, top_quadrature=ps.v_tear("har", "space0", h),
                         P_end=ex[-1]["P"], curve=dict(space0=ex, cov0=sorted([r for r in c_cov if r["exists"]], key=lambda r: r["v"])))
    print(f"h {h:g}: rest energy {ln['E0']:.6f}, S_theta {ln['S_theta']:.6f}, M_cov {ln['M_cov']:.6f}; top speed sqrt(1 - sqrt(12 h)) = {top:.4f} "
          f"(quadrature {res[f'{h:g}']['top_quadrature']:.4f}); momentum there {ex[-1]['P']:.4f}; steepest bond at rest {ln['steepest']:.3f}")
json.dump(res, open(os.path.join(HERE, "pred_new.json"), "w"), indent=1)
