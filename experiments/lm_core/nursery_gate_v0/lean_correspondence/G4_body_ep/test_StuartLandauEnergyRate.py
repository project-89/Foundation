#!/usr/bin/env python3
# ---- G4_body_ep Lean<->organism correspondence suite: common header (inlined into every test_<Module>.py) ----
# Runs the ORGANISM'S OWN CODE (the repository's organism code, never written) and compares with the Lean statement, computed independently.
# Run:  OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
#       <venv python> test_<Module>.py
# Exit code 0 whenever the run completes (verdicts are compared against expected_verdicts.json by ../run_all.py), nonzero on a crash. Last stdout line: one-line JSON summary.
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
import sys  # noqa: E402
sys.dont_write_bytecode = True
import json, math, time, dataclasses  # noqa: E401,E402

HERE = os.path.dirname(os.path.abspath(__file__))
import pathlib  # noqa: E402
SNAP = os.environ.get("FOUNDATION_REPO") or str(pathlib.Path(__file__).resolve().parents[5])   # repo root of this checkout (never written); this suite lives in <nursery>/lean_correspondence/<group>/
ND = os.environ.get("NURSERY_SNAPSHOT") or SNAP + "/experiments/lm_core/nursery_gate_v0"
# same path convention as v09/gate_v013.py, w1/smoke_w1.py and the v09 probes (module dir, then the package root)
sys.path[:0] = [ND + "/v09", ND + "/w1", ND]

import numpy as np  # noqa: E402

T0_WALL = time.time()
ROWS = []
GROUP = "G4_body_ep"


def jf(x):
    """JSON-safe float formatting."""
    if isinstance(x, (np.floating, float)):
        return float(x)
    if isinstance(x, (np.integer, int)):
        return int(x)
    if isinstance(x, (np.bool_, bool)):
        return bool(x)
    return x


def add_row(module, lean_decls, organism_symbols, check, verdict, lean_prediction, organism_output, tolerance,
            test_file, hypothesis_gaps, notes):
    assert verdict in ("MATCH", "PARTIAL", "MISMATCH", "NOT_IMPLEMENTED", "NOT_TESTABLE"), verdict
    r = dict(lean_module=module, lean_decls=list(lean_decls), organism_symbols=list(organism_symbols), check=check,
             verdict=verdict, lean_prediction=str(lean_prediction), organism_output=str(organism_output),
             tolerance=str(tolerance), test_file=test_file, hypothesis_gaps=str(hypothesis_gaps), notes=str(notes))
    ROWS.append(r)
    print(f"[{verdict:15s}] {module}: {check}", flush=True)
    print(f"      lean : {lean_prediction}", flush=True)
    print(f"      organ: {organism_output}", flush=True)
    return r


def finish(module, test_file):
    """Write rows_<module>.json next to the script, print the one-line JSON summary last, set the exit code."""
    try:
        with open(os.path.join(HERE, f"rows_{module}.json"), "w") as f:
            json.dump(ROWS, f, indent=1)
    except OSError as e:  # read-only checkout: not fatal
        print("(could not write rows json:", e, ")")
    verdicts = [r["verdict"] for r in ROWS]
    vs = set(verdicts)
    if "MISMATCH" in vs:
        overall = "MISMATCH"
    elif vs == {"MATCH"}:
        overall = "MATCH"
    elif vs == {"NOT_IMPLEMENTED"}:
        overall = "NOT_IMPLEMENTED"
    elif vs == {"NOT_TESTABLE"}:
        overall = "NOT_TESTABLE"
    elif not vs:
        overall = "NOT_TESTABLE"
    else:
        overall = "PARTIAL"                      # a mixture of MATCH / PARTIAL / NOT_IMPLEMENTED / NOT_TESTABLE rows
    summary = dict(group=GROUP, module=module, test_file=test_file, overall=overall, seconds=round(time.time() - T0_WALL, 1),
                   rows=[dict(check=r["check"], verdict=r["verdict"]) for r in ROWS])
    print(json.dumps(summary, separators=(",", ":")), flush=True)
    sys.exit(0)


