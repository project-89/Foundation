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

# ----------------------------------------------------------------------------
# FROZEN VERDICT-GRID SCALE + MARGINS (DESIGN §5.5, §5.6 — sacred; MATCH the doc)
# ----------------------------------------------------------------------------
L_INT_VERDICT = 10               # N_INT=100 (routing_check.py:65 verdict scale)
N_SETTLE_VERDICT = 60            # settled QLRO relaxation (routing_check.py:82)
N_TRAIN_VERDICT = 4000           # ridge-fittable feature dims (routing_check.py:84)
N_HO_VERDICT = 2000              # (routing_check.py:85)
KCUT_VERDICT = 2                 # low-|k| QLRO slow modes; F2 dim = 2·(2·KCUT+1)² (§5.6)
N_FIEDLER_VERDICT = 16           # soft-mode count; scales with N_INT (§5.6)
FP_BINS_VERDICT = 64             # LM-05 CANONICAL_FP_HIST_BINS=64 (flash.rs:23)
MEM_CTRL_LAG_VERDICT = 4         # routing_check §11.3 MEM_CTRL_LAG=4
EP_EPOCHS_VERDICT = 20           # routing_check.py:86
SEEDS_VERDICT = [101, 102, 103]  # fresh (NOT ep_vehicle {42,43,44})

# frozen adjudication margins (DESIGN §5.5 — NEVER round up)
ABOVE_CHANCE = 0.10              # min acc-chance to count as "signal recovered at all"
KILL_MARGIN = 0.15               # min Δ_kill for READOUT-WAS-THE-KILLER
NULL_MARGIN = 0.05               # max Δ_kill for FEATURES-DONT-HELP
APPROACH_GAP = 0.15              # max acc_attn - best-structured for "approaches ceiling"
EXTRACT_GAP = 0.10               # min ridge - EP for "EP under-extracts" (§5.2 whisper)
PARTIAL_DECAY = 0.15             # far-range accuracy drop flagging PARTIAL

STRUCTURED = ("F2_field", "F3_fp", "F4_wind", "F5_fied", "Fall")
ALL_RIDGE_FAMILIES = ("F0_delta", "F0_mlp", "F1_theta", "F2_field", "F3_fp",
                      "F4_wind", "F5_fied", "Fall")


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


def ridge_acc_accd(Xtr, ytr, Xho, yho, dists):
    """Held-out ridge accuracy + the range-resolved acc(d) (bucketed by query-to-binding distance),
    for the §5.1 PARTIAL far-range-decay clause. `dists` aligns row-for-row with Xho/yho."""
    Wout = rc.ridge_fit(Xtr, ytr, rc.N_VAL_CLASSES)
    pred = rc.ridge_predict(Wout, Xho)
    acc = float(np.mean(pred == yho))
    per = {}
    for d, ok in zip(dists, (pred == yho)):
        per.setdefault(int(d), []).append(int(ok))
    accd = {int(d): float(np.mean(v)) for d, v in sorted(per.items())}
    return acc, accd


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
def _extract_all(W, ctx_list, L_int, n_settle, n_tot, free_idx, int_idx, out_idx, evecs,
                 kcut=KCUT, fp_bins=FP_BINS):
    """Run each context to its query-settled state ONCE, extract every feature family from that same
    state (the readout-fairness invariant: identical substrate, identical settle — only the READOUT
    differs). Also returns the per-context query-to-binding distance (for the range-decay clause)."""
    feats = {k: [] for k in ("F0_delta", "F1_theta", "F2_field", "F3_fp", "F4_wind", "F5_fied", "Fall")}
    ys, dists = [], []
    for c in ctx_list:
        th = rc.run_to_query(W, c, n_settle, n_tot, free_idx)
        f0 = feat_last_phase_delta(th, W, n_tot, free_idx, out_idx, int_idx)
        f1 = feat_raw_theta(th, int_idx, out_idx)
        f2 = feat_phase_field_lowk(th, int_idx, L_int, kcut)
        f3 = feat_plm_fingerprint(th, int_idx, out_idx, fp_bins)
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
        dists.append(int(c.get("dist", 0)))
    return {k: np.array(v) for k, v in feats.items()}, np.array(ys), dists


