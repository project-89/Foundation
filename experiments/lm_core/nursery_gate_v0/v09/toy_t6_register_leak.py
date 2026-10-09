#!/usr/bin/env python3
"""T6: is the trained-organism organ read depressed by LEAKAGE from the register network? T5: the same learned T reads
better in a FRESH body than in the organism that trained it (x1 0.435 vs 0.26; phase16 0.586 vs 0.375; x16 0.685 vs
0.63). The body has no direct P-L couplings; learned couplings reach the read only through the hidden (register) units
(P-H, L-H, H-H), which the organ read quenches by mu_extra -4 but which are SUBCRITICAL (bistable) and may still switch
on when driven. Read the trained organism's organ three ways: default quench 4; quench 16; hidden fully DISCONNECTED (all
couplings touching H zeroed for the read). Bodies x1, phase16, x16; G2 48 per cue; seeds 101-103. Also report the mean
hidden amplitude during the default read."""
import dataclasses, json, os, sys
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
BODIES = {"x1": ("full", 1), "phase16": ("phase", 16), "x16": ("full", 16)}


def job(args):
    body, seed = args
    import probe_d6_churn as D6, body_modes as BM, organism_w1 as ow
    from organism_w1 import L, decode, init_state
    BM.install()
    P_ = D6.P
    kind, m = BODIES[body]
    org, lr = D6.make_build("none")("d6-none", "native", seed, 60)
    if kind == "full":
        org.phys = dataclasses.replace(org.phys, clamp_strength=6.0 * m, amp_max=30.0)
    else:
        org.body_mode, org.body_mult = kind, m
    world = P_.G.make_factor_world(seed, "G2")
    P_.G2.train(lr, org, world, world.cues("train"), 48, np.random.default_rng([seed, 7, 60]), np.random.default_rng([seed, 8, 60]), False)
    H = np.arange(org.N)[org.body.hidden]

    def read(quench, disconnect):
        rng = np.random.default_rng([P_.G.EVAL_SEED, 1]); dyn = np.random.default_rng([P_.G.EVAL_SEED, 2, 1])
        cues, masks, truth = [], [], []
        for c in world.cues("test"):
            n, mk = world.present(c, rng, P_.G.EVAL_REPS); cues.append(n); masks.append(mk); truth += [world.rule[c]] * P_.G.EVAL_REPS
        cue, mask = np.concatenate(cues), np.concatenate(masks)
        q = np.zeros(org.N); q[H] -= quench
        C0 = org.C
        if disconnect:
            C = org.C.copy(); C[H, :] = 0; C[:, H] = 0; org.C = C
        try:
            w, _ = ow.langevin(init_state(dyn, cue.shape[0], org.N), org, dyn, org.phys.query_steps, cue, mask, mu_extra=q)
        finally:
            org.C = C0
        return float(np.mean(decode(w[:, L], world.action_codes) == np.array(truth))), float(np.abs(w[:, H]).mean())

    a4, h4 = read(4.0, False); a16, h16 = read(16.0, False); ad, hd = read(4.0, True)
    return {"body": body, "seed": seed, "quench4": a4, "quench16": a16, "disconnected": ad, "hidden_amp_q4": h4, "hidden_amp_q16": h16}


if __name__ == "__main__":
    rows = []
    with mp.get_context("spawn").Pool(6) as pool:
        for r in pool.imap_unordered(job, [(b, s) for s in (101, 102, 103) for b in BODIES]):
            rows.append(r); print(json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()}), flush=True)
    json.dump(rows, open(os.path.join(HERE, "artifacts", "dev", "toy_t6_register_leak.json"), "w"), indent=1)
    print("\nbody      quench4  quench16  disconnected  hidden|w| q4  (T5 fresh-body read of the same T: x1 .435 phase16 .586 x16 .685)")
    for b in BODIES:
        R = [r for r in rows if r["body"] == b]; mm = lambda k: np.mean([r[k] for r in R])
        print(f"{b:8s}  {mm('quench4'):7.3f}  {mm('quench16'):8.3f}  {mm('disconnected'):12.3f}  {mm('hidden_amp_q4'):11.3f}")
