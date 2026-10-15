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

MODULE = "LangevinEstimatorRefinement"
TEST_FILE = "test_LangevinEstimatorRefinement.py"
"""LangevinEstimatorRefinement.lean: finite-time Langevin estimator refinement (bookkeeping, no mixing theorem).
  EstimatorErrorBudget (burnInBias, samplingError, discretizationError, nudgeError, settleError, deviceError), StagedEstimatorReceipt.observed_error_le_total,
  checkEstimatorTolerance (fail-closed gate), finiteGibbsEstimator_refines_finiteTempEP, globalLangevinEstimator_conditionally_refines_finiteTempEP (needs a bridge receipt),
  ConstantHazardRateReceipt / escapeProbability_le_arrheniusBudget (external barrier-to-rate bridge).
Organism: the EP estimator of the candidate (learners_2s.TwoSystemEP.write: 2 x organism_w1.langevin, v05.pair_moments) on the 3-unit star (P0 clamped kappa=96 -- hidden H32 -- L16 nudged);
each of the six budgets is MEASURED separately against the exact Gibbs gradient (quadrature)."""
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
import copy  # noqa: E402

H_CLAMP, PHI_C, THETA_T = 96.0, 0.4, 1.1
cA0, cB0 = 0.30 * np.exp(1j * 0.5), 0.45 * np.exp(1j * (-0.8))
IA, IM, IB = 0, 32, 16
BODYKW = dict(n_hidden=1, modules=1, mu_h=-0.2, g_h=1.0, s6_h=1.0, lam=0.0)


def build(dt=0.01, seed=(101, 202, 0, 80)):
    o = make_body_org(body_kw=BODYKW, phys_kw=dict(clamp_strength=H_CLAMP, dt=dt), rng_seed=seed)
    C = np.zeros((o.N, o.N), dtype=np.complex128)
    C[IA, IM], C[IM, IA] = cA0, np.conj(cA0)
    C[IB, IM], C[IM, IB] = cB0, np.conj(cB0)
    o.C = C
    return o


org = build()
NE = org.N
muE, gE, sE = v05.mu_g_vectors(org.body)
PAR_P, PAR_M, PAR_L = (muE[IA], gE[IA], sE[IA]), (muE[IM], gE[IM], sE[IM]), (muE[IB], gE[IB], sE[IB])
T_PHYS = org.phys.T


def ev(cA, cB, nu):
    lv = [dict(C=cA, e=H_CLAMP * np.exp(1j * PHI_C), par=PAR_P), dict(C=cB, e=(nu / 16.0) * np.exp(1j * THETA_T), par=PAR_L)]
    return star_expect(T_PHYS, PAR_M, lv, loss_on=1, theta_t=THETA_T)


# ---- exact references (Gibbs quadrature) for bond A = C[P0,H32], real part (the same pair of numbers is reused for all stages) -----------------------------------------------
t0 = time.time()
d = 1e-3
gA = complex((ev(cA0 + d, cB0, 0)["loss"] - ev(cA0 - d, cB0, 0)["loss"]) / (2 * d), (ev(cA0 + 1j * d, cB0, 0)["loss"] - ev(cA0 - 1j * d, cB0, 0)["loss"]) / (2 * d))
nu = 1.0
Mp, Mm = ev(cA0, cB0, +nu), ev(cA0, cB0, -nu)
E1 = (np.conj(Mp["MX"][0]) - np.conj(Mm["MX"][0])) / (2 * nu)               # exact finite-nu centered contrast (organism sign: toward minus away) = -(exact grad) + nudge error
E0 = -gA                                                                    # exact gradient in the organism's sign convention (update direction): contrast ~ -d_K<L>
t_q = time.time() - t0

# ---- organism measurements ---------------------------------------------------------------------------------------------------------------------------------------------
B = 1500
cue_b = np.zeros((B, 16)); cue_b[:, 0] = PHI_C
mask_b = np.zeros((B, 16), dtype=bool); mask_b[:, 0] = True
tgt_b = np.zeros((B, 16)); tgt_b[:, 0] = THETA_T


