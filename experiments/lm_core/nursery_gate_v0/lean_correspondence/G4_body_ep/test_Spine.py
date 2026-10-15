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

MODULE = "Spine"
TEST_FILE = "test_Spine.py"
"""Spine.lean: the substrate laws over the two Primitives and their ROOTING LEMMAS.
Checked against the organism's body (w1/organism_w1.py langevin/fast_drift, v05/organism.py energy/project):
  energy_unit_eq_kuramoto, phaseDrift_unit_eq_neg_kuramotoGrad, canonPhaseFlow_unit_eq_direct,
  canonPhaseFlow_symm_eq_half_phaseDrift (the factor-2 convention K_Lean = C/2), clr_eq_clrDrift, A_a laws."""

rng = np.random.default_rng(1101)
N = 32
org = make_body_org(body_kw=dict(n_hidden=0, modules=1))            # 16 P + 16 L Stuart-Landau units, no hidden layer
assert org.N == N
mu_v, g_v, s_v = v05.mu_g_vectors(org.body)
ones = np.ones(N)
zeros = np.zeros(N)

# ------------------------------------------------------------------------------------------------------------------
# Row 1. Unit amplitude, real symmetric C: the organism's coupling flow is -kuramotoGrad(K = C/2) (A_H, A_phi rooting)
C = rand_sym(N, rng, scale=0.9)
org.C = C.astype(np.complex128)
phi = rng.uniform(-np.pi, np.pi, N)
w = np.exp(1j * phi)[None, :]
F = organism_force(org, w)[0]                       # the organism's own langevin step (T=0), Landau included
th_dot = phase_component(w[0], F)                   # phase velocity; Landau (mu+g a^2-s a^4) w is purely radial
K_lean = C / 2.0                                    # EngineRuntimeBridge toKuramotoMatrix: K_Lean = K_runtime / 2
pred_grad = -lean_kuramotoGrad(K_lean, phi)         # Spine.phaseDrift_unit_eq_neg_kuramotoGrad (kuramotoGrad of K_Lean)
pred_canon = lean_canonPhaseFlow(C, zeros, zeros, ones, phi)          # Spine.canonPhaseFlow (omega = d = 0), K = C
pred_half = lean_phaseDrift(C, ones, phi) / 2.0                       # Spine.canonPhaseFlow_symm_eq_half_phaseDrift
pred_phaseDrift_Khalf = lean_phaseDrift(K_lean, ones, phi)            # phaseDrift of the Lean-normalised K = C/2
e1, e2, e3, e4 = (np.max(np.abs(th_dot - p)) for p in (pred_grad, pred_canon, pred_half, pred_phaseDrift_Khalf))
# energy: organism's own v05.energy minus its C=0 value is the coupling energy; Spine.energy_unit_eq_kuramoto at K = C/2
H_c = float(organism_energy(org, w)[0] - organism_energy(dataclasses.replace(org, C=np.zeros_like(org.C)), w)[0])
e_energy = abs(H_c - lean_kuramotoEnergy(K_lean, phi))
# the organism's force is -dH/dtheta (finite difference of the organism's own energy), = kuramotoGrad(K = C/2)
d = 1e-5
fd = np.zeros(N)
for k in range(N):
    wp, wm = w.copy(), w.copy()
    wp[0, k] *= np.exp(1j * d)
    wm[0, k] *= np.exp(-1j * d)
    fd[k] = (organism_energy(org, wp)[0] - organism_energy(org, wm)[0]) / (2 * d)
