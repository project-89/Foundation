#!/usr/bin/env python3
"""
THE ENTROPY-PRODUCTION INSTRUMENT (sigma-dot) + T4 empirical scoping, toy scale.

Closes the named T4 instrument gap (LEARNING_THERMODYNAMICS_2026-07-02.md Sec 3:
"no instrument measures the physical entropy-production rate sigma-dot -- the
existing 'entropy production' code is a spectral dS/dK, a different object";
EP_GAP_LEDGER_2026-07-03.md POLISH: "Instrument gap: no sigma-dot estimator
exists yet"). Companion doc: docs/SIGMA_DOT_INSTRUMENT_2026-07-03.md.

===============================================================================
CONVENTIONS (stated once, used everywhere)
===============================================================================
Dynamics: overdamped Langevin, unit mobility (gamma = 1, k_B = 1):

    dtheta = -grad_theta U(theta; lambda) dt + sqrt(2 T) dW      (free coords)

  Clamped coordinates (inputs) do not move: no drift, no noise, no heat.
  Discretization of the DYNAMICS: Euler-Maruyama,
    theta_{n+1} = theta_n - grad U(theta_n) dt + sqrt(2 T dt) xi_n,
  xi ~ N(0, I) on free coords.

Potential: U(theta; W, beta) = H(theta; W) + beta * C(theta), with
    H = -1/2 sum_ij W_ij cos(theta_i - theta_j)   (ep_toy.py convention,
        matching Foundation/Rung0_Substrate/Kuramoto.lean up to the
        symmetric-pair parametrization)
    C = sum_{o in outputs} (1 - cos(theta_o - target_o)).

Heat (Sekimoto stochastic energetics): the heat DISSIPATED INTO the bath along
a trajectory segment during which the potential parameters lambda = (W, beta)
are FIXED is

    Q = -int grad U(theta) o dtheta        (o = Stratonovich)

DISCRETIZATION CONVENTION (load-bearing, see the Ito control in validation A):
the Stratonovich integral is discretized by the MIDPOINT rule,

    delta Q_n = - grad U( (theta_n + theta_{n+1}) / 2 ) . (theta_{n+1} - theta_n)

i.e. the systematic force F = -grad U is evaluated at the midpoint of the
realized increment. (Equivalently dQ = F o dtheta with F the deterministic
drift force, the form quoted in the task; Sekimoto's bath-centric form
dq_in = (-gamma dtheta/dt + xi) o dtheta equals -dQ here by the overdamped
force balance.) The midpoint rule reproduces dU|fixed-lambda = grad U o dtheta
to O(|dtheta|^3) per step, which is what makes the first law close.

Work: potential-parameter changes happen ONLY between segments, at fixed theta
(instantaneous quenches):  delta W = U(theta; lambda_new) - U(theta; lambda_old).

First law (per segment, lambda fixed inside):   Delta U = -Q
  -> per-trajectory closure residual  r = Delta U + Q  is the instrument's
     self-test. With the midpoint rule r = O(dt) per unit time (Taylor
     remainder of the midpoint rule, odd-moment systematic ~ t*dt plus
     fluctuating ~ sqrt(t)*dt); we VERIFY this scaling numerically.

Medium entropy:  Delta S_med = Q / T,   sigma-dot_med = Q / (T * tau).
SCOPE: this instrument measures the MEDIUM (bath) entropy production. The
system (Shannon) entropy change Delta S_sys needs a density estimate and is
NOT measured at trajectory level; total EP = Delta S_med + Delta S_sys. In
validation B, Delta S_sys is known ANALYTICALLY (von Mises) and total EP is
cross-checked against (<<W>> - Delta F)/T. In a NESS, S_sys is constant and
sigma-dot_med IS the total EP rate.

===============================================================================
WHAT IS RUN
===============================================================================
PART 1 -- VALIDATION of the instrument on cases with known answers:
  (A) equilibrium at fixed K -> sigma-dot = 0 within sampling error, for
      (i) the exactly-sampleable von Mises single oscillator and (ii) the
      ep_toy 20-oscillator network after burn-in. Includes the ITO CONTROL:
      the same data scored with the Ito (left-point) discretization gives a
      large spurious POSITIVE rate  +<|grad U|^2>/T  (in sigma-dot units).
      DERIVATION (Ito vs Stratonovich discretization of dQ = F o dtheta,
      F = -grad U): with dtheta = F dt + sqrt(2T) dW, the Ito-scored heat is
      dQ_ito = F(theta_n).dtheta. The LEFT-POINT force is independent of the
      noise increment, so E[F.dW] = 0 and only the drift term survives:
      E[dQ_ito] = <|F|^2> dt = +<|grad U|^2> dt. The Stratonovich midpoint
      rule adds the Ito correction  -T <laplacian U> dt,  and at Gibbs
      equilibrium integration by parts gives <laplacian U> = <|grad U|^2>/T,
      so the correction cancels the drift term EXACTLY: E[dQ_strat] = 0.
      Ito-scoring keeps the +<|grad U|^2> drift term and loses the
      -T*Laplacian compensation, hence sigma-dot_ito = E[dQ_ito]/(T dt) =
      +<|grad U|^2>/T > 0. (An earlier draft of this docstring claimed
      -<|grad U|^2>/T; the measured value +1.740 at K=2, T=0.5, dt=0.01 vs
      the prediction +1.727 -- the +0.77% residual is the O(dt) Euler-
      Maruyama stationary bias, halving with dt -- fixes the sign: PLUS.)
      The discretization convention is load-bearing.
  (B) driven case with known dissipation: instantaneous quench K1 -> K2 of the
      von Mises oscillator, relax to the new equilibrium. Analytic ground
      truth by quadrature: <W>, Delta<U>, <Q>, Delta F, Delta S_sys; Jarzynski
      <exp(-W/T)> = exp(-Delta F/T); first-law closure per trajectory; closure
      scaling with dt.
  (C) sampling-noise floor: SE of the equilibrium sigma-dot estimate vs
      (n_traj, tau).

PART 2 -- T4 EMPIRICAL SCOPING (EXPLORATORY, and only that):
  EP training on the exact ep_toy task (same seed, same W0/patterns/targets:
  we reuse ep_toy's module-level rng draw order), with Langevin settling at
  temperature T instead of deterministic settling. The finite-T EP gradient
  estimate is the contrast of THERMAL TIME-AVERAGES,
      g_hat = ( <dH/dW>_{+beta} - <dH/dW>_{-beta} ) / (2 beta),
  i.e. the FiniteTempEP object (EP_GAP_LEDGER Gap 2) evaluated empirically.
  Per epoch we ledger: measured loss (thermal time-average of C in the free
  phase), heat Q dissipated in all segments (free + both nudged replicas,
  all patterns), work of the K-update and of the beta-switches, |g_hat|^2,
  and the first-law closure residual. Reported: loss descent -Delta L vs
  dissipation Q_epoch (= T * Delta S_med), cumulative and in 10-epoch blocks,
  across a temperature sweep including T=0 (where T*Delta S_med -> Q_diss
  stays finite and the ratio remains well-defined).
  THIS IS SCOPING FOR THE T4 THEOREM, NOT A TEST OF A STATED INEQUALITY:
  T4's precise form (which sigma-dot, which constants, the <|grad L|^2>
  factor of the Cauchy-Schwarz route) is UNPROVEN and unspecified.

PART 3 -- VERDICTS (house style, ep_bounds.py): explicit PASS/FAIL gates on
  Part 1 only (the instrument validation): equilibrium-zero (|mean| < 3 SE),
  first-law closure (mean |dU+Q| <= 0.05*dt*tau per segment + O(dt) scaling),
  quench dS_med within 3 SE of analytic, Jarzynski within 3 SE, Ito control
  within 2% relative of the corrected +<|grad U|^2>/T prediction. Part 2
  (T4 scoping) is EXPLORATORY and carries no verdict.

Run:  python3 sigma_dot_instrument.py          (~5-10 min, numpy only)
Writes sigma_dot_results.json next to itself.  EXITS 0 iff all verdicts PASS.
"""

