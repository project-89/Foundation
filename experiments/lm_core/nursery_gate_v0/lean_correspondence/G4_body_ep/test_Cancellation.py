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

MODULE = "Cancellation"
TEST_FILE = "test_Cancellation.py"
"""Cancellation.lean: an antisymmetric (directed) coupling part contributes ZERO to the coherence energy and exerts ZERO force;
only symPart K enters (kuramotoEnergy_eq_symPart, kuramotoGrad_eq_symPart, *_antisym_eq_zero).
Organism: v05.organism.energy (the energy), organism_w1.fast_drift/langevin (the force), v05.organism.project (the guard)."""

rng = np.random.default_rng(1103)
N = 32
org = make_body_org(body_kw=dict(n_hidden=0, modules=1))
full_mask = np.ones((N, N), dtype=bool)


def rand_complex_offdiag(scale):
    X = (rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))) * scale
    np.fill_diagonal(X, 0.0)
    return X


def energy_of(C, w):
    return float(organism_energy(dataclasses.replace(org, C=C), w)[0])


def energy_force(C, w, d=1e-6):
    """-2 dH/dconj(w) = -(dH/dx + i dH/dy), by central differences of the organism's own v05.energy."""
    f = np.zeros(N, dtype=np.complex128)
    for k in range(N):
        e = np.zeros((1, N), dtype=np.complex128)
        e[0, k] = d
        dx = (energy_of(C, w + e) - energy_of(C, w - e)) / (2 * d)
        dy = (energy_of(C, w + 1j * e) - energy_of(C, w - 1j * e)) / (2 * d)
        f[k] = -(dx + 1j * dy)
    return f


# a generic state with non-unit amplitudes and a generic NON-Hermitian coupling
a = rng.uniform(0.6, 3.0, N)
w = (a * np.exp(1j * rng.uniform(-np.pi, np.pi, N)))[None, :]
X = rand_complex_offdiag(0.6)
Hsym = 0.5 * (X + X.conj().T)
Hanti = 0.5 * (X - X.conj().T)

# ---- Row 1: ENERGY level: only the Hermitian part enters (kuramotoEnergy_eq_symPart / _antisym_eq_zero) ----------------
e_sym = abs(energy_of(X, w) - energy_of(Hsym, w))
e_anti = abs(energy_of(Hanti, w) - energy_of(np.zeros_like(X), w))                 # anti-Hermitian part stores no energy
A_real = rng.standard_normal((N, N)) * 0.7
A_real = (A_real - A_real.T) / 2                                                  # real antisymmetric K^- (Lean's case)
e_realA = abs(energy_of(A_real.astype(np.complex128), w) - energy_of(np.zeros_like(X), w))
# the Lean unit-amplitude statements themselves (real K), computed from the Lean text
phi = rng.uniform(-np.pi, np.pi, N)
K = rng.standard_normal((N, N))
lean_en = abs(lean_kuramotoEnergy(K, phi) - lean_kuramotoEnergy(lean_symPart(K), phi))
lean_en_anti = abs(lean_kuramotoEnergy(lean_antisymPart(K), phi))
ok1 = max(e_sym, e_anti, e_realA) < 1e-11 and lean_en < 1e-11 and lean_en_anti < 1e-11
add_row(MODULE, ["kuramotoEnergy_eq_symPart", "kuramotoEnergy_antisym_eq_zero", "antisym_dsum_symm_zero"],
        ["v05.organism.energy"],
        "Energy sees only the symmetric part: H(K) = H(K^+) and H(K^-) = 0 for antisymmetric K^-",
        "MATCH" if ok1 else "MISMATCH",
        "organism energy of C == organism energy of its Hermitian part; anti-Hermitian / real-antisymmetric C store zero energy (at any complex state)",
        f"|H(X) - H(herm X)|={e_sym:.2e}; |H(anti-Hermitian X) - H(0)|={e_anti:.2e}; |H(real antisymmetric) - H(0)|={e_realA:.2e} "
        f"(amplitudes in [0.6, 3]); Lean unit-amplitude identities on random real K: {lean_en:.1e}, {lean_en_anti:.1e}",
        "1e-11 (float64 sums)",
        TEST_FILE,
        "Lean: real couplings at unit amplitude. The organism extends it exactly to complex Hermitian/anti-Hermitian parts at arbitrary "
        "Stuart-Landau amplitudes (Re sum C conj(w) w only sees the Hermitian part).",
        "Cancellation is what makes 'directed associations cannot act inside the energy' true for the organism; the Hermitian C of "
        "v0.3+ (v03/DESIGN.md COUPLING row cites Cancellation.lean) was chosen so the remaining structure stays EP-legal.")

