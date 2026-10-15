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



MODULE = "RewardCreditControls"
"""Lean: Foundation/Rung0_Substrate/RewardCreditControls.lean (SH-04b controls on fresh task risk): zero_bank_risk,
task_average_chance, shuffled_consequence_chance, wrong_event_chance, passive_fresh_risk / no_write_fresh_risk,
one_step_fresh_risk, treatment_beats_strongest_null, direct_supervision_beats_reward.  Organism: the registered native /
shuffled-reward / frozen roles of the V013d candidate (gate_w1 train(): shuffled = reward drawn independently of the
action at the chance rate 0.25; frozen = no plasticity), trained here on the 6-cue bandit for 16 episodes per cue and
read by the organism's own respond() after one shortened sleep."""

PER_CUE = 16
SEEDS = (101,)


def evaluate(lr, org, world, cues, seed, key=600, reps=24):
    per = []
    for c in cues:
        n, m = world.present(c, np.random.default_rng([seed, key, c]), reps)
        out = lr.respond(org, None, n, m, world, rng=np.random.default_rng([seed, key + 1, c]))
        per.append(float(np.mean(out == world.rule[c])))
    return float(np.mean(per)), per


def run_arm(seed, role):
    world = make_bandit_world(seed)
    org, lr = build(seed, role=role)
    lr.s_replay = 8                                    # shortened dense replay (runtime); the register read path is what is tested
    C0, T0 = org.C.copy(), org.T.copy()
    cues = world.cues("A")
    rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
    pre, _ = evaluate(lr, org, world, cues, seed)
    order = [c for c in cues for _ in range(PER_CUE)]
    rng.shuffle(order)
    wins = 0
    for c in order:
        n, m = world.present(c, rng, 1)
        fn = (lambda a: rr.random() < 0.25) if role == "shuffled" else (lambda a, c=c: world.reward(c, a))
        _, r = lr.episode(org, c, n, m, world, fn)
        wins += int(r)
    changed_C = float(np.abs(org.C - C0).max())
    lr.sleep(org, world)
    post, per = evaluate(lr, org, world, cues, seed)
    return dict(role=role, seed=seed, pre=pre, post=post, per_cue=per, train_success=wins / len(order),
                committed=0 if lr.committed is None else int(lr.committed.sum()), dC_max=changed_C,
                dT_max=float(np.abs(org.T - T0).max()), sleeps=len(lr.sleep_log))


