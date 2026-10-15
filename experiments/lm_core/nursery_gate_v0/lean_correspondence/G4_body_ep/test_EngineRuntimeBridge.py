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

MODULE = "EngineRuntimeBridge"
TEST_FILE = "test_EngineRuntimeBridge.py"
"""EngineRuntimeBridge.lean: the first engine/runtime bridge packet.
  runtimeKuramotoDriftAt_eq_neg_kuramotoGrad: for a reciprocal runtime matrix E the single-neighbour-sum drift sum_j E_ij sin(phi_j - phi_i) = -kuramotoGrad(K_Lean = E/2) (factor 2);
  centeredFiniteEP_decomposition / centeredSettleError_abs_le: observed (M_minus - M_plus)/(2 nu) = exact gradient + finite-nudge error + finite-settle error, |settle| <= (eps_- + eps_+)/(2 nu);
  epMeasurementState_safe / epUpdateState_trainable_iff: during free / +nu / -nu measurements every parameter block is frozen (directed overlay and K_succ off); only the reciprocal fast energy coupling is trainable.
The 'runtime' here is the Python organism (the Rust HighPerfLattice of the Lean docstring is not in this repo snapshot): organism_w1.fast_drift/langevin, learners_2s.TwoSystemEP.write."""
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

import ast  # noqa: E402
import hashlib  # noqa: E402
import gate_v013 as G13  # noqa: E402
import learners_2s as L2S  # noqa: E402

rng = np.random.default_rng(1114)

# ---- Row 1. factor-of-two dynamics bridge ----------------------------------------------------------------------------------------------------------------------
N = 32
org = make_body_org(body_kw=dict(n_hidden=0, modules=1))


def lean_runtimeKuramotoDriftAt(E, phi):
    """EngineEnergySnapshot.runtimeKuramotoDriftAt: sum_j E_ij sin(phi_j - phi_i) (one reciprocal neighbour sum per site)."""
    return lean_directPhaseComponent(E, phi)


rows1 = []
for label, E in (("nonnegative reciprocal E", np.abs(rand_sym(N, rng, scale=1.0))), ("signed reciprocal E", rand_sym(N, rng, scale=1.0))):
    phi = rng.uniform(-np.pi, np.pi, N)
    w = np.exp(1j * phi)[None, :]
    td = phase_component(w[0], organism_force(dataclasses.replace(org, C=E.astype(np.complex128)), w)[0])
    drift = lean_runtimeKuramotoDriftAt(E, phi)
    with_half = -lean_kuramotoGrad(E / 2.0, phi)                  # toKuramotoMatrix: K_Lean = E / 2
    without_half = -lean_kuramotoGrad(E, phi)
    rows1.append((label, float(np.max(np.abs(td - drift))), float(np.max(np.abs(td - with_half))),
                  float(np.max(np.abs(td - without_half)) / np.max(np.abs(td))), float(np.max(np.abs(without_half - 2 * with_half)))))
ok1 = all(r[1] < 1e-12 and r[2] < 1e-12 and abs(r[3] - 1.0) < 0.5 and r[4] < 1e-12 for r in rows1)
add_row(MODULE, ["EngineEnergySnapshot.runtimeKuramotoDriftAt_eq_neg_kuramotoGrad", "EngineEnergySnapshot.toKuramotoMatrix", "EngineEnergySnapshot.Reciprocal"],
        ["organism_w1.fast_drift (w @ C.T)", "organism_w1.langevin (T=0 step)", "v05.organism.energy (-1/2 Re sum C conj w w)"],
        "Factor-of-two dynamics bridge: the runtime's single neighbour sum equals -kuramotoGrad at K_Lean = K_runtime/2; without the half the Lean gradient is twice the runtime drift",
        "MATCH" if ok1 else "MISMATCH",
        "organism unit-amplitude phase velocity = sum_j C_ij sin(phi_j - phi_i) = -kuramotoGrad(C/2) = (1/2)(-kuramotoGrad(C))",
        "; ".join(f"{r[0]}: |organism - runtimeDrift|={r[1]:.1e}, |organism - (-kuramotoGrad(E/2))|={r[2]:.1e}, without the /2 the Lean gradient is 2x the drift (|kuramotoGrad(E) - 2 kuramotoGrad(E/2)|={r[4]:.1e})" for r in rows1),
        "1e-12 (float64)",
        TEST_FILE,
        "Lean snapshot structure requires energyCoupling_nonneg; the organism's learned C is signed and complex Hermitian, so EngineEnergySnapshot.toCoupling is not a valid carrier for it "
        "(the DRIFT identity itself needs only reciprocity, and holds for signed E, as shown). Unit amplitude (see test_Spine.py row 3). f32/sparse/time-step refinement is the Lean file's own open obligation; "
        "the organism is float64 dense with Euler dt=0.01.",
        "The half is already built into the organism: its energy carries the explicit -1/2 in -1/2 Re sum C conj(w) w, so H_organism = A_H(C/2) and the drift w @ C.T is exactly the single-neighbour sum.")

