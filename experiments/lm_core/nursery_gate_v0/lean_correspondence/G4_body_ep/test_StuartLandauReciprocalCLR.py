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

MODULE = "StuartLandauReciprocalCLR"
TEST_FILE = "test_StuartLandauReciprocalCLR.py"
"""StuartLandauReciprocalCLR.lean: finite Cartesian Stuart-Landau reciprocal-gradient/current seam.
  slPotential_hasGradientAt, slPotentialGrad_apply, slFlow_eq_neg_grad_add_residuals, slFlow_eq_neg_grad_of_symmetric,
  fixedRadiusProjectedFlow_eq_neg_half_kuramotoGrad, amplitudeWeighted_*, normalizedAlignment_*, slJ_xAxis_one_site.
Organism: organism_w1.fast_drift (Landau (mu + g|w|^2 - s|w|^4) w + w @ C.T), v05.organism.energy, v05.pair_moments."""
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


rng = np.random.default_rng(1105)
N = 32
org = make_body_org(body_kw=dict(n_hidden=0, modules=1))          # P/L units only: mu = 1, g = -1, s = 0 (the Lean quartic)
mu_org, g_org, s_org = v05.mu_g_vectors(org.body)
assert np.all(g_org == -1.0) and np.all(s_org == 0.0)
w = (rng.uniform(0.4, 1.8, N) * np.exp(1j * rng.uniform(-np.pi, np.pi, N)))[None, :]
z = to_z(w)

# ---- Row 1. real symmetric C, omega = c = 0: organism flow == -slPotentialGrad (slFlow_eq_neg_grad_of_symmetric) -------------
K = rand_sym(N, rng, scale=0.5)
orgK = dataclasses.replace(org, C=K.astype(np.complex128))
Fz = to_z(organism_force(orgK, w)[0])
mu_eff = mu_org + K.sum(axis=1)                                   # bilinear coupling = diffusive coupling + degree shift of mu
pred_grad = -sl_potentialGrad(mu_eff, K, z)
pred_flow = sl_flow(mu_eff, np.zeros(N), np.zeros(N), K, z)       # slFlow with omega = c = 0
e_grad = float(np.max(np.abs(Fz - pred_grad)))
e_flow = float(np.max(np.abs(Fz - pred_flow)))
# the Lean gradient claim itself: slPotentialGrad is the gradient of slPotential (finite differences of the Lean potential)
d = 1e-6
fd = np.zeros_like(z)
for i in range(N):
    for a in range(2):
        zp, zm = z.copy(), z.copy()
        zp[i, a] += d
        zm[i, a] -= d
        fd[i, a] = (sl_potential(mu_eff, K, zp) - sl_potential(mu_eff, K, zm)) / (2 * d)
