#!/usr/bin/env python3
"""WINDING READOUT PROTOTYPE — the §12.8 readout build (proposed 2026-06-01, never built).

Companion to `foundation/docs/WINDING_READOUT_DESIGN_2026-07-05.md`.

THE PROBLEM (LIVING_MIND_MASTER_HANDOFF.md:2186-2195): the deployed readout is a 2-layer MLP on
`last_phase_delta` — a single |Δθ| per node (`lattice_engine/src/phase_momentum.rs:2-10`,
`living_mind.rs:72`), a MAGNITUDE-ONLY, phase-blind, per-node scalar. It DISCARDS the PLM / cluster /
winding / phase-field structure the substrate provably carries (T-MEM: the memory is in the phase
field's slow power-law modes, `TMEM_CAPACITY_2026-07-05.md`; WORLD_I: the coupling manifold holds
structure the histogram key discards). This proto builds the FEATURE LADDER and measures whether a
richer readout, reading the SAME settled state, recovers signal the flat summary throws away.

DISCIPLINE: NOT a verdict. This is a machinery + information-content SMOKE at tiny scale. It reuses
the edge_memory_v2 critical lattice + the routing task streams VERBATIM (import-and-rebind, the
`critical_carry_vehicle.py:patch_ev()` idiom) — no physics function is forked. The gated verdict is
registered in the DESIGN doc and refuses to run until that doc is git-committed (mirrors
`edge_memory_v2.py:1093` / `routing_check.py:prereg_committed()`).

Usage:
    python3 winding_readout_proto.py            # smoke (default, ~20-40 s, numpy only)
    python3 winding_readout_proto.py --run       # GATED: refuses until the DESIGN doc is committed
"""
import os
import sys
import json
import math
import argparse
import subprocess
import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_EP_VEHICLE = os.path.normpath(os.path.join(_HERE, "..", "ep_vehicle"))
for p in (_HERE, _EP_VEHICLE):
    if p not in sys.path:
        sys.path.insert(0, p)

import edge_memory_v2 as em      # lattice + settling physics (the QLRO instrument)
import routing_check as rc       # the routing task streams + reservoir + ridge (VERBATIM)

# The DESIGN doc this proto instantiates (gate target, mirrors house idiom).
PREREG = "docs/WINDING_READOUT_DESIGN_2026-07-05.md"

# ----------------------------------------------------------------------------
# FROZEN PROTO CONSTANTS (smoke scale — the verdict grid lives in the DESIGN doc §5)
# ----------------------------------------------------------------------------
L_INT_SMOKE = 6                  # internal torus side => N_INT = 36 (tiny; machinery only)
N_SETTLE_SMOKE = 30              # T=0 settle steps per stream event
N_TRAIN_SMOKE = 200              # ridge train contexts
N_HO_SMOKE = 120                 # held-out contexts
KCUT = 2                         # phase-field low-|k| cutoff (QLRO slow modes)
N_FIEDLER = 8                    # # of lowest non-trivial Laplacian modes projected onto
FP_BINS = 32                     # PLM cos(Δθ) histogram bins (LM-05 histogram-only shape)
MEM_CTRL_LAG = 3                 # position-addressed memory-control lag (< R_BINDINGS)
MLP_HIDDEN = 32                  # frozen-random MLP hidden dim (phase_momentum.rs:31 "hidden_d ≈ 32")
TASK_TRAIN_SEED = 81001
TASK_HO_SEED = 81002
CHANCE = rc.CHANCE               # 1/N_VAL = 0.125


# ============================================================================
# THE FEATURE LADDER  (each tier justified by an in-tree result; see DESIGN §2)
# ============================================================================
def _free_theta(theta, int_idx, out_idx):
    """The settled phase over the free (internal torus + output) sites."""
    return theta[np.concatenate([int_idx, out_idx])]


def feat_last_phase_delta(theta_q, W, n_tot, free_idx, out_idx, int_idx):
    """F0 — THE DEPLOYED BASELINE INPUT. A single |Δθ| per free node: magnitude-only, phase-blind,
    per-node scalar — the exact object `HighPerfLattice::last_phase_delta` feeds the Mouth MLP
    (`phase_momentum.rs:2-10`, `living_mind.rs:72`). One more dynamics step at the settled state gives
    the per-node phase velocity magnitude (noise off, T=0 vehicle relaxation)."""
    th_next = rc.ev.settle_n(W, theta_q.copy(), 0.0, None, 1)
    dtheta = np.angle(np.exp(1j * (th_next - theta_q)))     # wrapped Δθ
    sel = np.concatenate([int_idx, out_idx])
    return np.abs(dtheta[sel])                              # |Δθ| per free node (the flat summary)


