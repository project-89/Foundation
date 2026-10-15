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

MODULE = "ReciprocalBackAction"
TEST_FILE = "test_ReciprocalBackAction.py"
"""ReciprocalBackAction.lean: in an energy-based (gradient, EP-legal) memory the readout also torques its own input; a stiffer clamp bounds the corruption.
  (A) torque_reciprocal: E = f(theta - phi) => torque on the input is minus the torque on the output
  (B) deltaStar_stationary / _zero / _mono / _tendsto: exact two-body capture  delta* = arctan(g sin psi / (kappa + g cos psi))
  stationary_sin_le, near_cos_ge, pair_alignment_ge, pair_fidelity_of_clamp, fidelity_floor_mono   (direction bound)
  (C) certifiedSignal_le / _opt / _nonpos (pure algebra of the certificate)
Organism: the cue clamp (Physics.clamp_strength = kappa), the Hermitian pair coupling (fast_drift), the triadic organ (triad_drift), all run through
organism_w1.langevin noise-free; steady states by the organism's own T=0 relaxation."""

rng = np.random.default_rng(1109)

# Lean objects --------------------------------------------------------------------------------------------------------------------
def lean_captureRatio(kappa, g, psi):
    return g * math.sin(psi) / (kappa + g * math.cos(psi))


def lean_deltaStar(kappa, g, psi):
    return math.atan(lean_captureRatio(kappa, g, psi))


def wrap(x):
    return (x + np.pi) % (2 * np.pi) - np.pi


# ---- Row 1 (A). action = reaction: pair torques cancel exactly for the Hermitian bond; triad torques follow the charge-1 sum rule ------------
N = 32
org0 = make_body_org(body_kw=dict(n_hidden=0, modules=1))
res_pair, res_pair_nh = [], []
for trial in range(30):
    k, j = int(rng.integers(0, 16)), int(rng.integers(16, 32))
    c = rng.standard_normal() + 1j * rng.standard_normal()
    C = np.zeros((N, N), dtype=np.complex128)
    C[k, j], C[j, k] = c, np.conj(c)
    w = (rng.uniform(0.4, 2.5, N) * np.exp(1j * rng.uniform(-np.pi, np.pi, N)))[None, :]
    F = organism_force(dataclasses.replace(org0, C=C), w)[0]
    tau = np.imag(np.conj(w[0]) * F)                                       # generalised phase torque on each unit (Landau part is radial)
    res_pair.append(abs(tau[k] + tau[j]) / max(1e-12, abs(tau[k]) + abs(tau[j])))
    C2 = C.copy()
    C2[j, k] = rng.standard_normal() + 1j * rng.standard_normal()           # break reciprocity (non-Hermitian)
    F2 = organism_force(dataclasses.replace(org0, C=C2), w)[0]
    tau2 = np.imag(np.conj(w[0]) * F2)
    res_pair_nh.append(abs(tau2[k] + tau2[j]) / max(1e-12, abs(tau2[k]) + abs(tau2[j])))
# the same statement for the energy: dH/dtheta_k = - dH/dtheta_j for a bond energy f(theta_j - theta_k)
c = 0.8 * np.exp(1j * 0.9)
C = np.zeros((N, N), dtype=np.complex128)
C[3, 20], C[20, 3] = c, np.conj(c)
org_b = dataclasses.replace(org0, C=C)
w = (rng.uniform(0.5, 2.0, N) * np.exp(1j * rng.uniform(-np.pi, np.pi, N)))[None, :]
def Hth(theta_k, theta_j):
    ww = w.copy()
    ww[0, 3] = abs(w[0, 3]) * np.exp(1j * theta_k)
    ww[0, 20] = abs(w[0, 20]) * np.exp(1j * theta_j)
    return float(organism_energy(org_b, ww)[0])