import json
import os
import sys
import time

import numpy as np

import ep_toy  # reuse task + deterministic machinery; main() is guarded

HERE = os.path.dirname(os.path.abspath(__file__))

# ----------------------------------------------------------------------------
# Reproduce the EXACT ep_toy task instance (same module-level rng draw order
# as ep_toy.main): W0, inputs, targets, theta_inits.
# ----------------------------------------------------------------------------
N = ep_toy.N
IN_IDX, FREE_IDX, OUT_IDX = ep_toy.IN_IDX, ep_toy.FREE_IDX, ep_toy.OUT_IDX
PI_, PJ_ = ep_toy.PI, ep_toy.PJ
N_PATTERNS = ep_toy.N_PATTERNS

W0 = ep_toy.make_weights(ep_toy.rng)
INPUTS = ep_toy.rng.uniform(-np.pi, np.pi, size=(N_PATTERNS, ep_toy.N_IN))
TARGETS = ep_toy.rng.uniform(-np.pi, np.pi, size=(N_PATTERNS, ep_toy.N_OUT))
THETA_INITS = ep_toy.rng.uniform(-np.pi, np.pi, size=(N_PATTERNS, N))

FREE_MASK = np.zeros(N)
FREE_MASK[FREE_IDX] = 1.0

# ----------------------------------------------------------------------------
# Batched potentials + gradients (batch axis first)
# ----------------------------------------------------------------------------


def net_U(theta, W, beta, targets):
    """U = H + beta*C, batched. theta (B,N); targets (B,n_out) or None."""
    d = theta[:, :, None] - theta[:, None, :]
    u = -0.5 * np.einsum("ij,bij->b", W, np.cos(d))
    if beta != 0.0:
        u = u + beta * np.sum(1.0 - np.cos(theta[:, OUT_IDX] - targets), axis=1)
    return u


def net_gradU(theta, W, beta, targets):
    """grad_theta U, batched (B,N)."""
    d = theta[:, :, None] - theta[:, None, :]
    g = np.einsum("ij,bij->bi", W, np.sin(d))
    if beta != 0.0:
        gc = np.zeros_like(theta)
        gc[:, OUT_IDX] = np.sin(theta[:, OUT_IDX] - targets)
        g = g + beta * gc
    return g


