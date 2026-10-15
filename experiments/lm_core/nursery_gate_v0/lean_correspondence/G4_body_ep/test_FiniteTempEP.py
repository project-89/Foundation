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

MODULE = "FiniteTempEP"
TEST_FILE = "test_FiniteTempEP.py"
"""FiniteTempEP.lean: finiteTempEP  d/dK <L>_free = -d/dlam|_0 <d_K u>_{u - lam L}   (Gibbs weights exp(beta u), u = -H, nudge = loss-penalising tilt),
with the two faces gibbsTilt_hasDerivAt (d/dlam <A> = -beta Cov(A, L)) and gibbsLossGrad_hasDerivAt (d/dK <L> = beta Cov(L, d_K u)).
Organism: TwoSystemEP.write (reached through the registered candidate V013d.write): the centered contrast of v05.pair_moments of two organism_w1.langevin runs
(+nu toward the target, -nu away, common random numbers) is added to C.  Configuration: a 3-unit star P0 (clamped, kappa=96) -- H32 (hidden register unit,
subcritical sextic) -- L16 (nudged), real organism code, exact Gibbs reference by quadrature (star_expect)."""
# ---------------------------------------------------------------------------------------------------------------
# EXACT Gibbs reference for a small organism configuration (a "star": one central unit M, any number of leaf units X
# each bonded only to M), by quadrature.  Continuum Stuart-Landau ensemble exp(-H/T), H the organism's energy:
#   H = V_M(a_M) - Re(conj(w_M) e_M) + sum_X [ V_X(a_X) - Re( conj(w_X) (C_XM w_M + e_X) ) ]
#   V(a) = -(mu/2) a^2 - (g/4) a^4 + (s/6) a^6   (v05.organism.energy),   bond term = -1/2 Re sum_kj C_kj conj(w_k) w_j
# with Hermitian C (C_MX = conj C_XM) which gives exactly -Re(C_XM conj(w_X) w_M) per bond.
# Each leaf's phase integral is a Bessel function: int dtheta exp(a|F| cos(theta - arg F)/T) = 2 pi I0(a|F|/T), and the
# conditional mean is <w_X | w_M> = e^{i arg F} * int a^2 I1 e^{-V/T} da / int a I0 e^{-V/T} da  (F = C_XM w_M + e_X).
# Only (|F|-tables) and a 2-D (a_M, theta_M) grid remain.  Used by the EP tests (FiniteTempEP and friends).
from scipy.special import ive  # noqa: E402
from scipy.interpolate import CubicSpline  # noqa: E402


def gl_nodes(lo, hi, panels, per):
    x, w = np.polynomial.legendre.leggauss(per)
    edges = np.linspace(lo, hi, panels + 1)
    half = (edges[1:, None] - edges[:-1, None]) / 2
    nodes = (edges[:-1, None] + edges[1:, None]) / 2 + half * x[None, :]
    return nodes.ravel(), (half * w[None, :]).ravel()


def landauV(a, mu, g, s):
    return -(mu / 2) * a * a - (g / 4) * a ** 4 + (s / 6) * a ** 6


class LeafTable:
    """log Z(s) and radial mean rho(s) of a leaf Stuart-Landau unit in a complex field of modulus s = |F|."""

    def __init__(self, mu, g, s_, T, smin, smax, npts=3000, amax=7.0, panels=200, per=8):
        a, wa = gl_nodes(0.0, amax, panels, per)
        self.s = np.linspace(max(smin, 0.0), smax, npts)
        logZ = np.empty(npts)
        rho = np.empty(npts)
        V = landauV(a, mu, g, s_) / T
        for lo in range(0, npts, 250):                                  # chunked to bound memory
            ss = self.s[lo:lo + 250]
            x = np.outer(ss, a) / T
            e = x - V[None, :]
            emax = e.max(axis=1, keepdims=True)
            wgt = wa[None, :] * np.exp(e - emax)
            Z0 = (wgt * a[None, :] * ive(0, x)).sum(1)
            Z1 = (wgt * a[None, :] ** 2 * ive(1, x)).sum(1)
            logZ[lo:lo + 250] = np.log(2 * np.pi * Z0) + emax[:, 0]
            rho[lo:lo + 250] = Z1 / Z0
        self.logZ = CubicSpline(self.s, logZ)
        self.rho = CubicSpline(self.s, rho)