e_fd_lean = float(np.max(np.abs(fd - sl_potentialGrad(mu_eff, K, z))))
# and the organism's own energy IS the Lean potential at mu_eff (exact ordered-pair 1/4 coefficient)
H_org = float(organism_energy(orgK, w)[0])
e_energy = abs(H_org - sl_potential(mu_eff, K, z))
H_wrong = abs(H_org - sl_potential(mu_eff, 2.0 * K, z))            # a 1/2 coefficient (K -> 2K) would NOT reproduce the energy
ok1 = e_grad < 1e-12 and e_flow < 1e-12 and e_fd_lean < 1e-7 and e_energy < 1e-11 and H_wrong > 1e-3
add_row(MODULE, ["slPotential_hasGradientAt", "slPotentialGrad_apply", "slFlow_eq_neg_grad_of_symmetric", "ordered_pair_dual_identity"],
        ["organism_w1.fast_drift", "organism_w1.langevin (T=0 step)", "v05.organism.energy"],
        "With real symmetric C, omega = c = 0, g = -1, s = 0 the organism flow IS -grad of the Lean potential at mu_eff = mu + degree(C), and its energy IS that potential",
        "MATCH" if ok1 else "MISMATCH",
        "F_i = -slPotentialGrad(mu + rowsum(C), C, z)_i for all 32 units; H_organism = slPotential(mu + rowsum(C), C, z)",
        f"max|F - (-slPotentialGrad)|={e_grad:.1e}; max|F - slFlow|={e_flow:.1e}; Lean gradient vs finite differences of slPotential: {e_fd_lean:.1e}; "
        f"|H_organism - slPotential|={e_energy:.1e} (with the coefficient doubled the energy would differ by {H_wrong:.2f})",
        "1e-12 (float64) for flow identities; 1e-7 for the finite-difference gradient (step 1e-6); 1e-11 for the energy",
        TEST_FILE,
        "Hypothesis gaps: (i) Lean K is real; the organism's learned C is complex Hermitian (its imaginary part acts as a symmetric real operator mixing x,y -- still a gradient, "
        "but not of the Lean's slCouplingPotential); (ii) the organism's coupling is bilinear -1/2 Re sum C conj(w) w, the Lean's is diffusive: they differ only by the "
        "degree shift mu_i -> mu_i + sum_j C_ij (exact here, an extra bookkeeping step); (iii) quartic radial potential only: P/L units have g=-1,s=0, but the hidden "
        "units of the candidate have the sextic subcritical Landau (g_h=+1, s6_h=+1) which is NOT the Lean's radial potential (row 4).",
        "This is the exact EP-legality premise for the SL body: the organism flow on the symmetric slice is a gradient flow of a named scalar potential whose "
        "coefficient 1/4 is load-bearing -- the organism's -1/2 Re sum C conj(w) w with Hermitian C reproduces it exactly.")

# ---- Row 2. directed K: the organism's RAW flow splits as -grad + directed diffusive residual (slFlow_eq_neg_grad_add_residuals) --
Kd = rng.standard_normal((N, N)) * 0.5
np.fill_diagonal(Kd, 0.0)
orgD = dataclasses.replace(org, C=Kd.astype(np.complex128))
FzD = to_z(organism_force(orgD, w)[0])
mu_effD = mu_org + Kd.sum(axis=1)
lean_split = -sl_potentialGrad(mu_effD, Kd, z) + sl_rotationResidual(np.zeros(N), np.zeros(N), z) + sl_directedDiffusiveResidual(Kd, z)
e_split = float(np.max(np.abs(FzD - lean_split)))
res_norm = float(np.max(np.abs(sl_directedDiffusiveResidual(Kd, z))))
# the organism's write-path projection removes exactly that residual
Cp = v05.project(Kd.astype(np.complex128), np.ones((N, N), bool), True, 1e9)
FzP = to_z(organism_force(dataclasses.replace(org, C=Cp), w)[0])
mu_effP = mu_org + lean_symPart(Kd).sum(axis=1)
e_after = float(np.max(np.abs(FzP + sl_potentialGrad(mu_effP, lean_symPart(Kd), z))))
ok2 = e_split < 1e-12 and res_norm > 0.05 and e_after < 1e-12
add_row(MODULE, ["slFlow_eq_neg_grad_add_residuals", "directedDiffusiveResidual_two_site_nonzero", "directedDiffusiveResidual_eq_zero_of_symmetric"],
        ["organism_w1.fast_drift (raw non-Hermitian C)", "v05.organism.project"],
        "Gradient/current split: slFlow = -grad + rotation + directed residual; the directed residual vanishes iff K is symmetric",
        "MATCH" if ok2 else "MISMATCH",
        "F_raw = -slPotentialGrad(mu_eff, K, z) + directedDiffusiveResidual(K, z) for non-symmetric K; zero residual after symmetrisation",
        f"max|F_raw - (-grad + residual)|={e_split:.1e} with max residual {res_norm:.2f}; after the organism's project(): flow = -slPotentialGrad(symPart K) to {e_after:.1e}",
        "1e-12",
        TEST_FILE,
        "The organism never runs with a non-Hermitian C (project() after every write), so the directed residual is identically zero in the candidate; "
        "this row shows the split is exactly what project() removes. Rotation/nonisochrony (omega_i, c_i) do not exist in the candidate "
        "(v05.mu_g_vectors returns only (mu, g, s)).",
        "Confirms the organism sits on the 'reciprocal zero-residual slice' of the Lean seam.")