def net_cost(theta, targets):
    return np.sum(1.0 - np.cos(theta[:, OUT_IDX] - targets), axis=1)


def net_dHdW(theta):
    """dH/dW_pair = -cos(theta_i - theta_j) on trainable pairs, batched (B,P)."""
    return -np.cos(theta[:, PI_] - theta[:, PJ_])


# ----------------------------------------------------------------------------
# The instrument: Langevin segment with Sekimoto midpoint heat bookkeeping
# ----------------------------------------------------------------------------


def langevin_segment(theta, u_fn, g_fn, T, dt, n_steps, free_mask, rng,
                     measure_fn=None, n_meas=0, ito_control=False):
    """Run n_steps of Euler-Maruyama at FIXED potential; Sekimoto bookkeeping.

    Returns dict with:
      theta      : final state (B,N)
      Q          : heat dissipated to bath per trajectory (B,)  [midpoint rule]
      closure    : first-law residual  Delta U + Q  per trajectory (B,)
      meas       : time-average of measure_fn over the LAST n_meas steps
      Q_ito      : (optional) same heat scored with the Ito (left-point) rule
    """
    B = theta.shape[0]
    theta = theta.copy()
    Q = np.zeros(B)
    Q_ito = np.zeros(B) if ito_control else None
    U0 = u_fn(theta)
    acc, n_acc = None, 0
    noise_scale = np.sqrt(2.0 * T * dt) if T > 0 else 0.0
    for step in range(n_steps):
        g = g_fn(theta) * free_mask
        dth = -g * dt
        if T > 0:
            dth = dth + noise_scale * (rng.standard_normal(theta.shape) * free_mask)
        gmid = g_fn(theta + 0.5 * dth)
        Q -= np.sum(gmid * dth, axis=-1)          # delta Q = -grad U(mid).dtheta
        if ito_control:
            Q_ito -= np.sum(g * dth, axis=-1)     # left-point (WRONG on purpose)
        theta = theta + dth
        if measure_fn is not None and step >= n_steps - n_meas:
            m = measure_fn(theta)
            acc = m if acc is None else acc + m
            n_acc += 1
    out = {"theta": theta, "Q": Q, "closure": (u_fn(theta) - U0) + Q}
    if measure_fn is not None:
        out["meas"] = acc / max(n_acc, 1)
    if ito_control:
        out["Q_ito"] = Q_ito
    return out


# ----------------------------------------------------------------------------
# Von Mises single oscillator: exact ground truth by quadrature
# ----------------------------------------------------------------------------
_TH = np.linspace(-np.pi, np.pi, 200001)


def vm_avg(f_vals, kappa):
    w = np.exp(kappa * np.cos(_TH) - kappa)
    return float(np.trapezoid(f_vals * w, _TH) / np.trapezoid(w, _TH))


def vm_lnI0(kappa):
    w = np.exp(kappa * np.cos(_TH) - kappa)
    return float(np.log(np.trapezoid(w, _TH) / (2.0 * np.pi)) + kappa)


def vm_entropy(kappa):
    """S = ln Z + <U>/T = ln(2 pi I0(kappa)) - kappa R0(kappa)   [nats]."""
    return float(np.log(2.0 * np.pi) + vm_lnI0(kappa)
                 - kappa * vm_avg(np.cos(_TH), kappa))


def vm_U(theta, K):
    return -K * np.cos(theta[:, 0])


def vm_gradU(theta, K):
    return (K * np.sin(theta))


# ----------------------------------------------------------------------------
# PART 1A -- equilibrium: sigma-dot -> 0 (+ Ito control)
# ----------------------------------------------------------------------------