def feat_raw_theta(theta_q, int_idx, out_idx):
    """F1 — RIDGE-ON-RAW-θ. [cos θ, sin θ] over free sites — identical to
    `routing_check.substrate_features` (the RC 'is routing present in the representation' probe)."""
    return rc.substrate_features(theta_q, int_idx, out_idx)


def feat_phase_field_lowk(theta_q, int_idx, L_int, kcut=KCUT):
    """F2 — QLRO SLOW MODES (T-MEM: the memory is HERE, in the low-spatial-frequency phase pattern,
    `TMEM_CAPACITY_2026-07-05.md`). 2D FFT of e^{iθ} on the internal torus; keep |kx|,|ky| ≤ kcut;
    flatten real+imag."""
    field = np.exp(1j * theta_q[int_idx]).reshape(L_int, L_int)
    F = np.fft.fft2(field) / (L_int * L_int)
    ks = [k % L_int for k in range(-kcut, kcut + 1)]
    sub = F[np.ix_(ks, ks)].ravel()
    return np.concatenate([sub.real, sub.imag])


def feat_plm_fingerprint(theta_q, int_idx, out_idx, bins=FP_BINS):
    """F3 — THE PLM FINGERPRINT (LM-05 1.000 self-retrieval; `flash.rs:136` histogram-only shape).
    L2-normalized histogram of cos(Δθ) over free-site pairs."""
    th = _free_theta(theta_q, int_idx, out_idx)
    i, j = np.triu_indices(len(th), k=1)
    c = np.cos(th[i] - th[j])
    hist, _ = np.histogram(c, bins=bins, range=(-1.0, 1.0))
    hist = hist.astype(float)
    nrm = np.linalg.norm(hist)
    return hist / nrm if nrm > 1e-9 else hist


def _plaquette_winding_field(theta_field):
    """Per-plaquette vortex winding number on the torus (standard 2D-XY): sum the wrapped bond phase
    differences counterclockwise around each unit plaquette, /2π ∈ {-1,0,+1}. This is the cycle-space
    object the engine's topology machinery computes on its own graph
    (`lattice_engine/src/topology.rs:29` skyrmion π₃ / `:340` Wilson-loop holonomy)."""
    L = theta_field.shape[0]
    right = np.angle(np.exp(1j * (np.roll(theta_field, -1, axis=1) - theta_field)))  # (r,c)->(r,c+1)
    down = np.angle(np.exp(1j * (np.roll(theta_field, -1, axis=0) - theta_field)))   # (r,c)->(r+1,c)
    # CCW loop (r,c)->(r,c+1)->(r+1,c+1)->(r+1,c)->(r,c):
    #   +right[r,c] + down[r,c+1] - right[r+1,c] - down[r,c]
    circ = right + np.roll(down, -1, axis=1) - np.roll(right, -1, axis=0) - down
    return np.round(circ / (2.0 * math.pi)).astype(int)     # winding charge per plaquette


def feat_winding(theta_q, int_idx, L_int):
    """F4 — CLUSTER/WINDING FEATURES: per-plaquette winding-charge histogram + total vorticity + net
    circulation + the TWO non-contractible toroidal winding numbers (the PLM-torus holonomy the
    §12.8 doc names). The cycle-space objects from the harmonic work."""
    field = theta_q[int_idx].reshape(L_int, L_int)
    w = _plaquette_winding_field(field)
    charge_hist = np.array([np.sum(w == -1), np.sum(w == 0), np.sum(w == 1)], dtype=float)
    total_vort = float(np.sum(np.abs(w)))
    net_circ = float(np.sum(w))
    # global (homology) winding: wrapped phase accumulated around each torus cycle.
    row_bonds = np.angle(np.exp(1j * (np.roll(field, -1, axis=1) - field)))
    col_bonds = np.angle(np.exp(1j * (np.roll(field, -1, axis=0) - field)))
    winding_x = np.sum(row_bonds, axis=1) / (2.0 * math.pi)   # per-row holonomy (L values)
    winding_y = np.sum(col_bonds, axis=0) / (2.0 * math.pi)   # per-col holonomy (L values)
    return np.concatenate([
        charge_hist / max(1.0, charge_hist.sum()),
        [total_vort / (L_int * L_int), net_circ],
        winding_x, winding_y,
    ])


def _torus_laplacian_low_evecs(L_int, m=N_FIEDLER):
    """The m lowest NON-TRIVIAL eigenvectors of the torus graph Laplacian (the soft/Fiedler modes;
    `lattice_engine/src/spectral.rs:47` compute_fiedler). On the homogeneous torus these ARE the low 2D
    Fourier modes (so F5 ≈ F2 here); on the engine's IRREGULAR LEARNED graph they differ — that is the
    point of carrying F5 as a distinct tier (DESIGN §2, honest note)."""
    PI, PJ, N = em.lattice_neighbors(L_int)
    Lap = np.zeros((N, N))
    for a, b in zip(PI, PJ):
        Lap[a, b] -= 1.0
        Lap[b, a] -= 1.0
        Lap[a, a] += 1.0
        Lap[b, b] += 1.0
    evals, evecs = np.linalg.eigh(Lap)
    return evecs[:, 1:1 + m]                                # drop the constant (λ0) mode