tk, tj = np.angle(w[0, 3]), np.angle(w[0, 20])
d = 1e-6
dHk = (Hth(tk + d, tj) - Hth(tk - d, tj)) / (2 * d)
dHj = (Hth(tk, tj + d) - Hth(tk, tj - d)) / (2 * d)
# Lean torque_reciprocal with f(x) = -|c| a_k a_j cos(x + arg c), x = theta_j - theta_k:  d/dphi f(theta - phi) = -f'(theta - phi)
ak, aj = abs(w[0, 3]), abs(w[0, 20])
f_prime = lambda x: abs(c) * ak * aj * math.sin(x + np.angle(c))
lean_dHj = f_prime(tj - tk)                                                 # derivative wrt the output angle theta (= theta_j)
lean_dHk = -f_prime(tj - tk)                                                # derivative wrt the input angle phi (= theta_k)
e_en = abs(dHk - lean_dHk) + abs(dHj - lean_dHj)
# triad: a single T entry; charge-1 sum rule tau_j = tau_k = -tau_i (the organ's torque on its inputs is minus its drive on the output)
orgT = make_body_org(body_kw=dict(n_hidden=0, modules=1), triad=True)
res_tri = []
for trial in range(20):
    p = int(rng.integers(0, len(ow.IU)))
    i_out = int(rng.integers(0, 16))
    Tm = np.zeros((16, len(ow.IU)), dtype=np.complex128)
    Tm[i_out, p] = 0.4 * np.exp(1j * rng.uniform(-np.pi, np.pi))
    orgT.T = Tm
    orgT.C = np.zeros((N, N), dtype=np.complex128)
    w = (rng.uniform(0.6, 2.0, N) * np.exp(1j * rng.uniform(-np.pi, np.pi, N)))[None, :]
    F = organism_force(orgT, w)[0]
    tau = np.imag(np.conj(w[0]) * F)
    j_in, k_in, l_out = int(ow.IU[p]), int(ow.JU[p]), 16 + i_out
    scale = abs(tau[j_in]) + abs(tau[k_in]) + abs(tau[l_out]) + 1e-12
    res_tri.append((abs(tau[j_in] - tau[k_in]) + abs(tau[j_in] + tau[l_out])) / scale)
ok1 = max(res_pair) < 1e-12 and min(res_pair_nh) > 1e-3 and e_en < 1e-6 and max(res_tri) < 1e-12
add_row(MODULE, ["torque_reciprocal"], ["organism_w1.fast_drift (Hermitian pair coupling)", "organism_w1.triad_drift (triadic organ)", "v05.organism.energy"],
        "For any energy coupling of relative phase f(theta - phi) the torque on the input is minus the torque on the output (action = reaction); EP-legal organs must push back",
        "MATCH" if ok1 else "MISMATCH",
        "tau_k + tau_j = 0 for every Hermitian bond; dH/dtheta_k = -f'(theta_j - theta_k), dH/dtheta_j = +f'; triad: tau_j = tau_k = -tau_out",
        f"30 random Hermitian bonds: max |tau_k + tau_j|/(|tau_k| + |tau_j|) = {max(res_pair):.1e}; same bond made non-Hermitian: min {min(res_pair_nh):.2f} (reciprocity broken); "
        f"energy derivatives vs Lean torque_reciprocal: {e_en:.1e}; 20 random single-triad organs: max sum-rule violation {max(res_tri):.1e}",
        "1e-12 (float64), 1e-6 for the finite-difference energy derivatives",
        TEST_FILE,
        "Lean: general differentiable f of a RELATIVE phase for a two-body term. The triadic organ is a three-body term in theta_j + theta_k - theta_i, a charge-1 form not covered "
        "by torque_reciprocal; its torque sum rule (inputs equal each other, output opposite) is shown here, and follows from invariance under the joint rotation of the three phases.",
        "This is exactly the C4 mechanism of v09/DESIGN.md: the organ that drives L from sensory pairs necessarily torques P (dP_j = sum conj(S) w_i conj(w_k)).")