def validate_equilibrium(results):
    print("=" * 78)
    print("PART 1A - VALIDATION: equilibrium at fixed K  ->  sigma-dot = 0")
    print("=" * 78)
    rng = np.random.default_rng(11)
    out_a = {}

    # (i) von Mises, EXACT equilibrium start (numpy vonmises sampler)
    K, T = 2.0, 0.5
    kappa = K / T
    tau = 20.0
    for dt in (0.01, 0.005):
        n_traj, n_steps = 20000, int(round(tau / dt))
        th0 = rng.vonmises(0.0, kappa, size=(n_traj, 1))
        seg = langevin_segment(th0, lambda t: vm_U(t, K), lambda t: vm_gradU(t, K),
                               T, dt, n_steps, 1.0, rng, ito_control=True)
        rate = seg["Q"] / (T * tau)               # per-trajectory sigma-dot_med
        rate_ito = seg["Q_ito"] / (T * tau)
        mean, se = float(np.mean(rate)), float(np.std(rate) / np.sqrt(n_traj))
        mean_i, se_i = float(np.mean(rate_ito)), float(np.std(rate_ito) / np.sqrt(n_traj))
        grad2 = K * K * vm_avg(np.sin(_TH) ** 2, kappa)   # <|grad U|^2> analytic
        ito_pred = grad2 / T                              # CORRECTED SIGN: +
        clos = np.abs(seg["closure"])
        key = f"vm_dt{dt}"
        out_a[key] = {
            "K": K, "T": T, "tau": tau, "dt": dt, "n_traj": n_traj,
            "sigma_dot_mean": mean, "sigma_dot_se": se,
            "zero_within_3se": bool(abs(mean) < 3 * se),
            "sigma_dot_ito_mean": mean_i, "sigma_dot_ito_se": se_i,
            "ito_predicted_rate": ito_pred,
            "ito_rel_dev": mean_i / ito_pred - 1.0,
            "closure_mean_abs": float(np.mean(clos)),
            "closure_max_abs": float(np.max(clos)),
        }
        print(f"  vM(K={K},T={T}) dt={dt}: sigma-dot = {mean:+.5f} +/- {se:.5f} "
              f"(|mean|<3SE: {abs(mean) < 3 * se}); "
              f"ITO control = {mean_i:+.4f} (predicted +<|gradU|^2>/T = {ito_pred:+.4f}, "
              f"rel dev {100 * (mean_i / ito_pred - 1):+.2f}%)")
        print(f"      first-law closure |dU+Q|: mean {np.mean(clos):.2e}, "
              f"max {np.max(clos):.2e}  (per traj over tau={tau})")

    # (ii) ep_toy network, burn-in then measure (pattern 0 inputs clamped)
    T_net, dt = 0.1, 0.01
    tau_burn, tau_meas = 60.0, 20.0
    n_traj = 512
    th0 = np.tile(THETA_INITS[0], (n_traj, 1))
    th0[:, IN_IDX] = INPUTS[0]
    th0[:, FREE_IDX] += 0.5 * rng.standard_normal((n_traj, len(FREE_IDX)))
    u_fn = lambda t: net_U(t, W0, 0.0, None)
    g_fn = lambda t: net_gradU(t, W0, 0.0, None)
    burn = langevin_segment(th0, u_fn, g_fn, T_net, dt,
                            int(tau_burn / dt), FREE_MASK, rng)
    # measure <|grad U|^2> on free coords along the same segment (empirical
    # Ito prediction; measure_fn consumes no rng draws, so the trajectory is
    # unchanged relative to a run without it)
    n_meas_steps = int(tau_meas / dt)
    gsq = lambda t: np.sum((g_fn(t) * FREE_MASK) ** 2, axis=1, keepdims=True)
    seg = langevin_segment(burn["theta"], u_fn, g_fn, T_net, dt,
                           n_meas_steps, FREE_MASK, rng, ito_control=True,
                           measure_fn=gsq, n_meas=n_meas_steps)
    rate = seg["Q"] / (T_net * tau_meas)
    mean, se = float(np.mean(rate)), float(np.std(rate) / np.sqrt(n_traj))
    rate_ito = seg["Q_ito"] / (T_net * tau_meas)
    mean_i = float(np.mean(rate_ito))
    se_i = float(np.std(rate_ito) / np.sqrt(n_traj))
    grad2_emp = float(np.mean(seg["meas"][:, 0]))  # <|grad U|^2>_free, empirical
    ito_pred = grad2_emp / T_net                   # CORRECTED SIGN: +
    clos = np.abs(seg["closure"])
    out_a["network"] = {
        "T": T_net, "dt": dt, "tau_burn": tau_burn, "tau_meas": tau_meas,
        "n_traj": n_traj, "sigma_dot_mean": mean, "sigma_dot_se": se,
        "zero_within_3se": bool(abs(mean) < 3 * se),
        "sigma_dot_ito_mean": mean_i, "sigma_dot_ito_se": se_i,
        "grad2_free_empirical": grad2_emp,
        "ito_predicted_rate": ito_pred,
        "ito_rel_dev": mean_i / ito_pred - 1.0,
        "closure_mean_abs": float(np.mean(clos)),
        "closure_max_abs": float(np.max(clos)),
    }
    print(f"  network(N={N},T={T_net}) after burn-in {tau_burn}: "
          f"sigma-dot = {mean:+.5f} +/- {se:.5f} (|mean|<3SE: {abs(mean) < 3 * se}); "
          f"ITO control = {mean_i:+.3f} (predicted +<|gradU|^2>_free/T = "
          f"{ito_pred:+.3f}, rel dev {100 * (mean_i / ito_pred - 1):+.2f}%)")
    print(f"      closure |dU+Q|: mean {np.mean(clos):.2e}, max {np.max(clos):.2e}")
    results["validation_A_equilibrium"] = out_a


# ----------------------------------------------------------------------------
# PART 1B -- quench with analytic ground truth (von Mises) + dt scaling
# ----------------------------------------------------------------------------


