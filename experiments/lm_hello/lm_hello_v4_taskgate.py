#!/usr/bin/env python3
"""
LM-HELLO v4 TASK GATE -- PRE-CHECK B (referee Rec-1): the DUAL FROZEN-ORACLE task gate.

Implements docs/LM_HELLO_V4_TASKGATE_PREREG_2026-07-19.md (frozen SS0-SS11).  Before any v4 learner is
built, gate the CANDIDATE TASK: is it (a) FEASIBLE (a strong learner -- BPTT -- clears majority+0.15)
AND (b) RESERVOIR-INSUFFICIENT (a frozen RANDOM medium's oracle readout sits materially below the
feasible ceiling)?  A frozen STRUCTURED medium (the wave-1 intermediate-K binding op-point) is read with
the same oracle as a bonus, reported-only diagnostic (does the wave-1 S-R signature reproduce here?).

NO LEARNER IS BUILT IN THIS RIG.  BPTT is the feasibility CONTROL only (v1-v3 convention), never "the
v4 learner".  lm_hello.py / lm_hello_v2.py / lm_hello_v3.py are READ-ONLY: imported and reused, never
edited.  binding_by_relaxation.py (the wave-1 rig) is READ-ONLY: its medium builders are reused verbatim.

TASK FAMILY (BindTask, prereg SS2): weighted modular-sum k-ary binding.  K_ARY "fact" tokens at FIXED
sequence positions (fillers elsewhere) carry values v_k in Z_C; label y = (sum_k w_k*v_k) mod C, weights
coprime to C.  This is EXACTLY BALANCED (group theory, no LUT search) and PROVABLY GENUINELY JOINT: any
proper subset of the K_ARY facts leaves y uniform over Z_C (the modular-arithmetic analogue of
binding_by_relaxation's free-cycle / non-gauge-orbit structural certificate).  Teacher = the exact rule
(disclosed, prereg SS3.2); embeddings = frozen random (not trained).

SUBSTRATE (prereg SS3): (a) dense-learnable lm_hello_v3.SubstrateV3 (BPTT feasibility arm, unmodified);
(b)/(c) a SubstrateV3 instance whose mask/K_random/Dd/K_struct are overridden (IN THIS FILE ONLY, no v3
edit) so the entire medium is a frozen L=6 torus reused verbatim from binding_by_relaxation:
build_medium_bonds_reservoir (matched spectral radius rho=4*K_CRIT) for (b), build_medium_bonds_structured
(K_int=K_CRIT=0.90, the wave-1 op-point) for (c).

Run:  ../../../.venv/bin/python lm_hello_v4_taskgate.py --smoke   (machinery + genuine-jointness sanity
                                                                    + harness-sanity precondition; NOT the gate)
      ../../../.venv/bin/python lm_hello_v4_taskgate.py --dev     (the dual gate, 3 candidates x 3 seeds,
                                                                    checkpointed; development-tier, prereg D-V4-1)
"""

import argparse
import json
import math
import os
import subprocess
import sys
import threading
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_EP = os.path.join(_HERE, "..", "ep_kuramoto")
sys.path.insert(0, _EP)

import lm_hello_v3 as v3                  # noqa: E402  READ-ONLY reuse (substrate/ear/flux/oracle/BPTT stack)
import binding_by_relaxation as bbr       # noqa: E402  READ-ONLY reuse (wave-1 medium builders + K_CRIT)

PREREG = "docs/LM_HELLO_V4_TASKGATE_PREREG_2026-07-19.md"
RESULTS_JSON = os.path.join(_HERE, "lm_hello_v4_taskgate_results.json")

wrap = v3.wrap


def _watchdog():
    """psutil watchdog (mandatory on this box): available < 6 GiB -> os._exit(1)."""
    try:
        import psutil
    except ImportError:
        return
    while True:
        if psutil.virtual_memory().available / 2**30 < 6.0:
            print("[watchdog] available memory < 6 GiB - os._exit(1)", flush=True)
            os._exit(1)
        time.sleep(5)


