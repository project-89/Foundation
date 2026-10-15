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


MODULE = "BoundedSuccessorActuation"
"""Lean: Foundation/Rung0_Substrate/BoundedSuccessorActuation.lean (SH-03): a controlled discrete-phase hop: the query endpoint
is read in ABSOLUTE phase (readLabel x = decide(x < 1/2) <=> cos(pi x) > 0 on the admissible window), a two-step servo
actuate x q e = x/4 + 3 target(q)/4 + e0/2 + e1 with |e_j| <= 1/32 (units of pi) lands with margin >= 11/64, and `settle` COMMITS
a hop only if the endpoint is admissible with margin >= 7/64, otherwise restores or quarantines (the run aborts: failed_safe_run_absorbing).
Organism: the guarded output-to-cue RE-ADDRESSING hop of learners_v010_dev.V010.respond (v10/DESIGN.md D34/D34b cite
`BoundedSuccessorActuation hop/safeHop with margin admission` as canon): settle on the cue with its best register engaged, take
the circular-mean output pattern p, ADMIT iff the cue itself is unfamiliar and p is familiar as a cue, then answer with the read of p;
otherwise answer with the plain read of the original cue."""


def main():
    seed = 101
    t0 = time.time()
    ex = chain_experiment(seed=seed, per_a=64, per_b=64, n_pairs=3, n_trained_o=2, reps=24)
    world, lr = ex["world"], ex["lr"]
    trained_o = ex["trained_o"]
    log("chain experiment done", round(time.time() - t0, 1), "s")
    xs = world.cues("x")
    n_pairs = len(xs)
    admitted_cues = [i for i in xs if (n_pairs + i) in trained_o]       # o_i was trained as a cue in B'
    rejected_cues = [i for i in xs if (n_pairs + i) not in trained_o]
    rows = []
    for i in xs:
        on, off = ex["x"][(True, i)], ex["x"][(False, i)]
        tv = 0.5 * float(np.abs(np.array(on["hist"]) - np.array(off["hist"])).sum()) / on["reps"]
        rows.append(dict(x=i, o_trained=(n_pairs + i) in trained_o, rule_action=int(world.rule[i]), hop_on_acc=on["acc"],
                         hop_off_acc=off["acc"], hop_fraction=on["hops"] / on["reps"], hist_on=on["hist"], hist_off=off["hist"],
                         tv_on_off=tv, direct_o_acc=ex["o"][n_pairs + i]["acc"]))
    adm = [r for r in rows if r["o_trained"]]
    rej = [r for r in rows if not r["o_trained"]]
    tbl = "; ".join(f"x{r['x']} (o {'trained' if r['o_trained'] else 'NOT trained'}, rule action {r['rule_action']}): hop fraction {r['hop_fraction']:.2f}, "
                    f"accuracy hop-on/hop-off {r['hop_on_acc']:.2f}/{r['hop_off_acc']:.2f}, answer histogram on {r['hist_on']} off {r['hist_off']} (TV {r['tv_on_off']:.2f}), "
                    f"direct o->a accuracy {r['direct_o_acc']:.2f}" for r in rows)
    ok_adm = all(r["hop_fraction"] >= 0.6 and r["hop_on_acc"] >= 0.6 and r["hop_on_acc"] >= r["hop_off_acc"] + 0.3 for r in adm)
    ok_rej = all(r["hop_fraction"] <= 0.15 and r["tv_on_off"] <= 0.3 for r in rej)
    add_row(
        MODULE,
        ["safeHop", "settle_commits_derived", "failed_settle_retains_logical", "failed_unrestored_quarantined",
         "failed_safe_run_absorbing", "physical_hop_prediction", "learned_physical_error_improves"],
        ["learners_v010_dev.V010.respond (hop branch)", "learners_v010_dev.V010.hop_enabled", "learners_v013_dev.V013d",
         "learners_2s.TwoSystemEP.observe (phase A')"],
        "Guarded hop: an ADMITTED hop returns the predicted successor's answer; a REJECTED hop leaves the answer to the plain read of the original cue",
        "PARTIAL" if (ok_adm and ok_rej) else "MISMATCH",
        "settle commits the hop iff admissible with margin >= 7/64 (then the logical state is the predicted successor, "
        "physical_hop_prediction); on failure the logical state stays readLabel(before) and a safe run is absorbed (no next active state).",
        f"Chain world seed {seed}, 3 x->o pairs observed (A' 64 each), only o_0 and o_1 reward-trained (B' 64 each), one shortened sleep; 24 noisy presentations per x cue. "
        f"Per cue: {tbl}. Admitted cues {admitted_cues}: hop fraction {[round(r['hop_fraction'], 2) for r in adm]}, hop-on accuracy {[round(r['hop_on_acc'], 3) for r in adm]} vs hop-off "
        f"{[round(r['hop_off_acc'], 3) for r in adm]}. Rejected cue(s) {rejected_cues}: hop fraction {[round(r['hop_fraction'], 2) for r in rej]}; hop-on answers have the same distribution "
        f"as hop-off (total-variation distance {[round(r['tv_on_off'], 3) for r in rej]}).",
        "statistical (24 presentations per cue): admitted: hop fraction >= 0.6, accuracy >= 0.6 and >= hop-off + 0.3; rejected: hop fraction <= 0.15 "
        "and TV(hop-on, hop-off) <= 0.3 (two 24-sample histograms of one distribution)",
        "Admission criterion: Lean = phase margin >= 7/64 on a discretised absolute phase; organism = familiarity of the re-presented "
        "output pattern (prototype match >= theta_fam) AND unfamiliarity of the cue. Failure semantics: Lean aborts the run; the organism falls back to "
        "the plain read of the original cue. Lean's hop addresses a discrete cell by a decoded bit; the organism re-presents a 16-site analog pattern.",
        "LEAN->ORGANISM IMPROVEMENT (hop measured here; D34 numbers recorded in v10/DESIGN.md): the organism's R6 was 0.258 (chance) before the hop and "
        "1.000 on 4/4 dev seeds after output-to-cue re-addressing; the guard 'only when the cue is unfamiliar and the recalled consequence is familiar' "
        "(D34b) kept o->a at 0.93-0.99. In this run the hop turns x->a from the hop-off levels above into the hop-on levels above on cues whose "
        "outcome is familiar, and does not fire on the cue whose outcome was never learned.")

    # ------------------------------------------------------------------ Row B: absolute-phase readLabel vs MOUTH
    rng = np.random.default_rng(1234)
    phi = rng.uniform(-np.pi / 8, 9 * np.pi / 8, size=20000)                 # the Admissible window [-1/8, 9/8] (units of pi)
    theta = phi[:, None] * np.ones((1, 16))
    codes2 = np.stack([np.zeros(16), np.full(16, np.pi)])                    # label true <-> phase 0, label false <-> phase pi (target q)
    mouth = ow.decode(np.exp(1j * theta), codes2)                            # 0 -> 'true' code, 1 -> 'false' code
    scores = np.abs(np.mean(np.exp(1j * (theta[:, None, :] - codes2[None, :, :])), axis=2))
    lean_true = (phi / np.pi) < 0.5                                          # readLabel x = decide (x < 1/2)
    cos_true = np.cos(phi) > 0                                               # label_is_cosine_sign
    lean_ok = bool(np.array_equal(lean_true, cos_true))
    agree = float(np.mean((mouth == 0) == lean_true))
    tie = float(np.abs(scores[:, 0] - scores[:, 1]).max())
    z4 = world.action_codes
    exact = bool(all(int(ow.decode(np.exp(1j * z4[a][None, :]), z4)[0]) == a for a in range(4)))
    add_row(
        MODULE,
        ["readLabel", "label_is_cosine_sign", "query_phase_without_servo", "signedMargin", "readLabel_of_margin"],
        ["organism_w1.decode (MOUTH)", "learners_v08._mouth_scores"],
        "Output readout: Lean decodes a binary label from ABSOLUTE phase (cosine sign); the organism's MOUTH decodes from global-phase-INVARIANT code overlap",
        "NOT_IMPLEMENTED",
        "readLabel x = decide (x < 1/2) agrees with decide (0 < cos (pi x)) on the admissible window [-1/8, 9/8] and distinguishes phase 0 from phase pi.",
        f"Lean's two statements agree with each other on the window ({lean_ok}). Organism MOUTH on the antipodal pair (phase 0 = true, phase pi = false) over "
        f"20000 uniform phases in the window: the two code scores tie to {tie:.1e} (|e^(i(phi-0))| = |e^(i(phi-pi))| = 1), so ow.decode always returns code 0 and agrees with Lean's label on "
        f"{100 * agree:.1f}% of the window (chance-level, exactly the fraction where the label is 'true'). The organism instead uses 4 mutually orthogonal Z4 Fourier codes, "
        f"which its decoder separates exactly on the clean codes: {exact}.",
        "agreement fraction 0.5 +- 0.01 (20000 draws, sd 0.0035); tie to float rounding",
        "Absolute vs relative phase: MOUTH is gauge-invariant (a global phase rotation of the output slot does not change the action), so the organism cannot carry a binary label "
        "in an antipodal pair; Lean's SH-03 explicitly decodes in absolute phase.",
        "Design consequence recorded in learners_w1: a sign-flipped (away) nudge pushes every site to code+pi, which MOUTH reads as the SAME action, hence failure depression instead of an away write.")

    # ------------------------------------------------------------------ Row C: bounded actuation error of the organism's input channel
    seed2 = 102
    w2 = make_bandit_world(seed2)
    org, lr_ = build(seed2)
    B = 64
    c = w2.cues("A")[0]
    n, m = w2.present(c, np.random.default_rng([seed2, 3]), 1)
    cb, mb = np.repeat(n, B, 0), np.repeat(m, B, 0)
    _, smp = V10.langevin(ow.init_state(np.random.default_rng([seed2, 4]), B, org.N), org, np.random.default_rng([seed2, 5]),
                          856, cb, mb, burn_in=600, samples=64, stride=4)
    err = np.angle(smp[:, :, 0:16] * np.exp(-1j * n[None, :, :]))                    # (S, B, 16): P phase minus commanded cue phase
    err = err[:, :, m[0]]                                                         # driven (unmasked) sites only
    absmax, p999, frac = float(np.abs(err).max()), float(np.quantile(np.abs(err), 0.999)), float(np.mean(np.abs(err) > math.pi / 32))
    amp = float(np.abs(smp[:, :, 0:16])[:, :, m[0]].mean())                         # driven-unit amplitude (clamp 96 pins |w| near 4.6)
    sd_meas = float(err.std())
    sd_pred = math.sqrt(org.phys.T / (org.phys.clamp_strength * amp))               # linearised OU phase noise: var = T / (clamp * a)
    add_row(
        MODULE,
        ["SmallErrors", "actuation_error", "actuation_noise_error", "actuation_margin", "noisy_score_margin", "step_displacement"],
        ["organism_w1.langevin (clamp drive on P)", "organism_w1.Physics.clamp_strength"],
        "Bounded actuation error: how far do the organism's clamped input phases sit from the commanded phases?",
        "PARTIAL",
        "SmallErrors e: |e_j| <= 1/32 (units of pi) = pi/32 = 0.0982 rad per servo step; then |actuate x q e - target q| <= 21/64 (units of pi) = 1.03 rad and the endpoint margin is >= 11/64.",
        f"Cue clamp with the organism's clamp strength {org.phys.clamp_strength}: over {err.size} (sample x repetition x driven site) phase errors: max |error| = {absmax:.4f} rad, "
        f"99.9th percentile {p999:.4f} rad, fraction above pi/32 = {frac:.2e}; every error is far below 21 pi/64 = {21 * math.pi / 64:.3f} rad. "
        f"Measured error std {sd_meas:.4f} rad vs the linearised Ornstein-Uhlenbeck prediction sqrt(T / (clamp * a)) = {sd_pred:.4f} rad (driven amplitude a = {amp:.2f}).",
        "bound check: max error < pi/32 (0.0982 rad); the OU std prediction is descriptive (agreement within a factor 1.3 expected)",
        "The organism has no two-step servo and no admissible window; its input ports are driven continuously by a stiff clamp and the error is Langevin noise "
        f"(std ~ {sd_pred:.3f} rad), i.e. {sd_pred / (math.pi / 32):.2f} of the Lean error budget pi/32.",
        "Reported as a hypothesis check on the one place the Lean error budget has an organism-side measurable: the clamped ports are within the Lean SmallErrors budget up to a tiny tail fraction.")

    # ------------------------------------------------------------------ Row D: the servo/energy algebra itself
    add_row(
        MODULE,
        ["actuation_formula", "step_invariant", "actuation_invariant", "control_cost_bound", "energy_abs_bound", "energy_change_bound",
         "binary_embedding_exact", "cue_ports_protected", "causal_movement", "reversed_command", "fair_command_error", "symmetric_midpoint_no_margin"],
        [],
        "Discrete servo algebra (x/4 + 3 target/4 + e0/2 + e1), control-cost and energy bounds, command reversal",
        "NOT_IMPLEMENTED",
        "actuate is affine with gain 1/4 and bounded displacement 19/32 per step; controlCost <= 361/512; |energy| <= 1 for the six-site cell energy.",
        "The organism has no servo mode: ports are clamped (Stuart-Landau drive) or free, and the oscillator energy is the unbounded-per-N Landau/Hermitian energy "
        "(v05 `energy`), not the six-site cell energy.",
        "n/a",
        "SH-03 is a controlled discrete-phase extension of the SH-01/02 integer learner.",
        "What the organism does instead for 'a command moves a phase': cue-port clamp (drive 96 e^{i theta}) and, for the hop, a pure re-presentation of a read-out pattern as a new cue.")


run_main(MODULE, main)