def validate_quench(results):
    print("\n" + "=" * 78)
    print("PART 1B - VALIDATION: quench K1->K2 (von Mises), analytic ground truth")
    print("=" * 78)
    rng = np.random.default_rng(12)
    T, K1, K2 = 0.5, 1.0, 2.0
    k1, k2 = K1 / T, K2 / T
    R1, R2 = vm_avg(np.cos(_TH), k1), vm_avg(np.cos(_TH), k2)
    W_an = -(K2 - K1) * R1
    dU_an = -K2 * R2 + K1 * R1
    Q_an = W_an - dU_an
    dF_an = -T * (vm_lnI0(k2) - vm_lnI0(k1))
    dSsys_an = vm_entropy(k2) - vm_entropy(k1)
    dSmed_an = Q_an / T
    dStot_an = (W_an - dF_an) / T
    print(f"  analytic: <W>={W_an:+.6f}  d<U>={dU_an:+.6f}  <Q>={Q_an:+.6f}  "
          f"dF={dF_an:+.6f}")
    print(f"            dS_med={dSmed_an:+.6f}  dS_sys={dSsys_an:+.6f}  "
          f"dS_tot=(W-dF)/T={dStot_an:+.6f}  (identity check "
          f"{dSmed_an + dSsys_an - dStot_an:+.1e})")

    tau = 40.0
    rows = []
    for dt, n_traj in ((0.02, 20000), (0.01, 20000), (0.005, 20000), (0.0025, 10000)):
        th0 = rng.vonmises(0.0, k1, size=(n_traj, 1))       # exact eq at K1
        W_traj = vm_U(th0, K2) - vm_U(th0, K1)              # quench work
        seg = langevin_segment(th0, lambda t: vm_U(t, K2), lambda t: vm_gradU(t, K2),
                               T, dt, int(round(tau / dt)), 1.0, rng)
        Q = seg["Q"]
        clos = np.abs(seg["closure"])
        # Jarzynski (exact identity for an instantaneous quench)
        jz = np.exp(-W_traj / T)
        jz_mean, jz_se = float(np.mean(jz)), float(np.std(jz) / np.sqrt(n_traj))
        row = {
            "dt": dt, "n_traj": n_traj, "tau_relax": tau,
            "W_mean": float(np.mean(W_traj)),
            "W_se": float(np.std(W_traj) / np.sqrt(n_traj)),
            "Q_mean": float(np.mean(Q)),
            "Q_se": float(np.std(Q) / np.sqrt(n_traj)),
            "dSmed_mean": float(np.mean(Q) / T),
            "dSmed_se": float(np.std(Q) / np.sqrt(n_traj) / T),
            "jarzynski_lhs": jz_mean, "jarzynski_lhs_se": jz_se,
            "jarzynski_rhs": float(np.exp(-dF_an / T)),
            "closure_mean_abs": float(np.mean(clos)),
            "closure_max_abs": float(np.max(clos)),
        }
        row["dSmed_dev_in_se"] = (row["dSmed_mean"] - dSmed_an) / row["dSmed_se"]
        rows.append(row)
        print(f"  dt={dt:<7}: <W>={row['W_mean']:+.4f}({row['W_se']:.4f})  "
              f"<Q>={row['Q_mean']:+.4f}({row['Q_se']:.4f})  "
              f"dS_med={row['dSmed_mean']:+.4f} "
              f"[dev {row['dSmed_dev_in_se']:+.1f} SE]  "
              f"closure mean {row['closure_mean_abs']:.2e} max {row['closure_max_abs']:.2e}")
        print(f"      Jarzynski: <e^-W/T> = {jz_mean:.4f} +/- {jz_se:.4f}  "
              f"vs e^-dF/T = {row['jarzynski_rhs']:.4f}")
    # closure scaling in dt (expect ~ O(dt))
    scal = [(rows[i]["dt"], rows[i]["closure_mean_abs"]) for i in range(len(rows))]
    slopes = [np.log(scal[i][1] / scal[i + 1][1]) / np.log(scal[i][0] / scal[i + 1][0])
              for i in range(len(scal) - 1)]
    print(f"  closure-error scaling: local log-slopes vs dt = "
          f"{['%.2f' % s for s in slopes]}  (O(dt^1) expected ~1)")
    results["validation_B_quench"] = {
        "T": T, "K1": K1, "K2": K2,
        "analytic": {"W": W_an, "dU": dU_an, "Q": Q_an, "dF": dF_an,
                     "dSmed": dSmed_an, "dSsys": dSsys_an, "dStot": dStot_an},
        "runs": rows, "closure_dt_log_slopes": [float(s) for s in slopes],
    }


# ----------------------------------------------------------------------------
# PART 1C -- sampling-noise floor
# ----------------------------------------------------------------------------


def validate_noise_floor(results):
    print("\n" + "=" * 78)
    print("PART 1C - VALIDATION: sampling-noise floor of sigma-dot at equilibrium")
    print("=" * 78)
    rng = np.random.default_rng(13)
    K, T = 2.0, 0.5
    kappa = K / T
    table = []
    print(f"  {'n_traj':>7} {'tau':>6} | {'SE(sigma-dot)':>14} | "
          f"{'SE*sqrt(n_traj*tau)':>20}")
    for n_traj in (100, 1000, 10000):
        for tau in (10.0, 40.0, 160.0):
            dt = 0.02 if tau >= 160.0 else 0.01
            th0 = rng.vonmises(0.0, kappa, size=(n_traj, 1))
            seg = langevin_segment(th0, lambda t: vm_U(t, K),
                                   lambda t: vm_gradU(t, K),
                                   T, dt, int(round(tau / dt)), 1.0, rng)
            rate = seg["Q"] / (T * tau)
            se = float(np.std(rate) / np.sqrt(n_traj))
            mean = float(np.mean(rate))
            table.append({"n_traj": n_traj, "tau": tau, "dt": dt,
                          "sigma_dot_mean": mean, "sigma_dot_se": se,
                          "se_scaled": se * np.sqrt(n_traj * tau)})
            print(f"  {n_traj:>7} {tau:>6.0f} | {se:>14.6f} | "
                  f"{se * np.sqrt(n_traj * tau):>20.4f}")
    results["validation_C_noise_floor"] = {
        "model": f"vM K={K} T={T}", "table": table,
        "note": "SE ~ const/sqrt(n_traj*tau): detectability floor for sigma-dot; "
                "signals below this are unmeasurable at given budget."}