# ---- Row 2 (B). exact two-body capture law at the organism's deterministic steady state ----------------------------------------------------
def two_body(kappa, cmag, psi_target, carg=0.7, phi_cue=0.3, pin=160.0, steps=3000):
    o = make_body_org(body_kw=dict(n_hidden=0, modules=1), phys_kw=dict(clamp_strength=kappa, T=0.0))
    c = cmag * np.exp(1j * carg)
    C = np.zeros((N, N), dtype=np.complex128)
    C[0, 16], C[16, 0] = c, np.conj(c)                                       # sensory unit 0 <-> reader (L unit 16)
    o.C = C
    cue = np.zeros((1, 16)); cue[0, 0] = phi_cue
    msk = np.zeros((1, 16), dtype=bool); msk[0, 0] = True
    theta_read = phi_cue + psi_target - carg                                 # pin the reader so that arg(c) + theta_L - phi = psi_target (before back-action)
    tgt = np.full((1, 16), theta_read)
    w0 = np.full((1, N), 0.7 + 0.1j)
    w, _ = ow.langevin(w0, o, np.random.default_rng(1109), steps, cue, msk, tgt, pin)
    resid = float(np.max(np.abs(organism_force(o, w, cue, msk, tgt, pin)[0][[0, 16]])))
    delta = wrap(np.angle(w[0, 0]) - phi_cue)
    b = abs(w[0, 16])
    psi = wrap(np.angle(c) + np.angle(w[0, 16]) - phi_cue)                     # measured relative phase of the reader's pull
    a = abs(w[0, 0])
    return delta, b, psi, a, resid


rows = []
for kappa in (6.0, 96.0, 0.5):
    for cmag in (0.3, 1.0, 3.0):
        for psi_t in (0.4, 1.2):
            delta, b, psi, a, resid = two_body(kappa, cmag, psi_t)
            g = cmag * b
            pred = lean_deltaStar(kappa, g, psi)
            stat = abs(kappa * math.sin(delta) - g * math.sin(psi - delta))                                  # deltaStar_stationary
            rows.append(dict(kappa=kappa, c=cmag, psi=psi, g=g, a=a, b=b, delta=delta, pred=pred, err=abs(delta - pred), stat=stat, resid=resid))
max_err = max(r["err"] for r in rows)
max_stat = max(r["stat"] for r in rows)
max_resid = max(r["resid"] for r in rows)
# deltaStar_zero: no coupling, no deviation
d0 = two_body(6.0, 0.0, 0.4)[0]
# deltaStar_mono: deviation grows with the coupling at fixed kappa and (approximately fixed) psi
mono = {}
for kappa in (6.0, 96.0):
    ds = [two_body(kappa, cm, 0.8)[0] for cm in (0.1, 0.3, 1.0, 3.0, 10.0)]
    mono[kappa] = ds
mono_ok = all(all(np.diff(v) > -1e-12) for v in mono.values())
# deltaStar_tendsto: delta* -> psi as g/kappa -> infinity
dl, bl, psil, al, _ = two_body(0.05, 3.0, 0.8)
tend = abs(dl - psil)
ok2 = max_err < 1e-9 and max_stat < 1e-9 and max_resid < 1e-7 and abs(d0) < 1e-12 and mono_ok and tend < 0.01
add_row(MODULE, ["deltaStar_stationary", "deltaStar_zero", "deltaStar_mono", "deltaStar_tendsto", "captureRatio"],
        ["organism_w1.langevin (T=0 relaxation to steady state)", "Physics.clamp_strength", "organism_w1.fast_drift"],
        "Input clamped to its cue with stiffness kappa and read by an output at relative phase psi with coupling g settles at delta* = arctan(g sin psi / (kappa + g cos psi)); kappa sin(delta*) = g sin(psi - delta*)",
        "MATCH" if ok2 else "MISMATCH",
        "delta_measured = deltaStar(kappa = clamp_strength, g = |C| b, psi); stationarity; zero at g = 0; monotone in g; -> psi as g/kappa -> infinity",
        f"{len(rows)} (kappa,|C|,psi) steady states (kappa in {{0.5,6,96}}, |C| in {{0.3,1,3}}, sensory amplitude a = {min(r['a'] for r in rows):.2f}..{max(r['a'] for r in rows):.2f}): "
        f"max|delta_measured - deltaStar| = {max_err:.1e}; max|kappa sin(delta) - g sin(psi - delta)| = {max_stat:.1e}; steady-state force residual {max_resid:.1e}; "
        f"no coupling: delta = {d0:.1e}; monotone in |C| at kappa=6: {np.round(mono[6.0], 4).tolist()}, kappa=96: {np.round(mono[96.0], 4).tolist()}; "
        f"large-g/kappa limit (kappa=0.05, g={3.0*bl:.1f}): |delta - psi| = {tend:.1e}",
        "1e-9 on delta (deterministic fixed point to 1e-8 residual); 0.01 rad for the limit statement",
        TEST_FILE,
        "Lean: phase-only two-body problem with the reader HELD at relative phase psi. The organism reader is pinned by a large nudge (nu = 160) rather than held: psi and the reader amplitude b "
        "are READ from the steady state, which makes the sensory stationarity exact. g = |C| b (not |C|): the sensory amplitude a cancels, the reader amplitude b does not -- g is the bond energy "
        "|C| a b divided by the sensory amplitude a. Noise-free (T=0); at T = 0.05 the deviations are the thermal averages (R0(A/T) law, DERIVATION_MAP T1).",
        "The capture law is the exact mechanism of the clamp x16 improvement (see notes of the direction-bound row).")