# ---------------------------------------------------------------------------------------------------------------
# organism imports (the organism's own code)
import organism_w1 as ow  # noqa: E402   (w1/organism_w1.py: fast_drift, langevin, decode, init_state, Organism)
v05 = ow.v05                              # v05/organism.py (energy, drift, project, pair_moments, ...)
P_, L_ = ow.P, ow.L


def make_body_org(body_kw=None, phys_kw=None, T=None, structure_seed=(101, 101), rng_seed=(101, 202, 0, 0), C=None,
                  mask=None, triad=False, t_cap=0.5):
    """An organism_w1.Organism built by the organism's own constructor (Organism.grow), optionally overriding C/mask."""
    body = ow.Body(**(body_kw or {}))
    phys = dataclasses.replace(v05.Physics(), **(phys_kw or {}))
    org = ow.Organism.grow(body, list(structure_seed), list(rng_seed), triad=triad, t_cap=t_cap, phys=phys)
    if C is not None:
        org.C = np.array(C, dtype=np.complex128)
    if mask is not None:
        org.mask = np.array(mask, dtype=bool)
    return org


def onehot_of(org):
    b = org.body
    modidx = b.module_index()
    return np.stack([(modidx == m).astype(float) for m in range(b.modules)], axis=1)


def organism_force(org, w, cue=None, mask=None, target=None, nudge=0.0, mu_extra=None, strict=True):
    """The organism's OWN deterministic force F(w) = dw/dt: one noise-free Euler step of organism_w1.langevin
    (Physics.T = 0 turns the sqrt(2 T dt) noise off), F = (w1 - w0)/dt. Includes Landau, C, inhibition, triadic organ,
    clamp drive, nudge drive and mu_extra exactly as the organism applies them."""
    o0 = dataclasses.replace(org, phys=dataclasses.replace(org.phys, T=0.0))
    w = np.atleast_2d(np.asarray(w, dtype=np.complex128))
    if cue is not None:
        cue = np.atleast_2d(cue)
        mask = np.atleast_2d(mask)
    w1, _ = ow.langevin(w, o0, np.random.default_rng(1101), 1, cue, mask, target, nudge, mu_extra=mu_extra)
    if strict:
        assert np.all(np.abs(w1) < org.phys.amp_max * (1 - 1e-9)), "amplitude guard would bind: pick a smaller state"
    return (w1 - w) / org.phys.dt


def organism_energy(org, w, drive=None):
    """The organism's own energy v05.energy (Landau + Hermitian coupling + inhibition); drive energy added separately."""
    b = org.body
    mu, g, s = v05.mu_g_vectors(b)
    H = v05.energy(np.atleast_2d(w), org.C, mu, g, s, b.lam, b.module_index(), b.modules)
    return H


# ---------------------------------------------------------------------------------------------------------------
# Lean statements, re-implemented INDEPENDENTLY from the Lean source text (Foundation/Rung0_Substrate/*.lean)
def lean_kuramotoEnergy(K, phi):
    """Kuramoto.lean: kuramotoEnergy K phi = - sum_i sum_j K i j * cos (phi i - phi j)."""
    d = phi[:, None] - phi[None, :]
    return -float(np.sum(K * np.cos(d)))


def lean_kuramotoGrad(K, phi):
    """Kuramoto.lean: kuramotoGrad K phi = sum_i sum_j (K i j * sin (phi i - phi j)) * (e_i - e_j)   (vector form)."""
    n = len(phi)
    g = np.zeros(n)
    for i in range(n):
        for j in range(n):
            c = K[i, j] * math.sin(phi[i] - phi[j])
            g[i] += c
            g[j] -= c
    return g


def lean_symPart(K):
    return (K + K.T) / 2.0


def lean_antisymPart(K):
    return (K - K.T) / 2.0


def lean_phaseDrift(K, a, phi):
    """Spine.phaseDrift K s k = - sum_j (K k j + K j k) a_k a_j sin(phi_k - phi_j)  (all k)."""
    n = len(phi)
    out = np.zeros(n)
    for k in range(n):
        out[k] = -sum((K[k, j] + K[j, k]) * a[k] * a[j] * math.sin(phi[k] - phi[j]) for j in range(n))
    return out


