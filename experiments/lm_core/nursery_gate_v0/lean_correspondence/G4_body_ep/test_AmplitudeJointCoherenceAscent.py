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

MODULE = "AmplitudeJointCoherenceAscent"
TEST_FILE = "test_AmplitudeJointCoherenceAscent.py"
"""AmplitudeJointCoherenceAscent.lean: the driven "first law" for amplitude-phase (Stuart-Landau) units.
  sl_driven_dissipation: for E = sum V(rho_i) - sum_e k_e (x_s x_d + y_s y_d) - sum_i (x_i ux_i + y_i uy_i) on the flow x_dot = -dE/dx, y_dot = -dE/dy
     d/dt [E + sum U] = -sum (dE/dx)^2 - sum (dE/dy)^2 - sum_e mob (U' - ampAlign)^2 - sum_i (x_i ux_dot + y_i uy_dot)
  driven_joint_balance / autonomous_joint_dissipation / driven_joint_integral_balance (abstract), ampAlign_eq_amplitudeWeightedCoherence,
  sl_joint_coherence_ascent and sl_driven_capital_balance (the amplitude-weighted CLR coupling law).
Organism: organism_w1.langevin (T=0 noise-free steps) with the clamp (cue) drive moving in time; the organism's Landau (mu, g, s) is the Lean's general V."""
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


rng = np.random.default_rng(1108)
BODY = dict(n_hidden=32, modules=16, mu_h=-0.2, g_h=1.0, s6_h=1.0, lam=1.0, init_ph=0.3)       # the registered candidate body (gate_w1.BODY)


def per_unit_landau(o):
    mu, g, s = v05.mu_g_vectors(o.body)
    return mu, g, s


def v_prime(rho, mu, g, s):
    """V'(rho) for V(rho) = -(mu/2) rho - (g/4) rho^2 + (s/6) rho^3 (the Landau potential in rho = |w|^2)."""
    return -mu / 2 - (g / 2) * rho + (s / 2) * rho ** 2


def V_of(rho, mu, g, s):
    return -(mu / 2) * rho - (g / 4) * rho ** 2 + (s / 6) * rho ** 3


def lean_slEnergy(C_sym, mu, g, s, ux, uy, x, y):
    """AmplitudeJointCoherenceAscent.slEnergy with bond couplings k_e = C_ij (i<j) and per-unit Landau V_i."""
    rho = x ** 2 + y ** 2
    iu = np.triu_indices(len(x), 1)
    k = C_sym[iu]
    amp_align = x[iu[0]] * x[iu[1]] + y[iu[0]] * y[iu[1]]                       # ampAlign
    return float(np.sum(V_of(rho, mu, g, s)) - np.sum(k * amp_align) - np.sum(x * ux + y * uy))


def lean_slGrad(C_sym, mu, g, s, ux, uy, x, y):
    """slGradX / slGradY: 2 x_i v(rho_i) - bondPull(k, x)_i - ux_i  (and y)."""
    rho = x ** 2 + y ** 2
    v = v_prime(rho, mu, g, s)
    gx = 2 * x * v - C_sym @ x - ux
    gy = 2 * y * v - C_sym @ y - uy
    return gx, gy


def sym_masked(o, scale, rng_):
    S = rand_sym(o.N, rng_, scale=scale)
    return np.where(o.mask & o.mask.T, S, 0.0)


org = make_body_org(body_kw=BODY, phys_kw=dict(clamp_strength=96.0, T=0.0, dt=1e-4), triad=False)
N = org.N
mu, g, s = per_unit_landau(org)
Csym = sym_masked(org, 0.4, rng)
org.C = Csym.astype(np.complex128)
org.body = dataclasses.replace(org.body, lam=0.0)             # Lean: no module inhibition (rows 3 covers it); re-built onehot below
onehot_unused = onehot_of(org)

cue0 = rng.uniform(-np.pi, np.pi, 16)
msk = np.ones((1, 16), dtype=bool)
msk[0, [2, 9]] = False                                          # two unobserved sensory sites
h_clamp = org.phys.clamp_strength


