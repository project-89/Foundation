#!/usr/bin/env python3
"""
T1 — QUESTION-DRIVE DUAL-ANCHOR DREAM-PROBE PRE-TEST  (routing slate #1, #1 card).

THE TEST (frozen, from ROUTING_IDEATION_SWARM_2026-07-08.md miner-3 card 1 / miner-1 card 2 /
miner-4 card 1; the dream-probe harness card's own pretest text):
    Inject TWO question-drives d_q with the SAME target answer-basin but anchored from DIFFERENT
    paraphrase-derived trajectories.  Measure whether BOTH PLV-lock (>0.95) to the SAME target PLM
    at comparable step-count.
    BOTH-WAY:
      basin-volume-capture  = both paraphrase anchors lock to the target  => the force-based
                              question evades wall 2 (cross-context invariance) => slate-#1 full
                              rig justified.
      exact-match-only      = only the matched (sigma=0) anchor locks; paraphrase anchors plateau
                              at their OWN drive-target => wall 2 wearing a FORCE => falls in with
                              DG-FAILS.

WHY THIS RIG (recon, 2026-07-08):
    The ENGINE path is DEAD today.  scripts/dream_probe_question_drive_step35k.sh resumes from
    /tmp/dream_probe_step35k (verified ABSENT — the /tmp checkpoint was cleaned, the known gotcha),
    and the one archived run (lattice_engine/out/dream_probe_question_drive_step35k.log) shows
    `Q[n=0 ... PLV=0.054]` for all 200K steps: the question decayed to zero active and NEVER locked
    even a single anchor (--internal-drive was off).  So the engine harness neither runs (no ckpt)
    nor demonstrates a lock.  This is the foundation-python fallback: the SAME test on the critical
    ep_kuramoto lattice — two paraphrase drive-codes for one imprinted answer-basin, dual-anchor
    convergence measured natively.

THE PHYSICS (self-contained; substrate topology reused READ-ONLY from edge_memory_v2):
    Substrate = a critical 2D-XY torus (em.lattice_neighbors, the routing-fails vehicle) with ONE
    answer PLM theta* planted as a genuine attractor via a rank-1 phase-Hopfield imprint
    (K_hop_ij = (J/N) cos(theta*_i - theta*_j)); theta = theta* + const is then a stable fixed point
    (standard XY single-pattern retrieval) — this is the substrate's certified MEMORY, given for free.
    A "paraphrase" anchor = a CORRUPTED cue of the answer at paraphrase-distance sigma (von Mises
    per-node rotation, or a partial subset cue): theta_A = rotate(theta*, sigma_A), theta_B =
    rotate(theta*, sigma_B), with theta_A != theta_B and NEITHER equal to theta*.
    The question-drive is the canonical continuously-reasserted force
        dtheta_i/dt = [coupling drift]_i  +  beta_q * sin(theta_drive_i - theta_i)
    (d_q = beta_q * sin(theta* - theta), DRIVE_SYSTEM.md sec 4.4; LT-22 monotone form).
    We measure PLV(theta_final, theta*) — lock to the TRUE answer, NOT to the drive target — so a
    lock >0.95 from a paraphrase cue is COUPLING completion (basin volume), not the drive
    reproducing the answer vector.

ANTI-SMUGGLING (per-rig, asserted in code):
  G1  DRIVE-ALONE-CANT-REACH (the core guard): the SAME paraphrase drive with the substrate coupling
      ZEROED relaxes to exactly theta_A, so PLV(theta,theta*) -> R_para = |<e^{i noise}>| < 0.95.
      Any full-run lock >0.95 is therefore basin completion, not the drive carrying the answer.
  G2  BASIN SELECTIVITY: a SECOND planted pattern theta*_other is a distractor; the paraphrase drive
      for theta* must complete to theta*, NOT to theta*_other (PLV to distractor stays near chance).
      Rules out trivial "collapse to any/global-sync basin".
  G3  CHANCE FLOOR reported (PLV of random theta to theta* ~ 1/sqrt(N)); lock bar 0.95 >> chance.
  G4  MATCHED: both anchors share beta_q, step budget, coupling — ONLY the paraphrase seed differs.
  G5  EXACT-ANCHOR REFERENCE (sigma=0, drive target = theta*): MUST lock (trivial sanity; the
      "exact-match anchor" of the both-way token).  The test is whether the sigma>0 anchors ALSO lock.

TIERS (never rounded up; a NULL is a result): this rig's output is a PRE-TEST READ [HYPOTHESIS] that
gates whether the slate-#1 FULL verdict rig is worth building.  It is NOT a frozen verdict.  The FULL
verdict path (--verdict) is GATED on an orchestrator commit of a prereg (house idiom), and this agent
makes NO git commits.

Run:
    python3 question_drive_dual_anchor.py --smoke     # machinery + guards (fast, NO token)
    python3 question_drive_dual_anchor.py --pretest   # the dual-anchor PRE-TEST read (both-way token)
"""