e_fd = np.max(np.abs(fd - lean_kuramotoGrad(K_lean, phi)))
e_fd2 = np.max(np.abs(th_dot + fd))
ok1 = max(e1, e2, e3, e4, e_energy) < 1e-12 and e_fd < 1e-7 and e_fd2 < 1e-7
add_row(MODULE,
        ["energy_unit_eq_kuramoto", "phaseDrift_unit_eq_neg_kuramotoGrad", "canonPhaseFlow_symm_eq_half_phaseDrift",
         "phaseDrift_is_gradient_flow"],
        ["organism_w1.langevin (one T=0 step = organism force)", "organism_w1.fast_drift", "v05.organism.energy"],
        "A_H/A_phi at unit amplitude: body coupling flow == -kuramotoGrad(K=C/2) == canonPhaseFlow(C) == phaseDrift(C)/2; "
        "coupling energy == kuramotoEnergy(C/2)",
        "MATCH" if ok1 else "MISMATCH",
        "theta_dot_k = -kuramotoGrad(C/2)_k = sum_j C_kj sin(theta_j - theta_k) for every k (32 sites, random real symmetric C, "
        "random phases, a=1); H_coupling = kuramotoEnergy(C/2)",
        f"max|theta_dot - (-kuramotoGrad(C/2))|={e1:.2e}; vs canonPhaseFlow(C)={e2:.2e}; vs phaseDrift(C)/2={e3:.2e}; "
        f"vs phaseDrift(C/2)={e4:.2e}; |H_coupling - kuramotoEnergy(C/2)|={e_energy:.2e}; "
        f"max|dH/dtheta(FD of v05.energy) - kuramotoGrad(C/2)|={e_fd:.2e}; max|theta_dot + dH/dtheta|={e_fd2:.2e}",
        "forces/energy 1e-12 (float64 sums of 32 terms); finite-difference gradient 1e-7 (central difference, step 1e-5)",
        TEST_FILE,
        "Lean: real symmetric K, unit amplitude, omega = d = 0, no noise. Organism regime: complex Hermitian C, amplitudes "
        "!= 1, noise sqrt(2 T dt), Euler dt=0.01 (see rows 3-4). The factor 2 is real: without K_Lean = C/2 the Lean "
        "gradient is twice the organism's flow (the organism energy carries the explicit -1/2 in -1/2 Re sum C conj(w) w).",
        "The organism energy is -1/2 Re sum_kj C_kj conj(w_k) w_j (v05 docstring), the Spine energy is the double sum "
        "-sum K cos, so H_organism = A_H(K=C/2): the same factor-2 audit that EngineRuntimeBridge states for the Rust "
        "runtime already holds in the Python organism, so no hidden factor-2 slip exists in the body.")

# ------------------------------------------------------------------------------------------------------------------
# Row 2. Directed (non-symmetric) K: raw force is the canon directed flow; the write path's Hermitian projection leaves
#        exactly the symmetric half, = half the gradient flow (canonPhaseFlow_unit_eq_direct / _symm_eq_half_phaseDrift)
Kd = rng.standard_normal((N, N)) * 0.9
np.fill_diagonal(Kd, 0.0)
org_d = dataclasses.replace(org, C=Kd.astype(np.complex128))
Fd = organism_force(org_d, w)[0]
thd = phase_component(w[0], Fd)
e_direct = np.max(np.abs(thd - lean_directPhaseComponent(Kd, phi)))                 # canonPhaseFlow_unit_eq_direct
e_canon_d = np.max(np.abs(thd - lean_canonPhaseFlow(Kd, zeros, zeros, ones, phi)))
full_mask = np.ones((N, N), dtype=bool)
Cp = v05.project(Kd.astype(np.complex128), full_mask, True, 1e9)                    # the organism's own write-path projection
org_p = dataclasses.replace(org, C=Cp)
thp = phase_component(w[0], organism_force(org_p, w)[0])
e_proj = np.max(np.abs(thp - lean_phaseDrift(Kd, ones, phi) / 2.0))                 # symm part -> half phaseDrift
e_proj2 = np.max(np.abs(thp - (-0.5 * lean_kuramotoGrad(Kd, phi))))                 # = -(1/2) kuramotoGrad K
e_symm = np.max(np.abs(Cp - lean_symPart(Kd)))
ok2 = max(e_direct, e_canon_d, e_proj, e_proj2, e_symm) < 1e-12
add_row(MODULE, ["canonPhaseFlow_unit_eq_direct", "canonPhaseFlow_symm_eq_half_phaseDrift"],
        ["organism_w1.fast_drift (w @ C.T)", "v05.organism.project"],
        "Directed K: raw body flow == canonPhaseFlow == directPhaseComponent(K); after the organism's Hermitian projection "
        "the flow == (1/2) phaseDrift == -(1/2) kuramotoGrad(K) (only the symmetric part survives)",
        "MATCH" if ok2 else "MISMATCH",
        "sum_j K_ij sin(phi_j - phi_i) for raw non-symmetric K; sum_j symPart(K)_ij sin(phi_j - phi_i) = -(1/2) kuramotoGrad(K)_i "
        "after project()",
        f"raw: max|theta_dot - directPhaseComponent(K)|={e_direct:.2e}, vs canonPhaseFlow={e_canon_d:.2e}; projected: "
        f"max|theta_dot - phaseDrift(K)/2|={e_proj:.2e}, vs -(1/2)kuramotoGrad(K)={e_proj2:.2e}; |project(K) - symPart(K)|={e_symm:.2e}",
        "1e-12 (float64)",
        TEST_FILE,
        "Lean covers real K; the organism's C is complex Hermitian by construction. The raw (unprojected) organism force "
        "does NOT come from an energy for non-symmetric K; the organism relies on project() after every write "
        "(v05/organism.py:project) to stay on the gradient slice.",
        "This is the organism-side proof that the Spine's two flows (directed canon flow vs gradient flow) differ exactly by "
        "the antisymmetric part, and that project() = symPart is the guard.")

