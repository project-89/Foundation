#!/usr/bin/env python3
"""Is D11's / step 2b's x32 drop a numerical-guard artifact? Re-run the step-2b G2 job at x16 and x32 with amp_max
raised from 6 (W1's guard, documented as never binding) to 30, dev seeds 101-103, 48 per cue; compare with the
guarded numbers (x16 0.627, x32 0.375)."""
import dataclasses, json, os, sys
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402


def job(args):
    mult, seed = args
    import probe_d6_churn as D6
    import probe_d10_clamp as D10
    P_ = D6.P
    org, lr = D6.make_build("none")("d6-none", "native", seed, 60)
    org.phys = dataclasses.replace(org.phys, clamp_strength=6.0 * mult, amp_max=30.0)
    world = P_.G.make_factor_world(seed, "G2")
    P_.G2.train(lr, org, world, world.cues("train"), 48, np.random.default_rng([seed, 7, 60]), np.random.default_rng([seed, 8, 60]), False)
    import organism_w1 as ow
    erng = np.random.default_rng(5); cues, masks = [], []
    for c in world.cues("test"):
        n, m = world.present(c, erng, 8); cues.append(n); masks.append(m)
    cue, mask = np.concatenate(cues), np.concatenate(masks)
    q = np.zeros(org.N); q[org.body.hidden] -= lr.quench
    w, _ = ow.langevin(ow.init_state(erng, cue.shape[0], org.N), org, erng, org.phys.query_steps, cue, mask, mu_extra=q)
    return {"mult": mult, "seed": seed, "G2_organ": D10.organ_eval(lr, org, world, "test", 1),
            "amp_P_max": float(np.abs(w[:, ow.P]).max()), "amp_P_mean": float(np.abs(w[:, ow.P])[mask].mean())}


if __name__ == "__main__":
    rows = []
    with mp.get_context("spawn").Pool(6) as pool:
        for r in pool.imap_unordered(job, [(m, s) for s in (101, 102, 103) for m in (16, 32)]):
            rows.append(r); print(json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()}), flush=True)
    for m in (16, 32):
        R = [r for r in rows if r["mult"] == m]
        print(f"x{m} amp_max=30: G2 organ {np.mean([r['G2_organ'] for r in R]):.3f}  |w_P| mean {np.mean([r['amp_P_mean'] for r in R]):.2f} max {max(r['amp_P_max'] for r in R):.2f}")
