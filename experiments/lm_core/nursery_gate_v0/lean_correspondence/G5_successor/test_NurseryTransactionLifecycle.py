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



MODULE = "NurseryTransactionLifecycle"
"""Lean: Foundation/Rung0_Substrate/NurseryTransactionLifecycle.lean: a pure versioned reference machine.  beginConsequence needs an
unowned state; abortConsequence clears ownership and changes NO durable field or the version (begin_abort_roundtrip: exact);
commitConsequence installs the proposed learned state, keeps identity and metadata, clears ownership, advances the version exactly once
(tryCommit_valid_fields); tryCommit is a compare-and-swap that rejects a stale version (tryCommit_stale) or a wrong owner (tryCommit_wrongOwner).
SCOPE (Lean): a pure typed model, not a refinement of any serializer/filesystem/scheduler.
Organism: Organism.checkpoint_bytes/from_checkpoint (+ pickled learner) for durable state; the sleep cold commit (`org.T = T0` on reject) is the
organism's begin/abort/commit; there is no version counter, ticket or owner."""


def deep_diff(a, b, path="", seen=None):
    """First path at which two object graphs differ (numpy-aware, Generator-aware); None if equal."""
    seen = set() if seen is None else seen
    if id(a) in seen and id(b) in seen:
        return None
    if isinstance(a, (np.ndarray, np.generic)) or isinstance(b, (np.ndarray, np.generic)):
        return None if (np.shape(a) == np.shape(b) and np.array_equal(a, b)) else path or "<array>"
    if isinstance(a, np.random.Generator):
        return None if (isinstance(b, np.random.Generator) and a.bit_generator.state == b.bit_generator.state) else path + ".rng"
    if type(a) is not type(b):
        return path + f" (type {type(a).__name__} vs {type(b).__name__})"
    if isinstance(a, dict):
        if set(a.keys()) != set(b.keys()):
            return path + " (keys)"
        seen.add(id(a)); seen.add(id(b))
        for k in a:
            d = deep_diff(a[k], b[k], f"{path}[{k!r}]", seen)
            if d:
                return d
        return None
    if isinstance(a, (list, tuple)):
        if len(a) != len(b):
            return path + " (len)"
        for i, (x, y) in enumerate(zip(a, b)):
            d = deep_diff(x, y, f"{path}[{i}]", seen)
            if d:
                return d
        return None
    if isinstance(a, (set, frozenset)):
        return None if a == b else path + " (set)"
    if hasattr(a, "__dict__"):
        seen.add(id(a)); seen.add(id(b))
        return deep_diff(a.__dict__, b.__dict__, path + ".", seen)
    return None if a == b else path + f" ({a!r} vs {b!r})"