def lean_canonPhaseFlow(K, omega, d, a, phi):
    """Spine.canonPhaseFlow K omega d s i = omega_i + sum_j K i j a_i a_j sin(phi_j - phi_i) + d_i."""
    n = len(phi)
    out = np.zeros(n)
    for i in range(n):
        out[i] = omega[i] + sum(K[i, j] * a[i] * a[j] * math.sin(phi[j] - phi[i]) for j in range(n)) + d[i]
    return out


def lean_directPhaseComponent(K, phi):
    """NonreciprocalFlow.directPhaseComponent K i phi = sum_j K i j * sin (phi j - phi i)."""
    n = len(phi)
    return np.array([sum(K[i, j] * math.sin(phi[j] - phi[i]) for j in range(n)) for i in range(n)])


def phase_component(w, f):
    """Phase velocity of a complex unit under force f: theta_dot = Im(conj(w) f) / |w|^2."""
    return np.imag(np.conj(w) * f) / np.abs(w) ** 2


def rand_sym(n, rng, scale=1.0, zero_diag=True):
    A = rng.standard_normal((n, n)) * scale
    A = (A + A.T) / 2
    if zero_diag:
        np.fill_diagonal(A, 0.0)
    return A


def rel(a, b):
    a, b = np.asarray(a), np.asarray(b)
    return float(np.max(np.abs(a - b)) / max(1e-300, float(np.max(np.abs(b)))))

MODULE = "StuartLandauEnergyRate"
TEST_FILE = "test_StuartLandauEnergyRate.py"
"""StuartLandauEnergyRate.lean (LMFORMAL-0021): instantaneous residual energy rate.
  slPotentialGrad_inner_slFlow:  <grad Phi, F> = -||grad Phi||^2 + slResidualPower
  slPotential_slFlow_hasDerivAt: d/dt Phi(traj) = -||grad Phi||^2 + residual power along a trajectory matching the field
  abs_slResidualPower_le (Cauchy-Schwarz), slFlow_rate_nonpositive_of_residualPower_le.
Organism: organism_w1.langevin run noise-free (Physics.T = 0) as the trajectory generator; Lean objects from the Lean text."""
# ---------------------------------------------------------------------------------------------------------------------------
# Stuart-Landau objects of StuartLandauReciprocalCLR.lean / EnergyRate / NoPotential, re-implemented from the Lean text.
# SLState n = EuclideanSpace R (Fin n x Fin 2): here an (n, 2) real array z[i] = (x_i, y_i).
def sl_normsq(z):
    return z[:, 0] ** 2 + z[:, 1] ** 2                                         # slNormSq


def sl_J(z):
    return np.stack([-z[:, 1], z[:, 0]], axis=1)                              # slJ: J(x, y) = (-y, x)


def sl_rotationResidual(omega, c, z):
    return (omega - c * sl_normsq(z))[:, None] * sl_J(z)                      # rotationResidual


def sl_directedDiffusiveResidual(K, z):
    A = lean_antisymPart(K)
    return np.stack([A @ z[:, a] - A.sum(axis=1) * z[:, a] for a in range(2)], axis=1)   # sum_j A_ij (z_j - z_i)


def sl_flow(mu, omega, c, K, z):
    """slFlow: (mu_i - |z_i|^2) z_i + (omega_i - c_i |z_i|^2) J z_i + sum_j K_ij (z_j - z_i)  (K_ij oriented j -> i)."""
    diff = np.stack([K @ z[:, a] - K.sum(axis=1) * z[:, a] for a in range(2)], axis=1)
    return (mu - sl_normsq(z))[:, None] * z + sl_rotationResidual(omega, c, z) + diff


def sl_radialGradient(mu, z):
    return (sl_normsq(z) - mu)[:, None] * z                                   # slRadialGradient


def sl_couplingGradient(K, z):
    S = lean_symPart(K)
    return np.stack([S.sum(axis=1) * z[:, a] - S @ z[:, a] for a in range(2)], axis=1)   # sum_j symPart_ij (z_i - z_j)


