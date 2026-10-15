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

MODULE = "CenteredEPRefinesTwoSlotProtectedUpdate"
TEST_FILE = "test_CenteredEPRefinesTwoSlotProtectedUpdate.py"
"""CenteredEPRefinesTwoSlotProtectedUpdate.lean: centered EP conditional residual decomposition for a protected two-slot update.
  centeredEPContrast_full_decomposition (six-stage exact ledger: nudge, settle, sampling, calibration, observation errors),
  scalarCenteredEPContrast_full_decomposition, epDeviceWriteResidual / epProjectionResidual / epProtectedAlignmentResidual,
  centeredEP_physicalUpdate_sub_regularizedProtectedUpdate (8 debts), protectedTwoSlot_finiteTempEP, protectedReadoutPath_preserves,
  centeredEP_exactRefinement_of_zeroResiduals.
Organism: the candidate's EP write (learners_2s.TwoSystemEP.write via V010j.write) on the 3-unit star P0 (clamped) -- H32 -- L16 (nudged), exact Gibbs reference by quadrature;
whether the organism implements the protected-innovation update at all is audited from the code."""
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


def build(seed=(101, 202, 0, 80), cA=cA0, cB=cB0):
    o = make_body_org(body_kw=BODYKW, phys_kw=dict(clamp_strength=H_CLAMP), rng_seed=seed)
    C = np.zeros((o.N, o.N), dtype=np.complex128)
    C[IA, IM], C[IM, IA] = cA, np.conj(cA)
    C[IB, IM], C[IM, IB] = cB, np.conj(cB)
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


# ---- Row 1. the six-stage exact ledger with the organism's real stages ----------------------------------------------------------------------------------------------------------
t0 = time.time()
d = 1e-3
gA = complex((ev(cA0 + d, cB0, 0)["loss"] - ev(cA0 - d, cB0, 0)["loss"]) / (2 * d), (ev(cA0 + 1j * d, cB0, 0)["loss"] - ev(cA0 - 1j * d, cB0, 0)["loss"]) / (2 * d))
nu = 1.0
Mp, Mm = ev(cA0, cB0, +nu), ev(cA0, cB0, -nu)
Meq_p, Meq_m = np.conj(Mp["MX"][0]), np.conj(Mm["MX"][0])                  # exact equilibrium M[P0, H32] at +nu (toward) / -nu (away)
exact = -gA                                                                  # organism sign: contrast ~ -d_K<L>
equil = (Meq_p - Meq_m) / (2 * nu)                                           # exact centered contrast at finite nu
B = 1500
r = np.random.default_rng(8115)
cb_ = np.zeros((B, 16)); cb_[:, 0] = PHI_C
mb_ = np.zeros((B, 16), dtype=bool); mb_[:, 0] = True
tb_ = np.zeros((B, 16)); tb_[:, 0] = THETA_T
free, _ = ow.langevin(ow.init_state(r, B, NE), org, r, 3000, cb_, mb_)
ph = org.phys
_, s_to = ow.langevin(free, org, np.random.default_rng(8116), 856, cb_, mb_, tb_, +nu, ph.ep_burn_in, ph.ep_samples, ph.ep_stride)
_, s_aw = ow.langevin(free, org, np.random.default_rng(8116), 856, cb_, mb_, tb_, -nu, ph.ep_burn_in, ph.ep_samples, ph.ep_stride)
Mo_p, Mo_m = ow.pair_moments(s_to)[IA, IM], ow.pair_moments(s_aw)[IA, IM]
settled = (Mo_p - Mo_m) / (2 * nu)                                           # population observable at the default settle budget
# single real writes (B = 4 replicas) from the candidate's own learner
_, lr = G13.build(G13.CAND, "native", 101, 80)
singles = []
for k in range(12):
    o = build(seed=(7000 + k, 202, 0, 80))
    rr = np.random.default_rng(11000 + k)
    cb = np.zeros((4, 16)); cb[:, 0] = PHI_C
    mb = np.zeros((4, 16), dtype=bool); mb[:, 0] = True
    fr, _ = ow.langevin(ow.init_state(rr, 4, NE), o, rr, 856, cb, mb)
    Cb = o.C.copy()
    lr.write(o, fr, np.array([IM]), cb, mb, np.full(16, THETA_T), +1.0, np.zeros(NE))
    singles.append((o.C - Cb)[IA, IM] / lr.eta)
t_ledger = time.time() - t0
led = []
for k, meas in enumerate(singles):
    # Lean stages: measured = calibrated = sampled (no calibration or readout stage in the organism), settled = population at the default budget, equilibrium = exact finite-nu
    nudge_err = equil - exact
    settle_err = settled - equil
    sampling_err = meas - settled
    calib_err = 0.0
    obs_err = 0.0
    total = exact + nudge_err + settle_err + sampling_err + calib_err + obs_err
    led.append((abs(meas - total), nudge_err, settle_err, sampling_err))