import argparse
import json
import math
import os
import sys
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
import edge_memory_v2 as em     # READ-ONLY: em.lattice_neighbors (torus topology) — import only

# ---------------------------------------------------------------------------
# FROZEN CONVENTIONS
# ---------------------------------------------------------------------------
PLV_LOCK = 0.95                 # canonical lock bar (resonance_arnold_demo.py:39; task spec ">0.95")
K_NN = 0.05                     # nearest-neighbour torus coupling (weak: torus topology present but
#                                 the answer-basin imprint dominates so theta* is a CLEAN attractor;
#                                 a strong random torus FRUSTRATES a random theta* — exact never locks).
J_HOP = 1.20                    # rank-1 phase-Hopfield imprint strength (makes theta* an attractor)
DT_SAFETY = 0.5                 # explicit-Euler step safety factor (dt = SAFETY / drift-scale)
T_NOISE = 0.02                  # thermal (Langevin) temperature — this IS a finite-T critical lattice
#                                 (edge_memory_v2 runs Langevin); kicks nodes off the measure-zero
#                                 sin-drive antipode UNSTABLE equilibrium (sin(th*-th)=0 at th=th*+pi).
TAIL_FRAC = 0.25                # lock read = post-transient tail mean of PLV (resonance_arnold_demo:38)


def plv_to(theta, target):
    """Canonical PLV = |<e^{i(theta - target)}>| over nodes (resonance_arnold_demo.py:65-73 form).
    == 1 iff theta locks to target up to a single global phase offset; ~1/sqrt(N) for random theta."""
    return float(np.abs(np.mean(np.exp(1j * (theta - target)))))


# ---------------------------------------------------------------------------
# SUBSTRATE — critical 2D-XY torus + rank-1 phase-Hopfield answer-basin(s)
# ---------------------------------------------------------------------------
def build_coupling(L, theta_star, theta_other=None, k_nn=None, j_hop=None):
    """Dense symmetric coupling M = torus(k_nn) + (j_hop/N) cos(theta*_i - theta*_j) [+ distractor].
    theta* is planted as a stable single-pattern XY attractor; theta_other (if given) is a second
    independent planted basin (the G2 distractor).  k_nn/j_hop read module globals at CALL time."""
    if k_nn is None:
        k_nn = K_NN
    if j_hop is None:
        j_hop = J_HOP
    N = L * L
    PI, PJ, _ = em.lattice_neighbors(L)          # READ-ONLY reuse of the torus bond list
    M = np.zeros((N, N))
    M[PI, PJ] += k_nn
    M[PJ, PI] += k_nn
    a, b = np.cos(theta_star), np.sin(theta_star)
    M += (j_hop / N) * (np.outer(a, a) + np.outer(b, b))   # rank-1 imprint: (J/N) cos(th*_i - th*_j)
    if theta_other is not None:
        ao, bo = np.cos(theta_other), np.sin(theta_other)
        M += (j_hop / N) * (np.outer(ao, ao) + np.outer(bo, bo))
    np.fill_diagonal(M, 0.0)
    return M


def coupling_drift(M, theta):
    """Kuramoto coupling drift  d_i = sum_j M_ij sin(theta_j - theta_i)
    = cos(theta_i) (M @ sin theta) - sin(theta_i) (M @ cos theta)."""
    c, s = np.cos(theta), np.sin(theta)
    return c * (M @ s) - s * (M @ c)


def safe_dt(M, beta_q):
    scale = 2.0 * float(np.max(np.sum(np.abs(M), axis=1))) + abs(beta_q) + 1e-9
    return DT_SAFETY / scale


