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

MODULE = "SpineDrive"
TEST_FILE = "test_SpineDrive.py"
"""SpineDrive.lean: the input clamp (Zeeman channel) is coupling to HELD oscillators.
  energy_clamp_eq_driven, zeemanGrad_apply, phaseDrift_clamp_free.
Organism: the EAR clamp inside organism_w1.langevin (drive[:, P] = clamp_strength * where(cue_mask, exp(i cue), 0)),
read back through the organism's own noise-free step; h_i = Physics.clamp_strength on unmasked sensory sites."""

rng = np.random.default_rng(1102)
org = make_body_org(body_kw=dict(n_hidden=0, modules=1), phys_kw=dict(clamp_strength=6.0))
N = org.N
n = 16                                                      # sensory sites P (free sites of the Lean statement)
Kfree = rand_sym(n, rng, scale=0.8)                         # coupling among the sensory sites
C = np.zeros((N, N))
C[:n, :n] = Kfree
org.C = C.astype(np.complex128)

# Lean objects, written from SpineDrive.lean / Zeeman.lean --------------------------------------------------------------
def lean_clampCoupling(K, h):
    """SpineDrive.clampCoupling: free block K; free i and its reference bonded with h_i/2 in each direction."""
    m = len(h)
    big = np.zeros((2 * m, 2 * m))
    big[:m, :m] = K
    for i in range(m):
        big[i, m + i] = h[i] / 2.0
        big[m + i, i] = h[i] / 2.0
    return big


def lean_zeemanGrad(h, phi, theta):
    """Zeeman.zeemanGrad / SpineDrive.zeemanGrad_apply: (h_k sin(theta_k - phi_k))_k."""
    return h * np.sin(theta - phi)


def lean_zeemanEnergy(h, phi, theta):
    return -float(np.sum(h * np.cos(theta - phi)))


def lean_phaseDrift_full(Kbig, a, phi):
    """Spine.phaseDrift on the 2n-site clamp state (all sites)."""
    m = len(phi)
    return np.array([-sum((Kbig[k, j] + Kbig[j, k]) * a[k] * a[j] * math.sin(phi[k] - phi[j]) for j in range(m))
                     for k in range(m)])


theta = rng.uniform(-np.pi, np.pi, n)
cue_phi = rng.uniform(-np.pi, np.pi, n)
mask = np.ones(n, dtype=bool)
mask[[3, 7, 11]] = False                                     # masked sensory sites carry no clamp (h_i = 0)
h = np.where(mask, org.phys.clamp_strength, 0.0)
w = np.ones((1, N), dtype=np.complex128)                     # sites n.. (L) are inert here: C has no L bonds
w[0, :n] = np.exp(1j * theta)
cue_full = np.zeros((1, 16)); cue_full[0, :] = cue_phi
mask_full = mask[None, :].copy()
F_with = organism_force(org, w, cue_full, mask_full)[0]      # coupling + Landau + clamp
F_wo = organism_force(org, w)[0]
drive = (F_with - F_wo)[:n]                                  # the clamp force as the organism applies it
td_total = phase_component(w[0, :n], F_with[:n])
td_drive = phase_component(w[0, :n], drive)