# ----------------------------------------------------------------------------
# PART 2 -- T4 EMPIRICAL SCOPING: finite-T EP training with full bookkeeping
# ----------------------------------------------------------------------------

TRAIN_EPOCHS = 150
TRAIN_BETA = ep_toy.TRAIN_BETA          # 0.1, symmetric nudge
TRAIN_LR = ep_toy.TRAIN_LR              # 0.05
TRAIN_DT = 0.01
N_SETTLE = 1000                          # relaxation steps per segment
N_MEAS = 1000                            # measurement-window steps per segment
T_SWEEP = [0.0, 0.001, 0.003, 0.01, 0.03, 0.1, 0.3]
BLOCK = 10


def train_arm(T, seed):
    """One EP-training arm at temperature T with full thermodynamic ledger.

    Epoch e (e>=1): apply K-update from epoch e-1's gradient estimate
    (recording quench work on the persistent free replicas), then run
    free + two nudged segments (recording heat, loss, dH/dW averages).
    So row e pairs loss[e]-loss[e-1] with row e's work and heat.
    """
    rng = np.random.default_rng(seed)
    W = W0.copy()
    theta = THETA_INITS.copy()
    theta[:, IN_IDX] = INPUTS
    n_steps = N_SETTLE + N_MEAS

    ledger = {k: [] for k in ("loss", "Q_free", "Q_plus", "Q_minus", "W_K",
                              "W_switch", "gnorm2", "closure_max")}
    g_prev = None
    for epoch in range(TRAIN_EPOCHS):
        W_K = 0.0
        if g_prev is not None:
            dW = np.zeros((N, N))
            dW[PI_, PJ_] = -TRAIN_LR * g_prev
            dW[PJ_, PI_] = -TRAIN_LR * g_prev
            U_before = net_U(theta, W, 0.0, None)
            W = W + dW
            W_K = float(np.sum(net_U(theta, W, 0.0, None) - U_before))

        # free phase (persistent replicas, potential H(.;W))
        meas = lambda t: np.concatenate(
            [net_cost(t, TARGETS)[:, None], net_dHdW(t)], axis=1)
        seg_f = langevin_segment(theta, lambda t: net_U(t, W, 0.0, None),
                                 lambda t: net_gradU(t, W, 0.0, None),
                                 T, TRAIN_DT, n_steps, FREE_MASK, rng,
                                 measure_fn=meas, n_meas=N_MEAS)
        theta = seg_f["theta"]
        loss = float(np.mean(seg_f["meas"][:, 0]))
        clos = [float(np.max(np.abs(seg_f["closure"])))]

        # nudged phases: clone free end state, switch on beta*C (switch work),
        # settle + measure under H + s*beta*C
        avg_dHdW = {}
        W_sw = 0.0
        for s in (+1.0, -1.0):
            b = s * TRAIN_BETA
            W_sw += float(np.sum(b * net_cost(theta, TARGETS)))
            seg_n = langevin_segment(theta.copy(),
                                     lambda t: net_U(t, W, b, TARGETS),
                                     lambda t: net_gradU(t, W, b, TARGETS),
                                     T, TRAIN_DT, n_steps, FREE_MASK, rng,
                                     measure_fn=lambda t: net_dHdW(t),
                                     n_meas=N_MEAS)
            avg_dHdW[s] = seg_n["meas"]                       # (P, n_pairs)
            clos.append(float(np.max(np.abs(seg_n["closure"]))))
            if s > 0:
                Q_plus = float(np.sum(seg_n["Q"]))
            else:
                Q_minus = float(np.sum(seg_n["Q"]))

        g_pat = (avg_dHdW[+1.0] - avg_dHdW[-1.0]) / (2.0 * TRAIN_BETA)
        g_prev = np.mean(g_pat, axis=0)                        # batch mean

        ledger["loss"].append(loss)
        ledger["Q_free"].append(float(np.sum(seg_f["Q"])))
        ledger["Q_plus"].append(Q_plus)
        ledger["Q_minus"].append(Q_minus)
        ledger["W_K"].append(W_K)
        ledger["W_switch"].append(W_sw)
        ledger["gnorm2"].append(float(np.dot(g_prev, g_prev)))
        ledger["closure_max"].append(max(clos))
    return ledger


