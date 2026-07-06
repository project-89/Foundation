#!/usr/bin/env python3
"""
THE CRITICAL-CARRY VEHICLE — the decisive TEMPORAL experiment.

QUESTION: does holding the vehicle's internal substrate AT THE EDGE (in the
edge_memory_v2-CONFIRMED QLRO marginal memory phase) CLOSE the EP-vs-BPTT
carry gap that the deep-basin vehicle exposed?  I.e. does the CRITICAL MEDIUM
supply the temporal kernel "for free", so that EP's local equilibrium
estimator no longer pays the cross-window credit-assignment penalty that BPTT's
backprop-through-time captured on the deep-basin substrate?

Implements docs/CRITICAL_CARRY_PREREG_2026-07-05.md (frozen §1-9).

WHAT IS REUSED, VERBATIM (import, NO fork):
  * ep_vehicle.py — the grammar, phase codes, T=0 vehicle physics (grad_theta,
    settle_n, Hessian, EP/BPTT/zo arms, N* self-certification, the equivalence
    battery, the leak certificate, train_arm, evaluate).  We IMPORT ep_vehicle
    as `ev` and REBIND its module globals (N_INT, N, index sets, the trainable
    PAIRS, make_weights) so the *same* code runs on a *different* substrate.
    Not one physics function is copied.
  * edge_memory_v2.py — the finite-T QLRO instrument (run_lattice, unbiased
    ACF, lambda_mem, tau_e criterion) — used as the EXTERNAL substrate
    certificate that the reservoir coupling sits in the marginal window.

WHAT IS SWAPPED (the ONLY change): the internal substrate.
  deep-basin (frozen comparator): the internal 16 oscillators were coupled by a
    TRAINABLE dense mixed-sign Gaussian W (frustrated ⇒ deep basin, exponential
    forgetting; the carried state is quickly slaved to the input).
  critical (here): the internal N_INT = L_INT^2 oscillators form a FIXED 2D-XY
    ferromagnetic TORUS PATCH (nearest-neighbour bonds K_int = beta_edge, held
    at the finite-size marginal edge — the edge_memory_v2-validated regime, NOT
    the spin-glass W).  The internal bulk is a RESERVOIR held at the edge; only
    the read-in (input→internal/output) and read-out (internal→output,
    output→output) bonds are trained.  THE CARRY = the persisting phase field.

SCOPE / HONEST LABELS (the finite-T ↔ T=0 reconciliation, disclosed):
  The learning dynamics stay T=0 deterministic (this is what makes N*, the
  settling certificate, and BPTT-through-settling well-defined; the frozen
  comparator is also T=0 — so the swap is CONTROLLED: same everything, only the
  internal coupling changes).  "At the edge" is CERTIFIED on the same coupling
  by the finite-T v2 instrument (tau_e >= 5, the marginal-window criterion) —
  an EXTERNAL substrate property, not a claim about the T=0 loop's temperature.
  The finite-SIZE marginal edge of a small patch is beta ~ 0.90 (L=10), shifted
  DOWN from the L=96 bulk plateau (>=1.12) by finite size — DISCLOSED, and the
  v2 CONFIRMED verdict is what licenses "this coupling is in the QLRO memory
  phase".  See prereg §3.4.

Run:
  smoke   : python3 critical_carry_vehicle.py --mode smoke
  verdict : python3 critical_carry_vehicle.py --mode verdict --confirm-verdict
            (GATED: docs/CRITICAL_CARRY_PREREG_2026-07-05.md git-committed BEFORE launch.)
"""

import argparse
import json
import math
import os
import subprocess
import sys
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
sys.path.insert(0, os.path.join(_HERE, "..", "ep_kuramoto"))

import ep_vehicle as ev            # reused verbatim (rebound globals)
import edge_memory_v2 as em        # finite-T QLRO instrument (substrate certificate)

# ============================================================================
# FROZEN CONSTANTS (prereg §3)
# ============================================================================
PREREG = "docs/CRITICAL_CARRY_PREREG_2026-07-05.md"

