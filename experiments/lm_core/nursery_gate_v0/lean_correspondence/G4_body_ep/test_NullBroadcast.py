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

MODULE = "NullBroadcast"
TEST_FILE = "test_NullBroadcast.py"
"""NullBroadcast.lean: an antisymmetric eligibility trace gated by a bond-symmetric signal (e.g. one global reward scalar) has an
identically-zero symmetric projection and exerts zero Kuramoto force; a per-site differenced signal is NOT null.
Organism: the trace is built from the organism's own Langevin phases (organism_w1.langevin); the write path is
v05.organism.project; the learning channel is the symmetric pair-moment contrast (v05.pair_moments, learners_2s/learners_w1 write)."""

rng = np.random.default_rng(1104)
N = 32
org = make_body_org(body_kw=dict(n_hidden=0, modules=1))
Cs = rand_sym(N, rng, scale=0.5)
org.C = Cs.astype(np.complex128)
full_mask = np.ones((N, N), dtype=bool)

# organism-generated phase trajectory (cue-clamped, the organism's own Euler-Maruyama dynamics)
Bn, steps = 1, 80
cue = rng.uniform(-np.pi, np.pi, (Bn, 16))
msk = np.ones((Bn, 16), dtype=bool)
w0 = ow.init_state(rng, Bn, N)
_, traj = ow.langevin(w0, org, rng, steps, cue, msk, burn_in=0, samples=1, stride=1)       # (steps, 1, N)
theta_t = np.angle(traj[:, 0, :])                                                           # (steps, N)

# Lean: the XY torque f^t_ij = sin(theta_i - theta_j) and the leaky eligibility e(t+1) = kappa e(t) - eta f(t), e(0) = 0
kappa, eta = 0.9, 0.05
e = np.zeros((N, N))
f_antisym_dev = 0.0
for t in range(steps):
    d = theta_t[t][:, None] - theta_t[t][None, :]
    f = np.sin(d)
    f_antisym_dev = max(f_antisym_dev, float(np.max(np.abs(f + f.T))))                      # xyDrive_antisym
    e = kappa * e + (-eta) * f
e_dev = float(np.max(np.abs(e + e.T)))                                                      # eligibility_antisym
# also the gated drive of xyGatedDrive_antisym
beta_g = 1.3
dd = theta_t[-1][:, None] - theta_t[-1][None, :]
fg = np.exp(beta_g * (np.cos(dd) - 1.0)) * np.sin(dd)
fg_dev = float(np.max(np.abs(fg + fg.T)))

# scalar reward (bond-symmetric) and any other bond-symmetric signal gate the antisymmetric trace
r_scalar = 0.7
Lsym = rand_sym(N, rng, scale=1.0, zero_diag=False)
upd_scalar = r_scalar * e
upd_sym = Lsym * e
sym_scalar = float(np.max(np.abs(lean_symPart(upd_scalar))))
sym_sym = float(np.max(np.abs(lean_symPart(upd_sym))))
lean_force_null = float(np.max(np.abs(lean_kuramotoGrad(upd_scalar, theta_t[-1]))))        # broadcast_kuramotoGrad_null
lean_force_null2 = float(np.max(np.abs(lean_kuramotoGrad(upd_sym, theta_t[-1]))))
# the organism: the update is written through the organism's own projection and then drives the body
proj_upd = float(np.max(np.abs(v05.project(upd_scalar.astype(np.complex128), full_mask, True, 1e9))))   # the update alone: exactly 0
Cp = v05.project(Cs.astype(np.complex128) + upd_scalar, full_mask, True, 1e9)
dC = float(np.max(np.abs(Cp - Cs)))                                                         # C + update: unchanged up to float rounding
w_state = (rng.uniform(0.6, 2.0, N) * np.exp(1j * rng.uniform(-np.pi, np.pi, N)))[None, :]
dF = float(np.max(np.abs(organism_force(dataclasses.replace(org, C=Cp), w_state) - organism_force(org, w_state))))
Cp2 = v05.project(Cs.astype(np.complex128) + upd_sym, full_mask, True, 1e9)
dC2 = float(np.max(np.abs(Cp2 - Cs)))
ok1 = (f_antisym_dev == 0.0 and e_dev == 0.0 and fg_dev == 0.0 and sym_scalar == 0.0 and sym_sym == 0.0
       and lean_force_null < 1e-12 and lean_force_null2 < 1e-12 and proj_upd == 0.0 and dC < 1e-14 and dF < 1e-13 and dC2 < 1e-14)
