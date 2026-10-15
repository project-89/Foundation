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

MODULE = "SpineEP"
TEST_FILE = "test_SpineEP.py"
"""SpineEP.lean: EP on the spine.  energy_smul (A_H linear in K), gridUtility_eq_neg_energy, ep_on_spine_grid:
  d/dkappa gibbsMeanOf beta (gridUtility K0 kappa) L = -d/dlam|_0 gibbsMeanOf beta (gridUtility K0 kappa0 - lam L) (-energy K0)
for the Gibbs ensemble of spine coherence on an m-angle phase grid (unit amplitudes, one scalar coupling strength along a pattern K0).
Organism: the Stuart-Landau body's own Langevin on three STIFF-amplitude hidden units (mu_h = s6_h = 9, g_h = 0: V''(a=1) = 36), coupled by C = 2 kappa K0, i.e. the
spine ensemble realised by organism_w1.langevin; the K-face (score identity) and a common-random-number finite difference of the organism's ensemble are compared with the
grid (m=64) ensemble of the Lean statement."""

K0 = np.array([[0.0, 1.0, 0.6], [1.0, 0.0, 0.8], [0.6, 0.8, 0.0]])
T_PHYS = 0.05
BETA = 1.0 / T_PHYS
KAP0 = 0.15
IDX = [32, 33, 34]


# ---- Lean objects from SpineEP.lean / Spine.lean / FiniteTempEP.lean ---------------------------------------------------------------------------------------------
def lean_gridStates(m, n=3):
    th1 = 2 * np.pi * np.arange(m) / m                                       # gridState: oscillator i at angle 2 pi g(i)/m, unit amplitude
    grids = np.meshgrid(*([th1] * n), indexing="ij")
    return [g.ravel() for g in grids]


def lean_energy_grid(K, th):
    """Spine.energy K s = - sum_ij K_ij a_i a_j cos(phi_i - phi_j) at unit amplitude."""
    n = len(th)
    return -sum(K[i, j] * np.cos(th[i] - th[j]) for i in range(n) for j in range(n))


def L_of(th):
    return -np.cos(th[0] - th[1]) - 0.5 * np.cos(th[1] - th[2] - 0.4)


def gm(beta, u, A):
    w = np.exp(beta * (u - u.max()))
    return float(np.sum(A * w) / np.sum(w))


def grid_ep(m, K0_mat=K0, kappa0=KAP0, delta=1e-4):
    th = lean_gridStates(m)
    E0 = lean_energy_grid(K0_mat, th)
    Lg = L_of(th)
    lhs = (gm(BETA, -(kappa0 + delta) * E0, Lg) - gm(BETA, -(kappa0 - delta) * E0, Lg)) / (2 * delta)        # d_kappa <L>
    u0 = -kappa0 * E0                                                                                           # gridUtility
    rhs = -((gm(BETA, u0 - delta * Lg, -E0) - gm(BETA, u0 + delta * Lg, -E0)) / (2 * delta))                  # -d_lam <d_kappa u>_{u - lam L}
    cov = BETA * (gm(BETA, u0, Lg * (-E0)) - gm(BETA, u0, Lg) * gm(BETA, u0, -E0))                              # beta Cov(L, d_kappa u)
    return lhs, rhs, cov, gm(BETA, u0, Lg)


# ---- Row 1. the Lean statements on the grid, and the grid -> continuum convergence (scope gap quantified) ----------------------------------------------------------
# energy_smul / gridUtility_eq_neg_energy
th_t = lean_gridStates(8)
E1 = lean_energy_grid(K0, th_t)
e_smul = float(np.max(np.abs(lean_energy_grid(0.37 * K0, th_t) - 0.37 * E1)))                              # energy (c K) = c energy K
rows_grid = []
for m in (6, 8, 12, 16, 24, 32, 48, 64):
    lhs, rhs, cov, Lmean = grid_ep(m)
    rows_grid.append((m, lhs, rhs, cov, Lmean))