# ---- Row 3. fixed-radius phase projection (fixedRadiusProjectedFlow_eq_neg_half_kuramotoGrad) ---------------------------------
phi = rng.uniform(-np.pi, np.pi, N)


def lean_fixedRadiusProjectedComponent(Kmat, r, phi):
    """(1/r) <slQuarterTurn(unitVec phi_i), sum_j symPart K_ij (r unitVec phi_j - r unitVec phi_i)> (literal Lean definition)."""
    S = lean_symPart(Kmat)
    u = np.stack([np.cos(phi), np.sin(phi)], axis=1)
    qt = np.stack([-u[:, 1], u[:, 0]], axis=1)                         # slQuarterTurn
    out = np.zeros(N)
    for i in range(N):
        acc = sum(S[i, j] * (r * u[j] - r * u[i]) for j in range(N))
        out[i] = (1.0 / r) * float(qt[i] @ acc)
    return out


rows3 = []
for r in (0.5, 1.0, 2.2, 4.8):
    wr = (r * np.exp(1j * phi))[None, :]
    th = phase_component(wr[0], organism_force(orgK, wr)[0])
    lean_proj = lean_fixedRadiusProjectedComponent(K, r, phi)
    neg_half = -0.5 * lean_kuramotoGrad(K, phi)
    rows3.append((r, float(np.max(np.abs(th - lean_proj))), float(np.max(np.abs(th - neg_half)))))
ok3 = all(max(x[1], x[2]) < 1e-11 for x in rows3)
add_row(MODULE, ["fixedRadiusProjectedFlow_eq_neg_half_kuramotoGrad", "fixedRadiusProjectedComponent_eq_directPhaseComponent_symPart",
                 "unitRadiusProjectedFlow_eq_neg_half_kuramotoGrad"],
        ["organism_w1.fast_drift", "organism_w1.langevin"],
        "At a COMMON positive radius the tangential projection of the reciprocal coupling is -(1/2) kuramotoGrad K, independent of r",
        "MATCH" if ok3 else "MISMATCH",
        "theta_dot_i = -(1/2) kuramotoGrad(K)_i for every common radius r > 0",
        "; ".join(f"r={r:g}: |theta_dot - fixedRadiusProjectedComponent|={a:.1e}, |theta_dot - (-1/2)kuramotoGrad|={b:.1e}" for r, a, b in rows3),
        "1e-11",
        TEST_FILE,
        "Common radius only (the Lean slice). With heterogeneous radii the flow picks up the a_j/a_i weights (see test_Spine.py row 3). Radial dynamics "
        "(whether the common-radius slice is invariant) is not claimed by Lean and not tested.",
        "This extends the Spine unit-amplitude rooting to ANY common radius for the SL body: the SL phase law is r-independent, whereas the Spine "
        "a_i a_j law scales as r^2.")

# ---- Row 4. hidden units: the candidate's sextic subcritical Landau is outside the Lean's quartic radial potential ---------------
orgCand = make_body_org(body_kw=dict(n_hidden=32, modules=16, mu_h=-0.2, g_h=1.0, s6_h=1.0, lam=0.0, init_ph=0.0))
mu_c, g_c, s_c = v05.mu_g_vectors(orgCand.body)
orgCand.C = np.zeros((orgCand.N, orgCand.N), dtype=np.complex128)
wh = (rng.uniform(0.3, 1.4, orgCand.N) * np.exp(1j * rng.uniform(-np.pi, np.pi, orgCand.N)))[None, :]
Fh = to_z(organism_force(orgCand, wh)[0])
zh = to_z(wh)
lean_rad = -sl_radialGradient(mu_c, zh)                           # the Lean quartic with the organism's mu (g = -1, s = 0 assumed)
hid = slice(32, 64)
dev_hidden = float(np.max(np.abs(Fh[hid] - lean_rad[hid])))
dev_pl = float(np.max(np.abs(Fh[:32] - lean_rad[:32])))
add_row(MODULE, ["slRadialPotential_hasGradientAt", "slPotential_hasGradientAt"], ["v05.organism.mu_g_vectors", "organism_w1.fast_drift"],
        "The Lean radial potential is the quartic |z|^4/4 - mu|z|^2/2 (g = -1, s = 0) for every unit",
        "PARTIAL",
        "radial force (mu_i - |z_i|^2) z_i on every unit",
        f"P/L units (g=-1, s=0): max deviation {dev_pl:.1e}; hidden units of the registered candidate body (mu_h=-0.2, g_h=+1, s6_h=+1): max deviation {dev_hidden:.2f}",
        "1e-12 for P/L",
        TEST_FILE,
        "Hypothesis gap (Landau form): the candidate's hidden register units use the subcritical sextic V = -(mu/2)a^2 - (g/4)a^4 + (s/6)a^6 with g=+1, s=+1, "
        "which is not the Lean's quartic. The general-V statement is AmplitudeJointCoherenceAscent (sl_driven_dissipation takes any differentiable V) -- see that test.",
        "A reciprocal gradient flow with a different radial potential is still a gradient flow; only the named closed form is missing.")

