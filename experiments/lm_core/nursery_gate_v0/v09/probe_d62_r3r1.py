#!/usr/bin/env python3
"""D62 = Gate R3 (delay + maintenance + SAVE / TERMINATE / FRESH-PROCESS restart) and R1 (cue decodable from the
unclamped units within one settle) for V011d at FULL budget on dev 101-108 (the registered harness's r3/r1 suites)."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gate_v011 as G11  # noqa: E402
import suites_v011 as S11  # noqa: E402


def job(seed):
    t0 = time.time()
    b = G11._r3_build(G11.CAND)
    r3 = S11.suite_r3(b, seed, G11.G.CFG["per_cue"]); r1 = S11.suite_r1(b, seed)
    return {"seed": seed, "secs": round(time.time() - t0, 1), "r3": r3, "r1": r1}


if __name__ == "__main__":
    rows = []
    with mp.get_context("spawn").Pool(8) as pool:
        for r in pool.imap_unordered(job, list(range(101, 109))):
            rows.append(r); print(json.dumps({"seed": r["seed"], "secs": r["secs"], "retained": r["r3"]["retained"],
                                              "prelearn": r["r3"]["A_restart_prelearning"], "reset": r["r3"]["A_memory_reset"],
                                              "nomaint": r["r3"]["A_restart_no_maintenance"], "A": r["r3"]["A_after_A"],
                                              "r1_acc": r["r1"]["acc"], "r1_p": r["r1"]["p_value"]}), flush=True)
            json.dump(rows, open(os.path.join(HERE, "artifacts", "dev", "probe_d62_r3r1.json"), "w"), indent=1)
