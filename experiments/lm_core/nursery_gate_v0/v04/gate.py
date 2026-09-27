#!/usr/bin/env python3
"""Nursery Growth Gate milestone 1 (R1-R4) on organism v0.4: gated writes against sequential interference.

Arms (all on the v0.3 modular-Hermitian body: 16 P + 16 L + 32 hidden in 4 modules of 8):
  baseline-v03          v0.3's ungated shared EP learner with direct P-L bonds (the reference)
  gated                 GatedEP: native address + mismatch gate, no direct P-L bonds (memories live in modules)
  gated-clr             gated + the CLR recruitment channel on the addressed bonds
  address-only          native address, no mismatch gate (ablation)
  oracle-address        DIAGNOSTIC ONLY: address = cue // 3 (A -> modules 0-1, B -> 2-3) + mismatch gate;
                        the ceiling of perfect addressing. Never counts toward a rung.
Every arm has its own plasticity-frozen and outcome-shuffled controls grown from the same initial body.

Rungs are unchanged from v0.3 (GATE_SCOPED_v0.md, v0.2 review findings reconciled):
  gain = A accuracy after learning A minus the same organism's own pre-learning accuracy
  R2   A >= 0.70 and A - max(frozen A, shuffled A) >= 0.20                   (same arm, same seed)
  R3   (A after delay + real process restart - pre) >= 0.90 * gain, with byte-identical restart answers.
       Per Decision 5399aaf3's P2 finding, R3 tests restart fidelity only; plasticity is episode-gated, so the
       delay cannot change the couplings.
  R4   B >= 0.70 and B - max(frozen B, shuffled B) >= 0.20, and (A after B - pre) >= 0.80 * gain
All 5 seeds must pass. Capital, NPD, address and per-cue readouts are observational and carry no rung.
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
from learners import EPShared, GatedEP  # noqa: E402
from organism import L, Body, Organism, langevin, wrap  # noqa: E402
from world import make_world  # noqa: E402

CHANCE = 0.25
EVAL_REPS = 24
DELAY_STEPS = 2000
BLOCK = 16
EVAL_SEED = 424242

MODULAR_HERM = dict(n_hidden=32, modules=4, hermitian=True)
ARMS = {
    "baseline-v03": dict(body=dict(MODULAR_HERM), learner="shared"),
    "gated": dict(body=dict(MODULAR_HERM, direct_pl=False), learner="gated", address="native", mismatch=True),
    "gated-clr": dict(body=dict(MODULAR_HERM, direct_pl=False), learner="gated", address="native", mismatch=True,
                      clr=True),
    "address-only": dict(body=dict(MODULAR_HERM, direct_pl=False), learner="gated", address="native",
                         mismatch=False),
    "oracle-address": dict(body=dict(MODULAR_HERM, direct_pl=False), learner="gated", address="oracle_segregated",
                           mismatch=True, diagnostic=True),
}
ARM_NAMES = list(ARMS)
ROLES = ("native", "shuffled", "frozen")


def make_body(arm, op):
    """baseline-v03 keeps the exact v0.3 body (rigid intra-module seed 1.0); every gated arm uses op['intra_init']."""
    intra = 1.0 if arm == "baseline-v03" else op["intra_init"]
    return Body(init_scale=op["init_scale"], intra_init=intra, **ARMS[arm]["body"])


def make_learner(arm, role, op):
    a = ARMS[arm]
    kw = dict(eta=op["eta"], nu=op["nu"], shuffle=(role == "shuffled"), frozen=(role == "frozen"))
    if a["learner"] == "shared":
        return EPShared(**kw)
    return GatedEP(address=a["address"], mismatch=a["mismatch"], clr=a.get("clr", False),
                   eta_clr=op["eta_clr"], r_clr=op["r_clr"], **kw)


def evaluate(org, world, which, eval_seed=EVAL_SEED, reps=EVAL_REPS):
    """As v0.3: held-out noisy masked presentations, one settle with a dedicated noise stream; returns overall
    accuracy, answers, and per-cue accuracy."""
    k = 0 if which == "A" else 1
    rng = np.random.default_rng([eval_seed, k])
    dyn = np.random.default_rng([eval_seed, 2, k])
    cues, masks, truth = [], [], []
    for c in world.cues(which):
        n, m = world.present(c, rng, reps)
        cues.append(n); masks.append(m); truth += [world.rule[c]] * reps
    got = EPShared().respond(org, None, np.concatenate(cues), np.concatenate(masks), world, rng=dyn)
    ok = got == np.array(truth)
    per_cue = {int(c): float(ok[i * reps:(i + 1) * reps].mean()) for i, c in enumerate(world.cues(which))}
    return float(ok.mean()), [int(a) for a in got], per_cue


def train_block(learner, org, world, which, rng, per_cue):
    order = [c for c in world.cues(which) for _ in range(per_cue)]
    rng.shuffle(order)
    for c in order:
        n, m = world.present(c, rng, 1)
        learner.episode(org, c, n, m, world.consequence(c), world)


def r1_probe(org, world, seed):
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
    out = {"PL": float(A[P, Ls].mean()), "PP": float(A[P, P].mean()), "LL": float(A[Ls, Ls].mean()),
           "PH": float(A[P, H].mean()), "HL": float(A[H, Ls].mean()), "HH": float(A[H, H][org.mask[H, H]].mean())}
    size = org.body.n_hidden // org.body.modules
    for m in range(org.body.modules):
        hm = slice(32 + m * size, 32 + (m + 1) * size)
        out[f"PH_m{m}"] = float(A[P, hm].mean())
        out[f"HL_m{m}"] = float(A[hm, Ls].mean())
    return {k: round(v, 6) for k, v in out.items()}


def address_summary(log, lo, hi):
    """Per cue over log[lo:hi]: modal module, stability, episodes, writes."""
    per = {}
    for cue, m, wrote in log[lo:hi]:
        per.setdefault(cue, []).append((m, wrote))
    out = {}
    for cue, xs in sorted(per.items()):
        ms = np.array([x[0] for x in xs])
        modal = int(np.bincount(ms).argmax())
        out[str(cue)] = {"modal": modal, "stability": round(float(np.mean(ms == modal)), 4), "episodes": len(xs),
                         "writes": int(sum(x[1] for x in xs)),
                         "writes_by_module": np.bincount([x[0] for x in xs if x[1]], minlength=4).tolist()}
    return out


def run_job(job):
    arm, role, seed, op, per_cue = job
    t0 = time.time()
    world = make_world(seed)
    learner = make_learner(arm, role, op)
    org = Organism.grow(make_body(arm, op), structure_seed=[seed, 101],
                        rng_seed=[seed, 202, ROLES.index(role)])
    rng = np.random.default_rng([seed, 7])
    row = {"arm": arm, "role": role, "seed": seed, "op": op, "episodes_per_cue": per_cue,
           "diagnostic": bool(ARMS[arm].get("diagnostic", False)), "capital": {}, "curve_A": [], "curve_B": []}
    tag = 0

    def cap(label):
        nonlocal tag
        row["capital"][label] = measure(org, world, seed, tag)
        tag += 1

    pre_ckpt = org.checkpoint_bytes()
    row["A_pre"], _, row["A_pre_per_cue"] = evaluate(org, world, "A")
    row["B_pre"], _, _ = evaluate(org, world, "B")
    cap("pre")
    for c in world.cues("A"):
        n, m = world.present(c, rng, 1)
        learner.episode(org, c, n, m, world.consequence(c), world)
    if role == "native":
        row["R1_probe"], row["R1_null"] = r1_probe(org, world, seed)
    cap("after_R1")
    iA = len(learner.log)
    for b in range(1, per_cue // BLOCK + 1):
        train_block(learner, org, world, "A", rng, BLOCK)
        acc, _, _ = evaluate(org, world, "A")
        row["curve_A"].append({"episodes_per_cue": b * BLOCK, "A": acc})
        cap(f"A_{b * BLOCK}")
    row["A_after_A"], _, row["A_per_cue_after_A"] = evaluate(org, world, "A")
    iB = len(learner.log)
    if role == "native":  # R3
        theta0 = wrap(org.rng.standard_normal((1, org.N)))
        langevin(theta0, org.C, org.rng, DELAY_STEPS, org.phys)
        row["A_after_delay"], ans_delay, _ = evaluate(org, world, "A")
        raw = org.checkpoint_bytes()
        row["A_restart_inproc"], ans_in, _ = evaluate(Organism.from_checkpoint(raw), world, "A")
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
        row["A_restart_pre_learning"], _, _ = evaluate(Organism.from_checkpoint(pre_ckpt), world, "A")
        cap("after_delay")
    for b in range(1, per_cue // BLOCK + 1):  # R4
        train_block(learner, org, world, "B", rng, BLOCK)
        accB, _, _ = evaluate(org, world, "B")
        accA, _, _ = evaluate(org, world, "A")
        row["curve_B"].append({"episodes_per_cue": b * BLOCK, "B": accB, "A": accA})
        cap(f"B_{b * BLOCK}")
    row["B_after_B"], _, row["B_per_cue_after_B"] = evaluate(org, world, "B")
    row["A_after_B"], _, row["A_per_cue_after_B"] = evaluate(org, world, "A")
    if isinstance(learner, GatedEP):
        row["address_A"] = address_summary(learner.log, iA, iB)
        row["address_B"] = address_summary(learner.log, iB, len(learner.log))
        row["writes_A"] = int(sum(x[2] for x in learner.log[iA:iB]))
        row["writes_B"] = int(sum(x[2] for x in learner.log[iB:]))
    row["coupling_blocks"] = block_norms(org)
    row["final_checkpoint_sha256"] = org.checkpoint_sha256()
    return row, round(time.time() - t0, 1)


def verdicts(rows):
    idx = {(r["arm"], r["role"], r["seed"]): r for r in rows}
    seeds = sorted({r["seed"] for r in rows})
    report = {}
    for arm in ARM_NAMES:
        if (arm, "native", seeds[0]) not in idx:
            continue
        per = []
        for s in seeds:
            r, fz, sh = idx[(arm, "native", s)], idx[(arm, "frozen", s)], idx[(arm, "shuffled", s)]
            gain = r["A_after_A"] - r["A_pre"]
            mA = r["A_after_A"] - max(fz["A_after_A"], sh["A_after_A"])
            mB = r["B_after_B"] - max(fz["B_after_B"], sh["B_after_B"])
            ok2 = r["A_after_A"] >= 0.70 and mA >= 0.20
            ok3 = bool(gain > 0 and (r["A_restart_process"] - r["A_pre"]) >= 0.9 * gain
                       and r["restart_answers_exact"] and r["restart_semantic_ok"])
            ok4 = bool(r["B_after_B"] >= 0.70 and mB >= 0.20 and gain > 0
                       and (r["A_after_B"] - r["A_pre"]) >= 0.8 * gain)
            kept = (r["A_after_B"] - r["A_pre"]) / gain if gain > 0 else None
            per.append({"seed": s, "R2": bool(ok2), "R3": ok3, "R4": ok4, "A": r["A_after_A"], "A_pre": r["A_pre"],
                        "gain": round(gain, 6), "margin_A": round(mA, 6), "B": r["B_after_B"],
                        "margin_B": round(mB, 6), "A_after_B": r["A_after_B"],
                        "gain_kept": None if kept is None else round(kept, 6),
                        "A_restart": r["A_restart_process"]})
        report[arm] = {"diagnostic": bool(ARMS[arm].get("diagnostic", False)), "per_seed": per,
                       "R2_all": all(p["R2"] for p in per), "R3_all": all(p["R3"] for p in per),
                       "R4_all": all(p["R4"] for p in per)}
    return report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3, 4, 5])
    ap.add_argument("--arms", nargs="+", default=ARM_NAMES)
    ap.add_argument("--roles", nargs="+", default=list(ROLES))
    ap.add_argument("--eta", type=float, default=0.05)
    ap.add_argument("--nu", type=float, default=0.1)
    ap.add_argument("--eta-clr", type=float, default=0.02)
    ap.add_argument("--r-clr", type=float, default=6.0)
    ap.add_argument("--init-scale", type=float, default=0.1)
    ap.add_argument("--intra-init", type=float, default=1.0)
    ap.add_argument("--episodes-per-cue", type=int, default=96)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--out", default="")
    ap.add_argument("--eval-checkpoint", default="")
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    if a.eval_checkpoint:
        org = Organism.from_checkpoint(open(a.eval_checkpoint, "rb").read())
        acc, answers, _ = evaluate(org, make_world(a.seed), "A")
        print(json.dumps({"acc": acc, "answers": answers, "sha256": org.checkpoint_sha256()}))
        return
    assert a.episodes_per_cue % BLOCK == 0
    op = {"eta": a.eta, "nu": a.nu, "eta_clr": a.eta_clr, "r_clr": a.r_clr, "init_scale": a.init_scale,
          "intra_init": a.intra_init}
    jobs = [(arm, r, s, op, a.episodes_per_cue) for s in a.seeds for arm in a.arms for r in a.roles]
    jobs.sort(key=lambda j: (j[1] == "frozen", j[0] == "baseline-v03"))
    t0 = time.time()
    rows, timing = [], {}
    with mp.get_context("spawn").Pool(a.workers) as pool:
        for row, secs in pool.imap_unordered(run_job, jobs):
            rows.append(row)
            timing[f"{row['arm']}/{row['role']}/{row['seed']}"] = secs
            print(json.dumps({"done": f"{row['arm']}/{row['role']}/{row['seed']}", "A": row["A_after_A"],
                              "B": row["B_after_B"], "AB": row["A_after_B"], "secs": secs}), flush=True)
    rows.sort(key=lambda r: (r["seed"], ARM_NAMES.index(r["arm"]), ROLES.index(r["role"])))
    rep = verdicts(rows)
    config = {"organism": "nursery-organism-v0.4", "arms": {k: ARMS[k] for k in a.arms}, "roles": a.roles,
              "seeds": a.seeds, "op": op, "episodes_per_cue": a.episodes_per_cue, "block": BLOCK,
              "eval_reps": EVAL_REPS, "delay_steps": DELAY_STEPS, "eval_seed": EVAL_SEED}
    print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != "per_seed"} for k, v in rep.items()}, indent=1))
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        with open(a.out, "w") as fh:
            json.dump({"config": config, "verdicts": rep, "rows": rows}, fh, indent=1, sort_keys=True)
        with open(os.path.join(os.path.dirname(os.path.abspath(a.out)), "timing.json"), "w") as fh:
            json.dump({"wall_seconds": round(time.time() - t0, 1), "jobs": dict(sorted(timing.items()))}, fh, indent=1)


if __name__ == "__main__":
    main()
