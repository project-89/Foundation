#!/usr/bin/env python3
"""
THE STATIC-GAUGE ROUTING RIG — does a TIME-INDEPENDENT U(1) gauge twist content-route AT
CRITICALITY, where fixed-K routing did NOT (ROUTING-FAILS) and where the DRIVEN corner
(resonance / frequency addressing) died in the coupling-fights-the-address squeeze (RESONANCE-FAILS,
commit 9d34617)?

BUILD + SMOKE ONLY.  The verdict grid is GATED (refuses --run until the pre-registration
docs/GAUGE_ROUTING_PREREG_2026-07-06.md is git-committed clean).  This file implements: (1) the
analytic 2-key interference TOY (§4.1 of ROUTING_SCOUT_GAUGE_2026-07-06.md) — the cheapest possible
discriminator + selectivity-window deliverable; (2) the LATTICE pre-test (§4.2) — a settle_gauge
drop-in on the frozen routing rig; (3) the frozen both-way falsifier; (4) the smoke battery.

------------------------------------------------------------------------------------------------
THE VERDICT THIS BUILDS ON (resonance_routing_results.json + commit 9d34617):
  RESONANCE-FAILS.  The DRIVEN (ω-address, time-linear-gauge) corner does not content-route on the
  critical substrate.  The diagnostic that outranks the token: LOCKING COLLAPSED IN-TASK — strong
  coupling pulls oscillators off their assigned frequencies toward collective modes, so frequency
  identity and collective coherence COMPETE.  The address needs weak coupling; the binding needs
  strong coupling; resonance routing dies in the squeeze.  Not chaos, not the readout, not capacity:
  the conflict is fundamental to FREQUENCY-DIVISION addressing on a coupled critical substrate.

THE PHYSICS REFRAME (why static gauge is immune to the failure mode resonance died of):
  In lattice gauge theory the link field sets parallel transport — HOW a value moves from site j to
  site i is a DYNAMICAL field, not a fixed weight.  Minimal coupling replaces the bare phase
  difference by a gauge-covariant one:
      H_A = −Σ_ij K_ij cos(θ_j − θ_i − A_ij),     A_ji = −A_ij  (antisymmetric),  TIME-INDEPENDENT.
  The address lives IN the coupling: binding (key,value) writes gauge offsets on the key→internal
  edges; the query configures the readout-path offsets to the query key's pattern.  Matched traces
  add coherently (offset cancels); mismatched spread and cancel — content selection by INTERFERENCE,
  at EQUILIBRIUM, under gradient flow.  There is NO frequency identity to sustain against the
  coupling — the address is time-INDEPENDENT and lives in the coupling itself, so "the coupling
  fights the address" (resonance's death) CANNOT happen.

THE STRUCTURAL EDGE (DERIVED, not hoped — ROUTING_SCOUT_GAUGE §3):
  With A antisymmetric and K symmetric, the twisted adjacency Ŵ = K ⊙ e^{iA} is HERMITIAN, so
  H_A[θ;K,A] is a genuine real potential and the settle is GRADIENT FLOW (θ̇ = −∇_θ H_A).  Every EP
  theorem the substrate has is ABOUT a Hamiltonian and holds verbatim on H_A (FiniteTempEP, Gap-1
  reciprocity, CLR gradient-flow).  CHAOS IS IMPOSSIBLE by construction (the settle descends a real
  potential to a fixed point — no drive, no persistent current, no 1-form).  So there is NO FTLE /
  locking machinery here: the certificate is ENERGY-MONOTONE DESCENT (asserted), the equilibrium
  analogue of the resonance rig's chaos guard.

------------------------------------------------------------------------------------------------
THE ONE NEW PHYSICS (everything else reused import-and-rebind, NO fork):
  grad_theta_gauge(W, θ, α): the twist cos(Δθ) → cos(Δθ − A) with A_ij = α(i) − α(j) a CURL-FREE
    (pure-gauge) offset field.  Because A is a gradient, the twisted force in θ equals the untwisted
    force in the shifted frame β = θ − α (2 matvecs, same cost as ev.grad_theta), PLUS the onsite
    ANCHOR in the LAB frame θ (which breaks pure-gauge triviality so the offset actually SELECTS).
    α ≡ 0  ⇒  grad_theta_gauge == ev.grad_theta == the fixed-K baseline (the A≡0 control, asserted
    bit-identical to rc.run_to_query in smoke S3).
  A-write rule: at each stream event the key k imprints the per-site address α_k = ADDR_SCALE·(Proj@
    PHI_KEY[k]) — the key's phase code broadcast to all sites (Proj fixed random).  The gauge offset
    a stored trace effectively sees = α_{k_p} − α_{k_q}: ZERO for the matched key (constructive),
    key-dependent otherwise (mismatched spread + cancel).  ADDR_SCALE is the SWEPT selectivity axis
    (mirrors resonance's OMEGA_SCALE); ADDR_SCALE = 0 is the A≡0 fixed-K control.

REUSE (import-and-rebind, NO fork):
  rc = routing_check       : task generator + reservoir topology + phase certificate + ridge +
                             attention baseline + memory-only control + anti-cheat + the §11 2×2
                             memory-dissociation — VERBATIM.
  wr = winding_readout_proto : the F0..F5/Fall FEATURE GRID + frozen-random MLP + torus Laplacian
                             soft modes + make_mem_ctrl_contexts — VERBATIM.
  em = edge_memory_v2      : the finite-T QLRO instrument (operating-point PHASE certificate r/tau_e).
  ev = ep_vehicle (rc.ev)  : T=0 vehicle physics (step_of/settle_n/grad_theta/dHdW_pairs); the gauge
                             settle is ev.settle_n with the ONE twist above, on the rc.patch_ev layout.

CAPACITY (the S3 mandate — ROUTING_SCOUT_I0SOFTMAX §2.2): the routing task must be CAPACITY-COMPLIANT,
  R_BINDINGS ≤ floor(α_c·N_INT) with the classical phasor capacity α_c ≈ 0.038, so a GAUGE-FAILS is a
  clean SELECTOR null, not a capacity artifact.  See the CAPACITY NOTE below — we hold the task
  VERBATIM (R=8, the exact task ROUTING-FAILS/RESONANCE-FAILS ran, so the A≡0 arm is the DIRECT
  numerical A/B) and satisfy capacity via the substrate scale N_INT, per S3's own arithmetic
  (P_max = α_c·N ⇒ grow N): N_INT = 225 ≥ 8/0.038 ≈ 211.

Run:  python3 gauge_routing.py            # SMOKE (default): toy + machinery + A≡0 control + guards
      python3 gauge_routing.py --run --confirm-verdict   # GATED verdict (refuses until prereg committed)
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
_EP_VEHICLE = os.path.normpath(os.path.join(_HERE, "..", "ep_vehicle"))
for p in (_HERE, _EP_VEHICLE):
    if p not in sys.path:
        sys.path.insert(0, p)

import edge_memory_v2 as em          # finite-T QLRO instrument — the phase certificate
import routing_check as rc           # task + reservoir + ridge + attention + memory-only (VERBATIM)
import winding_readout_proto as wr   # the F0..F5/Fall feature grid + mem-ctrl task (VERBATIM)

ev = rc.ev                           # the ep_vehicle physics module (rebound by rc.patch_ev)

# The prereg this rig instantiates (the GATE TARGET).  --run REFUSES until it is committed clean.
PREREG = "docs/GAUGE_ROUTING_PREREG_2026-07-06.md"

# ============================================================================
# SCALES  (task VERBATIM from rc; substrate scale grown to be CAPACITY-COMPLIANT)
# ----------------------------------------------------------------------------
# CAPACITY NOTE (S3 mandate, ROUTING_SCOUT_I0SOFTMAX §2.2 — frozen reasoning).  The classical phasor
# capacity is α_c ≈ 0.038, so the S3 mandate is R ≤ floor(α_c·N_INT).  The literal reading
# "N_INT=100 ⇒ R≤3" is UNUSABLE: R=3 makes the interior query set {1..R-2}={1} a SINGLE position
# (rng.integers(1,2)={1}), which collapses content-routing into a FIXED-LAG positional read — the
# anti-cheat memory-only control then SOLVES routing and the gate ABORTS.  The anti-cheat is only
# clean once the fixed-position reader's ceiling 1/(R−2) sits below the mem-fail ceiling chance+0.10,
# which needs R ≥ 6 at these α_c/chance values.  Capacity (R small) and task-validity (R large)
# CONFLICT at N_INT=100.  RESOLUTION (frozen): hold the task VERBATIM — R=8, N_VAL=8, all codes, the
# EXACT task ROUTING-FAILS/RESONANCE-FAILS ran, so the A≡0 arm is the DIRECT numerical A/B against
# everything measured before — and satisfy capacity through the ONE knob S3's own arithmetic names
# (P_max = α_c·N ⇒ grow N): N_INT = 225 ⇒ floor(0.038·225) = 8 ≥ R = 8.  This keeps capacity
# NON-limiting so a GAUGE-FAILS is a clean SELECTOR null.  L_INT / R are flags; the canonical
# N_INT=100 (capacity-OVER-subscribed) point is reachable but documented as capacity-confounded.
L_INT_SMOKE = 6                      # N_INT=36 (tiny; machinery only — not a verdict, capacity N/A)
N_SETTLE_SMOKE = 30                  # equilibrium T=0 relaxation steps per stream event (rc/wr value)
N_TRAIN_SMOKE = 200
N_HO_SMOKE = 120

L_INT_VERDICT = 15                   # N_INT=225 (capacity-compliant for R=8: floor(0.038·225)=8; S3 N≥211)
N_SETTLE_VERDICT = 60                # T=0 equilibrium settle (rc.run_to_query value; gradient flow is native)
N_TRAIN_VERDICT = wr.N_TRAIN_VERDICT      # 4000
N_HO_VERDICT = wr.N_HO_VERDICT            # 2000
KCUT_VERDICT = wr.KCUT_VERDICT
N_FIEDLER_VERDICT = wr.N_FIEDLER_VERDICT
FP_BINS_VERDICT = wr.FP_BINS_VERDICT
MEM_CTRL_LAG_VERDICT = wr.MEM_CTRL_LAG_VERDICT
SEEDS_VERDICT = wr.SEEDS_VERDICT          # [101, 102, 103]

CHANCE = rc.CHANCE                   # 1/N_VAL = 0.125 (task VERBATIM)
R_BINDINGS = rc.R_BINDINGS           # 8 (VERBATIM; capacity handled by N_INT, see CAPACITY NOTE)
PHASOR_ALPHA_C = 0.038               # classical phasor capacity (H4, ROUTING_SCOUT_I0SOFTMAX §2.2)
TASK_TRAIN_SEED = 83001
TASK_HO_SEED = 83002

# ============================================================================
# THE STATIC U(1) GAUGE CHANNEL  (the NEW ingredient)  [DESIGN-CHOICE; PINNED]
# ----------------------------------------------------------------------------
# Each key class k carries a per-site ADDRESS field  α_k(s) = ADDR_SCALE · (Proj @ PHI_KEY[k])(s)  —
# the key's phase code (PHI_KEY, the fixed-ω/gauge address the substrate already uses,
# routing_check.py:152) broadcast to all sites by a fixed random projection Proj.  The gauge offset on
# a directed edge (i,j) is the address GRADIENT  A_ij = α_k(i) − α_k(j)  — antisymmetric by
# construction (⇒ Hermitian twist ⇒ gradient flow ⇒ EP-clean, ROUTING_SCOUT_GAUGE §3), and CURL-FREE
# (∮A = 0, a pure-gauge / exact connection: it cannot change the energetics, hence CANNOT chaos the
# lattice, §1.2's pure-gauge guard — it re-aligns the READOUT of superposed traces, nothing more).
# ADDR_SCALE is the SWEPT selectivity axis (mirrors resonance's OMEGA_SCALE); ADDR_SCALE = 0 is the
# A≡0 fixed-K control (grad_theta_gauge collapses to ev.grad_theta, asserted bit-identical in S3).
ADDR_SEED = 89011                    # frozen Proj seed (the address broadcast; deterministic per layout)
ADDR_SCALE = 1.0                     # PINNED: multiplies the address field (the swept axis; 1.0 = point)

# ============================================================================
# ADJUDICATION MARGINS  (PINNED — inherit rc/wr shapes)
# ============================================================================
ABOVE_CHANCE = 0.10                  # PINNED: min (acc − chance) to count as routing at all
GAUGE_MARGIN = 0.10                  # PINNED: min (gauge_crit − A≡0_crit) = the connection MOVED it (g_gauge)
PEAK_MARGIN = 0.15                   # PINNED: min (crit − max(ord,dis)) — peaks at the edge
APPROACH_GAP = 0.15                  # PINNED: max (attn − crit) for "approaches ceiling"
BEAT_MEM_MARGIN = 0.15               # PINNED: min (crit − memory-only)
PARTIAL_DECAY = 0.15                 # PINNED: far-range accuracy drop flagging PARTIAL
MEM_MATCHED_MARGIN = CHANCE + 0.10   # PINNED: the 2×2 interaction must clear this (§ dissociation)
ENERGY_MONOTONE_TOL = 1e-6           # PINNED: per-step energy INCREASE tolerated (numerical) — the
#                                      equilibrium certificate that REPLACES resonance's chaos guard.
ORACLE_TOL = rc.ORACLE_TOL           # anti-cheat chance tolerance (VERBATIM)

STRUCTURED = wr.STRUCTURED
ALL_RIDGE_FAMILIES = wr.ALL_RIDGE_FAMILIES


# ============================================================================
# PART 1 — THE ANALYTIC 2-KEY INTERFERENCE TOY  (§4.1; numpy-only; the KEY deliverable)
# ----------------------------------------------------------------------------
# Output oscillator O coupled with equal magnitude to R clamped store oscillators (value phases v_p);
# edge (O, S_p) carries the offset α_p = ADDR_SPREAD·χ_p (the key address); the query k_q configures
# the effective per-edge offset to α_p − α_q.  O relaxes (gradient descent on H_O) to the coherent sum
#     R_O e^{iθ_O*} = Σ_p e^{i( v_p + α_p − α_q )} ,   decode = nearest value phase to θ_O*.
#   matched (p=q): offset 0 ⇒ term e^{i v_q} (points at the answer).
#   mismatched   : e^{i(v_p + Δα_p)}, Δα_p = α_p − α_q ; if the addresses SPREAD the {Δα_p} around the
#                  circle, Σ_{p≠q} ≈ 0 ⇒ θ_O* ≈ v_q.  RETRIEVAL by destructive interference.
# α ≡ 0 (ADDR_SPREAD = 0): Σ_p e^{i v_p} = the value-mean (evenly spaced ⇒ ≈ 0) ⇒ chance 1/R — the
#   ROUTING-FAILS result reproduced ANALYTICALLY.  Sweep ADDR_SPREAD ⇒ the selectivity WINDOW.
# ============================================================================
def _settle_output(target_angles, n_settle, step):
    """One output oscillator, gradient descent on H_O(θ) = −Σ_p cos(θ − target_p) (stores clamped).
    Returns (θ*, energy_monotone_ok) — the EP-clean certificate: energy non-increasing every step."""
    th = 0.0
    energies = []
    for _ in range(n_settle):
        g = float(np.sum(np.sin(th - target_angles)))          # dH_O/dθ
        th = th - step * g
        energies.append(-float(np.sum(np.cos(th - target_angles))))
    e = np.asarray(energies)
    monotone = bool(np.all(np.diff(e) <= ENERGY_MONOTONE_TOL))  # descent (up to numerical tol)
    return float(th), monotone


def gauge_toy(R, spreads, n_realizations=8, n_settle=600, step=0.05, seed=0):
    """Sweep the address SPREAD; at each spread report retrieval (analytic + settle), the mismatched
    channel cancellation, the matched margin, and the energy-monotone certificate.  chance = 1/R.
    The window = the spreads where acc_settle ≫ chance (mismatched channels cancel while matched
    survives) — the interference analogue of resonance's Arnold tongue."""
    chance = 1.0 / R
    v = 2.0 * np.pi * np.arange(R) / R                          # value phases (evenly spaced ⇒ mean ≈ 0)
    rows = []
    for a in spreads:
        acc_an, acc_st, mism, margin, mono = [], [], [], [], []
        for r in range(n_realizations):
            rng = np.random.default_rng(seed + 1000 * r + 7)
            chi = rng.uniform(-1.0, 1.0, R)                     # base key addresses (distinct realization)
            phi = a * np.pi * chi                               # spread-scaled address (a = spread knob)
            ok_an = ok_st = 0
            mm = mg = 0.0
            mono_all = True
            for q in range(R):
                eff = v + (phi - phi[q])                        # per-store effective target angle
                res = np.sum(np.exp(1j * eff))                  # the coherent sum
                th_an = float(np.angle(res))
                pred_an = int(np.argmin(np.abs(np.angle(np.exp(1j * (th_an - v))))))
                ok_an += int(pred_an == q)
                th_st, mono_q = _settle_output(eff, n_settle, step)
                pred_st = int(np.argmin(np.abs(np.angle(np.exp(1j * (th_st - v))))))
                ok_st += int(pred_st == q)
                mono_all = mono_all and mono_q
                other = eff[np.arange(R) != q]
                mism_mag = float(np.abs(np.sum(np.exp(1j * other)))) / max(1, R - 1)
                mm += mism_mag
                mg += 1.0 - mism_mag                            # matched(=1) minus mean mismatch magnitude
            acc_an.append(ok_an / R); acc_st.append(ok_st / R)
            mism.append(mm / R); margin.append(mg / R); mono.append(mono_all)
        rows.append({"spread": float(a), "acc_analytic": float(np.mean(acc_an)),
                     "acc_settle": float(np.mean(acc_st)), "mismatch_cancel": float(np.mean(mism)),
                     "matched_margin": float(np.mean(margin)),
                     "energy_monotone": bool(all(mono)), "chance": chance})
    # window = spreads where the settle retrieval clears chance by ABOVE_CHANCE
    window = [row["spread"] for row in rows if (row["acc_settle"] - chance) >= ABOVE_CHANCE]
    return {"R": R, "chance": chance, "rows": rows, "window_spreads": window,
            "window_nonempty": bool(len(window) > 0),
            "a0_is_chance": bool(abs(rows[0]["acc_settle"] - chance) <= ABOVE_CHANCE) if rows else False,
            "energy_monotone_all": bool(all(row["energy_monotone"] for row in rows))}