def sl_potentialGrad(mu, K, z):
    return sl_radialGradient(mu, z) + sl_couplingGradient(K, z)               # slPotentialGrad


def sl_potential(mu, K, z):
    """slPotential: sum_i (|z_i|^4/4 - mu_i |z_i|^2/2) + (1/4) sum_ij K_ij |z_i - z_j|^2   (exact ordered-pair 1/4)."""
    ns = sl_normsq(z)
    rad = float(np.sum(ns ** 2 / 4.0 - mu * ns / 2.0))
    d2 = ((z[:, None, :] - z[None, :, :]) ** 2).sum(axis=2)
    return rad + 0.25 * float(np.sum(K * d2))


def sl_residual(omega, c, K, z):
    return sl_rotationResidual(omega, c, z) + sl_directedDiffusiveResidual(K, z)   # slResidual


def to_z(w):
    w = np.asarray(w).reshape(-1)
    return np.stack([w.real, w.imag], axis=1)


def from_z(z):
    return z[:, 0] + 1j * z[:, 1]


rng = np.random.default_rng(1106)
N = 32
org = make_body_org(body_kw=dict(n_hidden=0, modules=1))
mu_org = v05.mu_g_vectors(org.body)[0]
zero = np.zeros(N)


def inner(a, b):
    return float(np.sum(a * b))


def norm(a):
    return float(np.sqrt(np.sum(a * a)))


# ---- Row 1. pointwise identity with the organism's flow (symmetric slice: residual power 0; directed slice: exact residual) --------
rows = []
for kind in ("symmetric", "directed"):
    worst_id, worst_cs, worst_res = 0.0, 0.0, 0.0
    for trial in range(20):
        if kind == "symmetric":
            K = rand_sym(N, rng, scale=0.5)
        else:
            K = rng.standard_normal((N, N)) * 0.5
            np.fill_diagonal(K, 0.0)
        o = dataclasses.replace(org, C=K.astype(np.complex128))
        w = (rng.uniform(0.4, 1.8, N) * np.exp(1j * rng.uniform(-np.pi, np.pi, N)))[None, :]
        z = to_z(w)
        F = to_z(organism_force(o, w)[0])
        mu_eff = mu_org + K.sum(axis=1)
        gradPhi = sl_potentialGrad(mu_eff, K, z)
        resid = sl_residual(zero, zero, K, z)                          # slResidual (omega = c = 0)
        power = inner(gradPhi, resid)                                  # slResidualPower
        lhs = inner(gradPhi, F)
        rhs = -norm(gradPhi) ** 2 + power
        worst_id = max(worst_id, abs(lhs - rhs) / max(1.0, abs(lhs)))
        worst_cs = max(worst_cs, abs(power) - norm(gradPhi) * norm(resid))      # abs_slResidualPower_le: must be <= 0
        worst_res = max(worst_res, abs(power))
    rows.append((kind, worst_id, worst_cs, worst_res))
ok1 = all(r[1] < 1e-12 and r[2] <= 1e-12 for r in rows) and rows[0][3] < 1e-12 and rows[1][3] > 1e-2
add_row(MODULE, ["slPotentialGrad_inner_slFlow", "abs_slResidualPower_le", "slFlow_rate_nonpositive_of_residualPower_le"],
        ["organism_w1.fast_drift", "organism_w1.langevin (T=0 step)"],
        "<grad Phi, F> = -||grad Phi||^2 + residual power, pointwise, with |residual power| <= ||grad Phi|| ||residual||",
        "MATCH" if ok1 else "MISMATCH",
        "organism symmetric slice: residual power 0 so <grad Phi, F> = -||grad Phi||^2; raw directed slice: exact residual power term",
        "; ".join(f"{k}: max rel. identity err {a:.1e}, Cauchy-Schwarz slack violation {b:.1e}, max |residual power| {c:.2e}" for k, a, b, c in rows) + " (20 random states each, N=32)",
        "1e-12 relative",
        TEST_FILE,
        "Real K, omega = c = 0 (the candidate has no rotation or nonisochrony), quartic radial potential (P/L units). Complex Hermitian C, "
        "inhibition and the triadic organ are outside these Lean definitions; the general first-law identity for them is checked in test_AmplitudeJointCoherenceAscent.py.",
        "In the candidate the directed residual is identically zero (Hermitian projection), so the instantaneous energy rate equals minus the "
        "squared gradient norm: the organism's settle is a pure descent, which is the premise EP needs.")