def drive_of(t, Omega, nudge=0.0, target=None):
    """The organism's drive vector u(t) (what langevin adds to dw/dt): clamp on observed P sites with a moving cue phase."""
    u = np.zeros(N, dtype=np.complex128)
    cue_t = cue0 + Omega * t
    u[:16] = h_clamp * np.where(msk[0], np.exp(1j * cue_t), 0.0)
    if target is not None and nudge != 0.0:
        u[16:32] = (nudge / 16.0) * np.exp(1j * target)
    return u, cue_t


# ---- Row 1. instantaneous: organism force == -(slGradX + i slGradY) with the Lean's general V, bonds and drive ---------------------------
w = (rng.uniform(0.3, 1.5, N) * np.exp(1j * rng.uniform(-np.pi, np.pi, N)))[None, :]
w[0, :16] = 4.7 * np.exp(1j * (cue0 + 0.05 * rng.standard_normal(16)))                 # observed sensory sites near the cue at the candidate's amplitude
tgt = rng.uniform(-np.pi, np.pi, 16)
u, cue_t = drive_of(0.0, 0.0, nudge=1.0, target=tgt)
F = organism_force(org, w, cue_t[None, :], msk, tgt[None, :], 1.0)[0]
gx, gy = lean_slGrad(Csym, mu, g, s, u.real, u.imag, w[0].real, w[0].imag)
e_force = float(np.max(np.abs(F - (-(gx + 1j * gy)))))
# the Landau term alone (C = 0, no drive): organism radial/tangential-free force = -2 w V'(|w|^2) with the Lean's V (cubic P/L, sextic hidden)
F_land = organism_force(dataclasses.replace(org, C=np.zeros((N, N), dtype=np.complex128)), w)[0]
vp_ = v_prime(np.abs(w[0]) ** 2, mu, g, s)
exp_land = -(2 * w[0].real * vp_ + 1j * 2 * w[0].imag * vp_)
e_landau = float(np.max(np.abs(F_land - exp_land)) / np.max(np.abs(exp_land)))                  # relative: the clamped sites (|w| ~ 4.7) carry forces of order 5e2
# energy: the Lean slEnergy == organism's v05.energy + drive energy -Re sum conj(w) u
E_lean = lean_slEnergy(Csym, mu, g, s, u.real, u.imag, w[0].real, w[0].imag)
E_org = float(organism_energy(org, w)[0]) - float(np.real(np.sum(np.conj(w[0]) * u)))
e_energy = abs(E_lean - E_org)
# coupling observable dE/dk_e = -ampAlign = -Re(w_s conj(w_d)) == -(real part of the organism's pair moment sample)
iu = np.triu_indices(N, 1)
pair = ow.pair_moments(w)                                       # single sample: M_kj = w_k conj(w_j)
i0, j0 = int(iu[0][5]), int(iu[1][5])
Ck = Csym.copy()
Ck[i0, j0] += 1e-6
Ck[j0, i0] += 1e-6
Cm = Csym.copy()
Cm[i0, j0] -= 1e-6
Cm[j0, i0] -= 1e-6
dEdk = (float(organism_energy(dataclasses.replace(org, C=Ck.astype(np.complex128)), w)[0]) -
        float(organism_energy(dataclasses.replace(org, C=Cm.astype(np.complex128)), w)[0])) / 2e-6
e_obs = abs(dEdk - (-(w[0, i0].real * w[0, j0].real + w[0, i0].imag * w[0, j0].imag))) + abs(dEdk + np.real(pair[i0, j0]))
ok1 = e_force < 1e-9 and e_energy < 1e-9 and e_obs < 1e-6 and e_landau < 1e-12
add_row(MODULE, ["sl_driven_dissipation", "ampAlign_eq_amplitudeWeightedCoherence", "driven_joint_balance"],
        ["organism_w1.langevin (clamp + nudge drive, Landau (mu,g,s))", "v05.organism.energy", "v05.organism.pair_moments"],
        "The Lean slEnergy / slGradX,Y with a general Landau V, real symmetric bond couplings and a sensory drive describe the organism's state flow and energy",
        "MATCH" if ok1 else "MISMATCH",
        "organism dw/dt = -(slGradX + i slGradY) for P/L (cubic) and hidden (sextic) units with clamp + nudge drive; E_org = slEnergy; dE/dk_e = -ampAlign = -Re(pair moment)",
        f"N={N} (registered candidate body, real symmetric C on the allowed bonds, clamp 96, nudge 1): max|F + (gradX + i gradY)|={e_force:.1e}; Landau term alone (C=0, no drive) vs -2 w V'(|w|^2): rel. error {e_landau:.1e}; |E_lean - E_organism|={e_energy:.1e}; "
        f"|dE/dk_e - (-ampAlign)| + |dE/dk_e + Re M_sd|={e_obs:.1e}",
        "1e-9 (float64; FD of the energy w.r.t. k with step 1e-6 gives 1e-6)",
        TEST_FILE,
        "Lean: a single V for all units; the organism has two Landau types (P/L cubic, hidden sextic). The theorem is termwise so a per-unit V_i is the same statement "
        "(implemented per unit here). Lean: real symmetric couplings, no inhibition, no triadic organ (rows 3 covers those); the organism's C is complex Hermitian.",
        "The amplitude-weighted ampAlign IS the pair-moment observable the EP contrast accumulates (Re v05.pair_moments), so the Lean's coupling observable and the organism's "
        "learning observable are the same object.")

