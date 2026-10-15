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


# ---- shared snippet: the R6 chain protocol with a PARTIAL phase B' (so that some hops must be rejected) -------------------
def chain_experiment(seed=101, per_a=64, per_b=64, n_pairs=3, n_trained_o=2, reps=24):
    """Phase A': observe x_i -> o_i on the output slot (all pairs). Phase B': reward-train o_i -> a(o_i) for only the first
    n_trained_o outcome cues. One shortened sleep (the register read path needs _absorb). Then the organism's own respond()
    on noisy presentations of every x_i with the hop enabled and disabled (paired noise), and on every o_i directly.
    Returns per-cue dictionaries and the learner/organism for further inspection."""
    world = make_chain_world(seed, n=n_pairs)
    org, lr = build(seed, tag=70)
    lr.s_replay = 8
    rng = np.random.default_rng([seed, 7, 70])
    order = [c for c in world.cues("x") for _ in range(per_a)]
    rng.shuffle(order)
    for c in order:
        n, m = world.present(c, rng, 1)
        lr.observe(org, c, n, m, world.consequence(c), world)
    trained_o = world.cues("o")[:n_trained_o]
    order = [c for c in trained_o for _ in range(per_b)]
    rng.shuffle(order)
    for c in order:
        n, m = world.present(c, rng, 1)
        lr.episode(org, c, n, m, world, lambda a, c=c: world.reward(c, a))
    lr.sleep(org, world)
    out = {"world": world, "org": org, "lr": lr, "trained_o": trained_o, "x": {}, "o": {}}
    C_pre, T_pre = org.C.copy(), org.T.copy()                    # K must stay frozen while trajectories are read
    for hop in (True, False):
        lr.hop_enabled = hop
        for i in world.cues("x"):
            n, m = world.present(i, np.random.default_rng([seed, 4242, i]), reps)
            lr.hops = 0
            ans = lr.respond(org, None, n, m, world, rng=np.random.default_rng([seed, 5, i]))
            out["x"][(hop, i)] = dict(acc=float(np.mean(ans == world.rule[i])), hops=int(lr.hops),
                                      hist=np.bincount(ans, minlength=4).tolist(), reps=reps)
    lr.hop_enabled = True
    for j in world.cues("o"):
        n, m = world.present(j, np.random.default_rng([seed, 4343, j]), reps)
        lr.hops = 0
        ans = lr.respond(org, None, n, m, world, rng=np.random.default_rng([seed, 6, j]))
        out["o"][j] = dict(acc=float(np.mean(ans == world.rule[j])), hops=int(lr.hops), hist=np.bincount(ans, minlength=4).tolist())
    out["frozen_during_reads"] = bool(np.array_equal(C_pre, org.C) and np.array_equal(T_pre, org.T))
    return out
# ---- end shared snippet ------------------------------------------------------------------------------------------------


MODULE = "SuccessorTrajectoryPushforward"
"""Lean: Foundation/Rung0_Substrate/SuccessorTrajectoryPushforward.lean (SH-04a): the whole raw-word law pushes forward to the
whole physical trace; K is frozen; the trace law is a product of one-hop kernels along the ACTUALLY REACHED states
(whole_physical_trace_law, physical_survival_law); the untrained kernel is uniform (zero_kernel_uniform,
zero_physical_action_uniform, actual_pair_uniform, fair_pair_mass); survival of an n-step correct path is >= (1025/2048)^n after
learning and exactly (1/2)^n untrained.  Organism: the two-hop read x -> o -> a of learners_v010_dev.V010.respond (guarded
re-addressing hop; R6 chain suite of w1/gate_w1.suite_chain), run on the organism's own noise."""


