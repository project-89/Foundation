#!/usr/bin/env python3
"""Nursery Growth Gate milestone 1 (R1-R4): the HONEST CHECKPOINT for organism v0.5 against the Gate's own
comparison arms (GATE_SCOPED_v0.md §5), on world W0, registered seeds.

Arms:
  v05-seg-crm      THE v0.5 ORGANISM (rung candidate). Stuart-Landau amplitude-phase body (16 P + 16 L + 32 hidden
                   in 16 registers of 2; bistable hidden units; inhibition between registers) with SegregatedEP:
                   gated read by winner-take-all, universal-vigilance search, mismatch-gated writes, CRM
                   running-mean keys, and hold on commit. The design was fixed by dev diagnostics on seeds 101-103
                   only (artifacts/dev_diagnostics/).
  gaussian-twin    §5 non-oscillator local learner: the same learning rule on a linear Gaussian field body
                   (V = |w|^2 / 2, no Landau terms, no inhibition). It isolates what the oscillator physics
                   contributes versus a generic energy-based model.
  v05-no-hold      canon control: the same organism and search, with committed registers never frozen.
  v05-shared-read  canon control: the same organism with no winner-take-all (every register is read).
  kv-equal-bytes   §5 KV organism: an exact store of experienced (cue, consequence) at equal memory bytes.
  reservoir        a fixed random projection plus an online softmax readout (digital).
Deferred §5 arms (not run; see DESIGN_CHECKPOINT.md): the backprop-trained oscillator upper bound and heat
accounting.
Rungs are unchanged from v0.3/v0.4. R3 tests restart fidelity only (Decision 5399aaf3, P2 punch).
  gain = A after A minus the same learner's own pre-learning A
  R2   A >= 0.70 and A - max(frozen A, shuffled A) >= 0.20                 (same arm, same seed)
  R3   (A after delay + real process restart - pre) >= 0.90 * gain, restart answers byte-identical
  R4   B >= 0.70 and B - max(frozen B, shuffled B) >= 0.20 and (A after B - pre) >= 0.80 * gain
All seeds must pass. Only v05-seg-crm is a rung candidate; every other arm is comparison or control.
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import base64  # noqa: E402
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

from baselines import KVStore, Reservoir  # noqa: E402
from learners import SegregatedEP  # noqa: E402
from organism import Body, Organism, init_state, langevin  # noqa: E402
from world import make_world  # noqa: E402

EVAL_REPS = 24
DELAY_STEPS = 2000
EVAL_SEED = 424242
PER_CUE = 96
ALL = ("native", "shuffled", "frozen")
ORG = dict(n_hidden=32, modules=16, mu_h=-0.2, g_h=1.0, s6_h=1.0, lam=1.0, init_ph=0.3)
LEARNER = dict(eta=0.05, nu=1.0, commit_streak=6, vigilance=0.5, max_resets=8, crm=True)
ARMS = {
    "v05-seg-crm": dict(kind="osc", body=dict(ORG), hold=True, roles=ALL, candidate=True),
    "gaussian-twin": dict(kind="osc", body=dict(ORG, gaussian=True, lam=0.0), hold=True, roles=ALL),
    "v05-no-hold": dict(kind="osc", body=dict(ORG), hold=False, roles=("native",)),
    "v05-shared-read": dict(kind="osc", body=dict(ORG, lam=0.0), hold=True, roles=("native",)),
    "kv-equal-bytes": dict(kind="kv", roles=ALL),
    "reservoir": dict(kind="res", roles=ALL),
}
ARM_NAMES = list(ARMS)
ROLE_ID = {r: i for i, r in enumerate(ALL)}
KV_ENTRY_BYTES = 16 * 16 + 8   # 16 complex128 cue sites + one label


def organism_plastic_bytes():
    org = Organism.grow(Body(**ORG), [0, 101], [0])
    return int(np.triu(org.mask, 1).sum()) * 16


def build(arm, role, seed):
    a = ARMS[arm]
    shuffle, frozen = role == "shuffled", role == "frozen"
    if a["kind"] == "osc":
        org = Organism.grow(Body(**a["body"]), [seed, 101], [seed, 202, ROLE_ID[role]])
        return org, SegregatedEP(hold=a["hold"], shuffle=shuffle, frozen=frozen, **LEARNER)
    if a["kind"] == "kv":
        return None, KVStore(organism_plastic_bytes() // KV_ENTRY_BYTES, shuffle=shuffle, frozen=frozen,
                             seed=seed * 10 + ROLE_ID[role])
    return None, Reservoir(n_feat=ORG["n_hidden"], shuffle=shuffle, frozen=frozen, seed=seed * 10 + ROLE_ID[role])


def evaluate(learner, org, world, which):
    k = 0 if which == "A" else 1
    rng = np.random.default_rng([EVAL_SEED, k])
    dyn = np.random.default_rng([EVAL_SEED, 2, k])
    cues, masks, truth = [], [], []
    for c in world.cues(which):
        n, m = world.present(c, rng, EVAL_REPS)
        cues.append(n); masks.append(m); truth += [world.rule[c]] * EVAL_REPS
    got = np.asarray(learner.respond(org, None, np.concatenate(cues), np.concatenate(masks), world, rng=dyn))
    ok = got == np.array(truth)
    per_cue = {int(c): float(ok[i * EVAL_REPS:(i + 1) * EVAL_REPS].mean()) for i, c in enumerate(world.cues(which))}
    return float(ok.mean()), [int(x) for x in got], per_cue


def train(learner, org, world, which, rng):
    order = [c for c in world.cues(which) for _ in range(PER_CUE)]
    rng.shuffle(order)
    for c in order:
        n, m = world.present(c, rng, 1)
        learner.episode(org, c, n, m, world.consequence(c), world)


def seg_summary(log, lo, hi):
    ep = log[lo:hi]
    return {"writes": int(sum(x[1] for x in ep if x[3] >= 0)),
            "registers_written": sorted({int(x[2]) for x in ep if x[1] == 1 and x[3] >= 0}),
            "held_noise_errors": int(sum(1 for x in ep if x[3] == -2)),
            "blocked_no_free_register": int(sum(1 for x in ep if x[3] == -1)),
            "search_resets": int(sum(x[3] for x in ep if x[3] > 0))}


def run_job(job):
    arm, role, seed = job
    t0 = time.time()
    world = make_world(seed)
    org, learner = build(arm, role, seed)
    rng = np.random.default_rng([seed, 7])
    row = {"arm": arm, "role": role, "seed": seed, "candidate": bool(ARMS[arm].get("candidate", False))}
    row["A_pre"], _, _ = evaluate(learner, org, world, "A")
    row["B_pre"], _, _ = evaluate(learner, org, world, "B")
    train(learner, org, world, "A", rng)
    nA = len(learner.log)
    row["A_after_A"], _, row["A_per_cue_after_A"] = evaluate(learner, org, world, "A")
    if role == "native" and ARMS[arm]["kind"] == "osc":  # R3: delay, checkpoint (organism + learner state), restart
        langevin(init_state(org.rng, 1, org.N), org, org.rng, DELAY_STEPS)
        row["A_after_delay"], ans_delay, _ = evaluate(learner, org, world, "A")
        raw = json.dumps({"organism": base64.b64encode(org.checkpoint_bytes()).decode(),
                          "learner": learner.state()}, sort_keys=True).encode()
        restored = Organism.from_checkpoint(base64.b64decode(json.loads(raw)["organism"]))
        row["A_restart_inproc"], ans_in, _ = evaluate(learner, restored, world, "A")
        with tempfile.NamedTemporaryFile(suffix=".ckpt", delete=False) as fh:
            fh.write(raw)
        cmd = [sys.executable, "-I", "-B", os.path.abspath(__file__), "--eval-checkpoint", fh.name, "--seed", str(seed)]
        res = json.loads(subprocess.run(cmd, capture_output=True, text=True, check=True).stdout)
        os.unlink(fh.name)
        row["A_restart_process"] = res["acc"]
        row["restart_answers_exact"] = res["answers"] == ans_in
        row["restart_semantic_ok"] = res["answers"] == ans_delay
        row["checkpoint_sha256"] = res["sha256"]
        row["learner_state_after_A"] = learner.state()
    train(learner, org, world, "B", rng)
    row["B_after_B"], _, row["B_per_cue_after_B"] = evaluate(learner, org, world, "B")
    row["A_after_B"], _, row["A_per_cue_after_B"] = evaluate(learner, org, world, "A")
    row["learner_state_final"] = learner.state()
    if isinstance(learner, SegregatedEP):
        row["seg_A"] = seg_summary(learner.log, 0, nA)
        row["seg_B"] = seg_summary(learner.log, nA, len(learner.log))
        row["final_checkpoint_sha256"] = org.checkpoint_sha256()
    return row, round(time.time() - t0, 1)


def verdicts(rows):
    idx = {(r["arm"], r["role"], r["seed"]): r for r in rows}
    seeds = sorted({r["seed"] for r in rows})
    report = {}
    for arm in ARM_NAMES:
        if (arm, "native", seeds[0]) not in idx:
            continue
        has_ctrl = (arm, "frozen", seeds[0]) in idx and (arm, "shuffled", seeds[0]) in idx
        per = []
        for s in seeds:
            r = idx[(arm, "native", s)]
            gain = r["A_after_A"] - r["A_pre"]
            p = {"seed": s, "A": r["A_after_A"], "A_pre": r["A_pre"], "B": r["B_after_B"], "A_after_B": r["A_after_B"],
                 "gain": round(gain, 6), "gain_kept": round((r["A_after_B"] - r["A_pre"]) / gain, 6) if gain > 0 else None}
            if has_ctrl:
                fz, sh = idx[(arm, "frozen", s)], idx[(arm, "shuffled", s)]
                mA = r["A_after_A"] - max(fz["A_after_A"], sh["A_after_A"])
                mB = r["B_after_B"] - max(fz["B_after_B"], sh["B_after_B"])
                p.update({"margin_A": round(mA, 6), "margin_B": round(mB, 6),
                          "R2": bool(r["A_after_A"] >= 0.70 and mA >= 0.20),
                          "R4": bool(r["B_after_B"] >= 0.70 and mB >= 0.20 and gain > 0
                                     and (r["A_after_B"] - r["A_pre"]) >= 0.8 * gain)})
            if "A_restart_process" in r:
                p["R3"] = bool(gain > 0 and (r["A_restart_process"] - r["A_pre"]) >= 0.9 * gain
                               and r["restart_answers_exact"] and r["restart_semantic_ok"])
            per.append(p)
        rep = {"candidate": bool(ARMS[arm].get("candidate", False)), "per_seed": per}
        for k in ("R2", "R3", "R4"):
            if all(k in p for p in per):
                rep[f"{k}_all"] = all(p[k] for p in per)
        report[arm] = rep
    return report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3, 4, 5])
    ap.add_argument("--arms", nargs="+", default=ARM_NAMES)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--out", default="")
    ap.add_argument("--eval-checkpoint", default="")
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    if a.eval_checkpoint:
        blob = json.loads(open(a.eval_checkpoint, "rb").read())
        org = Organism.from_checkpoint(base64.b64decode(blob["organism"]))
        acc, answers, _ = evaluate(SegregatedEP(**LEARNER), org, make_world(a.seed), "A")
        print(json.dumps({"acc": acc, "answers": answers, "sha256": org.checkpoint_sha256()}))
        return
    jobs = [(arm, r, s) for s in a.seeds for arm in a.arms for r in ARMS[arm]["roles"]]
    jobs.sort(key=lambda j: (ARMS[j[0]]["kind"] != "osc", j[1] == "frozen"))
    t0 = time.time()
    rows, timing = [], {}
    with mp.get_context("spawn").Pool(a.workers) as pool:
        for row, secs in pool.imap_unordered(run_job, jobs):
            rows.append(row)
            timing[f"{row['arm']}/{row['role']}/{row['seed']}"] = secs
            print(json.dumps({"done": f"{row['arm']}/{row['role']}/{row['seed']}", "A": row["A_after_A"],
                              "B": row["B_after_B"], "AB": row["A_after_B"], "secs": secs}), flush=True)
    rows.sort(key=lambda r: (r["seed"], ARM_NAMES.index(r["arm"]), ALL.index(r["role"])))
    rep = verdicts(rows)
    config = {"organism": "nursery-organism-v0.5", "arms": ARMS, "body": ORG, "learner": LEARNER, "seeds": a.seeds,
              "episodes_per_cue": PER_CUE, "eval_reps": EVAL_REPS, "delay_steps": DELAY_STEPS, "eval_seed": EVAL_SEED,
              "kv_capacity_entries": organism_plastic_bytes() // KV_ENTRY_BYTES,
              "organism_plastic_bytes": organism_plastic_bytes()}
    print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != "per_seed"} for k, v in rep.items()}, indent=1))
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        with open(a.out, "w") as fh:
            json.dump({"config": config, "verdicts": rep, "rows": rows}, fh, indent=1, sort_keys=True)
        with open(os.path.join(os.path.dirname(os.path.abspath(a.out)), "timing.json"), "w") as fh:
            json.dump({"wall_seconds": round(time.time() - t0, 1), "jobs": dict(sorted(timing.items()))}, fh, indent=1)


if __name__ == "__main__":
    main()
