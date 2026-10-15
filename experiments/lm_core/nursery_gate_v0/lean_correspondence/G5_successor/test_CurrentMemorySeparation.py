#!/usr/bin/env python3
# ---- PRELUDE (identical in every test_*.py of group G5_successor; generated, do not edit by hand) -----------------
import os, sys, json, time, math, re, pickle, hashlib, inspect, tokenize, traceback

sys.dont_write_bytecode = True            # the repository's organism code is never written: no .pyc files into it
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import pathlib
SNAP = os.environ.get("NURSERY_SNAPSHOT") or str(pathlib.Path(__file__).resolve().parents[2])   # <repo>/experiments/lm_core/nursery_gate_v0 (this suite lives in <nursery>/lean_correspondence/<group>/)
# same path convention as v09/gate_v013.py and v09/probe_*.py: put v09 first; the harness modules add v08, two_system, w1
sys.path.insert(0, os.path.join(SNAP, "v09"))

import numpy as np                                   # noqa: E402
import gate_v092 as GR                               # noqa: E402  (organism builder: GR.build)
import learners_v013_dev as V13                      # noqa: E402  (candidate V013d)
import learners_v010_dev as V10                      # noqa: E402  (hop, supersede, CUSUM; gated langevin)
import learners_v092 as L92                          # noqa: E402
import learners_2s as L2S                            # noqa: E402  (TwoSystemEP.write = the EP contrast write)
import learners_v08 as LV                            # noqa: E402  (mouth scores, v0.8 sleep with exact restore)
import ablations_v013 as AB                          # noqa: E402  (registered ablations: one-mismatch, no-hop)
from learners_2s import organ_off                    # noqa: E402
from world1 import make_bandit_world, make_chain_world, QUARTER   # noqa: E402
import organism_w1 as ow                             # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
T_START = time.time()
ROWS = []
VERDICT_ORDER = ("MISMATCH", "PARTIAL", "MATCH", "NOT_TESTABLE", "NOT_IMPLEMENTED")


def log(*a):
    print(*a, file=sys.stderr, flush=True)


def jsonable(o):
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, (set, tuple)):
        return list(o)
    return str(o)


def add_row(module, lean_decls, organism_symbols, check, verdict, lean_prediction, organism_output, tolerance,
            hypothesis_gaps, notes):
    assert verdict in VERDICT_ORDER, verdict
    ROWS.append(dict(lean_module=module, lean_decls=list(lean_decls), organism_symbols=list(organism_symbols),
                     check=check, verdict=verdict, lean_prediction=lean_prediction,
                     organism_output=organism_output, tolerance=tolerance,
                     test_file=os.path.basename(__file__), hypothesis_gaps=hypothesis_gaps, notes=notes))
    log(f"[{verdict}] {check[:110]}")


def overall_verdict(rows):
    vs = [r["verdict"] for r in rows]
    if "MISMATCH" in vs:
        return "MISMATCH"
    if "PARTIAL" in vs:
        return "PARTIAL"
    if "MATCH" in vs:
        return "MATCH" if all(v == "MATCH" for v in vs) else "PARTIAL"
    return "NOT_IMPLEMENTED" if "NOT_IMPLEMENTED" in vs else "NOT_TESTABLE"


def finish(module):
    """Write rows_<module>.json next to the script, print the one-line JSON summary LAST, exit 0 (verdicts are compared against expected_verdicts.json by ../run_all.py); a crash exits 2."""
    ov = overall_verdict(ROWS)
    with open(os.path.join(HERE, f"rows_{module}.json"), "w") as fh:
        json.dump({"module": module, "overall": ov, "rows": ROWS}, fh, indent=1, default=jsonable)
    summary = {"module": module, "overall": ov, "n_rows": len(ROWS),
               "verdicts": {v: sum(1 for r in ROWS if r["verdict"] == v) for v in VERDICT_ORDER},
               "rows": [{"check": r["check"][:90], "verdict": r["verdict"]} for r in ROWS],
               "seconds": round(time.time() - T_START, 1)}
    print(json.dumps(summary, default=jsonable), flush=True)
    sys.exit(0)


def run_main(module, fn):
    try:
        fn()
    except SystemExit:
        raise
    except Exception:
        traceback.print_exc()
        print(json.dumps({"module": module, "overall": "ERROR", "error": traceback.format_exc().splitlines()[-1]}),
              flush=True)
        sys.exit(2)
    finish(module)