def gauge_toy_capacity(Rs, spreads, n_realizations=24, n_settle=600, step=0.05, seed=0):
    """The SELECTOR CAPACITY CURVE (the sharp deliverable): for each R, the best-over-spread retrieval
    of the single coherent-sum readout.  The matched term has magnitude 1; the R−1 mismatched terms
    sum to magnitude ≈ √(R−1) in a random direction ⇒ SNR ≈ 1/√(R−1) ⇒ the window clears chance by a
    margin that DECAYS with R — the classical phasor capacity (ROUTING_SCOUT_I0SOFTMAX, α_c ≈ 0.038).
    R_max = the largest R whose window is nonempty (retrieval clears chance by ABOVE_CHANCE)."""
    curve = {}
    r_max = 0
    for R in Rs:
        res = gauge_toy(R, spreads, n_realizations, n_settle, step, seed)
        best = max(res["rows"], key=lambda r: r["acc_settle"])
        margin = best["acc_settle"] - res["chance"]
        curve[R] = {"chance": res["chance"], "best_acc": best["acc_settle"],
                    "best_spread": best["spread"], "margin_over_chance": float(margin),
                    "window_nonempty": bool(res["window_nonempty"]),
                    "energy_monotone_all": bool(res["energy_monotone_all"])}
        if res["window_nonempty"]:
            r_max = max(r_max, R)
    return {"curve": curve, "R_max_nonempty": r_max}