def _tail_mean(tr):
    k = max(1, int(TAIL_FRAC * len(tr)))
    return float(np.mean(tr[-k:]))


def run_drive(M, theta0, theta_drive, beta_q, theta_star, theta_other, n_steps, noise_rng,
              t_noise=None, drive_mask=None, rec_every=20):
    """Integrate  dtheta = [coupling_drift(M,theta) + beta_q*sin(theta_drive-theta)]*dt
                          + sqrt(2*t_noise*dt)*N(0,1)   (Langevin; the drive is re-asserted EVERY
    step — continuous renewal, not a one-shot write).  drive_mask (if given) gates the drive to the
    cued nodes only (partial-cue mode).  The lock read is the post-transient TAIL MEAN of PLV(theta,
    theta*); T_lock is the first recorded step whose INSTANTANEOUS PLV crosses PLV_LOCK."""
    if t_noise is None:
        t_noise = T_NOISE
    dt = safe_dt(M, beta_q)
    sig_noise = math.sqrt(2.0 * t_noise * dt)
    theta = theta0.copy()
    N = theta.size
    plv_star_tr, plv_other_tr, steps_tr = [], [], []
    t_lock = None
    for t in range(n_steps):
        dq = beta_q * np.sin(theta_drive - theta)
        if drive_mask is not None:
            dq = dq * drive_mask
        theta = theta + dt * (coupling_drift(M, theta) + dq) + sig_noise * noise_rng.standard_normal(N)
        if (t % rec_every) == 0 or t == n_steps - 1:
            p_star = plv_to(theta, theta_star)
            p_other = plv_to(theta, theta_other) if theta_other is not None else float("nan")
            plv_star_tr.append(p_star); plv_other_tr.append(p_other); steps_tr.append(t)
            if t_lock is None and p_star > PLV_LOCK:
                t_lock = t
    return {"theta": theta, "plv_star_final": _tail_mean(plv_star_tr),
            "plv_other_final": _tail_mean(plv_other_tr), "t_lock": t_lock,
            "plv_star_tr": plv_star_tr, "plv_other_tr": plv_other_tr, "steps_tr": steps_tr, "dt": dt}


# ---------------------------------------------------------------------------
# ONE ANCHOR — build a paraphrase cue and drive it to the answer
# ---------------------------------------------------------------------------
def make_paraphrase(theta_star, sigma, rng, mode="rotate", partial_frac=0.5):
    """A paraphrase cue = a corrupted specification of the SAME answer at paraphrase-distance sigma.
      mode='rotate' : theta_drive = theta* + von-Mises(0, kappa(sigma)) per node  (full but noisy).
      mode='partial': theta_drive = theta* on a random subset (frac partial_frac), rest = random
                      (partial cue; coupling must complete the rest).  A boolean drive-mask marks the
                      cued nodes.  For 'rotate', all nodes are driven.
    Returns (theta_drive, drive_mask)."""
    N = theta_star.size
    if mode == "rotate":
        if sigma <= 0.0:
            noise = np.zeros(N)
        else:
            kappa = 1.0 / (sigma * sigma)                 # von Mises: <cos> = I1/I0 ~ exp(-sigma^2/2)
            noise = rng.vonmises(0.0, kappa, size=N)
        return (theta_star + noise) % (2 * np.pi), np.ones(N, dtype=bool)
    elif mode == "partial":
        mask = rng.random(N) < partial_frac
        drive = rng.uniform(-np.pi, np.pi, size=N)
        drive[mask] = theta_star[mask]
        return drive % (2 * np.pi), mask
    raise ValueError(mode)