# ---- Row 2. along the organism's own trajectory: dPhi/dt = -||grad Phi||^2 (symmetric) / + residual power (directed) --------------
def traj_check(K, steps=300, dt=1e-4):
    o = make_body_org(body_kw=dict(n_hidden=0, modules=1), phys_kw=dict(dt=dt, T=0.0))
    o.C = K.astype(np.complex128)
    mu_eff = mu_org + K.sum(axis=1)
    w = (rng.uniform(0.4, 1.8, N) * np.exp(1j * rng.uniform(-np.pi, np.pi, N)))[None, :]
    errs, rate_list = [], []
    for _ in range(steps):
        w_next, _t = ow.langevin(w, o, np.random.default_rng(1106), 1)                       # the organism's own step
        z0, z1 = to_z(w), to_z(w_next)
        dPhi = (sl_potential(mu_eff, K, z1) - sl_potential(mu_eff, K, z0)) / dt
        zm = 0.5 * (z0 + z1)
        gradm = sl_potentialGrad(mu_eff, K, zm)
        Fm = sl_flow(mu_eff, zero, zero, K, zm)
        pred = inner(gradm, Fm)                                                              # <grad, F> at the midpoint
        rate_list.append((dPhi, pred, -norm(gradm) ** 2))
        errs.append(abs(dPhi - pred) / max(1e-12, abs(pred)))
        w = w_next
    return float(np.max(errs)), rate_list


Ks = rand_sym(N, rng, scale=0.5)
err_s, rl_s = traj_check(Ks)
Kd = rng.standard_normal((N, N)) * 0.5
np.fill_diagonal(Kd, 0.0)
err_d, rl_d = traj_check(Kd)
monot = all(r[0] <= 1e-10 for r in rl_s)
sym_gap = max(abs(r[1] - r[2]) / max(1e-12, abs(r[2])) for r in rl_s)
max_pos_dir = max(r[0] for r in rl_d)
ok2 = err_s < 1e-3 and err_d < 1e-3 and monot and sym_gap < 1e-3
add_row(MODULE, ["slPotential_slFlow_hasDerivAt", "slPotentialGrad_inner_slFlow"], ["organism_w1.langevin (T=0, dt=1e-4)"],
        "Along a trajectory matching the field, dPhi/dt = <grad Phi, F> = -||grad Phi||^2 + residual power (instantaneous only)",
        "MATCH" if ok2 else "MISMATCH",
        "finite-difference dPhi/dt of the organism's own steps equals <grad Phi, F> at the step midpoint; symmetric slice: equals -||grad Phi||^2 and Phi never rises",
        f"300 organism steps (dt=1e-4): max rel. |dPhi/dt - <grad,F>| = {err_s:.1e} (symmetric), {err_d:.1e} (directed); symmetric slice monotone non-increasing: {monot}; "
        f"|<grad,F> - (-||grad||^2)|/||grad||^2 = {sym_gap:.1e}; directed slice max dPhi/dt = {max_pos_dir:+.3f} "
        f"({'rises' if max_pos_dir > 0 else 'does not rise'} on this trajectory)",
        "1e-3 relative (Euler step error O(dt) in the midpoint rule; dt=1e-4)",
        TEST_FILE,
        "Instantaneous statement only (Lean scope: no sustained descent, stability or convergence); the 300-step window is a spot check, not a convergence claim.",
        "On the organism's slice (symmetric, omega = c = 0) the Lean rate is a strict Lyapunov descent along the T=0 settle.")