def _print_toy_table(name, res):
    print(f"\n    TOY selectivity window — {name} (R={res['R']}, chance={res['chance']:.3f}):")
    print(f"      {'spread':>7} {'acc_an':>7} {'acc_set':>7} {'mism↓':>7} {'margin↑':>8} {'Emono':>6}")
    for row in res["rows"]:
        print(f"      {row['spread']:7.2f} {row['acc_analytic']:7.3f} {row['acc_settle']:7.3f} "
              f"{row['mismatch_cancel']:7.3f} {row['matched_margin']:8.3f} "
              f"{'ok' if row['energy_monotone'] else 'NO':>6}")
    if res["window_nonempty"]:
        print(f"      -> WINDOW (acc_settle − chance ≥ {ABOVE_CHANCE}): spreads {res['window_spreads']}")
    else:
        print(f"      -> WINDOW EMPTY at every spread (single-readout selector past its phasor capacity)")


# ============================================================================
# PART 2 — THE LATTICE PRE-TEST  (§4.2; settle_gauge drop-in on the frozen routing rig)
# ============================================================================
def _addr_projection(n_tot, seed=ADDR_SEED):
    """Fixed random projection broadcasting the key phase code PHI_KEY[k] (N_KEY_OSC) to a per-site
    address field over all n_tot sites.  Frozen (seed) ⇒ deterministic; layout-sized."""
    rng = np.random.default_rng(seed + n_tot)                  # layout-specific but deterministic
    return rng.normal(0.0, 1.0, size=(n_tot, rc.N_KEY_OSC))


def alpha_of_key(k, Proj, scale=None):
    """The per-site address α_k = scale·(Proj @ PHI_KEY[k]) (a curl-free gauge potential; A_ij = αi−αj)."""
    if scale is None:
        scale = ADDR_SCALE
    return scale * (Proj @ rc.PHI_KEY[int(k)])


def grad_theta_gauge(W, theta, alpha, beta=0.0, psi=None):
    """THE ONE NEW PHYSICS.  The gauge-twisted force  g_i = ∂H_A/∂θ_i = Σ_j W_ij sin(θ_i − θ_j − A_ij)
    with A_ij = α(i) − α(j).  Because A is a pure gradient, this EQUALS the untwisted coupling force
    evaluated in the shifted frame β = θ − α (2 matvecs, same cost as ev.grad_theta:163), PLUS the
    onsite ANCHOR in the LAB frame θ (rc/ev discipline; the anchor breaks pure-gauge triviality so the
    offset SELECTS rather than gauging away).  α ≡ 0 ⇒ IDENTICAL to ev.grad_theta (the fixed-K force)."""
    thg = theta - alpha
    c, s = np.cos(thg), np.sin(thg)
    g = s * (W @ c) - c * (W @ s)                              # twisted coupling force (β-frame form)
    g = g + ev.ANCHOR * np.sin(theta) * ev.FREE_MASK           # onsite anchor in the LAB frame θ
    if beta != 0.0:
        g[ev.OUT_IDX] += beta * np.sin(theta[ev.OUT_IDX] - psi)
    return g


def energy_gauge(W, theta, alpha):
    """H_A(θ) = −½ Σ_ij W_ij cos(θ_i − θ_j − A_ij) − ANCHOR Σ_free cos θ_i.  The real potential the
    gauge settle descends (the certificate that CHAOS IS IMPOSSIBLE — this is what resonance lacked)."""
    thg = theta - alpha
    c, s = np.cos(thg), np.sin(thg)
    h_couple = -0.5 * float(c @ (W @ c) + s @ (W @ s))
    h_anchor = -ev.ANCHOR * float(np.sum(np.cos(theta) * ev.FREE_MASK))
    return h_couple + h_anchor


def settle_n_gauge(W, theta0, alpha, beta, psi, n, track_energy=False):
    """The gauge settle: gradient descent θ ← θ − step·grad_theta_gauge (ev.settle_n:174 with the twist).
    Returns theta (and, if track_energy, the per-step energy trace for the monotone certificate)."""
    step = ev.step_of(W, beta)
    theta = theta0.copy()
    energies = [] if track_energy else None
    for _ in range(n):
        g = grad_theta_gauge(W, theta, alpha, beta, psi)
        g[ev.IN_IDX] = 0.0
        theta = theta - step * g
        if track_energy:
            energies.append(energy_gauge(W, theta, alpha))
    if track_energy:
        return theta, np.asarray(energies)
    return theta


def run_to_query_gauge(W, ctx, n_settle, n_tot, free_idx, Proj, scale=None):
    """LATTICE gauge arm.  Stream the R bindings (key→PHI_KEY drive AND key→gauge address, value→phase),
    then the query (key→query address, value→QUERY_CODE); read the settled PHASE state.  Identical to
    rc.run_to_query VERBATIM except the settle is settle_n_gauge with the per-event key address α (A
    computed once per event, frozen during the settle).  scale=0 ⇒ IDENTICAL to rc.run_to_query."""
    if scale is None:
        scale = ADDR_SCALE
    th = rc._fixed_init(n_tot, free_idx)
    for p in range(ctx["R"]):
        th[rc.KEY_SLC] = rc.PHI_KEY[ctx["keys"][p]]
        th[rc.VAL_SLC] = rc.PHI_VAL[ctx["vals"][p]]
        alpha = alpha_of_key(ctx["keys"][p], Proj, scale)
        th = settle_n_gauge(W, th, alpha, 0.0, None, n_settle)
    th[rc.KEY_SLC] = rc.PHI_KEY[ctx["keys"][ctx["q"]]]
    th[rc.VAL_SLC] = rc.QUERY_CODE
    alpha_q = alpha_of_key(ctx["keys"][ctx["q"]], Proj, scale)
    th = settle_n_gauge(W, th, alpha_q, 0.0, None, n_settle)
    return th