# --- architecture: same N_IN/N_OUT/anchor/nudge/eta as the deep-basin comparator;
#     the internal block is an L_INT x L_INT 2D-XY torus reservoir. ---
N_IN, N_OUT = 8, 8                 # unchanged ⇒ PHI_IN / PSI_OUT phase codes reused verbatim
L_INT = 10                         # internal 2D-XY torus side ⇒ N_INT = 100 sites
N_INT = L_INT * L_INT
N_TOT = N_IN + N_INT + N_OUT       # 116
K_INT = 0.90                       # internal ferro bond = beta_edge (DESIGN-CHOICE: the L=10
                                   # finite-size marginal edge; tau_e in [11.8, 78.2] over seeds
                                   # {42,43,44}, all >= 5, none frozen — CERTIFIED at run start).
W_SCALE_TRAIN = 0.3                # trainable read-in/read-out init (SAME as deep-basin make_weights)
ANCHOR = 0.25                      # inherited onsite anchor (guarantees the T=0 clamped Hessian is PD)
BETA_NUDGE = 0.003                 # inherited symmetric ±beta nudge (validated: cos(EP,implicit)=1.0)

# --- tau_e substrate certificate (v2 criterion): the reservoir MUST sit in the
#     marginal window on the vehicle's own seeds before any arm runs. ---
TAU_MARG = em.TAU_MARG_TIME        # 5.0 — the v2 marginal criterion (tau_e >= 5.0)
CERT_TAU_SEEDS = [42, 43, 44]      # the verdict seeds; the certificate is on THESE realizations
CERT_TAU_NREC = 12000              # finite-T record length for the certificate
CERT_TAU_ANNEAL = 8000             # coupling-ramp anneal for the certificate

# --- THE FROZEN COMPARATOR (deep-basin, EP_VEHICLE_VERDICT_2026-07-04, branch 4).
#     Read straight off ep_vehicle_results_verdict.json — never re-tuned. ---
DEEP = {
    "ep": 0.6369, "bptt": 0.7201, "zo": 0.2053,
    "gap": 0.0832,                 # BPTT - EP  (with carry)
    "ratio": 0.8845,               # EP / BPTT  (with carry)
    "ep_ablate": 0.6629, "bptt_ablate": 0.6911,
    "gap_ablate": 0.0282,          # BPTT - EP  (carry reset each window)
    "ep_carry_delta": +0.026,      # ep_ablate - ep : carry HURT EP on the deep basin
    "bptt_carry_delta": -0.029,    # bptt_ablate - bptt : carry HELPED BPTT on the deep basin
}

# --- FROZEN both-way verdict thresholds (prereg §8). Symmetric band around the
#     deep-basin ratio 0.8845 (+/-0.065): closes >= 0.95, widens <= 0.82. ---
GATE_BPTT_MIN = 0.35               # vehicle informative (matches deep-basin gate V)
BOTH_DEGRADE_ACC = 0.45            # both arms below this ⇒ criticality hurt task learning
RATIO_CLOSE = 0.95                 # ratio_crit >= this ⇒ gap closed toward 1
GAP_CLOSE = 0.045                  # AND gap_crit <= this (≈ half the deep-basin gap)
RATIO_WIDEN = 0.82                 # ratio_crit <= this ⇒ gap widened
GAP_WIDEN = 0.12                   # OR gap_crit >= this

# --- shapes ---
SMOKE_SEEDS = [42]
SMOKE_EPOCHS = 2
SMOKE_LEN = 256
# FROZEN budget-aware verdict shape (prereg §5.2). Reduced from the comparator's
# 2048/25 because the critical substrate's critical slowing (n_star ~2k, rising
# under re-cert) multiplies per-window cost; the PRIMARY comparison quantity is
# the dimensionless EP/BPTT RATIO (both arms, same shape), which is far more
# shape-robust than absolute accuracy. See §5.2 for the disclosed caveat.
VERDICT_SEEDS = [42, 43, 44]
VERDICT_EPOCHS = 15
VERDICT_LEN = 1024
BLOCK = ev.BLOCK_DEFAULT           # 32 (inherited)

CODE_SEED = ev.CODE_SEED
TRAIN_STREAM_SEED = ev.TRAIN_STREAM_SEED
HELDOUT_STREAM_SEED = ev.HELDOUT_STREAM_SEED


# ============================================================================
# THE SWAP — rebind ep_vehicle's globals to the critical (reservoir) substrate
# ============================================================================
def _internal_bonds_global():
    """The L_INT x L_INT torus nearest-neighbour bonds, in GLOBAL indices
    (offset by N_IN so internal sites occupy [N_IN, N_IN+N_INT))."""
    pI, pJ, _ = em.lattice_neighbors(L_INT)
    return [(int(a) + N_IN, int(b) + N_IN) for a, b in zip(pI, pJ)]


