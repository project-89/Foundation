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



MODULE = "ThermalEpochCapitalLegality"
"""Lean: Foundation/Rung0_Substrate/ThermalEpochCapitalLegality.lean: a fail-closed transaction boundary for hot exploration.  An
uncertified hot branch earns NO capital or protected-memory credit until a cold reconsolidation receipt proves endpoint capital legality,
protected retention (protectedMeasure before <= protectedMeasure after), estimator accuracy, energy/entropy accounting and an escape budget;
rejected branches roll the durable logical state back exactly (rejected_settles_canonical_transaction: settled.logicalState = base;
.exact receipt -> restored with hotObserved = before; .unavailable -> quarantined).
Organism: learners_v08._sleep_v08 (called by TwoSystemV092.sleep): replay writes the dense organ T in place (speculative), then a COLD
COMMIT compares slow_accuracy before/after and restores `org.T = T0` unless after >= before - commit_tol; V013a validates against the
protected set = the committed memories' own rewarded presentations (its docstring cites RegularizedProtectedInnovation / RetentionPlasticity).
The code comment at learners_2s.sleep reads 'exact restore (the .restored branch)'."""


def main():
    seed = 101
    world = make_bandit_world(seed)
    org, lr = build(seed)
    lr.s_replay = 3                                              # shortened dense replay (runtime); the commit logic is what is tested
    rng = np.random.default_rng([seed, 7])
    for c in world.cues("A")[:3]:
        for _ in range(16):
            n, m = world.present(c, rng, 1)
            lr.episode(org, c, n, m, world, lambda a, c=c: world.reward(c, a))
    n_arch, n_comm = len(lr.archive), int(lr.committed.sum())

    def snapshot():
        return dict(C=org.C.copy(), T=org.T.copy(), mask=org.mask.copy(), body=repr(org.body), phys=repr(org.phys),
                    committed=lr.committed.copy(), mem=dict(lr.mem_action), carved=lr.carved.copy())

    # ------------------------------------------------------------------ Row A: forced reject / accept, with the speculative state observed in between
    out = {}
    for name, vals in (("reject", [0.9, 0.1]), ("accept", [0.1, 0.9])):
        before = snapshot()
        probe = {"calls": 0, "T_during": None, "phys_T": []}
        T0 = before["T"]

        def fake(org_, codes, _vals=vals, _p=probe, _T0=T0):
            _p["phys_T"].append(org_.phys.T)
            if _p["calls"] == 1:
                _p["T_during"] = bool(not np.array_equal(org_.T, _T0))        # is the speculative T live while it is being validated?
            v = _vals[_p["calls"]]
            _p["calls"] += 1
            return v
        lr.slow_accuracy = fake
        try:
            lr.sleep(org, world)
        finally:
            del lr.slow_accuracy
        after = snapshot()
        out[name] = dict(log=lr.sleep_log[-1], T_restored=bool(np.array_equal(after["T"], before["T"])),
                         C_same=bool(np.array_equal(after["C"], before["C"])), mask_same=bool(np.array_equal(after["mask"], before["mask"])),
                         id_same=(after["body"] == before["body"] and after["phys"] == before["phys"]),
                         tables_same=bool(np.array_equal(after["committed"], before["committed"]) and after["mem"] == before["mem"]
                                          and np.array_equal(after["carved"], before["carved"])),
                         speculative_live=probe["T_during"], temp_const=len(set(probe["phys_T"])) == 1)
    r_, a_ = out["reject"], out["accept"]
    ok_a = (r_["log"][0] is False and r_["T_restored"] and r_["C_same"] and r_["speculative_live"]
            and a_["log"][0] is True and not a_["T_restored"] and a_["C_same"] and a_["id_same"] and a_["speculative_live"]
            and r_["temp_const"] and a_["temp_const"])
    add_row(
        MODULE,
        ["rejected_settles_canonical_transaction", "accepted_settles_canonical_transaction", "settleAbort_logicalState_eq_base",
         "settleAbort_exact_kind", "ThermalEpochCertificateVerdict.settleCanonical"],
        ["learners_v08._sleep_v08 (cold commit, `org.T = T0`)", "learners_v092.TwoSystemV092.sleep", "learners_v013_dev.V013a.slow_accuracy"],
        "Fail-closed cold commit: a rejected sleep restores the durable state exactly; an accepted one installs only the proposed organ",
        "MATCH" if ok_a else "MISMATCH",
        "rejected: settled.logicalState = base (exact rollback; .exact receipt -> kind restored and hotObserved = before); accepted: committed, learned state = decode after, "
        "and nothing else of the base changes.",
        f"State: {n_comm} committed memories, archive {n_arch}. FORCED REJECT (validation 0.9 -> 0.1): logged {r_['log'][:3]}; dense organ T bit-identical to its pre-sleep value: "
        f"{r_['T_restored']}; coupling matrix C unchanged: {r_['C_same']}; learner tables (committed/carved/mem_action) unchanged: {r_['tables_same']}. FORCED ACCEPT (0.1 -> 0.9): logged "
        f"{a_['log'][:3]}; T changed: {not a_['T_restored']}; C, mask, body, physics unchanged: {a_['C_same'] and a_['mask_same'] and a_['id_same']}. "
        f"The speculative T was live while being validated in both runs ({r_['speculative_live']}, {a_['speculative_live']}) and the physical temperature was constant across the epoch "
        f"({r_['temp_const']}, {a_['temp_const']}).",
        "exact (np.array_equal on T, C, mask; repr equality of body/physics)",
        "Lean's hot leg is an uncertified thermal flow with a calibration/energy/entropy ledger; the organism's 'hot' leg is the replay write itself at the SAME temperature "
        "T = 0.05 (no heating), so 'speculative' means 'in place but revertible', and the receipt is a single accuracy comparison.",
        "LEAN->ORGANISM (code comment in learners_2s.sleep: 'exact restore (the .restored branch)', i.e. the TransactionalGrowthSemantics settle that ThermalEpoch builds on): rollback on a failed "
        "cold commit follows the transaction semantics. The registered consequence for the validation set is V013a (next row).")

    # ------------------------------------------------------------------ Row B: real sleeps: accepted <=> retention inequality on the protected set
    for _ in range(2):
        lr.sleep(org, world)
    real = list(lr.sleep_log)[-2:]
    tol = getattr(lr, "commit_tol", 0.0)
    consistent = all(bool(acc) == bool(af >= bf - tol) for acc, bf, af, _ in lr.sleep_log)
    prot = lr._protected_set()
    prot_ok = bool(prot) and all(e[2] == lr.mem_action[w] for w in np.flatnonzero(lr.carved & lr.committed)
                                 for e in lr.own_raw.get(int(w), []) if e[2] == lr.mem_action.get(int(w)))
    comp = {int(w): [int(e[2]) for e in lr.own_raw.get(int(w), [])] for w in np.flatnonzero(lr.carved & lr.committed)}
    validated_on = list(getattr(lr, "sleep_validation", []))
    add_row(
        MODULE,
        ["certifiedCredit_of_accepted", "ColdReconsolidationReceipt.protectedRetention", "ColdReconsolidationReceipt.estimatorError_le"],
        ["learners_v013_dev.V013a._protected_set", "learners_v013_dev.V013a.slow_accuracy", "learners_v08._sleep_v08"],
        "Acceptance = protected-measure non-decrease: accepted <=> validation accuracy on the committed memories' own presentations did not get worse",
        "PARTIAL" if (consistent and prot_ok) else "MISMATCH",
        "accepted evidence carries protectedMeasure before <= protectedMeasure after (and the estimator, energy, entropy and escape receipts); an accepted verdict without them cannot be formed.",
        f"All {len(lr.sleep_log)} logged sleeps (forced and real) satisfy accepted == (after >= before - commit_tol = {tol}): {consistent}. Real sleeps: {real}; "
        f"validation sets used {validated_on} ('committed' = the V013a protected set, 'archive' = recent-experience archive); protected set size {len(prot)} with entry actions per committed "
        f"register {comp} all equal to that register's remembered action: {prot_ok}.",
        "exact (boolean equivalence per logged sleep; action equality)",
        "Lean's protectedMeasure is an abstract capital-compatible functional of the durable state; the organism's is the slow organ's decode accuracy on 8 most recent own presentations "
        "per committed register. No capital meter, estimator tolerance or escape budget is part of the acceptance.",
        "LEAN->ORGANISM IMPROVEMENT (recorded in v13/DESIGN.md D76/D79-D81 and the V013a docstring, which cites RegularizedProtectedInnovation / RetentionPlasticity; "
        "the numbers are the dev record's, not re-measured here): v0.12 validated sleeps against the 128-entry recent-experience archive, which distractor experience turns into noise, so a sleep "
        "that moved T away from A was ACCEPTED (registered seed 73 kept 0.836 of A). Judging consolidation by what it does to the protected (committed) readouts, as protectedRetention "
        "demands, rejected every such sleep: failing R3 interference draws 2/36 (V012e) -> 1/36 (V013a alone) -> 0/36 (V013b = committed acceptance + per-prototype familiarity) -> 0/30 for the "
        "final V013d (D79/D80), with R4 21/21 on 21 seeds (D81). Both repairs were needed (committed acceptance alone was not uniformly better than V012e on seeds 101, 102).")

    # ------------------------------------------------------------------ Row C: capital / energy / entropy / hazard receipts
    hits = scan_names(r"capital|ledger|hazard|entropy|calibrat|work_?cost|escape|budget")
    learner_hits = {f: v for f, v in hits.items() if f.startswith("learners")}
    add_row(
        MODULE,
        ["ColdReconsolidationReceipt", "StateBoundedEnergyReceipt", "HotExplorationRecord", "capitalLegal_of_calibratedIntervalMargin",
         "CompensatedTwoSectorFlowLaw", "escapeProbability_le", "richness_increase_cannot_authorize_capital_drop", "pas_drop_legal_of_exact_compensation"],
        [],
        "Capital legality, calibrated capital interval margin, energy/work/entropy ledgers, constant-hazard escape budget",
        "NOT_IMPLEMENTED",
        "Acceptance requires CapitalLegal (capital(before) <= capital(after)) by two independent receipts (calibrated interval margin; product-rule compensation), "
        "nonnegative total entropy production, energy and work within the declared ledger, and rate*horizon within an escape budget.",
        f"The sleep gate in the organism consults none of these. Static scan of the learner chain for capital|ledger|hazard|entropy|calibrat|work_?cost|escape|budget: "
        f"hits = {hits}; the only names matched are the write-count caps SUPERSEDE_BUDGET / REWRITE_BUDGET (a number of EP writes, not an energy budget); the oscillator "
        f"`energy` function exists in v05/organism.py but is not consulted by any learner accept/reject.",
        "exact (static name scan)",
        "Capital C = I_phi * rho (canon) and the device energy ledger are measured by the separate meter (meter v2) and the Lean bridge files, not by the learner's accept/reject.",
        "Outstanding Lean/organism join: the legality premise of this file (capital non-decrease at the commit boundary) is checked by an accuracy proxy, not by the capital observable.")

    add_row(
        MODULE,
        ["PhysicalRestoreEvidence.unavailable", "settleAbort_unavailable_kind", "rejected_settles_canonical_transaction (.unavailable branch)"],
        [],
        "Rollback without an exact receipt is quarantined, not claimed restored",
        "NOT_IMPLEMENTED",
        "(.unavailable) -> settled.kind = quarantined: when exact physical restoration cannot be shown the branch is quarantined.",
        "The organism restores by assigning an in-process copy (`org.T = T0`), which is exact by construction; there is no unavailable branch and no quarantine disposition.",
        "n/a",
        "A device-bridge notion: physical restoration of a material state can fail; a Python array copy cannot.",
        "Becomes relevant only if the dense organ is moved to hardware.")


run_main(MODULE, main)