# ================================================================================================
# TASK -- weighted modular-sum k-ary BINDING (prereg SS2).  Exact-rule teacher, frozen-random ear.
# ================================================================================================
class BindTask:
    def __init__(self, C, K_ARY, seq_len, fact_pos, weights, n_filler=4, seed=0):
        assert len(fact_pos) == K_ARY == len(weights)
        assert all(math.gcd(int(w), C) == 1 for w in weights), "weights must be invertible mod C"
        assert len(set(fact_pos)) == K_ARY, "fact positions must be distinct"
        assert max(fact_pos) < seq_len - 1, "at least one trailing filler after the last fact (prereg SS2.1)"
        self.C = int(C)
        self.M = int(C)                      # v3-convention alias (majority_class_rate / probes read .M)
        self.K_ARY = int(K_ARY)
        self.seq_len = int(seq_len)
        self.fact_pos = list(int(p) for p in fact_pos)
        self.weights = list(int(w) for w in weights)
        self.n_filler = int(n_filler)
        self.filler = np.arange(0, n_filler)
        self.items = np.arange(n_filler, n_filler + C)      # item token id n_filler+v carries value v
        self.V = n_filler + C
        self.seed = seed

    def make_batch(self, n, seed):
        rng = np.random.default_rng(seed)
        T = self.seq_len
        X = rng.choice(self.filler, size=(n, T))
        v = rng.integers(0, self.C, size=(n, self.K_ARY))
        for k, p in enumerate(self.fact_pos):
            X[:, p] = self.items[v[:, k]]
        y = np.zeros(n, dtype=int)
        for k, w in enumerate(self.weights):
            y = (y + w * v[:, k]) % self.C
        return X, y.astype(int)

    def genuinely_joint_check(self, n=4000, seed=999):
        """Sanity spot-check of the PROVEN structural certificate (prereg SS2): fix all-but-one fact to
        random values, vary the held-out fact uniformly, and verify y's empirical histogram (conditioned
        on the fixed facts) is close to uniform over Z_C.  This is a smoke check of the proof, not the
        certificate itself (the certificate is the gcd(w_k, C)==1 assertion in __init__)."""
        rng = np.random.default_rng(seed)
        out = {}
        for held_out in range(self.K_ARY):
            fixed = rng.integers(0, self.C, size=self.K_ARY)
            counts = np.zeros(self.C, dtype=int)
            for _ in range(n):
                v = fixed.copy()
                v[held_out] = rng.integers(0, self.C)
                y = 0
                for k, w in enumerate(self.weights):
                    y = (y + w * int(v[k])) % self.C
                counts[y] += 1
            frac = counts / counts.sum()
            max_dev = float(np.max(np.abs(frac - 1.0 / self.C)))
            out[f"held_out_{held_out}"] = {"hist": frac.tolist(), "max_dev": max_dev}
        worst = max(o["max_dev"] for o in out.values())
        return {"per_slot": out, "worst_max_dev": worst, "pass": bool(worst < 0.05)}


CANDIDATES = {
    "BIND3":      dict(C=5, K_ARY=3, seq_len=11, fact_pos=[1, 5, 9],      weights=[1, 2, 3]),
    "BIND4":      dict(C=5, K_ARY=4, seq_len=14, fact_pos=[1, 5, 9, 12],  weights=[1, 2, 3, 4]),
    "BIND4-DEEP": dict(C=5, K_ARY=4, seq_len=22, fact_pos=[1, 7, 13, 19], weights=[1, 2, 3, 4]),
}


# ================================================================================================
# SUBSTRATE -- dense-learnable (BPTT) + matched frozen torus media (oracle arms).  prereg SS3.
# ================================================================================================
N_E, N_R, N_H = 12, 12, 12
N_DRIVE = N_E + N_R + N_H          # 36 = 6^2 (perfect square, required for the torus mapping)
L_TORUS = int(round(math.sqrt(N_DRIVE)))
assert L_TORUS * L_TORUS == N_DRIVE
D_EMB = 16
EMB_SEED = 89                      # CODE_SEED convention (routing_check.py:113, binding_by_relaxation.py:137)
RHO_RESERVOIR = 4.0 * bbr.K_CRIT   # matched spectral radius (torus adjacency max eigenvalue == 4)


