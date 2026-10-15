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



MODULE = "DelayedSuccessorEligibility"
"""Lean: Foundation/Rung0_Substrate/DelayedSuccessorEligibility.lean (SH-04b preparatory: a bounded-lifetime eligibility
latch refining the one-shot SH-02 learner; plus `antisymmetric_scalar_debt`, which re-exports NullBroadcast's
traceLaw_globalScalar_null).  Organism: v09/learners_v013_dev.V013d (inherits the W1 reward rule: act, reward, same-episode
EP write).  Two questions: (A) does the organism run a delayed eligibility latch?  (B) does the null-broadcast identity
hold on the organism's own phases, and does it describe the organism's credit channel?"""


def eligibility_trace(kappa, eta, theta_hist):
    """NullBroadcast.eligibility: e(0) = 0, e(t+1) = kappa*e(t) + (-eta)*f(t), f(t)_ij = sin(theta_t,i - theta_t,j)."""
    n = theta_hist.shape[1]
    e = np.zeros((n, n))
    for th in theta_hist:
        e = kappa * e + (-eta) * np.sin(th[:, None] - th[None, :])
    return e


def sym_part(X):
    """Cancellation.symPart K i j = (K i j + K j i) / 2."""
    return 0.5 * (X + X.T)


def main():
    seed = 101
    world = make_bandit_world(seed)
    codes = world.action_codes
    cue_idx = world.cues("A")[0]

    # ------------------------------------------------------------------ Row A: no latch / lifetime / token machinery
    org, lr = build(seed)
    rng = np.random.default_rng([seed, 7])
    hits = scan_names(r"lifetime|eligib|latch|expir|token|tick|pending")
    n, m = world.present(cue_idx, rng, 1)
    order_log = []
    orig_write = L2S.TwoSystemEP.write

    def spy_write(self, *a, **k):
        order_log.append("write")
        return orig_write(self, *a, **k)

    L2S.TwoSystemEP.write = spy_write
    try:
        def reward_fn(a):
            order_log.append("reward")
            return True
        a, r = lr.episode(org, cue_idx, n, m, world, reward_fn)
        C_after_episode = org.C.copy()
        for k in range(3):                                   # unrelated activity after the episode
            lr.respond(org, None, n, m, world, reps=2, rng=np.random.default_rng([seed, 11, k]))
        C_later = org.C.copy()
    finally:
        L2S.TwoSystemEP.write = orig_write
    no_pending = bool(np.array_equal(C_after_episode, C_later))
    same_call = order_log == ["reward", "write"]
    unrelated = {f: [x for x in v if x != "n_eligible_log"] for f, v in hits.items()}
    unrelated = {f: v for f, v in unrelated.items() if v}
    add_row(
        MODULE,
        ["afterTicks", "tick", "ticks", "ticks_start_pending", "delayed_refines_same_episode", "expired_no_write",
         "wrong_token_ignored", "matched_consumed_once", "declared_lifetimes"],
        ["learners_w1.RewardSegEP.episode", "learners_v010_dev.V010.episode", "learners_2s.TwoSystemEP.write"],
        "Delayed eligibility latch (lifetime countdown, token match, consume-once, expiry): does the organism run one?",
        "NOT_IMPLEMENTED",
        "Lean: a latched event survives `delay < lifetime` ticks, then credit fires once, exactly like the same-episode write; "
        "past the lifetime it expires with no write (expired_no_write).",
        f"Static scan of the NAME tokens of every class in V013d's inheritance chain + the oscillator body for "
        f"lifetime|eligib|latch|expir|token|tick|pending: {hits} (the only hit, learners_v08 `n_eligible_log`, counts sleep "
        f"clusters that pass n_min, unrelated to credit). Dynamic: one forced-success episode logged the sequence {order_log} "
        f"(reward queried once, EP write immediately after, inside the same episode() call); coupling matrix after the episode "
        f"== coupling matrix after 3 later reads: {no_pending}. The organism lives entirely in the delay = 0 case.",
        "exact (static name scan; array_equal on C)",
        "Lean models a delayed observed return with a 9-valued remaining-lifetime counter; the organism's reward is "
        "revealed inside episode() and credit is applied before it returns, so there is no pending state to expire.",
        "What the organism does instead: same-episode reward-gated EP write (success) or multiplicative output depression "
        "(failure). Time-bounded memory of evidence exists only as the CUSUM leak exp(-dt/tau) in learners_v011_dev "
        "(`_decay_cus`, tau = C_TAU * iv), which implements EvidenceGatedScaling.leaky_run, not this latch.")
    assert not unrelated, f"unexpected latch-like names: {unrelated}"

    # ------------------------------------------------------------------ Row B: antisymmetric_scalar_debt on organism phases
    org, lr = build(seed)
    regs = lr._regs(org)
    rng = np.random.default_rng([seed, 21])
    n, m = world.present(cue_idx, rng, 1)
    B = lr.reps
    cue_b, mask_b = np.repeat(n, B, 0), np.repeat(m, B, 0)
    mu = lr.engage(org, regs, 0)
    w0 = ow.init_state(np.random.default_rng([seed, 22]), B, org.N)
    free, samples = V10.langevin(w0, org, np.random.default_rng([seed, 23]), 856, cue_b, mask_b,
                                 burn_in=600, samples=64, stride=4, mu_extra=mu)
    theta = np.angle(samples[:, 0, :])                         # (64 sample times, 64 sites): the organism's own phases
    kappa, eta = 0.9, 0.05                                     # free parameters of the Lean theorem (forall kappa eta r)
    e = eligibility_trace(kappa, eta, theta)
    anti_resid = float(np.abs(e + e.T).max())
    worst, scale = 0.0, float(np.abs(e).max())
    for rwd in (1.0, -2.5, 0.37, 0.0):
        worst = max(worst, float(np.abs(sym_part(rwd * e)).max()))
    delta = np.cos(theta[-1])                                  # a per-site error differenced across the bond
    diff_sym = float(np.abs(sym_part((delta[:, None] - delta[None, :]) * e)).max())

    # the organism's own reward-gated update: one EP contrast write on each of 4 carved registers (4 cues, 4 action codes)
    shares, herm, re_sym, im_anti, sym_norm, fres, fims = [], [], [], [], [], [], []
    for k, c in enumerate(world.cues("A")[:4]):
        rk = np.random.default_rng([seed, 40, k])
        nk, mk = world.present(c, rk, 1)
        cb, mb = np.repeat(nk, B, 0), np.repeat(mk, B, 0)
        muk = lr.engage(org, regs, k)
        fk, _ = V10.langevin(ow.init_state(rk, B, org.N), org, rk, 856, cb, mb, mu_extra=muk)
        lr.crm_key(org, fk, regs[k], k)
        lr.carved[k] = True
        C0 = org.C.copy()
        with organ_off(org):
            lr.write(org, fk, regs[k], cb, mb, codes[k], +1.0, muk)
        dC = org.C - C0
        fre, fim = float(np.linalg.norm(dC.real)), float(np.linalg.norm(dC.imag))
        shares.append(fim ** 2 / (fre ** 2 + fim ** 2)); fres.append(fre); fims.append(fim)
        herm.append(herm_err(dC)); re_sym.append(float(np.abs(dC.real - dC.real.T).max()))
        im_anti.append(float(np.abs(dC.imag + dC.imag.T).max())); sym_norm.append(float(np.linalg.norm(sym_part(dC.real))))
    im_share = float(np.mean(shares))
    ok_identity = worst <= 1e-12 * max(scale, 1.0) and anti_resid <= 1e-12 * max(scale, 1.0) and diff_sym > 1e-3 * scale
    add_row(
        MODULE,
        ["antisymmetric_scalar_debt", "traceLaw_globalScalar_null (NullBroadcast)", "eligibility_antisym"],
        ["organism_w1.langevin (phases)", "learners_2s.TwoSystemEP.write", "organism_w1.project"],
        "antisymmetric_scalar_debt: symPart(reward * eligibility(sin-torque trace)) = 0 for any reward scalar, on the "
        "organism's own settled phases; and is that the channel the organism's credit actually uses?",
        "PARTIAL" if ok_identity else "MISMATCH",
        "symPart(r * e) = 0 identically (e is bond-antisymmetric, derived from sin(theta_i - theta_j)); a per-site error "
        "differenced across the bond gives a NONZERO symmetric part (symUpdate_differenced_active).",
        f"Identity on 64 organism sample phases x 64 sites (kappa={kappa}, eta={eta}): max|e+e^T| = {anti_resid:.2e}, "
        f"max|symPart(r e)| = {worst:.2e} over r in (1,-2.5,0.37,0) with max|e| = {scale:.3f}; differenced channel "
        f"max|symPart| = {diff_sym:.3f} (non-vacuous). Organism's actual EP write dC on 4 registers: Hermitian error "
        f"{max(herm):.1e}; Re(dC) symmetric error {max(re_sym):.1e}, Im(dC) antisymmetric error {max(im_anti):.1e}; "
        f"over 4 writes ||Re dC|| = {np.round(fres, 3).tolist()}, ||Im dC|| = {np.round(fims, 3).tolist()}, so the imaginary "
        f"(real-antisymmetric) channel carries {100 * min(shares):.0f}-{100 * max(shares):.0f}% (mean {100 * im_share:.0f}%) "
        f"of the squared update norm; min ||symPart(Re dC)|| = {min(sym_norm):.4f} > 0.",
        "identity: float rounding only (1e-12 * max|e|; sin is odd and a-b = -(b-a) exactly); channel shares: descriptive",
        "Lean's trainable coupling is a REAL SYMMETRIC K; the organism's is a COMPLEX HERMITIAN C = A + iB (B real "
        "antisymmetric), so the antisymmetric channel the null theorem kills for K is a trainable coordinate B here. "
        "Also: the organism keeps no leaky eligibility trace at all; its learning signal is the difference of two "
        "equilibrium pair-moment estimates under +/- nudge (a state-differenced signal), gated by the reward scalar.",
        "The identity is exact on organism data but is not a protection the organism relies on: its update is a reward-gated "
        "symmetric (Hermitian) contrast, never a scalar times a sine trace (learners_w1 docstring cites NullBroadcast.lean:107,135 "
        "for exactly this design choice). LEAN->ORGANISM DESIGN CONSTRAINT: the null result ruled out reward-modulated "
        "Hebbian credit on the XY trace and pushed the learner to EP contrast. A Hermitian version of the null theorem "
        "(scalar x anti-Hermitian trace) is not in Lean and is the missing statement for the organism's actual channel.")

    # ------------------------------------------------------------------ Row C: counting facts
    add_row(
        MODULE,
        ["eligibility_cardinality", "finite_eligibility_memory"],
        [],
        "Finite eligibility state count (73 states, fits 7 bits)",
        "NOT_TESTABLE",
        "Fintype.card (Option Eligibility) = 73 <= 2^7: a count of the reference machine's latch states.",
        "The organism has no latch type to count; its learner state is dicts/arrays (committed, streak, cus, revising, ...) "
        "with no fixed-width encoding.",
        "n/a",
        "State-space counting for a finite reference machine.",
        "Nothing to compare: the organism's analogous resource ledger (plastic bytes) is accounted separately in the gate "
        "harness (gate_v09* plastic_bytes_*), not in this module's terms.")


run_main(MODULE, main)