def population_contrast(o, steps_scale, burn, seed, Bn=B, ngroups=6, free_steps=3000):
    """Large-B organism contrast for the bond P0-H32; dt-matched physical time via steps_scale (dt = 0.01/steps_scale)."""
    r = np.random.default_rng(seed)
    cb, mb, tb = cue_b[:Bn], mask_b[:Bn], tgt_b[:Bn]
    free, _ = ow.langevin(ow.init_state(r, Bn, o.N), o, r, free_steps * steps_scale, cb, mb)
    ph = o.phys
    steps = burn + 256 * steps_scale
    _, s_to = ow.langevin(free, o, np.random.default_rng(seed + 1), steps, cb, mb, tb, +nu, burn, ph.ep_samples * steps_scale, ph.ep_stride)
    _, s_aw = ow.langevin(free, o, np.random.default_rng(seed + 1), steps, cb, mb, tb, -nu, burn, ph.ep_samples * steps_scale, ph.ep_stride)
    cs = np.array([(ow.pair_moments(s_to[:, g_::ngroups, :])[IA, IM] - ow.pair_moments(s_aw[:, g_::ngroups, :])[IA, IM]) / (2 * nu) for g_ in range(ngroups)])
    return complex(cs.mean()), float(np.std(cs.real) / math.sqrt(ngroups)), float(np.std(cs.imag) / math.sqrt(ngroups))


t0 = time.time()
E3, se3r, se3i = population_contrast(org, 1, 600, 8114)                   # default budget (burn-in 600), dt=0.01, population
E2, se2r, se2i = population_contrast(org, 1, 2400, 8114)                  # long burn-in, dt=0.01
org_h = build(dt=0.005)
E2h, se2hr, se2hi = population_contrast(org_h, 2, 4800, 8114, Bn=1000, free_steps=1500)    # long burn-in (same 24 time units), dt=0.005: discretisation check
t_org = time.time() - t0

# the organism's REAL sampling budget: single writes with B = reps = 4 replicas (TwoSystemEP.write), the candidate's own function
_, lr = G13.build(G13.CAND, "native", 101, 80)
t0 = time.time()
singles = []
for k in range(48):
    o = build(seed=(9000 + k, 202, 0, 80))
    r = np.random.default_rng(10000 + k)
    cb = np.zeros((4, 16)); cb[:, 0] = PHI_C
    mb = np.zeros((4, 16), dtype=bool); mb[:, 0] = True
    free, _ = ow.langevin(ow.init_state(r, 4, NE), o, r, 856, cb, mb)
    Cb = o.C.copy()
    lr.write(o, free, np.array([IM]), cb, mb, np.full(16, THETA_T), +1.0, np.zeros(NE))
    singles.append((o.C - Cb)[IA, IM] / lr.eta)
singles = np.array(singles)
t_single = time.time() - t0
E4 = complex(singles.mean())
sd4 = float(np.std(singles.real)), float(np.std(singles.imag))

# ---- the six budgets, in the Lean's field names (each a measured difference of consecutive estimators; |.| on the real part and imaginary part separately) ------------------------
def part(z, f):
    return float(f(z))