def make_frozen_embedding(V, d=D_EMB, seed=EMB_SEED):
    rng = np.random.default_rng(seed)
    return rng.normal(0.0, 1.0, (V, d)) / math.sqrt(d)


def build_dense_substrate(seed):
    """(a) BPTT feasibility arm -- lm_hello_v3.SubstrateV3, UNMODIFIED, latch OFF (v3 dev-config finding:
    rings never write at window scale; dropped by their own gates)."""
    return v3.SubstrateV3(N_E, N_R, N_H, seed=seed, latch=False)


def build_torus_substrate(seed, medium):
    """(b)/(c) frozen-oracle arms.  Build a SubstrateV3 instance (for its E/R/H bookkeeping + settle
    machinery, unmodified) then OVERRIDE its mask/K_random/Dd/K_struct (in THIS file, not a v3 edit) so
    the entire medium is a frozen L=6 torus reused verbatim from binding_by_relaxation (prereg SS3)."""
    sub = v3.SubstrateV3(N_E, N_R, N_H, seed=seed, latch=False)
    if medium == "reservoir":
        bi, bj, wmag, dph = bbr.build_medium_bonds_reservoir(L_TORUS, RHO_RESERVOIR, seed=550000 + seed)
    elif medium == "structured":
        bi, bj, wmag, dph = bbr.build_medium_bonds_structured(L_TORUS, bbr.K_CRIT)
    else:
        raise ValueError(medium)
    K = np.zeros((N_DRIVE, N_DRIVE))
    bi = np.array(bi, dtype=int); bj = np.array(bj, dtype=int); wmag = np.array(wmag, dtype=float)
    K[bi, bj] = wmag
    K[bj, bi] = wmag
    sub.K_struct = K                       # the WHOLE medium lives in the fixed structural slot
    sub.mask[:] = False                    # nothing learnable -- a purely frozen probe
    sub.K_random = np.zeros((N_DRIVE, N_DRIVE))   # inert (K_total ignores it: mask is all False)
    sub.Dd = np.zeros((N_DRIVE, N_DRIVE))         # pure EQUAL bonds, no twist (dph is 0 for both media)
    assert np.max(np.abs(np.array(dph))) == 0.0
    return sub


# ================================================================================================
# ORACLE PROBE (prereg SS4.1) -- mirrors lm_hello_v3.reservoir_flux_probe's hyperparameters exactly
# (same standardization, lr=0.2, 600 iters) so accuracy is comparable to that function's convention;
# adds the R3 collapse report (pred_max / n_distinct_pred / feat_std) reservoir_flux_probe does not
# expose.  Calls v3.free_pass (unmodified) for the substrate/ear mechanics.
# ================================================================================================
def oracle_probe(sub, ear, task, Xtr, ytr, Xte, yte, cfg, seed=0):
    rng = np.random.default_rng(seed + 777)
    theta_init = wrap(rng.uniform(-np.pi, np.pi, sub.N))
    K = sub.K_random.copy()                # inert when mask is all-False (K_total == K_struct regardless)
    Ftr, _ = v3.free_pass(sub, K, ear, Xtr, theta_init, cfg["settle_iter"], None)
    Fte, _ = v3.free_pass(sub, K, ear, Xte, theta_init, cfg["settle_iter"], None)
    mu, sd = Ftr.mean(0), Ftr.std(0) + 1e-9
    Ftr = (Ftr - mu) / sd
    Fte = (Fte - mu) / sd
    D = Ftr.shape[1]
    W = rng.normal(0, 0.01, (D, task.M))
    bb = np.zeros(task.M)
    lr = 0.2
    for _ in range(600):
        z = Ftr @ W + bb
        z -= z.max(1, keepdims=True)
        p = np.exp(z)
        p /= p.sum(1, keepdims=True)
        g = p.copy()
        g[np.arange(len(ytr)), ytr] -= 1.0
        W -= lr * (Ftr.T @ g) / len(ytr)
        bb -= lr * g.mean(0)
    z = Fte @ W + bb
    pred = z.argmax(1)
    acc = float((pred == yte).mean())
    hist = np.bincount(pred, minlength=task.M) / len(pred)
    return {"acc": acc, "pred_max": float(hist.max()), "n_distinct_pred": int((hist > 0).sum()),
            "feat_std": float(Fte.std())}