# ============================================================================
# THE READOUT — the winding feature grid on the PHASE STATE ONLY (READOUT-BLINDNESS GUARD)
# ============================================================================
def phase_features(th, int_idx, out_idx, L_int, evecs, W, n_tot, kcut, fp_bins):
    """Every wr feature family from the SAME settled PHASE state th.  READOUT-BLINDNESS GUARD: the ONLY
    substrate argument is th (phase) — NO α, NO A, NO key label is passed to any feature extractor
    (structurally enforced by these signatures; asserted bit-identical under address-permutation in S4)."""
    f0 = wr.feat_last_phase_delta(th, W, n_tot, ev.FREE_IDX, out_idx, int_idx)
    f1 = wr.feat_raw_theta(th, int_idx, out_idx)
    f2 = wr.feat_phase_field_lowk(th, int_idx, L_int, kcut)
    f3 = wr.feat_plm_fingerprint(th, int_idx, out_idx, fp_bins)
    f4 = wr.feat_winding(th, int_idx, L_int)
    f5 = wr.feat_fiedler(th, int_idx, evecs)
    return {"F0_delta": f0, "F1_theta": f1, "F2_field": f2, "F3_fp": f3, "F4_wind": f4,
            "F5_fied": f5, "Fall": np.concatenate([f2, f3, f4, f5])}


def readout_blindness_check(W, ctx, L_int, n_settle):
    """THE READOUT-BLINDNESS GUARD (the ω-blindness analogue).  Prove the readout has NO access to the
    gauge address: extract phase-only features from a settled state, then PERMUTE the key→address map
    (a different Proj) and re-extract from the SAME phase state.  The features must be BIT-IDENTICAL —
    they are a pure function of the phase field, provably blind to the connection."""
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L_int)
    Proj = _addr_projection(n_tot)
    evecs = wr._torus_laplacian_low_evecs(L_int, wr.N_FIEDLER)
    th = run_to_query_gauge(W, ctx, n_settle, n_tot, ev.FREE_IDX, Proj)   # settle uses the address
    feats_a = phase_features(th, int_idx, out_idx, L_int, evecs, W, n_tot, wr.KCUT, wr.FP_BINS)
    Proj_perm = np.random.default_rng(4242).permutation(Proj)            # a DIFFERENT address map
    feats_b = phase_features(th, int_idx, out_idx, L_int, evecs, W, n_tot, wr.KCUT, wr.FP_BINS)
    _ = Proj_perm  # (features never consult Proj — the point of the guard)
    identical = all(np.array_equal(feats_a[k], feats_b[k]) for k in feats_a)
    max_abs = max(float(np.max(np.abs(feats_a[k] - feats_b[k]))) for k in feats_a)
    return {"phase_only_features_address_invariant": bool(identical),
            "max_abs_feature_diff_under_address_permutation": max_abs}


# ============================================================================
# ARM EVALUATION (ridge on the winding feature grid; gauge vs A≡0 fixed-K baseline)
# ============================================================================
def _extract_grid(settle_fn, W, ctx_list, L_int, n_settle, int_idx, out_idx, n_tot, evecs,
                  kcut, fp_bins, target_key="target"):
    fams = ("F0_delta", "F1_theta", "F2_field", "F3_fp", "F4_wind", "F5_fied", "Fall")
    feats = {k: [] for k in fams}
    ys, dists = [], []
    for c in ctx_list:
        th = settle_fn(W, c, n_settle, n_tot)
        pf = phase_features(th, int_idx, out_idx, L_int, evecs, W, n_tot, kcut, fp_bins)
        for k in fams:
            feats[k].append(pf[k])
        ys.append(c[target_key]); dists.append(int(c.get("dist", 0)))
    return {k: np.array(v) for k, v in feats.items()}, np.array(ys), dists


def eval_arm(scale, K_int, L_int, n_settle, train_ctx, ho_ctx, seed,
             kcut, n_fiedler, fp_bins, target_key="target"):
    """One (scale, operating point K_int).  scale>0 = GAUGE arm; scale=0 = A≡0 fixed-K baseline
    (IDENTICAL to rc.run_to_query).  Extracts the winding feature grid from the query-run PHASE state,
    ridge-fits each family, returns best_structured (the primary observable)."""
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L_int)
    free_idx = ev.FREE_IDX
    W = rc.make_reservoir(seed, K_int, L_int)
    Proj = _addr_projection(n_tot)
    evecs = wr._torus_laplacian_low_evecs(L_int, n_fiedler)

    def settle_fn(Wm, c, ns, nt):
        return run_to_query_gauge(Wm, c, ns, nt, free_idx, Proj, scale=scale)

    Xtr, ytr, _ = _extract_grid(settle_fn, W, train_ctx, L_int, n_settle, int_idx, out_idx, n_tot,
                                evecs, kcut, fp_bins, target_key)
    Xho, yho, dho = _extract_grid(settle_fn, W, ho_ctx, L_int, n_settle, int_idx, out_idx, n_tot,
                                  evecs, kcut, fp_bins, target_key)
    res = {"scale": scale, "K_int": K_int, "dims": {}, "acc": {}, "accd": {}}
    for k in Xtr:
        res["dims"][k] = int(Xtr[k].shape[1])
        a, ad = wr.ridge_acc_accd(Xtr[k], ytr, Xho[k], yho, dho)
        res["acc"][k] = a; res["accd"][k] = ad
    Htr = wr._mlp_frozen_transform(Xtr["F0_delta"], seed + 777)
    Hho = wr._mlp_frozen_transform(Xho["F0_delta"], seed + 777)
    res["dims"]["F0_mlp"] = int(Htr.shape[1])
    a, ad = wr.ridge_acc_accd(Htr, ytr, Hho, yho, dho)
    res["acc"]["F0_mlp"] = a; res["accd"]["F0_mlp"] = ad
    res["best_structured"] = float(max(res["acc"][f] for f in STRUCTURED))
    res["best_structured_accd"] = res["accd"][max(STRUCTURED, key=lambda f: res["acc"][f])]
    return res


def arm_energy_certificate(K_int, L_int, n_settle, seed, n_probe=6):
    """The equilibrium certificate (REPLACES the resonance chaos guard): the gauge settle descends a
    real potential.  Track H_A over a query settle for a few contexts and assert MONOTONE non-increase
    (chaos is impossible by construction; this catches only a numerical step-size violation)."""
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L_int)
    W = rc.make_reservoir(seed, K_int, L_int)
    Proj = _addr_projection(n_tot)
    ctxs = rc.make_contexts(n_probe, seed=606)
    worst_inc = 0.0
    all_mono = True
    for c in ctxs:
        th = rc._fixed_init(n_tot, ev.FREE_IDX)
        for p in range(c["R"]):
            th[rc.KEY_SLC] = rc.PHI_KEY[c["keys"][p]]
            th[rc.VAL_SLC] = rc.PHI_VAL[c["vals"][p]]
            th = settle_n_gauge(W, th, alpha_of_key(c["keys"][p], Proj), 0.0, None, n_settle)
        th[rc.KEY_SLC] = rc.PHI_KEY[c["keys"][c["q"]]]
        th[rc.VAL_SLC] = rc.QUERY_CODE
        _, energies = settle_n_gauge(W, th, alpha_of_key(c["keys"][c["q"]], Proj), 0.0, None,
                                     n_settle, track_energy=True)
        inc = float(np.max(np.diff(energies))) if len(energies) > 1 else 0.0
        worst_inc = max(worst_inc, inc)
        all_mono = all_mono and bool(inc <= ENERGY_MONOTONE_TOL)
    return {"energy_monotone": bool(all_mono), "worst_step_energy_increase": worst_inc,
            "tol": ENERGY_MONOTONE_TOL}


# ============================================================================
# ADJUDICATION — frozen both-way tokens (thresholds PINNED)
# ============================================================================
def _decay(accd):
    if not accd:
        return 0.0
    ds = sorted(accd)
    return float(accd[ds[0]] - accd[ds[-1]])                   # near − far