# ---- Row 2: FORCE level: the energy-gradient force of the raw C equals the organism's flow of its Hermitian PROJECTION ----------
F_energy_raw = energy_force(X, w)                          # -2 dH/dconj(w) of the raw non-Hermitian coupling (FD of v05.energy)
Cp = v05.project(X, full_mask, True, 1e9)                  # the organism's own projection (symPart)
e_proj_is_herm = np.max(np.abs(Cp - Hsym))
F_proj = organism_force(dataclasses.replace(org, C=Cp), w)[0]
F_raw = organism_force(dataclasses.replace(org, C=X), w)[0]
e_force_sym = np.max(np.abs(F_proj - F_energy_raw))        # kuramotoGrad_eq_symPart in the organism's language
extra = F_raw - F_energy_raw                               # what the raw fast_drift adds that the energy does not contain
pred_extra = Hanti @ w[0]                                  # the anti-Hermitian part acting on w
e_extra = np.max(np.abs(extra - pred_extra))
# antisymmetric real coupling: the energy has zero gradient, the raw flow is not zero, the projected flow is exactly zero
org_A = dataclasses.replace(org, C=A_real.astype(np.complex128))
F_A_raw = organism_force(org_A, w)[0] - organism_force(dataclasses.replace(org, C=np.zeros_like(X)), w)[0]
F_A_energy = energy_force(A_real.astype(np.complex128), w) - energy_force(np.zeros_like(X), w)
A_proj = v05.project(A_real.astype(np.complex128), full_mask, True, 1e9)
F_A_proj = organism_force(dataclasses.replace(org, C=A_proj), w)[0] - organism_force(dataclasses.replace(org, C=np.zeros_like(X)), w)[0]
n_raw = float(np.max(np.abs(F_A_raw))); n_en = float(np.max(np.abs(F_A_energy))); n_pj = float(np.max(np.abs(F_A_proj)))
# Lean statement kuramotoGrad_antisym_eq_zero / _eq_symPart on the unit-amplitude real case
lean_g_anti = float(np.max(np.abs(lean_kuramotoGrad(lean_antisymPart(K), phi))))
lean_g_sym = float(np.max(np.abs(lean_kuramotoGrad(K, phi) - lean_kuramotoGrad(lean_symPart(K), phi))))
ok2 = (e_force_sym < 1e-6 and e_extra < 1e-6 and e_proj_is_herm == 0.0 and n_en < 1e-6 and n_pj == 0.0
       and lean_g_anti < 1e-11 and lean_g_sym < 1e-11)
add_row(MODULE, ["kuramotoGrad_eq_symPart", "kuramotoGrad_antisym_eq_zero", "antisym_dsum_zero"],
        ["organism_w1.fast_drift", "v05.organism.project", "v05.organism.energy"],
        "The force -grad H depends only on K^+; an antisymmetric coupling exerts NO force (graph-independent)",
        "MATCH" if ok2 else "MISMATCH",
        "energy-gradient force of raw C == flow of symPart(C); antisymmetric C: zero gradient force",
        f"max|flow(project(X)) - (-2 dH/dconj(w))(raw X)| = {e_force_sym:.1e} (FD of v05.energy); project(X) == Hermitian part exactly ({e_proj_is_herm:.0e}); "
        f"antisymmetric real A: energy-gradient force {n_en:.1e}, projected flow {n_pj:.1e} (exactly zero), but the RAW fast_drift flow of A is NOT zero "
        f"({n_raw:.2f}); the raw flow exceeds the energy gradient by exactly the anti-Hermitian part acting on w (max err {e_extra:.1e}); "
        f"Lean unit-amplitude: |kuramotoGrad(K^-)|={lean_g_anti:.1e}, |kuramotoGrad(K)-kuramotoGrad(K^+)|={lean_g_sym:.1e}",
        "FD gradient 1e-6 (step 1e-6, central difference; observed 2.4e-8); exact (bitwise zero) for the projection of an antisymmetric A",
        TEST_FILE,
        "Hypothesis gap: Lean's force IS the energy gradient. The organism's fast_drift (w @ C.T) is not: for non-Hermitian C it applies "
        "the directed part (NonreciprocalFlow), which the energy cannot see. Cancellation therefore holds for the organism only because every "
        "write path ends in v05.project (Hermitian part) -- the guard is load-bearing, not decorative.",
        "This is the concrete mechanism behind 'the antisymmetric part exerts no force' in the nursery: the update never reaches the dynamics "
        "because project() = symPart. Verified in row 3 for the learner's actual write methods.")