# ------------------------------------------------------------------------------------------------------------------
# Row 3. Off the unit slice: spine A_phi (a_i a_j product, flat phi-metric) vs the Stuart-Landau body (Wirtinger metric a^2)
a = rng.uniform(0.5, 4.0, N)                          # amplitudes in the organism's range (clamped P units sit near 2-5)
wa = (a * np.exp(1j * phi))[None, :]
Fa = organism_force(org, wa)[0]                       # real symmetric C of row 1
tha = phase_component(wa[0], Fa)
spine = lean_canonPhaseFlow(C, zeros, zeros, a, phi)  # Spine.canonPhaseFlow with the a_i a_j product
e_sl = np.max(np.abs(tha - spine / a ** 2))           # exact SL relation: theta_dot = canonPhaseFlow / a_i^2
ratio = tha / spine
e_ratio = np.max(np.abs(ratio - 1.0 / a ** 2))
# common radius r: organism flow is r-independent, spine a_i a_j product scales as r^2
r_c = 3.0
wr = (r_c * np.exp(1j * phi))[None, :]
thr = phase_component(wr[0], organism_force(org, wr)[0])
e_common = np.max(np.abs(thr - lean_directPhaseComponent(C, phi)))
spine_r = lean_canonPhaseFlow(C, zeros, zeros, r_c * ones, phi)
ratio_common = float(np.median(thr / spine_r))
dev = float(np.max(np.abs(tha - spine)) / np.max(np.abs(spine)))
ok3 = e_sl < 1e-11 and e_common < 1e-11
add_row(MODULE, ["canonPhaseFlow_symm_eq_half_phaseDrift", "phaseDrift_unit_eq_neg_kuramotoGrad", "fixedRadiusProjectedFlow_eq_neg_half_kuramotoGrad"],
        ["organism_w1.fast_drift", "organism_w1.langevin"],
        "A_phi with the exact a_i a_j product (canonPhaseFlow) is the phase flow; Lean states the rooting only at unit amplitude",
        "PARTIAL" if ok3 else "MISMATCH",
        "canonPhaseFlow_i = sum_j K_ij a_i a_j sin(phi_j - phi_i) (flat phi-metric: phi_dot = -dH/dphi)",
        f"organism theta_dot_i = canonPhaseFlow_i / a_i^2 exactly (max err {e_sl:.2e}; ratio organism/spine = 1/a_i^2, max err {e_ratio:.2e}); "
        f"relative deviation from the literal spine law at a in [0.5,4]: {dev:.2f}; common radius r={r_c}: organism flow is "
        f"r-independent (== directPhaseComponent, err {e_common:.2e}) while spine scales as r^2 (organism/spine = {ratio_common:.4f} = 1/r^2 = {1/r_c**2:.4f})",
        "1e-11 for the exact SL relation theta_dot = canonPhaseFlow/a_i^2",
        TEST_FILE,
        "Hypothesis gap (amplitudes): Lean's rooting is at unit amplitude. The organism is a complex Stuart-Landau gradient flow "
        "w_dot = -2 dH/dconj(w): in polar coordinates a_dot = -dH/da, phi_dot = -(1/a^2) dH/dphi, i.e. a Wirtinger metric a^2 on the phase. "
        "The Spine's A_phi (phi_dot = -dH/dphi, flat) agrees only where a_i = 1. At the organism's real amplitudes (clamped P units "
        "2-5, L ~1-2, hidden 0-1) the two flows differ by the per-site factor 1/a_i^2 (the phase relaxation rate of a clamped unit is clamp/a, "
        "not clamp). Not a body bug: a statement that A_phi's a_i a_j form is "
        "NOT rooted in the SL organism off the unit slice; the correct SL phase law is sum_j |C_ij| (a_j/a_i) sin(.).",
        "A_a (amplitude reinforcement) is the licensed route by which the Spine lets amplitude move; the organism instead "
        "has Landau radial relaxation (row 6). Both differences point at the same open item: which metric the canon A_phi "
        "uses for amplitude units.")