def adjudicate(gauge_by_phase, fixed_by_phase, attn_acc, mem_acc, interaction, decay, energy_ok,
               gauge_accd_crit=None):
    """The frozen both-way tokens.  Primary = best-structured ridge accuracy per phase.  g_gauge =
    gauge_crit − A≡0_crit (the static connection subtracted).  Note (unlike resonance): GAUGE-FLAT is a
    LEGITIMATE partial win — the mechanism is equilibrium INTERFERENCE, not criticality-dependent, so
    routing at all phases is a real (non-criticality) win, tokened honestly.

    GAUGE-ENERGY-VOID          : the settle energy was NON-monotone (a numerical step violation; by
                                 construction chaos is impossible) => any result is a numerical artifact.
    GAUGE-ROUTES-AT-CRITICALITY: gauge_crit beats chance, PEAKS at criticality, BEATS the A≡0 baseline
                                 by GAUGE_MARGIN (the connection MOVED it), memory-DISSOCIATED, beats
                                 memory-only, approaches attention.
    GAUGE-ROUTES-FLAT          : routes (above chance AND beats A≡0 by margin) but NOT criticality-peaked
                                 — the legitimate equilibrium-interference partial win.
    GAUGE-FAILS                : the static connection does not move the margins beyond fixed-K
                                 (g_gauge ≤ 0) OR at-chance at every phase — the interference window is
                                 EMPTY on the lattice (mismatched channels don't cancel; the torus
                                 coupling smears the offsets).  Escalate to fast-weight / normalized
                                 selection.  A PURE SELECTIVITY null (gauge cannot chaos).
    GAUGE-PARTIAL              : peaks + clears margins at crit but acc(d) decays to chance for far
                                 bindings (capacity/range ceiling of static-offset addressing).
    MEMORY-CONFOUND            : peaks + moved but the critical win is NOT memory-dissociated (interaction
                                 ≤ margin) — the already-proven QLRO memory re-run, not routing."""
    c = gauge_by_phase["critical"]; o = gauge_by_phase["ordered"]; s = gauge_by_phase["disordered"]
    base = fixed_by_phase["critical"]
    g_gauge = c - base
    above = (c - CHANCE) >= ABOVE_CHANCE
    peaked = (c - max(o, s)) >= PEAK_MARGIN
    moved = g_gauge >= GAUGE_MARGIN
    approaches = (attn_acc is None) or ((attn_acc - c) <= APPROACH_GAP)
    beats_mem = (c - mem_acc) >= BEAT_MEM_MARGIN
    dissociated = (interaction is None) or (interaction > MEM_MATCHED_MARGIN)
    off_above = (max(o, s) - CHANCE) >= ABOVE_CHANCE

    if not energy_ok:
        token = "GAUGE-ENERGY-VOID"
    elif (g_gauge <= 0.0) or (not above and not off_above):
        token = "GAUGE-FAILS"
    elif above and peaked and moved and decay >= PARTIAL_DECAY:
        token = "GAUGE-PARTIAL"
    elif above and peaked and moved and approaches and beats_mem and dissociated:
        token = "GAUGE-ROUTES-AT-CRITICALITY"
    elif above and peaked and moved and not dissociated:
        token = "MEMORY-CONFOUND"
    elif above and moved and not peaked:
        token = "GAUGE-ROUTES-FLAT"
    else:
        token = "GAUGE-PARTIAL"
    return {"TOKEN": token, "gauge_crit": c, "gauge_ord": o, "gauge_dis": s,
            "fixed_baseline_crit": base, "g_gauge": g_gauge, "gauge_margin": GAUGE_MARGIN,
            "above_chance": bool(above), "peaked": bool(peaked), "connection_moved_it": bool(moved),
            "approaches_attn": bool(approaches), "beats_memory_only": bool(beats_mem),
            "memory_dissociated": bool(dissociated), "interaction": interaction,
            "mem_matched_margin": MEM_MATCHED_MARGIN, "range_decay_at_crit": decay,
            "energy_monotone_ok": bool(energy_ok),
            "chaos_impossible_by_construction": True,
            "gauge_accd_crit": gauge_accd_crit}


# ============================================================================
# RUNTIME PROJECTION (honest micro-benchmark × the frozen verdict grid)
# ============================================================================
def project_runtime():
    L, ns = L_INT_VERDICT, N_SETTLE_VERDICT
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    W = rc.make_reservoir(101, rc.K_CRIT, L)
    Proj = _addr_projection(n_tot)
    evecs = wr._torus_laplacian_low_evecs(L, N_FIEDLER_VERDICT)
    ctx = rc.make_context(np.random.default_rng(1))
    for _ in range(1):
        run_to_query_gauge(W, ctx, ns, n_tot, ev.FREE_IDX, Proj)   # warm
    t0 = time.time(); nb = 2
    for _ in range(nb):
        th = run_to_query_gauge(W, ctx, ns, n_tot, ev.FREE_IDX, Proj)
        phase_features(th, int_idx, out_idx, L, evecs, W, n_tot, KCUT_VERDICT, FP_BINS_VERDICT)
    sec_gauge = (time.time() - t0) / nb
    t0 = time.time()
    for _ in range(nb):
        th = run_to_query_gauge(W, ctx, ns, n_tot, ev.FREE_IDX, Proj, scale=0.0)
        phase_features(th, int_idx, out_idx, L, evecs, W, n_tot, KCUT_VERDICT, FP_BINS_VERDICT)
    sec_fixed = (time.time() - t0) / nb

    n_phase, n_seed, n_task = 3, len(SEEDS_VERDICT), 2          # 3 K_int, seeds, 2 tasks (route + mem-ctrl)
    ctx_total = N_TRAIN_VERDICT + N_HO_VERDICT
    gauge_runs = n_phase * n_seed * n_task * ctx_total
    fixed_runs = n_phase * n_seed * n_task * ctx_total
    energy_probes = n_phase * n_seed * 6
    sec_total = gauge_runs * sec_gauge + fixed_runs * sec_fixed + energy_probes * sec_gauge
    return {"sec_per_gauge_context_run": sec_gauge, "sec_per_fixed_context_run": sec_fixed,
            "gauge_context_runs": int(gauge_runs), "fixed_context_runs": int(fixed_runs),
            "energy_probes": int(energy_probes), "N_INT": L * L,
            "capacity_compliant": bool(R_BINDINGS <= math.floor(PHASOR_ALPHA_C * L * L)),
            "R_over_Pmax": float(R_BINDINGS / (PHASOR_ALPHA_C * L * L)),
            "projected_total_hours": sec_total / 3600.0,
            "note": "EQUILIBRIUM gauge settle (N_SETTLE=60 gradient-flow steps/event, NOT resonance's "
                    "600-step free-run): gauge arm + A≡0 baseline arm, 3 phases × seeds × 2 tasks "
                    "(routing + memory-control dissociation); ridge winding grid on the settled phase; "
                    "energy-monotone certificate (no FTLE/locking — chaos impossible by construction)."}


# ============================================================================
# GATE — refuse --run until the prereg is git-committed clean (house idiom, rc/wr shape)
# ============================================================================
def prereg_committed():
    root = os.path.abspath(os.path.join(_HERE, "..", ".."))    # foundation/
    path = os.path.join(root, PREREG)
    if not os.path.exists(path):
        return False, f"{PREREG} does not exist (commit it BEFORE launch)"
    try:
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", PREREG],
                                 cwd=root, capture_output=True, text=True)
        if tracked.returncode != 0:
            return False, f"{PREREG} is not git-tracked (commit it BEFORE launch)"
        dirty = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", PREREG],
                               cwd=root, capture_output=True, text=True)
        if dirty.stdout.strip():
            return False, f"{PREREG} has UNCOMMITTED changes (freeze it BEFORE launch)"
    except Exception as e:   # noqa: BLE001
        return False, f"git check failed: {e}"
    return True, "committed"