# ---- Row 2. centered finite-time EP ledger with the organism's real numbers ----------------------------------------------------------------------------------------
H_CLAMP, PHI_C, THETA_T = 96.0, 0.4, 1.1
cA0, cB0 = 0.30 * np.exp(1j * 0.5), 0.45 * np.exp(1j * (-0.8))
IA, IM, IB = 0, 32, 16
orgE = make_body_org(body_kw=dict(n_hidden=1, modules=1, mu_h=-0.2, g_h=1.0, s6_h=1.0, lam=0.0), phys_kw=dict(clamp_strength=H_CLAMP), rng_seed=(101, 202, 0, 80))
NE = orgE.N
muE, gE, sE = v05.mu_g_vectors(orgE.body)
PAR_P, PAR_M, PAR_L = (muE[IA], gE[IA], sE[IA]), (muE[IM], gE[IM], sE[IM]), (muE[IB], gE[IB], sE[IB])
CE = np.zeros((NE, NE), dtype=np.complex128)
CE[IA, IM], CE[IM, IA] = cA0, np.conj(cA0)
CE[IB, IM], CE[IM, IB] = cB0, np.conj(cB0)
orgE.C = CE
T_PHYS = orgE.phys.T


def ev(cA, cB, nu):
    lv = [dict(C=cA, e=H_CLAMP * np.exp(1j * PHI_C), par=PAR_P), dict(C=cB, e=(nu / 16.0) * np.exp(1j * THETA_T), par=PAR_L)]
    return star_expect(T_PHYS, PAR_M, lv, loss_on=1, theta_t=THETA_T)


t0 = time.time()
d = 1e-3
gA = complex((ev(cA0 + d, cB0, 0)["loss"] - ev(cA0 - d, cB0, 0)["loss"]) / (2 * d), (ev(cA0 + 1j * d, cB0, 0)["loss"] - ev(cA0 - 1j * d, cB0, 0)["loss"]) / (2 * d))
gB = complex((ev(cA0, cB0 + d, 0)["loss"] - ev(cA0, cB0 - d, 0)["loss"]) / (2 * d), (ev(cA0, cB0 + 1j * d, 0)["loss"] - ev(cA0, cB0 - 1j * d, 0)["loss"]) / (2 * d))
exact_grad = {"A": gA, "B": gB}                                          # d_K <L>_free (Lean 'exactGradient'), complex = (d/dx, d/dy) of the Hermitian bond
nu = 1.0
Mp_eq, Mm_eq = ev(cA0, cB0, +nu), ev(cA0, cB0, -nu)
Meq_p = {"A": np.conj(Mp_eq["MX"][0]), "B": np.conj(Mp_eq["MX"][1])}     # exact equilibrium M[X, hidden] at +nu (toward)
Meq_m = {"A": np.conj(Mm_eq["MX"][0]), "B": np.conj(Mm_eq["MX"][1])}     # ... at -nu (away)
# organism observation at its default budget, population level (B=1500 replicas)
B = 1500
rngE = np.random.default_rng(2114)
cue_b = np.zeros((B, 16)); cue_b[:, 0] = PHI_C
mask_b = np.zeros((B, 16), dtype=bool); mask_b[:, 0] = True
tgt_b = np.zeros((B, 16)); tgt_b[:, 0] = THETA_T
free, _ = ow.langevin(ow.init_state(rngE, B, NE), orgE, rngE, 3000, cue_b, mask_b)
seed = 7114
_, s_to = ow.langevin(free, orgE, np.random.default_rng(seed), 856, cue_b, mask_b, tgt_b, +nu, orgE.phys.ep_burn_in, orgE.phys.ep_samples, orgE.phys.ep_stride)
_, s_aw = ow.langevin(free, orgE, np.random.default_rng(seed), 856, cue_b, mask_b, tgt_b, -nu, orgE.phys.ep_burn_in, orgE.phys.ep_samples, orgE.phys.ep_stride)
Mo_p, Mo_m = ow.pair_moments(s_to), ow.pair_moments(s_aw)
obs_p = {"A": Mo_p[IA, IM], "B": Mo_p[IB, IM]}
obs_m = {"A": Mo_m[IA, IM], "B": Mo_m[IB, IM]}
t_e = time.time() - t0


