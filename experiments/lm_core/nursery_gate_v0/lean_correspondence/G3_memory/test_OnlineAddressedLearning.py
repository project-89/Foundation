#!/usr/bin/env python3
"""Lean <-> organism correspondence: Foundation/Rung0_Substrate/OnlineAddressedLearning.lean

Lean statements (delta rule  w' = w + eta (y - <w,c>) c ,  err(w) = y - <w,c>):
  addressedTargetError_after_delta      : err' = (1 - eta <c,c>) err                (exact one-step law; unit cue: 1 - eta)
  addressedDelta_unit_nonexpansive      : 0 <= eta <= 2  =>  |err'| <= |err|
  addressedDelta_unit_strictly_contracts: 0 < eta < 2 and err != 0  =>  |err'| < |err|
  addressedDelta_unit_exact_correction  : eta = 1  =>  <w',c> = y
  addressedDelta_unit_expands_of_two_lt : eta > 2 and err != 0  =>  |err'| > |err|        (hostile witness: the upper fence is real)
  addressedDelta_zero_rate              : eta = 0 => w' = w
  addressedDelta_collateral_displacement: <w',d> - <w,d> = (eta err) <c,d> ;  orthogonal readouts are preserved exactly

Organism code under test (CALLED):
  (a) learners_w1.RewardSegEP.depress  -- the failure rule C_hl <- (1 - rho) C_hl IS a delta update toward target 0 with eta = rho on the
      register's output couplings (unit cue per coordinate): exact multiplier (1 - rho), contraction iff 0 <= rho <= 2.
  (b) the dense carrier (organism_w1.triple_moments write, triad_drift read) hosts the Lean delta rule exactly (collateral law, orthogonal
      preservation, error multiplier) -- a statement about the organism's read/write algebra, not about what its learner runs.
  (c) the learner's ACTUAL register write learners_2s.TwoSystemEP.write (EP contrast, step eta = lr.eta = 0.05): is it the delta rule?
      (eta = 0 is a no-op; per-write error contraction vs eta; does the increment vanish at zero error?)
Seeds >= 101; all registers are real learner registers carved with crm_key.
Run:  python test_OnlineAddressedLearning.py   (exit 0 whenever the run completes, nonzero on a crash; verdicts are compared by ../run_all.py; last stdout line = JSON row)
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
from organism_w1 import IU, JU, P, L, triad_drift, triple_moments  # noqa: E402
import gate_v013 as G13  # noqa: E402
import learners_v010_dev as V  # noqa: E402
import learners_v08 as LV  # noqa: E402
from learners_2s import organ_off  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

N_BODY, NPAIR = 64, 120


def st(zz, yy=None):
    w = np.zeros(zz.shape[:-1] + (N_BODY,), complex)
    w[..., P] = zz
    if yy is not None:
        w[..., L] = yy
    return w


def register_run(seed, eta, n_writes=6, n_read=24, probe=False):
    """Carve register 0 for cue 0 of world(seed) with the learner's crm_key, then apply n_writes real EP writes toward the rewarded action
    with step lr.eta = eta.  Returns the target mouth-score after each write (mean over n_read settles) and |dC| per write."""
    org, lr = G13.build(G13.CAND, "native", seed, 0)
    lr.eta = eta
    world = make_bandit_world(seed)
    codes = world.action_codes
    regs = lr._regs(org)
    lr.last_use = np.zeros(len(regs), int)
    Bn = lr.reps
    full = np.ones((1, 16), bool)
    a = int(world.rule[0])
    cb, mb = np.repeat(world.cue_codes[0][None, :], Bn, 0), np.repeat(full, Bn, 0)
    mu = lr.engage(org, regs, 0)

    def score(k):
        cbn, mbn = np.repeat(world.cue_codes[0][None, :], n_read, 0), np.repeat(full, n_read, 0)
        r = np.random.default_rng(5000 + k)
        with organ_off(org):
            fin, _ = V.langevin(ow.init_state(r, n_read, org.N), org, r, org.phys.query_steps, cbn, mbn, mu_extra=mu)
        return float(LV._mouth_scores(fin, codes).mean(0)[a])

    r = np.random.default_rng(1)
    with organ_off(org):
        free, _ = V.langevin(ow.init_state(r, Bn, org.N), org, r, V.STEPS, cb, mb, mu_extra=mu)
        lr.n_acc[0] = 0
        lr.crm_key(org, free, regs[0], 0)
    lr.carved[0] = True
    s, dn = [score(0)], []
    for k in range(n_writes):
        r2 = np.random.default_rng(100 + k)
        with organ_off(org):
            free, _ = V.langevin(ow.init_state(r2, Bn, org.N), org, r2, V.STEPS, cb, mb, mu_extra=mu)
            org.rng = np.random.default_rng(900 + k)
            C0 = org.C.copy()
            lr.write(org, free, regs[0], cb, mb, codes[a], +1.0, mu)
            dn.append(float(np.linalg.norm(org.C - C0)))
        s.append(score(k + 1))
    extra = {}
    if probe:                                                           # converged register: increment toward the SAME (correct) target vs a WRONG target
        for tag, act in (("same", a), ("wrong", (a + 2) % 4)):
            r3 = np.random.default_rng(777)
            with organ_off(org):
                free, _ = V.langevin(ow.init_state(r3, Bn, org.N), org, r3, V.STEPS, cb, mb, mu_extra=mu)
                org.rng = np.random.default_rng(778)
                C0 = org.C.copy()
                lr.write(org, free, regs[0], cb, mb, codes[act], +1.0, mu)
                extra[tag] = float(np.linalg.norm(org.C - C0))
                org.C = C0                                             # undo, so 'wrong' is measured from the same converged state
    return np.array(s), np.array(dn), extra


def flip_vs_fresh(seed, eta=0.05, n_conv=8, n_flip=12, n_read=24):
    """History dependence of the register write.  FRESH: carve a register and write toward action b.  FLIP: carve, converge on action a (n_conv writes), then write toward
    b != a.  A delta rule's error multiplier depends only on the CURRENT error (1 - score_b, ~0.88 in both cases), so both curves should coincide."""
    def setup():
        org, lr = G13.build(G13.CAND, "native", seed, 0)
        lr.eta = eta
        world = make_bandit_world(seed)
        regs = lr._regs(org)
        lr.last_use = np.zeros(len(regs), int)
        Bn = lr.reps
        full = np.ones((1, 16), bool)
        a = int(world.rule[0]); b = (a + 2) % 4
        cb, mb = np.repeat(world.cue_codes[0][None, :], Bn, 0), np.repeat(full, Bn, 0)
        mu = lr.engage(org, regs, 0)
        r = np.random.default_rng(1)
        with organ_off(org):
            free, _ = V.langevin(ow.init_state(r, Bn, org.N), org, r, V.STEPS, cb, mb, mu_extra=mu)
            lr.n_acc[0] = 0
            lr.crm_key(org, free, regs[0], 0)
        lr.carved[0] = True
        return org, lr, world, regs, Bn, full, a, b, cb, mb, mu

    def score(org, world, full, mu, k, a, b):
        cbn, mbn = np.repeat(world.cue_codes[0][None, :], n_read, 0), np.repeat(full, n_read, 0)
        r = np.random.default_rng(5000 + k)
        with organ_off(org):
            fin, _ = V.langevin(ow.init_state(r, n_read, org.N), org, r, org.phys.query_steps, cbn, mbn, mu_extra=mu)
        s_ = LV._mouth_scores(fin, world.action_codes).mean(0)
        return float(s_[a]), float(s_[b])

    def write(org, lr, world, regs, Bn, cb, mb, mu, act, k):
        r2 = np.random.default_rng(300 + k)
        with organ_off(org):
            free, _ = V.langevin(ow.init_state(r2, Bn, org.N), org, r2, V.STEPS, cb, mb, mu_extra=mu)
            org.rng = np.random.default_rng(1900 + k)
            lr.write(org, free, regs[0], cb, mb, world.action_codes[act], +1.0, mu)

    org, lr, world, regs, Bn, full, a, b, cb, mb, mu = setup()               # FRESH
    fresh = [score(org, world, full, mu, 0, a, b)[1]]
    for k in range(n_flip):
        write(org, lr, world, regs, Bn, cb, mb, mu, b, k)
        fresh.append(score(org, world, full, mu, k + 1, a, b)[1])
    org, lr, world, regs, Bn, full, a, b, cb, mb, mu = setup()               # FLIP
    for k in range(n_conv):
        write(org, lr, world, regs, Bn, cb, mb, mu, a, 100 + k)
    flip = [score(org, world, full, mu, 100, a, b)]
    for k in range(n_flip):
        write(org, lr, world, regs, Bn, cb, mb, mu, b, k)
        flip.append(score(org, world, full, mu, 200 + k, a, b))
    return np.array(fresh), np.array(flip)