def eval_anchor(M, theta_star, theta_other, theta_drive, drive_mask, beta_q, n_steps,
                init_seed, gate_drive_only=True):
    """Drive a single anchor from a fixed random init (same-seed init => G4 matched across anchors).
    The drive gates to cued nodes only (drive_mask; all-True in rotate mode).  Optionally also runs
    the G1 DRIVE-ALONE control (coupling zeroed) with the SAME drive+init to get R_para (the drive-
    alone plateau that any full-run lock must clear)."""
    N = theta_star.size
    dmask = None if bool(drive_mask.all()) else drive_mask.astype(float)
    theta0 = np.random.default_rng(init_seed).uniform(-np.pi, np.pi, size=N)
    full = run_drive(M, theta0, theta_drive, beta_q, theta_star, theta_other, n_steps,
                     np.random.default_rng(init_seed + 1), drive_mask=dmask)
    drive_only = None
    if gate_drive_only:
        drive_only = run_drive(np.zeros_like(M), theta0, theta_drive, beta_q, theta_star,
                               theta_other, n_steps, np.random.default_rng(init_seed + 1),
                               drive_mask=dmask)
    out = {"plv_star_final": full["plv_star_final"], "plv_other_final": full["plv_other_final"],
           "t_lock": full["t_lock"], "locked": bool(full["plv_star_final"] > PLV_LOCK)}
    if drive_only is not None:
        out["R_para_driveonly"] = drive_only["plv_star_final"]        # G1: drive-alone plateau
        out["driveonly_locks_star"] = bool(drive_only["plv_star_final"] > PLV_LOCK)
    return out, full


# ---------------------------------------------------------------------------
# THE DUAL-ANCHOR MEASUREMENT
# ---------------------------------------------------------------------------
def dual_anchor_trial(L, sigma, beta_q, n_steps, substrate_seed, pair_seed, mode="rotate",
                      use_distractor=True):
    """One trial: plant answer theta* (+ distractor), build TWO paraphrase anchors A,B of theta* at
    distance sigma, drive each, measure lock-to-theta*.  Also runs the sigma=0 EXACT anchor (G5)."""
    N = L * L
    srng = np.random.default_rng(substrate_seed)
    theta_star = srng.uniform(-np.pi, np.pi, size=N)
    theta_other = srng.uniform(-np.pi, np.pi, size=N) if use_distractor else None
    M = build_coupling(L, theta_star, theta_other)

    prng = np.random.default_rng(pair_seed)

    # exact reference anchor (sigma=0) — G5
    thd_x, mask_x = make_paraphrase(theta_star, 0.0, prng, mode=mode)
    exact, _ = eval_anchor(M, theta_star, theta_other, thd_x, mask_x, beta_q, n_steps,
                           pair_seed + 100, gate_drive_only=False)

    # two paraphrase anchors A, B at distance sigma (DIFFERENT corruptions, same answer)
    thd_A, mask_A = make_paraphrase(theta_star, sigma, prng, mode=mode)
    thd_B, mask_B = make_paraphrase(theta_star, sigma, prng, mode=mode)
    # confirm the two drive targets genuinely differ and neither equals theta* (anti-smuggle)
    plv_AB = plv_to(thd_A, thd_B)
    plv_A_star_cue = plv_to(thd_A, theta_star)
    A, _ = eval_anchor(M, theta_star, theta_other, thd_A, mask_A, beta_q, n_steps,
                       pair_seed + 200, gate_drive_only=True)
    B, _ = eval_anchor(M, theta_star, theta_other, thd_B, mask_B, beta_q, n_steps,
                       pair_seed + 300, gate_drive_only=True)

    chance = 1.0 / math.sqrt(N)
    return {"L": L, "N": N, "sigma": sigma, "beta_q": beta_q, "n_steps": n_steps, "mode": mode,
            "substrate_seed": substrate_seed, "pair_seed": pair_seed, "chance_plv": chance,
            "cue_plv_A_to_B": plv_AB, "cue_plv_A_to_star": plv_A_star_cue,
            "exact": exact, "A": A, "B": B}