# Lean prediction 1: phaseDrift of free site i under clampCoupling = -(kuramotoGrad K theta + zeemanGrad h phi theta)_i
Kbig = lean_clampCoupling(Kfree / 2.0, h)                    # K_Lean = C/2 for the free block (factor-2 convention)
state_a = np.ones(2 * n)
state_phi = np.concatenate([theta, cue_phi])
pd_big = lean_phaseDrift_full(Kbig, state_a, state_phi)[:n]  # Spine.phaseDrift on the clamp state (free sites)
pred_driven = -(lean_kuramotoGrad(Kfree / 2.0, theta) + lean_zeemanGrad(h, cue_phi, theta))
e_a = np.max(np.abs(td_total - pd_big))
e_b = np.max(np.abs(td_total - pred_driven))
e_c = np.max(np.abs(td_drive + lean_zeemanGrad(h, cue_phi, theta)))   # clamp part alone == -zeemanGrad
# energy: organism drive energy -Re(conj(w) u) recovered from the force == zeemanEnergy; spine energy of the clamp state
H_drive = -float(np.sum(np.real(np.conj(w[0, :n]) * drive)))
e_en = abs(H_drive - lean_zeemanEnergy(h, cue_phi, theta))
spine_energy_big = lean_kuramotoEnergy(Kbig, state_phi)                # Spine.energy_clamp_eq_driven (LHS)
driven = lean_kuramotoEnergy(Kfree / 2.0, theta) + lean_zeemanEnergy(h, cue_phi, theta)
e_en2 = abs(spine_energy_big - driven)
# masked sites: no clamp at all
e_mask = float(np.max(np.abs(drive[~mask]))) if (~mask).any() else 0.0
ok1 = max(e_a, e_b, e_c, e_en, e_en2, e_mask) < 1e-11
add_row(MODULE, ["phaseDrift_clamp_free", "energy_clamp_eq_driven", "zeemanGrad_apply"],
        ["organism_w1.langevin (cue clamp drive on P)", "Physics.clamp_strength", "organism_w1.fast_drift"],
        "The EAR clamp is coupling to a held oscillator: Spine A_phi of a free site under the clamp coupling == -(kuramotoGrad + zeemanGrad)_i with h_i = clamp strength, phase = cue",
        "MATCH" if ok1 else "MISMATCH",
        "theta_dot_i = -(kuramotoGrad(C/2)_i + h_i sin(theta_i - cue_i)); spine energy(clamp state) = kuramotoEnergy(C/2) + zeemanEnergy; masked sites unforced",
        f"max|organism theta_dot - Spine.phaseDrift(clampCoupling)|={e_a:.2e}; vs -(kuramotoGrad+zeemanGrad)={e_b:.2e}; clamp force alone vs -zeemanGrad={e_c:.2e}; "
        f"|H_drive - zeemanEnergy|={e_en:.2e}; |spine energy(clamp state) - (kuramotoEnergy+zeemanEnergy)|={e_en2:.2e}; masked-site drive={e_mask:.1e} "
        f"(h={org.phys.clamp_strength:g}, 13 observed + 3 masked sites)",
        "1e-11 (float64)",
        TEST_FILE,
        "Lean scope: unit amplitudes, h >= 0, held reference. The clamp strength h = 6 (W1) / 96 (v0.9+ candidate) satisfies h >= 0; "
        "the reference IS held (a constant force, no dynamics). Amplitude gap in row 2.",
        "The factor 2 enters twice and consistently: the bond to the reference carries h_i/2 in each direction in the Lean double "
        "sum, which is the organism's one-directional clamp strength h_i in the runtime convention (K_Lean = K_runtime/2).")

# ------------------------------------------------------------------------------------------------------------------
# Row 2. Off the unit slice: the organism's clamp phase response is h/a (Wirtinger metric), the Lean Zeeman force is h
res = []
for a_val in (1.0, 2.2, 4.77):                                # 2.2 = W1 clamped-P amplitude, 4.77 = candidate (x16) observed
    wa = np.ones((1, N), dtype=np.complex128)
    wa[0, :n] = a_val * np.exp(1j * theta)
    dr = (organism_force(org, wa, cue_full, mask_full)[0] - organism_force(org, wa)[0])[:n]
    tdd = phase_component(wa[0, :n], dr)
    ratio = np.max(np.abs(tdd[mask] / (-lean_zeemanGrad(h, cue_phi, theta))[mask] - 1.0 / a_val))
    res.append((a_val, float(ratio), float(np.median(tdd[mask] / (-lean_zeemanGrad(h, cue_phi, theta))[mask]))))
ok2 = all(r[1] < 1e-10 for r in res)
add_row(MODULE, ["phaseDrift_clamp_free", "zeemanGrad_apply"], ["organism_w1.langevin (clamp drive)"],
        "Unit-amplitude Zeeman force h sin(theta - phi) applies at the organism's sensory amplitudes",
        "PARTIAL" if ok2 else "MISMATCH",
        "phase velocity from the clamp = -h sin(theta - phi) independent of amplitude",
        "organism phase velocity from the clamp = -(h/a) sin(theta - phi): ratio organism/Lean = 1/a exactly; " +
        "; ".join(f"a={r[0]:g}: median ratio {r[2]:.4f} (1/a={1/r[0]:.4f}, max err {r[1]:.1e})" for r in res),
        "1e-10",
        TEST_FILE,
        "Hypothesis gap (amplitude): a clamped sensory unit sits at a ~ 2.2 (clamp 6) or ~ 4.8 (clamp 96, observed in the v0.9 guard check), "
        "so its dynamical phase stiffness is h/a, not h. The EQUILIBRIUM torque balance is amplitude-free (the amplitude cancels in "
        "h sin(delta) = tangential back-action), which is why ReciprocalBackAction's stationary bound still applies (see that test).",
        "The phase-only clamp mode of v09/body_modes.py (an exact tangential rotation that keeps amplitude fixed) is the organism-side "
        "realisation of the Lean's unit-amplitude Zeeman field.")

finish(MODULE, TEST_FILE)