# ---- Row 3 (direction bound). at the organism's own stationary points: kappa sin(delta) = tau, |sin delta| <= B/kappa, pair alignment >= 1 - 2 (B/kappa)^2 -------
def settle_organ(kappa, tscale, seed, max_steps=60000):
    r_ = np.random.default_rng(seed)
    o = make_body_org(body_kw=dict(n_hidden=32, modules=16, mu_h=-0.2, g_h=1.0, s6_h=1.0, lam=1.0, init_ph=0.3),
                      phys_kw=dict(clamp_strength=kappa, T=0.0), triad=True, structure_seed=(seed, 101), rng_seed=(seed, 202, 0, 80))
    H = np.arange(o.N)[o.body.hidden]
    C = o.C.copy()
    C[H, :] = 0
    C[:, H] = 0                                                              # organ-only read: hidden layer disconnected (v0.9.1 gated read)
    o.C = C
    Tm = tscale * (r_.standard_normal((16, 120)) + 1j * r_.standard_normal((16, 120))) / math.sqrt(2)
    o.T = ow.project_T(Tm.astype(np.complex128), o.t_cap, "all")
    cue = r_.uniform(-np.pi, np.pi, (1, 16))
    msk = np.ones((1, 16), dtype=bool)
    q = np.zeros(o.N)
    q[H] -= 4.0                                                              # registers quenched, as in the organ-only read
    w = ow.init_state(r_, 1, o.N)
    chunk, done = 1000, 0
    while done < max_steps:
        w, _ = ow.langevin(w, o, r_, chunk, cue, msk, mu_extra=q)
        done += chunk
        F = organism_force(o, w, cue, msk, mu_extra=q, strict=False)[0]
        if np.max(np.abs(F)) < 1e-9:
            break
    # decompose the force on the sensory units: clamp part vs everything else (the "back-action" per unit amplitude)
    F_all = organism_force(o, w, cue, msk, mu_extra=q, strict=False)[0]
    F_noclamp = organism_force(o, w, None, None, mu_extra=q, strict=False)[0]
    a = np.abs(w[0, :16])
    tau = np.imag(np.conj(w[0, :16]) * F_noclamp[:16]) / a                  # tangential non-clamp force per unit amplitude
    delta = wrap(np.angle(w[0, :16]) - cue[0])
    return dict(kappa=kappa, tau=tau, delta=delta, resid=float(np.max(np.abs(F_all))), steps=done, a=a,
                guard=bool(np.max(np.abs(w)) > o.phys.amp_max * 0.999), Tmax=float(np.abs(o.T).max()))