def main():
    t0 = time.time()
    rng = np.random.default_rng(20261023)
    world = make_bandit_world(101)

    # ------------------------------------------------------------------ (a) depress == delta rule toward 0 with eta = rho (exact)
    org, lr = G13.build(G13.CAND, "native", 101, 0)
    regs = lr._regs(org)
    lr.carved[3] = True
    org.C = org.C.copy()
    # populate the register's output couplings with random Hermitian content (a learned map), then apply the learner's own depress()
    Lx = np.arange(16, 32)
    rows = regs[3]
    blk = rng.standard_normal((len(rows), 16)) + 1j * rng.standard_normal((len(rows), 16))
    org.C[np.ix_(rows, Lx)] = blk
    org.C[np.ix_(Lx, rows)] = np.conj(blk).T
    base = org.C.copy()
    dirs = rng.standard_normal((6, len(rows), 16)) + 1j * rng.standard_normal((6, len(rows), 16))
    mult_err, rows_out = 0.0, {}
    for rho in (0.0, 0.25, 0.5, 1.0, 1.5, 2.0, 2.5):
        org.C = base.copy()
        lr.rho = rho
        lr.depress(org, rows, np.zeros((1, org.N), complex))              # the learner's own failure rule (free state only used when rho_T != 0)
        for d in dirs:
            r0 = np.real(np.sum(np.conj(d) * base[np.ix_(rows, Lx)]))        # readout <C_hl, d> before
            r1 = np.real(np.sum(np.conj(d) * org.C[np.ix_(rows, Lx)]))       # ... after
            mult_err = max(mult_err, abs(r1 - (1.0 - rho) * r0))
        e0, e1 = np.linalg.norm(base[np.ix_(rows, Lx)]), np.linalg.norm(org.C[np.ix_(rows, Lx)])
        rows_out[rho] = round(float(e1 / e0), 6)
    check("O1 depress() is the Lean delta rule toward target 0: output-coupling readout multiplied by exactly (1 - rho) for rho in {0..2.5}", mult_err < 1e-12,
          dict(max_dev=fl(mult_err), norm_ratio=rows_out), dict(norm_ratio={r: abs(1 - r) for r in rows_out}), "<1e-12")
    fence_ok = all((rows_out[r] <= 1.0 + 1e-12) == (r <= 2.0) for r in rows_out) and rows_out[2.5] > 1.0
    check("O2 step-size fence: |1 - rho| <= 1 exactly for rho in [0,2]; rho = 2.5 expands (addressedDelta_unit_expands_of_two_lt)", fence_ok,
          dict(norm_ratio=rows_out), dict(contract="rho<=2", expand="rho>2"), "exact; the organism's rho = 0.5 sits inside the fence")

    # ------------------------------------------------------------------ eta = 0 no-op (addressedDelta_zero_rate) with the real EP write
    s0, dn0, _ = register_run(101, 0.0, n_writes=2, n_read=8)
    check("O3 addressedDelta_zero_rate: with lr.eta = 0 the real EP write leaves the coupling bit-identical", max(dn0) == 0.0, [fl(x) for x in dn0], [0.0, 0.0], "exactly 0.0")

    # ------------------------------------------------------------------ (b) the carrier hosts the delta rule exactly
    z = np.exp(1j * world.cue_codes[:24])
    phi = z[:, IU] * z[:, JU]
    gram = np.conj(phi) @ phi.T / NPAIR                                   # Hermitian Gram of unit cues
    y = np.exp(1j * world.action_codes[[world.rule[c] for c in range(24)]])
    T = triple_moments(st(z[:6], y[:6])[None]) * (6.0 / NPAIR)            # prior memory of cues 0..5
    worst_mult, worst_coll, worst_orth = 0.0, 0.0, 0.0
    for eta in (0.25, 0.5, 1.0, 1.5, 2.0, 2.5):
        for c in range(6, 14):
            d = (c + 3) % 24
            r_c = triad_drift(st(z[c][None]), T)[0][0]
            err = y[c] - r_c                                              # error of every output unit at cue c (organism read path)
            dT = eta * triple_moments(st(z[c][None], err[None])[None]) / NPAIR            # delta write: eta * err (x) conj(phi_c)/N  (organism's Hebbian statistic of (z_c, err))
            T2 = T + dT
            r_c2 = triad_drift(st(z[c][None]), T2)[0][0]
            worst_mult = max(worst_mult, np.abs((y[c] - r_c2) - (1.0 - eta) * err).max())           # err' = (1 - eta <c,c>) err, <c,c> = 1
            r_d = triad_drift(st(z[d][None]), T)[0][0]
            r_d2 = triad_drift(st(z[d][None]), T2)[0][0]
            worst_coll = max(worst_coll, np.abs((r_d2 - r_d) - eta * err * gram[c, d]).max())     # collateral displacement = (eta err) <c,d>
    z8 = np.exp(2j * np.pi * np.outer(np.arange(8), np.arange(16)) / 16)
    phi8 = z8[:, IU] * z8[:, JU]
    T8 = triple_moments(st(z8[:4], y[:4])[None]) * (4.0 / NPAIR)
    for c in range(4, 8):
        err = y[c] - triad_drift(st(z8[c][None]), T8)[0][0]
        T82 = T8 + 0.7 * triple_moments(st(z8[c][None], err[None])[None]) / NPAIR
        for d in range(8):
            if d != c:
                worst_orth = max(worst_orth, np.abs(triad_drift(st(z8[d][None]), T82)[0][0] - triad_drift(st(z8[d][None]), T8)[0][0]).max())
    check("O4 carrier hosts the delta rule: error multiplier (1 - eta) exact for eta in {0.25..2.5}, eta=1 exact correction, collateral = (eta err)<c,d>",
          worst_mult < 1e-11 and worst_coll < 1e-11, dict(mult=fl(worst_mult), collateral=fl(worst_coll)), 0.0, "<1e-11 (error read from the organism's own triad_drift; write built with triple_moments)")
    check("O5 orthogonal readouts (8 Fourier pair-feature cues) are preserved exactly by a delta write", worst_orth < 1e-12, fl(worst_orth), 0.0, "<1e-12")

    # ------------------------------------------------------------------ (c) the learner's EP register write vs the delta-rule predictions
    etas = (0.025, 0.05, 0.1)
    seeds = (101, 102, 103, 104)
    curves, dns = {}, {}
    for eta in etas:
        runs = [register_run(sd, eta, n_writes=5, n_read=24) for sd in seeds]
        curves[eta] = np.mean([r_[0] for r_ in runs], axis=0)
        dns[eta] = np.mean([r_[1] for r_ in runs], axis=0)
    contr = {}
    for eta, S in curves.items():
        e = 1.0 - S
        ratios = e[1:] / np.maximum(e[:-1], 1e-9)
        contr[eta] = dict(score=[round(float(x), 3) for x in S], gm_ratio=float(np.exp(np.mean(np.log(np.maximum(ratios[:4], 1e-9))))), ratios=[round(float(x), 3) for x in ratios])
    gm = [contr[e]["gm_ratio"] for e in etas]
    print("INFO  EP register write, mean over 4 seeds: " + "; ".join(f"eta={e}: score {contr[e]['score']} gm error ratio {contr[e]['gm_ratio']:.3f}" for e in etas))
    check("O6 the EP register write contracts the addressed error at every eta > 0 and contracts faster for larger eta (qualitative delta-rule behaviour)",
          all(g < 1.0 for g in gm) and gm[0] > gm[1] > gm[2], dict(gm_error_ratio={e: round(contr[e]['gm_ratio'], 3) for e in etas}), dict(order="<1, decreasing in eta"),
          "statistical: 4 seeds x 24 settles per score; ratios averaged over the first 4 writes")
    slope = [(1.0 - g) / e for g, e in zip(gm, etas)]
    spread = max(slope) / min(slope)
    check("O7 (1 - ratio)/eta is not exactly constant (delta rule: 1 - eta <c,c> with fixed <c,c>): kappa_eff drifts with eta/score -> the EP write is delta-LIKE, not the delta rule",
          spread > 1.1, dict(kappa_eff=[round(k, 2) for k in slope], max_over_min=round(spread, 2)), "Lean: constant (=<c,c>)", "descriptive", soft=True)
    # increment vs error: delta rule is proportional (log-log slope 1)
    e_before = np.concatenate([1.0 - curves[0.05][:-1]])
    dn = dns[0.05]
    ok_ = (e_before > 0.02) & (dn > 0)
    p_slope = float(np.polyfit(np.log(e_before[ok_]), np.log(dn[ok_]), 1)[0])
    print(f"INFO  eta=0.05: increment |dC| vs pre-write error: log-log slope {p_slope:.2f} (delta rule 1.0); |dC| = {np.round(dn, 3).tolist()}, error = {np.round(e_before, 3).tolist()}")
    check("O8a the EP increment shrinks with the remaining error (slope within [0.4, 1.3] of the delta-rule value 1)", 0.4 <= p_slope <= 1.3, fl(p_slope), "1.0 (delta rule)",
          "descriptive; 4 seeds, 5 writes", soft=True)
    pr = [register_run(sd, 0.05, n_writes=8, n_read=8, probe=True)[2] for sd in (101, 102)]
    same, wrong = np.mean([p_["same"] for p_ in pr]), np.mean([p_["wrong"] for p_ in pr])
    print(f"INFO  converged register (8 writes): |dC| of one more write toward the SAME correct target {same:.4f} vs a WRONG target {wrong:.4f} (ratio {same / wrong:.2f}); error-proportional delta rule: ratio ~0.1")
    check("O8b increments are NOT a function of the target error alone: a wrong-target write on a converged register is far smaller than error-proportionality predicts (susceptibility/lock dependence)",
          wrong < 0.5 * dns[0.05][0], dict(wrong=fl(wrong), same=fl(same), first_write=fl(dns[0.05][0])), "delta rule: wrong ~ first write", "descriptive", soft=True)
    # hostile witness: does a large step expand the error? (Lean: eta > 2 <c,c> expands)
    big = [register_run(sd, 0.8, n_writes=3, n_read=24)[0] for sd in (101, 102)]
    big = np.mean(big, axis=0)
    no_expand = bool(np.all(np.diff(big) > -0.02)) and big[1] > big[0]
    print(f"INFO  eta=0.8 (16x the organism's step; kappa_eff~4 puts the linear-law fence 2/kappa near 0.5): score {np.round(big, 3).tolist()}")
    check("O9 hostile witness: at 16x the organism's step the error does NOT expand or oscillate (the write saturates; Lean's linear delta rule would flip sign beyond 2/<c,c>)",
          no_expand, dict(score=[round(float(x), 3) for x in big]), "Lean (linear): expansion for eta > 2/<c,c>", "descriptive; the organism's response is bounded (SL amplitude, entry_cap, mouth in [0,1])", soft=True)

    # history dependence: overturning an established association vs learning the same target from scratch
    fl_fresh, fl_flip = zip(*[flip_vs_fresh(sd) for sd in (101, 102)])
    fresh_m, flip_m = np.mean(fl_fresh, axis=0), np.mean(fl_flip, axis=0)               # fresh: score_b per write; flip: (score_a, score_b)
    k_fresh = next((k for k, v in enumerate(fresh_m) if v >= 0.5), None)
    k_flip = next((k for k, (sa, sb) in enumerate(flip_m) if sb >= 0.5 and sb > sa), None)
    first4 = [float((1.0 - flip_m[k + 1][1]) / max(1.0 - flip_m[k][1], 1e-9)) for k in range(4)]
    print(f"INFO  history dependence (eta=0.05, mean of 2 seeds): learning b from scratch reaches score_b >= 0.5 after {k_fresh} writes; overturning a converged a->b association "
          f"takes {k_flip} writes; error ratios of the first 4 overturning writes {np.round(first4, 3).tolist()} (delta rule: ~0.77 each, same as from scratch)")
    check("O10 the EP register write is history dependent: overturning a converged association takes >= 2x the writes of learning the same target from scratch (a delta rule's error "
          "multiplier depends only on the current error, so the two would coincide)", k_fresh is not None and k_flip is not None and k_flip >= 2 * k_fresh,
          dict(writes_from_scratch=k_fresh, writes_to_overturn=k_flip, first4_error_ratios=[round(float(x), 3) for x in first4]), dict(delta_rule="equal"),
          "descriptive; 2 seeds x 24 settles per point; explains why v0.10 R5 needed supersede/clear-and-rewrite machinery", soft=True)

    ratio_str = "{" + ", ".join("%s: %.3f" % (e, contr[e]["gm_ratio"]) for e in etas) + "}"
    n_pass = sum(c["ok"] for c in CHECKS)
    hard_fail = [c["name"] for c in CHECKS if not c["ok"] and not c.get("soft")]
    verdict = "MISMATCH" if hard_fail else "PARTIAL"
    row = dict(
        lean_module="OnlineAddressedLearning",
        lean_decls=["addressedTargetError_after_delta", "addressedDelta_unit_nonexpansive", "addressedDelta_unit_strictly_contracts", "addressedDelta_unit_exact_correction",
                    "addressedDelta_unit_expands_of_two_lt", "addressedDelta_zero_rate", "addressedDelta_collateral_displacement", "addressedDelta_preserves_orthogonal_readout"],
        organism_symbols=["learners_w1.RewardSegEP.depress", "learners_2s.TwoSystemEP.write (EP contrast, lr.eta)", "learners_w1.RewardSegEP.crm_key",
                          "organism_w1.triple_moments / triad_drift", "gate_v013.build -> V013d"],
        check="depress() as an exact delta rule to target 0 (multiplier 1-rho, fence rho<=2); eta=0 no-op of the real EP write; dense carrier hosts the delta rule exactly; the real EP register "
              "write vs the delta-rule predictions (contraction, eta scaling, zero-error behaviour)",
        verdict=verdict,
        lean_prediction="err' = (1 - eta<c,c>) err exactly; non-expansive iff eta in [0,2]; eta=1 exact; eta>2 expands; collateral = eta*err*<c,d>; zero rate = no-op; zero error = zero update",
        organism_output=f"depress: max deviation from (1-rho) {fl(mult_err)}, norm ratios {rows_out}; EP eta=0: dC {dn0}; carrier delta algebra mult/collateral {fl(worst_mult)}/{fl(worst_coll)}, orthogonal {fl(worst_orth)}; "
                        f"EP write error ratios per eta {ratio_str}, kappa_eff {[round(k, 2) for k in slope]}; increment-vs-error slope {p_slope:.2f}; "
                        f"converged-register write same/wrong = {same:.3f}/{wrong:.3f}; no expansion at 16x eta: {no_expand}; overturn vs scratch: {k_flip} vs {k_fresh} writes "
                        f"(first-4 error ratios {[round(x, 2) for x in first4]})",
        tolerance="exact/1e-12 for algebra (depress, carrier); statistical for the EP write (4 seeds x 24 settles for O6-O8a, 2 seeds for O8b/O9/O10; qualitative ordering only)",
        test_file=os.path.basename(__file__),
        hypothesis_gaps=("The only exact delta rules the organism runs are depress() (target 0) and, trivially, the carrier's read/write algebra. The learner's EP write is a reward-gated SYMMETRIC "
                         "contrast (NullBroadcast), i.e. covariance learning: it contracts the addressed error geometrically and its increments are proportional to the remaining error along the approach "
                         f"(log-log slope {p_slope:.2f}), but with a state-dependent effective gain (kappa_eff {min(slope):.1f}-{max(slope):.1f}, drifting with eta and the score) and the increment on a "
                         f"converged register is the same small size for a correct and a wrong target ({same:.3f} vs {wrong:.3f}, about {dns[0.05][0] / max(same, 1e-9):.0f}x below the first write): it tracks "
                         "lock-in, not target error. The 'eta in (0,2) contraction fence' has no observable analogue in lr.eta: even at 16x the organism's step the error does not expand (O9) because the "
                         "response saturates (SL amplitude, entry_cap, bounded mouth score); the proven fence is a statement about a LINEAR readout. Correction speed is history dependent (O10): the delta "
                         f"rule's error multiplier depends only on the current error, the organism needed {k_flip} writes to overturn a converged association vs {k_fresh} to learn the target from scratch "
                         f"(first four overturning error ratios {[round(x, 2) for x in first4]}, delta rule ~0.77), a lock-in barrier the linear law does not contain. "
                         "Unit-cue normalisation <c,c>=1 is not a property of the register's key coordinates."),
        notes=f"Edge worth keeping: the organism's failure depression is literally Lean's delta rule at eta=rho=0.5 (inside the proven safe interval). The write rule is not; the Lean law explains "
              f"its qualitative behaviour (monotone contraction in eta) but gives no quantitative prediction without kappa_eff, and it cannot see the lock-in barrier (O10) that the v0.10 revision "
              f"machinery (supersede, clear-and-rewrite, verified writes) exists to get around. {n_pass}/{len(CHECKS)} sub-checks pass; runtime {time.time() - t0:.1f}s.",
    )
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"rows_{row['lean_module']}.json"), "w") as _fh:   # read by ../run_all.py
        json.dump([row], _fh, indent=1)
    print(json.dumps(row))
    return 0


if __name__ == "__main__":
    sys.exit(main())