def main():
    res = {}
    for seed in SEEDS:
        for role in ("native", "shuffled", "frozen"):
            res[(seed, role)] = run_arm(seed, role)
            log(role, seed, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in res[(seed, role)].items() if k != "per_cue"})

    nat = [res[(s, "native")]["post"] for s in SEEDS]
    shf = [res[(s, "shuffled")]["post"] for s in SEEDS]
    frz = [res[(s, "frozen")] for s in SEEDS]
    # ---- Row A: passive / frozen arm
    frozen_exact = all(r["dC_max"] == 0.0 and r["dT_max"] == 0.0 and r["post"] == r["pre"] for r in frz)
    add_row(
        MODULE,
        ["passive_fresh_risk", "no_write_fresh_risk", "passive_same_proposal", "no_write_chance"],
        ["learners_w1.RewardSegEP.episode (frozen branch)", "learners_v010_dev.V010.episode (frozen branch)"],
        "Passive arm: the organism acts and is scored but writes nothing; its fresh-query accuracy stays at the untrained level",
        "MATCH" if frozen_exact else "MISMATCH",
        "passive_fresh_risk: bankRisk of the discarded-proposal arm = bankRisk zero = 1/2 (chance), memory = zero exactly.",
        "frozen role, 96 episodes each on seeds " + str(list(SEEDS)) + ": max|dC| = " + str([r["dC_max"] for r in frz]) +
        ", max|dT| = " + str([r["dT_max"] for r in frz]) + "; accuracy before/after training+sleep = " +
        str([(round(r['pre'], 3), round(r['post'], 3)) for r in frz]) + " (identical).",
        "exact (bit-identical C and T; identical accuracy under identical noise)",
        "The organism's frozen arm never computes a discarded proposal; Lean's passive arm computes the same proposal and "
        "throws it away to equalise trace accounting.",
        "Chance for the organism is 1/4 (four actions), for Lean 1/2 (two labels).")

    # ---- Row B: treatment vs strongest nulls
    sd_cue = math.sqrt(0.25 * 0.75 / (6 * len(SEEDS)))
    ok_b = (float(np.mean(nat)) - float(np.mean(shf)) >= 0.3 and float(np.mean(shf)) <= 0.25 + 3 * sd_cue
            and all(r["train_success"] <= 0.25 + 0.1 for r in [res[(s, "shuffled")] for s in SEEDS]))
    add_row(
        MODULE,
        ["treatment_beats_strongest_null", "shuffled_consequence_chance", "shuffled_risk_exact", "reward_improves_task_average",
         "wrong_event_chance (partially)"],
        ["learners_v010_dev.V010.episode", "gate_w1.train (shuffled role)", "learners_v013_dev.V013d"],
        "Native reward learning beats the shuffled-consequence null, which stays at chance",
        "MATCH" if ok_b else "MISMATCH",
        "task-averaged shuffled risk = 1/2 exactly (chance) for any bank; reward-trained risk <= 1/2 - 1/8192; hence treatment "
        "beats the strongest null by >= 1/8192.",
        f"6 cues x {PER_CUE} episodes per arm, accuracy of respond() after one shortened sleep, seeds {list(SEEDS)}: "
        f"NATIVE {np.round(nat, 3).tolist()} (committed registers {[res[(s, 'native')]['committed'] for s in SEEDS]}, "
        f"train success {[round(res[(s, 'native')]['train_success'], 3) for s in SEEDS]}); SHUFFLED {np.round(shf, 3).tolist()} "
        f"(per-cue {[np.round(res[(s, 'shuffled')]['per_cue'], 2).tolist() for s in SEEDS]}, train success "
        f"{[round(res[(s, 'shuffled')]['train_success'], 3) for s in SEEDS]} vs the 0.25 reward rate, committed "
        f"{[res[(s, 'shuffled')]['committed'] for s in SEEDS]}); chance = 0.25. Native - shuffled margin "
        f"{float(np.mean(nat)) - float(np.mean(shf)):.3f}.",
        f"statistical: shuffled mean <= 0.25 + 3 sd with sd = sqrt(0.25*0.75/{6 * len(SEEDS)}) = {sd_cue:.3f} "
        f"(cue-level Bernoulli: a shuffled organism answers each cue with one fixed action); native - shuffled >= 0.3",
        "Lean's null is exact in expectation over the 4 task maps; the organism's shuffled arm is one realisation with ~6 "
        "effective samples (one per cue), so only a coarse chance band is testable. Chance level is 1/4 not 1/2.",
        "The registered gate runs the same roles at full budget (D54: shuffled A 0.15-0.21, native ~1.0); this is a reduced-budget "
        "replication of the direction, not of the margins. A development run of this same script with seeds (101, 102) gave native 0.972 / 0.993, "
        "shuffled 0.347 / 0.486 (mean 0.417, 5 of 12 cue-draws matching the rule vs 3 expected), frozen exactly equal to untrained; the single-seed "
        "version is kept to stay inside the runtime budget.")

    # ---- Row C: untrained chance for every hidden target
    counts, out, truth = untrained_action_histogram(101, n_per_cue=400)
    N = int(counts.sum())
    p_t = counts / N
    sig = math.sqrt(0.25 * 0.75 / N)
    ok_c = bool(np.all(np.abs(p_t - 0.25) <= 4 * sig))
    add_row(
        MODULE,
        ["zero_bank_risk", "task_average_chance", "carrier_reset_chance (ContinualAssociationControls)"],
        ["learners_v010_dev.V010.respond", "organism_w1.decode"],
        "Untrained organism: fresh-query accuracy is chance for EVERY possible hidden target",
        "MATCH" if ok_c else "MISMATCH",
        "bankRisk zero (task a) = 1/2 for every task a: the zero state is at chance for all four task maps.",
        f"Untrained respond() action frequencies over {N} presentations: {np.round(p_t, 4).tolist()}; the probability of "
        f"answering any specific target action is within {float(np.abs(p_t - 0.25).max()):.4f} of 1/4.",
        f"statistical: each frequency within 4 sd = {4 * sig:.4f} of 0.25",
        "Four actions instead of two labels.",
        "Because the untrained L slot is decoupled from the cue, chance holds for every cue and every target simultaneously.")

    # ---- Row D: event ownership / lifetime nulls
    add_row(
        MODULE,
        ["wrong_event_chance", "wrong_risk_exact", "diagonal_wrong_event_ties", "shuffled_inner_exact", "one_step_fresh_risk",
         "swapActions"],
        [],
        "Wrong-owner event association, one-step lifetime expiry, diagonal ties",
        "NOT_IMPLEMENTED",
        "Corrupting only the event-to-local-action association (swapActions) while keeping the genuine return gives chance on "
        "average over task maps; lifetime 1 expires every latch.",
        "The organism has no event-ownership latch to corrupt (reward attaches to the current episode's cue), no lifetime to "
        "shorten, and no action-pair structure to swap.",
        "n/a",
        "Needs the SH-04b two-slot latch.",
        "The organism's analogue of 'wrong owner' is the cue-routing error (a presentation captured by another cue's register), "
        "which is controlled by the identity / group tests of v0.12-v0.13 (see the CUSUM and similar-cue suites), not by this module.")

    # ---- Row E: direct supervision ceiling
    add_row(
        MODULE,
        ["direct_supervision_beats_reward", "reward_acquired_physical_trajectory"],
        ["learners_2s.TwoSystemEP.observe (W0 consequence-clamp write)"],
        "Informative direct supervision is a ceiling above reward-only learning at equal episode budget",
        "NOT_TESTABLE",
        "bankRisk(learned task) + 3/8192 <= rewardRisk: the supervised bank beats the reward bank.",
        "The organism's supervised path (`observe`, W0 write) builds no prototypes (V010 episodes call _proto_update, observe does "
        "not), so respond() cannot read an observe-trained bandit cue and an equal-budget comparison through the same read path "
        "does not exist; a register-only readout would be a different instrument.",
        "n/a",
        "Comparison would need a bandit world with action-code consequences and a read path for observed registers.",
        "The chain suite uses `observe` only for phase A' and reads it through the hop's register settle (test_BoundedSuccessorActuation).")


run_main(MODULE, main)