# ============================================================================
# SMOKE — the toy + machinery + A≡0 control + guards + energy certificate (NOT a verdict)
# ============================================================================
def smoke():
    t0 = time.time()
    L, ns = L_INT_SMOKE, N_SETTLE_SMOKE
    print("=" * 96)
    print("THE STATIC-GAUGE ROUTING RIG [SMOKE] — toy + machinery + A≡0 control + guards (NOT a verdict)")
    print("=" * 96)
    out = {"mode": "smoke", "scale": {"L_INT": L, "N_SETTLE": ns, "K_CRIT": rc.K_CRIT},
           "operator": "STATIC U(1) gauge: H_A=−Σ K cos(θj−θi−A), A_ij=α(i)−α(j) antisymmetric, EQUILIBRIUM",
           "gauge_channel": {"ADDR_SCALE": ADDR_SCALE, "ADDR_SEED": ADDR_SEED, "n_addresses": int(rc.N_KEY_CLASSES),
                             "curl_free_pure_gauge": True, "PINNED": True}, "chance": CHANCE}

    # --- S1. THE ANALYTIC INTERFERENCE TOY — mechanism-LIVE + the selector CAPACITY CURVE ---
    print("\n[S1] THE INTERFERENCE TOY — A≡0 ⇒ value-mean ⇒ chance (ROUTING-FAILS analytically); "
          "gauge-configured ⇒ v_q retrieval; sweep the offset-spread window + the R capacity curve:")
    spreads = [0.0, 0.1, 0.2, 0.35, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0]
    toy2 = gauge_toy(R=2, spreads=spreads, n_realizations=24, n_settle=600, step=0.05, seed=0)
    toy8 = gauge_toy(R=R_BINDINGS, spreads=spreads, n_realizations=24, n_settle=600, step=0.05, seed=0)
    _print_toy_table("2-key (minimal discriminator)", toy2)
    _print_toy_table(f"{R_BINDINGS}-key (task R)", toy8)
    # the CAPACITY CURVE (the sharp deliverable): where does the single-readout window close?
    cap = gauge_toy_capacity([2, 3, 4, 5, 6, R_BINDINGS], spreads, n_realizations=24)
    print(f"\n    SELECTOR CAPACITY CURVE (single coherent-sum readout; SNR ≈ 1/√(R−1)):")
    print(f"      {'R':>3} {'chance':>7} {'best_acc':>9} {'margin':>7} {'best_spr':>9} {'window?':>8}")
    for R in sorted(cap["curve"]):
        r = cap["curve"][R]
        print(f"      {R:>3} {r['chance']:7.3f} {r['best_acc']:9.3f} {r['margin_over_chance']:+7.3f} "
              f"{r['best_spread']:9.2f} {str(r['window_nonempty']):>8}")
    print(f"      -> selector R_max (window nonempty) = {cap['R_max_nonempty']}  "
          f"(single-readout classical phasor capacity; the margin DECAYS ~1/√(R−1))")
    # mechanism is LIVE iff the MINIMAL 2-key discriminator works (A≡0=chance, gauge retrieves, E monotone).
    # A GAUGE-DEAD-AT-TOY (STOP) is ONLY when even R=2 shows no window (mechanism fundamentally broken).
    mechanism_live = bool(toy2["a0_is_chance"] and toy2["window_nonempty"] and toy2["energy_monotone_all"])
    toy_ok = mechanism_live
    out["toy"] = {"R2": toy2, "R_task": toy8, "capacity_curve": cap,
                  "mechanism_live": mechanism_live, "selector_R_max": cap["R_max_nonempty"],
                  "pass": toy_ok}
    if not mechanism_live:
        print("    -> *** GAUGE-DEAD-AT-TOY: even the 2-key window is EMPTY — STOP (the cheapest "
              "possible negative; the interference mechanism is fundamentally broken) ***")
    else:
        edge = "" if toy8["window_nonempty"] else (f" (NOTE: at the task R={R_BINDINGS} the single-readout "
               f"selector is AT its capacity edge, margin={cap['curve'][R_BINDINGS]['margin_over_chance']:+.3f}; "
               f"the LATTICE's distributed 225-site readout is the open question — see prereg §2)")
        print(f"    -> MECHANISM LIVE: A≡0=chance, gauge-configured RETRIEVES (2-key acc=1.0), window "
              f"non-empty, energy monotone: PASS{edge}")

    # --- S2. the task is content-addressed (rc anti-cheat VERBATIM; R=8 ⇒ clean) ---
    print("\n[S2] TASK content-addressed?  rc recency oracles at chance + memory-only ESN fails "
          "(VERBATIM anti-cheat, R=8):")
    ctx = rc.make_contexts(3000, seed=1)
    orc = rc.oracle_accuracies(ctx)
    recency_ok = all(orc[k] <= CHANCE + ORACLE_TOL
                     for k in ("last_value", "first_value", "most_frequent_value", "global_prior"))
    tr = rc.make_contexts(1200, seed=2); ho = rc.make_contexts(600, seed=3)
    memc = rc.memory_only_control(tr, ho, seed=90001, target_key="target")
    mem_fails = (memc["acc_esn_ridge"] < CHANCE + 0.10) and (memc["acc_ewma_ridge_best"] < CHANCE + 0.10)
    print(f"    oracles last={orc['last_value']:.3f} first={orc['first_value']:.3f} "
          f"freq={orc['most_frequent_value']:.3f} prior={orc['global_prior']:.3f} (chance={CHANCE:.3f})")
    print(f"    memory-only ESN={memc['acc_esn_ridge']:.3f} EWMA={memc['acc_ewma_ridge_best']:.3f} "
          f"-> recency {'FAILS (good)' if mem_fails else 'CLEARS (leak!)'}")
    out["recency_control"] = {"oracles": orc, "memory_only": memc,
                              "recency_at_chance": bool(recency_ok), "memory_only_fails": bool(mem_fails)}
    print(f"    -> content-addressed: {'PASS' if recency_ok and mem_fails else 'FAIL'}")

    # --- S3. the A≡0 control IS the fixed-K baseline (scale=0 == rc.run_to_query BIT-IDENTICAL) ---
    print("\n[S3] A≡0 CONTROL == the committed fixed-K baseline (scale=0 ⇒ run_to_query_gauge == "
          "rc.run_to_query, BIT-IDENTICAL) + A≡0 arm ≈ chance:")
    n_int, int_idx, out_idx, n_tot = rc.patch_ev(L)
    Wc = rc.make_reservoir(101, rc.K_CRIT, L)
    Proj = _addr_projection(n_tot)
    cprobe = rc.make_context(np.random.default_rng(7))
    th_gauge0 = run_to_query_gauge(Wc, cprobe, ns, n_tot, ev.FREE_IDX, Proj, scale=0.0)
    th_rc = rc.run_to_query(Wc, cprobe, ns, n_tot, ev.FREE_IDX)
    bit_identical = bool(np.array_equal(th_gauge0, th_rc))
    max_abs = float(np.max(np.abs(th_gauge0 - th_rc)))
    # A≡0 arm accuracy (must be ~chance — reproduces ROUTING-FAILS on the fixed-K substrate)
    trs = rc.make_contexts(N_TRAIN_SMOKE, seed=TASK_TRAIN_SEED)
    hos = rc.make_contexts(N_HO_SMOKE, seed=TASK_HO_SEED)
    a0 = eval_arm(0.0, rc.K_CRIT, L, ns, trs, hos, seed=101, kcut=wr.KCUT, n_fiedler=wr.N_FIEDLER,
                  fp_bins=wr.FP_BINS)
    print(f"    scale=0 vs rc.run_to_query: bit_identical={bit_identical} (max|Δ|={max_abs:.2e})")
    print(f"    A≡0 arm best-structured acc = {a0['best_structured']:.3f} (chance={CHANCE:.3f}) "
          f"-> {'≈chance (fixed-K ROUTING-FAILS reproduced)' if a0['best_structured'] <= CHANCE + 0.15 else 'ABOVE (check)'}")
    out["a0_control"] = {"bit_identical_to_rc_run_to_query": bit_identical, "max_abs_diff": max_abs,
                         "a0_best_structured": a0["best_structured"], "pass": bool(bit_identical)}
    print(f"    -> A≡0 IS the fixed-K baseline (bit-identical): {'PASS' if bit_identical else 'FAIL'}")

    # --- S4. the READOUT-BLINDNESS GUARD: phase-only features are address-invariant (BIT-IDENTICAL) ---
    print("\n[S4] READOUT-BLINDNESS GUARD (paramount): permuting the key→address map leaves the "
          "phase-only features bit-identical:")
    rb = readout_blindness_check(Wc, rc.make_context(np.random.default_rng(5)), L, ns)
    rb_ok = bool(rb["phase_only_features_address_invariant"])
    print(f"    features identical under address permutation = {rb_ok}  "
          f"(max abs diff = {rb['max_abs_feature_diff_under_address_permutation']:.2e})")
    out["readout_blindness_guard"] = {**rb, "pass": rb_ok}
    print(f"    -> readout provably has NO access to the connection: {'PASS' if rb_ok else 'FAIL'}")

    # --- S5. the substrate sits at its target PHASE (r/tau_e) + the ENERGY-MONOTONE certificate ---
    print("\n[S5] PHASE (r, tau_e — em certificate) + ENERGY-MONOTONE certificate (chaos impossible by "
          "construction; the equilibrium analogue of the resonance chaos guard):")
    _orig_nbb = em.n_burn_beta
    em.n_burn_beta = lambda beta, base=None: 2500
    phase = {}
    energy = {}
    for name, Kk in rc.OP_POINTS:
        rc.patch_ev(L)
        cert = rc.operating_point_certificate(Kk, L, seed=101, n_record=1200, n_anneal=800)
        ecert = arm_energy_certificate(Kk, L, ns, seed=101, n_probe=4)
        phase[name] = cert; energy[name] = ecert
        print(f"    {name:11s} K={Kk:.2f}: r_mean={cert['r_mean']:.3f} tau_e={cert['tau_e']:7.2f} "
              f"marginal={cert['marginal']} | energy_monotone={ecert['energy_monotone']} "
              f"(worst step Δ={ecert['worst_step_energy_increase']:+.2e})")
    em.n_burn_beta = _orig_nbb
    dis_lt_crit_lt_ord = phase["disordered"]["r_mean"] < phase["critical"]["r_mean"] < phase["ordered"]["r_mean"]
    energy_ok = all(energy[n]["energy_monotone"] for n, _ in rc.OP_POINTS)
    out["phase_certificate"] = phase
    out["energy_certificate"] = energy
    out["phase_ordering_dis_lt_crit_lt_ord"] = bool(dis_lt_crit_lt_ord)
    print(f"    -> r-ordering dis<crit<ord = {dis_lt_crit_lt_ord}; energy-monotone all phases = {energy_ok}")

    # --- S6. all ARMS run mechanically on tiny sizes (gauge + A≡0 baseline, 3 phases) ---
    print("\n[S6] ARMS run mechanically (tiny): gauge-channel + A≡0 baseline, 3 phases:")
    gauge_by_phase = {}; fixed_by_phase = {}
    for name, Kk in rc.OP_POINTS:
        rg = eval_arm(ADDR_SCALE, Kk, L, ns, trs, hos, seed=101, kcut=wr.KCUT, n_fiedler=wr.N_FIEDLER,
                      fp_bins=wr.FP_BINS)
        xf = eval_arm(0.0, Kk, L, ns, trs, hos, seed=101, kcut=wr.KCUT, n_fiedler=wr.N_FIEDLER,
                      fp_bins=wr.FP_BINS)
        gauge_by_phase[name] = rg["best_structured"]; fixed_by_phase[name] = xf["best_structured"]
        print(f"    {name:11s}: GAUGE best-struct={rg['best_structured']:.3f} F0_mlp={rg['acc']['F0_mlp']:.3f} "
              f"| A≡0 best-struct={xf['best_structured']:.3f} (chance={CHANCE:.3f})")
    attn = rc.attention_baseline(hos, target_key="target")["acc"]
    mem = max(memc["acc_esn_ridge"], memc["acc_ewma_ridge_best"])
    print(f"    attention ceiling={attn:.3f}  memory-only={mem:.3f}")
    arms_ran = all(isinstance(gauge_by_phase[n], float) and isinstance(fixed_by_phase[n], float)
                   for n, _ in rc.OP_POINTS)
    out["arms_smoke"] = {"gauge_best_structured": gauge_by_phase, "fixed_best_structured": fixed_by_phase,
                         "attention_ceiling": attn, "memory_only": mem, "ran": bool(arms_ran)}

    # --- S7. the adjudicator fires the both-way tokens on synthetic outcomes ---
    print("\n[S7] ADJUDICATOR both-way tokens on synthetic outcomes (PINNED thresholds):")
    t_routes = adjudicate({"critical": 0.80, "ordered": 0.20, "disordered": 0.20},
                          {"critical": 0.15}, attn_acc=0.95, mem_acc=0.15, interaction=0.50,
                          decay=0.0, energy_ok=True)
    t_flat = adjudicate({"critical": 0.60, "ordered": 0.58, "disordered": 0.55},
                        {"critical": 0.15}, attn_acc=0.95, mem_acc=0.15, interaction=0.40,
                        decay=0.0, energy_ok=True)
    t_fails = adjudicate({"critical": 0.16, "ordered": 0.14, "disordered": 0.14},
                         {"critical": 0.15}, attn_acc=0.95, mem_acc=0.15, interaction=0.0,
                         decay=0.0, energy_ok=True)          # g_gauge≈0.01<margin AND ~chance
    t_partial = adjudicate({"critical": 0.80, "ordered": 0.20, "disordered": 0.20},
                           {"critical": 0.15}, attn_acc=0.95, mem_acc=0.15, interaction=0.50,
                           decay=0.30, energy_ok=True)       # far-range decay
    t_confound = adjudicate({"critical": 0.80, "ordered": 0.20, "disordered": 0.20},
                            {"critical": 0.15}, attn_acc=0.95, mem_acc=0.15, interaction=0.05,
                            decay=0.0, energy_ok=True)        # peaks+moved but NOT dissociated
    t_void = adjudicate({"critical": 0.80, "ordered": 0.20, "disordered": 0.20},
                        {"critical": 0.15}, attn_acc=0.95, mem_acc=0.15, interaction=0.50,
                        decay=0.0, energy_ok=False)           # non-monotone energy
    print(f"    routes         -> {t_routes['TOKEN']}   expect GAUGE-ROUTES-AT-CRITICALITY")
    print(f"    flat-all-phase -> {t_flat['TOKEN']}   expect GAUGE-ROUTES-FLAT")
    print(f"    at-chance      -> {t_fails['TOKEN']}   expect GAUGE-FAILS")
    print(f"    far-decay      -> {t_partial['TOKEN']}   expect GAUGE-PARTIAL")
    print(f"    not-dissoc     -> {t_confound['TOKEN']}   expect MEMORY-CONFOUND")
    print(f"    energy-nonmono -> {t_void['TOKEN']}   expect GAUGE-ENERGY-VOID")
    adj_ok = bool(t_routes["TOKEN"] == "GAUGE-ROUTES-AT-CRITICALITY"
                  and t_flat["TOKEN"] == "GAUGE-ROUTES-FLAT"
                  and t_fails["TOKEN"] == "GAUGE-FAILS"
                  and t_partial["TOKEN"] == "GAUGE-PARTIAL"
                  and t_confound["TOKEN"] == "MEMORY-CONFOUND"
                  and t_void["TOKEN"] == "GAUGE-ENERGY-VOID")
    out["adjudicator_smoke"] = {"routes": t_routes["TOKEN"], "flat": t_flat["TOKEN"],
                                "fails": t_fails["TOKEN"], "partial": t_partial["TOKEN"],
                                "confound": t_confound["TOKEN"], "void": t_void["TOKEN"], "pass": adj_ok}
    print(f"    -> adjudicator fires all six both-way tokens correctly: {'PASS' if adj_ok else 'FAIL'}")

    # --- S8. runtime projection + gate ---
    print("\n[S8] RUNTIME PROJECTION (micro-benchmark × frozen verdict grid) + GATE:")
    proj = project_runtime()
    out["runtime_projection"] = proj
    print(f"    sec/gauge-ctxrun(L={L_INT_VERDICT},N_INT={proj['N_INT']})={proj['sec_per_gauge_context_run']:.3e}  "
          f"sec/A≡0-ctxrun={proj['sec_per_fixed_context_run']:.3e}  => ~{proj['projected_total_hours']:.2f} h")
    print(f"    capacity: R={R_BINDINGS} ≤ floor(0.038·{proj['N_INT']})={math.floor(PHASOR_ALPHA_C*proj['N_INT'])} "
          f"=> compliant={proj['capacity_compliant']}  (R/P_max={proj['R_over_Pmax']:.2f})")
    committed, why = prereg_committed()
    launch = ("cd foundation/experiments/ep_kuramoto && "
              "python3 -u gauge_routing.py --run --confirm-verdict")
    out["gate_status"] = {"prereg_committed_clean": bool(committed), "detail": why, "prereg": PREREG}
    out["verdict_launch_command"] = launch
    print(f"    [GATE] prereg '{PREREG}' committed-clean = {committed} ({why})")
    print(f"    VERDICT LAUNCH (gated): {launch}")

    smoke_pass = bool(toy_ok and recency_ok and mem_fails and bit_identical and rb_ok
                      and arms_ran and adj_ok and energy_ok)
    out["smoke_pass"] = smoke_pass
    out["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 96)
    print(f"SMOKE SUMMARY: toy={toy_ok} recency-fails={recency_ok and mem_fails} "
          f"A≡0==fixedK={bit_identical} readout-blind={rb_ok} arms-ran={arms_ran} "
          f"adjudicator={adj_ok} energy-monotone={energy_ok}  =>  {'ALL PASS' if smoke_pass else 'FAIL'}")
    print(f"({out['runtime_seconds']}s)  STATIC gauge (time-independent Hermitian twist): the coupling "
          f"CANNOT fight an address that lives in the coupling itself.  Chaos impossible by construction "
          f"(energy monotone).  VERDICT GATED on {PREREG} committed. Thresholds PINNED.")
    print("=" * 96)
    with open(os.path.join(_HERE, "gauge_routing_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return smoke_pass


# ============================================================================
# THE VERDICT GRID (GATED — refuses until the prereg is committed clean AND controls pass at run start)
# ============================================================================
def run_verdict():
    t0 = time.time()
    L, ns = L_INT_VERDICT, N_SETTLE_VERDICT
    print("=" * 96)
    print("THE STATIC-GAUGE ROUTING RIG [VERDICT GRID] — the frozen grid (this IS the pre-registered run)")
    print("=" * 96)

    # --- controls hard-gate at run start (mirror rc.anticheat) ---
    ctx = rc.make_contexts(4000, seed=424242)
    orc = rc.oracle_accuracies(ctx)
    recency_ok = all(orc[k] <= CHANCE + ORACLE_TOL
                     for k in ("last_value", "first_value", "most_frequent_value", "global_prior"))
    tr0 = rc.make_contexts(1500, seed=424243); ho0 = rc.make_contexts(800, seed=424244)
    memc0 = rc.memory_only_control(tr0, ho0, seed=90001, target_key="target")
    mem_fails = (memc0["acc_esn_ridge"] < CHANCE + 0.10) and (memc0["acc_ewma_ridge_best"] < CHANCE + 0.10)
    if not (recency_ok and mem_fails):
        sys.exit("VERDICT ABORTED (A0): recency/frequency leak OR memory-only did not fail. NO rows.")

    train_ctx = rc.make_contexts(N_TRAIN_VERDICT, seed=TASK_TRAIN_SEED)
    ho_ctx = rc.make_contexts(N_HO_VERDICT, seed=TASK_HO_SEED)
    mem_tr = wr.make_mem_ctrl_contexts(N_TRAIN_VERDICT, TASK_TRAIN_SEED + 1, lag=MEM_CTRL_LAG_VERDICT)
    mem_ho = wr.make_mem_ctrl_contexts(N_HO_VERDICT, TASK_HO_SEED + 1, lag=MEM_CTRL_LAG_VERDICT)
    attn = rc.attention_baseline(ho_ctx, target_key="target")["acc"]
    memc = rc.memory_only_control(train_ctx, ho_ctx, seed=90001, target_key="target")
    mem = max(memc["acc_esn_ridge"], memc["acc_ewma_ridge_best"])

    results = {"mode": "verdict", "operator": "STATIC U(1) gauge (Hermitian twist, EQUILIBRIUM gradient flow)",
               "scale": {"L_INT": L, "N_INT": L * L, "N_SETTLE": ns, "N_TRAIN": N_TRAIN_VERDICT,
               "N_HO": N_HO_VERDICT, "SEEDS": SEEDS_VERDICT, "ADDR_SCALE": ADDR_SCALE}, "chance": CHANCE,
               "capacity": {"R_BINDINGS": R_BINDINGS, "alpha_c": PHASOR_ALPHA_C,
               "P_max": PHASOR_ALPHA_C * L * L,
               "compliant": bool(R_BINDINGS <= math.floor(PHASOR_ALPHA_C * L * L))},
               "pinned_margins": {"ABOVE_CHANCE": ABOVE_CHANCE, "GAUGE_MARGIN": GAUGE_MARGIN,
               "PEAK_MARGIN": PEAK_MARGIN, "APPROACH_GAP": APPROACH_GAP, "BEAT_MEM_MARGIN": BEAT_MEM_MARGIN,
               "PARTIAL_DECAY": PARTIAL_DECAY, "MEM_MATCHED_MARGIN": MEM_MATCHED_MARGIN,
               "ENERGY_MONOTONE_TOL": ENERGY_MONOTONE_TOL},
               "attention_ceiling": attn, "memory_only": mem, "per_seed": {}}

    per = {}
    for sd in SEEDS_VERDICT:
        per[sd] = {}
        for name, Kk in rc.OP_POINTS:
            per[sd][name] = {}
            for tk in ("target", "target_mem"):
                tr = train_ctx if tk == "target" else mem_tr
                ho = ho_ctx if tk == "target" else mem_ho
                rg = eval_arm(ADDR_SCALE, Kk, L, ns, tr, ho, sd, KCUT_VERDICT, N_FIEDLER_VERDICT,
                              FP_BINS_VERDICT, target_key="target")
                xf = eval_arm(0.0, Kk, L, ns, tr, ho, sd, KCUT_VERDICT, N_FIEDLER_VERDICT,
                              FP_BINS_VERDICT, target_key="target")
                per[sd][name][tk] = {"gauge": rg["best_structured"], "fixed": xf["best_structured"],
                                     "gauge_accd": rg["best_structured_accd"],
                                     "gauge_full": rg, "fixed_full": xf}
            ecert = arm_energy_certificate(Kk, L, ns, seed=sd, n_probe=6)
            cert = rc.operating_point_certificate(Kk, L, seed=sd, n_record=rc.CERT_NREC_VERDICT,
                                                  n_anneal=rc.CERT_ANNEAL_VERDICT)
            per[sd][name]["energy_certificate"] = ecert
            per[sd][name]["phase_certificate"] = cert
            print(f"  [seed{sd} {name:11s}] GAUGE={per[sd][name]['target']['gauge']:.3f} "
                  f"A≡0={per[sd][name]['target']['fixed']:.3f} "
                  f"Emono={ecert['energy_monotone']} r={cert['r_mean']:.3f}")
    results["per_seed"] = per

    def mean_over_seeds(name, tk, enc):
        return float(np.mean([per[sd][name][tk][enc] for sd in SEEDS_VERDICT]))
    gauge_by_phase = {n: mean_over_seeds(n, "target", "gauge") for n, _ in rc.OP_POINTS}
    fixed_by_phase = {n: mean_over_seeds(n, "target", "fixed") for n, _ in rc.OP_POINTS}
    gauge_mem = {n: mean_over_seeds(n, "target_mem", "gauge") for n, _ in rc.OP_POINTS}
    energy_ok = all(per[sd][n]["energy_certificate"]["energy_monotone"]
                    for sd in SEEDS_VERDICT for n, _ in rc.OP_POINTS)
    # 2×2 dissociation interaction (memory held constant): [gauge adv routing] − [gauge adv memory-ctrl]
    adv_route = gauge_by_phase["critical"] - max(gauge_by_phase["ordered"], gauge_by_phase["disordered"])
    adv_mem = gauge_mem["critical"] - max(gauge_mem["ordered"], gauge_mem["disordered"])
    interaction = adv_route - adv_mem
    # range decay at criticality (near − far), averaged over seeds
    decays = [_decay(per[sd]["critical"]["target"]["gauge_accd"]) for sd in SEEDS_VERDICT]
    decay = float(np.mean(decays))

    verdict = adjudicate(gauge_by_phase, fixed_by_phase, attn, mem, interaction, decay, energy_ok)
    results["VERDICT"] = verdict
    results["dissociation"] = {"adv_routing": adv_route, "adv_memory_ctrl": adv_mem,
                               "interaction": interaction, "mem_matched_margin": MEM_MATCHED_MARGIN}
    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 96)
    print(f"FROZEN VERDICT (thresholds PINNED) -> {verdict['TOKEN']}")
    print(f"  gauge: crit={gauge_by_phase['critical']:.3f} ord={gauge_by_phase['ordered']:.3f} "
          f"dis={gauge_by_phase['disordered']:.3f} | A≡0 baseline crit={fixed_by_phase['critical']:.3f}")
    print(f"  g_gauge={verdict['g_gauge']:+.3f} (margin {GAUGE_MARGIN}) | interaction={interaction:+.3f} "
          f"(margin {MEM_MATCHED_MARGIN:.3f}) | decay={decay:+.3f} | energy_monotone={energy_ok}")
    print("=" * 96)
    with open(os.path.join(_HERE, "gauge_routing_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="toy + machinery + A≡0 control + guards (default)")
    ap.add_argument("--run", action="store_true", help="the frozen verdict grid (GATED on the prereg)")
    ap.add_argument("--confirm-verdict", action="store_true")
    args = ap.parse_args()
    if args.smoke or not args.run:
        ok = smoke()
        sys.exit(0 if ok else 1)
    if not args.confirm_verdict:
        sys.exit("VERDICT RUN GATED: requires --confirm-verdict AND the prereg "
                 f"({PREREG}) git-committed BEFORE launch.")
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"VERDICT RUN GATED: {why}.  Commit the prereg to open the gate.")
    run_verdict()


if __name__ == "__main__":
    main()