# ---- Row 2. driven first law along the organism's own trajectory with a MOVING clamp ---------------------------------------------------
def run_first_law(Omega, steps=400, dt=1e-4, C_mat=None, lean_energy=True):
    o = make_body_org(body_kw=dict(BODY, lam=0.0), phys_kw=dict(clamp_strength=h_clamp, T=0.0, dt=dt), triad=False)
    o.C = Csym.astype(np.complex128) if C_mat is None else C_mat.astype(np.complex128)
    w_ = (rng.uniform(0.3, 1.5, N) * np.exp(1j * rng.uniform(-np.pi, np.pi, N)))[None, :]
    w_[0, :16] = 3.0 * np.exp(1j * (cue0 + 0.3 * rng.standard_normal(16)))
    t = 0.0
    err, total_pred, E0 = [], 0.0, None
    u_t, cue_t_ = drive_of(t, Omega)
    E_prev = lean_slEnergy(Csym, mu, g, s, u_t.real, u_t.imag, w_[0].real, w_[0].imag)
    E_start = E_prev
    for n in range(steps):
        u_n, cue_n = drive_of(t, Omega)
        w_next, _ = ow.langevin(w_, o, np.random.default_rng(1108), 1, cue_n[None, :], msk)
        t1 = t + dt
        u_n1, _ = drive_of(t1, Omega)
        E_next = lean_slEnergy(Csym, mu, g, s, u_n1.real, u_n1.imag, w_next[0].real, w_next[0].imag)
        wm = 0.5 * (w_[0] + w_next[0])
        um, _ = drive_of(t + dt / 2, Omega)
        gx_, gy_ = lean_slGrad(Csym, mu, g, s, um.real, um.imag, wm.real, wm.imag)
        D = float(np.sum(gx_ ** 2 + gy_ ** 2))
        udot = 1j * Omega * um                                          # d/dt of the clamp drive (cue phase rotates at Omega)
        power = float(np.sum(wm.real * udot.real + wm.imag * udot.imag))
        pred = -D - power                                               # sl_driven_dissipation with frozen couplings
        meas = (E_next - E_prev) / dt
        err.append(abs(meas - pred) / (D + abs(power) + 1.0))              # scale = dissipation + drive power (pred can cross zero)
        total_pred += pred * dt
        E_prev, w_, t = E_next, w_next, t1
    return float(np.max(err)), E_prev - E_start, total_pred, float(np.max(np.abs(w_)))


rows = []
for Omega in (0.0, 3.0, 12.0):
    e, dE, tp, amax = run_first_law(Omega)
    rows.append((Omega, e, dE, tp))