# ---- Row 3. the Lean sufficient condition (implication) and, if one exists, an energy-RISING directed state ------------------
# (a) the Lean implication residualPower <= ||grad||^2 => <grad,F> <= 0 on many random directed states of the full organism-size system
n_checked, n_applicable, worst_violation = 0, 0, 0.0
for trial in range(300):
    Kx = rng.standard_normal((N, N)) * 2.0
    np.fill_diagonal(Kx, 0.0)
    w = (rng.uniform(0.4, 1.8, N) * np.exp(1j * rng.uniform(-np.pi, np.pi, N)))[None, :]
    z = to_z(w)
    mu_eff = mu_org + Kx.sum(axis=1)
    gradPhi = sl_potentialGrad(mu_eff, Kx, z)
    power = inner(gradPhi, sl_residual(zero, zero, Kx, z))
    rate = inner(gradPhi, sl_flow(mu_eff, zero, zero, Kx, z))
    n_checked += 1
    if power <= norm(gradPhi) ** 2:
        n_applicable += 1
        worst_violation = max(worst_violation, rate)                   # must be <= 0
# (b) search for a state where the directed residual makes the energy RISE (hill climb on the rate in a 4-site subsystem,
#     then evaluate the same state through the organism: the 4 sites embedded in the 32-unit body, the rest at the fixed point |z|=1)
n4 = 4
K4 = np.array([[0, 3.0, 0, 0], [-3.0, 0, 3.0, 0], [0, -3.0, 0, 3.0], [3.0, 0, -3.0, 0]])   # strongly directed ring
mu4 = np.ones(n4)
def rate4(z4):
    mu_e = mu4 + K4.sum(axis=1)
    g = sl_potentialGrad(mu_e, K4, z4)
    return float(np.sum(g * sl_flow(mu_e, np.zeros(n4), np.zeros(n4), K4, z4)))
best_z, best_r = None, -1e9
for restart in range(30):
    z4 = rng.standard_normal((n4, 2)) * rng.uniform(0.2, 2.0)
    r4 = rate4(z4)
    step = 0.3
    for it in range(400):
        cand = z4 + step * rng.standard_normal(z4.shape)
        rc = rate4(cand)
        if rc > r4:
            z4, r4 = cand, rc
        else:
            step *= 0.995
    if r4 > best_r:
        best_z, best_r = z4.copy(), r4
rate_org = None
if best_r > 0:
    Kemb = np.zeros((N, N))
    Kemb[:n4, :n4] = K4
    zemb = np.stack([np.cos(np.linspace(0, 6, N)), np.sin(np.linspace(0, 6, N))], axis=1)      # |z| = 1: radial fixed point
    zemb[:n4] = best_z
    o = dataclasses.replace(org, C=Kemb.astype(np.complex128))
    Fz = to_z(organism_force(o, from_z(zemb)[None, :])[0])
    mu_e = mu_org + Kemb.sum(axis=1)
    rate_org = inner(sl_potentialGrad(mu_e, Kemb, zemb), Fz)
ok3 = worst_violation <= 1e-9 and n_applicable > 0 and (rate_org is None or abs(rate_org - best_r) < 1e-8)
add_row(MODULE, ["slFlow_rate_nonpositive_of_residualPower_le", "abs_slResidualPower_le"], ["organism_w1.fast_drift (raw directed C)"],
        "residualPower <= ||grad||^2 implies <grad Phi, F> <= 0 (sufficient condition); nothing is claimed beyond it (no sustained descent)",
        "MATCH" if ok3 else "MISMATCH",
        "implication holds on every applicable random directed state; the energy may rise outside the condition",
        f"implication held on {n_applicable}/{n_checked} applicable random states (worst rate {worst_violation:+.1e}); hill-climb on a strongly directed 4-ring: "
        + (f"max rate found {best_r:+.2f} > 0 (energy rises), organism raw flow on the same embedded state gives {rate_org:+.2f}" if best_r > 0
           else f"no rising state found (best rate {best_r:+.2e})"),
        "1e-9",
        TEST_FILE,
        "The rising state is reachable only by feeding the organism a non-Hermitian C, which its write path projects away; the claim 'the energy can rise' is "
        "an existence fact about the Lean field, not asserted by the Lean file itself.",
        "Illustrates why the guard matters: a non-reciprocal organism would not be a Lyapunov system, and EP (an equilibrium identity) would have no ensemble to speak about.")

finish(MODULE, TEST_FILE)