floor_rows = []
for tscale in (0.05, 0.02):          # |T| max 0.146 / 0.058: the trained organs of v09/DESIGN.md reach 0.087-0.159 (D guard check), B rms there 0.85-1.0 (x1), ~3.0 (x16)
    for kappa in (6.0, 24.0, 96.0):
        sres = settle_organ(kappa, tscale, 1109)
        tau, delta = sres["tau"], sres["delta"]
        Bq = float(np.max(np.abs(tau)))
        stat = float(np.max(np.abs(kappa * np.sin(delta) - tau)))
        sin_ok = bool(np.all(np.abs(np.sin(delta)) <= Bq / kappa + 1e-9))
        near = bool(np.all(np.abs(delta) <= np.pi / 2))
        pairs = [math.cos(delta[a_] + delta[b_]) for a_ in range(16) for b_ in range(a_ + 1, 16)]
        min_pair = float(min(pairs))
        floor = 1 - 2 * (Bq / kappa) ** 2
        applicable = (Bq <= kappa) and near
        floor_rows.append(dict(tscale=tscale, kappa=kappa, B=Bq, Brms=float(np.sqrt(np.mean(tau ** 2))), stat=stat, sin_ok=sin_ok, near=near,
                               min_pair=min_pair, floor=floor, applicable=applicable,
                               holds=(min_pair >= floor - 1e-9) if applicable else None, resid=sres["resid"], guard=sres["guard"],
                               amp=float(np.mean(sres["a"])), Tmax=sres["Tmax"], steps=sres["steps"]))
conv_ok = all(r["resid"] < 1e-4 and not r["guard"] for r in floor_rows)
ok3 = conv_ok and all(r["stat"] <= 2 * r["resid"] + 1e-9 and r["sin_ok"] for r in floor_rows) and all(r["holds"] is not False for r in floor_rows)
mono_floor = {ts: [r["floor"] for r in floor_rows if r["tscale"] == ts] for ts in (0.05, 0.02)}
mono_meas = {ts: [r["min_pair"] for r in floor_rows if r["tscale"] == ts] for ts in (0.05, 0.02)}
ok3 = ok3 and all(np.all(np.diff(v) >= -1e-9) for v in mono_floor.values()) and all(np.all(np.diff(v) >= -1e-3) for v in mono_meas.values())
add_row(MODULE, ["stationary_sin_le", "near_cos_ge", "pair_alignment_ge", "pair_fidelity_of_clamp", "fidelity_floor_mono"],
        ["organism_w1.langevin (full candidate body, organ only, T=0 steady state)", "organism_w1.triad_drift", "Physics.clamp_strength"],
        "At a stationary point a sensory phase obeys |sin delta| <= B/kappa; near-cue pair features keep alignment >= 1 - 2 (B/kappa)^2, rising to 1 as the clamp stiffens",
        "MATCH" if ok3 else "MISMATCH",
        "kappa sin(delta_k) = tau_k (stationarity); |sin delta_k| <= B/kappa with B = max|tau|; cos(delta_a + delta_b) >= 1 - 2 (B/kappa)^2 for all pairs when B <= kappa; floor non-decreasing in kappa",
        "; ".join(f"|T|max={r['Tmax']:.3f}, kappa={r['kappa']:g}: B={r['B']:.2f} (rms {r['Brms']:.2f}), |kappa sin d - tau|={r['stat']:.0e}, floor={r['floor']:.3f}, min measured pair alignment={r['min_pair']:.3f}"
                  f"{'' if r['applicable'] else ' [Lean hypothesis B<=kappa or near-branch FAILS: bound vacuous]'}, mean |w_P|={r['amp']:.2f}, steady-state resid={r['resid']:.0e}{' GUARD BINDS' if r['guard'] else ''}" for r in floor_rows),
        "stationarity |kappa sin d - tau| <= 2 x steady-state force residual (algebraically equal to the tangential residual); bounds hold to 1e-9",
        TEST_FILE,
        "Lean: single-site stationary balance with a SUPPLIED torque bound B; no noise, no multi-site self-consistency, far branch excluded. Here B is MEASURED from the organism's own steady "
        "state (tangential non-clamp force per unit amplitude), the organ T is random and dense, scaled so |T| max is 0.15 / 0.06 (trained organs reach |T| max 0.09-0.16, B rms 0.85-1.0 at x1 and ~3.0 at x16, v09/DESIGN.md; a cap-sized random organ (|T|=0.5) drives the amplitude into the amp_max guard and was excluded: it is the off-regime implant case), hidden layer disconnected, T=0 physics, random cue."
        "The bound is TIGHT: cos(2 asin r) = 1 - 2 r^2, attained when the two largest-torque sites deviate the same way.",
        "LEAN EXPLAINS THE ORGANISM AFTER THE FACT (provenance corrected by the independent audit): the clamp x16 body (v09/gate_v09.py CLAMP_MULT=16) was found empirically in the v09 dev loop "
        "(DESIGN C1-C4, D10) and was not motivated by the Lean; this theorem's direction (fidelity rises with phase stiffness, falls with back-action) explains and validates that finding post hoc. Dev record: G2 held-out 0.24 -> 0.50/0.60, A24 0.41 -> 0.57. The mechanism attribution was first confounded with amplitude, then settled "
        "by D13 (phase-only x16: G2 0.35/0.41 and best A12; amplitude-only x16: G2 0.13, harmful). Quantitative corollaries did NOT survive: 'W1 was over-coupled (t_cap past the back-action edge)' "
        "was refuted for trained organisms (trained |T| 3-6x below the cap). So the direction is verified by an organism experiment; the optimum g* = kappa/(b sqrt6) is a noiseless certificate, not the device optimum.")