e_id = max(max(abs(r[1] - r[2]), abs(r[1] - r[3])) for r in rows_grid)
ref = rows_grid[-1][1]
conv = [(r[0], abs(r[1] - ref)) for r in rows_grid]
# organism's coupling energy is linear in C, the hu premise: d(-H)/d C_ij = Re(w_i conj w_j) (checked in test_FiniteTempEP); here the smul statement on the organism energy
orgl = make_body_org(body_kw=dict(n_hidden=3, modules=1, mu_h=9.0, g_h=0.0, s6_h=9.0, lam=0.0), phys_kw=dict(dt=0.005))
rng_e = np.random.default_rng(1112)
w_r = rng_e.uniform(0.9, 1.1, orgl.N) * np.exp(1j * rng_e.uniform(-np.pi, np.pi, orgl.N))
Cz = np.zeros((orgl.N, orgl.N), dtype=np.complex128)
Cz[np.ix_(IDX, IDX)] = 2 * KAP0 * K0
H_0 = float(organism_energy(dataclasses.replace(orgl, C=np.zeros_like(Cz)), w_r[None, :])[0])
H_1 = float(organism_energy(dataclasses.replace(orgl, C=Cz), w_r[None, :])[0]) - H_0
H_2 = float(organism_energy(dataclasses.replace(orgl, C=0.37 * Cz), w_r[None, :])[0]) - H_0
e_org_smul = abs(H_2 - 0.37 * H_1)
ok1 = e_smul < 1e-12 and e_id < 1e-6 and e_org_smul < 1e-12 and conv[-2][1] < 1e-6
add_row(MODULE, ["energy_smul", "gridUtility_eq_neg_energy", "ep_on_spine_grid"], ["v05.organism.energy (coupling energy linear in C)"],
        "Gibbs ensemble of spine coherence on an m-angle grid obeys d_kappa <L> = -d_lambda|_0 <d_kappa u>_{u - lambda L} = beta Cov(L, d_kappa u); A_H is linear in K",
        "MATCH" if ok1 else "MISMATCH",
        "LHS = RHS = beta Cov on the grid for every m; energy(cK) = c energy(K); the grid derivative converges to its continuum value as m grows",
        f"n=3, K0 = [[0,1,.6],[1,0,.8],[.6,.8,0]], kappa0={KAP0}, beta={BETA:g}, L = -cos(t1-t2) - 0.5 cos(t2-t3-0.4): max over m in {{6..64}} of |LHS - RHS|, |LHS - beta Cov| = {e_id:.1e}; "
        f"grid EP gradient: " + ", ".join(f"m={r[0]}: {r[1]:+.6f}" for r in rows_grid) + f"; |g(m) - g(64)| for m = 32/48: {conv[5][1]:.1e}/{conv[6][1]:.1e}; "
        f"energy_smul {e_smul:.0e}; the organism's coupling energy is linear in C: {e_org_smul:.0e}",
        "1e-6 (finite-difference derivatives, step 1e-4); 1e-12 for the linearity statements",
        TEST_FILE,
        "Lean scope: finite phase GRID (m angles), unit amplitude, one scalar strength along a fixed pattern. The grid derivative is NOT the continuum one for coarse grids (see the "
        "m-table in the output column): the grid scope gap vanishes only once m resolves the Gibbs concentration beta*kappa*K.",
        "")

# ---- Row 2. the organism's own Langevin realises the spine ensemble and reproduces the K-face of the EP identity ---------------------------------------------------------------
def run_org(kappa, B, seed, steps=5500, burn=2000, stride=10, dt=0.005):
    o = make_body_org(body_kw=dict(n_hidden=3, modules=1, mu_h=9.0, g_h=0.0, s6_h=9.0, lam=0.0), phys_kw=dict(dt=dt))
    C = np.zeros((o.N, o.N), dtype=np.complex128)
    C[np.ix_(IDX, IDX)] = 2 * kappa * K0                                  # H_org = -1/2 Re sum C conj(w) w = -kappa sum K0 a a cos = kappa * energy(K0) at a = 1
    o.C = C
    r = np.random.default_rng(seed)
    w0 = ow.init_state(r, B, o.N)
    w0[:, IDX] = np.exp(1j * 0.15 * r.standard_normal((B, 3)))                    # start near the ordered state: phase differences relax in ~3 time units, not ~10
    _, s = ow.langevin(w0, o, r, steps, burn_in=burn, samples=1, stride=stride)          # (S, B, N), the organism's own settle
    w = s[:, :, IDX]
    ph = np.angle(w)
    L = L_of([ph[..., 0], ph[..., 1], ph[..., 2]])
    S = sum(K0[i, j] * np.real(np.conj(w[..., i]) * w[..., j]) for i in range(3) for j in range(3))          # d(-H)/d kappa (amplitude weighted)
    Sph = sum(K0[i, j] * np.cos(ph[..., i] - ph[..., j]) for i in range(3) for j in range(3))               # unit-amplitude (Lean spine) observable on the same samples
    aa = np.array([[np.mean(np.abs(w[..., i]) * np.abs(w[..., j])) for j in range(3)] for i in range(3)])
    return L, S, aa, float(np.mean(np.abs(w))), Sph


t0 = time.time()
Bn, dk = 2000, 0.02
Lp, Sp, aap, amp_p, Sphp = run_org(KAP0 + dk, Bn, 5111)
Lm, Sm, aam, amp_m, Sphm = run_org(KAP0 - dk, Bn, 5111)                         # same seed: common random numbers across the +/- runs
t_org = time.time() - t0
fd_r = (Lp.mean(axis=0) - Lm.mean(axis=0)) / (2 * dk)
fd_est, fd_se = float(fd_r.mean()), float(fd_r.std() / math.sqrt(Bn))
# covariance (K-face) estimator at kappa0: average of the two runs' beta Cov(L, d_kappa u)
def cov_est(L, S):
    Lc, Sc = L - L.mean(), S - S.mean()
    return BETA * float(np.mean(Lc * Sc))