# ---- organism construction (the registered builder, then re-classed to the v0.13 candidate exactly as gate_v013 does) -
def build(seed, cls=None, tag=80, role="native"):
    org, lr0 = GR.build(GR.CAND, role, seed, tag)
    cls = cls or V13.V013d
    lr = cls.__new__(cls)
    lr._org_ref = None
    lr.__dict__.update(lr0.__dict__)
    return org, lr


class SilentWorld:
    """Minimal world view for the learner: only the action codes. Any access to the hidden rule raises."""
    def __init__(self, action_codes, rule_label="sealed"):
        self.action_codes = action_codes
        self._label = rule_label

    @property
    def rule(self):
        raise AssertionError("learner read the hidden rule")


def present(world, cue, rng):
    n, m = world.present(cue, rng, 1)
    return n, m


def train_cue_to_commit(lr, org, world, cue, rng, max_ep=80):
    """Run the organism's own episodes on one cue with the true reward until its register commits."""
    n_ep, w = 0, -1
    while n_ep < max_ep:
        n, m = world.present(cue, rng, 1)
        lr.episode(org, cue, n, m, world, lambda a, c=cue: world.reward(c, a))
        n_ep += 1
        w = lr._last_w
        if w >= 0 and lr.committed[w]:
            break
    return w, n_ep


def herm_err(M):
    return float(np.abs(M - M.conj().T).max())


def chain_files():
    """Source files of every class in V013d's inheritance chain plus the oscillator body."""
    files = []
    for cls in V13.V013d.__mro__:
        mod = sys.modules.get(cls.__module__)
        f = getattr(mod, "__file__", None)
        if f and os.path.abspath(f).startswith(os.path.abspath(SNAP)) and f not in files:
            files.append(f)
    for mod in (ow, ow.v05):
        f = mod.__file__
        if f not in files:
            files.append(f)
    return files


def code_names(path):
    """All NAME tokens of a Python file (comments and string literals excluded)."""
    names = set()
    with open(path, "rb") as fh:
        for tok in tokenize.tokenize(fh.readline):
            if tok.type == tokenize.NAME:
                names.add(tok.string)
    return names


def scan_names(pattern):
    pat = re.compile(pattern, re.I)
    hits = {}
    for f in chain_files():
        for nm in sorted(code_names(f)):
            if pat.search(nm):
                hits.setdefault(os.path.basename(f), []).append(nm)
    return hits


def mouth_overlap(theta, pattern):
    """Global-phase-invariant overlap |mean exp(i(theta - pattern))| (the quantity ow.decode scores)."""
    return float(np.abs(np.mean(np.exp(1j * (theta - pattern)))))


def untrained_action_histogram(seed, n_per_cue=400):
    """Action histogram of the UNTRAINED organism's own respond() over all A cues (cue-independent by construction)."""
    world = make_bandit_world(seed)
    org, lr = build(seed)
    rng = np.random.default_rng([seed, 5])
    cues, masks, truth = [], [], []
    for c in world.cues("A"):
        n, m = world.present(c, rng, n_per_cue)
        cues.append(n); masks.append(m); truth += [world.rule[c]] * n_per_cue
    out = lr.respond(org, None, np.concatenate(cues), np.concatenate(masks), world, rng=np.random.default_rng([seed, 6]))
    return np.bincount(out, minlength=4), np.asarray(out), np.asarray(truth)
# ---- END PRELUDE ------------------------------------------------------------------------------------------------



MODULE = "CurrentMemorySeparation"
"""Lean: Foundation/Rung0_Substrate/CurrentMemorySeparation.lean: reciprocal coupling MEMORY (symmetric subspace) and antisymmetric
phase CURRENT get different types; a stored directed current drives phase while both coupling velocities are zero
(phaseOnlyCurrentField), memory cannot change that phase velocity (phaseOnlyCurrentField_phaseVelocity_memory_independent); a rank-one
write to the memory coordinate changes a prior code's readout only under nonzero overlap (overlappingRankOneMemoryWrite_changes_readout;
segregated_escape = an orthogonal write need not displace the prior code).
Organism: organism_w1 / v05 oscillator body with Hermitian C (project()), gradient (Langevin) dynamics, gated register engagement."""