def scoping(results):
    print("\n" + "=" * 78)
    print("PART 2 - T4 EMPIRICAL SCOPING (EXPLORATORY): EP training at finite T")
    print("=" * 78)
    print(f"  task = exact ep_toy instance (seed {ep_toy.SEED}); epochs "
          f"{TRAIN_EPOCHS}, beta {TRAIN_BETA} sym, lr {TRAIN_LR}, dt {TRAIN_DT}, "
          f"{N_SETTLE}+{N_MEAS} steps/segment")
    print("  NOTE: this is scoping for T4, NOT a test of a stated inequality "
          "(T4's precise form is unproven).\n")
    arms = {}
    for i, T in enumerate(T_SWEEP):
        t0 = time.time()
        led = train_arm(T, seed=1000 + i)
        loss = np.array(led["loss"])
        Q_tot = (np.array(led["Q_free"]) + np.array(led["Q_plus"])
                 + np.array(led["Q_minus"]))
        # per-epoch pairing (row e pairs loss[e]-loss[e-1] with row e Q/W):
        dL = np.diff(loss)                                   # loss[e]-loss[e-1]
        Q_pair = Q_tot[1:]
        # 10-epoch blocks
        nb = (TRAIN_EPOCHS - 1) // BLOCK
        blocks = []
        for b in range(nb):
            lo, hi = b * BLOCK, min((b + 1) * BLOCK, TRAIN_EPOCHS - 1)
            descent = float(loss[lo] - loss[hi])              # -Delta L
            q_blk = float(np.sum(Q_pair[lo:hi]))
            blocks.append({"epochs": [lo, hi], "neg_dL": descent,
                           "Q_diss": q_blk,
                           "ratio": descent / q_blk if q_blk > 0 else None})
        tot_descent = float(loss[0] - loss[-1])
        tot_Q = float(np.sum(Q_pair))
        eta = tot_descent / tot_Q if tot_Q > 0 else float("nan")
        pos = [b["ratio"] for b in blocks if b["ratio"] is not None
               and b["neg_dL"] > 0]
        arms[str(T)] = {
            "T": T, "loss_initial": float(loss[0]), "loss_final": float(loss[-1]),
            "learning_survives": bool(loss[-1] < 0.5 * loss[0]),
            "total_descent": tot_descent, "total_Q_diss": tot_Q,
            "total_dSmed": tot_Q / T if T > 0 else None,
            "eta_cumulative": eta,
            "max_block_ratio": max(pos) if pos else None,
            "Q_split": {"free": float(np.sum(led["Q_free"][1:])),
                        "nudged": float(np.sum(led["Q_plus"][1:])
                                        + np.sum(led["Q_minus"][1:]))},
            "W_K_total": float(np.sum(led["W_K"])),
            "W_switch_total": float(np.sum(led["W_switch"][1:])),
            "closure_max": float(np.max(led["closure_max"])),
            "blocks": blocks,
            "ledger": {k: [float(x) for x in v] for k, v in led.items()},
        }
        a = arms[str(T)]
        print(f"  T={T:<6}: loss {a['loss_initial']:.4f} -> {a['loss_final']:.4f} "
              f"({'LEARNS' if a['learning_survives'] else 'FAILS'})  "
              f"Q_diss={a['total_Q_diss']:.3f}  eta=-dL/Q={a['eta_cumulative']:.4f}  "
              f"max-block-ratio={a['max_block_ratio'] if a['max_block_ratio'] is None else round(a['max_block_ratio'], 4)}  "
              f"closure_max={a['closure_max']:.2e}  [{time.time() - t0:.0f}s]")
    results["scoping_T4"] = {
        "label": "EXPLORATORY — scoping for T4, not a test of a stated inequality",
        "config": {"epochs": TRAIN_EPOCHS, "beta": TRAIN_BETA, "lr": TRAIN_LR,
                   "dt": TRAIN_DT, "n_settle": N_SETTLE, "n_meas": N_MEAS,
                   "T_sweep": T_SWEEP, "block": BLOCK,
                   "pairing": "row e pairs loss[e]-loss[e-1] with epoch-e "
                              "work+heat (K-update applied at epoch start)"},
        "arms": arms,
    }


# ----------------------------------------------------------------------------
# PART 3 -- VERDICTS (explicit PASS/FAIL gates on the instrument validation)
# ----------------------------------------------------------------------------

# first-law gate: per-segment mean |dU + Q| <= CLOSURE_TOL * dt * tau.
# Measured margins ~3-4x (vM dt=0.01: 3.4e-3 vs 1.0e-2); a left-point-scored
# heat would violate it by ~1.7e3x (residual ~ <|gradU|^2>*tau ~ 17 vs 1e-2),
# so the gate discriminates the convention, not just numerics.
CLOSURE_TOL = 0.05
# Ito gate: RELATIVE, not pure-SE -- at n_traj = 2e4 the Ito estimator
# resolves its own O(dt) Euler-Maruyama stationary bias (measured +0.77% at
# dt=0.01, +0.43% at dt=0.005, i.e. ~10-18 SE), so the honest gate is 2%
# relative (covers the O(dt) bias with margin; a sign error is off by 200%).
ITO_REL_TOL = 0.02


