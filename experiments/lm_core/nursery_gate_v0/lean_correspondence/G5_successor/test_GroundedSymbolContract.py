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



MODULE = "GroundedSymbolContract"
"""Lean: Foundation/Rung0_Substrate/GroundedSymbolContract.lean: five generic CONDITIONAL consequences C1-C5 of GROUNDED_SYMBOL_CONTRACT_V1:
C1 exact abstraction fibers descend to an injective map on physical classes; C2 on the exact reachable domain equivalent carriers return one
common nonempty plan; C3 an effect-level order witness forces distinct ordered compositions; C4 a nonempty PROPER exact revision support changes
inside while every protected class/word/restart view is preserved; C5 competent surface replacement preserves fixed-core behaviour.
The file's own header: it 'does not assert that any current carrier, adapter, experiment, or language model realizes the premises'.
Organism: none of the nursery organism's classes instantiates GroundedAbstraction / GroundedReturn / GroundedComposition / GroundedSurface (the grounded-symbol
program lives in experiments/lm_core/grounded_symbol).  The only structurally comparable behaviour is the R5 revision of ONE memory with the others
protected, which is exercised below as an instantiation of C4 with Class = register, view = the register's coupling rows, behaviour = its register-only answer."""


def register_answer(lr, org, regs, w, world, cue_pattern, mask, rng, B=8):
    mu = lr.engage(org, regs, w)
    codes = world.action_codes
    with organ_off(org):
        fin, _ = V10.langevin(ow.init_state(rng, B, org.N), org, rng, org.phys.query_steps, np.repeat(cue_pattern[None], B, 0),
                              np.repeat(mask[None], B, 0), mu_extra=mu)
    return int(np.bincount(LV._mouth_scores(fin, codes).argmax(1), minlength=4).argmax())


