#!/usr/bin/env python3
"""Formal check for the progress-only NPD repair (Meter v2; LMHYP-0031 instrument). One focused build, a standalone
axiom audit of every theorem, and four hostile mutations that must FAIL. Each mutation is a mathematically FALSE variant
of a load-bearing statement. No science runs; no retry.
  S1 canon depth = progress depth (terminal count dropped)   S2 a shattered level has progress depth 1
  S3 two cliques read canon depth 1                          S4 canon depth <= progress depth (no +1 slack)
Writes one JSON result to the --out path.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
BASE = ROOT / "Foundation" / "Rung0_Substrate"
BLESSED = {"propext", "Classical.choice", "Quot.sound"}
MODULES = {
    "NestedDepthProgress": {
        "ns": "Foundation.Rung0.",
        "owned": ('npdProgress', 'shatterEnd', 'shatterEnd_le_one', 'npd_eq_npdProgress_add_shatterEnd', 'npdProgress_le_npd', 'npd_le_npdProgress_add_one', 'npd_eq_one_of_shatter', 'npdProgress_eq_zero_of_shatter', 'twoCliques', 'twoNodes', 'npd_twoCliques', 'npdProgress_twoCliques', 'npd_twoNodes', 'npdProgress_twoNodes', 'node_npd_eq_npdProgress_add_shatterEnd', 'node_npd_eq_one_of_shatter', 'node_npdProgress_eq_zero_of_shatter', 'node_npd_twoCliques'),
        "theorems": ('shatterEnd_le_one', 'npd_eq_npdProgress_add_shatterEnd', 'npdProgress_le_npd', 'npd_le_npdProgress_add_one', 'npd_eq_one_of_shatter', 'npdProgress_eq_zero_of_shatter', 'npd_twoCliques', 'npdProgress_twoCliques', 'npd_twoNodes', 'npdProgress_twoNodes'),
    },
}
MUTATIONS = {
    "S1_no_terminal_count": ("NestedDepthProgress",
        '    npd comp n = npdProgress comp n + shatterEnd comp n := by',
        '    npd comp n = npdProgress comp n := by'),
    "S2_shatter_progress_one": ("NestedDepthProgress",
        '    npdProgress comp n = 0 := by\n  rw [npdProgress, dif_neg (by omega)]',
        '    npdProgress comp n = 1 := by\n  rw [npdProgress, dif_neg (by omega)]'),
    "S3_two_cliques_canon_one": ("NestedDepthProgress",
        'theorem npd_twoCliques : npd twoCliques 12 = 2 := by',
        'theorem npd_twoCliques : npd twoCliques 12 = 1 := by'),
    "S4_no_plus_one_slack": ("NestedDepthProgress",
        'theorem npd_le_npdProgress_add_one (comp : ℕ → ℕ) (n : ℕ) : npd comp n ≤ npdProgress comp n + 1 := by',
        'theorem npd_le_npdProgress_add_one (comp : ℕ → ℕ) (n : ℕ) : npd comp n ≤ npdProgress comp n := by'),
}
ESCAPES = re.compile(r"\b(sorry|admit|native_decide|sorryAx|implemented_by|extern)\b|^\s*(axiom|opaque|unsafe|partial)\b", re.M)
DECL = re.compile(r"^(?:noncomputable )?(?:def|theorem|structure|abbrev) ([A-Za-z_][A-Za-z_0-9.']*)", re.M)


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def run(cmd, timeout):
    t0 = time.time()
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=timeout)
    return p.returncode, (p.stdout + p.stderr), round(time.time() - t0, 1)


def main():
    out = Path(sys.argv[sys.argv.index("--out") + 1])
    out.parent.mkdir(parents=True, exist_ok=True)
    res = {"modules": {}}
    texts = {}
    for name, spec in MODULES.items():
        raw = (BASE / f"{name}.lean").read_bytes()
        text = raw.decode()
        texts[name] = text
        if ESCAPES.search(text):
            raise SystemExit(f"forbidden proof escape in {name}")
        names = tuple(DECL.findall(text))
        if names != spec["owned"]:
            raise SystemExit(f"declaration list mismatch in {name}: {names}")
        res["modules"][name] = {"source": f"Foundation/Rung0_Substrate/{name}.lean", "source_sha256": sha(raw),
                                "bytes": len(raw), "declarations": list(names)}
    targets = [f"Foundation.Rung0_Substrate.{n}" for n in MODULES]
    code, log, secs = run(["lake", "--no-cache", "build", *targets], 7200)
    res["build"] = {"returncode": code, "seconds": secs, "log_tail": log[-2000:]}
    if code != 0:
        out.write_text(json.dumps(res, indent=1, sort_keys=True))
        raise SystemExit("build failed")
    with tempfile.TemporaryDirectory() as td:
        ax = Path(td) / "Axioms.lean"
        lines = [f"import {t}" for t in targets]
        for name, spec in MODULES.items():
            lines += [f"#print axioms {spec['ns']}{t}" for t in spec["theorems"]]
        ax.write_text("\n".join(lines) + "\n")
        code, log, secs = run(["lake", "env", "lean", str(ax)], 3600)
        flat = log.replace("\n", " ")
        bases, ok = {}, code == 0
        for name, spec in MODULES.items():
            for t in spec["theorems"]:
                m = re.search(re.escape(spec["ns"] + t) + r"' depends on axioms: \[([^\]]*)\]", flat)
                b = sorted(x.strip() for x in m.group(1).split(",")) if m else None
                bases[f"{name}.{t}"] = b
                ok = ok and b is not None and set(b) <= BLESSED
        res["axioms"] = {"returncode": code, "bases": bases, "all_blessed": ok, "theorem_count": len(bases)}
        muts = {}
        for mname, (module, old, new) in MUTATIONS.items():
            text = texts[module]
            if text.count(old) != 1:
                raise SystemExit(f"mutation anchor not unique: {mname}")
            mp = Path(td) / f"{mname}.lean"
            mp.write_text(text.replace(old, new))
            code, log, secs = run(["lake", "env", "lean", str(mp)], 3600)
            muts[mname] = {"module": module, "returncode": code, "failed_as_required": code != 0, "seconds": secs,
                           "first_error": next((ln for ln in log.splitlines() if "error" in ln), "")[-400:]}
        res["hostile_mutations"] = muts
    res["verdict"] = ("FORMAL_CHECK_PASS" if res["axioms"]["all_blessed"]
                      and all(v["failed_as_required"] for v in res["hostile_mutations"].values()) else "FORMAL_CHECK_FAIL")
    out.write_text(json.dumps(res, indent=1, sort_keys=True))
    print(json.dumps({"verdict": res["verdict"], "axioms_all_blessed": res["axioms"]["all_blessed"],
                      "theorems": res["axioms"]["theorem_count"],
                      "mutations": {k: v["failed_as_required"] for k, v in res["hostile_mutations"].items()}}))


if __name__ == "__main__":
    main()
