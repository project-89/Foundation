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

MODULE = "Zeeman"
TEST_FILE = "test_Zeeman.py"
"""Zeeman.lean: the phase-clamp input channel E_in(theta) = - sum h_i cos(theta_i - phi_i) is periodic, bounded below, has the DIAGONAL gradient h_k sin(theta_k - phi_k),
and both the field strength h (zeemanEarMagEP) and the reference phase phi (zeemanEarPhaseEP) are EP-trainable.
Organism: the EAR cue clamp in organism_w1.langevin (drive[:, P] = clamp_strength * exp(i cue) on observed sites; GATE_SCOPED_v0.md: 'EAR: soft Zeeman clamp (EP-legal: Zeeman.lean:107)')."""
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


rng = np.random.default_rng(1113)

# ---- Row 1. force field: the organism's clamp is -grad of the Lean Zeeman energy, diagonal (site k depends on site k only) -------------------------------------------------
N = 32
org = make_body_org(body_kw=dict(n_hidden=0, modules=1), phys_kw=dict(clamp_strength=6.0))
org.C = np.zeros((N, N), dtype=np.complex128)
n = 16
theta = rng.uniform(-np.pi, np.pi, n)
phi = rng.uniform(-np.pi, np.pi, n)
obs = np.ones(n, dtype=bool)
obs[[1, 6, 12]] = False
h = np.where(obs, org.phys.clamp_strength, 0.0)
w = np.ones((1, N), dtype=np.complex128)
w[0, :n] = np.exp(1j * theta)
cue = np.zeros((1, 16)); cue[0] = phi
Fd = (organism_force(org, w, cue, obs[None, :]) - organism_force(org, w))[0][:n]                  # the clamp force as the organism applies it
th_dot = phase_component(w[0, :n], Fd)
zeemanE = lambda th: -float(np.sum(h * np.cos(th - phi)))
d = 1e-6
fd = np.array([(zeemanE(theta + d * np.eye(n)[k]) - zeemanE(theta - d * np.eye(n)[k])) / (2 * d) for k in range(n)])
lean_grad = h * np.sin(theta - phi)                                         # zeeman_hasGradientAt / zeemanGrad_apply
e_lean_fd = float(np.max(np.abs(fd - lean_grad)))                           # the Lean gradient statement itself
e_org = float(np.max(np.abs(th_dot + lean_grad)))                           # organism phase velocity from the clamp = -grad E_in
# diagonality: perturb every OTHER unit arbitrarily; the clamp force on unit k does not move (constant external force); Hessian of E_in is diagonal
w2 = w.copy()
w2[0] = w2[0] * np.exp(1j * rng.uniform(-1, 1, N))
Fd2 = (organism_force(org, w2, cue, obs[None, :]) - organism_force(org, w2))[0][:n]
e_diag = float(np.max(np.abs(Fd2 - Fd)))                                    # drive is state-independent
hess = np.zeros((n, n))
for j in range(n):
    for k in range(n):
        e_j, e_k = d * np.eye(n)[j] * 1e3, d * np.eye(n)[k] * 1e3
        hess[j, k] = (zeemanE(theta + e_j + e_k) - zeemanE(theta + e_j - e_k) - zeemanE(theta - e_j + e_k) + zeemanE(theta - e_j - e_k)) / (4 * (1e3 * d) ** 2)
off = float(np.max(np.abs(hess - np.diag(np.diag(hess)))))
ok1 = e_lean_fd < 1e-7 and e_org < 1e-11 and e_diag < 1e-12 and off < 1e-4
add_row(MODULE, ["zeeman_hasGradientAt", "zeemanGrad (diagonal field)"], ["organism_w1.langevin (cue clamp drive on P)", "Physics.clamp_strength"],
        "(nabla E_in)_k = h_k sin(theta_k - phi_k): a diagonal per-site field; the organism's sensory clamp is exactly this force",
        "MATCH" if ok1 else "MISMATCH",
        "organism clamp phase velocity = -h_k sin(theta_k - cue_k) (h = clamp strength on observed sites, 0 on masked); depends on site k only",
        f"Lean gradient vs finite differences of zeemanEnergy: {e_lean_fd:.1e}; organism clamp phase velocity vs -zeemanGrad: {e_org:.1e}; clamp force changes by {e_diag:.0e} under arbitrary changes of all other units (state-independent); "
        f"off-diagonal Hessian of E_in: {off:.1e}",
        "1e-7 (FD), 1e-11 (float64), 1e-12 for the state-independence of the clamp force (difference of two float64 forces)",
        TEST_FILE,
        "Unit amplitude (see test_SpineDrive.py row 2: at amplitude a the organism's clamp phase stiffness is h/a). Masked sites carry h=0, which is the Lean's h >= 0 case.",
        "The clamp being a constant external force on the Wirtinger gradient (H_drive = -Re sum conj(w) u) is why the organism's input channel never creates a non-potential force.")