def feat_fiedler(theta_q, int_idx, evecs):
    """F5 — FIEDLER-COORDINATE PROJECTIONS: project [cos θ, sin θ] onto the low soft modes."""
    th = theta_q[int_idx]
    return np.concatenate([np.cos(th) @ evecs, np.sin(th) @ evecs])


# ============================================================================
# READOUTS (tier 1 = ridge; EP + attention are SPEC in the DESIGN doc)
# ============================================================================
def _mlp_frozen_transform(X, seed, hidden=MLP_HIDDEN):
    """The deployed readout's FIRST layer: a frozen-random Xavier projection + relu
    (`phase_momentum.rs:8` `hidden = relu(phase_delta @ W_in)`). A TRAINED ridge on the hidden layer
    follows — a GENEROUS emulation (the shipped v1 W_out is also frozen-random, `phase_momentum.rs:40`):
    if even the generous, trained-final-layer version fails, the indictment of the flat input is clean."""
    rng = np.random.default_rng(seed)
    d = X.shape[1]
    W_in = rng.normal(0.0, math.sqrt(2.0 / d), size=(d, hidden))
    return np.maximum(0.0, X @ W_in)


def ridge_acc(Xtr, ytr, Xho, yho):
    Wout = rc.ridge_fit(Xtr, ytr, rc.N_VAL_CLASSES)
    return float(np.mean(rc.ridge_predict(Wout, Xho) == yho))


# ============================================================================
# TASKS: routing (content-addressed) + memory-control (position-addressed)
# ============================================================================
def make_mem_ctrl_contexts(n, seed, lag=MEM_CTRL_LAG, R=rc.R_BINDINGS):
    """Position-addressed memory-control (routing-prereg §11.1 dissociation task): identical stream
    statistics/alphabet to routing, but the target is the value at a FIXED KNOWN lag before the query
    — requires matched memory depth, requires NO content-routing. T-MEM guarantees the QLRO edge carries
    this (EDGE_MEMORY_V2 CONFIRMED), so a rich readout beating the flat one HERE is a confound-free
    readout-expressiveness demonstration."""
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        c = rc.make_context(rng, R)
        qpos = c["q"]
        src = max(0, qpos - lag)
        c = dict(c)
        c["target"] = int(c["vals"][src])
        c["dist"] = int(lag)
        out.append(c)
    return out


# ============================================================================
# SMOKE
# ============================================================================
def _extract_all(W, ctx_list, L_int, n_settle, n_tot, free_idx, int_idx, out_idx, evecs):
    """Run each context to its query-settled state ONCE, extract every feature family from that same
    state (the readout-fairness invariant: identical substrate, identical settle — only the READOUT
    differs)."""
    feats = {k: [] for k in ("F0_delta", "F1_theta", "F2_field", "F3_fp", "F4_wind", "F5_fied", "Fall")}
    ys = []
    for c in ctx_list:
        th = rc.run_to_query(W, c, n_settle, n_tot, free_idx)
        f0 = feat_last_phase_delta(th, W, n_tot, free_idx, out_idx, int_idx)
        f1 = feat_raw_theta(th, int_idx, out_idx)
        f2 = feat_phase_field_lowk(th, int_idx, L_int)
        f3 = feat_plm_fingerprint(th, int_idx, out_idx)
        f4 = feat_winding(th, int_idx, L_int)
        f5 = feat_fiedler(th, int_idx, evecs)
        feats["F0_delta"].append(f0)
        feats["F1_theta"].append(f1)
        feats["F2_field"].append(f2)
        feats["F3_fp"].append(f3)
        feats["F4_wind"].append(f4)
        feats["F5_fied"].append(f5)
        feats["Fall"].append(np.concatenate([f2, f3, f4, f5]))
        ys.append(c["target"])
    return {k: np.array(v) for k, v in feats.items()}, np.array(ys)