# ---- Row 3: the learner's write paths keep C exactly Hermitian (the guard is applied everywhere C is modified) ----------------
import gate_v013 as G13  # noqa: E402   (registered v0.13 harness: builds the candidate exactly as the registered run does)
orgc, lr = G13.build(G13.CAND, "native", 101, 80)
regs = lr._regs(orgc)
rngc = np.random.default_rng(2103)
B = 4
cue_row = rngc.uniform(-np.pi, np.pi, (1, 16))
msk_row = np.ones((1, 16), dtype=bool)
cue_b, mask_b = np.repeat(cue_row, B, 0), np.repeat(msk_row, B, 0)
free, _ = ow.langevin(ow.init_state(rngc, B, orgc.N), orgc, rngc, 300, cue_b, mask_b)
herm_dev = []
def hdev(o):
    return float(np.max(np.abs(o.C - o.C.conj().T))), float(np.max(np.abs(np.diag(o.C))))
herm_dev.append(("initial", *hdev(orgc)))
T_before = orgc.T.copy()
lr.crm_key(orgc, free, regs[0], 0)
herm_dev.append(("crm_key", *hdev(orgc)))
q = np.zeros(orgc.N)
q[orgc.body.hidden] -= lr.quench
q[regs[0]] += lr.quench                                          # engage register 0 (as TwoSystemEP.engage does)
lr.write(orgc, free, regs[0], cue_b, mask_b, rngc.uniform(-np.pi, np.pi, 16), +1.0, q)
herm_dev.append(("write", *hdev(orgc)))
lr.depress(orgc, regs[0], free)
herm_dev.append(("depress", *hdev(orgc)))
lr._clear_next = 0
lr._clear_outputs(orgc, 0)
herm_dev.append(("_clear_outputs", *hdev(orgc)))
T_changed_online = float(np.max(np.abs(orgc.T - T_before)))
worst = max(max(x[1], x[2]) for x in herm_dev)
ok3 = worst == 0.0
add_row(MODULE, ["kuramotoGrad_eq_symPart", "coupling_split"], ["learners_w1.RewardSegEP.crm_key/depress", "learners_2s.TwoSystemEP.write",
                                                                "learners_v010_dev.V010j.write/_clear_outputs", "v05.organism.project"],
        "Antisymmetric parts are invisible to energy and force, so the organism must not let them accumulate in C",
        "MATCH" if ok3 else "MISMATCH",
        "after every learner write C = symPart(C) (Hermitian, zero diagonal)",
        "max|C - C^H| and max|diag C| after each method of the candidate V013d learner on the registered organism build: " +
        "; ".join(f"{n}: {d:.0e}/{g:.0e}" for n, d, g in herm_dev) + f"; T changed by write/depress/crm_key: {T_changed_online:.0e}",
        "exactly 0 (project() halves C + C^H bitwise, depress scales both blocks by the same real factor)",
        TEST_FILE,
        "Checked: crm_key, write (V010j -> TwoSystemEP.write), depress and _clear_outputs on one episode of the registered build (seed 101). "
        "Not exhaustively audited: V010 supersede paths that zero blocks (they zero both triangles).",
        "No Hermiticity violation found in the candidate write paths; the antisymmetric trace route (NullBroadcast) is closed by construction.")

finish(MODULE, TEST_FILE)