def verdicts(results):
    print("\n" + "=" * 78)
    print("VERDICTS (instrument validation, Part 1; Part 2 scoping carries no verdict)")
    print("=" * 78)
    A = results["validation_A_equilibrium"]
    B = results["validation_B_quench"]
    eq_keys = ["vm_dt0.01", "vm_dt0.005", "network"]

    v1 = all(A[k]["zero_within_3se"] for k in eq_keys)
    d1 = "; ".join(f"{k}: {A[k]['sigma_dot_mean']:+.5f}+/-{A[k]['sigma_dot_se']:.5f}"
                   for k in eq_keys)

    segs = [(k, A[k]["closure_mean_abs"], A[k]["dt"],
             A[k]["tau"] if "tau" in A[k] else A[k]["tau_meas"]) for k in eq_keys]
    segs += [(f"quench_dt{r['dt']}", r["closure_mean_abs"], r["dt"], r["tau_relax"])
             for r in B["runs"]]
    v2a = all(c <= CLOSURE_TOL * dt * tau for _, c, dt, tau in segs)
    slopes = B["closure_dt_log_slopes"]
    v2b = all(0.7 <= s <= 1.3 for s in slopes)
    v2 = v2a and v2b
    worst = max(segs, key=lambda s: s[1] / (CLOSURE_TOL * s[2] * s[3]))
    d2 = (f"worst segment {worst[0]}: mean|dU+Q| {worst[1]:.2e} vs tol "
          f"{CLOSURE_TOL * worst[2] * worst[3]:.2e}; O(dt) log-slopes "
          f"{['%.2f' % s for s in slopes]}")

    devs = [r["dSmed_dev_in_se"] for r in B["runs"]]
    v3 = all(abs(d) <= 3.0 for d in devs)
    d3 = f"dS_med deviations {['%+.2f' % d for d in devs]} SE (gate |dev| <= 3)"

    jz = [(r["jarzynski_lhs"], r["jarzynski_lhs_se"], r["jarzynski_rhs"])
          for r in B["runs"]]
    v4 = all(abs(l - r) <= 3.0 * s for l, s, r in jz)
    d4 = "; ".join(f"dt={r['dt']}: {l:.4f}+/-{s:.4f} vs {rr:.4f}"
                   for r, (l, s, rr) in zip(B["runs"], jz))

    v5 = all(A[k]["sigma_dot_ito_mean"] > 0
             and abs(A[k]["ito_rel_dev"]) <= ITO_REL_TOL for k in eq_keys)
    d5 = "; ".join(f"{k}: {A[k]['sigma_dot_ito_mean']:+.4f} vs pred "
                   f"{A[k]['ito_predicted_rate']:+.4f} ({100 * A[k]['ito_rel_dev']:+.2f}%)"
                   for k in eq_keys)

    vd = {
        "V1_equilibrium_sigma_dot_zero_within_3SE": bool(v1),
        "V1_detail": d1,
        "V2_first_law_closure_O_dt": bool(v2),
        "V2_detail": d2,
        "V3_quench_dSmed_matches_analytic_within_3SE": bool(v3),
        "V3_detail": d3,
        "V4_jarzynski_within_3SE": bool(v4),
        "V4_detail": d4,
        "V5_ito_control_matches_corrected_plus_grad2_over_T": bool(v5),
        "V5_detail": d5,
    }
    for k, v in vd.items():
        if k.endswith("_detail"):
            print(f"      {v}")
        else:
            print(f"  [{'PASS' if v else 'FAIL'}] {k}")
    results["verdicts"] = vd
    all_pass = all(v for k, v in vd.items() if not k.endswith("_detail"))
    print(f"\n  OVERALL: {'ALL PASS (exit 0)' if all_pass else 'FAIL (exit 1)'}")
    return all_pass


# ----------------------------------------------------------------------------
def main():
    t0 = time.time()
    results = {"instrument": {
        "dynamics": "overdamped Langevin, unit mobility, Euler-Maruyama",
        "heat_convention": "Q>0 = dissipated INTO bath; dQ = -gradU(midpoint).dtheta "
                           "(Stratonovich midpoint rule); dU = dW - dQ",
        "entropy": "dS_med = dQ/T (medium/bath EP; system Shannon entropy NOT "
                   "estimated at trajectory level — see doc for scope)",
    }}

    # cross-check that we regenerated the exact ep_toy task
    th, _, ok = ep_toy.settle(W0, np.concatenate([INPUTS[0],
                              THETA_INITS[0][ep_toy.N_IN:]]), 0.0, TARGETS[0])
    ev = np.linalg.eigvalsh(ep_toy.hessian_free(W0, th, 0.0, TARGETS[0]))
    ref_path = os.path.join(HERE, "ep_toy_results.json")
    task_check = {"settled_min_eig": float(ev[0])}
    if os.path.exists(ref_path):
        ref = json.load(open(ref_path))["hessian_min_eigs_clamped"][0]
        task_check["ep_toy_reference"] = ref
        task_check["match"] = bool(abs(ev[0] - ref) < 1e-9)
        print(f"task-identity check: pattern-0 Hessian min-eig {ev[0]:.12f} vs "
              f"ep_toy stored {ref:.12f} -> match={task_check['match']}\n")
    results["task_identity_check"] = task_check

    validate_equilibrium(results)
    validate_quench(results)
    validate_noise_floor(results)
    scoping(results)
    all_pass = verdicts(results)

    results["runtime_seconds"] = round(time.time() - t0, 1)
    out = os.path.join(HERE, "sigma_dot_results.json")
    with open(out, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nresults written to {out} ({results['runtime_seconds']} s)")
    sys.exit(0 if all_pass else 1)


if __name__ == "__main__":
    main()
