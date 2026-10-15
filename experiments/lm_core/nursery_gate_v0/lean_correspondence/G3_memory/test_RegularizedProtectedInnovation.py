#!/usr/bin/env python3
"""Lean <-> organism correspondence: Foundation/Rung0_Substrate/RegularizedProtectedInnovation.lean

Lean statements (orthonormal protected family, proposed cue, ridge lambda > 0, err = target - <state,newCue>):
  regularizedProtectedInnovationGain = err / (||innovation||^2 + lambda)
  regularizedProtectedInnovationUpdate_preserves_readout : every protected readout is preserved EXACTLY
  abs_regularizedProtectedInnovationGain_le              : |gain| <= |err| / lambda
  norm_regularizedProtectedInnovationUpdate_sub_le       : ||update - state|| <= (|err|/lambda) ||innovation||
  addressedTargetError_after_regularizedProtectedInnovation : new-cue error is multiplied EXACTLY by lambda/(||innovation||^2 + lambda)
  regularizedProtectedInnovation_strictly_contracts / ..._protectedCue_eq : strict contraction for non-zero innovation; zero innovation = no-op

HOW THE ORGANISM USES THIS THEOREM.  learners_v013_dev.V013a cites it (docstring + PREREG_V013 + v13/DESIGN.md "Canon"): "consolidation must be judged by what it does to the
PROTECTED (committed) readouts".  It does NOT build a ridge-protected write.  It changes the VALIDATION SET of the dense store's cold-commit sleep gate: a sleep is accepted
iff the slow store's answers on the committed memories' own rewarded presentations (<=8 per committed register) do not get worse; otherwise org.T is restored.
This script therefore checks (A) the gate in a miniature of the v0.12 failure (distractor-flushed archive), V012e vs V013a on the same state, with the real sleep; (B) the Lean
ridge construction evaluated through the organism's carrier (to show what the organism could run); (C) what that construction would buy.
Run:  python test_RegularizedProtectedInnovation.py   (exit 0 whenever the run completes, nonzero on a crash; verdicts are compared by ../run_all.py; last stdout line = JSON row)
"""
import os, sys, json, math, time, copy
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.dont_write_bytecode = True
import pathlib  # noqa: E402
SNAP = os.environ.get("NURSERY_SNAPSHOT") or str(pathlib.Path(__file__).resolve().parents[2])   # <repo>/experiments/lm_core/nursery_gate_v0 (this suite lives in <nursery>/lean_correspondence/<group>/)
sys.path[:0] = [SNAP + "/v09", SNAP + "/v08", SNAP + "/two_system", SNAP + "/w1", SNAP]
import numpy as np  # noqa: E402

CHECKS = []


def check(name, ok, observed, predicted, tol, note="", soft=False):
    CHECKS.append(dict(name=name, ok=bool(ok), observed=observed, predicted=predicted, tol=tol, note=note, soft=soft))
    print(("PASS " if ok else ("WARN " if soft else "FAIL ")) + f"{name}  observed={observed}  predicted={predicted}  tol={tol}" + (f"  [{note}]" if note else ""), flush=True)
    return bool(ok)


def fl(x, nd=6):
    x = float(x)
    return float(np.round(x, nd)) if abs(x) > 1e-3 or x == 0 else float(f"{x:.3e}")


import organism_w1 as ow  # noqa: E402
from organism_w1 import IU, JU, P, L, triad_drift, triple_moments, project_T  # noqa: E402
import gate_v013 as G13  # noqa: E402
import learners_v012_dev as V12  # noqa: E402
import learners_v013_dev as V13  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

N_BODY, NPAIR = 64, 120


def st(zz, yy=None):
    w = np.zeros(zz.shape[:-1] + (N_BODY,), complex)
    w[..., P] = zz
    if yy is not None:
        w[..., L] = yy
    return w