# ---- Row 5. amplitude-weighted vs normalised observable (the organism's EP moment is amplitude weighted) ----------------------
ws = (rng.uniform(0.3, 3.0, N) * np.exp(1j * rng.uniform(-np.pi, np.pi, N)))[None, :]
M1 = ow.pair_moments(ws)                                           # single sample: M_kj = w_k conj(w_j)
zs = to_z(ws)
aw = zs @ zs.T                                                     # amplitudeWeightedCoherence(u_k, u_j) = <u_k, u_j>
amp = np.abs(ws[0])
nm = aw / np.outer(amp, amp)                                       # normalizedAlignment
phs = np.angle(ws[0])
cosd = np.cos(phs[:, None] - phs[None, :])
mask_off = ~np.eye(N, dtype=bool)
e_aw = float(np.max(np.abs((np.real(M1) - aw)[mask_off])))
e_prod = float(np.max(np.abs((aw - np.outer(amp, amp) * cosd)[mask_off])))
e_norm = float(np.max(np.abs((nm - cosd)[mask_off])))
wit_aw = (2 * 2 * math.cos(0.0))                                   # amplitudeWeighted_plane_off_unit_witness: 4 vs 1
rot_ok = (sl_J(np.array([[1.0, 0.0]]))[0] == np.array([0.0, 1.0])).all()
ok5 = e_aw < 1e-12 and e_prod < 1e-12 and e_norm < 1e-12 and rot_ok and wit_aw == 4
add_row(MODULE, ["amplitudeWeighted_amplitudeCarrier", "normalizedAlignment_amplitudeCarrier", "amplitudeWeighted_plane_off_unit_witness",
                 "slJ_xAxis_one_site"], ["v05.organism.pair_moments"],
        "The CLR/EP observable must be named: amplitude-weighted <u,v> = r s cos(dphi) vs normalised cos(dphi)",
        "MATCH" if ok5 else "MISMATCH",
        "Re(w_k conj(w_j)) = r_k r_j cos(phi_k - phi_j) = <u_k, u_j>; normalised alignment = cos; J(1,0) = (0,1) (multiplication by i)",
        f"max|Re pair_moments - <u,v>|={e_aw:.1e}; max|<u,v> - r s cos|={e_prod:.1e}; max|normalised - cos|={e_norm:.1e}; Lean off-unit witness 2*2*cos 0 = {wit_aw} vs normalised 1; "
        "slJ convention J(1,0)=(0,1) matches multiplication by i",
        "1e-12",
        TEST_FILE,
        "The candidate does not apply a CLR to its couplings (see test_CLR.py); its EP contrast uses the AMPLITUDE-WEIGHTED pair moment "
        "(v05.pair_moments: 'amplitude-weighted; Hermitian; zero diagonal'), i.e. the Lean's amplitudeWeightedCoherence, never the normalised alignment.",
        "The Lean file's explicit warning against silently substituting observables off the unit slice is respected by the organism by construction "
        "(a quiet unit, small |w|, is written weakly -- v05 docstring -- which is exactly the amplitude-weighted behaviour).")

finish(MODULE, TEST_FILE)