# ------------------------------------------------------------------------------------------------------------------
# Row 4. Complex Hermitian C (the organism's actual C): gauge-twisted Kuramoto, outside the real-K Spine
X = rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))
Ch = 0.35 * (X + X.conj().T) / 2
np.fill_diagonal(Ch, 0.0)
org_h = dataclasses.replace(org, C=Ch)
thh = phase_component(wa[0], organism_force(org_h, wa)[0])
alpha = np.angle(Ch)
gt = np.array([sum(abs(Ch[k, j]) * a[j] / a[k] * math.sin(phi[j] - phi[k] + alpha[k, j]) for j in range(N)) for k in range(N)])
e_gt = np.max(np.abs(thh - gt))
spine_abs = np.array([sum(abs(Ch[k, j]) * a[j] / a[k] * math.sin(phi[j] - phi[k]) for j in range(N)) for k in range(N)])
dev_h = float(np.max(np.abs(thh - spine_abs)) / np.max(np.abs(spine_abs)))
ok4 = e_gt < 1e-11
add_row(MODULE, ["canonPhaseFlow", "energy (Spine A_H)"], ["organism_w1.fast_drift", "v05.organism.build_structure (Hermitian C)"],
        "Spine/Kuramoto cover real K (bond phase offset 0 or pi); the organism's C is complex Hermitian (learned bond phase offsets)",
        "PARTIAL" if ok4 else "MISMATCH",
        "theta_dot_k = sum_j |K_kj| sin(phi_j - phi_k) with no bond phase",
        f"organism theta_dot_k = sum_j |C_kj| (a_j/a_k) sin(phi_j - phi_k + arg C_kj) (gauge-twisted Kuramoto), exact to {e_gt:.2e}; "
        f"dropping the bond phase arg C changes the flow by {dev_h:.2f} (relative)",
        "1e-11",
        TEST_FILE,
        "Hypothesis gap (bond gauge): Spine.canonPhaseFlow has a real nonnegative K. The organism's learned C has a bond phase "
        "alpha_kj (EP trains Re and Im, zeemanEarPhaseEP precedent). The faithful Spine statement for the organism is the "
        "bond-gauge-twisted law; this is the 'bond gauge twist' Spine extension that is still in progress.",
        "Unit-amplitude Hermitian case is an exact gauge twist of the rooted law (energy -1/2 Re sum C conj(w) w = "
        "-sum |C|/2 cos(theta_j - theta_k + alpha)).")

