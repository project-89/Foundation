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



MODULE = "ContinualAssociationControls"
"""Lean: Foundation/Rung0_Substrate/ContinualAssociationControls.lean (SH-05): mismatch-opened bounded revision.
grant/fullPermission/mismatch_opens/matched_success_no_permission/other_port_no_permission/absent_prediction_no_permission,
permitted_eight_refines/permission_consumed (an opened grant is exactly 8 write ticks), reboot_memory/reboot_phases/
reboot_control/wire_round_trip (checkpoint restores memory, resets transients), carrier_reset_chance, no_write_entire_lineage.
Organism: learners_w1.RewardSegEP GATE ('ContinualAssociationControls mismatch_opens'), learners_v010_dev V010k..V010z4
(mismatch/CUSUM-gated revision, SUPERSEDE_BUDGET = 8), organism_w1.Organism.checkpoint_bytes / from_checkpoint."""

import learners_v011_dev as V11


def commit_and_age(cls, seed=101, extra_successes=6):
    world = make_bandit_world(seed)
    org, lr = build(seed, cls=cls)
    rng = np.random.default_rng([seed, 7])
    c = world.cues("A")[0]
    w, n_ep = train_cue_to_commit(lr, org, world, c, rng)
    assert lr.committed[w], "register did not commit"
    for _ in range(extra_successes):
        n, m = world.present(c, rng, 1)
        lr.episode(org, c, n, m, world, lambda a: world.reward(c, a))
    return world, org, lr, c, w, rng, n_ep


def failures_to_reopen(cls, seed=101, max_fail=8):
    """Rule change: every answer fails (reward False). Count consecutive failures of the remembered action until reopen."""
    world, org, lr, c, w, rng, n_ep = commit_and_age(cls, seed)
    t = lr.mem_action[w]
    trace = []
    for k in range(1, max_fail + 1):
        C0 = org.C.copy()
        n, m = world.present(c, rng, 1)
        a, r = lr.episode(org, c, n, m, world, lambda act: False)
        trace.append(dict(k=k, answered=int(a), remembered=int(t), committed=bool(lr.committed[w]),
                          dC=float(np.abs(org.C - C0).max()), cus=float(lr.cus.get(w, 0.0))))
        if not lr.committed[w]:
            return k, trace, lr, w
    return None, trace, lr, w


def stable_world_false_reopen(cls, seed=101, eps_spur=0.1, n_max=250, stop_at_first=False):
    """A stable rule whose reward occasionally fails for no reason (probability eps_spur per trial). Counts the organism's own
    evidence-gate reopens (learner counter `cusum_reopens`, incremented only when the CUSUM statistic crosses log(1/alpha)) and
    separately the benign merge-at-commit retirements (`merged`). Returns (first reopen trial or None, reopens, merges, spurious)."""
    world, org, lr, c, w, rng, n_ep = commit_and_age(cls, seed)
    base_reopen, base_merge = getattr(lr, "cusum_reopens", 0), getattr(lr, "merged", 0)
    pr, ur = np.random.default_rng([seed, 61]), np.random.default_rng([seed, 62])
    spurious, first = 0, None
    for i in range(1, n_max + 1):
        n, m = world.present(c, pr, 1)
        spur = bool(ur.random() < eps_spur)
        a, r = lr.episode(org, c, n, m, world, lambda act, s=spur: (act == world.rule[c]) and not s)
        spurious += int(spur)
        if first is None and getattr(lr, "cusum_reopens", 0) > base_reopen:
            first = i
            if stop_at_first:
                break
    return first, getattr(lr, "cusum_reopens", 0) - base_reopen, getattr(lr, "merged", 0) - base_merge, spurious