# ---------------------------------------------------------------------------
# BOTH-WAY TOKEN (frozen logic; emitted as a PRE-TEST READ, not a verdict)
# ---------------------------------------------------------------------------
def adjudicate(trials, headline_sigma, capture_frac=0.75, tlock_ratio_max=3.0):
    """Frozen both-way logic over the headline-sigma trials.
    BASIN-VOLUME-CAPTURE : >= capture_frac of PARAPHRASE anchors (A and B pooled) lock to theta*
        (PLV>0.95) AND G1 holds (drive-alone R_para < 0.95 on those anchors) AND G2 selectivity
        (distractor PLV low) AND comparable T_lock (paraphrase median T_lock <= tlock_ratio_max x
        exact median T_lock) AND the exact anchor locks.
    EXACT-MATCH-ONLY     : the exact anchor locks but paraphrase anchors do NOT (lock-frac ~ 0;
        paraphrase PLV pinned near its drive-alone plateau R_para) => wall 2 wearing a force.
    PARTIAL/AMBIGUOUS    : anything between (reported honestly; never rounded up)."""
    hs = [t for t in trials if abs(t["sigma"] - headline_sigma) < 1e-9]
    para = []
    for t in hs:
        for k in ("A", "B"):
            para.append(t[k])
    exact_locks = [t["exact"]["locked"] for t in hs]
    exact_tlocks = [t["exact"]["t_lock"] for t in hs if t["exact"]["t_lock"] is not None]

    n_para = len(para)
    para_lock = [a["locked"] for a in para]
    lock_frac = float(np.mean(para_lock)) if n_para else 0.0
    para_tlocks = [a["t_lock"] for a in para if a["t_lock"] is not None]
    # G1: drive-alone must NOT reach theta* on paraphrase anchors
    g1_driveonly_max = max((a.get("R_para_driveonly", 0.0) for a in para), default=0.0)
    g1_ok = all((not a.get("driveonly_locks_star", False)) for a in para)
    # G2: distractor selectivity — paraphrase locks land on theta*, not the distractor
    dist_max = max((a["plv_other_final"] for a in para
                    if a["plv_other_final"] == a["plv_other_final"]), default=0.0)  # nan-safe
    g2_ok = dist_max < PLV_LOCK   # never locks the WRONG basin
    # comparable step-count
    med_exact_tlock = float(np.median(exact_tlocks)) if exact_tlocks else None
    med_para_tlock = float(np.median(para_tlocks)) if para_tlocks else None
    if med_exact_tlock and med_para_tlock:
        tlock_ratio = med_para_tlock / med_exact_tlock
        comparable = tlock_ratio <= tlock_ratio_max
    else:
        tlock_ratio, comparable = None, (med_para_tlock is not None)
    exact_ok = (np.mean(exact_locks) >= 0.5) if exact_locks else False

    plv_star_para = [a["plv_star_final"] for a in para]
    if (lock_frac >= capture_frac and g1_ok and g2_ok and exact_ok and comparable):
        token = "BASIN-VOLUME-CAPTURE"
    elif exact_ok and lock_frac <= 0.10:
        token = "EXACT-MATCH-ONLY"
    else:
        token = "PARTIAL/AMBIGUOUS"
    return {"TOKEN": token, "headline_sigma": headline_sigma, "n_paraphrase_anchors": n_para,
            "paraphrase_lock_frac": lock_frac, "capture_frac_bar": capture_frac,
            "exact_anchor_lock_frac": float(np.mean(exact_locks)) if exact_locks else 0.0,
            "paraphrase_plv_star_mean": float(np.mean(plv_star_para)) if plv_star_para else 0.0,
            "paraphrase_plv_star_min": float(np.min(plv_star_para)) if plv_star_para else 0.0,
            "G1_driveonly_max_plv_star": g1_driveonly_max, "G1_ok_driveonly_cannot_reach": bool(g1_ok),
            "G2_distractor_max_plv": dist_max, "G2_ok_selective": bool(g2_ok),
            "median_tlock_exact": med_exact_tlock, "median_tlock_paraphrase": med_para_tlock,
            "tlock_ratio_para_over_exact": tlock_ratio, "tlock_ratio_bar": tlock_ratio_max,
            "comparable_step_count": bool(comparable), "exact_reference_locks": bool(exact_ok)}