# ---- Row 2. bounded below: unit-amplitude bound, and what the organism does with amplitude --------------------------------------------------------------------------------
ths = rng.uniform(-np.pi, np.pi, (100000, n))
E_samples = -np.sum(h[None, :] * np.cos(ths - phi[None, :]), axis=1)
bound = -float(np.sum(np.abs(h)))
e_min = float(E_samples.min())
E_at_phi = zeemanE(phi)
Kfree = rand_sym(n, rng, scale=0.8)
driven = np.array([lean_kuramotoEnergy(Kfree / 2.0, t) + zeemanE(t) for t in ths[:2000]])
driven_bound = -float(np.sum(np.abs(Kfree / 2.0))) - float(np.sum(np.abs(h)))
# amplitude: one clamped Stuart-Landau unit, the ORGANISM's energy v05.energy plus its drive energy -Re(conj(w) u), scanned over amplitude at theta = cue
mu_p, g_p, s_p = v05.mu_g_vectors(org.body)
h1 = org.phys.clamp_strength
o1 = dataclasses.replace(org, C=np.zeros((N, N), dtype=np.complex128))
wz = np.zeros((1, N), dtype=np.complex128)
E_ref = float(organism_energy(o1, wz)[0])
amps = np.linspace(0.0, 6.0, 1201)
E_amp = []
for a_ in amps:
    wv = wz.copy()
    wv[0, 0] = a_ * np.exp(1j * phi[0])
    E_amp.append(float(organism_energy(o1, wv)[0]) - E_ref - h1 * a_)                    # + H_drive = -Re(conj(w) h e^{i phi}) = -h a at theta = phi
E_amp = np.array(E_amp)
Vmin = float(E_amp.min())
a_star = float(amps[int(np.argmin(E_amp))])
ok2 = e_min >= bound - 1e-12 and abs(E_at_phi - bound) < 1e-12 and float(driven.min()) >= driven_bound - 1e-12 and np.isfinite(Vmin)
add_row(MODULE, ["zeemanEnergy_bddBelow", "drivenEnergy_bddBelow", "bddBelow_range_add"], ["v05.organism.energy (Landau potential)", "organism_w1.langevin drive"],
        "E_in >= -sum|h_i| globally (periodicity), and kuramotoEnergy + zeemanEnergy >= -sum|K| - sum|h|; this is what keeps a Gibbs equilibrium (and EP) alive, unlike the omega-tilt -sum omega_i theta_i",
        "PARTIAL" if ok2 else "MISMATCH",
        f"unit amplitude: E_in >= {bound:.1f} with equality at theta = phi; driven total >= {driven_bound:.2f}",
        f"unit amplitude: min over 100000 random phases {e_min:.3f} >= {bound:.3f}; E_in(theta=phi) = {E_at_phi:.3f}; driven total min over 2000 samples {float(driven.min()):.3f} >= {driven_bound:.3f}. "
        f"With amplitude the organism energy of a clamped unit is V(a) - h a, minimised at a* = {a_star:.3f} with value {Vmin:.2f} < the unit-amplitude bound -h = {-h1:.1f}: boundedness is restored by the Landau quartic, not by the Lean bound",
        "1e-12",
        TEST_FILE,
        "Hypothesis gap (amplitude): the Lean bound is for unit amplitudes; the organism's clamped sensory unit lowers its energy by growing its amplitude (to a* = 2.0 at h=6 and 4.65 at h=96, observed 2.2 / 4.8 with thermal noise), so the numerical bound -sum|h| is violated "
        "by the organism's total energy while the energy stays finite (V quartic or sextic confinement, amp_max=6 guard). The EP premise (Gibbs equilibrium exists) therefore rests on the Landau confinement, not on zeemanEnergy_bddBelow alone.",
        "Zeeman.lean resolved 'THE FORK': the engine's token drive was a natural frequency omega (tilt, unbounded below, not EP-clean). The nursery organism inherited the clamp channel from the start (v0.2 'soft Zeeman clamp', "
        "EP-legal per Zeeman.lean:107) and never had an omega drive: a Lean result that fixed the input design before the organism was built.")

# ---- Row 3. EP-trainability of the ear: field strength h and reference phase phi, exact identity on the organism's energy ------------------------------------------------------
PHI0, THT = 0.4, 1.1
cA, cB = 0.30 * np.exp(1j * 0.5), 0.45 * np.exp(1j * (-0.8))
org3 = make_body_org(body_kw=dict(n_hidden=1, modules=1, mu_h=-0.2, g_h=1.0, s6_h=1.0, lam=0.0))
mu3, g3, s3 = v05.mu_g_vectors(org3.body)
PAR_P, PAR_M, PAR_L = (mu3[0], g3[0], s3[0]), (mu3[32], g3[32], s3[32]), (mu3[16], g3[16], s3[16])
T3 = org3.phys.T