def main():
    seed = 101
    # ------------------------------------------------------------------ Row A: matched success opens nothing
    world, org, lr, c, w, rng, n_ep = commit_and_age(V13.V013d, seed)
    t = int(lr.mem_action[w])
    C0, T0 = org.C.copy(), org.T.copy()
    cus_before = dict(lr.cus)
    n, m = world.present(c, rng, 1)
    a, r = lr.episode(org, c, n, m, world, lambda act: world.reward(c, act))
    d_succ = float(np.abs(org.C - C0).max())
    ok_a = (d_succ == 0.0 and bool(lr.committed[w]) and r and a == t and lr.cus.get(w, 0.0) == 0.0 and np.array_equal(org.T, T0))
    add_row(
        MODULE,
        ["matched_success_no_permission", "empty_tick", "empty_series", "no_write_entire_lineage"],
        ["learners_w1.RewardSegEP.episode (committed branch)", "learners_v010_dev.V010.episode"],
        "A matched success (own answer = outcome) on a committed memory opens no write",
        "MATCH" if ok_a else "MISMATCH",
        "grant (cue i e) (some y) y = emptyControl: when the memory's own prediction equals the observed outcome, no permission "
        "opens and the series of writes is the identity (empty_series).",
        f"Committed register {w} (remembered action {t}, committed after {n_ep} episodes + 6 aged successes): one more success "
        f"(answer {a}, reward {r}): max|dC| = {d_succ} (exactly 0), max|dT| = {float(np.abs(org.T - T0).max())}, still committed = "
        f"{bool(lr.committed[w])}, CUSUM statistic = {lr.cus.get(w, 0.0)}.",
        "exact (bit-identical C and T)",
        "Lean's prediction is the memory's cue-0 answer under a noisy-oscillator sense; the organism's is the settled MOUTH "
        "decode of a Langevin read (stochastic). Equality here is the answered action == remembered action on this draw.",
        "The organism's 'success closes a committed register's write gate' is literally this theorem's no-permission branch.")

    # ------------------------------------------------------------------ Row B1: the canon one-mismatch gate (registered ablation, alpha = 1)
    k1, tr1, lr1, w1 = failures_to_reopen(AB.V013OneMismatch, seed)
    def tr_txt(tr):
        return "; ".join(f"failure {t['k']}: answered {t['answered']} (remembered {t['remembered']}), committed {t['committed']}, max|dC| {t['dC']:.4f}, CUSUM {t['cus']:.3f}" for t in tr)
    ok_b1 = (k1 == 1 and tr1[0]["answered"] == tr1[0]["remembered"] and tr1[0]["dC"] > 0)
    add_row(
        MODULE,
        ["mismatch_opens", "fullPermission"],
        ["learners_v013_dev.V013d with ALPHA = 1 (ablations_v013.V013OneMismatch)", "learners_v010_dev.V010s._reopen_decision"],
        "mismatch_opens: ONE mismatch of the memory's own answer opens the revision (organism with the evidence gate removed, alpha = 1)",
        "MATCH" if ok_b1 else "MISMATCH",
        "grant (cue 0 e) (some old) (!old) = fullPermission (!old): a single mismatch at the revisable port opens the permission "
        "(k = 1 failure).",
        f"V013OneMismatch, rule changed so the remembered action {tr1[0]['remembered']} fails: failures needed to reopen k = {k1}; "
        f"{tr_txt(tr1)}.",
        "exact (integer k)",
        "SH05's grant also requires the sensed port to be cell 0; the organism routes by key match >= theta_new (see Row C).",
        "This is the arm the registered v0.13 gate carries as 'v013-one-mismatch'. Its reopen also writes (output depression: "
        f"dC = {tr1[0]['dC']:.4f}).")

    # ------------------------------------------------------------------ Row B2: the candidate's evidence gate (replaces mismatch_opens)
    k2, tr2, lr2, w2 = failures_to_reopen(V13.V013d, seed)
    iv = float(lr2.iv[w2])
    alpha, kmin = V13.V013d.ALPHA, V13.V013d.K_MIN
    h = math.log(1.0 / alpha)
    inc = math.log(1.0 / (alpha ** (1.0 / kmin)))                       # increment at the K_MIN-floored failure-rate estimate
    lam = math.exp(-1.0 / (V11.c_tau(alpha) * iv))                      # one-tick leak from the Lean liveness rule 1-lambda < inc/h
    k_noleak = int(math.ceil(h / inc - 1e-12))
    S, k_leaky = 0.0, 0
    while S < h and k_leaky < 50:
        S = lam * S + inc
        k_leaky += 1
    ok_b2 = (k2 == k_leaky and k2 > 1)
    add_row(
        MODULE,
        ["mismatch_opens", "one_mismatch_window (EvidenceGatedRevision)", "opens_iff_run (EvidenceGatedRevision)",
         "leaky_run (EvidenceGatedScaling)"],
        ["learners_v010_dev.V010s._reopen_decision", "learners_v011_dev.V011a (_decay_cus, _floor_eps)",
         "learners_v011_dev.V011c._run_eps", "learners_v013_dev.V013d"],
        "The candidate replaces the canon one-mismatch gate by an evidence gate: how many consecutive failures reopen a mature memory?",
        "PARTIAL" if ok_b2 else "MISMATCH",
        f"No-leak run law (opens_iff_run): k = ceil(log(1/alpha) / log(1/eps_floor)) = {k_noleak} (alpha = {alpha}, eps floored at "
        f"alpha^(1/K_MIN) = {alpha ** (1.0 / kmin):.3f}); leaky run law (leaky_run, lambda = exp(-1/tau), tau = C_TAU * iv): "
        f"smallest r with sum_(i<r) inc*lambda^i >= log(1/alpha) is {k_leaky} (lambda = {lam:.3f}, iv = {iv:.2f}, "
        f"C_TAU = {V11.c_tau(alpha):.2f}, inc = {inc:.3f}).",
        f"Candidate V013d, same rule change: failures needed to reopen k = {k2}; {tr_txt(tr2)}.",
        "exact (integer k); the leaky prediction uses only class constants and the measured presentation interval iv",
        "Lean's no-leak law assumes a constant increment and no memory loss; the organism's evidence leaks between presentations "
        "(Lean liveness condition) and its failure-rate estimate is refreshed when the decayed statistic falls below one "
        "failure's worth (V011c), so the increment is not constant (2.30, then 2.08 here).",
        "LEAN EXPLAINS THE ORGANISM AFTER THE FACT (provenance corrected by the independent audit; recorded, not re-run here): the CUSUM gate "
        "(the V010s/V010z4/V011 line) was derived empirically in the v10 dev loop (v10/DESIGN.md D36-D39) and was not motivated by the Lean; "
        "EvidenceGatedRevision.one_mismatch_window explains formally, post hoc, why the SH05 k = 1 gate churns (false-open probability eps per trial > alpha) "
        "and validates the CUSUM gate. V010z4 (D50b/c) also fixed two departures of the code from the proven gate (eps re-estimated inside a failure run; an other-action reward reset the statistic), which repaired untuned seed 110's R5 (new rule 0.0 -> 0.958, D51). v10/DESIGN.md D53 ablation (alpha = 1 vs candidate, dev 101-108): G2 0.814 -> 0.879 (+0.064 paired), reopens per stable G2 run 6-20 -> 0, "
        "A kept after B 0.777 -> 0.944, seeds with A kept < 0.80: 4/8 -> 0/8. The observed k = 3 matches the LEAKY law, not "
        "the no-leak opens_iff_run (k = 2): a hypothesis gap in the Lean statement the organism's design follows.")

    # ------------------------------------------------------------------ Row B3: false-alarm control in a stable world (paired)
    f1, r1, mg1, sp1 = stable_world_false_reopen(AB.V013OneMismatch, seed, stop_at_first=True)
    f2, r2, mg2, sp2 = stable_world_false_reopen(V13.V013d, seed)
    eps_spur = 0.1
    pred_cand = (eps_spur ** k2)                                          # per-window false-open probability eps^k (gate_window_le_alpha)
    ok_b3 = (f1 is not None) and (f2 is None or f2 > f1) and (r2 <= 1)
    add_row(
        MODULE,
        ["mismatch_opens", "gate_window_le_alpha (EvidenceGatedRevision)", "population_gate_le_alpha (EvidenceGatedScaling)"],
        ["learners_v010_dev.V010s._reopen_decision (cusum_reopens counter)", "learners_v013_dev.V013d", "ablations_v013.V013OneMismatch"],
        "Stable rule with 10% spurious failures: does the committed memory survive (false-alarm control, paired arms)?",
        "MATCH" if ok_b3 else "MISMATCH",
        f"One-mismatch gate reopens at the first spurious failure of the remembered action (probability eps = {eps_spur} per trial); the "
        f"evidence gate needs k = {k2} consecutive failures: false-open probability per window eps^k = {pred_cand:.0e} <= alpha = {alpha}, i.e. "
        f"{250 * pred_cand:.2f} expected false reopens in 250 trials.",
        f"Same cue, same presentations, same spurious-failure draws (n_max = 250 trials): alpha = 1 arm made its first evidence-gate reopen at trial {f1} "
        f"({sp1} spurious failures so far); candidate: first evidence-gate reopen at trial {f2}, {r2} evidence-gate reopens in 250 trials "
        f"({sp2} spurious failures), plus {mg2} benign merge-at-commit retirement(s) of a duplicate register (a committed register can also disappear "
        f"this way without any failure).",
        "deterministic dominance: both arms are identical until the first spurious failure, and the evidence gate cannot open earlier than the one-mismatch gate; "
        "candidate reopens <= 1 in 250 trials (Lean per-window bound: 0.25 expected)",
        "Spurious failures here are iid; the organism's real misroute failures are correlated with the stimulus mix (v10/DESIGN.md P2-2), "
        "which is where the minimum run length k >= 2 was added (V011a).",
        "This reproduces in miniature the protection that the registered v0.10 evidence-gate ablation measured. NOTE for any 'memory still committed' "
        "test: V010z's merge-at-commit can free a committed duplicate register in a stable world, so the committed flag is not a reopen detector; "
        "the learner's own cusum_reopens counter is.")

    # ------------------------------------------------------------------ Row C: other port / absent prediction -> no permission
    world, org, lr, c, w, rng, n_ep = commit_and_age(V13.V013d, seed)
    t = int(lr.mem_action[w])
    n, m = world.present(c, rng, 1)
    cus0, eps0 = dict(lr.cus), dict(getattr(lr, "eps_run", {}))
    codes = world.action_codes
    lr._last_match = 0.99
    d_recall = lr._reopen_decision(org, w, (t + 1) % 4, n, m, True, codes)      # a different action failed: recall error
    lr._last_match = 0.0
    d_unrouted = lr._reopen_decision(org, w, t, n, m, True, codes)               # remembered action failed but the cue was not routed here
    untouched = (lr.cus == cus0)
    lr._last_match = 0.99
    d_evidence = lr._reopen_decision(org, w, t, n, m, True, codes)               # routed failure of the remembered action: evidence
    ok_c = d_recall == "protect" and d_unrouted == "protect" and untouched and d_evidence == "protect" and lr.cus.get(w, 0.0) > 0
    add_row(
        MODULE,
        ["other_port_no_permission", "absent_prediction_no_permission", "ambiguous_port_no_permission", "grant"],
        ["learners_v010_dev.V010s._reopen_decision", "learners_v010_dev.V010s._evidence_match_floor"],
        "No permission without the revisable port and the memory's own answer being the one that failed",
        "MATCH" if ok_c else "MISMATCH",
        "grant opens only if the sensed port is cell 0 AND a prediction exists AND p != outcome; any other combination returns emptyControl.",
        f"_reopen_decision on a committed register: failure of a DIFFERENT action (recall error) -> '{d_recall}', failure of the remembered action on a "
        f"presentation not routed to it (match 0.0 < floor) -> '{d_unrouted}', CUSUM table unchanged by both: {untouched}; a routed failure of the "
        f"remembered action -> '{d_evidence}' with statistic {lr.cus.get(w, 0.0):.3f} > 0 (accumulating, not yet at log(1/alpha) = {h:.3f}).",
        "exact (string verdicts, dict equality)",
        "The organism has no 'sensed port = cell 0' notion: routing is key-match >= theta_new (0.5) among 16 registers, and absence of a prediction is replaced by the recall-error test.",
        "Sub-claim of SH05 that the organism realises almost verbatim (V010k docstring: 'canon SH05: a correct own-prediction opens no write; only a mismatch of the memory's own answer revises').")

    # ------------------------------------------------------------------ Row D: bounded grant of 8 writes
    world, org, lr, c, w, rng, n_ep = commit_and_age(V13.V013d, seed)
    n, m = world.present(c, rng, 1)
    new_a = (int(world.rule[c]) + 1) % 4
    counts = {}
    orig_write = L2S.TwoSystemEP.write
    for name, verify_after in (("never verified", 10 ** 9), ("verified after 3 settles", 3)):
        state = {"calls": 0, "writes": 0}

        def fake_says(org_, cue_b, mask_b, regs_, w_, codes_, _s=state, _v=verify_after, _t=new_a):
            _s["calls"] += 1
            return _t if _s["calls"] > _v else (_t + 1) % 4

        def counting_write(self, *a_, _s=state, **k_):
            _s["writes"] += 1
            return orig_write(self, *a_, **k_)
        lr._register_says = fake_says
        L2S.TwoSystemEP.write = counting_write
        try:
            lr._surprise_grant(org, w, new_a, n, m, world, world.rule[c])
        finally:
            L2S.TwoSystemEP.write = orig_write
            del lr._register_says
        counts[name] = (state["writes"], state["calls"])
    budget, rewrite_budget = lr.SUPERSEDE_BUDGET, lr.REWRITE_BUDGET
    ok_d = counts["never verified"][0] == 8 == budget and counts["verified after 3 settles"][0] == 3
    add_row(
        MODULE,
        ["permitted_eight_refines", "permission_consumed", "ready_series_memory", "fullPermission"],
        ["learners_v010_dev.V010t._surprise_grant", "learners_v010_dev.V010b.SUPERSEDE_BUDGET", "learners_v010_dev.V010v.REWRITE_BUDGET"],
        "A revision grant is a bounded series of exactly 8 writes after which the permission is consumed",
        "PARTIAL" if ok_d else "MISMATCH",
        "writeSeries 8 k (fullPermission y) w = run 8 k (revisionJobs 8 y) w; afterwards permitted = false, remaining = 0 "
        "(always exactly 8 write ticks).",
        f"Grant with the register's verification forced to never succeed: {counts['never verified'][0]} EP writes "
        f"(SUPERSEDE_BUDGET = {budget}, REWRITE_BUDGET = {rewrite_budget}); verification forced to succeed after 3 settles: "
        f"{counts['verified after 3 settles'][0]} writes (early exit); the grant is consumed (the loop ends) in both cases.",
        "exact (integer write counts)",
        "Lean's series always runs all 8 ticks (the ticks are the physical resource); the organism stops as soon as its own settle "
        "decodes the new action ('write until verified'), so 8 is a cap, not a count.",
        "LEAN->ORGANISM: the constant 8 and the 'bounded permission' form come from SH05 (v10/DESIGN.md D35b cites 'SH05 bounded writes'); "
        "the verified early exit is the organism's addition and has no Lean counterpart.")

    # ------------------------------------------------------------------ Row E: checkpoint / reboot
    world, org, lr, c, w, rng, n_ep = commit_and_age(V13.V013d, seed)
    raw = org.checkpoint_bytes()
    org2 = ow.Organism.from_checkpoint(raw)
    lr2 = pickle.loads(pickle.dumps(lr, protocol=5))
    state_keys = sorted(json.loads(raw).keys())
    mem_exact = bool(np.array_equal(org.C, org2.C) and np.array_equal(org.T, org2.T) and np.array_equal(org.mask, org2.mask)
                     and org.checkpoint_sha256() == org2.checkpoint_sha256())
    n, m = world.present(c, np.random.default_rng([seed, 71]), 12)
    o1 = lr.respond(org, None, n, m, world, rng=np.random.default_rng([seed, 72]))
    o2 = lr2.respond(org2, None, n, m, world, rng=np.random.default_rng([seed, 72]))
    query_same = bool(np.array_equal(o1, o2))
    pa, pb = np.random.default_rng([seed, 73]), np.random.default_rng([seed, 73])
    same_traj = True
    for _ in range(4):
        n1, m1 = world.present(c, pa, 1)
        n2, m2 = world.present(c, pb, 1)
        a1, r1 = lr.episode(org, c, n1, m1, world, lambda act: world.reward(c, act))
        a2, r2 = lr2.episode(org2, c, n2, m2, world, lambda act: world.reward(c, act))
        same_traj &= (a1 == a2 and r1 == r2)
    same_traj &= bool(np.array_equal(org.C, org2.C))
    control_kept = bool(lr2.committed[w] and lr2.mem_action == lr.mem_action and lr2.cus.keys() == lr.cus.keys())
    ok_e = mem_exact and query_same and same_traj
    add_row(
        MODULE,
        ["reboot_memory", "reboot_phases", "reboot_control", "reboot_query", "wire_round_trip", "wire_current_memory"],
        ["organism_w1.Organism.checkpoint_bytes", "organism_w1.Organism.from_checkpoint", "pickle of V013d (R3 restart protocol)"],
        "Checkpoint -> restore keeps the memory and the query, resets phases; control state?",
        "PARTIAL" if ok_e else "MISMATCH",
        "reboot s has the same memory, queryRisk after reboot = before, all phases = 0 and control = emptyControl.",
        f"Organism checkpoint keys {state_keys} (coupling matrices, triadic organ, mask, rng state, body/physics; NO oscillator "
        f"phases): C, T, mask bit-identical and sha256 equal = {mem_exact}; respond() on 12 presentations with the same noise before/after restore identical = {query_same}; "
        f"4 further learning episodes from the restored organism+learner pair reproduce the original's answers, rewards and coupling matrix exactly = {same_traj}; "
        f"learner control tables (committed, mem_action, CUSUM keys) preserved by the pickle = {control_kept}.",
        "exact (array_equal / sha256 / identical action sequence)",
        "Lean's reboot resets control (emptyControl); the organism's restart protocol deliberately persists learner state (R3: "
        "the learner tables are part of the memory; v10/DESIGN.md P2-4). Phases are never stored, so 'phases reset' is vacuous.",
        "Memory and query halves match; the control-reset half is a design difference, not a failure.")

    # ------------------------------------------------------------------ Row F: model-specific censuses
    add_row(
        MODULE,
        ["lookup_strictly_beats_final_sampled", "concrete_protocol_field_ranges", "protocol_used_bits", "reference_storage_census",
         "entire_training_census", "actual_saturation_witness", "saturation_has_positive_mass", "committed_travel_bound",
         "collision_cannot_both_learn", "tape_steps_exact"],
        [],
        "SH05 finite census, lookup-table baseline, saturation guard, and sampled-risk floors",
        "NOT_IMPLEMENTED",
        "Fixed-width control record (107 used bits of 128), 36765696 trace steps for 3+8 training words, integer saturation guard at |K| = 65536, "
        "sampled-risk floor 1/4 for bounded K, lookup (planted) loss 0.",
        "None of these objects exists in the organism: float64 complex couplings clipped at entry_cap = 6.0 by project(), no integer "
        "saturation guard, no fixed-width control record, no lookup baseline arm.",
        "n/a",
        "SH05 is the integer-state substrate-hybrid learner.",
        "Closest organism-side counterpart of 'collision_cannot_both_learn': two similar stimuli routed to one register cannot both be "
        "learned (v0.13 'similar' suite, rho = 0.8); that is a behavioural suite, not a theorem check, and is owned by the organism work list.")


run_main(MODULE, main)