# ---- Row 4 (C). the certified-signal algebra (pure) ---------------------------------------------------------------------------------------
def certified(S, b, kappa, g):
    return g * S * (1 - 2 * (g * b / kappa) ** 2)


S, b, kappa = 1.3, 0.8, 5.0
gs = np.linspace(0.0, 3 * kappa / b, 20001)
vals = np.array([certified(S, b, kappa, g) for g in gs])
bound = 2 / (3 * math.sqrt(6)) * (S * kappa / b)
g_star = kappa / (b * math.sqrt(6))
e_le = float(vals.max() - bound)
e_opt = abs(certified(S, b, kappa, g_star) - bound)
g_arg = float(gs[int(np.argmax(vals))])
nonpos_ok = bool(np.all(vals[gs >= kappa / (b * math.sqrt(2)) - 1e-12] <= 1e-12))
# linear in kappa: the usable-readout ceiling scales with the clamp
ratios = [2 / (3 * math.sqrt(6)) * (S * k_ / b) / bound for k_ in (kappa, 4 * kappa, 16 * kappa)]
ok4 = e_le <= 1e-9 and e_opt < 1e-12 and abs(g_arg - g_star) < 2e-3 and nonpos_ok
add_row(MODULE, ["certifiedSignal_le", "certifiedSignal_opt", "certifiedSignal_nonpos", "cubic_le", "aligned_drive_ge"], ["(none: certificate algebra)"],
        "certifiedSignal = g S (1 - 2 (g b/kappa)^2) <= (2/(3 sqrt6)) S kappa / b, attained at g* = kappa/(b sqrt6), non-positive beyond g = kappa/(b sqrt2); ceiling linear in kappa",
        "NOT_TESTABLE",
        "pure real algebra: nothing in the organism's code to compare",
        f"numeric scan agrees with the Lean algebra (max over g of the certificate - bound = {e_le:.1e}; value at g* - bound = {e_opt:.1e}; argmax {g_arg:.4f} vs g* {g_star:.4f}; "
        f"non-positive beyond kappa/(b sqrt2): {nonpos_ok}; ceiling ratio for kappa x1/x4/x16 = {ratios[0]:.0f}/{ratios[1]:.0f}/{ratios[2]:.0f}... vs bound); the organism-side corollary "
        "(back-action EDGE scales exactly with kappa: 0.25/1/4 at x1/x4/x16, law_c5_optimum.py) is dev-recorded, not re-run here (24-cue implanted-organ settles are far over this script's budget)",
        "n/a",
        TEST_FILE,
        "The certificate is the optimum of the NOISELESS bound; D12/C5 found the noise-limited device optimum does not move with kappa. Implant experiments C2-C6 were off-regime (|T| at cap, amplitude at the guard).",
        "Verdict is NOT_TESTABLE for the organism: the statement is a property of a real-valued function, not of a mechanism the organism runs.")

finish(MODULE, TEST_FILE)