def cov_groups(L, S, ng=10):
    gs = []
    for g_ in range(ng):
        sl = slice(g_ * Bn // ng, (g_ + 1) * Bn // ng)
        gs.append(BETA * float(np.mean((L[:, sl] - L[:, sl].mean()) * (S[:, sl] - S[:, sl].mean()))))
    return float(np.std(gs) / math.sqrt(ng))


cov_p, cov_m = cov_est(Lp, Sp), cov_est(Lm, Sm)
cov_avg = 0.5 * (cov_p + cov_m)
cov_phase = 0.5 * (cov_est(Lp, Sphp) + cov_est(Lm, Sphm))                    # same samples, unit-amplitude observable
cov_se = 0.5 * math.sqrt(cov_groups(Lp, Sp) ** 2 + cov_groups(Lm, Sm) ** 2)
# the organism's amplitude-weighted coupling: K_eff = K0 * <a_i a_j> (measured); the amplitude-corrected spine prediction
aa_mean = 0.5 * (aap + aam)
K0_eff = K0 * aa_mean
pred_cov_plain = grid_ep(64, K0, KAP0)[2]
pred_cov_corr = grid_ep(64, K0_eff, KAP0)[2]
pred_fd_plain = grid_ep(64, K0, KAP0, delta=dk)[0]
pred_fd_corr = grid_ep(64, K0_eff, KAP0, delta=dk)[0]
Lmean_org = 0.5 * (Lp.mean() + Lm.mean())
Lmean_grid_pm = 0.5 * (grid_ep(64, K0_eff, KAP0 + dk)[3] + grid_ep(64, K0_eff, KAP0 - dk)[3])
dev_L = abs(0.5 * (Lp.mean() + Lm.mean()) - Lmean_grid_pm)
dev_fd = abs(fd_est - pred_fd_corr)
dev_cov = abs(cov_avg - pred_cov_corr)
within_fd = dev_fd <= 3 * fd_se + 0.03 * abs(pred_fd_corr)
within_cov = dev_cov <= 3 * cov_se + 0.08 * abs(pred_cov_corr)
internal = abs(fd_est - cov_avg)
within_internal = internal <= 3 * math.sqrt(fd_se ** 2 + cov_se ** 2) + 0.03 * abs(fd_est)
ok2 = within_fd and within_cov and within_internal and dev_L < 0.005
add_row(MODULE, ["ep_on_spine_grid", "gibbsLossGrad_hasDerivAt", "gridUtility_eq_neg_energy"],
        ["organism_w1.langevin (stiff-amplitude hidden units 32-34)", "v05.organism.energy", "v05.organism.mu_g_vectors"],
        "The organism's Gibbs ensemble IS the spine ensemble (up to amplitude) and its kappa-gradient of a thermal average equals the Lean K-face beta Cov(L, d_kappa u) and the grid value",
        "PARTIAL" if ok2 else "MISMATCH",
        f"grid(m=64) d_kappa<L> with the organism's measured effective couplings K0_eff = K0 <a_i a_j>: covariance face {pred_cov_corr:+.4f}, finite difference (step {dk}) {pred_fd_corr:+.4f}; "
        f"uncorrected unit-amplitude values {pred_cov_plain:+.4f} / {pred_fd_plain:+.4f}",
        f"organism (B={Bn}, kappa0 +/- {dk}, common random numbers, amplitude sd ~0.04, mean |w|={0.5*(amp_p+amp_m):.4f}): CRN finite difference {fd_est:+.4f} +/- {fd_se:.4f}; "
        f"K-face beta Cov(L, d_kappa u) {cov_avg:+.4f} +/- {cov_se:.4f} (same samples with the unit-amplitude observable: {cov_phase:+.4f}); internal consistency |FD - K-face| = {internal:.4f}; thermal average <L> {Lmean_org:.5f} vs grid {Lmean_grid_pm:.5f} (diff {dev_L:.1e}); time {t_org:.0f}s",
        "finite difference within 3 s.e. + 3%, K-face within 3 s.e. + 8% of the amplitude-corrected grid value, FD and K-face within 3 combined s.e. + 3% of each other (the organism's ensemble has amplitude fluctuations -- amplitude-phase covariance enters the K-face -- and an O(dt) Euler bias on the stiff amplitude mode, dt*V''/2 = 9% variance inflation); <L> within 0.5%; the group-based s.e. of a covariance is itself uncertain (a repeat run at another seed moved the K-face by 0.02-0.04)",
        TEST_FILE,
        "Hypothesis gaps: (i) the Lean grid is exactly unit amplitude, the organism has Stuart-Landau amplitude (here stiff: V''=36, sd 0.04 -> a 2% effective-coupling correction, "
        "included); (ii) continuous torus vs the grid (converged for m >= 32); (iii) only the K-face (score identity) and a derivative of the thermal average are tested -- the two-phase "
        "nudge contrast cannot be applied to hidden units in this body (the nudge drive acts on L only, and L units are not amplitude-stiff): the two-phase contrast on the real "
        "wiring is tested in test_FiniteTempEP.py; (iv) 2000 replicas: statistical error ~2%.",
        "Rooting claim LM-EP-LOCAL-LEARNING: the EP update of the organism uses only LOCAL pair observables Re/Im(w_i conj w_j) of the bond being trained -- the same local observables d(-H)/dC_ij.")

finish(MODULE, TEST_FILE)
