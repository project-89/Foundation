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

MODULE = "CLR"
TEST_FILE = "test_CLR.py"
"""CLR.lean: clrDrift_eq_neg_grad_vonMisesPotential (N-CLR-GRAD): the bulk Shannon CLR drift  K_dot = eta [c R0(K) - 2K/r]  equals -dV/dK for the
von Mises potential V = eta [ -c log I0(K) + K^2/r ],  R0 = I1/I0 (Bessel.lean: d/dK log I0 = R0).
Organism: (1) the Bessel-ratio code the organism uses for its derived laws (v09/scipy_free_bessel.iv_ratio; learners_v091.THETA_STAR, learners_v010_dev.theta_join);
(2) the legacy v0.4 CLR recruitment channel (v04/learners.py GatedEP.clr_step, r0); (3) the candidate's actual coupling update (EP contrast, no CLR)."""
import importlib.util  # noqa: E402
from scipy import integrate  # noqa: E402

import scipy_free_bessel as SFB  # noqa: E402   (v09/scipy_free_bessel.py: the organism's own Bessel ratios)


# Lean definitions (Bessel.lean): I0 K = (1/pi) int_0^pi exp(K cos t) dt, I1 K = (1/pi) int_0^pi exp(K cos t) cos t dt, R0 = I1/I0
def lean_I0(K):
    return integrate.quad(lambda t: math.exp(K * math.cos(t)), 0.0, math.pi, epsabs=1e-13, epsrel=1e-13, limit=200)[0] / math.pi


def lean_I1(K):
    return integrate.quad(lambda t: math.exp(K * math.cos(t)) * math.cos(t), 0.0, math.pi, epsabs=1e-13, epsrel=1e-13, limit=200)[0] / math.pi


def lean_R0(K):
    return lean_I1(K) / lean_I0(K)


def lean_vonMisesPotential(eta, r, c, K):
    return eta * (-c * math.log(lean_I0(K)) + K ** 2 / r)


def lean_clrDrift(eta, r, c, K, R0=lean_R0):
    return eta * (c * R0(K) - 2 * K / r)


# ---- Row 1. the organism's own Bessel-ratio code against the Lean definition of R0 and the identity d/dK log I0 = R0 -----------------------------------
Ks = [0.0, 0.01, 0.1, 0.5, 1.0, 2.0, 2 / math.pi, 4.0, 6.0, 12.0, 30.0]
err_R0 = max(abs(SFB.iv_ratio(1, K) - lean_R0(K)) for K in Ks)
errs_logI0 = []
for K in Ks[1:-1]:
    h = 1e-5 * max(1.0, K)
    fd = (math.log(lean_I0(K + h)) - math.log(lean_I0(K - h))) / (2 * h)
    errs_logI0.append(abs(fd - SFB.iv_ratio(1, K)))                       # Bessel.hasDerivAt_log_I0 with the ORGANISM's ratio
e_log = max(errs_logI0)
# the organism's derived constants that use it
import learners_v091 as L91  # noqa: E402
theta_star_lean = 0.5 * (math.sqrt(math.pi / (4 * 16)) + (2.0 / 3.0) * lean_R0(4.0) ** 2)
e_theta = abs(L91.THETA_STAR - theta_star_lean)
import learners_v010_dev as V10  # noqa: E402
sn = lambda n, f=2.0 / 3.0, R=lean_R0(4.0): f * R ** 2 / math.sqrt(1.0 / n + (1 - 1.0 / n) * f * R ** 2)     # S(n) of the theta_join docstring
ok1 = err_R0 < 1e-12 and e_log < 1e-8 and e_theta < 1e-12
add_row(MODULE, ["clrDrift_eq_neg_grad_vonMisesPotential (via Bessel.hasDerivAt_log_I0)", "Bessel.R0"],
        ["v09/scipy_free_bessel.iv_ratio", "learners_v091.THETA_STAR", "learners_v010_dev.theta_join"],
        "R0(K) = I1(K)/I0(K) = d/dK log I0(K) (the identity the CLR gradient structure rests on), and the organism's derived thresholds use that R0",
        "MATCH" if ok1 else "MISMATCH",
        "iv_ratio(1, K) == R0(K) from the integral definitions; its integral is log I0",
        f"max over K in [0, 30] |iv_ratio(1,K) - R0_quadrature(K)| = {err_R0:.1e}; max|FD d/dK log I0 - iv_ratio(1,K)| = {e_log:.1e}; "
        f"learners_v091.THETA_STAR (= 1/2 (sqrt(pi/4d) + f R0(4)^2)) vs the quadrature R0: {e_theta:.1e}",
        "1e-12 for the ratio (continued fraction), 1e-8 for the finite-difference derivative",
        TEST_FILE,
        "Pure special-function identity: the organism uses R0 only through its familiarity/prototype laws (THETA_STAR, theta_join, the L1 separation law), "
        "NOT in a coupling flow. Lean's R0 is the real-valued function; the organism's is a pure-numpy continued fraction (the pinned runtime has no scipy).",
        "A place where the Lean-side Bessel canon is load-bearing for the organism: the derived sleep-clustering threshold theta* = (sqrt(pi/4d) + f R0(kappa_world)^2)/2 "
        "(DERIVATION_MAP D2; learners_v091.THETA_STAR, used by cluster_buckets) replaced a hand-set cluster threshold and is checked here against the Lean integral definition of R0.")

