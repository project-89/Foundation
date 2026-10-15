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



MODULE = "PhysicalNurseryGrowthRefinement"
"""Lean: Foundation/Rung0_Substrate/PhysicalNurseryGrowthRefinement.lean: a composition layer over the Physical Nursery modules.
Heterogeneous single step (physicalNurseryCertificateGate, heterogeneousSingleStep: accepted => committed, protected rank +1,
capital legal, target error strictly down; rejected => exact logical rollback / quarantine), finite-horizon envelopes
(protectedForgetting_endpoint_le_accumulated, repeatedPhysicalWrites_protectedForgetting_le: cumulative forgetting <= sum of write errors;
targetError_le_envelope), the exact protected-innovation stream (exactFiniteSuppliedNovelPrefixStream: every earlier target stays exact, rank
+1 per accepted prefix, n+1 <= finrank V), and finite transaction dispositions.
v10/DESIGN.md (R4) cites this file (lines 671, 1027, 1046) in its canon map for the protected-innovation write.
Organism: segregated registers (disjoint hidden units per memory), exact gating, K_MIN/merge/elimination; NO protected-innovation projection."""


def main():
    seed = 101
    world = make_bandit_world(seed)
    # ------------------------------------------------------------------ Row A: protected forgetting of the A memories across B
    org, lr = build(seed)
    lr.s_replay = 3
    regs = lr._regs(org)
    rng = np.random.default_rng([seed, 7])
    A, Bc = world.cues("A")[:3], world.cues("B")[:3]
    order = [c for c in A for _ in range(16)]
    rng.shuffle(order)
    for c in order:
        n, m = world.present(c, rng, 1)
        lr.episode(org, c, n, m, world, lambda a, c=c: world.reward(c, a))
    carved_A = [int(k) for k in np.flatnonzero(lr.carved)]
    committed_A = [int(k) for k in np.flatnonzero(lr.committed)]
    C_A = org.C.copy()
    counters_A = (getattr(lr, "recycled", 0), getattr(lr, "merged", 0), getattr(lr, "cusum_reopens", 0), getattr(lr, "retired", 0))
    order = [c for c in Bc for _ in range(16)]
    rng.shuffle(order)
    for c in order:
        n, m = world.present(c, rng, 1)
        lr.episode(org, c, n, m, world, lambda a, c=c: world.reward(c, a))
    counters_B = (getattr(lr, "recycled", 0), getattr(lr, "merged", 0), getattr(lr, "cusum_reopens", 0), getattr(lr, "retired", 0))
    dC = np.abs(org.C - C_A)
    per_reg = {k: float(dC[regs[k], :].max()) for k in carved_A}
    # an A register's couplings may change only through the shared-L columns of its own rows; the full row block must be identical
    B_regs = [int(k) for k in np.flatnonzero(lr.carved) if int(k) not in carved_A]
    ok_a = all(v == 0.0 for v in per_reg.values()) and counters_B == counters_A
    add_row(
        MODULE,
        ["protectedForgetting_endpoint_le_accumulated", "repeatedPhysicalWrites_protectedForgetting_le", "protectedInnovationCorrection_preserves_mem_protectedSpan",
         "approximateProtectedRetention", "exactPrefixRun_step_recovers"],
        ["learners_v010_dev (register segregation: write mask, engage/gating)", "learners_2s.TwoSystemEP.write", "learners_v010_dev.V010z.merge/_free_register"],
        "Protected forgetting across a later learning phase: bound = sum of per-write errors on the protected readout; organism writes are masked to disjoint registers",
        "MATCH" if ok_a else "MISMATCH",
        "|priorReadout (run N) q - priorReadout (run 0) q| <= sum_n writeError n; with exact protected corrections (writeError = 0 on protected span) retention is exact.",
        f"Phase A: 3 cues x 16 episodes -> carved registers {carved_A}, committed {committed_A}. Phase B: 3 further cues x 16 episodes (new registers carved: {B_regs}). Max change of every A "
        f"register's coupling rows across phase B: {per_reg} (all exactly 0 required); structural events during B (recycled, merged, cusum_reopens, retired) before/after: "
        f"{counters_A} -> {counters_B}; the gated read of an untouched register is bit-identical by construction (test_CurrentMemorySeparation Row C).",
        "exact (zero change in every A register's rows)",
        "Lean bounds the forgetting of a linear readout under ridge-regularised or exact corrections; the organism's retention is obtained by locality (disjoint units + disconnection), "
        "so each write's error on every protected readout is exactly zero, but only as long as no register is recycled, merged, reopened or retired.",
        "THE ORGANISM DOES NOT USE THE LEAN MECHANISM: v10/DESIGN.md planned 'protected-innovation projection of the dense organ's EP write off committed-cue prototypes' (citing this file), and "
        "the delivered R4 retention is segregation + merge + elimination instead. The exactness it achieves is the same fact (zero write error on the protected span) by a different construction.")

    # ------------------------------------------------------------------ Row B: capacity <= number of independent addresses
    w24 = make_bandit_world(seed, n_a=24)
    org2, lr2 = build(seed, tag=76)
    lr2.s_replay = 3
    rng2 = np.random.default_rng([seed, 17])
    cues24 = w24.cues("A24")
    order = [c for c in cues24 for _ in range(16)]
    rng2.shuffle(order)
    max_carved = 0
    for c in order:
        n, m = w24.present(c, rng2, 1)
        lr2.episode(org2, c, n, m, w24, lambda a, c=c: w24.reward(c, a))
        max_carved = max(max_carved, int(lr2.carved.sum()))
    committed_owners = sorted({lr2.owner.get(int(k), -1) for k in np.flatnonzero(lr2.committed & lr2.carved)})
    n_reg = len(lr2._regs(org2))
    cues_with_memory = len([o for o in committed_owners if o in cues24])
    ok_b = max_carved <= n_reg and int(lr2.committed.sum()) <= n_reg and cues_with_memory <= n_reg and getattr(lr2, "recycled", 0) > 0
    add_row(
        MODULE,
        ["exactPrefixBank_capacity", "exactPrefixBank_rank_succ", "extendedProtectedCue_card_le_finrank (via exactFiniteSuppliedNovelPrefixStream)"],
        ["learners_v010_dev.V010.address / gate_v09.TwoSystemV09.address (LRU recycle)", "learners_v08.TwoSystemV08._instrument (owner)"],
        "Capacity: the number of simultaneously protected memories cannot exceed the number of independent addresses",
        "PARTIAL" if ok_b else "MISMATCH",
        "n + 1 <= finrank V for every accepted prefix: a finite substrate cannot protect an unbounded stream; rank grows by exactly one per accepted prefix.",
        f"24 cues x 16 shuffled episodes on the {n_reg}-register body: carved registers never exceeded {max_carved} (<= {n_reg}); committed registers {int(lr2.committed.sum())}; distinct cues that own a committed register: "
        f"{cues_with_memory} (<= {n_reg}); registers recycled by the LRU rule: {int(lr2.recycled)} (> 0, the overflow path is exercised). With {len(cues24)} interleaved cues and only {n_reg} registers the "
        f"recycle rule thrashes registers that are still in formation, so the ceiling is approached from below, not reached as a plateau.",
        "exact (integer bounds)",
        "The organism's 'dimension' is the register count (16), fixed by the body, not the rank of a learned protected span; addresses are similarity-matched keys, so the true protected rank "
        "can be lower than the count when registers duplicate a stimulus.",
        "The organism-side capacity experiment (24-cue ladder accuracy, capacity curve) is a separate work item; this row only confirms the structural ceiling the Lean statement predicts.")

    # ------------------------------------------------------------------ Row C: abort dispositions for a finite family (reuse the sleep boundary)
    def snap():
        return org.T.copy(), org.C.copy()
    outcomes = []
    for name, vals in (("reject", [0.9, 0.1]), ("accept", [0.1, 0.9]), ("reject", [0.7, 0.2])):
        T0, C0 = snap()
        it = iter(vals)
        lr.slow_accuracy = lambda org_, codes_, _it=it: next(_it)
        try:
            lr.sleep(org, world)
        finally:
            del lr.slow_accuracy
        T1, C1 = snap()
        outcomes.append((name, lr.sleep_log[-1][0], bool(np.array_equal(T1, T0)), bool(np.array_equal(C1, C0))))
    ok_c = all((acc is False and Teq and Ceq) or (acc is True and (not Teq) and Ceq) for _, acc, Teq, Ceq in outcomes)
    add_row(
        MODULE,
        ["finiteTransactionalOutcomes_dispositions", "finiteAbortSettlements_dispositions", "physical_eq_before_of_restored_kind"],
        ["learners_v08._sleep_v08 (cold commit and restore)", "learners_v092.TwoSystemV092.sleep"],
        "A finite family of settlements: every one is committed or restored; restored implies the physical state equals the pre-state",
        "MATCH" if ok_c else "MISMATCH",
        "each outcome is committed, restored or quarantined (exhaustive); a restored outcome carries the equality physicalObserved = physicalBefore; abort rolls the logical state back exactly.",
        f"Three consecutive sleeps with validation sequences forced to reject / accept / reject: (forced verdict, logged accepted, T restored exactly, C unchanged) = {outcomes}.",
        "exact (array_equal)",
        "Only two dispositions occur in the organism (no quarantine).",
        "See test_ThermalEpochCapitalLegality for the single-transaction version and the speculative-state observation.")

    # ------------------------------------------------------------------ Row D: protected-innovation formula, envelopes, abstract gate
    hits = scan_names(r"innovation|protected_?span|gram|schmidt|orthogonali[sz]")
    add_row(
        MODULE,
        ["protectedInnovationCorrection", "exactFiniteSuppliedNovelPrefixStream", "exactFiniteSuppliedNovelPrefixStream_boundedLocalWrites",
         "targetError_le_envelope", "repeatedPhysicalWrites_targetError_le_envelope", "observedPhysicalTargetError_strictly_decreases_of_error_lt_gap",
         "protectedInnovation_orthogonal_mem_protectedSpan"],
        [],
        "Protected-innovation correction (exact new-target recovery, exact retention on the span), ridge-factor error envelope, strict decrease below the gap",
        "NOT_IMPLEMENTED",
        "state' = state + ((target - <state, newCue>) / ||innovation||^2) innovation with innovation = newCue - sum_i <newCue, cue_i> cue_i: the new cue's readout equals its target exactly "
        "and every protected readout is unchanged; with ridge lambda the target error contracts by lambda / (||innovation||^2 + lambda).",
        f"No protected-innovation projection, Gram-Schmidt step or ridge factor exists in the organism chain: static scan for innovation|protected span|Gram|Schmidt|orthogonalis/z: {hits} "
        "(the only textual mention is the V013a docstring citing RegularizedProtectedInnovation.lean for the sleep-acceptance rule). The EP contrast is the write.",
        "exact (static name scan)",
        "Linear readout on orthonormal cues vs a nonlinear oscillator settle; exact unregularised corrections vs a stochastic contrast of finite samples with step eta = 0.05.",
        "Canon cited, mechanism not used: the nearest organism analogue of the envelope is the repeated-write saturation of a register (probability of the written action 0.12-0.23 -> 0.42-0.53 after one write, "
        "0.98-1.0 after four: see test_RewardCreditAlignment), an empirical contraction without a derived factor. A Lean statement for the contrast write's contraction "
        "(factor vs eta, nu, samples) is the missing piece.")

    add_row(
        MODULE,
        ["physicalNurseryCertificateGate", "heterogeneousSingleStep", "PhysicalNurseryCertificateVerdict", "physicalNursery_finiteTrace_core",
         "physicalNursery_committedFiniteTrace", "committedOutcome_certifiedStep"],
        [],
        "The conditional composition capstone (bridge, refinement receipt, rank bridge, energy ledger, capital reflection, observation errors)",
        "NOT_TESTABLE",
        "Under all the stated receipts: committed outcome, candidate pair equals ideal, residual signs preserved, observed errors bounded, protected rank +1, capital legal, energy and work within budget.",
        "Premises such as PhysicalLearningBridge, UpdateRefinementReceipt.writeError, ProtectedRankRichnessBridge and a calibrated EnergyAccountedStep have no organism-side values: the organism "
        "produces no write-error receipt, no richness bridge and no energy ledger (see Thermal Row C). The file says it proves nothing about whether a device realises the bridge.",
        "n/a",
        "Every green-light premise is an externally supplied receipt.",
        "Closing this seam needs a measured write-error bound for the contrast write; that is the single quantity that would instantiate refinement.writeError.")


run_main(MODULE, main)