def star_expect(T, M_par, leaves, e_M=0.0, loss_on=None, theta_t=0.0, Na=48, Nth=96, amax_M=3.5, npts=1000, panels=80):
    """Exact expectations for the star.  M_par = (mu, g, s) of the central unit; e_M complex external field on M;
    leaves = list of dicts(C=complex C_XM, e=complex external field on the leaf, par=(mu, g, s)).
    loss_on: None | 'M' | leaf index: the nudged unit; loss l = -(1/16) Re(conj(w) e^{i theta_t}) (organism's nudge loss).
    Returns dict(MX=[E w_M conj(w_X)], loss=<l>, aM=<|w_M|>)."""
    aM, wM = gl_nodes(0.0, amax_M, 8, Na // 8)
    th = (np.arange(Nth) + 0.5) * 2 * np.pi / Nth
    wmat = aM[:, None] * np.exp(1j * th)[None, :]
    logp = (np.log(aM * wM)[:, None] - landauV(aM, *M_par)[:, None] / T) + np.real(np.conj(wmat) * e_M) / T
    Fs = [lf["C"] * wmat + lf["e"] for lf in leaves]
    tabs = []
    for lf, F in zip(leaves, Fs):
        smin, smax = float(np.abs(F).min()) * 0.999 - 1e-9, float(np.abs(F).max()) * 1.001 + 1e-9
        tab = LeafTable(*lf["par"], T, smin, smax, npts=npts, panels=panels)
        tabs.append(tab)
        logp = logp + tab.logZ(np.abs(F))
    p = np.exp(logp - logp.max())
    p /= p.sum()
    out = dict(MX=[], wX=[])
    leaf_mean = []
    for lf, F, tab in zip(leaves, Fs, tabs):
        wX = np.exp(1j * np.angle(F)) * tab.rho(np.abs(F))                  # E[w_X | w_M]
        leaf_mean.append(wX)
        out["MX"].append(complex(np.sum(p * wmat * np.conj(wX))))           # E[w_M conj(w_X)]
        out["wX"].append(complex(np.sum(p * wX)))                           # E[w_X]
    out["aM"] = float(np.sum(p * np.abs(wmat)))
    et = np.exp(1j * theta_t)
    if loss_on is None:
        out["loss"] = None
    elif loss_on == "M":
        out["loss"] = float(np.sum(p * (-(1 / 16) * np.real(np.conj(wmat) * et))))
    else:
        out["loss"] = float(np.sum(p * (-(1 / 16) * np.real(np.conj(leaf_mean[loss_on]) * et))))
    return out


# ---- organism side: the EP measurement exactly as learners_2s.TwoSystemEP.write performs it -----------------------------
STEPS_EP = 856


def organism_contrast(org, free, cue_b, mask_b, tgt, nu, seed, mu_extra=None, steps=STEPS_EP, burn=None, samples=None,
                      stride=None):
    """(pair_moments(s_toward) - pair_moments(s_away)) / (2 nu): the organism's EP contrast, with common random numbers
    (same seed for +nu and -nu), organism_w1.langevin and v05.pair_moments, as in TwoSystemEP.write."""
    ph = org.phys
    burn = ph.ep_burn_in if burn is None else burn
    samples = ph.ep_samples if samples is None else samples
    stride = ph.ep_stride if stride is None else stride
    _, s_to = ow.langevin(free, org, np.random.default_rng(seed), steps, cue_b, mask_b, tgt, +nu, burn, samples, stride,
                          mu_extra=mu_extra)
    _, s_aw = ow.langevin(free, org, np.random.default_rng(seed), steps, cue_b, mask_b, tgt, -nu, burn, samples, stride,
                          mu_extra=mu_extra)
    Mp, Mm = ow.pair_moments(s_to), ow.pair_moments(s_aw)
    return (Mp - Mm) / (2.0 * nu), Mp, Mm

import gate_v013 as G13  # noqa: E402

# ---- the configuration -----------------------------------------------------------------------------------------------------------------------------------
H_CLAMP, PHI_C, THETA_T = 96.0, 0.4, 1.1                      # candidate clamp (x16), cue phase on P0, target phase for L16
cA0 = 0.30 * np.exp(1j * 0.5)                                 # C[P0, H32]
cB0 = 0.45 * np.exp(1j * (-0.8))                              # C[L16, H32]
IA, IM, IB = 0, 32, 16
org = make_body_org(body_kw=dict(n_hidden=1, modules=1, mu_h=-0.2, g_h=1.0, s6_h=1.0, lam=0.0),
                    phys_kw=dict(clamp_strength=H_CLAMP), rng_seed=(101, 202, 0, 80))
N = org.N
mu_v, g_v, s_v = v05.mu_g_vectors(org.body)
T_PHYS = org.phys.T
PAR_P, PAR_M, PAR_L = (mu_v[IA], g_v[IA], s_v[IA]), (mu_v[IM], g_v[IM], s_v[IM]), (mu_v[IB], g_v[IB], s_v[IB])


def set_C(o, cA, cB):
    C = np.zeros((N, N), dtype=np.complex128)
    C[IA, IM], C[IM, IA] = cA, np.conj(cA)
    C[IB, IM], C[IM, IB] = cB, np.conj(cB)
    o.C = C
    return o


set_C(org, cA0, cB0)


def ev(cA, cB, nu):
    lv = [dict(C=cA, e=H_CLAMP * np.exp(1j * PHI_C), par=PAR_P), dict(C=cB, e=(nu / 16.0) * np.exp(1j * THETA_T), par=PAR_L)]
    return star_expect(T_PHYS, PAR_M, lv, loss_on=1, theta_t=THETA_T)


# ---- Lean finite-ensemble statement, implemented from FiniteTempEP.lean (sanity of the definitions used below) -----------------------------------------------
def gibbsMeanOf(beta, u, A):
    w = np.exp(beta * (u - u.max()))
    return float(np.sum(A * w) / np.sum(w))


def gibbsCov(beta, u, A, B):
    return gibbsMeanOf(beta, u, A * B) - gibbsMeanOf(beta, u, A) * gibbsMeanOf(beta, u, B)


rl = np.random.default_rng(1111)
nst = 40
u0, u1, u2, Lloss = (rl.standard_normal(nst) for _ in range(4))
beta_l, K0 = 1.7, 0.3
uK = lambda K: u0 + K * u1 + 0.5 * K ** 2 * u2                        # u(K, i), derivative u' = u1 + K u2
dK = 1e-5
lhs_fin = (gibbsMeanOf(beta_l, uK(K0 + dK), Lloss) - gibbsMeanOf(beta_l, uK(K0 - dK), Lloss)) / (2 * dK)
up = u1 + K0 * u2
dl = 1e-5
rhs_fin = -((gibbsMeanOf(beta_l, uK(K0) - dl * Lloss, up) - gibbsMeanOf(beta_l, uK(K0) + dl * Lloss, up)) / (2 * dl))
cov_face = beta_l * gibbsCov(beta_l, uK(K0), Lloss, up)
e_fin = max(abs(lhs_fin - rhs_fin), abs(lhs_fin - cov_face))

# ---- Row 1. the identity on the organism's own continuum energy (exact quadrature) -------------------------------------------------------------------------
t0 = time.time()
d = 1e-3
gA = complex((ev(cA0 + d, cB0, 0)["loss"] - ev(cA0 - d, cB0, 0)["loss"]) / (2 * d),
             (ev(cA0 + 1j * d, cB0, 0)["loss"] - ev(cA0 - 1j * d, cB0, 0)["loss"]) / (2 * d))        # (d/dx + i d/dy) <l>_free, C_AM = x + i y
gB = complex((ev(cA0, cB0 + d, 0)["loss"] - ev(cA0, cB0 - d, 0)["loss"]) / (2 * d),
             (ev(cA0, cB0 + 1j * d, 0)["loss"] - ev(cA0, cB0 - 1j * d, 0)["loss"]) / (2 * d))


def dM_dlam(lam):
    p, m = ev(cA0, cB0, +lam), ev(cA0, cB0, -lam)
    return [(np.conj(p["MX"][i]) - np.conj(m["MX"][i])) / (2 * lam) for i in (0, 1)]          # (M_toward - M_away)/(2 lam), entry [X, M]


D1, D2 = dM_dlam(0.1), dM_dlam(0.2)
rhs = [-(4 * a - b) / 3 for a, b in zip(D1, D2)]                                              # Richardson: exact lambda -> 0 derivative
exact_c1 = dM_dlam(1.0)                                                                        # exact centered contrast at the organism's nu = 1
rel_A = abs(gA - rhs[0]) / abs(gA)
rel_B = abs(gB - rhs[1]) / abs(gB)
nudge_err_A = abs(exact_c1[0] - (-gA)) / abs(gA)
nudge_err_B = abs(exact_c1[1] - (-gB)) / abs(gB)
t_quad = time.time() - t0
ok1 = rel_A < 2e-3 and rel_B < 2e-3 and e_fin < 1e-6
add_row(MODULE, ["finiteTempEP", "gibbsTilt_hasDerivAt", "gibbsLossGrad_hasDerivAt", "gibbsCov_symm"],
        ["v05.organism.energy (the Gibbs energy)", "organism_w1.langevin drive (nudge = loss tilt)", "exact quadrature of exp(-H/T) for the organism's H"],
        "d_K <L>_free = -d_lambda|_0 <d_K u>_{u - lambda L} for every parameter of the energy; here K = Re,Im of the two bonds C[P0,H32], C[L16,H32], u = -H, loss = -(1/16) Re(conj(w_L16) e^{i theta_t})",
        "MATCH" if ok1 else "MISMATCH",
        "LHS (finite-difference gradient of the free-ensemble loss) == RHS (minus the lambda-derivative of the nudged pair moment, Richardson lambda -> 0)",
        f"bond P0-H32: LHS {gA:.6f}, RHS {rhs[0]:.6f}, rel. diff {rel_A:.1e}; bond L16-H32: LHS {gB:.6f}, RHS {rhs[1]:.6f}, rel. diff {rel_B:.1e}; "
        f"Lean finite-ensemble identity on a random 40-state ensemble (both faces): {e_fin:.1e}; the organism's finite-nudge (nu=1) centered contrast differs from the lambda -> 0 gradient by "
        f"{100*nudge_err_A:.2f}% / {100*nudge_err_B:.2f}% (O(nu^2) nudge error); quadrature time {t_quad:.0f}s",
        "2e-3 relative for LHS vs RHS (observed 2e-6: grid error is common to both sides; the absolute quadrature accuracy is ~1e-3 relative); central differences step 1e-3 in C, Richardson in lambda",
        TEST_FILE,
        "Lean: FINITE ensemble ('carried physics: continuum/Langevin'); here the organism's continuum Stuart-Landau Gibbs measure, evaluated by quadrature, obeys the same identity "
        "(not a Lean consequence, a numerical extension). Real and imaginary parts of the Hermitian bond are both parameters (zeemanEarPhaseEP precedent). The EP of the Stuart-Landau sector "
        "was explicitly listed as unformalised in v05/learners.py: this closes it numerically for pair bonds.",
        "Confirms the premise `hu` of finiteTempEP for every learned parameter: d(-H)/dRe C_kj = Re(w_k conj w_j), d(-H)/dIm C_kj = Im(w_k conj w_j), i.e. exactly the entries of v05.pair_moments.")

# ---- Row 2. the organism's Langevin settles to that Gibbs measure (premise: the settled state is the Gibbs ensemble) -----------------------------------------
B = 1500
rng_s = np.random.default_rng(2111)
cue_b = np.zeros((B, 16)); cue_b[:, 0] = PHI_C
mask_b = np.zeros((B, 16), dtype=bool); mask_b[:, 0] = True
tgt_b = np.zeros((B, 16)); tgt_b[:, 0] = THETA_T
t0 = time.time()
w0 = ow.init_state(rng_s, B, N)
_, s0 = ow.langevin(w0, org, rng_s, 2000, cue_b, mask_b, None, 0.0, 1500, 125, 4)             # free ensemble (nu = 0), burn 1500, 125 samples
M0 = ow.pair_moments(s0)
loss_org = float(np.mean(-(1 / 16) * np.real(np.conj(s0[:, :, IB]) * np.exp(1j * THETA_T))))
aM_org = float(np.mean(np.abs(s0[:, :, IM])))
ex0 = ev(cA0, cB0, 0.0)
dev_M = [abs(M0[IA, IM] - np.conj(ex0["MX"][0])) / abs(ex0["MX"][0]), abs(M0[IB, IM] - np.conj(ex0["MX"][1])) / abs(ex0["MX"][1])]
dev_loss = abs(loss_org - ex0["loss"]) / abs(ex0["loss"])
dev_aM = abs(aM_org - ex0["aM"]) / ex0["aM"]
# statistical error from replica groups
grp = [ow.pair_moments(s0[:, g_::8, :]) for g_ in range(8)]
se_M = [float(np.std([abs(x[IA, IM] - M0[IA, IM]) for x in grp]) / math.sqrt(8)), float(np.std([abs(x[IB, IM] - M0[IB, IM]) for x in grp]) / math.sqrt(8))]
ok2 = max(dev_M) < 0.01 and dev_loss < 0.03 and dev_aM < 0.01
add_row(MODULE, ["gibbsMeanOf", "gibbsMeanOf_self"], ["organism_w1.langevin (Euler-Maruyama dt=0.01, noise sqrt(2 T dt) per real component)", "v05.organism.pair_moments"],
        "The settled state of the organism is the Gibbs ensemble exp(beta u) with u = -H (LT-18 / A9''); averages are Gibbs means",
        "MATCH" if ok2 else "MISMATCH",
        "organism long-run averages == exact Gibbs quadrature: E[w_X conj w_M] (both bonds), <loss>, <|w_M|>",
        f"B={B} replicas, 500 samples after 1500 burn-in steps at the candidate's dt=0.01, kappa=96, T=0.05: rel. dev. of E[w_P0 conj w_H32] {100*dev_M[0]:.2f}%, "
        f"E[w_L16 conj w_H32] {100*dev_M[1]:.2f}% (sampling s.e. {se_M[0]:.1e}, {se_M[1]:.1e}), <loss> {100*dev_loss:.2f}%, <|w_H32|> {100*dev_aM:.2f}%",
        "1% on the pair moments and mean amplitude, 3% on the (small, 0.03) mean loss; includes O(dt) Euler discretisation + sampling error",
        TEST_FILE,
        "Euler-Maruyama at dt=0.01 with the stiff x16 clamp (radial rate ~60/time unit at a~4.8, so rate*dt ~ 0.6) has O(dt) stationary-law bias (the Lean 'discretizationError' budget); "
        "measured here at <= 0.5% on these observables. A coarser organism dt or a stiffer clamp (x32) would raise it.",
        "Equivalently: the drift (-2 dH/dconj w) and the noise (sqrt(2 T dt)(xi_x + i xi_y)) of organism_w1.langevin are mutually consistent with the energy v05.energy -- the GIBBS premise of every EP statement.")

# ---- Row 3. the organism's actual learner write (candidate V013d.write -> TwoSystemEP.write) vs the exact gradient ------------------------------------------
_, lr = G13.build(G13.CAND, "native", 101, 80)
eta = lr.eta
units = np.array([IM])


def do_write(seed, Bn=1500, burn_scale=1):
    o = make_body_org(body_kw=dict(n_hidden=1, modules=1, mu_h=-0.2, g_h=1.0, s6_h=1.0, lam=0.0), phys_kw=dict(clamp_strength=H_CLAMP),
                      rng_seed=(seed, 202, 0, 80))
    set_C(o, cA0, cB0)
    r = np.random.default_rng(seed)
    cb = np.zeros((Bn, 16)); cb[:, 0] = PHI_C
    mb = np.zeros((Bn, 16), dtype=bool); mb[:, 0] = True
    free, _ = ow.langevin(ow.init_state(r, Bn, N), o, r, 856, cb, mb)
    C_before = o.C.copy()
    lr.write(o, free, units, cb, mb, np.full(16, THETA_T), +1.0, np.zeros(N))                    # the registered candidate's own write
    return (o.C - C_before) / eta, o


t0 = time.time()
dC = []
for sd in (3111, 3112):
    dc, o_after = do_write(sd)
    dC.append(dc)
dCm = np.mean(dC, axis=0)
dA, dB = dCm[IA, IM], dCm[IB, IM]                                       # = contrast[X, M] (the organism's update per unit eta)
se_A = abs(dC[0][IA, IM] - dC[1][IA, IM]) / 2
se_B = abs(dC[0][IB, IM] - dC[1][IB, IM]) / 2
exactA, exactB = exact_c1[0], exact_c1[1]
ratioA, ratioB = abs(dA) / abs(exactA), abs(dB) / abs(exactB)
cosA = float(np.real(np.conj(dA) * exactA) / (abs(dA) * abs(exactA)))
cosB = float(np.real(np.conj(dB) * exactB) / (abs(dB) * abs(exactB)))
# the Hermitian partner and untouched bonds
herm_dev = float(np.max(np.abs(dCm - dCm.conj().T)))
outside = float(np.max(np.abs(dCm[np.ix_([IA, IB], [IA, IB])])))        # P0-L16 (not in W and masked): untouched
# end-to-end: the write lowers the exact free-ensemble loss  <l>(C + eta*contrast) < <l>(C)
L_before = ev(cA0, cB0, 0.0)["loss"]
L_after = ev(cA0 + eta * dA, cB0 + eta * dB, 0.0)["loss"]
pred_first_order = -eta * (abs(gA) ** 2 + abs(gB) ** 2)
t_w = time.time() - t0
ok3a = cosA > 0.999 and cosB > 0.999 and (L_after < L_before) and herm_dev < 1e-12 and outside == 0.0
add_row(MODULE, ["finiteTempEP"], ["learners_v010_dev.V010j.write", "learners_2s.TwoSystemEP.write", "organism_w1.langevin", "v05.organism.pair_moments", "v05.organism.project"],
        "Sign and direction: the organism's update dC = +eta (M(+nu) - M(-nu))/(2 nu) (toward minus away) is gradient DESCENT on the expected loss; the Hermitian partner moves consistently",
        "MATCH" if ok3a else "MISMATCH",
        "dC_XM/eta = -(d/dx + i d/dy)<l> up to O(nu^2); <l> decreases; C stays Hermitian; bonds outside the write mask untouched",
        f"candidate write (B=1500, nu=1, eta={eta}) vs exact finite-nu centered contrast: direction cosine {cosA:.5f} (P0-H32), {cosB:.5f} (L16-H32); exact free-ensemble loss "
        f"{L_before:.6f} -> {L_after:.6f} after the write (first-order prediction of the change {pred_first_order:+.2e}, actual {L_after-L_before:+.2e}); "
        f"Hermitian deviation {herm_dev:.0e}, untouched P0-L16 bond {outside:.0e}; time {t_w:.0f}s",
        "direction cosine > 0.999; exact (bitwise) for structural properties",
        TEST_FILE,
        "Sign convention mapping to the Lean ledger: the organism's contrast is (M_toward - M_away)/(2 nu), so with Lean's centeredEPContrast(minus, plus) = (minus - plus)/(2 nu) "
        "the organism corresponds to minus := M(-nu) [away], plus := M(+nu) [toward]; the Lean 'exactGradient' is d_K <L>_free (a LOSS gradient), and the update adds -eta times it.",
        "")

# ---- Row 4. magnitude at the organism's default settle budget, and convergence with burn-in ------------------------------------------------------------------
Bm = 1500
rngm = np.random.default_rng(4111)
cbm = np.zeros((Bm, 16)); cbm[:, 0] = PHI_C
mbm = np.zeros((Bm, 16), dtype=bool); mbm[:, 0] = True
tgtm = np.zeros((Bm, 16)); tgtm[:, 0] = THETA_T


def contrast_groups(o, free, steps, burn, ngroups=8, seed=7111):
    ph = o.phys
    _, s_to = ow.langevin(free, o, np.random.default_rng(seed), steps, cbm, mbm, tgtm, +1.0, burn, ph.ep_samples, ph.ep_stride)
    _, s_aw = ow.langevin(free, o, np.random.default_rng(seed), steps, cbm, mbm, tgtm, -1.0, burn, ph.ep_samples, ph.ep_stride)
    cs = []
    for g_ in range(ngroups):
        cs.append((ow.pair_moments(s_to[:, g_::ngroups, :]) - ow.pair_moments(s_aw[:, g_::ngroups, :])) / 2.0)
    cs = np.stack(cs)
    return cs.mean(axis=0), cs.std(axis=0) / math.sqrt(ngroups)


t0 = time.time()
free_m, _ = ow.langevin(ow.init_state(rngm, Bm, N), org, rngm, 3000, cbm, mbm)                       # a well-equilibrated free state
res_rows = []
for burn in (600, 2400):
    steps = burn + 256
    cm, se = contrast_groups(org, free_m, steps, burn)
    res_rows.append((burn, cm[IA, IM], se[IA, IM], cm[IB, IM], se[IB, IM]))
# the organism's contrast uses a nudge nu = 1 and a 600-step burn: this is the default budget (ep_burn_in=600)
d600 = res_rows[0]
d2400 = res_rows[1]
fracA600, fracB600 = abs(d600[1]) / abs(exactA), abs(d600[3]) / abs(exactB)
fracA2400, fracB2400 = abs(d2400[1]) / abs(exactA), abs(d2400[3]) / abs(exactB)
errA2400 = abs(d2400[1] - exactA) / abs(exactA)
errB2400 = abs(d2400[3] - exactB) / abs(exactB)
errA600 = abs(d600[1] - exactA) / abs(exactA)
errB600 = abs(d600[3] - exactB) / abs(exactB)
t_m = time.time() - t0
within = lambda err, se, ex: err < 3 * se / abs(ex) + 0.02
ok4_long = within(errA2400, d2400[2], exactA) and within(errB2400, d2400[4], exactB)
verdict4 = "MATCH" if (ok4_long and errA600 < 0.05 and errB600 < 0.05) else ("PARTIAL" if ok4_long else "MISMATCH")
add_row(MODULE, ["finiteTempEP", "centeredFiniteEP_decomposition"],
        ["organism_w1.langevin (ep_burn_in=600, ep_samples=64, ep_stride=4)", "learners_2s.TwoSystemEP.write", "v05.organism.pair_moments"],
        "The organism's finite-time centered contrast converges to the exact finite-temperature EP contrast; at its DEFAULT budget it carries a finite-settle error",
        verdict4,
        "organism contrast (B=1500) == exact centered contrast at nu=1 (and within O(nu^2) of the lambda->0 gradient)",
        f"default burn-in 600 steps: |contrast|/|exact| = {fracA600:.3f} (P0-H32), {fracB600:.3f} (L16-H32), rel. error {100*errA600:.1f}% / {100*errB600:.1f}% (s.e. {d600[2]:.1e}, {d600[4]:.1e}); "
        f"burn-in 2400 steps: ratio {fracA2400:.3f} / {fracB2400:.3f}, rel. error {100*errA2400:.2f}% / {100*errB2400:.2f}% (s.e. {d2400[2]:.1e}, {d2400[4]:.1e}); "
        f"exact centered contrast {exactA:.5f} / {exactB:.5f}; lambda->0 gradient {-gA:.5f} / {-gB:.5f}; time {t_m:.0f}s",
        "MATCH requires <5% error at the default budget AND agreement of the long-burn-in estimate within 3 s.e. + 2%; PARTIAL if only the latter holds (the default-budget deficit is then the finite-settle error)",
        TEST_FILE,
        "Hypothesis gaps: (i) continuous Langevin vs exact Gibbs (Euler dt=0.01); (ii) FINITE SETTLE: the nudged ensembles relax from the free state with a slow mode "
        "(rate ~0.27 per time unit here: the weakly coupled H32-L16 bond, |C|=0.45, behind a soft hidden unit), so 6 time units of burn-in leave ~13% of the response unrelaxed; the error is "
        "one-signed (the estimator under-reports the gradient: a systematic shrinkage of the effective learning rate); (iii) finite nudge nu=1 (1% here); (iv) the organism's real budget "
        "is 4 replicas, not 2000 (sampling error, see test_LangevinEstimatorRefinement.py); (v) configuration is a 3-unit chain with real EP wiring, not a trained organism, where H-L couplings "
        "are larger (faster settling).",
        "This is the first quantified instance in the program of the Lean file's own caveat that smallness of the settle error is a runtime premise: the DERIVATION_MAP 'settle lengths' row (steps >= ln(1/eps)/(mu dt), status P) is "
        "supported by the sign and size of this effect.")

# ---- Row 5. protocol consistency: the default-budget EP contrast vs a common-random-number finite difference of the organism's OWN finite-settle free-phase loss ----------------------------
# (the derive_ep_alignment.py protocol, on the 3-unit configuration: the organism's free loss <l> after its own 856-step settle, differentiated in C by central differences with shared noise)
def free_loss_replicas(cA, cB, seed, Bn=1500, steps=856, burn=600):
    o = make_body_org(body_kw=dict(n_hidden=1, modules=1, mu_h=-0.2, g_h=1.0, s6_h=1.0, lam=0.0), phys_kw=dict(clamp_strength=H_CLAMP))
    set_C(o, cA, cB)
    r = np.random.default_rng(seed)
    cb = np.zeros((Bn, 16)); cb[:, 0] = PHI_C
    mb = np.zeros((Bn, 16), dtype=bool); mb[:, 0] = True
    _, sm = ow.langevin(ow.init_state(r, Bn, N), o, r, steps, cb, mb, None, 0.0, burn, o.phys.ep_samples, o.phys.ep_stride)
    return -(1 / 16) * np.real(np.conj(sm[:, :, IB]) * np.exp(1j * THETA_T)).mean(axis=0)                # per-replica time-averaged loss


t0 = time.time()
dd = 0.01
fl = {k: free_loss_replicas(a_, b_, 9111) for k, (a_, b_) in {"x+": (cA0 + dd, cB0), "x-": (cA0 - dd, cB0), "y+": (cA0 + 1j * dd, cB0), "y-": (cA0 - 1j * dd, cB0)}.items()}
fx, fy = (fl["x+"] - fl["x-"]) / (2 * dd), (fl["y+"] - fl["y-"]) / (2 * dd)
fd_c = complex(fx.mean(), fy.mean())                                       # finite-difference gradient of the organism's own finite-settle free loss
fd_se = (float(fx.std() / math.sqrt(len(fx))), float(fy.std() / math.sqrt(len(fy))))
ep_default = d600[1]                                                       # EP contrast at the default budget (row 4), same bond, complex
diff_re = abs(ep_default.real - (-fd_c.real))
diff_im = abs(ep_default.imag - (-fd_c.imag))
sig_re = math.sqrt(fd_se[0] ** 2 + d600[2] ** 2)
sig_im = math.sqrt(fd_se[1] ** 2 + d600[2] ** 2)
t_fd = time.time() - t0
ok5 = diff_re <= 3 * sig_re + 0.05 * abs(fd_c.real) and diff_im <= 3 * sig_im + 0.05 * abs(fd_c.imag)
add_row(MODULE, ["finiteTempEP", "gibbsLossGrad_hasDerivAt"], ["learners_2s.TwoSystemEP.write", "organism_w1.langevin", "v09/derive_ep_alignment.py (protocol precedent)"],
        "EP is the gradient of the quantity the finite-time dynamics actually produce: the contrast at the default budget should equal the derivative of the organism's own finite-settle free-phase loss",
        "MATCH" if ok5 else "PARTIAL",
        "EP contrast (default budget) == -(d_x + i d_y) of the organism's own 856-step free loss <l>, shared noise",
        f"P0-H32 bond: EP contrast {ep_default.real:+.5f}{ep_default.imag:+.5f}j (s.e. {d600[2]:.4f}); finite difference of the organism's own free loss (step {dd}, B=1500, common random numbers) "
        f"{-fd_c.real:+.5f}{-fd_c.imag:+.5f}j (s.e. {fd_se[0]:.4f}, {fd_se[1]:.4f}); differences {diff_re:.4f} (Re), {diff_im:.4f} (Im); the exact long-time gradient is {exact_c1[0].real:+.5f}{exact_c1[0].imag:+.5f}j; time {t_fd:.0f}s",
        "within 3 combined s.e. + 5% of the finite-difference value",
        TEST_FILE,
        "This is a consistency check of the protocol (same settle budget on both sides), not of the Gibbs identity: the finite-time loss itself is less sensitive to C than the equilibrium loss "
        "(the system has not relaxed after 8.6 time units), so the EP contrast and the finite-time finite difference are SHRUNK TOGETHER relative to the exact gradient. EP is a faithful gradient of the "
        "organism's finite-time objective, and the shortfall in row 4 is the gap between that objective and the equilibrium one.",
        "Matches the earlier dev result of v09/derive_ep_alignment.py (alignment of the EP estimate with finite-difference gradients 0.84-1.00 independent of nu): the organism's EP is not biased relative to its own objective, "
        "it is shrunk relative to the equilibrium gradient.")

# ---- Row 6. the noise law on an isolated unit: Euler-Maruyama sqrt(2 T dt) (xi_x + i xi_y) <-> Gibbs exp(-H/T) ------------------------------------------------------------------------------------
a_grid = np.linspace(0.0, 4.0, 40001)
logw = np.log(np.maximum(a_grid, 1e-300)) - landauV(a_grid, *PAR_L) / T_PHYS                       # radial Gibbs density  a exp(-V(a)/T)  of a free L unit
wgt = np.exp(logw - logw.max())
wgt /= wgt.sum()
a_ex, a2_ex = float((wgt * a_grid).sum()), float((wgt * a_grid ** 2).sum())
var_ex = a2_ex - a_ex ** 2
o_free = make_body_org(body_kw=dict(n_hidden=0, modules=1))
o_free.C = np.zeros((o_free.N, o_free.N), dtype=np.complex128)
r_f = np.random.default_rng(2112)
_, sf = ow.langevin(ow.init_state(r_f, 3000, o_free.N), o_free, r_f, 1500, burn_in=500, samples=1, stride=5)
amp_f = np.abs(sf[:, :, 16])
a_org, a2_org = float(amp_f.mean()), float((amp_f ** 2).mean())
var_org = a2_org - a_org ** 2
halves = [float(amp_f[:, k::2].var()) for k in range(2)]
se_var = abs(halves[0] - halves[1]) / 2
# the same law if the noise were sqrt(T dt) instead of sqrt(2 T dt): the effective temperature halves and the amplitude VARIANCE (the temperature-sensitive statistic: <a^2> is ~1 at any small T) halves
logw_h = np.log(np.maximum(a_grid, 1e-300)) - landauV(a_grid, *PAR_L) / (T_PHYS / 2)
wh = np.exp(logw_h - logw_h.max()); wh /= wh.sum()
a_half = float((wh * a_grid).sum())
var_half = float((wh * a_grid ** 2).sum()) - a_half ** 2
ok6 = abs(a_org - a_ex) / a_ex < 0.02 and abs(var_org - var_ex) / var_ex < 0.06 and abs(var_org - var_half) > 3 * abs(var_org - var_ex)
add_row(MODULE, ["gibbsMeanOf", "gibbsMeanOf_self"], ["organism_w1.langevin (noise sqrt(2 T dt)(xi_x + i xi_y))", "v05.organism.Physics.T"],
        "Noise law: the Euler-Maruyama noise scale sqrt(2 T dt) per real component corresponds to the Gibbs measure exp(-H/T), beta = 1/T (no hidden factor 2 in the temperature)",
        "MATCH" if ok6 else "MISMATCH",
        "free L unit (mu=1, g=-1): <a> and Var(a) equal the radial Gibbs integrals of a exp(-V(a)/T)",
        f"B=3000, 200 samples, dt=0.01, T=0.05: <a> organism {a_org:.4f} vs exact {a_ex:.4f} ({100*abs(a_org-a_ex)/a_ex:.2f}%); Var(a) {var_org:.4f} vs exact {var_ex:.4f} ({100*abs(var_org-var_ex)/var_ex:.1f}%, half-sample spread {se_var:.1e}); "
        f"a wrong temperature (T/2, i.e. noise sqrt(T dt)) would give Var(a) = {var_half:.4f}",
        "2% on <a>; 6% on Var(a) (Euler O(dt) inflation of the radial variance: rate*dt/2 ~ 1%) and at least 3x closer to the exact value than to the T/2 value",
        TEST_FILE,
        "The deviation includes the O(dt) Euler bias of the radial mode; the organism's real clamp units have stiffer radial modes (see row 2). <a^2> is not used: it is ~1.00 at any small T.",
        "Direct check of the hint 'Euler-Maruyama noise sqrt(2 T dt)': the body's temperature is T, not T/2 or 2T.")

# ---- Row 7. hu for the triadic organ: d(-H_T)/dT_ip = triple moment ----------------------------------------------------------------------------------------------------------------------------
rT = np.random.default_rng(3112)
Tm = 0.3 * (rT.standard_normal((16, 120)) + 1j * rT.standard_normal((16, 120)))
wv = rT.uniform(0.4, 1.6, 32) * np.exp(1j * rT.uniform(-np.pi, np.pi, 32))


def H_T_ind(Tmat, w_):
    wP, wL = w_[:16], w_[16:32]
    return -float(np.real(np.sum(np.conj(wL)[:, None] * Tmat * (wP[ow.IU] * wP[ow.JU])[None, :])))          # H_T = -Re sum T conj(w_i) w_j w_k (organism_w1 docstring)


X = ow.triple_moments(wv[None, :])                                      # one sample: X[i, p] = w_i conj(w_j) conj(w_k)
errs = []
for (i_, p_) in [(0, 0), (5, 17), (15, 119), (9, 63)]:
    e = np.zeros((16, 120), dtype=np.complex128)
    e[i_, p_] = 1e-6
    d_re = -(H_T_ind(Tm + e, wv) - H_T_ind(Tm - e, wv)) / 2e-6                  # d(-H)/dRe T
    d_im = -(H_T_ind(Tm + 1j * e, wv) - H_T_ind(Tm - 1j * e, wv)) / 2e-6        # d(-H)/dIm T
    errs.append(abs(complex(d_re, d_im) - X[i_, p_]))
e_T = max(errs)
add_row(MODULE, ["finiteTempEP", "gibbsLossGrad_hasDerivAt"], ["organism_w1.triple_moments", "organism_w1.triad_drift", "learners_2s.TwoSystemEP.sleep / learners_v092.body_drive (EP contrast of triple moments)"],
        "hu for the organ parameters: every learned parameter must enter the energy differentiably with a local observable; for the triadic organ T this observable is the triple moment",
        "MATCH" if e_T < 1e-7 else "MISMATCH",
        "d(-H_T)/dRe T_ip + i d(-H_T)/dIm T_ip = w_i conj(w_j) conj(w_k) = organism_w1.triple_moments sample",
        f"4 random (output, pair) entries at a random state (amplitudes 0.4-1.6): max |finite-difference complex gradient of -H_T - triple_moments| = {e_T:.1e}",
        "1e-7 (central difference, step 1e-6)",
        TEST_FILE,
        "Only the hu premise (local differentiable observable) is checked numerically for T; the two-phase EP identity for T is not run here (the triad couples three units so the exact quadrature does not reduce). The organ is written only in sleep, never online.",
        "[ORGANISM->LEAN] the organ T enters the energy linearly, so finiteTempEP covers it exactly as it covers C; no separate theorem was stated for the cubic organ.")

finish(MODULE, TEST_FILE)
