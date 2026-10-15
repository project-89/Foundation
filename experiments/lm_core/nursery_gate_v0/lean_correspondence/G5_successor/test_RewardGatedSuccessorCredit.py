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



MODULE = "RewardGatedSuccessorCredit"
"""Lean: Foundation/Rung0_Substrate/RewardGatedSuccessorCredit.lean (SH-04b): two controlled starts, one conjunctive terminal
Boolean return, the unchanged local EP update.  credit_live: credit = (if reward then learned(task a) else zero);
failure_no_write; terminal_consumes_all; return_consumed_once; same_local_information; rewarded_refinement;
terminal_success_probability (via fair_pair: 1/4).  Organism: the W1 reward rule inherited by V013d
(learners_w1.RewardSegEP.episode: act, one Boolean reward, SUCCESS -> one symmetric EP contrast toward the TAKEN action's code,
FAILURE -> multiplicative depression of the register's output bonds)."""


def main():
    seed = 101
    world = make_bandit_world(seed)
    codes = world.action_codes
    cue_idx = world.cues("A")[0]
    Lx, Px = np.arange(16, 32), np.arange(16)

    # ------------------------------------------------------------------ Row A: failure_no_write
    org, lr = build(seed)
    regs = lr._regs(org)
    rng = np.random.default_rng([seed, 7])
    for _ in range(3):                                           # three forced successes: the register now has output bonds
        n, m = world.present(cue_idx, rng, 1)
        lr.episode(org, cue_idx, n, m, world, lambda a: True)
    w = lr._last_w
    u = regs[w]
    n, m = world.present(cue_idx, rng, 1)
    write_calls = []
    orig_write = L2S.TwoSystemEP.write
    L2S.TwoSystemEP.write = lambda self, *a, **k: (write_calls.append(1), orig_write(self, *a, **k))[1]
    try:
        C_before = org.C.copy()
        a_fail, r_fail = lr.episode(org, cue_idx, n, m, world, lambda a: False)      # forced FAILURE (reward = False)
    finally:
        L2S.TwoSystemEP.write = orig_write
    dC = org.C - C_before
    HL0, HL1 = C_before[np.ix_(u, Lx)], org.C[np.ix_(u, Lx)]
    ratio = float(np.linalg.norm(HL1) / np.linalg.norm(HL0))
    dep_err = float(np.abs(HL1 - (1.0 - lr.rho) * HL0).max())
    d_key = float(np.linalg.norm(dC[np.ix_(u, Px)]))
    max_dC = float(np.abs(dC).max())
    add_row(
        MODULE,
        ["failure_no_write", "credit_live", "rewarded_refinement", "terminal_consumes_all"],
        ["learners_w1.RewardSegEP.depress", "learners_w1.RewardSegEP.crm_key", "learners_w1.RewardSegEP.episode",
         "learners_v010_dev.V010.episode"],
        "failure_no_write: with reward = false the memory is exactly unchanged (finish m false = empty m.memory)",
        "MISMATCH" if max_dC > 1e-12 else "MATCH",
        "reward = false  =>  K_after = K_before exactly (max|dK| = 0): a failed episode writes nothing.",
        f"Forced failure on a register with output bonds ({len(write_calls)} EP write calls): max|dC| = {max_dC:.4f} != 0. "
        f"Output (H-L) bonds were multiplied by (1 - rho): ||H-L after|| / ||H-L before|| = {ratio:.6f} with rho = {lr.rho} "
        f"(max deviation from exactly (1-rho)*before = {dep_err:.1e}); the register's key bonds (P-H) also changed by "
        f"||dC_PH|| = {d_key:.4f} because crm_key refreshes the key from every presentation before the reward is known; "
        f"the register was un-committed (committed = {bool(lr.committed[w])}, streak = {int(lr.streak[w])}).",
        "exact: depression factor checked to float rounding (1e-12); 'no write' is a zero test on max|dC|",
        "Lean credit has no failure branch: the only effect of reward = false is that the latch is consumed. The organism "
        "adds (i) a reward-free key write (addressing) and (ii) a failure-driven output depression, which are not in "
        "the Lean model.",
        "BY DESIGN (learners_w1 docstring): an 'away' nudge is useless because MOUTH is global-phase invariant, so the learner "
        "depresses instead. Consequence for the Lean<->organism map: credit_live / rewarded_refinement describe only the "
        "success branch; no Lean theorem bounds the depression step (a contraction of the H-L block by 1-rho, which can "
        "only shrink the bank and cannot move it toward another action). SUGGESTED LEAN STATEMENT: monotone decrease of "
        "|K_HL| under depress and preservation of the sign pattern.")

    # ------------------------------------------------------------------ Row B: success writes toward the TAKEN action; the target map never enters
    pres = []
    rr = np.random.default_rng([seed, 31])
    for _ in range(10):
        pres.append(world.present(cue_idx, rr, 1))
    bits = [True, False, True, True, False, True, False, False, True, True]
    finals, reward_counts, targets_ok, n_succ_writes = [], [], [], 0
    for label, wv in (("sealed-A", SilentWorld(codes, "A")), ("sealed-B", SilentWorld(codes, "B")), ("real", world)):
        org_b, lr_b = build(seed)
        spy = []
        orig = L2S.TwoSystemEP.write

        def spy_write(self, org_, free, units, cue_b, mask_b, target, s, mu_extra, _spy=spy):
            _spy.append((np.array(target).copy(), float(s)))
            return orig(self, org_, free, units, cue_b, mask_b, target, s, mu_extra)
        L2S.TwoSystemEP.write = spy_write
        calls = []
        try:
            taken = []
            for (n, m), bit in zip(pres, bits):
                cnt = [0]

                def reward_fn(a, _b=bit, _c=cnt):
                    _c[0] += 1
                    return _b
                a, r = lr_b.episode(org_b, cue_idx, n, m, wv, reward_fn)
                taken.append(a); calls.append(cnt[0])
        finally:
            L2S.TwoSystemEP.write = orig
        finals.append(org_b.C.copy()); reward_counts.append(calls)
        if label == "real":
            # every success-path write targets the code of the action actually taken at that episode
            def code_index(t):
                hit = [a_ for a_ in range(4) if np.array_equal(t, codes[a_])]
                return hit[0] if hit else -1
            write_targets = [code_index(t) for t, s_ in spy]
            targets_ok = [x >= 0 for x in write_targets]
            n_succ_writes = len(spy)
            s_signs = sorted({s_ for t, s_ in spy})
            taken_actions = taken
    ident = bool(np.array_equal(finals[0], finals[1]) and np.array_equal(finals[0], finals[2]))
    once = all(c == 1 for cs in reward_counts for c in cs)
    # the write targets must be a subset of the taken actions, in order, and each equals the taken action of a success episode
    succ_taken = [a for a, b in zip(taken_actions, bits) if b]
    tgt_is_taken = write_targets == succ_taken[:len(write_targets)] and len(write_targets) > 0
    ok = ident and once and tgt_is_taken and all(targets_ok)
    add_row(
        MODULE,
        ["same_local_information", "terminal_consumes_all", "return_consumed_once", "credit_live", "rewarded_refinement"],
        ["learners_w1.RewardSegEP.episode", "learners_v010_dev.V010.episode", "learners_2s.TwoSystemEP.write"],
        "Credit depends only on the local episode record and ONE Boolean return; the hidden target map never enters; "
        "a success writes toward the executed action",
        "MATCH" if ok else "MISMATCH",
        "The student's terminal operation has an executed pair and one Boolean return, not a target map "
        "(same_local_information): identical local latch + identical return => identical jobs; each return is consumed once.",
        f"10 episodes on one cue with the SAME Boolean reward sequence {bits} (independent of the action), run in three "
        f"worlds (two sealed stubs whose hidden `rule` raises on access, and the real World1): final coupling matrices "
        f"bit-identical = {ident}; reward_fn called exactly once per episode = {once}; EP write calls on the success path "
        f"= {n_succ_writes} with sign s in {s_signs}; each write's target equals codes[a_taken] of the corresponding "
        f"success episode: {tgt_is_taken} (write_targets = {write_targets}, successes took {succ_taken}).",
        "exact (np.array_equal on C; array_equal on code vectors)",
        "Lean's two binary cells and conjunctive return vs the organism's one cue -> 4 actions with a single Boolean; "
        "the organism also uses the world object for action_codes only.",
        "This is the organism's literal 'reward is a Boolean, truth lives only in the world' contract (world1 docstring), "
        "checked by sealing the rule, not by reading the code.")

    # ------------------------------------------------------------------ Row C: credit -> readout latency (credit_live: the written bank IS what a fresh query reads)
    org_c, lr_c = build(seed)
    lr_c.s_replay = 8                                       # keep the dense replay tiny; the register read path is what is tested
    cues3 = world.cues("A")[:3]
    rng = np.random.default_rng([seed, 41])
    order = [c for c in cues3 for _ in range(16)]
    rng.shuffle(order)
    for c in order:
        n, m = world.present(c, rng, 1)
        lr_c.episode(org_c, c, n, m, world, lambda a, c=c: world.reward(c, a))

    def acc_on(cues, key):
        res = []
        for c in cues:
            re_ = np.random.default_rng([seed, key, c])
            n, m = world.present(c, re_, 24)
            out = lr_c.respond(org_c, None, n, m, world, rng=np.random.default_rng([seed, key + 1, c]))
            res.append(float(np.mean(out == world.rule[c])))
        return float(np.mean(res)), res
    n_commit = int(lr_c.committed.sum())
    p_unit_none = lr_c.P_unit is None
    pre_sleep, _ = acc_on(cues3, 500)
    lr_c.sleep(org_c, world)
    post_sleep, per_post = acc_on(cues3, 500)
    add_row(
        MODULE,
        ["credit_live", "rewarded_refinement", "reward_improves_each_task (RewardCreditControls)"],
        ["learners_v010_dev.V010.respond", "learners_v092.TwoSystemV092._absorb (via sleep)", "learners_v091.TwoSystemV091.respond"],
        "After rewarded episodes the credited memory is what a fresh query reads (immediately)",
        "PARTIAL",
        "credit_live / rewarded_refinement: right after the rewarded finish the memory equals learned(task) and fresh-query "
        "risk is already below chance; no further consolidation step is needed to read it.",
        f"3 cues x 16 rewarded episodes (committed registers = {n_commit}; P_unit is None before sleep: {p_unit_none}), accuracy of the organism's own respond() on 24 fresh "
        f"noisy presentations per cue: BEFORE any sleep {pre_sleep:.3f} (= untrained chance level, the credited registers are "
        f"not consulted); AFTER one sleep (dense replay shortened to s_replay = 8, which also runs _absorb and builds the "
        f"familiarity table P_unit/theta_fam) {post_sleep:.3f} (per cue {np.round(per_post, 2).tolist()}).",
        "descriptive; chance level 0.25 with 72 presentations per condition has sd 0.05",
        "Lean's readout (readSuccessor) reads K directly. The organism's read path is arbitrated by a familiarity table that "
        "is only built at sleep (V010.respond returns the dense-organ read while P_unit is None), so credit becomes readable at "
        "the next sleep, not at the episode.",
        "In every registered harness a sleep follows each 16-episode day, which hides this latency. It is a real gap between "
        "'the memory is written' (immediate) and 'the memory is read' (after _absorb); any Lean theorem that composes credit "
        "with a fresh-query bound is silent about it. Dense-organ replay was shortened (s_replay 288 -> 8) for runtime.")

    # ------------------------------------------------------------------ Row D: terminal_success_probability (zero state)
    counts, out, truth = untrained_action_histogram(seed, n_per_cue=400)
    N = int(counts.sum())
    p_hat = float(np.mean(out == truth))
    sig = math.sqrt(0.25 * 0.75 / N)
    chi2 = float(((counts - N / 4.0) ** 2 / (N / 4.0)).sum())
    ok_p = abs(p_hat - 0.25) <= 4 * sig and chi2 < 16.27                  # chi^2_3 critical value at p = 0.001
    add_row(
        MODULE,
        ["terminal_success_probability", "fair_pair_mass (SuccessorTrajectoryPushforward)", "zero_physical_action_uniform"],
        ["learners_v010_dev.V010.respond", "organism_w1.decode"],
        "Untrained success probability under the organism's own exploration is 1/4 for every hidden target",
        "MATCH" if ok_p else "MISMATCH",
        "fairPair is uniform on the 4 outcome pairs and success(target, actual) holds iff actual = target: probability 1/4 "
        "for every target.",
        f"Untrained organism, {N} respond() calls over 6 cues x 400 noisy presentations: action counts {counts.tolist()} "
        f"(chi2_3 = {chi2:.2f}); success rate against each cue's rewarded action = {p_hat:.4f} (target 0.25, sd {sig:.4f}).",
        f"statistical: |p - 1/4| <= 4 sd = {4 * sig:.4f} and chi2_3 < 16.27 (p = 0.001)",
        "Lean's 1/4 is two fair bits; the organism has 4 actions, so 1/4 is one 4-ary draw. Same number, different sample space.",
        "The untrained output slot L is decoupled from the cue (H-L bonds start at 0, direct P-L bonds are masked off), so "
        "the action is a free-phase draw and the Z4 Fourier codes make the 4 MOUTH scores exchangeable.")

    # ------------------------------------------------------------------ Row E: resource ledgers and lifetimes
    add_row(
        MODULE,
        ["eligibility_job_capacity", "eligibility_job_bits", "finite_episode_budget", "frozen_delay_ladder",
         "no_live_slot_no_credit", "one_step_expires", "one_step_zero_keeps_latest", "first_expires_at_nine",
         "second_still_live_at_nine", "physical_acquisition_refines", "physical_first_rejection_aborts"],
        [],
        "Latch lifetimes, slot ages, delay ladder, two-start physical acquisition abort, and state/step-count ledgers",
        "NOT_IMPLEMENTED",
        "A 19-valued remaining-lifetime per slot, two ageing slots (first slot ages through the 9-step second query), "
        "|Slots x Jobs| = 148225 <= 2^18, 393234 + delay primitive operations per episode.",
        "No such objects exist in the organism (see test_DelayedSuccessorEligibility: static scan finds no lifetime/latch "
        "names; credit is same-episode). The organism's 'two starts' analogue is the chain protocol (phase A' observe, phase B' "
        "reward), where the two phases are separated by training, not by a latch.",
        "n/a",
        "SH-04b model learner (the substrate-hybrid registry) is a different program from the nursery organism.",
        "The step budget of one organism write is 3 x 856 Langevin steps at batch 4 (free + two nudged runs), plus the 856-step "
        "search settle; the Lean ledger counts a different machine.")


run_main(MODULE, main)