def build_state(seed=101):
    """Committed memories for the 6 A cues (registers 0..5, <=8 own presentations each), a dense store T holding A (Hebbian, organism scale), and an archive flushed by
    distractors (random cues, random actions) -- the miniature of the v0.12 R3 failure (v13/DESIGN.md D76)."""
    org0, lr0 = G13.build(G13.CAND, "native", seed, 0)
    world = make_bandit_world(seed)
    rng = np.random.default_rng([seed, 55])
    codes = world.action_codes
    A = world.cues("A")
    lr0._regs(org0)
    lr0.last_use = np.zeros(16, int)
    lr0.own_raw, lr0.mem_action = {}, {}
    feats = []
    own = {}
    for w, c in enumerate(A):
        a = int(world.rule[c])
        lr0.carved[w], lr0.committed[w], lr0.streak[w], lr0.mem_action[w] = True, True, lr0.commit_streak, a
        cn, mk = world.present(c, rng, 8)
        lr0.own_raw[w] = [(cn[i].copy(), mk[i].copy(), a) for i in range(8)]
        own[c] = (cn, mk)
        cn2, mk2 = world.present(c, rng, 24)
        zz = np.where(mk2, np.exp(1j * cn2), 0.0)
        feats.append(st(zz, np.exp(1j * codes[a])[None, :]))
    X = triple_moments(np.concatenate(feats)[None])
    org0.T = project_T(0.1 * X / np.abs(X).max(), org0.t_cap, org0.t_scope)
    org0.rng = np.random.default_rng([seed, 66])
    arch = []
    for i in range(128):
        cn = rng.uniform(-np.pi, np.pi, 16)
        mk = np.ones(16, bool)
        mk[rng.choice(16, 5, replace=False)] = False
        arch.append({"cue": cn, "mask": mk, "action": int(rng.integers(4)), "reg": -1 if i % 2 else int(6 + i % 8)})
    lr0.archive = arch
    return org0, lr0, world


def run_sleep(cls, org0, lr0, world, s_replay):
    lr = cls.__new__(cls)
    lr.__dict__.update(copy.deepcopy(lr0.__dict__))
    lr.s_replay = s_replay
    org = ow.Organism.from_checkpoint(org0.checkpoint_bytes())
    lr13 = V13.V013a.__new__(V13.V013a)
    lr13.__dict__.update(lr.__dict__)                                   # a V013a view of the same state, used only to MEASURE protected accuracy
    codes = world.action_codes
    before = V13.V013a.slow_accuracy(lr13, org, codes)
    T0 = org.T.copy()
    lr.sleep(org, world)
    after = V13.V013a.slow_accuracy(lr13, org, codes)
    acc, vb, va = lr.sleep_log[-1][0], lr.sleep_log[-1][1], lr.sleep_log[-1][2]
    return dict(accepted=bool(acc), validator_before=float(vb), validator_after=float(va), protected_before=float(before), protected_after=float(after),
                T_changed=not np.array_equal(T0, org.T), T_restored_exactly=bool(np.array_equal(T0, org.T)))