ok2 = all(r[1] < 2e-2 for r in rows) and all(abs(r[2] - r[3]) < 2e-2 * max(1.0, abs(r[3])) for r in rows)
add_row(MODULE, ["sl_driven_dissipation", "driven_joint_balance", "driven_joint_integral_balance", "autonomous_joint_dissipation"],
        ["organism_w1.langevin (T=0, dt=1e-4, moving cue)", "v05.organism.energy"],
        "d/dt E = -sum (dE/dx)^2 - sum (dE/dy)^2 - sum_i (x_i dux/dt + y_i duy/dt): relaxation dissipates, the moving clamp adds its power; integrated form E(b)-E(a) = integral",
        "MATCH" if ok2 else "MISMATCH",
        "per-step dE/dt equals -D - drive power; the cumulative energy change equals the cumulative balance; Omega = 0 is the autonomous (T1) case",
        "; ".join(f"cue phase rate Omega={r[0]:g}: max per-step err (rel. to D+|P|+1) {r[1]:.1e}, total dE {r[2]:+.4e} vs integrated balance {r[3]:+.4e}" for r in rows) +
        " (400 organism steps, dt=1e-4, N=64 candidate body, clamp 96)",
        "2e-2 per step relative to (D + |drive power| + 1) (explicit-Euler O(dt) with dt*clamp/a ~ 2e-3; the plain relative error is meaningless where D and the drive power cancel); 2e-2 on the cumulative balance",
        TEST_FILE,
        "Couplings are frozen during a settle in the organism (no k_dot), so the mobility terms vanish (mob = 0): this checks the state/drive part of the first law. "
        "The coupling flow k_dot of the theorem is not what the organism does (row 4). Window = 0.04 time units, a spot check not a settle-to-equilibrium run.",
        "The moving-clamp power term is what the organism's cue switch between episodes injects; the first law says capital only rises by relaxation plus that work.")

# ---- Row 3. the full organism (complex Hermitian C, module inhibition lam=1, triadic organ T): the abstract law covers them -------------
orgF = make_body_org(body_kw=BODY, phys_kw=dict(clamp_strength=h_clamp, T=0.0, dt=1e-4), triad=True)
Ff = (rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N)))
Ch = np.where(orgF.mask & orgF.mask.T, 0.15 * (Ff + Ff.conj().T) / 2, 0.0)
np.fill_diagonal(Ch, 0.0)
orgF.C = Ch.astype(np.complex128)
Tm = 0.3 * (rng.standard_normal((16, 120)) + 1j * rng.standard_normal((16, 120)))
orgF.T = ow.project_T(Tm.astype(np.complex128), orgF.t_cap, "all")
muF, gF, sF = per_unit_landau(orgF)
modidx = orgF.body.module_index()


def indep_full_energy(w_vec, u_vec):
    """Energy written independently from the docstrings: Landau + Hermitian bilinear coupling + module inhibition + triadic organ + drive."""
    a2 = np.abs(w_vec) ** 2
    H = float(np.sum(V_of(a2, muF, gF, sF)))
    H += -0.5 * float(np.real(np.sum(np.conj(w_vec) * (orgF.C @ w_vec))))
    A = np.array([a2[modidx == m].sum() for m in range(orgF.body.modules)])
    H += orgF.body.lam * 0.5 * (A.sum() ** 2 - np.sum(A ** 2))                      # lam * sum_{m<m'} A_m A_m'
    wP, wL = w_vec[ow.P], w_vec[ow.L]
    H += -float(np.real(np.sum(np.conj(wL)[:, None] * orgF.T * (wP[ow.IU] * wP[ow.JU])[None, :])))      # H_T = -Re sum T conj(w_i) w_j w_k
    H += -float(np.real(np.sum(np.conj(w_vec) * u_vec)))                            # H_drive
    return H


def run_full(Omega, steps=300, dt=1e-4):
    w_ = (rng.uniform(0.3, 1.2, N) * np.exp(1j * rng.uniform(-np.pi, np.pi, N)))[None, :]
    w_[0, :16] = 3.0 * np.exp(1j * (cue0 + 0.3 * rng.standard_normal(16)))
    t, errs = 0.0, []
    u_t, _ = drive_of(t, Omega)
    E_prev = indep_full_energy(w_[0], u_t)
    for n in range(steps):
        u_n, cue_n = drive_of(t, Omega)
        w_next, _ = ow.langevin(w_, orgF, np.random.default_rng(1108), 1, cue_n[None, :], msk)
        u_n1, _ = drive_of(t + dt, Omega)
        E_next = indep_full_energy(w_next[0], u_n1)
        wm = 0.5 * (w_[0] + w_next[0])
        um, cue_m = drive_of(t + dt / 2, Omega)
        Fm = organism_force(orgF, wm[None, :], cue_m[None, :], msk)[0]            # the organism's own force at the midpoint
        D = float(np.sum(np.abs(Fm) ** 2))                                          # sum |f|^2 = sum (dE/dx)^2 + (dE/dy)^2
        power = float(np.sum(wm.real * (1j * Omega * um).real + wm.imag * (1j * Omega * um).imag))
        pred = -D - power
        errs.append(abs((E_next - E_prev) / dt - pred) / (D + abs(power) + 1.0))
        E_prev, w_, t = E_next, w_next, t + dt
    return float(np.max(errs))