# ================================================================================================
# ADJUDICATION (prereg SS6) -- frozen both-way tokens, DUAL GATE + bonus S-R diagnostic.
# ================================================================================================
MARGIN_FEAS = 0.15
ROOM_MARGIN = 0.15
STRUCT_MARGIN = 0.05
COLLAPSE_PRED_MAX = 0.85
POOLED_OK_THRESH = 0.10


def gate_token(bptt, majority, oracle_random):
    feasible = bptt >= majority + MARGIN_FEAS
    if not feasible:
        return "GATE-FAIL-INFEASIBLE", feasible, None
    insufficient = (bptt - oracle_random) >= ROOM_MARGIN
    if insufficient:
        return "GATE-PASS", feasible, insufficient
    return "GATE-FAIL-RESERVOIR-SUFFICIENT", feasible, insufficient


def adjudicate_candidate(per_seed):
    """per_seed: list of dicts with majority/pooled/bptt/oracle_random/oracle_structured (+ diag)."""
    def mean_of(key):
        return float(np.mean([r[key] for r in per_seed]))
    majority, pooled = mean_of("majority"), mean_of("pooled")
    bptt = mean_of("bptt")
    oracle_random = mean_of("oracle_random_acc")
    oracle_structured = mean_of("oracle_structured_acc")
    token, feasible, insufficient = gate_token(bptt, majority, oracle_random)
    seeds = list(range(len(per_seed)))
    flips = []
    if len(seeds) >= 3:
        for drop in seeds:
            sub = [per_seed[i] for i in seeds if i != drop]
            m2 = float(np.mean([r["majority"] for r in sub]))
            b2 = float(np.mean([r["bptt"] for r in sub]))
            r2 = float(np.mean([r["oracle_random_acc"] for r in sub]))
            t2, _, _ = gate_token(b2, m2, r2)
            flips.append(t2)
        if any(f != token for f in flips):
            token = token + " (seed-removal flip: " + ",".join(flips) + ")"
    sr_gap = oracle_structured - oracle_random
    sr_token = "S-R-REPRODUCED" if sr_gap >= STRUCT_MARGIN else "S-R-NOT-REPRODUCED"
    pooled_ok = bool(abs(pooled - majority) < POOLED_OK_THRESH)
    rand_pmax = [r["oracle_random_diag"]["pred_max"] for r in per_seed]
    struct_pmax = [r["oracle_structured_diag"]["pred_max"] for r in per_seed]
    rand_collapsed = bool(np.mean([p > COLLAPSE_PRED_MAX for p in rand_pmax]) >= 0.5)
    struct_collapsed = bool(np.mean([p > COLLAPSE_PRED_MAX for p in struct_pmax]) >= 0.5)
    return {
        "TOKEN": token, "feasible": feasible, "reservoir_insufficient": insufficient,
        "leave_one_out": flips,
        "majority": majority, "pooled": pooled, "pooled_ok": pooled_ok,
        "bptt": bptt, "oracle_random": oracle_random, "oracle_structured": oracle_structured,
        "room_bptt_minus_random": bptt - oracle_random,
        "sr_gap_structured_minus_random": sr_gap, "SR_TOKEN": sr_token,
        "oracle_random_collapsed": rand_collapsed, "oracle_structured_collapsed": struct_collapsed,
    }