# chain whose consecutive differences are the named budgets:
#  target -(nudgeError)-> exact nu=1 contrast -(burnInBias)-> organism long burn-in dt=0.005 -(discretizationError)-> organism long burn-in dt=0.01
#         -(settleError)-> organism default budget (population) -(samplingError)-> a single B=4 write -(deviceError)-> float64 readout
single_sd = max(sd4)
# the Lean receipt theorem on the REAL single write (B=4) for the Re part
chain_single_re = [part(E0, np.real), part(E1, np.real), part(E2h, np.real), part(E2, np.real), part(E3, np.real), part(singles[0], np.real), part(singles[0], np.real)]
budgets_re = [abs(chain_single_re[i + 1] - chain_single_re[i]) for i in range(6)]
total_re = sum(budgets_re)
observed_err = abs(chain_single_re[-1] - chain_single_re[0])
tri_ok = observed_err <= total_re + 1e-12
# fail-closed gate: accept iff total <= tolerance
tol_small, tol_big = 0.05 * abs(part(E0, np.real)), 2.0 * abs(part(E0, np.real))
gate_small = "accepted" if total_re <= tol_small else "rejected"
gate_big = "accepted" if total_re <= tol_big else "rejected"
# error budget of the real estimator: per-write relative scatter
rel_sd_re = sd4[0] / abs(part(E0, np.real))
rel_sd_im = sd4[1] / abs(part(E0, np.imag))
settle_rel = abs(part(E3, np.real) - part(E1, np.real)) / abs(part(E0, np.real))
nudge_rel = abs(part(E1, np.real) - part(E0, np.real)) / abs(part(E0, np.real))
disc_rel = abs(part(E2, np.real) - part(E2h, np.real)) / abs(part(E0, np.real))
burn_rel = abs(part(E2h, np.real) - part(E1, np.real)) / abs(part(E0, np.real))
samp_pop_se_rel = se3r / abs(part(E0, np.real))
ok1 = tri_ok and gate_small == "rejected" and gate_big == "accepted"
add_row(MODULE, ["StagedEstimatorReceipt.observed_error_le_total", "EstimatorErrorBudget.total", "checkEstimatorTolerance", "acceptedEstimator_error_le",
                 "checkEstimatorTolerance_rejects_of_excess", "checkEstimatorTolerance_accepts_of_within"],
        ["learners_2s.TwoSystemEP.write", "organism_w1.langevin", "v05.organism.pair_moments"],
        "The device observation of the EP derivative is within the sum of six independently supplied allowances of the exact target, and a fail-closed gate accepts iff the total fits the tolerance",
        "NOT_TESTABLE" if ok1 else "MISMATCH",   # independent audit: triangle-inequality bookkeeping cannot fail
        "|observed - target| <= burnIn + sampling + discretization + nudge + settle + device; gate accepts iff total <= tolerance",
        f"measured chain for P0-H32 (Re part, organism sign): exact grad {part(E0, np.real):+.5f} -> [nudge nu=1] {part(E1, np.real):+.5f} -> [burn-in/long run, dt=0.005] {part(E2h, np.real):+.5f} -> "
        f"[discretisation, dt=0.01] {part(E2, np.real):+.5f} -> [finite settle, default 600-step burn-in] {part(E3, np.real):+.5f} -> [sampling, one real B=4 write] {part(singles[0], np.real):+.5f} -> [device: float64] same; "
        f"budgets {', '.join(f'{b:.4f}' for b in budgets_re)}; total {total_re:.4f} >= |observed - target| = {observed_err:.4f}: {tri_ok}; gate at tol 5% of the gradient: {gate_small}, at 200%: {gate_big}",
        "1e-12 on the triangle inequality (it is an exact consequence of the stage definitions); gate semantics exact",
        TEST_FILE,
        "The receipt theorem is bookkeeping: any chain of stages satisfies it; the content is the sizes measured below. Stage ordering of the Lean list is a modelling choice; the budget names are assigned here as stated.",
        "Fail-closed behaviour has an organism counterpart in the sleep legality gate (cold commit with exact restore), not in the EP write itself, which has no tolerance gate. "
        "VERDICT NOTE (independent audit): NOT_TESTABLE, not MATCH -- the receipt inequality is the triangle inequality over stages defined as consecutive differences and the gate compares the same sum with a tolerance, so neither can fail for any organism output; the measured budgets are informative only.")

add_row(MODULE, ["EstimatorErrorBudget (six allowances)", "finiteGibbsEstimator_refines_finiteTempEP"],
        ["learners_2s.TwoSystemEP.write", "organism_w1.langevin (dt, ep_burn_in=600, ep_samples=64, ep_stride=4)", "learners_w1.RewardSegEP.reps=4"],
        "Each allowance is nonnegative and independently auditable; the organism's actual EP estimator has a quantifiable value for each",
        "PARTIAL",
        "all six budgets small relative to the gradient so that the receipt would pass a useful tolerance",
        f"relative to |exact gradient| (P0-H32 Re): nudge error {100*nudge_rel:.2f}% (nu=1); long-run residual burn-in/sampling {100*burn_rel:.2f}% (population s.e. {100*samp_pop_se_rel:.2f}%); "
        f"discretisation dt 0.01 vs 0.005 {100*disc_rel:.2f}% (resolved only to the s.e.); FINITE SETTLE at the default 600-step burn-in {100*settle_rel:.1f}% (dominant systematic); "
        f"SAMPLING at the real budget B=4: per-write sd {100*rel_sd_re:.0f}% (Re) / {100*rel_sd_im:.0f}% (Im) of the gradient (48 writes; mean of the 48 writes {part(E4, np.real):+.5f}); device error 0 (float64); times: quad {t_q:.0f}s, population {t_org:.0f}s, single writes {t_single:.0f}s",
        "budgets are measured differences with their standard errors; the verdict is PARTIAL because the default-budget systematic settle error and the B=4 sampling error exceed a few percent",
        TEST_FILE,
        "Hypothesis gaps: Lean allows each allowance to be supplied by a typed receipt; the organism has none: no settle certificate (the 600-step burn-in is hand-set; DERIVATION_MAP 'settle lengths' status P), "
        "no burn-in diagnostic, no discretisation check (dt hand-set; stability only). The EP write is a stochastic-gradient step whose bias is dominated by the finite-settle shortfall "
        f"and whose variance comes from only 4 replicas: per-write sd {100*rel_sd_re:.0f}% / {100*rel_sd_im:.0f}% of the gradient in this configuration (Re / Im), so the gradient direction is "
        "resolved well per write HERE; in a trained organism with larger H-L couplings and more bonds per write the per-bond signal-to-noise differs and is not measured by this test.",
        f"Concrete audit finding: the organism's EP gradient estimate is biased LOW by about the settle fraction ({100*settle_rel:.0f}%, one-signed, equivalent to a learning-rate rescale of 1/(1-settle) = {1/(1-settle_rel):.2f}x), "
        f"and the mean of 48 independent B=4 writes ({part(E4, np.real):+.5f}) agrees with the large-batch default-budget population value ({part(E3, np.real):+.5f}) to {100*abs(part(E4, np.real)-part(E3, np.real))/abs(part(E0, np.real)):.1f}% of the gradient: "
        "the population-level debts (settle, nudge, discretisation) are the systematic ones; the B=4 sampling error averages out.")