# ---- Row 2. N-CLR-GRAD itself, evaluated with the organism's R0 ------------------------------------------------------------------------------------------
worst = 0.0
for eta, r, c, K in [(0.05, 6.0, 1.0, 0.7), (0.02, 6.92, 0.6068, 2 / math.pi), (1.0, 3.0, -0.4, 1.3), (0.3, 10.0, 0.9, 4.0), (0.05, 6.0, 0.3, 0.05)]:
    h = 1e-6 * max(1.0, K)
    dV = (lean_vonMisesPotential(eta, r, c, K + h) - lean_vonMisesPotential(eta, r, c, K - h)) / (2 * h)
    drift_org = eta * (c * SFB.iv_ratio(1, K) - 2 * K / r)                  # clrDrift with the organism's R0
    worst = max(worst, abs(dV + drift_org))
ok2 = worst < 1e-8
add_row(MODULE, ["clrDrift_eq_neg_grad_vonMisesPotential", "vonMisesPotential", "clrDrift"], ["v09/scipy_free_bessel.iv_ratio"],
        "The bulk CLR drift is minus the gradient of the von Mises potential",
        "MATCH" if ok2 else "MISMATCH",
        "d/dK V(K) = -clrDrift(eta, r, c, K) for any c = cos(dphi), r, eta",
        f"5 parameter sets (including the 2/pi BKT point and a negative alignment): max|dV/dK + clrDrift(organism R0)| = {worst:.1e}",
        "1e-8 (central difference of the Lean potential, step 1e-6)",
        TEST_FILE,
        "Scalar identity. Lean scope (verbatim): the bulk channel is a gradient flow; K_BKT = 2/pi is IMPORTED, the 'repulsion from 2/pi' is a one-slice numeric cert, not flow-wide.",
        "")

# ---- Row 3. the legacy v0.4 CLR recruitment arm: GatedEP.clr_step IS clrDrift on bond magnitudes -------------------------------------------------------------
v04dir = ND + "/v04"
spec_o = importlib.util.spec_from_file_location("organism", v04dir + "/organism.py")
mod_o = importlib.util.module_from_spec(spec_o)
sys.modules["organism"] = mod_o                                              # v04/learners.py does `from organism import ...`
spec_o.loader.exec_module(mod_o)
spec_l = importlib.util.spec_from_file_location("learners_v04", v04dir + "/learners.py")
mod_l = importlib.util.module_from_spec(spec_l)
spec_l.loader.exec_module(mod_l)
rng = np.random.default_rng(1110)
org4 = mod_o.Organism.grow(mod_o.Body(n_hidden=8, modules=2, hermitian=True), [1, 101], [1])
Nn = org4.N
X = rng.standard_normal((Nn, Nn)) + 1j * rng.standard_normal((Nn, Nn))
C4 = 0.8 * (X + X.conj().T) / 2
np.fill_diagonal(C4, 0.0)
org4.C = C4.astype(np.complex128)
Wm = np.zeros((Nn, Nn), dtype=bool)
Wm[:16, 32:] = True
Wm[32:, :16] = True                                                           # P-H bonds in the write mask
samples = rng.uniform(-np.pi, np.pi, (40, 30, Nn))                            # phase samples (S, B, N) of the phase-only v0.4 body
gated = mod_l.GatedEP(clr=True, eta_clr=0.02, r_clr=6.0)
C_new = gated.clr_step(org4, samples, Wm)
# independent expectation from the Lean drift: |C|_new = |C| + clrDrift(eta, r, c=align, |C|) on masked bonds, phases unchanged, symmetrised
z = np.exp(1j * samples.reshape(-1, Nn))
Mmat = (np.conj(z).T @ z) / z.shape[0]
Kmag = np.abs(C4)
unit = np.where(Kmag > 1e-12, C4 / np.maximum(Kmag, 1e-300), 0.0)
align = np.real(Mmat * unit)
dK = np.zeros((Nn, Nn))
for i in range(Nn):
    for j in range(Nn):
        if Wm[i, j] and Kmag[i, j] > 1e-12:
            dK[i, j] = lean_clrDrift(0.02, 6.0, align[i, j], Kmag[i, j], R0=lean_R0)
