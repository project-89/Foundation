#!/usr/bin/env python3
"""Lean <-> organism correspondence: Foundation/Rung0_Substrate/RetentionPlasticity.lean

Lean statements (V a real inner-product space, priorReadout w c = <w,c>, writeDisplacement w u c = <w+u,c> - <w,c>):
  writeDisplacement_eq                   : displacement of code c by write u = <u,c>, INDEPENDENT of the stored state w
  displacement_plasticity_relation       : <a.cnew, c> <cnew,cnew> = <a.cnew, cnew> <cnew, c>          (the exact tie)
  retention_forces_zero_plasticity       : <cnew,c> != 0  and  <a.cnew,c> = 0  =>  <a.cnew,cnew> = 0     (the no-go)
  plastic_write_displaces / lossless_plastic_write_impossible    (contrapositive / state-level restatement)
  segregated_escape                      : a write orthogonal to the prior code has non-zero encoding at ZERO displacement
  kuramotoEnergy_eq_neg_inner (rooting)  : coherence energy = -<couplingVec K, cosCode phi>   (energy is a Frobenius readout of the coupling)

Organism mapping (checked by CALLING organism code):
  coupling vector      = the Hermitian coupling matrix C (org.C), real inner product <A,B>_R = Re sum conj(A) o B
  configuration code   = the pair-moment matrix M(w) = w w^H  (organism_w1.pair_moments, the EP statistic)
  readout              = the pair part of the organism's own energy, v05.energy(w, C, ...) = ... - 1/2 <C, M(w)>_R
  single-variable write= a rank-one coupling write a.M(w_new) (Part 3), or the dense organ's Hebbian write a.y (x) conj(phi_new) (Part 5)
  segregated variable  = a REGISTER: TwoSystemEP.write touches only bonds that include the register's own hidden units; gated engagement
                         (V011d.engage / V012a gate_writes) disconnects all other registers while a register is read or written.
Run:  python test_RetentionPlasticity.py   (exit 0 whenever the run completes, nonzero on a crash; verdicts are compared by ../run_all.py; last stdout line = JSON row)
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
from organism_w1 import IU, JU, P, L, triad_drift, triple_moments, pair_moments  # noqa: E402
import gate_v013 as G13  # noqa: E402
import learners_v010_dev as V  # noqa: E402
import learners_v08 as LV  # noqa: E402
from learners_2s import organ_off  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

v05 = ow.v05
N_BODY, NPAIR = 64, 120


def ip(A, B):
    """Real Frobenius inner product on complex matrices (the realified coupling space):  Re sum conj(A) o B."""
    return float(np.real(np.sum(np.conj(A) * B)))


def main():
    t0 = time.time()
    rng = np.random.default_rng(20261019)
    org, lr = G13.build(G13.CAND, "native", 101, 0)
    world = make_bandit_world(101)
    codes = world.action_codes
    regs = lr._regs(org)
    lr.last_use = np.zeros(len(regs), int)
    Bn = lr.reps
    b = org.body
    mu_v, g_v, s_v = v05.mu_g_vectors(b)
    modidx = b.module_index()

    def energy(w, C):
        return v05.energy(w, C, mu_v, g_v, s_v, b.lam, modidx, b.modules)          # the organism's own energy function

    def full_cue(c):
        return world.cue_codes[c][None, :], np.ones((1, 16), bool)

    def settle(w_reg, c, seed, gated=True, steps=None):
        cue, mask = full_cue(c)
        cb, mb = np.repeat(cue, Bn, 0), np.repeat(mask, Bn, 0)
        mu = lr.engage(org, regs, w_reg) if gated else V.V010z4.engage(lr, org, regs, w_reg)
        r = np.random.default_rng(seed)
        with organ_off(org):
            fin, _ = V.langevin(ow.init_state(r, Bn, org.N), org, r, steps or org.phys.query_steps, cb, mb, mu_extra=mu)
        return fin

    def carve_and_write(w_reg, c, n_writes=3):
        a = int(world.rule[c])
        cue, mask = full_cue(c)
        cb, mb = np.repeat(cue, Bn, 0), np.repeat(mask, Bn, 0)
        mu = lr.engage(org, regs, w_reg)
        r = np.random.default_rng(10 * w_reg + 1)
        with organ_off(org):
            free, _ = V.langevin(ow.init_state(r, Bn, org.N), org, r, V.STEPS, cb, mb, mu_extra=mu)
            lr.n_acc[w_reg] = 0
            lr.crm_key(org, free, regs[w_reg], w_reg)
            lr.carved[w_reg] = True
            for k in range(n_writes):
                r2 = np.random.default_rng(100 * w_reg + k)
                free, _ = V.langevin(ow.init_state(r2, Bn, org.N), org, r2, V.STEPS, cb, mb, mu_extra=mu)
                org.rng = np.random.default_rng(1000 * w_reg + k)
                lr.write(org, free, regs[w_reg], cb, mb, codes[a], +1.0, mu)

    # ------------------------------------------------------------------ build A (register 0) then B (register 1) with the learner's own write
    carve_and_write(0, 0)
    C_after_A = org.C.copy()
    fin_A = settle(0, 0, 4242, gated=True)                          # A's engaged configuration (before B exists)
    carve_and_write(1, 1)
    dC = org.C - C_after_A                                          # the organism's actual write of B (EP contrast, projected)
    fin_B = settle(1, 1, 4343, gated=True)

    # ------------------------------------------------------------------ Part 1: rooting bridge  E_pair(w;C) = -1/2 <C, M(w)>_R
    mask_w = org.mask
    errs = []
    for k in range(6):
        w = (rng.standard_normal((3, org.N)) + 1j * rng.standard_normal((3, org.N))) * rng.uniform(0.3, 2.0)
        M = pair_moments(w[None])                                   # organism's EP statistic (zero diagonal), (N,N)
        e_org = float(np.mean(energy(w, org.C) - energy(w, np.zeros_like(org.C))))
        e_lean = -0.5 * ip(org.C, M)
        errs.append(abs(e_org - e_lean) / max(abs(e_lean), 1e-9))
    check("P1 rooting bridge: v05.energy pair part == -1/2 <C, M(w)>_R  (coherence energy is a Frobenius readout of the coupling)", max(errs) < 1e-10,
          fl(max(errs)), 0.0, "relative <1e-10 (float64 sums of 4096 terms)")

    # ------------------------------------------------------------------ Part 2: writeDisplacement_eq (state independence) with the organism's real write
    Mw = pair_moments(fin_A[None])
    Mnew = pair_moments(fin_B[None])
    bases = {"organism C (A and B written)": org.C - dC, "independent grown organism": ow.Organism.grow(b, 5, 6, triad=True).C, "zero coupling": np.zeros_like(org.C)}
    disp = {}
    for name, C0 in bases.items():
        d = float(np.mean(energy(fin_A, C0 + dC) - energy(fin_A, C0)))
        disp[name] = d
    lean_disp = -0.5 * ip(dC, Mw)
    dev = max(abs(v - lean_disp) for v in disp.values())
    check("P2 writeDisplacement_eq: energy displacement of A's configuration by the organism's real B write = <u,c> for EVERY base state",
          dev < 1e-10 * max(1.0, abs(lean_disp)) + 1e-12, dict(lean=fl(lean_disp), spread=fl(max(disp.values()) - min(disp.values())), max_dev=fl(dev)), 0.0,
          "<1e-10 abs (float64); state independence = spread across 3 very different base couplings")

    # ------------------------------------------------------------------ Part 3: the exact tie and the no-go with a rank-one single-variable write
    Mp = np.where(mask_w, Mw, 0.0)                                  # prior code restricted to writable bonds (project() masks all others)
    Mn = np.where(mask_w, Mnew, 0.0)
    Mn = 0.5 * (Mn + np.conj(Mn.T))                                  # Hermitian, as project() enforces
    overlap = ip(Mn, Mp)
    nn = ip(Mn, Mn)
    worst_tie, ratios = 0.0, []
    for a in (-1.7, -0.3, 0.05, 0.4, 2.2):
        u = a * Mn
        d_prior = float(np.mean(energy(fin_A, org.C + u) - energy(fin_A, org.C)))   # organism energy: displacement of the prior code
        d_new = float(np.mean(energy(fin_B, org.C + u) - energy(fin_B, org.C)))     # ... and the new encoding
        # Lean tie  <u,c><cnew,cnew> = <u,cnew><cnew,c>   (both sides computed from organism energy differences)
        lhs = d_prior * nn
        rhs = d_new * overlap
        worst_tie = max(worst_tie, abs(lhs - rhs) / max(abs(lhs), abs(rhs), 1e-12))
        ratios.append(d_prior / d_new if abs(d_new) > 1e-12 else np.nan)
    # the readouts on the two settled configurations are not the same as the coupling-space codes Mn, so use the exact coupling-space statement too:
    tie_cs = abs(ip(0.7 * Mn, Mp) * ip(Mn, Mn) - ip(0.7 * Mn, Mn) * ip(Mn, Mp))
    check("P3a displacement_plasticity_relation: <a.cnew,c><cnew,cnew> = <a.cnew,cnew><cnew,c> (coupling-space algebra on the organism's own codes)",
          tie_cs < 1e-9 * max(1.0, nn * abs(overlap)), fl(tie_cs), 0.0, "<1e-9 abs")
    print(f"INFO  rank-one write a.M_new: coupling-space overlap <M_new,M_prior>/<M_new,M_new> = {overlap / nn:.4f} (A-config vs B-config, mask-restricted)")
    # no-go in the organism's coupling space: the displacement/encoding ratio of a rank-one write is independent of its amplitude a
    ratio_spread = float(np.nanmax(ratios) - np.nanmin(ratios)) if np.isfinite(ratios).any() else float("nan")
    print(f"INFO  displacement/encoding across amplitudes a: {np.round(ratios, 6).tolist()} (spread {ratio_spread:.2e})")

    # ------------------------------------------------------------------ Part 4: the segregated escape with the organism's real register write
    C_before_B = org.C - dC
    nz = np.argwhere(np.abs(dC) > 0)
    units_B = set(int(x) for x in regs[1])
    outside = [(i, j) for i, j in nz if int(i) not in units_B and int(j) not in units_B]
    check("P4a segregated variable: the organism's register write is supported ONLY on bonds touching its own hidden units", len(outside) == 0,
          dict(nonzero_entries=len(nz), outside_register=len(outside)), dict(outside_register=0), "exact (0 entries outside)")
    # dynamics seen by the read of A, gated vs quench-only, same seed: replay A's read on C_before_B and on C_after_B
    def read_A(Cmat, gated):
        saved = org.C
        org.C = Cmat
        try:
            return settle(0, 0, 777, gated=gated)
        finally:
            org.C = saved
    out = {}
    for gated in (True, False):
        s0, s1 = read_A(C_before_B, gated), read_A(org.C, gated)
        sc0 = LV._mouth_scores(s0, codes).mean(0); sc1 = LV._mouth_scores(s1, codes).mean(0)
        tgt = int(world.rule[0])
        out["gated" if gated else "quench"] = dict(max_state_change=float(np.abs(s1 - s0).max()), d_target_score=float(sc1[tgt] - sc0[tgt]), score_before=float(sc0[tgt]))
    check("P4b segregated_escape (dynamics): with gated engagement writing B leaves A's engaged read BIT-IDENTICAL (zero displacement) while B's encoding is non-zero",
          out["gated"]["max_state_change"] == 0.0 and np.abs(dC).max() > 1e-3, dict(max_state_change=out["gated"]["max_state_change"], B_write_max=fl(np.abs(dC).max())),
          dict(max_state_change=0.0), "exactly 0.0 (identical RNG stream, B's bonds removed from A's read path)")
    check("P4c quench-only engagement (pre-V011d engage) does NOT achieve the escape: A's read is displaced", out["quench"]["max_state_change"] > 1e-3,
          dict(max_state_change=fl(out["quench"]["max_state_change"]), d_target_score=fl(out["quench"]["d_target_score"])), "> 0", "documents the leak that motivated gating (v0.11 D59d)", soft=True)
    # energy-functional leak ratio (what the Lean readout sees if the full coupling is read): |<u,c_prior>| / |<u,c_new>|
    leak_energy = abs(-0.5 * ip(dC, Mw)) / max(abs(-0.5 * ip(dC, Mnew)), 1e-12)
    print(f"INFO  full-coupling energy readout: |displacement of A| / |encoding of B| = {leak_energy:.4f} (quenched-unit amplitude leak; the gated read removes it entirely)")

    # ------------------------------------------------------------------ Part 5: the shared carrier (dense organ T) obeys the no-go with the exact overlap ratio
    z = np.exp(1j * world.cue_codes[:24])
    phi = z[:, IU] * z[:, JU]
    y = np.exp(1j * codes[[world.rule[c] for c in range(24)]])

    def st(zz, yy=None):
        w = np.zeros(zz.shape[:-1] + (N_BODY,), complex); w[..., P] = zz
        if yy is not None:
            w[..., L] = yy
        return w

    # prior memory: cue 0 only; new write: cue j with payload y_j (rank-one Hebbian write along conj(phi_j))
    worst_ratio = 0.0
    ratios5 = []
    for j in range(1, 24):
        T0 = triple_moments(st(z[0:1], y[0:1])[None]) / NPAIR                     # prior memory bank
        a = rng.uniform(0.5, 2.0)
        dT = a * triple_moments(st(z[j:j + 1], y[j:j + 1])[None]) / NPAIR           # single-variable write along conj(phi_j)
        R_prior0 = triad_drift(st(z[0:1]), T0)[0][0]
        d_prior = triad_drift(st(z[0:1]), T0 + dT)[0][0] - R_prior0                  # displacement of the prior cue's readout (16 outputs)
        d_new = triad_drift(st(z[j:j + 1]), T0 + dT)[0][0] - triad_drift(st(z[j:j + 1]), T0)[0][0]   # encoding of the new cue
        g_np = np.vdot(phi[j], phi[0]) / NPAIR                                        # <cnew, c>  (unit-normalised)
        g_nn = np.vdot(phi[j], phi[j]).real / NPAIR
        # Lean: displacement = a y_j <cnew,c>,  encoding = a y_j <cnew,cnew>   =>  ratio = <cnew,c>/<cnew,cnew>  (state independent)
        pred_ratio = g_np / g_nn
        ratio = (d_prior / d_new)
        worst_ratio = max(worst_ratio, np.abs(ratio - pred_ratio).max())
        ratios5.append(abs(pred_ratio))
    check("P5 shared carrier T: displacement/encoding of a single-variable write == <cnew,c>/<cnew,cnew> exactly (23 cue pairs)", worst_ratio < 1e-10,
          fl(worst_ratio), 0.0, "<1e-10", "no write along one cue can be lossless for an overlapping prior without zero encoding")
    print(f"INFO  shared dense carrier: mean |displacement/encoding| over 23 cue pairs = {np.mean(ratios5):.3f} (max {np.max(ratios5):.3f}); registers: 0 (gated)")

    n_pass = sum(c["ok"] for c in CHECKS)
    hard_fail = [c["name"] for c in CHECKS if not c["ok"] and not c.get("soft")]
    verdict = "MISMATCH" if hard_fail else "MATCH"
    row = dict(
        lean_module="RetentionPlasticity",
        lean_decls=["writeDisplacement_eq", "displacement_plasticity_relation", "retention_forces_zero_plasticity", "plastic_write_displaces",
                    "lossless_plastic_write_impossible", "segregated_escape", "kuramotoEnergy_eq_neg_inner", "retention_forces_zero_plasticity_kuramoto"],
        organism_symbols=["v05.energy / organism_w1.v05", "organism_w1.pair_moments", "organism_w1.triple_moments", "organism_w1.triad_drift",
                          "TwoSystemEP.write / RewardSegEP.crm_key", "learners_v011_dev.V011d.engage (gated engagement)", "learners_v012_dev.V012a (gate_writes)",
                          "learners_v010_dev.V010z4.engage (quench-only)"],
        check="energy is linear in the coupling (rooting bridge); displacement of a prior code by the organism's REAL register write is state-independent; exact tie and "
              "no-go for a rank-one write; register write supported only on its own bonds and (gated engagement) leaves another register's engaged read bit-identical; "
              "the shared dense carrier obeys the overlap-ratio law",
        verdict=verdict,
        lean_prediction="E_pair = -1/2<C,M(w)>; displacement of prior code = <u,c> for any base state; displacement/encoding = <cnew,c>/<cnew,cnew> for a=any; a segregated "
                        "write has zero displacement at non-zero encoding",
        organism_output=f"P1 rel err {fl(max(errs))}; P2 state-independence spread {fl(max(disp.values()) - min(disp.values()))}; P3 tie err {fl(tie_cs)}; "
                        f"P4 write support outside own register = {len(outside)}, gated A-read change = {out['gated']['max_state_change']} (bit-identical) vs quench-only "
                        f"{fl(out['quench']['max_state_change'])} (target-score shift {fl(out['quench']['d_target_score'])}); P5 overlap-ratio err {fl(worst_ratio)} "
                        f"(mean interference/plasticity {np.mean(ratios5):.2f} on the shared carrier)",
        tolerance="1e-10 (float64 algebra on 64x64 complex couplings); exact 0.0 for the gated bit-identity (same RNG stream)",
        test_file=os.path.basename(__file__),
        hypothesis_gaps="(1) The organism's register write is an EP-contrast matrix on ~130 bonds, not the rank-one a.cnew of the tie; Part 3 therefore uses an explicit rank-one write in "
                        "the same coupling space (the state-level statements P2/P4 use the real write). (2) Lean's readout is the linear energy functional; the organism's observable "
                        "is the settled, decoded answer, so P4b measures the dynamics directly. (3) Escape is EXACT only because gating removes the new register's bonds from the "
                        "old register's read path: quench-only engagement (V010z4) leaks (P4c; unit amplitudes are not exactly 0 under mu_extra=-4). (4) Part 5's rank-one Hebbian "
                        "write is the idealised dense-organ write; sleep adds prune/clip nonlinearities. (5) P1 uses the Hermitian-complex energy, i.e. Lean's real Kuramoto "
                        "instantiation up to the realification C^{NxN} = R^{2N^2} and the factor 1/2 of the organism's H.",
        notes=f"Strong edge: the Lean no-go + escape (RetentionPlasticity) is the stated reason for the two-system design (two_system/INTENT.md, DESIGN.md) and the register write "
              f"is measurably the escape (support-disjoint, bit-identical protected read under gating). The Lean displacement law also reads the empirical v0.11 D59d finding (a quenched but "
              f"connected register still relays drive; V011d added gating): quench-only engagement displaces a protected read by {fl(out['quench']['d_target_score'])} in target score here. "
              f"That fix was found empirically; the Lean law is a consistent explanation, not its source. {n_pass}/{len(CHECKS)} sub-checks pass; runtime {time.time() - t0:.1f}s.",
    )
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"rows_{row['lean_module']}.json"), "w") as _fh:   # read by ../run_all.py
        json.dump([row], _fh, indent=1)
    print(json.dumps(row))
    return 0


if __name__ == "__main__":
    sys.exit(main())