def main():
    t0 = time.time()
    rng = np.random.default_rng(20261026)
    org0, lr0, world = build_state(101)
    n_prot = len(lr0._protected_set())

    # ------------------------------------------------------------------ (A) the acceptance gate: harmful sleep (distractor-flushed archive)
    S_REPLAY = 64
    r12 = run_sleep(V12.V012e, org0, lr0, world, S_REPLAY)
    r13 = run_sleep(V13.V013a, org0, lr0, world, S_REPLAY)
    print(f"INFO  harmful sleep ({S_REPLAY} replays of a distractor archive), protected set = {n_prot} committed presentations:\n      V012e {r12}\n      V013a {r13}")
    drop12 = r12["protected_before"] - r12["protected_after"]
    check("A1 V012e (archive-validated cold commit) ACCEPTS the harmful sleep and the committed readouts fall (the v0.12 R3 failure mechanism)",
          r12["accepted"] and drop12 > 0.0, dict(accepted=r12["accepted"], protected=(fl(r12["protected_before"]), fl(r12["protected_after"])), drop=fl(drop12)),
          dict(accepted=True, drop=">0 (any strict fall violates 'protected readouts preserved')"),
          "archive accuracy rose %.3f -> %.3f while committed accuracy fell" % (r12["validator_before"], r12["validator_after"]))
    check("A2 V013a (committed-memory validation) REJECTS the same sleep and restores org.T bit-exactly, so every protected readout is preserved exactly",
          (not r13["accepted"]) and r13["T_restored_exactly"] and r13["protected_after"] == r13["protected_before"],
          dict(accepted=r13["accepted"], T_restored_exactly=r13["T_restored_exactly"], protected=(fl(r13["protected_before"]), fl(r13["protected_after"]))),
          dict(accepted=False, T_restored_exactly=True, protected_change=0.0), "exact (deterministic validator rng [777, n])")

    # ------------------------------------------------------------------ (A') the gate does not block a benign sleep (replay of the committed memories' own presentations)
    lr_b = copy.deepcopy(lr0.__dict__)
    benign_arch = []
    for w in range(6):
        for (cn, mk, a) in lr0.own_raw[w]:
            benign_arch.append({"cue": cn.copy(), "mask": mk.copy(), "action": int(a), "reg": w})
    lr0_b = V13.V013a.__new__(V13.V013a)
    lr0_b.__dict__.update(lr_b)
    lr0_b.archive = benign_arch
    rb = run_sleep(V13.V013a, org0, lr0_b, world, 16)
    print(f"INFO  benign sleep (16 replays of the committed memories' own presentations): {rb}")
    check("A3 a benign sleep is accepted and does not lower the protected readouts (gate = 'do not get worse')", rb["accepted"] and rb["protected_after"] >= rb["protected_before"] - 1e-12,
          dict(accepted=rb["accepted"], protected=(fl(rb["protected_before"]), fl(rb["protected_after"]))), dict(accepted=True, protected_change=">=0"), "exact comparison, same validator")

    # ------------------------------------------------------------------ (B) the Lean ridge construction evaluated through the organism's carrier
    z = np.exp(1j * world.cue_codes[:24])
    g = np.conj(z[:, IU] * z[:, JU]) / math.sqrt(NPAIR)                 # readout functionals (unit): r(c) = sqrt(120) <g_c, t>
    Qm, _ = np.linalg.qr(g[:6].T)
    e_k = Qm[:, :6].T
    y = np.exp(1j * world.action_codes[[world.rule[c] for c in range(24)]])
    T0 = triple_moments(st(z[:6], y[:6])[None]) * (6.0 / NPAIR)
    R_prot0 = triad_drift(st(z[:6]), T0)[0]
    worst = dict(protected=0.0, residual=0.0, gain_bound=0.0, disp_bound=0.0)
    contraction_ok = True
    for new_c in (6, 9, 13):
        gn = g[new_c]
        innov = gn - (np.conj(e_k) @ gn) @ e_k
        E = float(np.vdot(innov, innov).real)
        target = y[new_c]
        r_new0 = triad_drift(st(z[new_c][None]), T0)[0][0] / math.sqrt(NPAIR)             # unit-cue readout <g_new, t>
        err = target / math.sqrt(NPAIR) - r_new0
        for lam in (1e-3, 0.1, 1.0, 10.0):
            gain = err / (E + lam)
            T1 = T0 + gain[:, None] * innov[None, :]
            worst["protected"] = max(worst["protected"], np.abs(triad_drift(st(z[:6]), T1)[0] - R_prot0).max())
            err1 = target / math.sqrt(NPAIR) - triad_drift(st(z[new_c][None]), T1)[0][0] / math.sqrt(NPAIR)
            worst["residual"] = max(worst["residual"], np.abs(err1 - lam / (E + lam) * err).max())
            worst["gain_bound"] = max(worst["gain_bound"], (np.abs(gain) - np.abs(err) / lam).max())          # must be <= 0
            disp = np.linalg.norm(T1 - T0, axis=1)
            worst["disp_bound"] = max(worst["disp_bound"], (disp - np.abs(err) / lam * math.sqrt(E)).max())    # must be <= 0
            contraction_ok &= bool((np.abs(err1) < np.abs(err)).all())
    # zero-innovation hostile control: propose an already-protected cue
    gn = g[3]
    innov0 = gn - (np.conj(e_k) @ gn) @ e_k
    T_noop = T0 + (0.5 * np.ones((16, 1))) * innov0[None, :]
    noop_dev = np.abs(T_noop - T0).max()
    check("B1 ridge update through triad_drift: protected readouts exactly preserved, new-cue error multiplied by lambda/(E+lambda) exactly (lambda 1e-3..10, 3 new cues)",
          worst["protected"] < 1e-11 and worst["residual"] < 1e-11, dict(protected_change=fl(worst["protected"]), residual_law_dev=fl(worst["residual"])), 0.0, "<1e-11")
    check("B2 gain bound |gain| <= |err|/lambda, update-size bound ||update - state|| <= (|err|/lambda)||innovation||, strict contraction", worst["gain_bound"] <= 1e-12 and worst["disp_bound"] <= 1e-12 and contraction_ok,
          dict(max_gain_excess=fl(worst["gain_bound"]), max_disp_excess=fl(worst["disp_bound"]), strict_contraction=contraction_ok), dict(excess="<=0", strict_contraction=True), "<=1e-12 slack")
    check("B3 hostile control: an already-protected cue has zero innovation, so the regularized update is a no-op", noop_dev < 1e-12, fl(noop_dev), 0.0, "<1e-12")

    # ------------------------------------------------------------------ (C) contrast: the organism's own unprojected dense write vs the ridge write on the same cue
    new_c = 6
    target = y[new_c]
    T_hebb = T0 + triple_moments(st(z[new_c][None], target[None])[None]) / NPAIR
    leak_hebb = np.abs(triad_drift(st(z[:6]), T_hebb)[0] - R_prot0).max() / np.abs(R_prot0).max()
    gn = g[new_c]
    innov = gn - (np.conj(e_k) @ gn) @ e_k
    E = float(np.vdot(innov, innov).real)
    lam = 0.1
    err = target / math.sqrt(NPAIR) - triad_drift(st(z[new_c][None]), T0)[0][0] / math.sqrt(NPAIR)
    T_ridge = T0 + (err / (E + lam))[:, None] * innov[None, :]
    leak_ridge = np.abs(triad_drift(st(z[:6]), T_ridge)[0] - R_prot0).max() / np.abs(R_prot0).max()
    gain_ratio = float(np.abs(err / (E + lam)).mean() * E / np.abs(err).mean())     # fraction of the error removed = E/(E+lambda)
    print(f"INFO  same new cue: unprojected Hebbian write displaces protected readouts by {leak_hebb:.3f} of their size; ridge-protected write {leak_ridge:.1e}, removing "
          f"{gain_ratio:.3f} of the new-cue error in one step (Lean E/(E+lambda) = {E / (E + lam):.3f}, E={E:.3f}, lambda={lam})")
    check("C1 the Lean ridge write buys exact protection at a quantified plasticity price: error removed = E/(E+lambda)", abs(gain_ratio - E / (E + lam)) < 1e-9 and leak_ridge < 1e-11 < leak_hebb,
          dict(leak_hebbian=fl(leak_hebb), leak_ridge=fl(leak_ridge), error_removed=fl(gain_ratio)), dict(leak_ridge=0.0, error_removed=fl(E / (E + lam))), "exact algebra on the carrier")

    n_pass = sum(c["ok"] for c in CHECKS)
    hard_fail = [c["name"] for c in CHECKS if not c["ok"] and not c.get("soft")]
    verdict = "MISMATCH" if hard_fail else "PARTIAL"
    row = dict(
        lean_module="RegularizedProtectedInnovation",
        lean_decls=["regularizedProtectedInnovationUpdate_preserves_readout", "abs_regularizedProtectedInnovationGain_le", "norm_regularizedProtectedInnovationUpdate_sub_le",
                    "addressedTargetError_after_regularizedProtectedInnovation", "regularizedProtectedInnovation_strictly_contracts", "regularizedProtectedInnovationUpdate_protectedCue_eq"],
        organism_symbols=["learners_v013_dev.V013a.slow_accuracy / _protected_set (committed-memory sleep acceptance)", "learners_v08._sleep_v08 (cold-commit sleep, exact org.T restore on reject)",
                          "learners_v012_dev.V012e (archive-validated predecessor)", "organism_w1.triad_drift / triple_moments / project_T (carrier for the ridge construction)"],
        check="V012e vs V013a on the same miniature of the v0.12 failure (committed readouts vs a distractor-flushed archive); gate accepts a benign sleep; the Lean ridge construction through "
              "the organism's carrier (exact preservation, lambda/(E+lambda) residual law, gain and update-size bounds, zero-innovation no-op)",
        verdict=verdict,
        lean_prediction="a ridge-protected write preserves every protected readout exactly, shrinks the new-cue error by exactly lambda/(||innov||^2+lambda), |gain|<=|err|/lambda",
        organism_output=f"V012e accepted the harmful sleep: committed accuracy {fl(r12['protected_before'])} -> {fl(r12['protected_after'])} (drop {fl(drop12)}); V013a rejected it: accepted={r13['accepted']}, "
                        f"org.T restored bit-exactly={r13['T_restored_exactly']}, committed accuracy {fl(r13['protected_before'])} -> {fl(r13['protected_after'])}; benign sleep accepted={rb['accepted']} "
                        f"({fl(rb['protected_before'])} -> {fl(rb['protected_after'])}); ridge construction on the carrier: protected change {fl(worst['protected'])}, residual-law dev {fl(worst['residual'])}; "
                        f"unprojected Hebbian write displaces protected readouts by {leak_hebb:.3f}",
        tolerance="exact (bit-identical T / identical validator) for the gate; 1e-11 for carrier algebra",
        test_file=os.path.basename(__file__),
        hypothesis_gaps="V013a enforces the CONCLUSION (committed readouts do not get worse across a sleep) by validate-and-roll-back at the level of decoded answers on <=8 presentations per "
                        "committed memory, not by constructing a ridge-protected write: no innovation projection, no gain cap, no lambda/(E+lambda) residual law exist in the learner. Preservation is "
                        "therefore only as good as the validation set (it checks decoded accuracy on stored presentations, not every readout) and it costs a whole rejected sleep rather than a "
                        "damped step. The Lean theorem needs an orthonormal protected family and exact linear readouts; the organism's committed memories are noisy masked presentations and its "
                        "readout is a thresholded settled answer.",
        notes="LEAN->ORGANISM EDGE (real, measured): the Lean statement that protected readouts are what a consolidation write must preserve was used as the design criterion of v0.13 "
              "('Consolidation must be judged by what it does to the PROTECTED (committed) readouts', v13/DESIGN.md). Effect: R3 worst-draw gain kept 0.783 (V012e, spent seed 73) -> 0.979 (V013a), "
              "V012e accepted dense sleeps in exactly its failing draws and V013b (same committed-memory acceptance rule as V013a) rejects every one (v13/DESIGN.md D76). Miniature reproduced here: "
              "committed accuracy %.3f -> %.3f after a V012e-accepted sleep vs unchanged under V013a. "
              "Honest limit: the theorem is cited as motivation; the implemented mechanism (acceptance test) is not derived from it, and the ridge-protected write itself remains an unbuilt "
              "option whose price (error removed per step = E/(E+lambda)) is computed in C1. %d/%d sub-checks pass; runtime %.1fs." % (r12["protected_before"], r12["protected_after"], n_pass, len(CHECKS), time.time() - t0),
    )
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"rows_{row['lean_module']}.json"), "w") as _fh:   # read by ../run_all.py
        json.dump([row], _fh, indent=1)
    print(json.dumps(row))
    return 0


if __name__ == "__main__":
    sys.exit(main())