def main():
    seed = 101
    world = make_bandit_world(seed)
    codes = world.action_codes
    org, lr = build(seed)
    regs = lr._regs(org)
    rng = np.random.default_rng([seed, 7])
    for c in world.cues("A")[:2]:
        for _ in range(16):
            n, m = world.present(c, rng, 1)
            lr.episode(org, c, n, m, world, lambda a, c=c: world.reward(c, a))
    diag0 = float(np.abs(np.diag(org.C)).max())

    # ------------------------------------------------------------------ Row A: memory type = Hermitian
    org0, _ = build(seed)
    herm_init, herm_trained = herm_err(org0.C), herm_err(org.C)
    re_sym = float(np.abs(org.C.real - org.C.real.T).max())
    im_anti = float(np.abs(org.C.imag + org.C.imag.T).max())
    nz_im = float(np.abs(org.C.imag).max())
    add_row(
        MODULE,
        ["reciprocalMemoryMatrix_symmetric", "reciprocalMemoryOfMatrix_apply", "antisymPart_directedCurrentMatrix"],
        ["organism_w1.project", "v05.organism.build_structure", "organism_w1.Organism.C"],
        "The stored coupling is a reciprocal memory object: exactly Hermitian at birth and after learning",
        "MATCH" if max(herm_init, herm_trained, diag0) <= 1e-12 else "MISMATCH",
        "every value of the reciprocal-memory wrapper has an exactly symmetric matrix view (reciprocalMemoryMatrix_symmetric).",
        f"max|C - C^H| = {herm_init:.1e} at birth and {herm_trained:.1e} after 32 learning episodes (zero diagonal: {diag0:.1e}); in real terms Re(C) symmetric to "
        f"{re_sym:.1e} and Im(C) antisymmetric to {im_anti:.1e}, with max|Im C| = {nz_im:.3f} (a nonzero antisymmetric-real part is stored).",
        "exact (0.0; 1e-12 allowed)",
        "Lean's memory is a real symmetric matrix; the organism's is complex Hermitian, so the antisymmetric real part is a stored, trainable coordinate B.",
        "Enforced by project() = 0.5 (C + C^H) after every write.")

    # ------------------------------------------------------------------ Row B: the dynamics has no directed-current component
    b = org.body
    mu_v, g_v, s_v = ow.v05.mu_g_vectors(b)
    modidx = b.module_index()
    onehot = np.stack([(modidx == k).astype(float) for k in range(b.modules)], axis=1)
    rr = np.random.default_rng(1)
    T_saved = org.T.copy()
    T_syn = (rr.standard_normal((16, 120)) + 1j * rr.standard_normal((16, 120))) * 0.05      # synthetic triadic organ
    org.T = T_syn.copy()
    IU, JU = ow.IU, ow.JU

    def full_drift(w):
        f = ow.fast_drift(w, org.C, mu_v, g_v, s_v, b.lam, onehot)
        dL, dP = ow.triad_drift(w, org.T)
        f = f.copy(); f[:, ow.L] += dL; f[:, ow.P] += dP
        return f

    def full_energy(w):
        H = ow.v05.energy(w, org.C, mu_v, g_v, s_v, b.lam, modidx, b.modules)
        wP, wL = w[:, ow.P], w[:, ow.L]
        HT = -np.real(np.sum(np.conj(wL)[:, :, None] * org.T[None] * (wP[:, IU] * wP[:, JU])[:, None, :], axis=(1, 2)))
        return H + HT

    w = ow.init_state(rr, 3, org.N)
    f = full_drift(w)
    h = 1e-6
    grad = np.zeros_like(w)
    for k in range(org.N):
        for part, dirv in ((0, 1.0), (1, 1j)):
            wp, wm = w.copy(), w.copy()
            wp[:, k] += h * dirv; wm[:, k] -= h * dirv
            dH = (full_energy(wp) - full_energy(wm)) / (2 * h)
            grad[:, k] += dH * (0.5 if part == 0 else 0.5j)                          # dH/dconj(w) = (dH/dx + i dH/dy) / 2
    err = float(np.abs(f + 2 * grad).max())
    scale = float(np.abs(f).max())
    org.T = T_saved
    add_row(
        MODULE,
        ["phaseOnlyCurrentField", "phaseOnlyCurrentField_memoryVelocity", "phaseOnlyCurrentField_currentVelocity", "directedCurrentMatrix_antisymmetric",
         "DirectedCurrent", "antisymmetricSuccessorWeight_inert_in_KuramotoEnergy (ReciprocalTwoSlot)"],
        ["organism_w1.fast_drift", "organism_w1.triad_drift", "v05.organism.energy", "organism_w1.langevin"],
        "The organism stores no directed current: its drift is exactly the Wirtinger gradient of its energy (dw/dt = -2 dH/d conj(w))",
        "MATCH" if err <= 1e-6 * scale else "MISMATCH",
        "A directed current is a non-gradient (antisymmetric-weight) phase flow with zero coupling velocity; a purely reciprocal memory has none: the flow is -grad H.",
        f"Learned C (Im part included) plus a synthetic triadic organ T (|T| ~ 0.05), 3 random states x 64 sites: max |drift + 2 dH/d conj(w)| = {err:.2e} against "
        f"max|drift| = {scale:.2f} (relative {err / scale:.1e}; central differences, h = 1e-6, energy = v05.energy + H_T from the organism_w1 docstring).",
        "finite-difference accuracy: relative 1e-6 allowed (observed ~1e-9)",
        "Lean separates two TYPES inside one real coupling vector; the organism rules the current out by making the whole flow a gradient (EP needs it), so the typed "
        "wrapper has nothing to wrap. The Hermitian imaginary part B enters the energy (conservatively), it is not a current.",
        "A design-level confirmation of the 'reciprocal memory only' side of the separation, and the reason EP is legal here (Capital + couplings canon: Hermitian couplings EP-legal).")

    # ------------------------------------------------------------------ Row C: segregated_escape: exact independence under gated engagement, dependence otherwise
    wA = int(np.flatnonzero(lr.committed)[0]) if lr.committed.any() else 0
    wB = [int(k) for k in np.flatnonzero(lr.carved) if int(k) != wA][0]
    cB = world.cues("A")[1]
    B = lr.reps
    nB, mB = world.present(cB, np.random.default_rng([seed, 3]), 1)
    cbB, mbB = np.repeat(nB, B, 0), np.repeat(mB, B, 0)
    muB = lr.engage(org, regs, wB)
    freeB, _ = V10.langevin(ow.init_state(np.random.default_rng([seed, 4]), B, org.N), org, np.random.default_rng([seed, 5]), 856, cbB, mbB, mu_extra=muB)
    cA = world.cues("A")[0]
    nA, mA = world.present(cA, np.random.default_rng([seed, 6]), 1)
    cbA, mbA = np.repeat(nA, B, 0), np.repeat(mA, B, 0)

    def read_A(C, gated):
        Csave = org.C
        org.C = C
        try:
            mu = lr.engage(org, regs, wA)
            mu = mu if gated else np.array(mu)                       # np.array drops the gate_units attribute: same quench, no disconnection
            with organ_off(org):
                fin, _ = V10.langevin(ow.init_state(np.random.default_rng(555), B, org.N), org, np.random.default_rng(777),
                                      org.phys.query_steps, cbA, mbA, mu_extra=mu)
        finally:
            org.C = Csave
        return fin
    C_before = org.C.copy()
    with organ_off(org):
        lr.write(org, freeB, regs[wB], cbB, mbB, codes[2], +1.0, muB)       # a real EP write into register B
    C_after = org.C.copy()
    org.C = C_before
    dC_rows = sorted({int(r) for r in np.argwhere(np.abs(C_after - C_before).max(axis=1) > 0).ravel() if r >= 32})
    g0, g1 = read_A(C_before, True), read_A(C_after, True)
    u0, u1 = read_A(C_before, False), read_A(C_after, False)
    gated_diff = float(np.abs(g0 - g1).max())
    ungated_diff = float(np.abs(u0 - u1).max())
    # a large Hermitian random overwrite of register B (the hostile case)
    rp = np.random.default_rng(2024)
    ub = regs[wB]
    R = (rp.standard_normal((len(ub), org.N)) + 1j * rp.standard_normal((len(ub), org.N))) * 0.5
    Cp = C_before.copy()
    Cp[ub, :] = R
    Cp[:, ub] = R.conj().T
    Cp = 0.5 * (Cp + Cp.conj().T)
    np.fill_diagonal(Cp, 0.0)
    gated_diff_big = float(np.abs(read_A(C_before, True) - read_A(Cp, True)).max())
    ungated_diff_big = float(np.abs(read_A(C_before, False) - read_A(Cp, False)).max())
    ok_c = gated_diff == 0.0 and gated_diff_big == 0.0 and ungated_diff > 0 and ungated_diff_big > 0
    add_row(
        MODULE,
        ["segregated_escape", "not_every_nonzero_encoding_displaces_prior", "overlappingRankOneMemoryWrite_changes_readout",
         "phaseOnlyCurrentField_phaseVelocity_memory_independent", "plastic_write_displaces"],
        ["learners_v011_dev.V011d.engage (GatedMu: shunting inhibition)", "learners_v012_dev.V012a.engage (gate_writes)", "learners_v010_dev.langevin (gated wrapper)",
         "learners_2s.TwoSystemEP.write"],
        "An orthogonal write cannot displace another memory's readout: exact independence under gated engagement; dependence when the other register is only quenched",
        "MATCH" if ok_c else "MISMATCH",
        "A nonzero write displaces a prior code's readout only if it overlaps it (overlappingRankOneMemoryWrite_changes_readout); a nonzero encoding that is orthogonal to the "
        "prior code leaves its readout unchanged (segregated_escape). Memory coordinates do not move a phase velocity that is current-driven (memory_independent).",
        f"Real EP write into register {wB} (changed hidden rows {dC_rows}); free-run read of cue A through register {wA} with identical initial state and noise: "
        f"GATED engagement (other registers disconnected): max|difference| = {gated_diff} (bit-identical); same read with other registers only QUENCHED: {ungated_diff:.3e}. "
        f"Hostile case (register {wB}'s rows/columns overwritten by a large random Hermitian matrix): gated {gated_diff_big}, quenched-only {ungated_diff_big:.3e}.",
        "exact for the gated reads (zero); the quenched-only reads must be nonzero (non-vacuity)",
        "Lean's displacement is through a linear readout overlap; the organism's coupling is local to a register's hidden units, and disconnection makes the read a function of "
        "only the engaged register's couplings. Cross-talk survives wherever disconnection is not applied (quench alone relays drive linearly, per the V011d docstring).",
        "ORGANISM-SIDE REALISATION (the organism code does not cite this Lean file): gated engagement (V011d for reads, V012a for EP write settles) exists because quenching alone leaked "
        "(V011d docstring: a quenched oscillator still relays drive linearly; the D59d bug where a rewritten register's new answer leaked into a similar cue's read). "
        "Measured here: quench-only dependence is large, gated dependence is exactly zero, which is why register-level retention can be exact.")

    # ------------------------------------------------------------------ Row D: the organism's phase velocity IS memory-driven
    ww = ow.init_state(np.random.default_rng(3), 2, org.N)
    f0 = ow.fast_drift(ww, C_before, mu_v, g_v, s_v, b.lam, onehot)
    f1 = ow.fast_drift(ww, C_after, mu_v, g_v, s_v, b.lam, onehot)
    dv = float(np.abs(f1 - f0).max())
    add_row(
        MODULE,
        ["phaseOnlyCurrentField_phaseVelocity_memory_independent", "phaseOnlyCurrentTrajectory_suppliedMemoryReadout", "phaseOnlyCurrentTrajectory_hasDerivAt"],
        ["organism_w1.fast_drift"],
        "Opposite design: in the organism the memory coordinate is what drives the phase velocity",
        "NOT_IMPLEMENTED",
        "At fixed phase and typed current, changing the reciprocal-memory coordinate cannot change the phase velocity.",
        f"At one fixed oscillator state, replacing C by the same C after one EP write changes the drift by max|df| = {dv:.3f} (nonzero): recall IS memory-fed phase drive "
        "(w @ C^T in fast_drift), there is no separate stored current.",
        "n/a",
        "Lean's example field is a current-driven flow whose memory coordinate is inert; the organism has no current, so the example construct does not exist.",
        "Not a conflict: Lean documents this as the 'memory-fed-phase-drive hostile boundary' that the typed separation excludes for its own field; the organism sits on the other side of it by design.")

    add_row(
        MODULE,
        ["separatedCurrentMemoryState", "SwapMustFail (#check_failure)"],
        [],
        "Type-level separation (exchanging the wrappers must not typecheck)",
        "NOT_TESTABLE",
        "separatedCurrentMemoryState phase current memory is ill-typed.",
        "A statement about Lean's type checker.",
        "n/a",
        "n/a",
        "The runtime analogue (numpy arrays are untyped) is the Hermitian projection of Row A.")


run_main(MODULE, main)