ident = max(l[0] for l in led)
sampling_sd = float(np.std([l[3] for l in led]))
ok1 = ident < 1e-12
add_row(MODULE, ["centeredEPContrast_full_decomposition", "scalarCenteredEPContrast_full_decomposition", "CenteredEPScalarTelemetry", "centeredNudgeError", "centeredSettleError",
                 "centeredSamplingError", "centeredCalibrationError", "centeredObservationError"],
        ["learners_2s.TwoSystemEP.write", "organism_w1.langevin", "v05.organism.pair_moments"],
        "measured contrast = exact gradient + nudge + settle + sampling + calibration + observation error (exact algebra), each stage a named physical boundary",
        "NOT_TESTABLE" if ok1 else "MISMATCH",   # independent audit: telescoping ledger cannot fail
        "ledger residual 0; for the organism calibration = observation = 0 (no calibrated readout stage: measured = sampled = the float64 pair-moment contrast)",
        f"P0-H32 bond, complex contrast, 12 real B=4 writes: ledger identity err {ident:.0e}; exact gradient {exact:+.5f}; nudge error (nu=1) {equil-exact:+.5f}; settle error (default 600-step burn-in, population) {settled-equil:+.5f}; "
        f"sampling error per write: sd {sampling_sd:.4f} (mean {np.mean([l[3] for l in led]):+.4f}); calibration 0; observation 0; time {t_ledger:.0f}s",
        "1e-12 (exact algebra)",
        TEST_FILE,
        "The Lean ledger is the right audit instrument and the organism's stages map onto it with two of the six identically zero. The Lean file says nothing about sizes; here the dominant debts are settle (one-signed) "
        "and sampling (zero-mean). 'Calibration' would be the place for a settle-length correction (rescale by 1/(1-settle)), which the organism does not apply.",
        "PRIOR_ART_W1_POSTREG.md listed this file as a DECLINED 'unused instrument'; this test is its first use. "
        "VERDICT NOTE (independent audit): NOT_TESTABLE, not MATCH -- the six-stage ledger telescopes by construction (each stage error is a difference of consecutive estimators), so the identity cannot fail for any organism output; the stage sizes are informative only.")

# ---- Row 2. device write residual: what the physical C does versus the nominal write eta * contrast ------------------------------------------------------------------------------
def device_residual(cA_start, seed, eta_override=None):
    o = build(seed=(seed, 202, 0, 80), cA=cA_start)
    rr = np.random.default_rng(12000 + seed)
    Bn = 64
    cb = np.zeros((Bn, 16)); cb[:, 0] = PHI_C
    mb = np.zeros((Bn, 16), dtype=bool); mb[:, 0] = True
    tg = np.full(16, THETA_T)
    fr, _ = ow.langevin(ow.init_state(rr, Bn, NE), o, rr, 856, cb, mb)
    state = copy.deepcopy(o.rng.bit_generator.state)
    o_ref = dataclasses.replace(o, C=o.C.copy())
    Cb = o.C.copy()
    eta_saved = lr.eta
    if eta_override is not None:
        lr.eta = eta_override                                                # an artificially large step so that the entry cap binds
    try:
        lr.write(o, fr, np.array([IM]), cb, mb, tg, +1.0, np.zeros(NE))
    finally:
        eta_used, lr.eta = lr.eta, eta_saved
    r2 = np.random.default_rng()
    r2.bit_generator.state = state
    sd = int(r2.integers(2 ** 63))                                           # the seed TwoSystemEP.write draws from org.rng
    tgt = np.repeat(tg[None, :], Bn, axis=0)
    contrast, _, _ = organism_contrast(o_ref, fr, cb, mb, tgt, lr.nu, sd, mu_extra=np.zeros(NE))
    W = np.zeros((NE, NE), dtype=bool)
    W[IM, :32] = True
    W[:32, IM] = True
    W[IM, IM] = True
    nominal = Cb + np.where(W, eta_used * contrast, 0.0)                     # before + eta * contrast on the write mask (the "nominal projected EP write")
    return o.C - nominal, float(np.abs(o.C[IA, IM])), float(np.abs(nominal[IA, IM])), o.C, nominal


