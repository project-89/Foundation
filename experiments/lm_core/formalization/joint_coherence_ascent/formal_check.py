#!/usr/bin/env python3
"""Formal check for JointCoherenceAscent.lean (LMHYP-0044). One focused build, a standalone axiom audit, and three
hostile mutations that must FAIL. No science runs; no retry.

1. SOURCE AUDIT: no proof escapes (sorry, admit, native_decide, sorryAx, axiom, opaque, unsafe, partial), and the exact
   ordered declaration list below.
2. BUILD: `lake --no-cache build Foundation.Rung0_Substrate.JointCoherenceAscent` against the verified canonical cache.
3. AXIOMS: `#print axioms` for every theorem; each basis must be a subset of the blessed three
   (propext, Classical.choice, Quot.sound).
4. HOSTILE MUTATIONS: each is a false variant of a load-bearing statement, elaborated with `lake env lean` from a
   temporary copy; each MUST fail to elaborate:
     M1 flipped mobility sign:        clrDrift = +m (U' - c)
     M2 Euclidean (no R0) mobility:   clrDrift = -eta (U' - c)
     M3 wrong dissipation sign:       d/dt G = -|grad H|^2 + sum m (u - c)^2
Writes one JSON result to the --out path.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SRC = ROOT / "Foundation" / "Rung0_Substrate" / "JointCoherenceAscent.lean"
MODULE = "Foundation.Rung0_Substrate.JointCoherenceAscent"
BLESSED = {"propext", "Classical.choice", "Quot.sound"}
OWNED = ("bondDiff", "energy", "phaseGrad", "sum_mul_phaseGrad", "joint_dissipation", "joint_descent",
         "clrMobility", "clrCostSlope", "clrDrift_eq_mobility_form", "clrMobility_nonneg", "clrCost",
         "clrCost_hasDerivAt", "freeCapital", "joint_coherence_ascent", "node_joint_dissipation",
         "node_clrDrift_eq_mobility_form", "node_joint_coherence_ascent")
THEOREMS = ("sum_mul_phaseGrad", "joint_dissipation", "joint_descent", "clrDrift_eq_mobility_form",
            "clrMobility_nonneg", "clrCost_hasDerivAt", "joint_coherence_ascent")
NS = "Foundation.Rung0.JointCoherenceAscent."
MUTATIONS = {
    "M1_flipped_mobility_sign": (
        "    clrDrift η r c k = -(clrMobility η k) * (clrCostSlope r k - c) := by",
        "    clrDrift η r c k = (clrMobility η k) * (clrCostSlope r k - c) := by"),
    "M2_euclidean_mobility": (
        "    clrDrift η r c k = -(clrMobility η k) * (clrCostSlope r k - c) := by",
        "    clrDrift η r c k = -(η) * (clrCostSlope r k - c) := by"),
    "M3_wrong_dissipation_sign": (
        "      (-(∑ i, phaseGrad g (φ t) (k t) i ^ 2) -\n        ∑ e, mob (k t e) * (u (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) t := by",
        "      (-(∑ i, phaseGrad g (φ t) (k t) i ^ 2) +\n        ∑ e, mob (k t e) * (u (k t e) - Real.cos (bondDiff g (φ t) e)) ^ 2) t := by"),
}


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def run(cmd, timeout):
    t0 = time.time()
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=timeout)
    return p.returncode, (p.stdout + p.stderr), round(time.time() - t0, 1)


def main():
    out = Path(sys.argv[sys.argv.index("--out") + 1])
    out.parent.mkdir(parents=True, exist_ok=True)
    source = SRC.read_bytes()
    text = source.decode()
    res = {"module": MODULE, "source": str(SRC.relative_to(ROOT)), "source_sha256": sha(source)}
    if re.search(r"\b(sorry|admit|native_decide|sorryAx)\b|^\s*(axiom|opaque|unsafe|partial)\b", text, re.M):
        raise SystemExit("forbidden proof escape in source")
    names = tuple(m.group(1) for m in re.finditer(r"^(?:noncomputable )?(?:def|theorem|structure) ([A-Za-z_][A-Za-z_0-9]*)", text, re.M))
    names = tuple(n for n in names if n != "BondGraph")
    if names != OWNED:
        raise SystemExit(f"declaration list mismatch: {names}")
    res["declarations"] = list(names)
    code, log, secs = run(["lake", "--no-cache", "build", MODULE], 3600)
    res["build"] = {"returncode": code, "seconds": secs, "log_tail": log[-2000:]}
    if code != 0:
        out.write_text(json.dumps(res, indent=1, sort_keys=True))
        raise SystemExit("build failed")
    with tempfile.TemporaryDirectory() as td:
        ax = Path(td) / "Axioms.lean"
        ax.write_text("import " + MODULE + "\n" + "".join(f"#print axioms {NS}{t}\n" for t in THEOREMS))
        code, log, secs = run(["lake", "env", "lean", str(ax)], 1800)
        bases = {}
        for t in THEOREMS:
            m = re.search(re.escape(NS + t) + r"' depends on axioms: \[([^\]]*)\]", log, re.S)
            bases[t] = sorted(x.strip() for x in m.group(1).replace("\n", " ").split(",")) if m else None
        res["axioms"] = {"returncode": code, "bases": bases,
                         "all_blessed": code == 0 and all(b is not None and set(b) <= BLESSED for b in bases.values())}
        muts = {}
        for name, (old, new) in MUTATIONS.items():
            if text.count(old) != 1:
                raise SystemExit(f"mutation anchor not unique: {name}")
            mp = Path(td) / f"{name}.lean"
            mp.write_text(text.replace(old, new))
            code, log, secs = run(["lake", "env", "lean", str(mp)], 1800)
            muts[name] = {"returncode": code, "failed_as_required": code != 0, "seconds": secs,
                          "first_error": next((ln for ln in log.splitlines() if "error" in ln), "")[:300]}
        res["hostile_mutations"] = muts
    res["verdict"] = ("FORMAL_CHECK_PASS" if res["axioms"]["all_blessed"]
                      and all(v["failed_as_required"] for v in res["hostile_mutations"].values()) else "FORMAL_CHECK_FAIL")
    out.write_text(json.dumps(res, indent=1, sort_keys=True))
    print(json.dumps({"verdict": res["verdict"], "axioms_all_blessed": res["axioms"]["all_blessed"],
                      "mutations": {k: v["failed_as_required"] for k, v in res["hostile_mutations"].items()}}))


if __name__ == "__main__":
    main()
