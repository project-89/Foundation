#!/usr/bin/env python3
"""D11b (dev): the missing cell for choosing the v0.9 clamp. G1 and G2 at clamp x4 for the native role and the frozen
and shuffled controls (D10/D11 measured them at x16 only; D11's bandit showed x4 is the only dose whose organ-read B
clears 0.70 on every dev seed). Same harness as D11 (probe_d11_clamp_gate.job)."""
import json, os, sys
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import probe_d11_clamp_gate as D11  # noqa: E402

if __name__ == "__main__":
    jobs = [("v08x4", g, r, s) for s in (101, 102, 103, 104) for g in ("G2", "G1") for r in ("native", "frozen", "shuffled")]
    rows = []
    out = os.path.join(HERE, "artifacts", "dev", "probe_d11b_x4.json")
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "4"))) as pool:
        for r in pool.imap_unordered(D11.job, jobs):
            rows.append(r)
            print(json.dumps({"arm": r["arm"], "suite": r["suite"], "role": r["role"], "seed": r["seed"], "secs": r["secs"],
                              "side": [(e["which"], e["key"], round(e["acc"], 3), round(e["organ"], 3)) for e in r["side"]]}), flush=True)
            json.dump(rows, open(out, "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
