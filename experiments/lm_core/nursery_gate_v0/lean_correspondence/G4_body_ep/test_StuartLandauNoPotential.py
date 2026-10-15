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

MODULE = "StuartLandauNoPotential"
TEST_FILE = "test_StuartLandauNoPotential.py"
"""StuartLandauNoPotential.lean (LMFORMAL-0022): global C^2 Euclidean scalar-gradient obstructions.
  slDirectedDiffusiveComponent_basisLine_hasDerivAt: d/dt component_i along basis j at 0 = K_ij;
  slDirectedDiffusive_no_scalarPotential: K_ij != K_ji (i != j) forbids a potential (Clairaut / mixed partials);
  oneSiteRotation_*: unit rotation has cross derivatives -1, +1 at 0 and no potential.
Organism: the Jacobian of its own noise-free flow (organism_w1.langevin step) in real coordinates (x, y):
a potential exists iff the Jacobian is symmetric (the necessary Clairaut condition the Lean proof uses)."""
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


rng = np.random.default_rng(1107)
N = 32
org = make_body_org(body_kw=dict(n_hidden=0, modules=1))


def jacobian(o, w0=None, h=1e-4):
    """Central-difference Jacobian dF_(i,a)/dz_(j,b) of the organism's own flow at w0, z = (x_i, y_i) ordering (i, a)."""
    if w0 is None:
        w0 = np.zeros((1, o.N), dtype=np.complex128)
    n = o.N
    J = np.zeros((2 * n, 2 * n))
    for j in range(n):
        for b in range(2):
            dw = np.zeros((1, n), dtype=np.complex128)
            dw[0, j] = h * (1.0 if b == 0 else 1j)
            Fp = organism_force(o, w0 + dw)[0]
            Fm = organism_force(o, w0 - dw)[0]
            dF = (Fp - Fm) / (2 * h)
            for i in range(n):
                J[2 * i + 0, 2 * j + b] = dF[i].real
                J[2 * i + 1, 2 * j + b] = dF[i].imag
    return J


# ---- Row 1. directed K: organism Jacobian asymmetry = K_ij - K_ji exactly (the Lean mixed partials); Hermitian projection removes it -------
K = rng.standard_normal((N, N)) * 0.6
np.fill_diagonal(K, 0.0)
o_raw = dataclasses.replace(org, C=K.astype(np.complex128))
J_raw = jacobian(o_raw)
# Lean: at z = 0, d(component (i,a))/d(z_(j,a)) = K_ij (i != j) for the directed diffusive field; our field adds the radial/degree terms (diagonal in i, symmetric)
blockxx = J_raw[0::2, 0::2]                                            # x-component of i vs x of j
offd = ~np.eye(N, dtype=bool)
e_basis = float(np.max(np.abs((blockxx - K)[offd])))                    # slDirectedDiffusiveComponent_basisLine_hasDerivAt
asym = J_raw - J_raw.T
pred_asym_xx = K - K.T
e_asym = float(np.max(np.abs((asym[0::2, 0::2] - pred_asym_xx)[offd])))
e_asym_yy = float(np.max(np.abs((asym[1::2, 1::2] - pred_asym_xx)[offd])))
max_asym_raw = float(np.max(np.abs(asym)))
Cp = v05.project(K.astype(np.complex128), np.ones((N, N), bool), True, 1e9)
J_proj = jacobian(dataclasses.replace(org, C=Cp))
max_asym_proj = float(np.max(np.abs(J_proj - J_proj.T)))
ok1 = e_basis < 1e-6 and e_asym < 1e-6 and e_asym_yy < 1e-6 and max_asym_raw > 0.5 and max_asym_proj < 1e-6
add_row(MODULE, ["slDirectedDiffusiveComponent_basisLine_hasDerivAt", "slDirectedDiffusive_no_scalarPotential"],
        ["organism_w1.fast_drift (raw non-Hermitian C)", "v05.organism.project", "organism_w1.langevin (T=0 step)"],
        "Unequal off-diagonal blocks K_ij != K_ji make the mixed partials differ (K_ij vs K_ji), so no C^2 scalar potential exists; symmetric K has none of this obstruction",
        "MATCH" if ok1 else "MISMATCH",
        "d F_(i,a)/d z_(j,a) = K_ij; Jacobian asymmetry (J - J^T)_(i,a),(j,a) = K_ij - K_ji; a potential requires J = J^T",
        f"raw organism flow with random non-Hermitian C: max|dF_i/dz_j - K_ij|={e_basis:.1e}; asymmetry vs K - K^T: {e_asym:.1e} (x), {e_asym_yy:.1e} (y); max|J - J^T| = {max_asym_raw:.2f}; "
        f"after the organism's project(): max|J - J^T| = {max_asym_proj:.1e} (a potential can exist)",
        "1e-6 (central-difference Jacobian, step 1e-4)",
        TEST_FILE,
        "The Lean proves the NECESSARY direction (obstruction => no potential); symmetric J does not by itself construct the potential (that is the "
        "slPotential_hasGradientAt of test_StuartLandauReciprocalCLR). Jacobian taken at z=0 (the Lean basepoint) plus the cubic and degree terms which are symmetric.",
        "The organism sits exactly on the symmetric-Jacobian slice because every write ends in project(); the obstruction is what the guard prevents.")