# ------------------------------------------------------------------------------------------------------------------
# Row 5. A_K (clr_eq_clrDrift, clr_is_gradient): the candidate organism never applies the CLR to its couplings
add_row(MODULE, ["clr_eq_clrDrift", "clr_is_gradient"], ["learners_w1.RewardSegEP.write", "learners_2s.TwoSystemEP.write",
                                                        "learners_v010_dev.V010j.write"],
        "A_K: K_dot = eta [R0(K) cos(dphi) - 2 lambda K] is the coupling plasticity law",
        "NOT_IMPLEMENTED",
        "dC = eta * R0(|C|) cos(.) - 2 eta lambda C for plastic bonds",
        "none: the candidate (V013d chain) changes C only by the reward-gated EP pair-moment contrast eta (M(+nu)-M(-nu))/(2nu) "
        "followed by project() (mask, Hermitian, |C|<=entry_cap=6) and multiplicative depression (1-rho) on failure; there is no "
        "R0(K) Hebbian term and no -2 lambda K decay (v05 EPAmp had decay=0). T is shrunk by a soft threshold (kappa_T), an L1 "
        "step, not the CLR fixed-point renormalisation.",
        "n/a",
        TEST_FILE,
        "The CLR exists only in the legacy v0.4 arm (v04/learners.py GatedEP.clr_step, optional, off in the candidate); see "
        "test_CLR.py. DERIVATION_MAP lists kappa_T as 'CLR-type renormalisation, needs theory' (status T).",
        "Spine-level fact the organism does use: the CLR's alignment observable at amplitude is the AMPLITUDE-WEIGHTED pair "
        "moment (StuartLandauReciprocalCLR), which is exactly what pair_moments() accumulates for the EP contrast.")

# ------------------------------------------------------------------------------------------------------------------
# Row 6. A_a (original collapse, licensed ampDrift): the organism's amplitude law is Landau relaxation
orgS = make_body_org(body_kw=dict(n_hidden=0, modules=1))
orgS.C = np.zeros((N, N), dtype=np.complex128)
aa = np.array([0.99, 1.0, 1.01])
rad = []
for av in aa:
    wv = np.full((1, N), av + 0j)
    rad.append(np.real(organism_force(orgS, wv)[0][0]))                  # isolated unit: radial rate da/dt
rad = np.array(rad)
slope = (rad[2] - rad[0]) / (aa[2] - aa[0])
a_dot_1 = rad[1]
add_row(MODULE, ["ampDrift_fixed_point", "original_A_a_mean_drift", "original_A_a_collapses"],
        ["organism_w1.fast_drift (Landau term (mu + g|w|^2 - s|w|^4) w)", "v05.organism.mu_g_vectors"],
        "A_a: a_dot = gamma (r - a); fixed point a = r (local coherence r); original law has mean drift <= 0",
        "NOT_IMPLEMENTED",
        "a_dot_i = gamma (r_i - a_i) with r_i the local coherence",
        f"organism radial law for an isolated unit is Landau: a_dot = a(mu + g a^2 - s a^4); a_dot(1.0)={a_dot_1:.2e} (fixed point a*=sqrt(mu/|g|)=1, "
        f"independent of any coherence), slope at a*: {slope:.3f} (rate 2); with coupling the fixed point moves with the field |sum_j C_ij w_j|, "
        "not with a Fisher-form coherence",
        "n/a",
        TEST_FILE,
        "The licensed Fisher law and the original collapse law are canon amplitude dynamics; the candidate has neither. Spine "
        "withinCapacity (sum a^2 <= E) is only a predicate; the organism enforces boundedness by the Landau quartic/sextic and an "
        "amp_max guard (v09 guard check: trained organisms never reach amp_max=6).",
        "No claim; recorded so the Spine coverage is complete: 4 of 6 spine laws (A_H, A_phi, directed canon flow, energy) are "
        "mirrored by the body; A_K and A_a are not.")

finish(MODULE, TEST_FILE)