add_row(MODULE,
        ["xyDrive_antisym", "xyGatedDrive_antisym", "eligibility_antisym", "symUpdate_broadcast_null", "symUpdate_globalScalar_null",
         "traceLaw_globalScalar_null", "broadcast_kuramotoGrad_null", "traceLaw_globalScalar_kuramotoGrad_null"],
        ["organism_w1.langevin (phase trajectory)", "v05.organism.project", "organism_w1.fast_drift"],
        "Trace built from the organism's own trajectory is antisymmetric; a global reward scalar (or any bond-symmetric L) gating it has zero symmetric projection, "
        "zero Kuramoto force, and leaves the organism's C and flow unchanged after its write-path projection",
        "MATCH" if ok1 else "MISMATCH",
        "max|e + e^T| = 0 for e(t+1) = kappa e(t) - eta sin(theta_i - theta_j); symPart(L o e) = 0; kuramotoGrad(L o e) = 0",
        f"over {steps} organism Langevin steps (N=32): max|f + f^T|={f_antisym_dev:.0e}, max|gated f + gated f^T|={fg_dev:.0e}, max|e + e^T|={e_dev:.0e}; "
        f"max|symPart(r e)|={sym_scalar:.0e}, max|symPart(L o e)| (random symmetric L)={sym_sym:.0e}; Lean kuramotoGrad(r e)={lean_force_null:.1e}; "
        f"organism: |project(r e)|={proj_upd:.0e} (exact), |project(C + r e) - C|={dC:.0e}, change of organism_w1 flow={dF:.0e} (float rounding of C + u)",
        "exact (bitwise zero) for f, e, symPart(L o e) and project(r e): a - b = -(b - a) and sin(-x) = -sin(x) hold exactly in IEEE float64; 1e-12 for the literal kuramotoGrad sum; 1e-14 for C + update after projection (float rounding of (c+u)+(c-u))",
        TEST_FILE,
        "Lean: real eligibility from XY torques, frozen amplitude. The organism never forms such a trace (its learner has no eligibility "
        "recursion); the test shows what WOULD happen to one: project() removes it. Amplitude-weighted or complex traces are not covered by "
        "the Lean statement; the Hermitian projection kills the anti-Hermitian part of any complex update by the same argument.",
        "Lean -> organism design rule (documented in code and docs): GATE_SCOPED_v0.md section 2 ('corrected wording': a scalar reward that gates a SYMMETRIC EP contrast is NOT ruled out; a consequence enters as a per-site clamp "
        "or as a reward gating a symmetric contrast, never as a broadcast times an antisymmetric trace), learners_w1.RewardSegEP and world1.py cite NullBroadcast.lean:107,135, and two_system/DESIGN.md:109 states the standing invariant "
        "'every scalar gates a symmetric contrast or a bond-symmetric rescaling'. The result is the W1 learner: reward gates the symmetric EP write, failure triggers a bond-symmetric multiplicative depression. "
        "The reading of the no-go was corrected once: section 6 of GATE_SCOPED_v0.md still carries the earlier over-broad wording ('rules out the scalar-reward design').")