def lean_centered(nu_, minus, plus):
    return (minus - plus) / (2 * nu_)                                         # centeredEPContrast nudge observedMinus observedPlus


ledger = []
for key in ("A", "B"):
    for part, f in (("Re", np.real), ("Im", np.imag)):
        grad = f(exact_grad[key])                                              # exactGradient (a loss gradient)
        observed = lean_centered(nu, f(obs_m[key]), f(obs_p[key]))             # Lean contrast with Minus := away (-nu), Plus := toward (+nu)
        equil = lean_centered(nu, f(Meq_m[key]), f(Meq_p[key]))
        nudge_err = equil - grad                                               # centeredNudgeError
        settle_err = observed - equil                                          # centeredSettleError
        eps_m, eps_p = abs(f(obs_m[key]) - f(Meq_m[key])), abs(f(obs_p[key]) - f(Meq_p[key]))
        bound = (eps_m + eps_p) / (2 * nu)
        ledger.append(dict(key=key, part=part, grad=grad, observed=observed, nudge=nudge_err, settle=settle_err, bound=bound,
                           identity=abs(observed - (grad + nudge_err + settle_err)), holds=abs(settle_err) <= bound + 1e-12,
                           organism_contrast=f(Mo_p[IA if key == "A" else IB, IM] - Mo_m[IA if key == "A" else IB, IM]) / (2 * nu)))
ratio_txt = ", ".join(f"{abs(l['settle']) / l['bound']:.2f}" for l in ledger)
sign_ok = all(abs(l["observed"] + l["organism_contrast"]) < 1e-12 for l in ledger)       # Lean contrast(minus=away, plus=toward) = -(organism contrast)
ok2 = all(l["identity"] < 1e-12 and l["holds"] for l in ledger) and sign_ok
add_row(MODULE, ["centeredFiniteEP_decomposition", "centeredSettleError_abs_le", "centeredEPContrast", "centeredNudgeError", "centeredSettleError"],
        ["learners_2s.TwoSystemEP.write (contrast = (pair_moments(s_to) - pair_moments(s_aw))/(2 nu))", "organism_w1.langevin", "v05.organism.pair_moments"],
        "observed centered contrast = exact gradient + finite-nudge error + finite-settle error (exact), and |settle error| <= (eps_minus + eps_plus)/(2 nu)",
        "NOT_TESTABLE" if ok2 else "MISMATCH",   # independent audit: telescoping ledger + triangle inequality cannot fail
        "(M_minus - M_plus)/(2 nu) with minus := away (-nu), plus := toward (+nu), compared with the exact gradient d_K<L>; the organism's own contrast equals MINUS this (update = +eta*contrast = -eta*gradient)",
        "; ".join(f"{l['key']} {l['part']}: observed {l['observed']:+.5f} = grad {l['grad']:+.5f} + nudge {l['nudge']:+.5f} + settle {l['settle']:+.5f} (identity err {l['identity']:.0e}); "
                  f"|settle| {abs(l['settle']):.4f} <= bound {l['bound']:.4f}" for l in ledger) + f"; sign convention check |Lean contrast + organism contrast| < 1e-12: {sign_ok}; time {t_e:.0f}s",
        "1e-12 for the exact decomposition and for the sign mapping; the bound is an inequality checked to 1e-12",
        TEST_FILE,
        "The ledger identity is algebra and cannot fail; what the numbers add is the SIZE and STRUCTURE of each debt in the organism's regime. At the default budget (856 steps, burn-in 600, 64 samples, B=1500): "
        "the finite-settle error is the dominant debt (see test_FiniteTempEP.py row 4 for its size relative to the gradient), the finite-nudge error is under 1%. "
        f"Measured |settle|/bound = {ratio_txt} for the four components, i.e. the settle error {'SATURATES' if min(abs(l['settle']) / l['bound'] for l in ledger) > 0.9 else 'stays below'} the Lean bound"
        f"{': the under-relaxation is DIFFERENTIAL (the +nu and -nu branches under-shoot in opposite directions, because the unrelaxed part is the response to the nudge itself), so symmetric nudging does NOT cancel it -- the Lean caveat (cancels common-mode settle error only when the two branches share it) applies: they do not share it here' if min(abs(l['settle']) / l['bound'] for l in ledger) > 0.9 else ''}. "
        "The organism's real sampling budget is 4 replicas, not 1500: see test_LangevinEstimatorRefinement.py.",
        "The Lean file's warning that smallness of the settle error is a runtime premise is borne out: the premise is met only to ~10% at the default settle length (the numbers above give the exact debts). "
        "VERDICT NOTE (independent audit): NOT_TESTABLE, not MATCH -- the ledger telescopes by construction and |settle| <= (eps_minus + eps_plus)/(2 nu) is the triangle inequality, so neither can fail for any organism output; the debt sizes are informative only.")