# ================================================================================================
# CONFIG
# ================================================================================================
def make_config(mode):
    if mode == "smoke":
        return dict(n_train=30, n_heldout=60, settle_iter=8, seeds=[0],
                    bptt_epochs=6, bptt_n=24, bptt_n_eval=40, bptt_lr=5e-3, bptt_lr_head=5e-2)
    # dev (prereg SS4/SS10; development-tier, D-V4-1)
    return dict(n_train=260, n_heldout=360, settle_iter=25, seeds=[0, 1, 2],
                bptt_epochs=100, bptt_n=180, bptt_n_eval=300, bptt_lr=5e-3, bptt_lr_head=5e-2)


def run_one_seed(cand_name, cand_spec, cfg, seed, quiet=False):
    task = BindTask(seed=seed, **cand_spec)
    emb = make_frozen_embedding(task.V)
    ear = v3.EarEmb(emb, N_E, seed=seed)
    Xtr, ytr = task.make_batch(cfg["n_train"], seed=100 + 7 * seed)
    Xte, yte = task.make_batch(cfg["n_heldout"], seed=300 + 7 * seed)
    majority = v3.majority_class_rate(yte)
    pooled = v3.linear_probe_pooled(task, emb, Xtr, ytr, Xte, yte, seed=seed)
    sub_dense = build_dense_substrate(seed)
    t0 = time.time()
    bptt = v3.bptt_ceiling(sub_dense, ear, task, Xtr, ytr, Xte, yte, cfg, None, seed=seed)
    t_bptt = time.time() - t0
    sub_r = build_torus_substrate(seed, "reservoir")
    oracle_random = oracle_probe(sub_r, ear, task, Xtr, ytr, Xte, yte, cfg, seed=seed)
    sub_s = build_torus_substrate(seed, "structured")
    oracle_structured = oracle_probe(sub_s, ear, task, Xtr, ytr, Xte, yte, cfg, seed=seed)
    rec = {"majority": majority, "pooled": pooled, "bptt": bptt, "bptt_seconds": t_bptt,
           "oracle_random_acc": oracle_random["acc"], "oracle_random_diag": oracle_random,
           "oracle_structured_acc": oracle_structured["acc"], "oracle_structured_diag": oracle_structured}
    if not quiet:
        print(f"    [{cand_name} seed={seed}] maj={majority:.3f} pooled={pooled:.3f} "
              f"bptt={bptt:.3f} ({t_bptt:.0f}s) oracle_R={oracle_random['acc']:.3f} "
              f"oracle_S={oracle_structured['acc']:.3f}", flush=True)
    return rec


def run_candidate(cand_name, cand_spec, cfg, quiet=False):
    per_seed = []
    for seed in cfg["seeds"]:
        per_seed.append(run_one_seed(cand_name, cand_spec, cfg, seed, quiet=quiet))
    verdict = adjudicate_candidate(per_seed)
    return {"per_seed": per_seed, "VERDICT": verdict}