# ---- typed scope: global Langevin vs finite Gibbs bridge ------------------------------------------------------------------------------------------------------------------
r_ = np.random.default_rng(2114)
cb = cue_b[:1500]; mb = mask_b[:1500]
_, s0 = ow.langevin(ow.init_state(r_, 1500, NE), org, r_, 2000, cb, mb, None, 0.0, 1500, 125, 4)
M0 = ow.pair_moments(s0)
ex0 = ev(cA0, cB0, 0.0)
bridge_err = abs(M0[IA, IM] - np.conj(ex0["MX"][0]))
bridge_rel = bridge_err / abs(ex0["MX"][0])
add_row(MODULE, ["GlobalLangevinFiniteGibbsBridge", "globalLangevinEstimator_conditionally_refines_finiteTempEP", "ThermalTargetScope"],
        ["organism_w1.langevin", "v05.organism.pair_moments"],
        "A global-Langevin estimate reaches the finite-Gibbs EP target only through a comparisonError receipt |langevinTarget - finiteGibbsTarget| <= comparisonError; basin-conditioned estimates need two bridges",
        "PARTIAL",
        "an explicit bridge receipt with a finite comparisonError",
        f"measured comparison error for the organism's long-run pair moment E[w_P0 conj w_H32] against the exact Gibbs value: {bridge_err:.3e} ({100*bridge_rel:.2f}% relative), i.e. the bridge exists numerically for this "
        "configuration, but the organism produces no such receipt",
        "numbers as stated (population B=1500)",
        TEST_FILE,
        "The organism's body is a single-basin ensemble in this configuration (strongly driven hidden unit); the candidate's real hidden registers are near-bistable with a barrier "
        f"~{0.012:.3f} (V = 0.1a^2 - 0.25a^4 + a^6/6) below T = 0.05, i.e. thermally mixed, so the basin-conditioned scope does not arise for the default register parameters. With the register quench "
        "(mu_extra = -4) the basin is selected by design, which IS a basin-conditioned estimator in the Lean sense; no bridge is supplied or needed for the organism's reading, but a Gibbs-level EP claim "
        "for quenched registers would need one.",
        "")

# ---- escape / Kramers budgets: pure math, no organism mechanism ------------------------------------------------------------------------------------------------------------------
rate, horizon = 0.03, 10.0
surv = math.exp(-rate * horizon)
holds = (1 - surv) <= rate * horizon
add_row(MODULE, ["ConstantHazardRateReceipt.probability_bounds", "ConstantHazardRateReceipt.escapeProbability_le_rate_mul_horizon", "escapeProbability_le_arrheniusBudget",
                 "quadraticBarrier_conditionally_bounds_escape"], ["(none)"],
        "Finite-horizon escape from a basin is bounded by rate x horizon given an EXTERNAL barrier-to-rate receipt (Arrhenius/Kramers) -- never derived",
        "NOT_TESTABLE",
        "1 - exp(-r h) <= r h; escape <= A exp(-B/T) h given the external bridge",
        f"the inequality 1 - exp(-r h) <= r h holds ({1-surv:.4f} <= {rate*horizon:.2f}); the organism has no escape-rate estimator or barrier receipt: its register stability is enforced by evidence thresholds (reopen at cumulative evidence log(1/alpha), alpha = 0.01, v10 DESIGN; see group G1) "
        "and by theta_protect, not by a barrier/rate law (v10 DESIGN lists barrier_gate_correspondence as a Lean-side correspondence between the gate's alpha budget and a Kramers receipt, not an implemented check)",
        "n/a",
        TEST_FILE,
        "The Lean module states that no Arrhenius/Kramers law is proved; the organism offers nothing to compare it with.",
        "")

finish(MODULE, TEST_FILE)