res_norm, mag_norm, _, _, _ = device_residual(cA0, 7101)
res_cap, mag_cap, mag_nom_cap, Cafter_cap, nominal_cap = device_residual(cA0, 7102, eta_override=100.0)
dev_norm = float(np.max(np.abs(res_norm)))
dev_cap = float(np.max(np.abs(res_cap)))
phase_kept = float(abs(np.angle(Cafter_cap[IA, IM] * np.conj(nominal_cap[IA, IM]))))
ok2 = dev_norm < 1e-14 and abs(mag_cap - 6.0) < 1e-12 and mag_nom_cap > 6.0 and dev_cap > 1.0 and phase_kept < 1e-12
add_row(MODULE, ["epDeviceWriteResidual", "epProjectionResidual"], ["learners_2s.TwoSystemEP.write", "v05.organism.project (mask, Hermitian, |C| <= entry_cap = 6)"],
        "The physical result differs from the nominal EP write by an explicit device residual (and a projection residual if the implemented direction differs from the exact one)",
        "MATCH" if ok2 else "MISMATCH",
        "residual = physicalAfter - (before - step * contrast * direction) = 0 when the device applies the nominal write; nonzero only where the device deviates",
        f"normal write (eta=0.05, |C_AM|={mag_norm:.2f}): max|C_after - (C_before + eta*contrast on the write mask)| = {dev_norm:.1e} (the write is nominal); "
        f"cap case (eta forced to 100 so the nominal |C| = {mag_nom_cap:.1f} > 6): physical |C| = {mag_cap:.9f}, device residual {dev_cap:.2f} (the cap clip), phase preserved to {phase_kept:.0e}",
        "1e-14 for the nominal case; the cap case checked as magnitude exactly 6 with the phase kept",
        TEST_FILE,
        "The organism's device residuals are the Hermitian projection (zero for a Hermitian contrast), the structural mask (excludes P-L and cross-module H-H bonds), and the entry cap (clip at |C| = 6, which "
        "the v09 guard check says trained organisms never reach). The Lean 'projection residual' (implemented direction vs exact protected innovation) does not exist: the organism's direction is the raw EP contrast.",
        "")

# ---- Row 3. the protected-innovation update itself is NOT implemented ------------------------------------------------------------------------------------------------------------------
import inspect  # noqa: E402
import learners_v013_dev as _V13  # noqa: E402
hits = {}
for modname in ("learners_w1", "learners_2s", "learners_v08", "learners_v091", "learners_v092", "learners_v010_dev", "learners_v011_dev", "learners_v012_dev", "learners_v013_dev"):
    mod = __import__(modname)
    src = inspect.getsource(mod)
    hits[modname] = {k: src.lower().count(k) for k in ("innovation", "gram", "orthogonal", "ridge", "protectedreadout")}
cites = [m for m, h in hits.items() if h["innovation"]]
code_hits = {m: {k: v for k, v in h.items() if v} for m, h in hits.items() if any(h.values())}
add_row(MODULE, ["protectedTwoSlot_finiteTempEP", "protectedReadoutPath_preserves", "centeredEP_physicalUpdate_sub_regularizedProtectedUpdate", "epProtectedAlignmentResidual",
                 "centeredEP_exactRefinement_of_zeroResiduals", "norm_centeredEP_physicalUpdate_sub_regularizedProtectedUpdate_le"],
        ["learners_v013_dev.V013a.slow_accuracy / _protected_set", "learners_v010_dev (R4 retention machinery)"],
        "A scalar parameter moves a learned readout only along a supplied protected innovation (orthogonal to committed cues): committed readouts are exactly unchanged, and the EP-vs-ridge gain mismatch is an explicit residual",
        "NOT_IMPLEMENTED",
        "protectedInnovationUpdate / regularizedProtectedInnovationGain computed from the committed-cue family; EP direction projected off it",
        f"no function in the candidate chain forms an innovation vector or ridge gain; keyword audit (counts of 'innovation'/'gram'/'orthogonal'/'ridge' in the learner sources): {code_hits or 'only the citation in the learners_v013_dev docstring'}. "
        "What exists instead is V013a's committed-memory SLEEP ACCEPTANCE: a sleep is accepted only if the slow store's answers on the committed memories' own rewarded presentations do not get worse "
        "(an empirical retention guard on the validation set), and the register-level write gating (hold on success of a committed register, reopen on mismatch).",
        "n/a",
        TEST_FILE,
        "Lean hypotheses violated by the organism if one tried to apply the theorem: (i) orthonormal cue family (the organism's cues are random phase patterns, |cos| ~ 0.2-0.4, not orthonormal); "
        "(ii) a supplied target and ridge lambda (none); (iii) a linear readout functional of a state vector (the organ T enters through a cubic pair-product pathway and dense settle). "
        "The theorem's retention guarantee therefore says nothing about the organism's R3/R4 behaviour; the v0.10 DESIGN lists protected-innovation projection as a PLAN item ('R4: protected-innovation projection of the dense organ's EP write off committed-cue prototypes') "
        "and the R4 rung was met by register capacity/evidence gating instead.",
        "LEAN -> ORGANISM design influence (weak, conceptual): V013a's docstring cites RegularizedProtectedInnovation.lean ('protected addressed readouts are preserved') as the canon motivation for validating sleeps against committed memories "
        "rather than the recent archive; the guard follows the theorem's principle, not its construction. Its effect (v0.12 R3 failure on seed 73 -> v0.13) is outside this snapshot's verifiable record.")

finish(MODULE, TEST_FILE)