def _trainable_pairs():
    """PAIRS trained by the arms: every pair with >= 1 FREE endpoint that is NOT
    an internal-internal pair (the internal bulk is the FIXED reservoir). Yields
    {input-internal, input-output, internal-output, output-output}."""
    def is_int(x):
        return N_IN <= x < N_IN + N_INT
    return [(i, j) for i in range(N_TOT) for j in range(i + 1, N_TOT)
            if (i >= N_IN or j >= N_IN) and not (is_int(i) and is_int(j))]


INTERNAL_BONDS = _internal_bonds_global()
PAIRS = _trainable_pairs()
PI_ = np.array([p[0] for p in PAIRS])
PJ_ = np.array([p[1] for p in PAIRS])
P_DIM = len(PAIRS)


def make_weights_reservoir(rng):
    """W0 = small random trainable read-in/read-out bonds (on PAIRS only) +
    the FIXED 2D-XY ferromagnetic torus reservoir (K_int on the lattice bonds,
    0 on non-adjacent internal pairs). The reservoir bonds are NOT in PAIRS ⇒
    the arms never update them (upd_matrix writes only (PI_,PJ_)); grad_theta
    still sees them (full dense W) so the physics is correct."""
    W = np.zeros((N_TOT, N_TOT))
    vals = rng.normal(0.0, W_SCALE_TRAIN, size=P_DIM)
    W[PI_, PJ_] = vals
    W[PJ_, PI_] = vals
    for gi, gj in INTERNAL_BONDS:
        W[gi, gj] = K_INT
        W[gj, gi] = K_INT
    np.fill_diagonal(W, 0.0)
    return W


def patch_ev():
    """Rebind ep_vehicle's module globals so its VERBATIM code runs on the
    critical substrate. Every ev.* function resolves these at call time."""
    ev.N_IN, ev.N_INT, ev.N_OUT, ev.N = N_IN, N_INT, N_OUT, N_TOT
    ev.IN_IDX = np.arange(0, N_IN)
    ev.FREE_IDX = np.arange(N_IN, N_TOT)
    ev.OUT_IDX = np.arange(N_IN + N_INT, N_TOT)
    fm = np.zeros(N_TOT)
    fm[ev.FREE_IDX] = 1.0
    ev.FREE_MASK = fm
    ev.PAIRS, ev.PI_, ev.PJ_, ev.P_DIM = PAIRS, PI_, PJ_, P_DIM
    ev.ANCHOR = ANCHOR
    ev.BETA = BETA_NUDGE
    ev.make_weights = make_weights_reservoir
    # PHI_IN/PSI_OUT depend only on (VOCAB, N_IN=8, N_OUT=8) — unchanged, reused as-is.