def main():
    seed = 101
    world = make_bandit_world(seed)
    org, lr = build(seed)
    lr.s_replay = 3
    rng = np.random.default_rng([seed, 7])
    for c in world.cues("A")[:2]:
        for _ in range(16):
            n, m = world.present(c, rng, 1)
            lr.episode(org, c, n, m, world, lambda a, c=c: world.reward(c, a))

    # ------------------------------------------------------------------ Row A: begin/abort round trip (durable state byte-exact)
    sha0 = org.checkpoint_sha256()
    org_rt = ow.Organism.from_checkpoint(org.checkpoint_bytes())
    ck_exact = org_rt.checkpoint_sha256() == sha0
    learner_blob0 = pickle.dumps(lr, protocol=5)
    lr_rt = pickle.loads(learner_blob0)
    learner_diff = deep_diff(lr, lr_rt)
    learner_exact = learner_diff is None
    bytes_stable = pickle.dumps(lr_rt, protocol=5) == learner_blob0
    # abort through the sleep boundary: begin (snapshot is taken inside), speculative write, forced reject
    it = iter([0.9, 0.1])
    lr.slow_accuracy = lambda org_, codes_: next(it)
    try:
        lr.sleep(org, world)
    finally:
        del lr.slow_accuracy
    sha_after_abort = org.checkpoint_sha256()
    rejected = lr.sleep_log[-1][0] is False
    # the organism's rng stream is part of the checkpoint: replay-visible, not durable memory; compare memory-only hash too
    mem_hash = lambda o: hashlib.sha256(np.ascontiguousarray(o.C).tobytes() + np.ascontiguousarray(o.T).tobytes() + np.ascontiguousarray(o.mask).tobytes()).hexdigest()
    mem_same = mem_hash(org) == mem_hash(org_rt)
    ok_a = ck_exact and learner_exact and rejected and mem_same
    add_row(
        MODULE,
        ["begin_abort_roundtrip", "abortConsequence_learnedState", "abortConsequence_identity", "abortConsequence_metadata", "abortConsequence_version"],
        ["organism_w1.Organism.checkpoint_bytes", "organism_w1.Organism.from_checkpoint", "organism_w1.Organism.checkpoint_sha256", "learners_v08._sleep_v08"],
        "begin then abort restores the whole durable state exactly",
        "MATCH" if ok_a else "MISMATCH",
        "(s.beginConsequence owner hfree).abortConsequence = s: the entire versioned checkpoint is restored exactly.",
        f"Checkpoint -> restore -> checkpoint: sha256 identical = {ck_exact}; pickled learner (committed, carved, mem_action, CUSUM, archive and prototype tables, and the organism reference it holds) round-trips to an "
        f"object graph that is identical field by field = {learner_exact} (first difference: {learner_diff}); pickle bytes of the re-serialised copy identical = {bytes_stable} "
        f"(not required: pickle output is not canonical); a sleep whose cold commit is forced to reject leaves coupling matrices, organ and mask bit-identical to the pre-sleep memory: logged accepted = "
        f"{not rejected}, memory hash equal = {mem_same}. (The rng stream advances during a sleep, so the full checkpoint hash after the aborted sleep differs by design: "
        f"{sha_after_abort != sha0}.)",
        "exact (sha256 equality; array equality through the memory hash)",
        "Lean's state is (checkpoint, version, owner); the organism's durable state is (C, T, mask, body, physics, rng) plus learner tables; the rng position is not restored by an abort.",
        "The memory (coupling) part of the round trip is exact; the 'version unchanged' half has nothing to compare (see Row C).")

    # ------------------------------------------------------------------ Row B: commit installs the proposed state and nothing else
    commits = []
    for name, vals in (("reject", [0.9, 0.1]), ("accept", [0.1, 0.9]), ("reject", [0.8, 0.3]), ("accept", [0.2, 0.6])):
        T0, C0, mask0, body0 = org.T.copy(), org.C.copy(), org.mask.copy(), repr(org.body) + repr(org.phys)
        n_acc0 = lr.state()["sleep_accepted"]
        it = iter(vals)
        lr.slow_accuracy = lambda org_, codes_, _it=it: next(_it)
        try:
            lr.sleep(org, world)
        finally:
            del lr.slow_accuracy
        commits.append(dict(forced=name, accepted=lr.sleep_log[-1][0], d_counter=lr.state()["sleep_accepted"] - n_acc0,
                            T_installed=bool(not np.array_equal(org.T, T0)), identity_same=bool(np.array_equal(org.C, C0) and np.array_equal(org.mask, mask0)
                                                                                           and (repr(org.body) + repr(org.phys)) == body0)))
    ok_b = all((c["accepted"] == (c["forced"] == "accept")) and (c["d_counter"] == int(c["accepted"])) and c["identity_same"]
               and (c["T_installed"] == c["accepted"]) for c in commits)
    add_row(
        MODULE,
        ["tryCommit_valid_fields", "commitConsequence_learnedState", "commitConsequence_identity", "commitConsequence_metadata", "commitConsequence_version"],
        ["learners_v08._sleep_v08", "learners_2s.TwoSystemEP.state (sleep_accepted counter)"],
        "A commit installs the proposed learned state, leaves identity/metadata alone, and advances the commit count exactly once",
        "PARTIAL" if ok_b else "MISMATCH",
        "tryCommit_valid_fields: identity and metadata preserved, learnedState = nextLearned, ownership cleared, version = version + 1 (once).",
        f"Four forced sleeps (reject, accept, reject, accept): per sleep (forced verdict, logged accepted, change of the learner's own sleep_accepted counter, dense organ replaced, "
        f"C/mask/body/physics untouched) = {[(c['forced'], c['accepted'], c['d_counter'], c['T_installed'], c['identity_same']) for c in commits]}.",
        "exact (counters, array equality)",
        "The only 'version' the organism has is the sleep_accepted counter (the number of accepted sleeps); it is a statistic, not a precondition anyone checks. Ownership clearing has no counterpart.",
        "The identity/metadata-preservation half is a real property: sleeps write only the dense organ T (and the learner's prototype/rule tables), never the register couplings.")

    # ------------------------------------------------------------------ Row C: CAS, stale ticket, single owner: hostile controls
    hits = scan_names(r"version|ticket|expected_?owner|compare_?and|\bcas\b|consequence_?owner")
    fork_org = ow.Organism.from_checkpoint(org.checkpoint_bytes())
    fork_lr = pickle.loads(pickle.dumps(lr, protocol=5))
    T_stale = fork_org.T.copy()
    it = iter([0.1, 0.9])
    lr.slow_accuracy = lambda org_, codes_: next(it)
    try:
        lr.sleep(org, world)                                          # the live organism advances (an accepted commit)
    finally:
        del lr.slow_accuracy
    advanced = not np.array_equal(org.T, T_stale)
    org.T = T_stale.copy()                                            # a stale proposal applied to the advanced state: nothing refuses it
    stale_accepted_silently = bool(np.array_equal(org.T, T_stale))
    nested = {"ran": False, "raised": None}
    cue = world.cues("A")[0]

    def reward_fn(a):
        n2, m2 = world.present(cue, np.random.default_rng([seed, 99]), 1)
        try:
            lr.episode(org, cue, n2, m2, world, lambda act: True)         # a second consequence begins while the first is still open
            nested["ran"] = True
        except Exception as e:                                        # noqa: BLE001
            nested["raised"] = repr(e)
        return True
    n, m = world.present(cue, rng, 1)
    lr.episode(org, cue, n, m, world, reward_fn)
    add_row(
        MODULE,
        ["tryCommit_stale", "tryCommit_wrongOwner", "tryCommit_valid", "beginConsequence", "NurseryTxnTicket", "commitConsequence_owner_cleared"],
        ["organism_w1.VERSION (code version string only)", "learners_v08.TwoSystemV08.owner (instrumentation: register -> carving cue)"],
        "Compare-and-swap commit with version and single-owner discipline",
        "NOT_IMPLEMENTED",
        "A stale expected version, or an owner other than the open consequence's, is rejected (none); begin requires an unowned state.",
        f"Static scan for version|ticket|expected owner|compare-and-swap|consequence owner: {hits} (VERSION is the organism-code string in the checkpoint header, `owner` is a diagnostic dict, neither gates a commit). "
        f"Hostile controls: (i) a stale dense organ taken before an accepted sleep ({'the live organ advanced' if advanced else 'no advance'}) was assigned back over the advanced state and NOTHING "
        f"refused it: {stale_accepted_silently}; (ii) a nested episode started inside the reward callback of an open one completed without error: {nested['ran']} (exception: {nested['raised']}).",
        "exact (booleans from the hostile controls)",
        "Lean's reference machine is the specification a concurrent implementation would have to refine; the organism is a single-threaded Python object with no concurrency control.",
        "Nothing breaks today because episodes and sleeps are strictly sequential, but the CAS/stale/owner guarantees are NOT provided by the code; they matter only when the learner and the "
        "organism checkpoint are driven concurrently (e.g. async sleep, multi-process serving).")


run_main(MODULE, main)