def ear_identity(H0):
    def evz(hh, ph_, nu):
        lv = [dict(C=cA, e=hh * np.exp(1j * ph_), par=PAR_P), dict(C=cB, e=(nu / 16.0) * np.exp(1j * THT), par=PAR_L)]
        return star_expect(T3, PAR_M, lv, loss_on=1, theta_t=THT)

    dh, dp = 0.01 * H0, 1e-3
    gh = (evz(H0 + dh, PHI0, 0)["loss"] - evz(H0 - dh, PHI0, 0)["loss"]) / (2 * dh)                    # d_h <l>_free
    gp = (evz(H0, PHI0 + dp, 0)["loss"] - evz(H0, PHI0 - dp, 0)["loss"]) / (2 * dp)                    # d_phi <l>_free

    def du_mean(lam):
        wA = evz(H0, PHI0, lam)["wX"][0]
        return float(np.real(np.conj(wA) * np.exp(1j * PHI0))), float(H0 * np.imag(wA * np.exp(-1j * PHI0)))   # d_h u = Re(conj(w) e^{i phi}), d_phi u = h Im(w e^{-i phi})

    def rhs_pair(lam):
        p, m = du_mean(+lam), du_mean(-lam)
        return [(p[i] - m[i]) / (2 * lam) for i in (0, 1)]                                              # d/dlambda <d u>_{u - lambda l}

    R1, R2 = rhs_pair(0.1), rhs_pair(0.2)
    rh = [-(4 * a - b) / 3 for a, b in zip(R1, R2)]
    return gh, rh[0], gp, rh[1]


t0 = time.time()
res3 = {H0: ear_identity(H0) for H0 in (6.0, 1.0)}              # W1's clamp (6) and a soft ear (1) where d_h <l> is large enough to be informative
t_z = time.time() - t0
rel = {H0: (abs(r[0] - r[1]) / abs(r[0]), abs(r[2] - r[3]) / abs(r[2])) for H0, r in res3.items()}
ok3 = all(a < 3e-3 and b < 3e-3 for a, b in rel.values())
add_row(MODULE, ["zeemanEarMagEP", "zeemanEarPhaseEP", "zeeman_ear_mag_hasDerivAt", "zeeman_ear_phase_hasDerivAt"],
        ["v05.organism.energy / organism_w1.langevin clamp drive (energy side)", "star_expect (exact Gibbs quadrature of the organism's H)"],
        "BOTH h_i and phi_i of the ear are EP-clean: d_h <L>_free = -d_lambda|_0 <cos(theta - phi)>_nudged, d_phi <L>_free = -d_lambda|_0 <h sin(theta - phi)>_nudged (finiteTempEP with d_h u = cos, d_phi u = h sin)",
        "PARTIAL" if ok3 else "MISMATCH",
        "LHS (finite-difference of the free-ensemble loss in h, phi) == RHS (nudge response of the Zeeman observables)",
        "; ".join(f"clamp h={H0:g}: d_h LHS {r[0]:.3e} RHS {r[1]:.3e} (rel {rel[H0][0]:.1e}); d_phi LHS {r[2]:.4e} RHS {r[3]:.4e} (rel {rel[H0][1]:.1e})" for H0, r in res3.items()) +
        f" on the 3-unit star (P0 clamped -- hidden -- L16 nudged) with the organism's Landau parameters; time {t_z:.0f}s",
        "3e-3 relative (same quadrature/Richardson as test_FiniteTempEP)",
        TEST_FILE,
        "The identity holds on the organism's energy (numerical extension of the finite-ensemble Lean theorem to the continuum). BUT THE ORGANISM DOES NOT TRAIN ITS EAR: clamp_strength is a Physics constant "
        "(6, then 96 by a hand-set x16) and the cue phases are world inputs; the learner never forms a Zeeman contrast. So 'trainable' is a verified capability of the energy, unused by the organism. "
        "At the organism's stiff clamps the free-ensemble loss is nearly insensitive to h (d_h <l> ~ 1e-5), which is also why a hand-set number suffices there.",
        "A possible Lean -> organism lever (not implemented): the clamp stiffness (one of the most consequential hand-set numbers: G2 roughly doubles from x1 to x16, DERIVATION_MAP row 'clamp kappa', status P) is an EP-trainable parameter by this theorem, "
        "which would replace the hand-set x16 by a learned/derived one.")

finish(MODULE, TEST_FILE)