def main():
    seed = 101
    world = make_bandit_world(seed)
    org, lr = build(seed)
    regs = lr._regs(org)
    rng = np.random.default_rng([seed, 7])
    cues = world.cues("A")[:3]
    reg_of = {}
    for c in cues:                                               # three separate memories, trained and committed one after another
        w, n_ep = train_cue_to_commit(lr, org, world, c, rng)
        reg_of[c] = w
    assert len(set(reg_of.values())) == 3 and all(lr.committed[w] for w in reg_of.values())
    full = np.ones(16, bool)

    def views():
        return {int(k): org.C[regs[k], :].copy() for k in range(len(regs))}

    def answers(rr):
        return {c: register_answer(lr, org, regs, reg_of[c], world, world.cue_codes[c], full, np.random.default_rng([seed, 31, c, rr])) for c in cues}

    old_views, old_ans = views(), answers(0)
    old_rule = {c: int(world.rule[c]) for c in cues}
    c_star = cues[0]
    new_action = int((world.rule[c_star] + 1) % 4)
    w2 = world.revise(c_star, new_action)
    n_ep, done = 0, False
    while n_ep < 60 and not done:
        n, m = w2.present(c_star, rng, 1)
        lr.episode(org, c_star, n, m, w2, lambda a: w2.reward(c_star, a))
        n_ep += 1
        wl = int(lr._last_w)
        done = wl >= 0 and bool(lr.committed[wl]) and wl in getattr(lr, "authority", set())      # a superseding (authority) memory holds the new rule
    # the revised stimulus may now be served by a different register (the one that was rewarded for the new action holds authority)
    w_new = int(lr._last_w)
    new_views, new_ans = views(), None
    support = [k for k in old_views if not np.array_equal(old_views[k], new_views[k])]
    protected = [reg_of[c] for c in cues[1:]]
    protected_unchanged = all(np.array_equal(old_views[k], new_views[k]) for k in protected)
    new_ans = {c: register_answer(lr, org, regs, (w_new if c == c_star else reg_of[c]), world, world.cue_codes[c], full,
                                  np.random.default_rng([seed, 31, c, 1])) for c in cues}
    others_same = all(new_ans[c] == old_ans[c] == old_rule[c] for c in cues[1:])
    revised_changed = (new_ans[c_star] == new_action) and (old_ans[c_star] == old_rule[c_star] != new_action)
    # also: the protected memories answer under the NEW world exactly as before (rewards of the other cues did not change)
    ok = protected_unchanged and others_same and revised_changed and len(protected) >= 1 and len(support) >= 1
    add_row(
        MODULE,
        ["groundedSymbol_revision_preserves_protected", "GroundedRevision.support_exact", "GroundedRevision.restart_local", "GroundedRevision.protected_word_local",
         "GroundedRevision.effective"],
        ["learners_v010_dev.V010b.episode (supersede)", "learners_v010_dev.V010t._surprise_grant", "learners_v010_dev.V010s._reopen_decision", "learners_v011_dev.V011d.engage"],
        "C4 analogue: revising ONE memory changes its own view and behaviour and leaves every protected memory's view and behaviour unchanged",
        "PARTIAL" if ok else "MISMATCH",
        "A nonempty proper support (exactly the classes whose view changes) changes inside; every q outside the support keeps its view, restart view, carrier trace and behaviour; some q inside the support really changes behaviour.",
        f"Three committed memories (cues {cues}, registers {reg_of}); rule of cue {c_star} changed ({old_rule[c_star]} -> {new_action}); {n_ep} revision episodes (superseded: {done}, revised "
        f"stimulus now served by register {w_new}). Registers whose coupling rows changed (the support): {support}; protected registers {protected} bit-identical: {protected_unchanged}; "
        f"register-only answers before {old_ans} -> after {new_ans} (rules {old_rule}, new rule {new_action} for {c_star}): protected answers unchanged and correct: {others_same}; revised answer "
        f"changed to the new action: {revised_changed}.",
        "exact for the views (array_equal); answers are majorities of 8 settles (reported, deterministic given the seeds)",
        "Instantiation is mine, not the contract's: the contract is generic (setoids, partial returns, order witnesses, surface languages) and no Lean premise of C4 (support_exact as an iff on views, restart_local, "
        "protected_word_local over a language of words) is established for the organism; only the conclusion's shape (protected views preserved, inside behaviour changed) is observed.",
        "The nursery revision (R5) is a behavioural suite that passed 8/8 dev seeds and 5/5 registered seeds in v0.10; the only new information here is the exactness of the protected views.")

    add_row(
        MODULE,
        ["groundedSymbol_abstraction_descends", "groundedSymbol_return_class_invariant", "groundedSymbol_ordered_composition_distinct", "groundedSymbol_surface_replacement_transparent",
         "GroundedAbstraction", "GroundedReturn", "GroundedComposition", "GroundedSurface"],
        [],
        "C1 (fiber-exact quotient), C2 (partial return on the reachable domain), C3 (ordered composition), C5 (surface replacement)",
        "NOT_TESTABLE",
        "Conditional on supplied structures with their witnesses (abstraction and discrimination witnesses, exact reachable domain with return correctness, effect-level order witness, retraction + surface invariance).",
        "The file proves only conditional consequences and states that nothing here asserts a current carrier realises the premises. The nursery organism supplies none of these structures: it has no "
        "public history/world model with a return function rho, no symbol composition operator, and no removable surface language.",
        "n/a",
        "Premises (not the nursery's): GroundedAbstraction.fiber_exact, GroundedReturn.domain_exact / return_correct / class_return, GroundedComposition.prefix_bind / compose_fiber, GroundedSurface.surface_invariant.",
        "The closest nursery objects are the prototype/identity tables (a symbol-like quotient of presentations at theta_join) and the R6 hop (two-step composition); whether they are GroundedAbstraction / GroundedComposition "
        "instances is a contract-level question for experiments/lm_core/grounded_symbol, not something this correspondence suite can establish numerically.")


run_main(MODULE, main)
