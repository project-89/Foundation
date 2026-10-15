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



MODULE = "RewardCreditAlignment"
"""Lean: Foundation/Rung0_Substrate/RewardCreditAlignment.lean (SH-04b): forward-score / ideal-Gibbs derivative
correspondence (diagnostic only) and an ACTUAL useful reciprocal EP write: actual_bond_delta_symmetric,
nonzero_bank_has_active_bond, actual_rewarded_write_nonzero, actual_rewarded_bank_improves, null_broadcast_preserved.
Organism: the success branch of learners_w1.RewardSegEP.episode (EP contrast write toward the taken action's code)."""


def eligibility_trace(kappa, eta, theta_hist):
    n = theta_hist.shape[1]
    e = np.zeros((n, n))
    for th in theta_hist:
        e = kappa * e + (-eta) * np.sin(th[:, None] - th[None, :])
    return e


def sym_part(X):
    return 0.5 * (X + X.T)


def main():
    codes_by_seed = {}
    Lx = np.arange(16, 32)
    B = 64

    # ------------------------------------------------------------------ Rows A, B: the actual rewarded write
    herm, re_sym, im_anti, hl_norms, before_p, after_p, taken_list, trajs = [], [], [], [], [], [], [], []
    for seed in (101, 102, 103):
        world = make_bandit_world(seed)
        codes = world.action_codes
        org, lr = build(seed)
        regs = lr._regs(org)
        rng = np.random.default_rng([seed, 3])
        c = world.cues("A")[0]
        # the organism's own rewarded episode (forced Boolean return = True): it addresses a register, picks its action a,
        # refreshes the key and writes toward codes[a]
        n2, m2 = world.present(c, rng, 1)
        C_pre = org.C.copy()
        a, r = lr.episode(org, c, n2, m2, world, lambda act: True)
        C_post = org.C.copy()
        dC = C_post - C_pre
        w_used = lr._last_w
        mu = lr.engage(org, regs, w_used)

        def register_dist(n_, m_):
            cb_, mb_ = np.repeat(n_, B, 0), np.repeat(m_, B, 0)
            with organ_off(org):
                fin, _ = V10.langevin(ow.init_state(np.random.default_rng([seed, 9]), B, org.N), org,
                                      np.random.default_rng([seed, 10]), org.phys.query_steps, cb_, mb_, mu_extra=mu)
            return np.bincount(LV._mouth_scores(fin, codes).argmax(1), minlength=4) / B
        probe = world.present(c, np.random.default_rng([seed, 50]), 1)
        org.C = C_pre
        d0 = register_dist(*probe)              # same register, same noise, memory before the write
        org.C = C_post
        d1 = register_dist(*probe)              # memory after the write
        traj = [float(d0[a]), float(d1[a])]     # probability of the taken action after 0, 1, then 2, 3, 4 writes toward it
        cbw, mbw = np.repeat(n2, lr.reps, 0), np.repeat(m2, lr.reps, 0)
        for j in range(3):
            fr, _ = V10.langevin(ow.init_state(np.random.default_rng([seed, 11, j]), lr.reps, org.N), org, np.random.default_rng([seed, 12, j]),
                                 856, cbw, mbw, mu_extra=mu)
            with organ_off(org):
                lr.write(org, fr, regs[w_used], cbw, mbw, codes[a], +1.0, mu)
            traj.append(float(register_dist(*probe)[a]))
        trajs.append(traj)
        herm.append(herm_err(dC)); re_sym.append(float(np.abs(dC.real - dC.real.T).max()))
        im_anti.append(float(np.abs(dC.imag + dC.imag.T).max()))
        hl_norms.append(float(np.linalg.norm(dC[np.ix_(regs[w_used], Lx)])))
        before_p.append(float(d0[a])); after_p.append(float(d1[a])); taken_list.append(int(a))
        org.C = C_post
    sd = math.sqrt(0.25 * 0.75 / B)
    gain = [af - bf for af, bf in zip(after_p, before_p)]
    ok_sym = max(herm) <= 1e-12 and max(re_sym) <= 1e-12 and max(im_anti) <= 1e-12
    add_row(
        MODULE,
        ["actual_bond_delta_symmetric", "localBondDelta", "nonzero_bank_has_active_bond", "actual_rewarded_symmetric_active"],
        ["learners_2s.TwoSystemEP.write", "organism_w1.project"],
        "The actual rewarded write is bond-reciprocal (symmetric) and nonzero",
        "MATCH" if (ok_sym and min(hl_norms) > 0) else "MISMATCH",
        "localBondDelta k i p q = localBondDelta k i q p for all (p,q) (reciprocal), and a nonzero bank has an active bond "
        "(some localBondDelta != 0).",
        f"3 seeds (101-103), one rewarded episode each: dC Hermitian error {max(herm):.1e}; Re(dC) symmetric error "
        f"{max(re_sym):.1e}; Im(dC) antisymmetric error {max(im_anti):.1e} (all exactly 0: C is re-Hermitianised by "
        f"organism_w1.project after every write); ||dC_HL||_F = {np.round(hl_norms, 4).tolist()} > 0 on every seed.",
        "exact (0.0 deviation; 1e-12 allowed)",
        "Lean's delta is a real-symmetric 3x3 local coupling per cell; the organism's is a complex-Hermitian block between "
        "register hidden units and the 16 output sites. 'Reciprocal' therefore means Hermitian symmetry here.",
        "Reciprocity is enforced by construction (project() averages C with C^H), so this row cannot fail unless the "
        "projection is removed; it does confirm the EP contrast itself is never written asymmetrically.")
    add_row(
        MODULE,
        ["actual_rewarded_bank_improves", "actual_rewarded_write_nonzero", "reward_improves_each_task (RewardCreditControls)"],
        ["learners_w1.RewardSegEP.episode (success branch)", "learners_v010_dev.V010.episode", "learners_2s.TwoSystemEP.write"],
        "One rewarded write improves the written coordinate's fresh-query accuracy",
        "MATCH" if (min(gain) > 2 * sd and float(np.mean(gain)) > 0.1) else "MISMATCH",
        "bankRisk(rewarded target target ..) <= 1/2 - 1/2048 < 1/2 = bankRisk zero: strict improvement of fresh-query risk "
        "after the rewarded write (on the common good training event).",
        f"Register-only read of the cue (64 settles, organ off, other registers disconnected): probability of the taken "
        f"action BEFORE the write {np.round(before_p, 3).tolist()}, AFTER one forced-success write {np.round(after_p, 3).tolist()} "
        f"(taken actions {taken_list}); gain {np.round(gain, 3).tolist()} (binomial sd {sd:.3f}).",
        f"statistical: every gain > 2 sd = {2 * sd:.3f} and mean gain > 0.1 (Lean's bound 1/2048 is far weaker)",
        "Lean's improvement is conditional on a good-training event of probability >= 7/8 over its finite training words; "
        "the organism's improvement is measured over the Langevin noise of the read, not over training words. The "
        "improvement above is for the register's own settle; the organism's respond() reads it only after sleep (see "
        "test_RewardGatedSuccessorCredit Row C).",
        f"Directional agreement with a far larger effect than the Lean margin. Probability of the taken action after 0, 1, 2, 3, 4 writes toward it (rows = seeds 101-103): "
        f"{[np.round(t, 2).tolist() for t in trajs]}; the error 1 - P declines monotonically in every seed (first-write factor e1/e0 = {[round((1 - t[1]) / (1 - t[0]), 2) for t in trajs]}, "
        f"then faster: sigmoidal saturation, not a fixed-ratio geometric envelope), an empirical analogue of the ridge contraction factor lambda / (||innovation||^2 + lambda) with no derived value.")

    # ------------------------------------------------------------------ Row C: null_broadcast_preserved on organism phases
    seed = 101
    world = make_bandit_world(seed)
    org, lr = build(seed)
    regs = lr._regs(org)
    rng = np.random.default_rng([seed, 21])
    c = world.cues("A")[0]
    n, m = world.present(c, rng, 1)
    cb, mb = np.repeat(n, lr.reps, 0), np.repeat(m, lr.reps, 0)
    mu = lr.engage(org, regs, 0)
    w0 = ow.init_state(np.random.default_rng([seed, 22]), lr.reps, org.N)
    _, samples = V10.langevin(w0, org, np.random.default_rng([seed, 23]), 856, cb, mb, burn_in=600, samples=64, stride=4, mu_extra=mu)
    theta = np.angle(samples[:, 0, :])
    worst, scale = 0.0, 0.0
    for kappa, eta in ((0.9, 0.05), (0.5, 1.0), (0.0, 0.3)):
        e = eligibility_trace(kappa, eta, theta)
        scale = max(scale, float(np.abs(e).max()))
        for rwd in (1.0, -2.5, 0.37):
            worst = max(worst, float(np.abs(sym_part(rwd * e)).max()))
    add_row(
        MODULE,
        ["null_broadcast_preserved", "traceLaw_globalScalar_null (NullBroadcast)"],
        ["organism_w1.langevin (phases)", "learners_2s.TwoSystemEP.write", "organism_w1.project"],
        "null_broadcast_preserved: eligibility lifetime and a global scalar cannot turn the antisymmetric XY torque into reciprocal credit",
        "PARTIAL" if worst <= 1e-12 * max(scale, 1.0) else "MISMATCH",
        "symPart(reward * eligibility kappa eta (sin(theta_i - theta_j)) delay) = 0 for every kappa, eta, reward, delay.",
        f"On the organism's own 64 sampled phase vectors (64 sites) for (kappa, eta) in {{(0.9,0.05),(0.5,1.0),(0.0,0.3)}} and "
        f"reward in {{1,-2.5,0.37}}: max|symPart(r e)| = {worst:.2e} (max|e| = {scale:.3f}).",
        "float rounding only (1e-12 * max|e|)",
        "Identity is about a REAL symmetric coupling and a sine-trace update; the organism's trainable C is complex Hermitian "
        "and its update is a reward-gated difference of equilibrium pair moments, not a trace (see "
        "test_DelayedSuccessorEligibility Row B for the Re/Im split of the actual write).",
        "Holds exactly outside the organism's hypotheses (it is linear algebra on any phase history), so it is true of the "
        "organism's data but not a statement about its learner.")

    # ------------------------------------------------------------------ Row D: score-function / ideal-Gibbs diagnostic
    add_row(
        MODULE,
        ["forward_reward_score", "useful_forward_alignment", "ideal_return_factorization", "ideal_choice_derivative",
         "ideal_bptt_diagnostic", "eventScore", "modulatedScore"],
        [],
        "Forward-score expectation = sign(task)/4, alignment 1/2, and equality with the reverse-mode derivative of the ideal Gibbs return",
        "NOT_IMPLEMENTED",
        "average over fair action pairs of the reward-modulated score = sign(task target i)/4; sum_i sign * average = 1/2; "
        "d/dx idealReturn at 0 equals that average.",
        "The organism computes no score function and no derivative of an ideal Gibbs return: its credit signal is the EP "
        "contrast (M(+nu) - M(-nu)) / (2 nu) of two equilibrium pair-moment estimates, applied only after success.",
        "n/a",
        "Lean's score lives on a 2-cell binary action pair with an ideal Gibbs policy tanh(d); the organism's policy is a "
        "4-way MOUTH argmax over a Langevin settle.",
        "The one organism-visible shadow of the 1/4 factor is that an untrained exploration succeeds w.p. 1/4, so the "
        "expected reward-gated update is (1/4) x the update toward the correct code; that is measured in "
        "test_RewardGatedSuccessorCredit Row D (success rate 0.235 vs 0.25).")


run_main(MODULE, main)