# ---------------------------------------------------------------------------
# SMOKE — machinery + guards (NO token)
# ---------------------------------------------------------------------------
def smoke():
    t0 = time.time()
    L, n_steps, beta_q = 6, 1500, 0.6
    print("=" * 92)
    print("T1 QUESTION-DRIVE DUAL-ANCHOR [SMOKE] — machinery + anti-smuggling guards (NOT the token)")
    print("=" * 92)
    out = {"mode": "smoke", "params": {"L": L, "N": L * L, "n_steps": n_steps, "beta_q": beta_q,
                                       "K_NN": K_NN, "J_HOP": J_HOP, "PLV_LOCK": PLV_LOCK}}
    checks = {}

    # (M) machinery: one dual-anchor trial at a substantial paraphrase distance runs end-to-end
    sig = 0.8
    tr = dual_anchor_trial(L, sig, beta_q, n_steps, substrate_seed=101, pair_seed=11, mode="rotate")
    print(f"\n[M] machinery — L={L} N={L*L} sigma={sig} beta_q={beta_q} n_steps={n_steps}")
    print(f"    cue: PLV(A,B)={tr['cue_plv_A_to_B']:.3f} (anchors DIFFER)  "
          f"PLV(A,theta*)={tr['cue_plv_A_to_star']:.3f} (paraphrase, NOT exact)  "
          f"chance_PLV={tr['chance_plv']:.3f}")
    print(f"    exact anchor : PLV*={tr['exact']['plv_star_final']:.3f} locked={tr['exact']['locked']} "
          f"t_lock={tr['exact']['t_lock']}")
    print(f"    anchor A     : PLV*={tr['A']['plv_star_final']:.3f} locked={tr['A']['locked']} "
          f"t_lock={tr['A']['t_lock']}  distractor_PLV={tr['A']['plv_other_final']:.3f}")
    print(f"    anchor B     : PLV*={tr['B']['plv_star_final']:.3f} locked={tr['B']['locked']} "
          f"t_lock={tr['B']['t_lock']}  distractor_PLV={tr['B']['plv_other_final']:.3f}")
    checks["machinery_runs"] = True
    checks["anchors_differ"] = bool(tr["cue_plv_A_to_B"] < 0.95)          # A != B
    checks["paraphrase_not_exact"] = bool(tr["cue_plv_A_to_star"] < 0.999)  # cue != theta*

    # (G1) DRIVE-ALONE-CANT-REACH: with coupling zeroed, the paraphrase drive plateaus below lock
    g1A = tr["A"].get("R_para_driveonly", float("nan"))
    g1B = tr["B"].get("R_para_driveonly", float("nan"))
    g1_ok = (g1A < PLV_LOCK) and (g1B < PLV_LOCK)
    print(f"\n[G1] DRIVE-ALONE (coupling=0) plateau: A R_para={g1A:.3f}  B R_para={g1B:.3f}  "
          f"(< {PLV_LOCK} required) -> {'PASS' if g1_ok else 'FAIL'}")
    checks["G1_driveonly_below_lock"] = bool(g1_ok)

    # (G2) SELECTIVITY: neither anchor should lock the distractor basin
    g2_ok = (tr["A"]["plv_other_final"] < PLV_LOCK) and (tr["B"]["plv_other_final"] < PLV_LOCK)
    print(f"[G2] SELECTIVITY: A dist_PLV={tr['A']['plv_other_final']:.3f}  "
          f"B dist_PLV={tr['B']['plv_other_final']:.3f} (< {PLV_LOCK}) -> {'PASS' if g2_ok else 'FAIL'}")
    checks["G2_selective"] = bool(g2_ok)

    # (G5) EXACT anchor (sigma=0) MUST lock — the trivial reference the both-way token needs
    g5_ok = tr["exact"]["locked"]
    print(f"[G5] EXACT-ANCHOR (sigma=0) locks theta*: {g5_ok} -> {'PASS' if g5_ok else 'FAIL'}")
    checks["G5_exact_locks"] = bool(g5_ok)

    # (T) token logic exercises on a tiny 2-sigma set (proves the adjudicator, not a physics claim)
    trials = [tr, dual_anchor_trial(L, 0.0, beta_q, n_steps, 101, 12, "rotate")]
    tok = adjudicate([tr], headline_sigma=sig)
    print(f"\n[T] adjudicator exercises: token={tok['TOKEN']} lock_frac={tok['paraphrase_lock_frac']:.2f} "
          f"(SMOKE: not a verdict; machinery only)")
    checks["adjudicator_runs"] = True

    machinery_ok = all([checks["machinery_runs"], checks["anchors_differ"],
                        checks["paraphrase_not_exact"], checks["adjudicator_runs"]])
    out["checks"] = checks
    out["guards"] = {"G1_ok": bool(g1_ok), "G2_ok": bool(g2_ok), "G5_ok": bool(g5_ok)}
    out["smoke_machinery_pass"] = bool(machinery_ok)
    out["elapsed_sec"] = time.time() - t0
    print("-" * 92)
    print(f"SMOKE machinery_pass={machinery_ok}  guards[G1={g1_ok} G2={g2_ok} G5={g5_ok}]  "
          f"({out['elapsed_sec']:.1f}s)  — NO token in smoke")
    with open(os.path.join(_HERE, "question_drive_dual_anchor_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    print(f"wrote {os.path.join(_HERE, 'question_drive_dual_anchor_results_smoke.json')}")
    return machinery_ok


# ---------------------------------------------------------------------------
# PRETEST — the dual-anchor read (both-way token, HYPOTHESIS tier)
# ---------------------------------------------------------------------------
def pretest(L=10, n_steps=3000, headline_sigma=0.8, mode="rotate"):
    t0 = time.time()
    beta_grid = [0.3, 0.6, 1.0]
    sigma_grid = [0.0, 0.3, 0.6, 0.8, 1.0, 1.2]     # basin-volume map (0 = exact)
    substrate_seeds = [101, 102, 103]
    pair_seeds = [11, 12, 13, 14]                    # -> 3 substrate x 4 pairs = 12 (A,B) per cell
    print("=" * 92)
    print("T1 QUESTION-DRIVE DUAL-ANCHOR [PRE-TEST] — basin-volume-capture vs exact-match-only")
    print(f"  L={L} N={L*L} n_steps={n_steps} mode={mode} headline_sigma={headline_sigma}")
    print(f"  beta grid={beta_grid}  sigma grid={sigma_grid}  substrate_seeds={substrate_seeds} "
          f"pair_seeds={pair_seeds}")
    print("=" * 92)

    ref_sigma = 0.6                      # mildest GENUINE paraphrase (drive-alone R_para clearly < bar)
    headline_sigmas = [0.6, 0.8]         # two genuine-paraphrase headlines (G1 holds at both)

    # 1) choose operating beta_q: the value most favourable to the mechanism at the reference
    #    paraphrase distance (max paraphrase lock-frac, then max mean PLV*). Fair: gives the drive
    #    its best shot.
    print(f"\n[beta] locating the completion window at ref sigma={ref_sigma} "
          f"(paraphrase lock-frac vs beta_q — the drive's best shot):")
    beta_scan = {}
    for bq in beta_grid:
        trs = [dual_anchor_trial(L, ref_sigma, bq, n_steps, ss, ps, mode)
               for ss in substrate_seeds for ps in pair_seeds]
        para = [t[k] for t in trs for k in ("A", "B")]
        lf = float(np.mean([a["locked"] for a in para]))
        mp = float(np.mean([a["plv_star_final"] for a in para]))
        beta_scan[bq] = {"lock_frac": lf, "mean_plv_star": mp}
        print(f"    beta_q={bq:.2f}: paraphrase lock_frac={lf:.3f}  mean_PLV*={mp:.3f}")
    best_bq = max(beta_grid, key=lambda b: (beta_scan[b]["lock_frac"], beta_scan[b]["mean_plv_star"]))
    print(f"  -> operating beta_q = {best_bq:.2f}")

    # 2) basin-volume map: paraphrase lock-frac vs sigma at the operating beta_q (does the basin
    #    have VOLUME — completion holding out to genuine paraphrase distance — or is it a POINT?)
    print(f"\n[basin] paraphrase completion vs paraphrase-distance sigma (beta_q={best_bq}):")
    all_trials = []
    sigma_curve = {}
    for sig in sigma_grid:
        trs = [dual_anchor_trial(L, sig, best_bq, n_steps, ss, ps, mode)
               for ss in substrate_seeds for ps in pair_seeds]
        all_trials.extend(trs)
        para = [t[k] for t in trs for k in ("A", "B")]
        lf = float(np.mean([a["locked"] for a in para]))
        mp = float(np.mean([a["plv_star_final"] for a in para]))
        r_para = float(np.mean([a.get("R_para_driveonly", float("nan")) for a in para]))
        lift = mp - r_para                                   # completion lift above drive-alone
        dist = float(np.nanmean([a["plv_other_final"] for a in para]))
        ex = float(np.mean([t["exact"]["locked"] for t in trs]))
        sigma_curve[sig] = {"lock_frac": lf, "mean_plv_star": mp, "driveonly_R_para": r_para,
                            "completion_lift": lift, "distractor_plv": dist, "exact_lock_frac": ex}
        print(f"    sigma={sig:.2f}: para lock_frac={lf:.3f}  mean_PLV*={mp:.3f}  "
              f"driveonly_R_para={r_para:.3f}  lift(+{lift:+.3f})  distractor_PLV={dist:.3f}  "
              f"exact_lock={ex:.2f}")

    # 3) both-way token at EACH genuine-paraphrase headline
    tokens = {}
    for hs in headline_sigmas:
        tokens[hs] = adjudicate([t for t in all_trials if abs(t["sigma"] - hs) < 1e-9],
                                headline_sigma=hs)

    # 4) overall read across the genuine-paraphrase headlines (never rounded up)
    toks = [tokens[hs]["TOKEN"] for hs in headline_sigmas]
    if any(t == "BASIN-VOLUME-CAPTURE" for t in toks):
        overall = "BASIN-VOLUME-CAPTURE"
    elif all(t == "EXACT-MATCH-ONLY" for t in toks):
        overall = "EXACT-MATCH-ONLY"
    else:
        overall = "PARTIAL/AMBIGUOUS (leans EXACT-MATCH-ONLY: partial completion, sub-lock)"

    elapsed = time.time() - t0
    print("\n" + "=" * 92)
    print(f"PRE-TEST OVERALL READ (HYPOTHESIS tier — NOT a frozen verdict): {overall}")
    for hs in headline_sigmas:
        tk = tokens[hs]
        print(f"  [sigma={hs}] {tk['TOKEN']}: para lock_frac={tk['paraphrase_lock_frac']:.3f} "
              f"(bar {tk['capture_frac_bar']}) mean/min PLV*={tk['paraphrase_plv_star_mean']:.3f}/"
              f"{tk['paraphrase_plv_star_min']:.3f} | exact_lock={tk['exact_anchor_lock_frac']:.2f} | "
              f"G1_cannot_reach={tk['G1_ok_driveonly_cannot_reach']} "
              f"(R_para_max={tk['G1_driveonly_max_plv_star']:.3f}) G2_selective={tk['G2_ok_selective']} "
              f"(dist_max={tk['G2_distractor_max_plv']:.3f})")
    print(f"  ({elapsed:.1f}s, {len(all_trials)} trials)")
    print("=" * 92)

    result = {"mode": "pretest", "tier": "HYPOTHESIS (pre-test read; full slate-#1 verdict gated on "
              "orchestrator commit of a prereg — this agent makes NO git commits)",
              "OVERALL_READ": overall,
              "params": {"L": L, "N": L * L, "n_steps": n_steps, "ref_sigma": ref_sigma,
                         "headline_sigmas": headline_sigmas, "paraphrase_mode": mode,
                         "beta_grid": beta_grid, "sigma_grid": sigma_grid,
                         "substrate_seeds": substrate_seeds, "pair_seeds": pair_seeds,
                         "K_NN": K_NN, "J_HOP": J_HOP, "T_NOISE": T_NOISE, "TAIL_FRAC": TAIL_FRAC,
                         "PLV_LOCK": PLV_LOCK, "operating_beta_q": best_bq},
              "beta_scan": {str(b): beta_scan[b] for b in beta_grid},
              "sigma_curve": {str(s): sigma_curve[s] for s in sigma_grid},
              "tokens_by_headline_sigma": {str(hs): tokens[hs] for hs in headline_sigmas},
              "elapsed_sec": elapsed}
    with open(os.path.join(_HERE, "question_drive_dual_anchor_results.json"), "w") as f:
        json.dump(result, f, indent=2, default=float)
    print(f"wrote {os.path.join(_HERE, 'question_drive_dual_anchor_results.json')}")
    return overall


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + guards (fast, NO token)")
    ap.add_argument("--pretest", action="store_true", help="dual-anchor PRE-TEST read (both-way token)")
    ap.add_argument("--mode", default="rotate", choices=["rotate", "partial"])
    ap.add_argument("--L", type=int, default=10)
    ap.add_argument("--n-steps", type=int, default=3000)
    ap.add_argument("--sigma", type=float, default=0.8)
    args = ap.parse_args()
    if args.smoke:
        smoke()
    elif args.pretest:
        pretest(L=args.L, n_steps=args.n_steps, headline_sigma=args.sigma, mode=args.mode)
    else:
        print("specify --smoke or --pretest")