dK = 0.5 * (dK + dK.T)
C_exp = C4 + dK * unit
e_clr = float(np.max(np.abs(C_new - C_exp)))
change = float(np.max(np.abs(C_new - C4)))
Kr = np.linspace(0.0, 6.0, 25)
e_r0 = float(max(abs(float(mod_l.r0(np.array([k]))[0]) - lean_R0(k)) for k in Kr))           # v04 power-series r0 vs the Lean integral definition, K in [0, entry_cap]
ok3 = e_clr < 1e-10 and change > 1e-6 and e_r0 < 1e-12
add_row(MODULE, ["clrDrift_eq_neg_grad_vonMisesPotential", "clr_eq_clrDrift"], ["v04/learners.py GatedEP.clr_step", "v04/learners.py r0 (power series)"],
        "The legacy v0.4 recruitment arm applies the bulk CLR to bond magnitudes: |C| <- |C| + eta_c (c R0(|C|) - 2|C|/r), c = E[cos(theta_j - theta_i + arg C_ij)]",
        "MATCH" if ok3 else "MISMATCH",
        "C_new = C + symmetrised clrDrift(eta, r, c = align, |C|) * unit(C) on the write mask",
        f"v0.4 GatedEP.clr_step on a random Hermitian 40-unit body (8 hidden, 40 x 30 phase samples): max|C_new - Lean-predicted| = {e_clr:.1e} (max change {change:.2e}); "
        f"its r0 power series vs the Lean integral R0 on [0, 6]: max error {e_r0:.1e}",
        "1e-10",
        TEST_FILE,
        "LEGACY ARM, NOT THE CANDIDATE: v04 (phase-only body, optional 'clr' flag, off in every later version). It is the only place in the lineage where the CLR is applied.",
        "Shows the Lean formula can be implemented faithfully in the organism lineage (K_dot = eta[c R0(K) - 2K/r]); it was an optional recruitment channel, superseded by EP contrast.")

# ---- Row 4. the candidate's coupling update is NOT the CLR -----------------------------------------------------------------------------------------------------
add_row(MODULE, ["clrDrift_eq_neg_grad_vonMisesPotential", "clr_is_gradient"], ["learners_2s.TwoSystemEP.write", "learners_w1.RewardSegEP.depress",
                                                                              "learners_v010_dev.V010j.write"],
        "If the organism uses the CLR for its coupling update, its drift should be eta [R0(K) cos(dphi) - 2 lambda K]",
        "NOT_IMPLEMENTED",
        "dK/dt = eta [c R0(K) - 2K/r] with a -2K/r restoring term and an R0(K) Hebbian-saturation",
        "the candidate (V013d) updates C by dC = eta (M(+nu) - M(-nu))/(2 nu) (pair-moment contrast) at reward-gated writes, then project() (cap |C| <= 6), plus multiplicative depression "
        "(1 - rho) on failure and an L1 soft-threshold on T (kappa_T); no -2K/r decay and no R0(K) factor. v05 EPAmp had an optional decay=0.",
        "n/a",
        TEST_FILE,
        "DERIVATION_MAP lists kappa_T as 'CLR-type renormalisation, needs theory (T)': the CLR fixed point R0(K*) = 2K*/r is the proposed derivation route for the shrinkage; not implemented.",
        "EP's contrast IS a gradient of a (free-ensemble loss) potential, so the candidate's learning has its own gradient structure (FiniteTempEP), but it is a different potential from the von Mises one.")

finish(MODULE, TEST_FILE)
