#!/usr/bin/env python3
"""d132 receipt: the Lean selection contract instantiated on the organism's registers.

Lean (Foundation/Rung0_Substrate): `physicalSelector_eq_ideal_of_scoreError` (MarginStablePhysicalSelection.lean):
if the ideal score has a winner with `HasWinnerMargin ideal w delta` (every competitor + 2 delta lies below the
winner) and the physical score satisfies `UniformScorePerturbation ideal physical delta` (|physical - ideal| <= delta
for every candidate), then the top-one selections agree.

Instantiation per presentation (probe_d132 rows, trained cues): candidates = the 16 registers; ideal score =
f(key_match), the digital address statistic mapped into module-power units by a cubic fitted over all
(presentation, register) pairs of the state; physical score = the settled module power A_m (mean of the B replicas)
of a free competition settle; delta = max_m |A_m - f(km_m)| (the uniform bound, per presentation). A presentation is
CERTIFIED when the margin condition holds; there the theorem forces physical = digital selection, so agreement on
certified presentations must be 1 (a check of the instantiation). Coverage = the certified fraction.
argv: PROBE_JSONL [PROBE_JSONL ...]   (variant key via env MC_VARIANT, default lam1_clamp96_noorgan)"""
import json, os, sys  # noqa: E401
import numpy as np


def receipt(path, variant):
    rows = [json.loads(line) for line in open(path)]
    rows = [r for r in rows if r["trained"] and variant in r.get("free", {})]
    km = np.array([r["km_all"] for r in rows])
    A = np.array([r["free"][variant]["A_mean"] for r in rows])
    f = np.poly1d(np.polyfit(km.ravel(), A.ravel(), 3))
    ideal = f(km)
    delta = np.abs(A - ideal).max(1)
    srt = np.sort(ideal, 1)
    cert = (srt[:, -1] - srt[:, -2]) > 2 * delta
    agree = ideal.argmax(1) == A.argmax(1)
    return {"state": os.path.basename(path), "n": len(rows), "coverage": float(cert.mean()),
            "agree_certified": float(agree[cert].mean()) if cert.any() else None, "agree_all": float(agree.mean()),
            "agree_uncertified": float(agree[~cert].mean()) if (~cert).any() else None,
            "delta_median": float(np.median(delta))}


def main():
    variant = os.environ.get("MC_VARIANT", "lam1_clamp96_noorgan")
    for p in sys.argv[1:]:
        print(json.dumps(receipt(p, variant)))


if __name__ == "__main__":
    main()
