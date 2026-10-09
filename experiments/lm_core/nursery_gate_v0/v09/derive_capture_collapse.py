#!/usr/bin/env python3
"""Derivation step 2b (dev): DATA COLLAPSE on the capture fraction. The exact two-body capture law (ReciprocalBackAction
(B)) says a reader with back-action force B on an input held with tangential stiffness k_t drags the input toward the
reader's own state by the fraction c = B / (k_t + B) (small-angle form of tan d = g sin psi / (k + g cos psi)).
Prediction: if self-confirming CAPTURE (not noise) is what limits learning, G2 held-out accuracy across bodies that
differ in BOTH stiffness and amplitude falls on ONE monotone curve of c, with no fitted parameter.
For each body: train the v0.8 learner on G2 (48 per cue, dev seeds 101-103), then on held-out + train cues measure
B = RMS tangential triad force on observed sensory units at the organ-only settle, k_t = tangential clamp stiffness
(6 x mult; phase mode 96; amp mode 6), c = B/(k_t + B), and G2 held-out organ-only accuracy (same run)."""
import dataclasses, json, os, sys
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
BODIES = {"x1": ("full", 1), "x4": ("full", 4), "x16": ("full", 16), "x32": ("full", 32), "phase16": ("phase", 16), "amp16": ("amp", 16)}


def job(args):
    body, seed = args
    import probe_d6_churn as D6
    import body_modes as BM
    import organism_w1 as ow
    import probe_d10_clamp as D10
    BM.install()
    P_ = D6.P
    kind, m = BODIES[body]
    org, lr = D6.make_build("none")("d6-none", "native", seed, 60)
    if kind == "full":
        org.phys = dataclasses.replace(org.phys, clamp_strength=org.phys.clamp_strength * m)
        k_t = 6.0 * m
    else:
        org.body_mode, org.body_mult = kind, m
        k_t = 96.0 if kind == "phase" else 6.0
    world = P_.G.make_factor_world(seed, "G2")
    P_.G2.train(lr, org, world, world.cues("train"), 48, np.random.default_rng([seed, 7, 60]), np.random.default_rng([seed, 8, 60]), False)
    acc = D10.organ_eval(lr, org, world, "test", 1)
    erng = np.random.default_rng(5); cues, masks = [], []
    for c in world.cues("test") + world.cues("train"):
        n, mk = world.present(c, erng, 8); cues.append(n); masks.append(mk)
    cue, mask = np.concatenate(cues), np.concatenate(masks)
    q = np.zeros(org.N); q[org.body.hidden] -= lr.quench
    w, _ = BM.langevin(ow.init_state(erng, cue.shape[0], org.N), org, erng, org.phys.query_steps, cue, mask, mu_extra=q)
    _, dP = ow.triad_drift(w, org.T)
    wp = w[:, ow.P]; wh = wp / np.abs(wp)
    Ft = np.abs(np.imag(np.conj(wh) * dP))[mask]
    B = float(np.sqrt(np.mean(Ft ** 2)))
    return {"body": body, "seed": seed, "k_t": k_t, "B": B, "c": B / (k_t + B), "amp_P": float(np.abs(wp)[mask].mean()),
            "dev": float(np.abs(np.angle(wp * np.exp(-1j * cue)))[mask].mean()), "G2_organ": acc, "T_max": float(np.abs(org.T).max())}


if __name__ == "__main__":
    jobs = [(b, s) for s in (101, 102, 103) for b in BODIES]
    rows = []
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "6"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); print(json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()}), flush=True)
    json.dump(rows, open(os.path.join(HERE, "artifacts", "dev", "derive_capture_collapse.json"), "w"), indent=1)
    print("\nbody      c (capture)   B      k_t   amp_P   dev(rad)   G2 organ")
    for b in BODIES:
        R = [r for r in rows if r["body"] == b]
        mm = lambda k: np.mean([r[k] for r in R])
        print(f"{b:8s} {mm('c'):9.4f} {mm('B'):7.3f} {mm('k_t'):5.0f} {mm('amp_P'):7.2f} {mm('dev'):9.3f} {mm('G2_organ'):9.3f}")
    xs = [r["c"] for r in rows]; ys = [r["G2_organ"] for r in rows]
    rk = lambda v: np.argsort(np.argsort(v))
    print("Spearman(c, G2) over all body x seed points:", round(float(np.corrcoef(rk(xs), rk(ys))[0, 1]), 3), "n =", len(rows))