# ============================================================================
# SUBSTRATE CERTIFICATE — the reservoir sits in the marginal window (tau_e >= 5)
# ============================================================================
def tau_e_certificate(seeds=CERT_TAU_SEEDS, verbose=True):
    """Run the finite-T v2 instrument on the vehicle's OWN internal patch
    (L_INT x L_INT torus at K_int, annealed) and read tau_e off the unbiased
    ACF. HARD GATE: every seed's tau_e >= TAU_MARG (else the substrate is not
    certifiably at the edge — abort)."""
    sample_dt = em.SAMPLE_EVERY * em.DT
    rows = []
    for sd in seeds:
        res = em.run_lattice(L_INT, K_INT, seed=sd,
                             n_record=CERT_TAU_NREC, n_anneal=CERT_TAU_ANNEAL)
        Cu = em.phase_two_time_acf_unbiased(res["Z"])
        lm = em.lambda_mem(Cu, sample_dt)
        rows.append({"seed": sd, "tau_e": lm["tau_e_time"], "marginal": lm["marginal"],
                     "censored": lm["censored"], "r_mean": res["r_mean"]})
        if verbose:
            print(f"    seed {sd}: tau_e={lm['tau_e_time']:8.2f} "
                  f"marginal={lm['marginal']} censored={lm['censored']} r={res['r_mean']:.3f}")
    all_marg = all(r["marginal"] for r in rows)
    taus = [r["tau_e"] for r in rows]
    return {"L_int": L_INT, "K_int": K_INT, "tau_marg_criterion": TAU_MARG,
            "rows": rows, "tau_e_min": float(min(taus)), "tau_e_median": float(sorted(taus)[len(taus)//2]),
            "tau_e_max": float(max(taus)), "all_marginal": bool(all_marg),
            "any_censored": bool(any(r["censored"] for r in rows))}, all_marg


# ============================================================================
# FROZEN VERDICT RULE (prereg §8) — both-way, computed only in verdict mode
# ============================================================================
def _branch(accs, accs_ab):
    ratio = accs["ep"] / accs["bptt"] if accs["bptt"] > 1e-9 else 0.0
    gap = accs["bptt"] - accs["ep"]
    gap_ab = accs_ab["bptt"] - accs_ab["ep"]
    if accs["bptt"] < GATE_BPTT_MIN or (accs["ep"] < BOTH_DEGRADE_ACC and accs["bptt"] < BOTH_DEGRADE_ACC):
        b = "C_BOTH_DEGRADE"
    elif ratio >= RATIO_CLOSE and gap <= GAP_CLOSE:
        b = "A_GAP_CLOSES"
    elif ratio <= RATIO_WIDEN or gap >= GAP_WIDEN:
        b = "B_GAP_WIDENS"
    else:
        b = "AMBIGUOUS_gap_essentially_unchanged"
    return b, ratio, gap, gap_ab


def critical_verdict_rule(per_arm):
    accs = {a: float(np.mean([h["ho_evals"][-1]["acc"] for h in per_arm[a]])) for a in per_arm}
    accs_ab = {a: float(np.mean([h["carry_ablation"]["ho_acc_reset_each"] for h in per_arm[a]]))
               for a in per_arm}
    branch, ratio, gap, gap_ab = _branch(accs, accs_ab)

    # carry-ablation corroboration (frozen predicted DIRECTION per branch; REPORTED, not gating)
    ep_carry_delta = accs_ab["ep"] - accs["ep"]        # reset - with-carry
    bptt_carry_delta = accs_ab["bptt"] - accs["bptt"]
    medium_closes_fraction = (DEEP["gap"] - gap) / DEEP["gap"] if DEEP["gap"] > 1e-9 else float("nan")
    delta_ratio_vs_deep = ratio - DEEP["ratio"]
    corr = {
        "ep_carry_delta_reset_minus_carry": ep_carry_delta,
        "bptt_carry_delta_reset_minus_carry": bptt_carry_delta,
        "deep_basin_ep_carry_delta": DEEP["ep_carry_delta"],
        "deep_basin_bptt_carry_delta": DEEP["bptt_carry_delta"],
        "gap_ablated_crit": gap_ab, "gap_ablated_deep": DEEP["gap_ablate"],
        # A: the medium supplies the kernel ⇒ ablation no longer CLOSES the (already small) gap
        "A_corroborated_ablation_does_not_close": bool(gap_ab >= gap - 0.02),
        # A: EP no longer pays the carry penalty it paid on the deep basin
        "A_corroborated_ep_carry_penalty_gone": bool(ep_carry_delta <= DEEP["ep_carry_delta"]),
        # B: BPTT exploits the long memory ⇒ ablation closes the gap MORE than deep-basin
        "B_corroborated_ablation_closes_more": bool(gap_ab <= 0.5 * gap and bptt_carry_delta <= DEEP["bptt_carry_delta"]),
    }

    # leave-one-out robustness (branch-flip trigger; mirrors ep_vehicle §8)
    flips = []
    n = len(per_arm["ep"])
    if n >= 3:
        for drop in range(n):
            sub = {a: [h for i, h in enumerate(per_arm[a]) if i != drop] for a in per_arm}
            a2 = {a: float(np.mean([h["ho_evals"][-1]["acc"] for h in sub[a]])) for a in sub}
            a2_ab = {a: float(np.mean([h["carry_ablation"]["ho_acc_reset_each"] for h in sub[a]])) for a in sub}
            flips.append(_branch(a2, a2_ab)[0])
        if any(f != branch for f in flips):
            branch = branch + " (seed-removal flip: " + ",".join(flips) + ")"

    return {
        "final_ho_acc": accs, "final_ho_acc_carry_reset": accs_ab,
        "ratio_crit_ep_over_bptt": ratio, "gap_crit_bptt_minus_ep": gap,
        "gap_crit_ablated": gap_ab,
        "deep_basin_comparator": DEEP,
        "delta_ratio_vs_deep_basin": delta_ratio_vs_deep,
        "medium_closes_gap_fraction": medium_closes_fraction,
        "carry_ablation_corroboration": corr,
        "leave_one_out_branches": flips,
        "gate_v_pass": bool(accs["bptt"] >= GATE_BPTT_MIN),
        "BRANCH": branch,
    }


# ============================================================================
# config block (for JSON headers)
# ============================================================================
def config_block(seeds, epochs, train_len, ho_len):
    return {"substrate": "critical_2D_XY_reservoir_at_edge",
            "L_int": L_INT, "N_int": N_INT, "N_total": N_TOT, "K_int_beta_edge": K_INT,
            "n_in": N_IN, "n_out": N_OUT, "P_trainable": P_DIM,
            "n_internal_reservoir_bonds": len(INTERNAL_BONDS),
            "w_scale_train": W_SCALE_TRAIN, "anchor": ANCHOR, "beta_nudge": BETA_NUDGE,
            "eta": ev.ETA, "block": BLOCK, "epochs": epochs,
            "train_len": train_len, "ho_len": ho_len, "seeds": seeds,
            "eps_trunc": ev.EPS_TRUNC, "C0": ev.C0_PREFACTOR, "m_cert": ev.M_CERT,
            "code_seed": CODE_SEED, "train_stream_seed": TRAIN_STREAM_SEED,
            "heldout_stream_seed": HELDOUT_STREAM_SEED,
            "tau_marg_criterion": TAU_MARG,
            "verdict_thresholds": {"gate_bptt_min": GATE_BPTT_MIN,
                                   "both_degrade_acc": BOTH_DEGRADE_ACC,
                                   "ratio_close": RATIO_CLOSE, "gap_close": GAP_CLOSE,
                                   "ratio_widen": RATIO_WIDEN, "gap_widen": GAP_WIDEN}}


# ============================================================================
# gate — the prereg must be git-committed BEFORE a verdict launch
# ============================================================================
def prereg_committed():
    root = os.path.abspath(os.path.join(_HERE, "..", ".."))     # foundation/
    path = os.path.join(root, PREREG)
    if not os.path.exists(path):
        return False, f"{PREREG} does not exist"
    try:
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", PREREG],
                                 cwd=root, capture_output=True, text=True)
        if tracked.returncode != 0:
            return False, f"{PREREG} is not git-tracked (commit it BEFORE launch)"
        dirty = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", PREREG],
                               cwd=root, capture_output=True, text=True)
        if dirty.stdout.strip():
            return False, f"{PREREG} has UNCOMMITTED changes (freeze it BEFORE launch)"
    except Exception as e:  # noqa: BLE001
        return False, f"git check failed: {e}"
    return True, "committed"


