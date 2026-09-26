#!/usr/bin/env python3
"""Nursery Growth Gate milestone 1 (R1-R4) on organism v0.3, with the coherence-capital instrument.

Factorial: 6 bodies (flat / dense-hidden / modular-hidden) x (real / Hermitian couplings), each with its own
plasticity-frozen and outcome-shuffled controls grown from the SAME initial body. Same world W0, same noisy
masked cues, same decoder and the same thresholds as v0.2, with the two v0.2 review findings reconciled to
GATE_SCOPED_v0.md:
  gain  = A accuracy after learning A minus the SAME organism's pre-learning accuracy (its own baseline)
  R2    A >= 0.70 and A - max(frozen A, shuffled A) >= 0.20                      (same body, same seed)
  R3    (A after delay + real process restart - pre) >= 0.90 * gain, restart answers byte-identical to the
        in-process restore and to the pre-kill organism
  R4    B meets R2's criterion (B >= 0.70 and B - max(frozen B, shuffled B) >= 0.20) and
        (A after B - pre) >= 0.80 * gain
All seeds must pass for a body's rung. Capital readouts are observational and carry no rung.
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import tempfile  # noqa: E402
import time  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.dirname(HERE))

import numpy as np  # noqa: E402

from instrument import measure  # noqa: E402
from learners import EPShared  # noqa: E402
from organism import L, Body, Organism, langevin, wrap  # noqa: E402
from world import make_world  # noqa: E402

CHANCE = 0.25
EVAL_REPS = 24
DELAY_STEPS = 2000
BLOCK = 16  # episodes per cue between learning-curve / capital checkpoints
EVAL_SEED = 424242

BODY_PLANS = {
    "flat-real": dict(),
    "flat-herm": dict(hermitian=True),
    "dense-real": dict(n_hidden=32),
    "dense-herm": dict(n_hidden=32, hermitian=True),
    "modular-real": dict(n_hidden=32, modules=4),
    "modular-herm": dict(n_hidden=32, modules=4, hermitian=True),
}
BODIES = list(BODY_PLANS)


def make_body(name: str, init_scale: float) -> Body:
    return Body(init_scale=init_scale, **BODY_PLANS[name])


ROLES = ("native", "shuffled", "frozen")


def make_learner(role: str, eta: float) -> EPShared:
    return EPShared(eta=eta, shuffle=(role == "shuffled"), frozen=(role == "frozen"))


def evaluate(org, world, which, eval_seed=EVAL_SEED, reps=EVAL_REPS):
    """Held-out noisy masked presentations of every cue in the set, settled together with a dedicated
    dynamics-noise stream (compared conditions see identical noise). Never touches org.rng."""
    k = 0 if which == "A" else 1
    rng = np.random.default_rng([eval_seed, k])
    dyn = np.random.default_rng([eval_seed, 2, k])
    cues, masks, truth = [], [], []
    for c in world.cues(which):
        n, m = world.present(c, rng, reps)
        cues.append(n); masks.append(m); truth += [world.rule[c]] * reps
    got = EPShared().respond(org, None, np.concatenate(cues), np.concatenate(masks), world, rng=dyn)
    answers = [int(a) for a in got]
    return float(np.mean(got == np.array(truth))), answers


def train_block(learner, org, world, which, rng, per_cue):
    order = [c for c in world.cues(which) for _ in range(per_cue)]
    rng.shuffle(order)
    for c in order:
        n, m = world.present(c, rng, 1)
        learner.episode(org, c, n, m, world.consequence(c), world)


def r1_probe(org, world, seed):
    """Adaptation: does the settled OUTPUT slot carry cue identity? Nearest-centroid probe vs shuffled labels."""
    rng = np.random.default_rng([seed, 9])
    dyn = np.random.default_rng([seed, 10])
    feats, labels = [], []
    for c in world.cues("A"):
        n, m = world.present(c, rng, 16)
        th = org.settle(n, m, rng=dyn)[:, L]
        feats.append(np.concatenate([np.cos(th), np.sin(th)], axis=1)); labels += [c] * 16
    X, y = np.concatenate(feats), np.array(labels)

    def acc(yy):
        tr = np.arange(len(yy)) % 2 == 0
        cents = {c: X[tr & (yy == c)].mean(0) for c in sorted(set(yy[tr]))}
        cs = list(cents)
        pred = [cs[int(np.argmin([np.sum((x - cents[c]) ** 2) for c in cs]))] for x in X[~tr]]
        return float(np.mean(np.array(pred) == yy[~tr]))
    return acc(y), acc(rng.permutation(y))


def block_norms(org) -> dict:
    A = np.abs(org.C)
    P, Ls, H = slice(0, 16), slice(16, 32), org.body.hidden
    out = {"PL": float(A[P, Ls].mean()), "PP": float(A[P, P].mean()), "LL": float(A[Ls, Ls].mean())}
    if org.body.n_hidden:
        out.update({"PH": float(A[P, H].mean()), "HL": float(A[H, Ls].mean()),
                    "HH": float(A[H, H][org.mask[H, H]].mean())})
    if org.body.hermitian:
        nz = A > 1e-9
        out["mean_abs_phase_offset"] = float(np.abs(np.angle(org.C[nz])).mean()) if nz.any() else 0.0
    return {k: round(v, 6) for k, v in out.items()}


def run_job(job):
    body_name, role, seed, eta, per_cue, a_only, init_scale = job
    t0 = time.time()
    body = make_body(body_name, init_scale)
    world = make_world(seed)
    learner = make_learner(role, eta)
    org = Organism.grow(body, structure_seed=[seed, 101], rng_seed=[seed, 202, ROLES.index(role)])
    rng = np.random.default_rng([seed, 7])  # episode order and cue noise: shared by every arm of a seed
    row = {"body": body_name, "role": role, "seed": seed, "eta": eta, "init_scale": init_scale,
           "episodes_per_cue": per_cue, "capital": {}, "curve_A": [], "curve_B": []}
    tag = 0

    def cap(label):
        nonlocal tag
        row["capital"][label] = measure(org, world, seed, tag)
        tag += 1

    pre_ckpt = org.checkpoint_bytes()
    row["A_pre"], _ = evaluate(org, world, "A")
    row["B_pre"], _ = evaluate(org, world, "B")
    cap("pre")
    for c in world.cues("A"):  # R1: one pass over A
        n, m = world.present(c, rng, 1)
        learner.episode(org, c, n, m, world.consequence(c), world)
    if role == "native":
        row["R1_probe"], row["R1_null"] = r1_probe(org, world, seed)
    cap("after_R1")
    for b in range(1, per_cue // BLOCK + 1):  # R2: learn A
        train_block(learner, org, world, "A", rng, BLOCK)
        acc, _ = evaluate(org, world, "A")
        row["curve_A"].append({"episodes_per_cue": b * BLOCK, "A": acc})
        cap(f"A_{b * BLOCK}")
    row["A_after_A"] = row["curve_A"][-1]["A"]
    if not a_only and role == "native":  # R3: delay, checkpoint, real process restart
        theta0 = wrap(org.rng.standard_normal((1, org.N)))
        langevin(theta0, org.C, org.rng, DELAY_STEPS, org.phys)
        row["A_after_delay"], ans_delay = evaluate(org, world, "A")
        raw = org.checkpoint_bytes()
        row["A_restart_inproc"], ans_in = evaluate(Organism.from_checkpoint(raw), world, "A")
        with tempfile.NamedTemporaryFile(suffix=".ckpt", delete=False) as fh:
            fh.write(raw)
        cmd = [sys.executable, "-I", "-B", os.path.abspath(__file__), "--eval-checkpoint", fh.name,
               "--seed", str(seed)]
        res = json.loads(subprocess.run(cmd, capture_output=True, text=True, check=True).stdout)
        os.unlink(fh.name)
        row["A_restart_process"] = res["acc"]
        row["restart_answers_exact"] = res["answers"] == ans_in
        row["restart_semantic_ok"] = res["answers"] == ans_delay
        row["checkpoint_sha256"] = res["sha256"]
        row["A_restart_pre_learning"], _ = evaluate(Organism.from_checkpoint(pre_ckpt), world, "A")
        cap("after_delay")
    if not a_only:  # R4: learn B, track both sets
        for b in range(1, per_cue // BLOCK + 1):
            train_block(learner, org, world, "B", rng, BLOCK)
            accB, _ = evaluate(org, world, "B")
            accA, _ = evaluate(org, world, "A")
            row["curve_B"].append({"episodes_per_cue": b * BLOCK, "B": accB, "A": accA})
            cap(f"B_{b * BLOCK}")
        row["B_after_B"] = row["curve_B"][-1]["B"]
        row["A_after_B"] = row["curve_B"][-1]["A"]
    row["coupling_blocks"] = block_norms(org)
    row["final_checkpoint_sha256"] = org.checkpoint_sha256()
    return row, round(time.time() - t0, 1)


def verdicts(rows, a_only=False):
    idx = {(r["body"], r["role"], r["seed"]): r for r in rows}
    seeds = sorted({r["seed"] for r in rows})
    report = {}
    for body in BODIES:
        if (body, "native", seeds[0]) not in idx:
            continue
        per = []
        for s in seeds:
            r, fz, sh = idx[(body, "native", s)], idx[(body, "frozen", s)], idx[(body, "shuffled", s)]
            gain = r["A_after_A"] - r["A_pre"]
            ok2 = r["A_after_A"] >= 0.70 and r["A_after_A"] - max(fz["A_after_A"], sh["A_after_A"]) >= 0.20
            p = {"seed": s, "R2": bool(ok2), "A": r["A_after_A"], "A_pre": r["A_pre"], "gain": round(gain, 6),
                 "margin_A": round(r["A_after_A"] - max(fz["A_after_A"], sh["A_after_A"]), 6)}
            if not a_only:
                ok3 = bool(gain > 0 and (r["A_restart_process"] - r["A_pre"]) >= 0.9 * gain
                           and r["restart_answers_exact"] and r["restart_semantic_ok"])
                ok4 = bool(r["B_after_B"] >= 0.70
                           and r["B_after_B"] - max(fz["B_after_B"], sh["B_after_B"]) >= 0.20
                           and gain > 0 and (r["A_after_B"] - r["A_pre"]) >= 0.8 * gain)
                p.update({"R3": ok3, "R4": ok4, "A_restart": r["A_restart_process"], "B": r["B_after_B"],
                          "A_after_B": r["A_after_B"],
                          "margin_B": round(r["B_after_B"] - max(fz["B_after_B"], sh["B_after_B"]), 6)})
            per.append(p)
        rep = {"per_seed": per, "R2_all": all(p["R2"] for p in per)}
        if not a_only:
            rep["R3_all"] = all(p["R3"] for p in per)
            rep["R4_all"] = all(p["R4"] for p in per)
        report[body] = rep
    return report


def capital_summary(rows):
    """Seed-mean capital trajectory per native body (observational)."""
    out = {}
    for body in BODIES:
        rs = [r for r in rows if r["body"] == body and r["role"] == "native"]
        if not rs:
            continue
        labels = list(rs[0]["capital"].keys())
        traj = {}
        for lab in labels:
            ent = {}
            for fam in ("cue", "rest"):
                for k in ("C", "I_phase", "rho", "NPD", "K_bar", "B_fb"):
                    ent[f"{fam}_{k}"] = round(float(np.mean([r["capital"][lab][fam][k] for r in rs])), 6)
                ent[f"{fam}_NPD_max"] = int(max(r["capital"][lab][fam]["NPD_max"] for r in rs))
            for fam in ("cue_meta", "rest_meta"):
                if rs[0]["capital"][lab][fam] is not None:
                    for k in ("group_lock", "meta_pas"):
                        ent[f"{fam}_{k}"] = round(float(np.mean([r["capital"][lab][fam][k] for r in rs])), 6)
            traj[lab] = ent
        out[body] = traj
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3, 4, 5])
    ap.add_argument("--bodies", nargs="+", default=list(BODIES))
    ap.add_argument("--roles", nargs="+", default=list(ROLES))
    ap.add_argument("--eta", type=float, default=0.05)
    ap.add_argument("--episodes-per-cue", type=int, default=96)
    ap.add_argument("--init-scale", type=float, default=0.1)
    ap.add_argument("--a-only", action="store_true", help="development: R1-R2 learning curve only")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--out", default="")
    ap.add_argument("--eval-checkpoint", default="")
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    if a.eval_checkpoint:  # restarted-process evaluation
        org = Organism.from_checkpoint(open(a.eval_checkpoint, "rb").read())
        acc, answers = evaluate(org, make_world(a.seed), "A")
        print(json.dumps({"acc": acc, "answers": answers, "sha256": org.checkpoint_sha256()}))
        return
    assert a.episodes_per_cue % BLOCK == 0
    cost = lambda j: ("n_hidden" in BODY_PLANS[j[0]]) * 2 + (j[1] != "frozen")
    jobs = [(b, r, s, a.eta, a.episodes_per_cue, a.a_only, a.init_scale)
            for s in a.seeds for b in a.bodies for r in a.roles]
    jobs.sort(key=cost, reverse=True)
    t0 = time.time()
    rows, timing = [], {}
    with mp.get_context("spawn").Pool(a.workers) as pool:
        for row, secs in pool.imap_unordered(run_job, jobs):
            rows.append(row)
            timing[f"{row['body']}/{row['role']}/{row['seed']}"] = secs
            print(json.dumps({"done": f"{row['body']}/{row['role']}/{row['seed']}", "A": row["A_after_A"],
                              "B": row.get("B_after_B"), "secs": secs}), flush=True)
    rows.sort(key=lambda r: (r["seed"], BODIES.index(r["body"]), ROLES.index(r["role"])))
    rep = verdicts(rows, a.a_only)
    config = {"organism": "nursery-organism-v0.3",
              "bodies": {b: vars(make_body(b, a.init_scale)) for b in a.bodies}, "init_scale": a.init_scale,
              "roles": a.roles, "seeds": a.seeds, "eta": a.eta, "episodes_per_cue": a.episodes_per_cue,
              "block": BLOCK, "eval_reps": EVAL_REPS, "delay_steps": DELAY_STEPS, "eval_seed": EVAL_SEED,
              "a_only": a.a_only}
    summary = {b: {k: v for k, v in r.items() if k != "per_seed"} for b, r in rep.items()}
    print(json.dumps(summary, indent=1))
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        with open(a.out, "w") as fh:
            json.dump({"config": config, "verdicts": rep, "capital_summary": capital_summary(rows), "rows": rows},
                      fh, indent=1, sort_keys=True)
        with open(os.path.join(os.path.dirname(os.path.abspath(a.out)), "timing.json"), "w") as fh:
            json.dump({"wall_seconds": round(time.time() - t0, 1), "jobs": dict(sorted(timing.items()))}, fh, indent=1)


if __name__ == "__main__":
    main()
