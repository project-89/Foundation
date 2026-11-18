"""11.305, a reading prepared before the judge's output was read; no line. The lengths of the answer columns
(each hidden unit's couplings to the mouth) in a pickled organism, against AnswerStiffness.lean's two marks: the cap
kappa, and 0.618 kappa (below it a soft-capped column is turned more by a write than a fixed-length one; exponent 2).
usage: read_columns.py SNAPSHOT_EXPERIMENTS_DIR LABEL=PKL [LABEL=PKL ...]"""
import pickle
import sys

import numpy as np

GOLD = (np.sqrt(5.0) - 1.0) / 2.0


def main():
    exp = sys.argv[1]
    sys.path[:0] = [exp, exp + "/lm_core/organism"]
    print(f"{'label':10s} {'form':8s} {'kappa':>5s} {'units':>6s} {'held':>6s} {'min':>6s} {'median':>6s} {'mean':>6s} {'max':>6s} "
          f"{'<0.618k':>8s} {'>=0.95k':>8s} {'at k':>6s} {'regs held':>9s} {'units/reg':>9s}")
    for item in sys.argv[2:]:
        label, path = item.split("=", 1)
        with open(path, "rb") as f:
            org = pickle.load(f)
        C, mouth = org.body.C, np.asarray(org._mouth_units)
        hidden = np.arange(org.body.first_hidden, C.shape[0])
        norms = np.linalg.norm(C[np.ix_(mouth, hidden)], axis=0)
        kappa = getattr(org, "answer_bound", None)
        form = getattr(org, "answer_bound_form", "rescale")
        held = norms[norms > 0.0]
        k = float(kappa) if kappa is not None else float("nan")
        per_reg = [len(org.body.register_units(m)) for m in range(org.body.registers)]
        regs_held = sum(int(np.linalg.norm(C[np.ix_(mouth, org.body.register_units(m))]) > 0.0) for m in range(org.body.registers))
        herm = float(np.abs(C - C.conj().T).max())
        if len(held) == 0:
            print(f"{label:10s} {form:8s} {k:5.2f} {len(hidden):6d} {0:6d}   (no column held)")
            continue
        print(f"{label:10s} {form:8s} {k:5.2f} {len(hidden):6d} {len(held):6d} {held.min():6.3f} {np.median(held):6.3f} {held.mean():6.3f} "
              f"{held.max():6.3f} {np.mean(held < GOLD * k):8.3f} {np.mean(held >= 0.95 * k):8.3f} {np.mean(np.abs(held - k) <= 1e-9):6.3f} "
              f"{regs_held:9d} {min(per_reg)}-{max(per_reg):<6d}  |C - C^H| {herm:.0e}")
        q = np.quantile(held / k, [0.1, 0.25, 0.5, 0.75, 0.9])
        print(f"{'':10s} held columns over kappa, deciles 10/25/50/75/90: " + " ".join(f"{x:.3f}" for x in q)
              + f"; mean soft gain 1 - (r/k)^2 over held: {np.mean(np.maximum(0.0, 1.0 - (held / k) ** 2)):.3f}")


if __name__ == "__main__":
    main()