# the independent full energy equals v05.energy (+ H_T + H_drive): the organism's energy bookkeeping is complete
wchk = (rng.uniform(0.3, 1.2, N) * np.exp(1j * rng.uniform(-np.pi, np.pi, N)))
uchk, _ = drive_of(0.0, 0.0)
bF = orgF.body
H_v05 = float(v05.energy(wchk[None, :], orgF.C, muF, gF, sF, bF.lam, modidx, bF.modules)[0])
H_T_ind = -float(np.real(np.sum(np.conj(wchk[ow.L])[:, None] * orgF.T * (wchk[ow.P][ow.IU] * wchk[ow.P][ow.JU])[None, :])))
e_bk = abs(indep_full_energy(wchk, uchk) - (H_v05 + H_T_ind - float(np.real(np.sum(np.conj(wchk) * uchk)))))
errsF = [run_full(Om) for Om in (0.0, 6.0)]
ok3 = e_bk < 1e-9 and all(e < 2e-2 for e in errsF)
add_row(MODULE, ["driven_joint_balance", "sl_driven_dissipation"],
        ["organism_w1.langevin (full candidate body: Hermitian complex C, lam=1 inhibition, triadic T, clamp)", "organism_w1.triad_drift", "v05.organism.energy"],
        "The abstract first law covers any smooth energy: complex Hermitian couplings, module inhibition H_inh and the triadic organ H_T (Lean says 'no instance spelled out')",
        "MATCH" if ok3 else "MISMATCH",
        "d/dt E_full = -sum|f|^2 - drive power along the organism's flow, E_full written independently from the docstrings",
        f"independent E_full vs v05.energy + H_T + H_drive: {e_bk:.1e}; per-step max err (rel. to D+|P|+1) of dE/dt vs -sum|f|^2 - drive power over 300 steps: "
        f"{errsF[0]:.1e} (static clamp), {errsF[1]:.1e} (moving clamp, Omega=6)",
        "2e-2 per step relative to (D + |drive power| + 1) (explicit Euler); 1e-9 for the energy bookkeeping",
        TEST_FILE,
        "Abstract theorem needs a differentiable E with Frechet derivative: satisfied. The organism's T is capped (|T| <= t_cap = 0.5), couplings capped at entry_cap = 6 by project(); "
        "neither cap is active in this random state. Amplitude clip amp_max=6 never binds here.",
        "This is the numerical instance the Lean file leaves unwritten: the relaxation of the full organism (all energy terms) is a pure dissipative descent plus drive work.")

# ---- Row 4. the amplitude-weighted CLR coupling law (sl_joint_coherence_ascent, sl_driven_capital_balance) --------------------------
add_row(MODULE, ["sl_joint_coherence_ascent", "sl_driven_capital_balance", "clrDrift_eq_mobility_form"],
        ["learners_w1.RewardSegEP.write", "learners_2s.TwoSystemEP.write"],
        "Couplings follow the amplitude-weighted bulk CLR k_dot = eta [R0(k) a_s a_d cos(dtheta) - 2k/r] so the amplitude free capital is non-decreasing",
        "NOT_IMPLEMENTED",
        "k_dot_e = eta [R0(k_e) ampAlign_e - 2 k_e / r]",
        "the candidate learns couplings by the reward-gated centered EP contrast with common random numbers, applied at discrete writes (eta=0.05, nu=1), then project(); "
        "no continuous coupling flow, no R0(k), no -2k/r decay. The Lean file itself states 'the nursery organisms do NOT learn by it'.",
        "n/a",
        TEST_FILE,
        "Lean scope note (verbatim in the file): the amplitude-weighted CLR is a NEW coupling law proposed there, not canon A_K and not what the organisms learn by. "
        "Rows 1-3 cover the part the organisms DO run (state physics + drive).",
        "If the organism's EP step were taken continuously (eta -> 0) its coupling flow is minus the gradient of the nudge loss in k, a different Lyapunov function (the free-ensemble loss), "
        "not the CLR capital.")

finish(MODULE, TEST_FILE)