# ---- Row 3. EP scheduler contract: parameter blocks frozen during the three measurements; only the reciprocal fast coupling is written --------------------------------------
_, lr = G13.build(G13.CAND, "native", 101, 80)
oS = make_body_org(body_kw=dict(n_hidden=1, modules=1, mu_h=-0.2, g_h=1.0, s6_h=1.0, lam=0.0), phys_kw=dict(clamp_strength=H_CLAMP), triad=True, rng_seed=(102, 202, 0, 80))
oS.C = CE.copy()
rT = np.random.default_rng(3114)
oS.T = ow.project_T((0.1 * (rT.standard_normal(oS.T.shape) + 1j * rT.standard_normal(oS.T.shape))).astype(np.complex128), oS.t_cap, "all")


def block_hash(o):
    h = hashlib.sha256()
    for arr in (o.C, o.T, o.mask):
        h.update(np.ascontiguousarray(arr).tobytes())
    h.update(repr(o.body).encode())
    h.update(repr(o.phys).encode())
    h.update(repr((o.t_cap, o.t_scope)).encode())
    return h.hexdigest()


events = []
orig_langevin = L2S.langevin


def spy(w0, org_, rng_, steps, cue=None, cue_mask=None, target=None, nudge=0.0, burn_in=None, samples=0, stride=1, mu_extra=None):
    h_before = block_hash(org_)
    out = orig_langevin(w0, org_, rng_, steps, cue, cue_mask, target, nudge, burn_in, samples, stride, mu_extra=mu_extra)
    events.append((float(nudge), h_before == block_hash(org_)))
    return out


Bw = 8
cb = np.zeros((Bw, 16)); cb[:, 0] = PHI_C
mb = np.zeros((Bw, 16), dtype=bool); mb[:, 0] = True
rW = np.random.default_rng(4114)
free_w, _ = ow.langevin(ow.init_state(rW, Bw, NE), oS, rW, 856, cb, mb)
C_before, T_before, mask_before = oS.C.copy(), oS.T.copy(), oS.mask.copy()
hash_before = block_hash(oS)
L2S.langevin = spy
try:
    lr.write(oS, free_w, np.array([IM]), cb, mb, np.full(16, THETA_T), +1.0, np.zeros(NE))
finally:
    L2S.langevin = orig_langevin
dC = oS.C - C_before
changed = np.argwhere(np.abs(dC) > 0)
Wmask = np.zeros((NE, NE), dtype=bool)
Wmask[IM, :32] = True
Wmask[:32, IM] = True
Wmask[IM, IM] = True
inside_W = bool(all(Wmask[i, j] for i, j in changed))
frozen_during = all(ev_[1] for ev_ in events)
T_unchanged = bool(np.array_equal(oS.T, T_before)) and bool(np.array_equal(oS.mask, mask_before))
# inventory of where the candidate chain assigns org.C / org.T (AST), to document which blocks have write paths at all
files = [ND + "/two_system/learners_2s.py", ND + "/v08/learners_v08.py", ND + "/v09/gate_v09.py", ND + "/v09/learners_v091.py", ND + "/v09/learners_v092.py",
         ND + "/v09/learners_v010_dev.py", ND + "/v09/learners_v011_dev.py", ND + "/v09/learners_v012_dev.py", ND + "/v09/learners_v013_dev.py", ND + "/w1/learners_w1.py"]
writers = {"C": set(), "T": set()}


class _V(ast.NodeVisitor):
    def __init__(self, stem):
        self.stem, self.cls, self.fn = stem, [], []

    def visit_ClassDef(self, node):
        self.cls.append(node.name)
        self.generic_visit(node)
        self.cls.pop()

    def visit_FunctionDef(self, node):
        self.fn.append(node.name)
        self.generic_visit(node)
        self.fn.pop()

    def visit_Assign(self, node):
        for tg in node.targets:
            for sub in ast.walk(tg):
                if isinstance(sub, ast.Attribute) and sub.attr in ("C", "T") and isinstance(sub.value, ast.Name) and sub.value.id in ("org", "o") and self.fn:
                    writers[sub.attr].add(f"{self.stem}:{(self.cls[-1] + '.') if self.cls else ''}{self.fn[-1]}")
        self.generic_visit(node)