# ================================================================================================
# SMOKE
# ================================================================================================
def smoke_cmd():
    t0 = time.time()
    out = {}
    print("=== BindTask construction + genuinely-joint sanity check ===")
    for name, spec in CANDIDATES.items():
        task = BindTask(seed=0, **spec)
        X, y = task.make_batch(200, seed=1)
        maj = v3.majority_class_rate(y)
        gj = task.genuinely_joint_check()
        out[name] = {"majority_n200": maj, "genuinely_joint": gj}
        print(f"  {name}: V={task.V} seq_len={task.seq_len} K_ARY={task.K_ARY} "
              f"majority(n=200)={maj:.3f} (chance={1.0/task.C:.3f}) "
              f"genuinely_joint_pass={gj['pass']} worst_dev={gj['worst_max_dev']:.4f}")
        assert gj["pass"], f"{name}: genuinely-joint sanity check FAILED"
    print("=== substrate plumbing (dense / reservoir-torus / structured-torus) ===")
    cfg = make_config("smoke")
    for name, spec in CANDIDATES.items():
        rec = run_one_seed(name, spec, cfg, seed=0, quiet=False)
        out[name]["smoke_run"] = rec
        assert rec["oracle_random_diag"]["feat_std"] > 1e-6, "reservoir features collapsed to a constant"
        assert rec["oracle_structured_diag"]["feat_std"] > 1e-6, "structured features collapsed to a constant"
    # harness-sanity precondition (prereg SS6): on BIND3, at least one of {bptt, oracle_structured}
    # must clear majority + MARGIN_FEAS at smoke scale, or the harness is presumed broken.
    b3 = out["BIND3"]["smoke_run"]
    sane = (b3["bptt"] >= b3["majority"] + MARGIN_FEAS) or \
           (b3["oracle_structured_acc"] >= b3["majority"] + MARGIN_FEAS)
    print(f"  harness-sanity precondition (BIND3 smoke scale): {'PASS' if sane else 'FAIL (not fatal at smoke scale)'}")
    out["elapsed_s"] = time.time() - t0
    with open(os.path.join(_HERE, "lm_hello_v4_taskgate_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    print(f"wrote lm_hello_v4_taskgate_smoke.json ({out['elapsed_s']:.0f}s)")
    return out


# ================================================================================================
# DEV -- the dual gate, checkpointed per candidate
# ================================================================================================
def prereg_committed():
    root = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=_HERE,
                          capture_output=True, text=True)
    if root.returncode != 0:
        return False, "not a git repo"
    top = root.stdout.strip()
    if not os.path.exists(os.path.join(top, PREREG)):
        return False, f"missing {PREREG}"
    d = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", PREREG], cwd=top,
                       capture_output=True, text=True)
    if d.stdout.strip():
        return False, f"{PREREG} has uncommitted changes"
    ls = subprocess.run(["git", "ls-files", "--", PREREG], cwd=top, capture_output=True, text=True)
    if not ls.stdout.strip():
        return False, f"{PREREG} not git-tracked"
    return True, "ok"


def dev_cmd():
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"REFUSED: {why} (prereg-before-stats discipline)")
    t0 = time.time()
    results = {}
    if os.path.exists(RESULTS_JSON):
        with open(RESULTS_JSON) as f:
            results = json.load(f)
    cfg = make_config("dev")
    for name, spec in CANDIDATES.items():
        if name in results and len(results[name].get("per_seed", [])) == len(cfg["seeds"]):
            print(f"  [{name}] already complete, skipping (checkpoint resume)")
            continue
        print(f"  === candidate {name} ===", flush=True)
        res = run_candidate(name, spec, cfg, quiet=False)
        results[name] = res
        with open(RESULTS_JSON, "w") as f:
            json.dump(results, f, indent=2, default=float)
        print(f"  [{name}] VERDICT={res['VERDICT']['TOKEN']}  "
              f"bptt={res['VERDICT']['bptt']:.3f} oracle_R={res['VERDICT']['oracle_random']:.3f} "
              f"room={res['VERDICT']['room_bptt_minus_random']:+.3f}  "
              f"SR={res['VERDICT']['SR_TOKEN']} (gap {res['VERDICT']['sr_gap_structured_minus_random']:+.3f})",
              flush=True)
    results["elapsed_s"] = time.time() - t0
    with open(RESULTS_JSON, "w") as f:
        json.dump(results, f, indent=2, default=float)
    print(f"\nwrote {RESULTS_JSON} ({results['elapsed_s']:.0f}s total)")
    print("\n=== GATE TABLE ===")
    for name in CANDIDATES:
        v = results[name]["VERDICT"]
        print(f"  {name:12s} maj={v['majority']:.3f} pooled={v['pooled']:.3f} bptt={v['bptt']:.3f} "
              f"oracle_R={v['oracle_random']:.3f} oracle_S={v['oracle_structured']:.3f} "
              f"-> {v['TOKEN']}  ({v['SR_TOKEN']})")
    return results


def main():
    threading.Thread(target=_watchdog, daemon=True).start()
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--dev", action="store_true")
    a = ap.parse_args()
    if a.smoke:
        smoke_cmd()
    elif a.dev:
        dev_cmd()
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