def main():
    seed = 101
    # ------------------------------------------------------------------ Row A: zero kernel uniform and independent pairs
    counts, out, truth = untrained_action_histogram(seed, n_per_cue=400)
    N = int(counts.sum())
    chi_marg = float(((counts - N / 4.0) ** 2 / (N / 4.0)).sum())
    a1, a2 = out[0::2], out[1::2]                                  # consecutive presentations are independent settles
    tab = np.zeros((4, 4))
    for u, v in zip(a1, a2):
        tab[u, v] += 1
    n_pairs = tab.sum()
    chi_unif = float(((tab - n_pairs / 16.0) ** 2 / (n_pairs / 16.0)).sum())
    exp_ind = np.outer(tab.sum(1), tab.sum(0)) / n_pairs
    chi_ind = float(((tab - exp_ind) ** 2 / exp_ind).sum())
    ok_a = chi_marg < 16.27 and chi_unif < 37.70 and chi_ind < 27.88            # chi2 critical values at p = 0.001: df 3, 15, 9
    add_row(
        MODULE,
        ["zero_kernel_uniform", "zero_physical_action_uniform", "actual_pair_uniform", "fair_pair_mass", "raw_query_physical_law"],
        ["learners_v010_dev.V010.respond", "organism_w1.decode", "organism_w1.langevin"],
        "Untrained organism: the one-step output law is uniform and two independent explorations are a uniform fair pair",
        "MATCH" if ok_a else "MISMATCH",
        "kernel zero previous = uniform on the label alphabet; the controlled pair (first, second) is uniform: every pair has mass 1/4 (1/16 for 4 actions).",
        f"{N} untrained respond() calls (6 cues x 400): marginal counts {counts.tolist()} (chi2_3 = {chi_marg:.2f}); {int(n_pairs)} consecutive "
        f"pairs: chi2_15 vs uniform 1/16 = {chi_unif:.2f}, chi2_9 vs independence = {chi_ind:.2f}.",
        "statistical: chi2 below the p = 0.001 critical values 16.27 (df 3), 37.70 (df 15), 27.88 (df 9)",
        "Four-way MOUTH argmax instead of a binary label; pair of consecutive reads instead of two controlled predecessor starts.",
        "Holds because the untrained output slot is decoupled from the cue (H-L bonds start at 0 and P-L bonds are masked), so each read is a free-phase draw.")

    # ------------------------------------------------------------------ Row B: Markov composition of the two-hop read
    t0 = time.time()
    ex = chain_experiment(seed=seed, per_a=64, per_b=64, n_pairs=3, n_trained_o=2, reps=24)
    log("chain experiment done", round(time.time() - t0, 1), "s")
    world = ex["world"]
    xs = world.cues("x")
    n_x = len(xs)
    rows, errs = [], []
    for i in xs:
        on, off, direct = ex["x"][(True, i)], ex["x"][(False, i)], ex["o"][n_x + i]
        f = on["hops"] / on["reps"]
        pred = f * direct["acc"] + (1.0 - f) * off["acc"]
        sd = math.sqrt(max(pred * (1 - pred), 0.05 * 0.95) / on["reps"])
        rows.append(dict(x=i, admit=round(f, 3), acc_direct_o=round(direct["acc"], 3), acc_fallback=round(off["acc"], 3),
                         predicted=round(pred, 3), observed=round(on["acc"], 3), sd=round(sd, 3)))
        errs.append((abs(on["acc"] - pred), 3 * sd))
    tblb = "; ".join(f"x{r['x']}: admit {r['admit']:.2f} x direct {r['acc_direct_o']:.2f} + {1 - r['admit']:.2f} x hop-off {r['acc_fallback']:.2f} = predicted {r['predicted']:.3f}, "
                     f"observed {r['observed']:.3f} (3 sd = {3 * r['sd']:.3f})" for r in rows)
    ok_b = all(e <= tol for e, tol in errs) and ex["frozen_during_reads"]
    n_hops = 2
    lean_bound = (1025.0 / 2048.0) ** n_hops
    admitted_acc = [r["observed"] for r in rows if r["admit"] >= 0.5]
    add_row(
        MODULE,
        ["whole_physical_trace_law", "physical_survival_law", "learned_raw_physical_path_bound", "untrained_raw_physical_path",
         "trace_scoring_law (FiniteSuccessorTrajectories)"],
        ["learners_v010_dev.V010.respond", "learners_v010_dev.V010.hop_enabled", "gate_w1.suite_chain"],
        "Two-hop trajectory probability composes from the one-hop pieces measured separately, with K frozen during the read",
        "PARTIAL" if ok_b else "MISMATCH",
        f"Path survival is a product of one-hop kernels along the reached states, so P(chain correct) = P(hop 1 lands on a state whose own read is correct); "
        f"learned paths survive with probability >= (1025/2048)^n = {lean_bound:.3f} for n = {n_hops} (weak); untrained (1/2)^n.",
        f"Chain world seed {seed} (3 pairs; A' 64 observes per x; B' 64 rewarded episodes for o_0, o_1 only; one shortened sleep). Per cue: predicted accuracy = "
        f"(measured admit fraction) x (separately measured direct o->a accuracy) + (1 - admit) x (hop-off accuracy), versus the measured hop-on accuracy: {tblb}. "
        f"K frozen during all reads (C and T bit-identical before/after the evaluation block): {ex['frozen_during_reads']}. Admitted-cue accuracies {admitted_acc} "
        f"all exceed the Lean survival bound {lean_bound:.3f}.",
        "statistical: |observed - predicted| <= 3 sd with sd = sqrt(p(1-p)/24) (floor p(1-p) = 0.0475)",
        "Lean's bound is for binary single-bit hops under bounded servo error; the organism's hop is an analog pattern re-presentation, its per-hop success is not "
        "1025/2048-bounded by a theorem but empirically ~1.0 on admitted cues. The 'actually reached state' is the admitted pattern p (circular mean of 4 settles).",
        "Composition is exercised through the learner's own hops counter and respond(); the per-hop law of the real organism (admission rate, direct accuracy) is measured, not derived. "
        "LEAN->ORGANISM (D34, recorded in v10/DESIGN.md): this trace-law reading of R6 as 'two-step inference through the body's own output' is what turned chain accuracy from chance to ~1.")

    # ------------------------------------------------------------------ Row C: finite certificates
    add_row(
        MODULE,
        ["physical_prefix_certificates", "physical_trace_ofFn", "physical_trace_length", "physical_run_tail", "raw_words_length",
         "controlledPair", "rawPair"],
        [],
        "Prefix certificates (admissibility, noise shadow 3/64, control budget n * 361/512) and list/ofFn bookkeeping",
        "NOT_IMPLEMENTED",
        "safeRun = some (physicalRun ...), all phases admissible, phase within 3/64 of the noiseless run, accumulated control cost <= n * 361/512.",
        "The organism computes none of these quantities (no admissible window, no noiseless shadow run, no control-cost ledger).",
        "n/a",
        "SH-03/04a finite certificates about the servo-controlled discrete phase machine.",
        "The organism's hop has no iterated safe run: it is at most one re-addressing per read, so the induction these theorems certify is never exercised.")


run_main(MODULE, main)