# ---- Row 2. complex Hermitian C (the organism's actual coupling): symmetric real Jacobian, so no obstruction -------------------------------
X = rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))
Ch = 0.4 * (X + X.conj().T) / 2
np.fill_diagonal(Ch, 0.0)
o_h = dataclasses.replace(org, C=Ch)
rng2 = np.random.default_rng(2107)
w_pt = (rng2.uniform(0.4, 1.8, N) * np.exp(1j * rng2.uniform(-np.pi, np.pi, N)))[None, :]
J_h = jacobian(o_h, w_pt)
max_asym_h = float(np.max(np.abs(J_h - J_h.T)))
# non-Hermitian complex C
Cn = Ch + 0.3 * (rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N)))
np.fill_diagonal(Cn, 0.0)
J_n = jacobian(dataclasses.replace(org, C=Cn), w_pt)
max_asym_n = float(np.max(np.abs(J_n - J_n.T)))
ok2 = max_asym_h < 1e-6 and max_asym_n > 0.1
add_row(MODULE, ["slDirectedDiffusive_no_scalarPotential"], ["organism_w1.fast_drift", "v05.organism.build_structure (Hermitian C)"],
        "Obstruction requires K_ij != K_ji; the organism's Hermitian C has C_ji = conj(C_ij): its real-coordinate Jacobian is symmetric, so no obstruction arises (not in the Lean's real-K statement)",
        "MATCH" if ok2 else "MISMATCH",
        "Hermitian C: J = J^T at any state; non-Hermitian C: J != J^T",
        f"complex Hermitian C at a generic state (amplitudes 0.4-1.8): max|J - J^T| = {max_asym_h:.1e}; non-Hermitian complex C: max|J - J^T| = {max_asym_n:.2f}",
        "1e-6",
        TEST_FILE,
        "Lean's K is real. Re C acts identically on x and y; Im C (antisymmetric when C is Hermitian) enters as the block [[0,-Im C],[Im C,0]], which is a SYMMETRIC "
        "real operator, so the imaginary part of a Hermitian C is NOT a rotation obstruction. This extends the no-obstruction conclusion from real symmetric K to Hermitian C.",
        "The EP-trained phase offsets (zeemanEarPhaseEP precedent) therefore keep the gradient structure; only a non-Hermitian C would break it.")

# ---- Row 3. one-site rotation: diagonal i*omega (a natural frequency) would give cross derivatives -omega, +omega; the organism has none ---------
om = 0.7
Cdiag = np.zeros((N, N), dtype=np.complex128)
Cdiag[0, 0] = 1j * om                                                     # a would-be natural frequency on unit 0 (non-Hermitian diagonal)
J_rot = jacobian(dataclasses.replace(org, C=Cdiag))
cross_xy = J_rot[0, 1]                                                   # dFx/dy at site 0
cross_yx = J_rot[1, 0]                                                   # dFy/dx at site 0
lean_cross = (-om, +om)                                                  # oneSiteRotation_x_along_y (-1), _y_along_x (+1), scaled by omega
Cdiag_proj = v05.project(Cdiag, np.ones((N, N), bool), True, 1e9)
J_rp = jacobian(dataclasses.replace(org, C=Cdiag_proj))
ok3 = abs(cross_xy - lean_cross[0]) < 1e-6 and abs(cross_yx - lean_cross[1]) < 1e-6 and np.max(np.abs(Cdiag_proj)) == 0.0 and abs(J_rp[0, 1] - J_rp[1, 0]) < 1e-9
add_row(MODULE, ["oneSiteRotation_x_along_y_hasDerivAt", "oneSiteRotation_y_along_x_hasDerivAt", "oneSiteRotation_no_scalarPotential"],
        ["organism_w1.fast_drift (diagonal of C)", "v05.organism.project / build_structure (zero diagonal)"],
        "A unit rotation (natural frequency) has cross derivatives -omega and +omega and therefore no scalar potential",
        "MATCH" if ok3 else "MISMATCH",
        f"dFx/dy = -omega = {-om}, dFy/dx = +omega = {om}",
        f"injecting i*omega on a diagonal entry of C into the organism's flow: dFx/dy = {cross_xy:+.6f}, dFy/dx = {cross_yx:+.6f}; the organism's project() zeroes the diagonal "
        f"(max |project(diag)| = {np.max(np.abs(Cdiag_proj)):.0e}) so no rotation exists in the candidate: J symmetric ({abs(J_rp[0,1]-J_rp[1,0]):.0e})",
        "1e-6",
        TEST_FILE,
        "The candidate has NO natural-frequency or nonisochrony parameters (omega_i, c_i): v05.mu_g_vectors returns (mu, g, s) only and project() fills the diagonal with 0. "
        "EngineRuntimeBridge lists naturalFrequency as a frozen block; in the organism it does not exist, which keeps the potential.",
        "The Zeeman 'fork' (tilt energy -sum omega_i theta_i vs clamp) is the omega-in-the-input version of the same obstruction: the Lean fixes the input as a clamp, the organism has the clamp.")

finish(MODULE, TEST_FILE)