# ---- Row 2: the channel the organism actually uses is NOT null (non-vacuity), measured on its own EP contrast ------------
# a small EP measurement with the organism's own functions: contrast = (M_toward - M_away)/(2 nu)
orgc = make_body_org(body_kw=dict(n_hidden=0, modules=1), phys_kw=dict(clamp_strength=6.0))
Cc = np.zeros((N, N), dtype=np.complex128)
Cc[:16, 16:] = 0.4 * np.exp(1j * rng.uniform(-np.pi, np.pi, (16, 16)))
Cc = 0.5 * (Cc + Cc.conj().T)
orgc.C = Cc                                                # P-L bonds so that the nudge on L is felt by P (a direct small test body)
B = 32
cue_b = np.repeat(rng.uniform(-np.pi, np.pi, (1, 16)), B, 0)
mask_b = np.ones((B, 16), dtype=bool)
tgt = np.repeat(rng.uniform(-np.pi, np.pi, (1, 16)), B, 0)
rr = np.random.default_rng(2104)
free, _ = ow.langevin(ow.init_state(rr, B, N), orgc, rr, 300, cue_b, mask_b)
_, s_to = ow.langevin(free, orgc, np.random.default_rng(31), 300, cue_b, mask_b, tgt, +1.0, 100, 50, 4)
_, s_aw = ow.langevin(free, orgc, np.random.default_rng(31), 300, cue_b, mask_b, tgt, -1.0, 100, 50, 4)
contrast = (ow.pair_moments(s_to) - ow.pair_moments(s_aw)) / 2.0
herm_part = 0.5 * (contrast + contrast.conj().T)
anti_part = 0.5 * (contrast - contrast.conj().T)
n_h, n_a, n_all = float(np.linalg.norm(herm_part)), float(np.linalg.norm(anti_part)), float(np.linalg.norm(contrast))
# the reward-gated write: dC = r * eta * contrast, then project; with r = 1 it survives, r = 0 gives nothing
eta_ = 0.05
Cw = v05.project(Cc + 1.0 * eta_ * contrast, full_mask, True, 1e9)
surv = float(np.linalg.norm(Cw - Cc)) / float(np.linalg.norm(eta_ * contrast))
# non-vacuity complement (symUpdate_differenced_active): a per-site differenced signal L_ij = delta_i - delta_j is NOT null
delta = rng.standard_normal(N)
Ldiff = delta[:, None] - delta[None, :]
sym_diff = float(np.max(np.abs(lean_symPart(Ldiff * e))))
# Lean witness on Fin 2
d2 = np.array([1.0, 0.0])
e2 = np.array([[0.0, 1.0], [-1.0, 0.0]])
wit = lean_symPart((d2[:, None] - d2[None, :]) * e2)[0, 1]
ok2 = abs(n_a) < 1e-12 * max(1.0, n_all) and surv > 0.999 and sym_diff > 1e-4 and abs(wit - 1.0) < 1e-15
add_row(MODULE, ["symUpdate_differenced_active", "symUpdate_broadcast_null"], ["learners_2s.TwoSystemEP.write", "v05.organism.pair_moments",
                                                                               "organism_w1.langevin (nudge on L)", "v05.organism.project"],
        "The surviving channel: a symmetric (Hermitian) pair-moment contrast, or a per-site differenced signal, passes the Hermitian projection; the reward scalar gates it",
        "MATCH" if ok2 else "MISMATCH",
        "symPart(delta_i - delta_j) o e != 0 (witness symPart = 1); the organism's contrast is Hermitian so it survives project() intact",
        f"organism EP contrast (centered, nu=1, 32 replicas): ||Hermitian part||={n_h:.3f}, ||anti-Hermitian part||={n_a:.1e}; surviving fraction after project(): {surv:.6f}; "
        f"differenced signal on the organism-trajectory trace: max|symPart|={sym_diff:.3f} (nonzero); Lean Fin 2 witness symPart(0,1) = {wit}",
        "1e-12 relative for the Hermitian structure; thresholds as stated",
        TEST_FILE,
        "The per-site nudge on L (u_k = nu/16 e^{i target_k}) is itself a per-site, bond-differenced error delivery: the pair-moment response to it "
        "is symmetric. The NullBroadcast no-go (global scalar x antisymmetric trace) does not apply because the organism's eligibility object is a "
        "symmetric moment, not a torque trace. The reward is a scalar branch (success -> write, failure -> multiplicative depression), "
        "so it carries information only through WHICH symmetric update is applied.",
        "Real-valued Lean trace vs complex Hermitian organism: the null mechanism (antisymmetric x symmetric) carries over to anti-Hermitian x Hermitian.")

finish(MODULE, TEST_FILE)