# ============================================================================
# common per-run body (shared by smoke and verdict)
# ============================================================================
def _run(seeds, epochs, train_len, ho_len, smoke):
    t0_all = time.time()
    patch_ev()
    print("=" * 84)
    print(f"CRITICAL-CARRY VEHICLE [{'smoke' if smoke else 'verdict'}] — internal "
          f"{L_INT}x{L_INT} 2D-XY reservoir @ K_int={K_INT} (edge); N={N_TOT}, "
          f"P={P_DIM}, beta_nudge={BETA_NUDGE}, eta={ev.ETA}")
    print(f"seeds {seeds}, epochs {epochs}, train {train_len}, held-out {ho_len}, block {BLOCK}")
    print("=" * 84)

    results = {"mode": "smoke" if smoke else "verdict",
               "config": config_block(seeds, epochs, train_len, ho_len)}

    # --- A. grammar + codes (reused) ---
    results["grammar"] = ev.grammar_checks()
    results["code_min_pairwise_cost"] = ev.code_margin()
    print(f"grammar OK (chance ladder {results['grammar']['chance_uniform']:.4f}/0.25/0.75); "
          f"code margin {results['code_min_pairwise_cost']:.3f}")

    # --- B. SUBSTRATE CERTIFICATE — reservoir sits in the marginal window (HARD GATE) ---
    print("-" * 84)
    print(f"[SUBSTRATE] tau_e certificate (finite-T v2 instrument on the {L_INT}x{L_INT} "
          f"reservoir @ K_int={K_INT}); criterion tau_e >= {TAU_MARG}:")
    tau_cert, tau_ok = tau_e_certificate(seeds=CERT_TAU_SEEDS)
    print(f"    -> tau_e min={tau_cert['tau_e_min']:.2f} med={tau_cert['tau_e_median']:.2f} "
          f"max={tau_cert['tau_e_max']:.2f}; ALL MARGINAL={tau_ok} "
          f"(any censored={tau_cert['any_censored']})")
    results["substrate_tau_e_certificate"] = tau_cert
    assert tau_ok, ("SUBSTRATE NOT AT THE EDGE: some seed tau_e < %.1f — the reservoir is "
                    "not certifiably in the marginal window; abort (prereg §3.4)" % TAU_MARG)

    # --- C. leak certificate (reused, on the reservoir substrate) ---
    print("-" * 84)
    W_leak = ev.make_weights(np.random.default_rng(42))
    lc1 = ev.leak_check_1(W_leak)
    print(f"LEAK CHECK-1 (eval path): {'PASS' if lc1['passed'] else 'FAIL'}")
    assert lc1["passed"], "CHECK-1 failed — rig dirty, abort"
    lc2 = ev.leak_check_2(W_leak)
    print(f"LEAK CHECK-2 (training path, 3 arms): {'PASS' if lc2['passed'] else 'FAIL'}")
    for a in ("ep", "bptt", "zo"):
        print(f"    {a:5s}: {lc2[a]}")
    assert lc2["passed"], "CHECK-2 failed — rig dirty, abort"
    results["leak_check_1"] = lc1
    results["leak_check_2"] = dict(lc2)

    # --- streams ---
    toks_tr = ev.sample_stream(train_len, np.random.default_rng(TRAIN_STREAM_SEED))
    toks_ho = ev.sample_stream(ho_len, np.random.default_rng(HELDOUT_STREAM_SEED))

    # --- D. per-seed: certify (N* critical slowing), equivalence, three arms ---
    per_seed = {}
    per_arm = {"ep": [], "bptt": [], "zo": []}
    for seed in seeds:
        print("-" * 84)
        W0 = ev.make_weights(np.random.default_rng(seed))
        cert = ev.certify(W0, toks_tr, seed + 77, label=f"crit-seed{seed}")
        print(f"seed {seed}: CERT mu_min={cert['mu_min']:.4f} tau={cert['tau']:.5f} "
              f"N*={cert['n_star']} (escalations {cert['escalations']}), "
              f"trunc mean {cert['cert_trunc_mean']:.4f} (budget {ev.EPS_TRUNC}) "
              f"[critical slowing vs deep-basin N*~491-1521]")
        eq = ev.equivalence_checks(W0, cert)
        print(f"seed {seed}: EQUIV cos(EP,imp)={eq['cos_ep_settled_vs_implicit']:.6f} "
              f"cos(BPTT_N*,imp)={eq['cos_bptt_Nstar_vs_implicit']:.6f} — "
              f"equilibrium theorem HOLDS on the critical substrate")
        seed_res = {"cert_init": {k: v for k, v in cert.items() if k != "_window_data"},
                    "equivalence": eq}

        diag_eps = {0, epochs // 2, epochs - 1}
        for arm in ("ep", "bptt", "zo"):
            hist, _W = ev.train_arm(arm, seed, W0, cert["n_star"], toks_tr, toks_ho,
                                    epochs, BLOCK, diag_epochs=diag_eps,
                                    recert_stream=toks_tr, eval_every=(1 if smoke else 5))
            per_arm[arm].append(hist)
            seed_res[arm] = hist
            ca = hist["carry_ablation"]
            print(f"seed {seed} {arm:5s}: train {hist['train_loss'][0]:.3f}->{hist['train_loss'][-1]:.3f} | "
                  f"ho acc {hist['ho_evals'][0]['acc']:.3f}->{hist['ho_evals'][-1]['acc']:.3f} "
                  f"| carry-reset acc {ca['ho_acc_reset_each']:.3f} "
                  f"| N*_final {hist['n_star_final']} | {hist['wall_seconds']:.1f}s "
                  f"({hist['sec_per_window']*1000:.1f} ms/win)")
        per_seed[str(seed)] = seed_res

    results["per_seed"] = per_seed

    # --- E. verdict / projection ---
    if smoke:
        train_secs = sum(h["wall_seconds"] for a in per_arm for h in per_arm[a])
        s_windows = (train_len - 1) * epochs * len(seeds)
        v_windows = (VERDICT_LEN - 1) * VERDICT_EPOCHS * len(VERDICT_SEEDS)
        # recert raises N* mid-verdict (deep-basin: up to ~1.8-2.6x). Honest headroom factor.
        recert_headroom = 1.6
        proj_h = train_secs / s_windows * v_windows * recert_headroom / 3600.0
        # full-comparator-shape projection (2048/25/3) for reference
        full_windows = (2048 - 1) * 25 * 3
        proj_full_h = train_secs / s_windows * full_windows * recert_headroom / 3600.0
        results["verdict_projection"] = {
            "smoke_train_seconds_all_arms": train_secs,
            "smoke_windows": s_windows, "verdict_windows": v_windows,
            "recert_headroom_factor": recert_headroom,
            "projected_verdict_hours": proj_h,
            "projected_full_comparator_shape_hours": proj_full_h,
            "verdict_shape": {"seeds": VERDICT_SEEDS, "epochs": VERDICT_EPOCHS,
                              "train_len": VERDICT_LEN, "ho_len": VERDICT_LEN}}
        print("-" * 84)
        print(f"SMOKE projection -> frozen verdict shape ({VERDICT_LEN}/{VERDICT_EPOCHS}/"
              f"{len(VERDICT_SEEDS)}): ~{proj_h:.2f} h "
              f"(full-comparator 2048/25/3 would be ~{proj_full_h:.1f} h)")
        ok, why = prereg_committed()
        results["gate_status"] = {"prereg_committed_clean": bool(ok), "detail": why, "prereg": PREREG}
        print(f"[GATE] prereg '{PREREG}' committed-clean = {ok} ({why})")
        print("SMOKE = harness-proof only. NOT interpreted. Verdict GATED on the prereg committed.")
        print("\nLAUNCH (after committing the prereg):")
        print(f"  python3 critical_carry_vehicle.py --mode verdict --confirm-verdict")
    else:
        results["verdict"] = critical_verdict_rule(per_arm)
        print("=" * 84)
        print("FROZEN RULE (prereg §8):", json.dumps(results["verdict"], indent=2, default=float))

    results["runtime_seconds"] = round(time.time() - t0_all, 1)
    out_name = ("critical_carry_smoke.json" if smoke else "critical_carry_results.json")
    with open(os.path.join(_HERE, out_name), "w") as f:
        json.dump(results, f, indent=2, default=float)
    print(f"\nresults written to {os.path.join(_HERE, out_name)} ({results['runtime_seconds']} s)")
    return results


# ============================================================================
# main
# ============================================================================
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", required=True, choices=["smoke", "verdict"])
    ap.add_argument("--confirm-verdict", action="store_true")
    ap.add_argument("--seeds", default=None)
    ap.add_argument("--epochs", type=int, default=None)
    ap.add_argument("--train-len", type=int, default=None)
    ap.add_argument("--ho-len", type=int, default=None)
    args = ap.parse_args()

    smoke = args.mode == "smoke"
    if not smoke:
        if not args.confirm_verdict:
            sys.exit("VERDICT RUN GATED: requires --confirm-verdict AND "
                     f"{PREREG} git-committed BEFORE launch.")
        ok, why = prereg_committed()
        if not ok:
            sys.exit(f"VERDICT RUN GATED: {why}")

    if smoke:
        seeds = [int(s) for s in (args.seeds or ",".join(map(str, SMOKE_SEEDS))).split(",")]
        epochs = args.epochs or SMOKE_EPOCHS
        tl = args.train_len or SMOKE_LEN
        hl = args.ho_len or SMOKE_LEN
    else:
        seeds = [int(s) for s in (args.seeds or ",".join(map(str, VERDICT_SEEDS))).split(",")]
        epochs = args.epochs or VERDICT_EPOCHS
        tl = args.train_len or VERDICT_LEN
        hl = args.ho_len or VERDICT_LEN

    _run(seeds, epochs, tl, hl, smoke)


if __name__ == "__main__":
    main()
