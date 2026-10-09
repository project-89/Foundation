#!/usr/bin/env python3
"""Derivation step 4 (dev): is the soft-phase consolidation block an OBJECTIVE MISMATCH? EP descends its nudge loss with
ABSOLUTE-phase targets; the mouth decodes up to global phase. derive_ep_alignment: EP follows its own objective well in
every body (amp16 0.94; nu-independent), yet amp16's sleeps lower decoded accuracy. LinearResponseCapital: a readout
tracks behaviour only when its loss IS the behavioural loss. Test: rotate every EP nudge target into the output's
current global frame (body_modes frame_nudge), train on G2 (48 per cue, seeds 101-103) in x1, x16 and amp16, and compare
G2 organ accuracy, sleep acceptance and |T| with the absolute-target runs (derive_capture_collapse / diag_amp16_sleep).
Prediction: amp16's consolidation UNBLOCKS (sleeps accepted, T > 0, G2 up); x16 changes little (its clamp already pins
the frame)."""
import dataclasses, json, os, sys
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402


def job(args):
    body, frame, seed = args
    import probe_d6_churn as D6, body_modes as BM, probe_d10_clamp as D10
    BM.install()
    P_ = D6.P
    org, lr = D6.make_build("none")("d6-none", "native", seed, 60)
    if body == "x16":
        org.phys = dataclasses.replace(org.phys, clamp_strength=96.0)
    elif body == "amp16":
        org.body_mode, org.body_mult = "amp", 16
    org.frame_nudge = frame
    world = P_.G.make_factor_world(seed, "G2")
    P_.G2.train(lr, org, world, world.cues("train"), 48, np.random.default_rng([seed, 7, 60]), np.random.default_rng([seed, 8, 60]), False)
    return {"body": body, "frame": frame, "seed": seed, "G2_organ": D10.organ_eval(lr, org, world, "test", 1),
            "train_organ": D10.organ_eval(lr, org, world, "train", 0), "sleeps_accepted": int(sum(s[0] for s in lr.sleep_log)),
            "sleeps": len(lr.sleep_log), "T_max": float(np.abs(org.T).max())}


if __name__ == "__main__":
    jobs = [(b, f, s) for s in (101, 102, 103) for b in ("amp16", "x1", "x16") for f in (True, False)]
    rows = []
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "6"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); print(json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()}), flush=True)
    json.dump(rows, open(os.path.join(HERE, "artifacts", "dev", "derive_frame_nudge.json"), "w"), indent=1)
    print("\nbody   frame  G2 organ  train organ  sleeps acc  |T|max")
    for b in ("x1", "x16", "amp16"):
        for f in (False, True):
            R = [r for r in rows if r["body"] == b and r["frame"] == f]
            mm = lambda k: np.mean([r[k] for r in R])
            print(f"{b:6s} {str(f):5s}  {mm('G2_organ'):.3f}     {mm('train_organ'):.3f}      {mm('sleeps_accepted'):.1f}/{mm('sleeps'):.0f}     {mm('T_max'):.3f}")