def run_task(task_name, train_ctx, ho_ctx, L_int, n_settle, seed):
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L_int)
    free_idx = rc.ev.FREE_IDX
    W = rc.make_reservoir(seed, rc.K_CRIT, L_int)          # the CRITICAL edge (QLRO operating point)
    evecs = _torus_laplacian_low_evecs(L_int)

    Xtr, ytr = _extract_all(W, train_ctx, L_int, n_settle, n_tot, free_idx, int_idx, out_idx, evecs)
    Xho, yho = _extract_all(W, ho_ctx, L_int, n_settle, n_tot, free_idx, int_idx, out_idx, evecs)

    res = {"task": task_name, "chance": CHANCE, "dims": {}, "acc": {}}
    for k in Xtr:
        res["dims"][k] = int(Xtr[k].shape[1])
        res["acc"][k] = ridge_acc(Xtr[k], ytr, Xho[k], yho)
    # the deployed-baseline emulation: frozen-random MLP on the flat |Δθ| input, trained final layer.
    Htr = _mlp_frozen_transform(Xtr["F0_delta"], seed + 777)
    Hho = _mlp_frozen_transform(Xho["F0_delta"], seed + 777)
    res["dims"]["F0_mlp"] = int(Htr.shape[1])
    res["acc"]["F0_mlp"] = ridge_acc(Htr, ytr, Hho, yho)
    return res


def smoke():
    print("=== WINDING READOUT PROTO — SMOKE (machinery + info-content; NOT a verdict) ===")
    L, ns = L_INT_SMOKE, N_SETTLE_SMOKE
    routing_tr = rc.make_contexts(N_TRAIN_SMOKE, TASK_TRAIN_SEED)
    routing_ho = rc.make_contexts(N_HO_SMOKE, TASK_HO_SEED)
    mem_tr = make_mem_ctrl_contexts(N_TRAIN_SMOKE, TASK_TRAIN_SEED + 1)
    mem_ho = make_mem_ctrl_contexts(N_HO_SMOKE, TASK_HO_SEED + 1)

    results = {"scale": {"L_INT": L, "N_SETTLE": ns, "n_train": N_TRAIN_SMOKE, "n_ho": N_HO_SMOKE,
                         "K_CRIT": rc.K_CRIT}, "chance": CHANCE, "tasks": {}}
    for name, tr, ho in (("routing", routing_tr, routing_ho), ("memory_ctrl", mem_tr, mem_ho)):
        r = run_task(name, tr, ho, L, ns, seed=101)
        results["tasks"][name] = r
        print(f"\n[{name}]  chance={CHANCE:.3f}   (held-out ridge accuracy per feature family)")
        order = ["F0_delta", "F0_mlp", "F1_theta", "F2_field", "F3_fp", "F4_wind", "F5_fied", "Fall"]
        for k in order:
            print(f"   {k:10s} dim={r['dims'][k]:4d}   acc={r['acc'][k]:.3f}")

    # machinery checks (what the smoke actually certifies)
    ok = True
    for name, r in results["tasks"].items():
        for k, v in r["acc"].items():
            if not (0.0 <= v <= 1.0) or not np.isfinite(v):
                ok = False
        for k, d in r["dims"].items():
            if d <= 0:
                ok = False
    # gate self-check (mirrors edge_memory_v2 / routing_check house idiom)
    committed = prereg_committed()
    results["machinery_pass"] = bool(ok)
    results["prereg_committed_clean"] = committed
    print(f"\nmachinery_pass = {ok}   (all feature extractors ran, ridge fit, accs finite in [0,1])")
    print(f"prereg_committed_clean = {committed}   (--run is GATED on the DESIGN doc being committed)")

    out_path = os.path.join(_HERE, "winding_readout_proto_results_smoke.json")
    with open(out_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nwrote {out_path}")
    print("SMOKE STATUS:", "ALL PASS" if ok else "FAIL")
    return ok


def prereg_committed():
    """Refuses --run until the DESIGN doc is git-tracked AND clean (house gate idiom, copied shape from
    edge_memory_v2.py:1093 / routing_check.prereg_committed)."""
    foundation = os.path.normpath(os.path.join(_HERE, "..", ".."))
    try:
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", PREREG],
                                 cwd=foundation, capture_output=True, text=True)
        if tracked.returncode != 0:
            return False
        diff = subprocess.run(["git", "diff", "--quiet", "HEAD", "--", PREREG], cwd=foundation)
        return diff.returncode == 0
    except Exception:
        return False


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="store_true", help="GATED verdict grid (refuses until DESIGN committed)")
    ap.add_argument("--confirm-verdict", action="store_true")
    args = ap.parse_args()
    if args.run:
        if not prereg_committed():
            print("REFUSED: docs/WINDING_READOUT_DESIGN_2026-07-05.md is not git-committed-clean.")
            print("The verdict grid is FROZEN in that doc §5 and cannot run until it is committed.")
            sys.exit(2)
        if not args.confirm_verdict:
            print("REFUSED: pass --confirm-verdict to run the frozen verdict grid.")
            sys.exit(2)
        print("Verdict grid not implemented in the proto — see DESIGN §5 for the frozen grid + gate.")
        sys.exit(0)
    else:
        ok = smoke()
        sys.exit(0 if ok else 1)