for fpath in files:
    _V(os.path.basename(fpath)[:-3]).visit(ast.parse(open(fpath).read()))
# the online T write of W1 (RewardSegEP.write) is dead code in the candidate: the MRO resolves write() to V010j -> ... -> TwoSystemEP.write
import learners_v013_dev as _V13  # noqa: E402
import learners_w1 as _LW1  # noqa: E402
base_write_dead = (_V13.V013d.write is not _LW1.RewardSegEP.write) and (L2S.TwoSystemEP.write is not _LW1.RewardSegEP.write)
succ_attrs = [k for k in list(vars(oS)) + list(vars(lr)) if "succ" in k.lower() or "overlay" in k.lower()]
herm_dev = float(np.max(np.abs(oS.C - oS.C.conj().T)))
sleepers = sorted(writers["T"])
writersC = sorted(writers["C"])
ok3 = frozen_during and len(events) == 2 and {e_[0] for e_ in events} == {1.0, -1.0} and inside_W and T_unchanged and not succ_attrs and herm_dev == 0.0
add_row(MODULE, ["epMeasurementState_safe", "epUpdateState_trainable_iff", "epMeasurementState", "epUpdateState"],
        ["learners_2s.TwoSystemEP.write", "learners_v010_dev.V010j.write", "learners_2s.TwoSystemEP.sleep", "learners_v092.TwoSystemV092.sleep", "organism_w1.Organism.checkpoint_bytes"],
        "During every free / +nu / -nu measurement all parameter blocks are frozen and the directed overlay and K_succ are off; in the update state only the reciprocal fast energy coupling is trainable",
        "PARTIAL" if ok3 else "MISMATCH",
        "write: measurements leave (C, T, mask, body, phys) unchanged; the update touches only C on the register's bonds; no directed overlay / K_succ exists",
        f"candidate write on a 33-unit organism with a random triadic T: {len(events)} langevin measurements (nudge {[e_[0] for e_ in events]}) each left the parameter blocks byte-identical: {frozen_during}; "
        f"the update changed {len(changed)} entries of C, all inside the register's write mask (units x P/L, P/L x units): {inside_W}; T/mask/body/phys unchanged by the write: {T_unchanged}; "
        f"C Hermitian after the write (dev {herm_dev:.0e}); attributes naming a directed overlay or successor line: {succ_attrs or 'none'}. "
        f"AST inventory (file:Class.function) of assignments to org.C in the candidate chain: {writersC}; to org.T: {sleepers}; the online T write of RewardSegEP.write is dead code in the candidate (write() resolves to TwoSystemEP.write): {base_write_dead}",
        "byte-identical hashes (sha256 of C, T, mask, body, phys); exact set containment",
        TEST_FILE,
        "Partial because the Lean contract is the FIRST bridge ('K_slow, directed overlay, K_succ, natural frequency, clamp/target, readout all frozen'): the organism satisfies it for the wake EP window "
        "(C = K_fast is the only block written; there is no directed overlay, no K_succ, no natural frequency), BUT it adds a slow organ T that is written by sleep() (heterosynaptic-pruned EP "
        "contrast of triple moments, plus the rule organ of V092) -- exactly the 'K_slow write law is new, uncertified ground' that two_system/PRIOR_ART.md flags. The sleep window is not an EP "
        "measurement window of the Lean contract. Also T is swapped (set to None / T_rule) inside the engagement contexts organ_off and V092.episode: a temporary block substitution, restored in finally. "
        "Between the free settle and the nudged runs of ONE probe, TwoSystemEP.episode calls crm_key for an uncommitted register, rewriting that register's P-H key rows: each measurement is frozen, but the free and nudged "
        "measurements of that probe do not share a coupling matrix, so the nudged runs start from a free sample of the pre-update ensemble (an extra transient, common to +nu and -nu, absorbed by the settle error).",
        "LEAN -> ORGANISM design flow (confirmed): two_system/PRIOR_ART.md cites epUpdateState_trainable_iff to forbid treating K_slow as certified-trainable; v0.7+ writes T only in an explicit sleep phase "
        "with a cold-commit legality gate and exact restore (T0 copy) rather than online.")

finish(MODULE, TEST_FILE)
