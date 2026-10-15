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



MODULE = "ObservedSuccessorAssociationLearning"
"""Lean: Foundation/Rung0_Substrate/ObservedSuccessorAssociationLearning.lean (SH-02): observed (previous, current) pairs train
the unchanged SH-01 learner: episode k pair c w = train k (address pair.1) c (alignment pair.2 c) w; unobserved_address_unchanged,
learned_coordinate, observed_outcome_calls_same_learner, unseen_edge_no_acquisition, one_sided_swap_*, shuffled_transition_zero_mean_write,
observation_consumed_once.  Organism: the W0 consequence-clamp write learners_2s.TwoSystemEP.observe (cue on P, revealed
consequence pattern on L as the EP target), used as phase A' of the R6 chain protocol."""

QUARTERS = QUARTER


def write_delta(lr, org, regs, w, free, cue_b, mask_b, target, s, mu, state0):
    """dC of ONE learner.write from a fixed start (matrix and rng state restored first)."""
    C0 = org.C.copy()
    org.rng.bit_generator.state = state0
    with organ_off(org):
        lr.write(org, free, regs[w], cue_b, mask_b, target, s, mu)
    d = org.C - C0
    org.C = C0
    return d


def main():
    seed = 101
    world = make_chain_world(seed, n=3)
    codes = world.action_codes
    full = np.ones((1, 16), bool)
    baseline = math.sqrt(math.pi / (4 * 16))

    # ------------------------------------------------------------------ Row A: locality of the observed write
    org, lr = build(seed, tag=71)
    regs = lr._regs(org)
    rng = np.random.default_rng([seed, 7, 71])
    viol, supports, n_obs = [], [], 0
    order = [c for c in world.cues("x") for _ in range(8)]
    rng.shuffle(order)
    for i in order:
        n, m = world.present(i, rng, 1)
        C0 = org.C.copy()
        lr.observe(org, i, n, m, world.consequence(i), world)
        d = np.abs(org.C - C0)
        n_obs += 1
        hid_rows = sorted({int(r) for r in np.argwhere(d.max(axis=1) > 0).ravel() if r >= 32})
        regs_touched = sorted({(r - 32) // 2 for r in hid_rows})
        if len(regs_touched) != 1:
            viol.append(("touched registers", regs_touched))
            continue
        u = regs[regs_touched[0]]
        Wm = np.zeros((org.N, org.N), bool)
        Wm[np.ix_(u, np.arange(32))] = True; Wm[np.ix_(np.arange(32), u)] = True; Wm[np.ix_(u, u)] = True
        outside = float(d[~Wm].max()) if (~Wm).any() else 0.0
        if outside > 0.0:
            viol.append(("outside write mask", outside))
        supports.append(regs_touched[0])
    ok_a = not viol and n_obs == 24
    add_row(
        MODULE,
        ["unobserved_address_unchanged", "learned_coordinate", "train_other_cell", "selected_update_locality", "observed_data_indistinguishability"],
        ["learners_2s.TwoSystemEP.observe", "learners_w1.RewardSegEP.write", "organism_w1.project"],
        "An observed pair changes only its own address: every other register's couplings are bit-identical",
        "MATCH" if ok_a else "MISMATCH",
        "episode k pair c w j = k j for every cell j != address pair.1 (unobserved_address_unchanged); separate cells compose (learned_coordinate).",
        f"{n_obs} consecutive observes (3 pairs x 8) on a fresh organism: after each one the set of changed hidden rows belongs to exactly ONE register, "
        f"and no coupling outside that register's write mask (its rows/columns against P, L and itself) changed by even one bit: violations = {viol}; "
        f"registers touched over the run = {sorted(set(supports))}.",
        "exact (zero tolerance on every entry outside the mask)",
        "Lean addresses a cell by the decoded previous symbol; the organism addresses a register by winner-take-all amplitude + key match (vigilance 0.5), so one pair "
        "can occupy several registers over repeated noisy observations (3 pairs used 7 registers in development).",
        "The locality is exact because the EP write is masked to the engaged register and C is otherwise untouched; this is the mechanism behind retention in the segregated "
        "store (see test_PhysicalNurseryGrowthRefinement and test_CurrentMemorySeparation).")

    # ------------------------------------------------------------------ Row B: observed outcome and rewarded success call the same learner
    calls = []
    orig = L2S.TwoSystemEP.write

    def spy(self, org_, free, units, cue_b, mask_b, target, s, mu_extra):
        calls.append((np.array(target).copy(), float(s), id(type(self))))
        return orig(self, org_, free, units, cue_b, mask_b, target, s, mu_extra)
    L2S.TwoSystemEP.write = spy
    try:
        org2, lr2 = build(seed, tag=72)
        rng2 = np.random.default_rng([seed, 17])
        n, m = world.present(0, rng2, 1)
        lr2.observe(org2, 0, n, m, world.consequence(0), world)
        obs_calls = list(calls); calls.clear()
        bw = make_bandit_world(seed)
        c = bw.cues("A")[0]
        n, m = bw.present(c, rng2, 1)
        a, r = lr2.episode(org2, c, n, m, bw, lambda act: True)
        succ_calls = list(calls)
    finally:
        L2S.TwoSystemEP.write = orig
    same_fn = (len(obs_calls) == 1 and len(succ_calls) == 1 and obs_calls[0][1] == 1.0 and succ_calls[0][1] == 1.0)
    obs_target_ok = same_fn and bool(np.allclose(obs_calls[0][0], world.consequence(0)))
    succ_target_ok = same_fn and bool(np.array_equal(succ_calls[0][0], bw.action_codes[a]))
    add_row(
        MODULE,
        ["observed_outcome_calls_same_learner", "episode_exact", "matched_positive_same_learner", "observation_consumed_once"],
        ["learners_2s.TwoSystemEP.observe", "learners_w1.RewardSegEP.episode", "learners_2s.TwoSystemEP.write"],
        "The observed-pair write and the rewarded-success write are the same local learner",
        "MATCH" if (obs_target_ok and succ_target_ok) else "MISMATCH",
        "advance (advance .. (.previous p c)) (.current y) = train k (address p) c (alignment y c): the observed outcome calls exactly the SH-01 learner, once.",
        f"One observe call -> {len(obs_calls)} call(s) of TwoSystemEP.write with s = {obs_calls[0][1]} and target equal to the revealed consequence pattern: {obs_target_ok}; "
        f"one forced-success episode -> {len(succ_calls)} call(s) of the same function with s = {succ_calls[0][1]} and target equal to the code of the taken action: {succ_target_ok}.",
        "exact (array equality / allclose of the target vector)",
        "Lean's observation pair is two latched symbols in order; the organism's `observe` is a single call carrying cue and consequence together, so there is no previous/current latch.",
        "The unification the Lean file proves for observed vs rewarded credit is literal in the organism: both paths bottom out in the one EP-contrast write.")

    # ------------------------------------------------------------------ Row C: unseen edges are not acquired; Row D: one-sided storage swap
    def stored(swapped, n_pairs_stored, per):
        org_, lr_ = build(seed, tag=73 if not swapped else 74)
        regs_ = lr_._regs(org_)
        r_ = np.random.default_rng([seed, 27, int(swapped)])
        order_ = [c for c in range(n_pairs_stored) for _ in range(per)]
        r_.shuffle(order_)
        for i in order_:
            if not swapped:
                n_, m_ = world.present(i, r_, 1)
                lr_.observe(org_, i, n_, m_, world.consequence(i), world)
            else:
                n_, m_ = world.present(3 + i, r_, 1)
                lr_.observe(org_, i, n_, m_, world.cue_codes[i], world)
        return org_, lr_, regs_

    def typed_read(org_, lr_, regs_, w, x, rng_):
        mu_ = lr_.engage(org_, regs_, w)
        with organ_off(org_):
            fin, _ = V10.langevin(ow.init_state(rng_, 8, org_.N), org_, rng_, org_.phys.query_steps, np.repeat(x[None], 8, 0), np.ones((8, 16), bool), mu_extra=mu_)
        return np.angle(fin[:, ow.L])

    org3, lr3, regs3 = stored(False, 1, 32)                          # only pair 0 observed
    rng3 = np.random.default_rng([seed, 37])
    carved = np.flatnonzero(lr3.carved)
    km = [lr3.key_match(org3, world.cue_codes[0][None], np.ones((1, 16), bool), regs3[w]) for w in carved]
    w0 = int(carved[int(np.argmax(km))])
    seen = np.mean([mouth_overlap(t, world.consequence(0)) for t in typed_read(org3, lr3, regs3, w0, world.cue_codes[0], rng3)])
    km1 = [lr3.key_match(org3, world.cue_codes[1][None], np.ones((1, 16), bool), regs3[w]) for w in carved]
    w_unseen, fam_unseen = lr3.address(org3, world.cue_codes[1][None], np.ones((1, 16), bool), regs3)
    th1 = typed_read(org3, lr3, regs3, w_unseen, world.cue_codes[1], rng3)
    unseen_succ = np.mean([mouth_overlap(t, world.consequence(1)) for t in th1])
    unseen_seen_succ = np.mean([mouth_overlap(t, world.consequence(0)) for t in th1])
    ok_c = (seen >= 0.8 and (not fam_unseen) and unseen_succ <= 0.45 and unseen_seen_succ <= 0.45 and max(km1) < lr3.theta_new)
    add_row(
        MODULE,
        ["unseen_edge_no_acquisition", "zero_polarity_averaged_error", "unseen_task_counterpair", "four_task_capacity"],
        ["learners_v08.TwoSystemV08.address (via learners_v09)", "learners_2s.TwoSystemEP.observe"],
        "An address never observed has no advantage: training one pair leaves an unseen pair at chance",
        "MATCH" if ok_c else "MISMATCH",
        "unseen_edge_no_acquisition: for j != address pair.1 the polarity-averaged risk of episode zero pair c w at j is 1/2 (no acquisition at unobserved addresses).",
        f"One pair (x_0 -> o_0, 32 observes) stored: its own read overlaps o_0 at {seen:.3f}. The unseen cue x_1: best key match to any carved register "
        f"{max(km1):.3f} < theta_new = {lr3.theta_new}, router says familiar = {bool(fam_unseen)} (a free register {w_unseen} is assigned); that register's read overlaps o_1 at "
        f"{unseen_succ:.3f} and o_0 at {unseen_seen_succ:.3f} (random-pattern baseline {baseline:.2f}).",
        "thresholds: stored read >= 0.8; unseen overlaps <= 0.45 (baseline 0.22); unseen key match below theta_new",
        "Lean's chance is 1/2 risk of a 2-label readout; the organism's chance is the random-pattern overlap level of a 16-site pattern.",
        "Routing is the organism-side part of 'unobserved address': a similar enough unseen cue would be routed to the stored register (that is the v0.13 similar-cue suite).")

    org4, lr4, regs4 = stored(True, 2, 24)                           # stored as o -> x (storage coordinates exchanged)
    rng4 = np.random.default_rng([seed, 47])
    carved4 = np.flatnonzero(lr4.carved)
    ov_orig_addr, router_fam = [], []
    for i in (0, 1):
        x = world.cue_codes[i]
        km_x = [lr4.key_match(org4, x[None], np.ones((1, 16), bool), regs4[w]) for w in carved4]
        w_x, fam_x = lr4.address(org4, x[None], np.ones((1, 16), bool), regs4)
        th = typed_read(org4, lr4, regs4, w_x, x, rng4)
        ov_orig_addr.append(float(np.mean([mouth_overlap(t, world.consequence(i)) for t in th])))
        router_fam.append((round(max(km_x), 3), bool(fam_x)))
    ok_d = max(ov_orig_addr) <= 0.45
    add_row(
        MODULE,
        ["one_sided_swap_witness_untouched", "one_sided_swap_strictly_worse", "one_sided_swap_changes_learned_state", "one_sided_swaps_agree",
         "simultaneous_slot_port_swap_covariance"],
        ["learners_2s.TwoSystemEP.observe (cue/consequence roles exchanged)", "learners_v08.TwoSystemV08.address"],
        "Storing the pair with exchanged slots leaves the original forward query at chance (storage-only swap)",
        "MATCH" if ok_d else "MISMATCH",
        "portedEpisode zero true (false,true) c w 0 = 0: the swapped write goes to the other cell and the original predecessor stays fresh, so the forward query is strictly worse.",
        f"Pairs stored as o_i (cue on P) -> x_i (consequence on L), 24 observes each; forward query x_i through the organism's own router: (best key match, familiar) = {router_fam} "
        f"(a stored register may still capture a cue by chance, 16 registers x several duplicates sample the tail of the other-cue match distribution); "
        f"the read through the register the router assigns overlaps the forward successor o_i at {np.round(ov_orig_addr, 3).tolist()} (baseline {baseline:.2f}).",
        "threshold: overlap with the forward successor <= 0.45 (baseline 0.22); the routing outcome is reported, not required",
        "Exchanging slots is realised by swapping the roles of cue and consequence at training time.",
        "The full 2x2 (storage x ports) design including the recovery under simultaneous swap is in test_ReciprocalTwoSlotSuccessorRepresentation.")

    # ------------------------------------------------------------------ Row E: zero-mean shuffled write
    org5, lr5 = build(seed, tag=75)
    regs5 = lr5._regs(org5)
    r5 = np.random.default_rng([seed, 57])
    n, m = world.present(0, r5, 1)
    B = lr5.reps
    cb, mb = np.repeat(n, B, 0), np.repeat(m, B, 0)
    w = 0
    mu = lr5.engage(org5, regs5, w)
    free, _ = V10.langevin(ow.init_state(r5, B, org5.N), org5, r5, 856, cb, mb, mu_extra=mu)
    lr5.crm_key(org5, free, regs5[w], w)
    lr5.carved[w] = True
    st0 = org5.rng.bit_generator.state
    u = regs5[w]
    Lx = np.arange(16, 32)
    out_rows = []
    for stage in ("fresh register", "after 12 observes"):
        if stage != "fresh register":
            for _ in range(12):
                nn, mm = world.present(0, r5, 1)
                lr5.observe(org5, 0, nn, mm, world.consequence(0), world)
            w = int(np.argmax([np.linalg.norm(org5.C[np.ix_(regs5[k], Lx)]) for k in range(16)]))      # the register that holds the pair now
            u = regs5[w]
            mu = lr5.engage(org5, regs5, w)
            free, _ = V10.langevin(ow.init_state(r5, B, org5.N), org5, r5, 856, cb, mb, mu_extra=mu)
            st0 = org5.rng.bit_generator.state
        dC = {a: write_delta(lr5, org5, regs5, w, free, cb, mb, codes[a], +1.0, mu, st0) for a in range(4)}
        mean = sum(dC[a] for a in range(4)) / 4.0
        ratios = []
        for q in range(4):
            cols = Lx[QUARTERS == q]
            num = np.linalg.norm(mean[np.ix_(u, cols)])
            den = np.mean([np.linalg.norm(dC[a][np.ix_(u, cols)]) for a in range(4)])
            ratios.append(round(float(num / den), 3) if den > 0 else None)
        away = write_delta(lr5, org5, regs5, w, free, cb, mb, codes[1], -1.0, mu, st0)
        odd = float(np.abs(away + dC[1]).max())
        out_rows.append((stage, ratios, odd))
    ok_e = all(r[1][1] is not None and max(r[1][1:]) <= 0.05 and r[1][0] >= 0.9 and r[2] <= 1e-12 for r in out_rows)
    add_row(
        MODULE,
        ["shuffled_transition_zero_mean_write", "opposite_teacher_label (BoundedLocalAssociationLearning)", "matchedEpisode"],
        ["learners_2s.TwoSystemEP.write", "world1.fourier_codes (Z4 action codes)"],
        "Balanced replacement of the observed outcome writes zero on average",
        "PARTIAL" if ok_e else "MISMATCH",
        "integral over (fair label, training words) of decode(shuffled write) - decode(k) = 0: a balanced random outcome has zero mean signed write.",
        f"Write toward each of the 4 action codes from the same start and the same EP noise, averaged over the 4 codes (uniform replacement), ratio ||mean_a dC_HL|| / mean_a ||dC_HL|| "
        f"per output quarter q = 0..3: {out_rows[0][0]}: {out_rows[0][1]}; {out_rows[1][0]}: {out_rows[1][1]}. Sign oddness: max|write(s=-1) + write(s=+1)| = "
        f"{out_rows[0][2]:.1e} / {out_rows[1][2]:.1e}.",
        "thresholds: quarters 1-3 ratio <= 0.05, quarter 0 ratio >= 0.9, oddness 1e-12 (the response is linear in the drive up to sampling noise shared by common random numbers)",
        "Zero mean holds only on the 12 output sites whose code phase rotates with the action (Z4 Fourier quarters q = 1,2,3); the 4 quarter-0 sites carry the SAME phase "
        "in every action code, so a shuffled label writes the same non-zero amount there. Lean's binary label has no such action-invariant coordinates.",
        "A real property of the W1 code design: shuffled-reward learning cannot be exactly neutral on quarter-0 sites, but those sites carry no action information, "
        "so it is invisible to MOUTH. (Shuffled-reward writes in the organism are also reward-gated, not label-randomised; this tests the identity, not the control arm.)")

    # ------------------------------------------------------------------ Row F: model-specific machinery
    add_row(
        MODULE,
        ["acquisition_trace_counts", "acquisition_resource_ledger", "acquisition_trial_reset_count", "observationSchedule", "sh02_observed_successor_probability",
         "sh02_literal_fresh_readout_probability", "learned_replay", "acquireRecords"],
        [],
        "Finite training-word measure (31/32, 15/16 probability bounds), resource ledger and four-observation schedule",
        "NOT_IMPLEMENTED",
        "With probability >= 15/16 over two training-word draws the acquired bank is initial, physical and improves every fresh query polarity by 1/2048.",
        "The organism has no finite training-word space: its training noise is the Langevin path itself (64 samples, stride 4, 856 steps). No probability-over-words "
        "statement is checkable, and the 3342337-operation ledger belongs to the integer learner.",
        "n/a",
        "Probabilities are over SH-01's finite product measure.",
        "Organism-side counterpart: per-write statistical error of the EP contrast, which the Lean file does not model.")


run_main(MODULE, main)