def run_task(task_name, train_ctx, ho_ctx, L_int, n_settle, seed,
             kcut=KCUT, n_fiedler=N_FIEDLER, fp_bins=FP_BINS, run_ep=False, ep_epochs=1):
    """One (task, seed): build the CRITICAL reservoir ONCE, extract every feature family from the same
    settled states, ridge-fit each (Tier-1). If run_ep, additionally EP-train the NATIVE readout-pair
    layout (Tier-2, DESIGN §3.2 scope) on the SAME reservoir + streams and eval by decode."""
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L_int)
    free_idx = rc.ev.FREE_IDX
    W = rc.make_reservoir(seed, rc.K_CRIT, L_int)          # the CRITICAL edge (QLRO operating point)
    evecs = _torus_laplacian_low_evecs(L_int, n_fiedler)

    Xtr, ytr, _ = _extract_all(W, train_ctx, L_int, n_settle, n_tot, free_idx, int_idx, out_idx,
                               evecs, kcut, fp_bins)
    Xho, yho, dho = _extract_all(W, ho_ctx, L_int, n_settle, n_tot, free_idx, int_idx, out_idx,
                                 evecs, kcut, fp_bins)

    res = {"task": task_name, "chance": CHANCE, "dims": {}, "acc": {}, "accd": {}}
    for k in Xtr:
        res["dims"][k] = int(Xtr[k].shape[1])
        a, ad = ridge_acc_accd(Xtr[k], ytr, Xho[k], yho, dho)
        res["acc"][k] = a
        res["accd"][k] = ad
    # the deployed-baseline emulation: frozen-random MLP on the flat |Δθ| input, trained final layer.
    Htr = _mlp_frozen_transform(Xtr["F0_delta"], seed + 777)
    Hho = _mlp_frozen_transform(Xho["F0_delta"], seed + 777)
    res["dims"]["F0_mlp"] = int(Htr.shape[1])
    a, ad = ridge_acc_accd(Htr, ytr, Hho, yho, dho)
    res["acc"]["F0_mlp"] = a
    res["accd"]["F0_mlp"] = ad
    # Tier-2 — EP-trained NATIVE readout (the pre-registered native rule; DESIGN §3.2, §5.2 whisper).
    if run_ep:
        Wep = rc.ep_train_readout(W, train_ctx, n_settle, ep_epochs, n_tot, free_idx, out_idx, seed)
        acc_ep, accd_ep = rc.eval_ep(Wep, ho_ctx, n_settle, n_tot, free_idx, out_idx)
        res["acc"]["EP"] = float(acc_ep)
        res["accd_ep"] = accd_ep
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
    # runtime projection for the frozen verdict grid (§5.6) — micro-benchmark × grid
    proj = project_runtime()
    results["runtime_projection"] = proj
    print(f"\n[runtime projection @ verdict scale]  ridge tier ~{proj['ridge_tier_minutes']:.1f} min  "
          f"+ EP tier ~{proj['ep_tier_hours']:.2f} h  =>  ~{proj['projected_total_hours']:.2f} h total")
    print(f"    (sec/feature-ctxrun={proj['sec_per_feature_ctxrun']:.3e}, "
          f"sec/EP-ctx-update={proj['sec_per_ep_ctx_update']:.3e}; frozen brute settle, fast_settle NOT reused)")

    # gate self-check (mirrors edge_memory_v2 / routing_check house idiom)
    committed = prereg_committed()
    results["machinery_pass"] = bool(ok)
    results["prereg_committed_clean"] = committed
    results["verdict_launch_command"] = ("cd foundation/experiments/ep_kuramoto && "
                                         "python3 -u winding_readout_proto.py --run --confirm-verdict")
    print(f"\nmachinery_pass = {ok}   (all feature extractors ran, ridge fit, accs finite in [0,1])")
    print(f"prereg_committed_clean = {committed}   (--run is GATED on the DESIGN doc being committed)")
    print(f"VERDICT LAUNCH (gated): {results['verdict_launch_command']}")

    out_path = os.path.join(_HERE, "winding_readout_proto_results_smoke.json")
    with open(out_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nwrote {out_path}")
    print("SMOKE STATUS:", "ALL PASS" if ok else "FAIL")
    return ok


# ============================================================================
# ADJUDICATION (DESIGN §5) — frozen both-way tokens + anti-confound gate + dissociation
# ============================================================================
def _agg(seed_results, subset):
    """Mean held-out accuracy per feature family over `subset` seeds; EP too (if present)."""
    acc = {f: float(np.mean([seed_results[sd]["acc"][f] for sd in subset])) for f in ALL_RIDGE_FAMILIES}
    has_ep = all("EP" in seed_results[sd]["acc"] for sd in subset)
    acc_ep = float(np.mean([seed_results[sd]["acc"]["EP"] for sd in subset])) if has_ep else None
    return acc, acc_ep


def _decay_of(seed_results, subset, fam):
    """Range-resolved near−far accuracy decay of `fam`, averaged over seeds (§5.1 far-range clause).
    Undefined (0.0) when the task has a single query-to-binding distance (memory-control fixed lag)."""
    decs = []
    for sd in subset:
        ad = seed_results[sd]["accd"].get(fam, {})
        if len(ad) >= 2:
            ds = sorted(ad)
            decs.append(ad[ds[0]] - ad[ds[-1]])
    return float(np.mean(decs)) if decs else 0.0


def _decide_token(gate_pass, dkill, best_minus_ch, approaches, decay):
    """The frozen §5.1 both-way tokens + the §5.3 anti-confound gate, decided BEFORE any run."""
    if not gate_pass:                                   # §5.3 anti-confound gate (SUBSTRATE-NOT-READOUT)
        return "SUBSTRATE-NOT-READOUT"
    if dkill >= KILL_MARGIN and best_minus_ch >= ABOVE_CHANCE:
        # gain clears the kill margin: KILLER only if it also approaches ceiling & is not short-range-only
        return "READOUT-WAS-THE-KILLER" if (approaches and decay < PARTIAL_DECAY) else "PARTIAL"
    if dkill < NULL_MARGIN:
        return "FEATURES-DONT-HELP"
    return "PARTIAL"                                     # NULL_MARGIN ≤ Δ_kill < KILL_MARGIN


def adjudicate_task(task_name, seed_results, attn_acc):
    """Aggregate over seeds (mean), decide the frozen token, run the §5.2 EP whisper, and re-adjudicate
    under single-seed removal (branch-flip annotated), mirroring routing_check.adjudicate_routing."""
    seeds = list(seed_results)
    acc, acc_ep = _agg(seed_results, seeds)
    best_fam = max(STRUCTURED, key=lambda f: acc[f])
    best = acc[best_fam]
    acc_mlp, acc_f1 = acc["F0_mlp"], acc["F1_theta"]
    dkill = best - acc_mlp                               # §4.1 contrast 1 (the primary)
    draw = best - acc_f1                                 # §4.1 contrast 2 (structure vs raw state)
    witness = max(acc[f] for f in ALL_RIDGE_FAMILIES) - CHANCE   # §4.1 contrast 3 (anti-confound)
    gate_pass = witness >= ABOVE_CHANCE
    decay = _decay_of(seed_results, seeds, best_fam)
    approaches = True if attn_acc is None else (attn_acc - best) <= APPROACH_GAP
    token_clean = _decide_token(gate_pass, dkill, best - CHANCE, approaches, decay)

    # §5.2 the ridge-vs-EP whisper (reported with every token)
    whisper = None
    if acc_ep is not None:
        ridge_best_all = max(acc[f] for f in ALL_RIDGE_FAMILIES)
        gap = ridge_best_all - acc_ep
        whisper = {"acc_ep": acc_ep, "ridge_best_all": ridge_best_all,
                   "ridge_minus_ep": gap, "f1_ridge_minus_ep": acc_f1 - acc_ep,
                   "token": "ridge>>EP (EP under-extracts)" if gap >= EXTRACT_GAP else "ridge≈EP"}

    # single-seed-removal re-adjudication (§5 aggregate rule)
    flips = []
    if len(seeds) >= 3:
        for drop in seeds:
            sub = [s for s in seeds if s != drop]
            a2, _ = _agg(seed_results, sub)
            bf2 = max(STRUCTURED, key=lambda f: a2[f])
            b2 = a2[bf2]
            dk2 = b2 - a2["F0_mlp"]
            w2 = max(a2[f] for f in ALL_RIDGE_FAMILIES) - CHANCE
            dc2 = _decay_of(seed_results, sub, bf2)
            ap2 = True if attn_acc is None else (attn_acc - b2) <= APPROACH_GAP
            flips.append(_decide_token(w2 >= ABOVE_CHANCE, dk2, b2 - CHANCE, ap2, dc2))
    token = token_clean
    if flips and any(f != token_clean for f in flips):
        token = token_clean + " (seed-removal flip: " + ",".join(flips) + ")"

    return {"task": task_name, "acc_by_family": acc, "best_structured_family": best_fam,
            "best_structured": best, "acc_last_phase_delta_mlp": acc_mlp, "acc_raw_theta": acc_f1,
            "delta_kill": dkill, "delta_raw": draw, "witness_above_chance": witness,
            "anti_confound_gate_pass": bool(gate_pass), "range_decay": decay,
            "attn_ceiling": attn_acc, "approaches_ceiling": bool(approaches),
            "whisper_ridge_vs_ep": whisper, "leave_one_out": flips,
            "TOKEN_clean": token_clean, "TOKEN": token}


def dissociate(routing_adj, mem_adj):
    """§5.4 MEMORY-NOT-ROUTING dissociation: is the readout gain confound-free (present where the signal
    is GUARANTEED, memory-control) or entangled with content-routing (routing only)?"""
    dk_r, dk_m = routing_adj["delta_kill"], mem_adj["delta_kill"]
    tr, tm = routing_adj["TOKEN_clean"], mem_adj["TOKEN_clean"]
    gain_r, gain_m = dk_r >= KILL_MARGIN, dk_m >= KILL_MARGIN
    if tr == "READOUT-WAS-THE-KILLER" and tm == "READOUT-WAS-THE-KILLER":
        label = "CONFOUND-FREE-READOUT-KILLER"           # cleanest evidence for §12.8 sub-direction 1
    elif gain_r and not gain_m:
        label = "MEMORY-NOT-ROUTING"                     # gain entangled with content-routing
    else:
        label = "CONSISTENT"
    return {"interaction_delta_kill_routing_minus_mem": dk_r - dk_m, "gain_routing": bool(gain_r),
            "gain_memory_ctrl": bool(gain_m), "DISSOCIATION": label}


# ============================================================================
# RUNTIME PROJECTION (honest, micro-benchmark based; frozen brute settle §5.6)
# ============================================================================
def project_runtime():
    import time as _t
    L, ns = L_INT_VERDICT, N_SETTLE_VERDICT
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    free_idx = rc.ev.FREE_IDX
    W = rc.make_reservoir(101, rc.K_CRIT, L)
    evecs = _torus_laplacian_low_evecs(L, N_FIEDLER_VERDICT)
    ctx = rc.make_context(np.random.default_rng(1))
    for _ in range(2):
        rc.run_to_query(W, ctx, ns, n_tot, free_idx)     # warm caches
    # ridge feature-extraction cost per context-run (ONE settle → all families)
    t0 = _t.time(); nb = 6
    for _ in range(nb):
        th = rc.run_to_query(W, ctx, ns, n_tot, free_idx)
        feat_last_phase_delta(th, W, n_tot, free_idx, out_idx, int_idx)
        feat_raw_theta(th, int_idx, out_idx)
        feat_phase_field_lowk(th, int_idx, L, KCUT_VERDICT)
        feat_plm_fingerprint(th, int_idx, out_idx, FP_BINS_VERDICT)
        feat_winding(th, int_idx, L)
        feat_fiedler(th, int_idx, evecs)
    sec_feat = (_t.time() - t0) / nb
    # EP context-update cost (run_to_query + symmetric ±β nudge settles)
    psi = rc.PSI_VAL[ctx["target"]]
    t0 = _t.time()
    for _ in range(nb):
        thq = rc.run_to_query(W, ctx, ns, n_tot, free_idx)
        rc.ev.settle_n(W, thq, +rc.BETA_NUDGE, psi, ns)
        rc.ev.settle_n(W, thq, -rc.BETA_NUDGE, psi, ns)
    sec_ep_ctx = (_t.time() - t0) / nb

    n_tasks, n_seed = 2, len(SEEDS_VERDICT)
    ridge_runs = n_tasks * n_seed * (N_TRAIN_VERDICT + N_HO_VERDICT)     # train+ho extraction (shared)
    ep_updates = n_tasks * n_seed * EP_EPOCHS_VERDICT * N_TRAIN_VERDICT  # EP nudge windows
    ep_eval = n_tasks * n_seed * N_HO_VERDICT                            # EP held-out decode
    sec_ridge = ridge_runs * sec_feat
    sec_ep = ep_updates * sec_ep_ctx + ep_eval * sec_feat
    total = sec_ridge + sec_ep
    return {"sec_per_feature_ctxrun": sec_feat, "sec_per_ep_ctx_update": sec_ep_ctx,
            "ridge_context_runs": int(ridge_runs), "ep_update_windows": int(ep_updates),
            "ep_eval_runs": int(ep_eval),
            "ridge_tier_minutes": sec_ridge / 60.0, "ep_tier_hours": sec_ep / 3600.0,
            "projected_total_hours": total / 3600.0,
            "note": "frozen brute settle (§5.6 N_SETTLE=60 run_to_query); fast_settle NOT reused "
                    "(it is bound to the critical_carry grammar vehicle + needs a per-settle Hessian "
                    "eigensolve, and swapping it would deviate from the frozen settle protocol)."}


# ============================================================================
# THE VERDICT GRID (GATED — refuses until the DESIGN doc is committed clean)
# ============================================================================
def run_verdict():
    import time as _t
    t0 = _t.time()
    L, ns = L_INT_VERDICT, N_SETTLE_VERDICT
    print("=" * 92)
    print("THE WINDING READOUT [VERDICT GRID] — the frozen §5 grid (this IS the pre-registered run)")
    print(f"  L_INT={L} N_SETTLE={ns} N_TRAIN={N_TRAIN_VERDICT} N_HO={N_HO_VERDICT} "
          f"KCUT={KCUT_VERDICT} N_FIEDLER={N_FIEDLER_VERDICT} FP_BINS={FP_BINS_VERDICT} "
          f"MEM_LAG={MEM_CTRL_LAG_VERDICT} EP_EPOCHS={EP_EPOCHS_VERDICT} seeds={SEEDS_VERDICT}")
    print("=" * 92)

    routing_tr = rc.make_contexts(N_TRAIN_VERDICT, TASK_TRAIN_SEED)
    routing_ho = rc.make_contexts(N_HO_VERDICT, TASK_HO_SEED)
    mem_tr = make_mem_ctrl_contexts(N_TRAIN_VERDICT, TASK_TRAIN_SEED + 1, lag=MEM_CTRL_LAG_VERDICT)
    mem_ho = make_mem_ctrl_contexts(N_HO_VERDICT, TASK_HO_SEED + 1, lag=MEM_CTRL_LAG_VERDICT)
    attn = float(rc.attention_baseline(routing_ho)["acc"])   # ceiling for ROUTING only (§4)

    results = {"mode": "verdict",
               "scale": {"L_INT": L, "N_SETTLE": ns, "N_TRAIN": N_TRAIN_VERDICT, "N_HO": N_HO_VERDICT,
                         "KCUT": KCUT_VERDICT, "N_FIEDLER": N_FIEDLER_VERDICT, "FP_BINS": FP_BINS_VERDICT,
                         "MEM_CTRL_LAG": MEM_CTRL_LAG_VERDICT, "EP_EPOCHS": EP_EPOCHS_VERDICT,
                         "SEEDS": SEEDS_VERDICT, "K_CRIT": rc.K_CRIT},
               "margins": {"ABOVE_CHANCE": ABOVE_CHANCE, "KILL_MARGIN": KILL_MARGIN,
                           "NULL_MARGIN": NULL_MARGIN, "APPROACH_GAP": APPROACH_GAP,
                           "EXTRACT_GAP": EXTRACT_GAP, "PARTIAL_DECAY": PARTIAL_DECAY},
               "chance": CHANCE, "attn_ceiling_routing": attn, "per_seed": {}}

    task_seed = {}
    for name, tr, ho in (("routing", routing_tr, routing_ho), ("memory_ctrl", mem_tr, mem_ho)):
        task_seed[name] = {}
        for sd in SEEDS_VERDICT:
            r = run_task(name, tr, ho, L, ns, sd, KCUT_VERDICT, N_FIEDLER_VERDICT, FP_BINS_VERDICT,
                         run_ep=True, ep_epochs=EP_EPOCHS_VERDICT)
            task_seed[name][sd] = r
            best = max(r["acc"][f] for f in STRUCTURED)
            print(f"  [{name:11s} seed{sd}] best-struct={best:.3f}  F0_mlp={r['acc']['F0_mlp']:.3f}  "
                  f"F1={r['acc']['F1_theta']:.3f}  EP={r['acc'].get('EP', float('nan')):.3f}")
    results["per_seed"] = task_seed

    routing_adj = adjudicate_task("routing", task_seed["routing"], attn)
    mem_adj = adjudicate_task("memory_ctrl", task_seed["memory_ctrl"], None)
    diss = dissociate(routing_adj, mem_adj)
    results["adjudication"] = {"routing": routing_adj, "memory_ctrl": mem_adj, "dissociation": diss}
    results["runtime_seconds"] = round(_t.time() - t0, 1)

    print("\n" + "=" * 92)
    for adj in (routing_adj, mem_adj):
        print(f"[{adj['task']:11s}]  TOKEN = {adj['TOKEN']}")
        print(f"    Δ_kill={adj['delta_kill']:+.3f} (margin {KILL_MARGIN}) | Δ_raw={adj['delta_raw']:+.3f} | "
              f"witness={adj['witness_above_chance']:+.3f} (gate {'PASS' if adj['anti_confound_gate_pass'] else 'FAIL'}) | "
              f"best={adj['best_structured']:.3f} ({adj['best_structured_family']})")
        if adj["whisper_ridge_vs_ep"]:
            w = adj["whisper_ridge_vs_ep"]
            print(f"    whisper: {w['token']} (ridge_best={w['ridge_best_all']:.3f} - EP={w['acc_ep']:.3f} "
                  f"= {w['ridge_minus_ep']:+.3f})")
    print(f"[dissociation]  {diss['DISSOCIATION']}  "
          f"(interaction Δ_kill_routing−Δ_kill_mem = {diss['interaction_delta_kill_routing_minus_mem']:+.3f})")
    print("=" * 92)

    out_path = os.path.join(_HERE, "winding_readout_proto_results.json")
    with open(out_path, "w") as f:
        json.dump(results, f, indent=2, default=float)
    print(f"wrote {out_path}  ({results['runtime_seconds']} s)")
    return results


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
        run_verdict()
        sys.exit(0)
    else:
        ok = smoke()
        sys.exit(0 if ok else 1)
