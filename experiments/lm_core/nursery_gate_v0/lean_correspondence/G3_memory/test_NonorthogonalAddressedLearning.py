#!/usr/bin/env python3
"""Lean <-> organism correspondence: Foundation/Rung0_Substrate/NonorthogonalAddressedLearning.lean

Lean statements (delta writes U_c = addressedDeltaUpdate eta_c y_c . c, err_x(s) = y_x - <s,x>):
  addressedTargetError_after_other_delta : after a write at c, the residual at d is  err_d - eta_c err_c <c,d>        (exact Gram cross-term)
  addressedDeltaUpdate_order_defect      : U_d(U_c s) - U_c(U_d s) = (eta_c eta_d <c,d>) [ err_d(s) c - err_c(s) d ]      (exact commutator)
  ..._eq_zero_of_orthogonal              : <c,d> = 0 => the two orders agree
  ..._of_first_error_zero / ..._zero_rate: zero first error, or zero first gain, kills the collateral effect even for overlapping cues

Organism code under test (CALLED):
  (1) the dense carrier (organism_w1.triple_moments write / triad_drift read) driven with Lean's delta writes: the exact formulas through the organism's read path;
  (2) the SEGREGATED REGISTER store (learners_2s.TwoSystemEP.write, gated engagement): two registers whose cues OVERLAP strongly -- do their writes commute? (Lean: a
      shared bank does not; a segregated variable per address should, exactly);
  (3) the dense store's REAL sleep write learners_v08._sleep_v08 (EP contrast + heterosynaptic prune + clip, one replay per entry) applied in both orders: is the order defect
      governed by the cue overlap as the Lean commutator says?
Run:  python test_NonorthogonalAddressedLearning.py   (exit 0 whenever the run completes, nonzero on a crash; verdicts are compared by ../run_all.py; last stdout line = JSON row)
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


def feat(cue, mask):
    z = np.where(mask, np.exp(1j * cue), 0.0)
    return z[..., IU] * z[..., JU]


def spearman(a, b):
    ra, rb = np.argsort(np.argsort(a)), np.argsort(np.argsort(b))
    return float(np.corrcoef(ra, rb)[0, 1])


def main():
    t0 = time.time()
    rng = np.random.default_rng(20261025)
    world = make_bandit_world(101)
    codes = world.action_codes

    # ------------------------------------------------------------------ (1) Lean's delta writes through the organism's carrier
    z = np.exp(1j * world.cue_codes[:24])
    phi = z[:, IU] * z[:, JU]
    gram = np.conj(phi) @ phi.T / NPAIR                                 # Hermitian Gram of unit cues (g_xz = <phi_x, phi_z>/N)
    y = np.exp(1j * codes[[world.rule[c] for c in range(24)]])
    T_init = triple_moments(st(z[10:14], y[10:14])[None]) * (4.0 / NPAIR)

    def read(T, c):
        return triad_drift(st(z[c][None]), T)[0][0]

    def delta(T, c, eta):
        """Lean's U_c on the carrier: error read through the organism's triad_drift, write built with the organism's triple_moments."""
        err = y[c] - read(T, c)
        return T + eta * triple_moments(st(z[c][None], err[None])[None]) / NPAIR

    worst_res, worst_comm, worst_zero, worst_orth, worst_e0 = 0.0, 0.0, 0.0, 0.0, 0.0
    pairs = [(0, 1), (2, 3), (4, 5), (6, 7), (8, 9), (14, 15), (16, 17), (20, 21)]
    for (c, d) in pairs:
        for etac, etad in ((0.5, 0.5), (1.0, 0.8), (0.3, 1.4)):
            T = T_init
            e_c, e_d = y[c] - read(T, c), y[d] - read(T, d)
            Tc = delta(T, c, etac)
            # transported residual at d:  err_d' = err_d - eta_c err_c <c,d>
            worst_res = max(worst_res, np.abs((y[d] - read(Tc, d)) - (e_d - etac * e_c * gram[c, d])).max())
            T_dc = delta(Tc, d, etad)
            T_cd = delta(delta(T, d, etad), c, etac)
            # commutator in T space:  eta_c eta_d [ e_d conj(g_cd) conj(phi_c)/N - e_c g_cd conj(phi_d)/N ]    (complex form of Lean's (eta_c eta_d <c,d>)(err_d c - err_c d))
            pred = etac * etad * (np.outer(e_d, np.conj(phi[c])) * np.conj(gram[c, d]) - np.outer(e_c, np.conj(phi[d])) * gram[c, d]) / NPAIR
            worst_comm = max(worst_comm, np.abs((T_dc - T_cd) - pred).max())
            # zero first gain -> no collateral
            T0g = delta(T, c, 0.0)
            worst_zero = max(worst_zero, np.abs(read(T0g, d) - read(T, d)).max())
    z8 = np.exp(2j * np.pi * np.outer(np.arange(8), np.arange(16)) / 16)
    y8 = np.exp(1j * codes[[world.rule[c] for c in range(8)]])

    def delta8(T, c, eta):
        err = y8[c] - triad_drift(st(z8[c][None]), T)[0][0]
        return T + eta * triple_moments(st(z8[c][None], err[None])[None]) / NPAIR

    T8 = triple_moments(st(z8[:2], y8[:2])[None]) * (2.0 / NPAIR)
    for (c, d) in ((2, 3), (4, 7), (3, 5)):
        worst_orth = max(worst_orth, np.abs(delta8(delta8(T8, c, 0.7), d, 1.1) - delta8(delta8(T8, d, 1.1), c, 0.7)).max())
    # first error zero: write the exact target first, then the first write has err 0 and must leave d's readout alone even though the cues overlap
    c, d = 6, 7
    T_ex = T_init + triple_moments(st(z[c][None], (y[c] - read(T_init, c))[None])[None]) / NPAIR      # makes err_c = 0 exactly (eta = 1)
    worst_e0 = np.abs(read(delta(T_ex, c, 0.9), d) - read(T_ex, d)).max()
    check("D1 transported residual law err_d' = err_d - eta_c err_c <c,d> on the organism's read path (8 overlapping pairs x 3 gain pairs)", worst_res < 1e-11, fl(worst_res), 0.0, "<1e-11")
    check("D2 addressedDeltaUpdate_order_defect: U_d U_c - U_c U_d equals the Gram commutator exactly (carrier, T-space)", worst_comm < 1e-11, fl(worst_comm), 0.0, "<1e-11")
    check("D3 orthogonal cues commute (8 Fourier pair-feature cues); zero first gain and zero first error kill the collateral effect even for overlapping cues",
          worst_orth < 1e-11 and worst_zero < 1e-11 and worst_e0 < 1e-11, dict(orth=fl(worst_orth), zero_rate=fl(worst_zero), zero_error=fl(worst_e0)), 0.0, "<1e-11")

    # ------------------------------------------------------------------ (2) segregated registers: overlapping cues, writes still commute (bit-exact)
    def reg_order(order, cue_phases, gated=True):
        org, lr = G13.build(G13.CAND, "native", 101, 0)
        regs = lr._regs(org)
        lr.last_use = np.zeros(len(regs), int)
        Bn = lr.reps
        full = np.ones((1, 16), bool)
        mu = lambda w: lr.engage(org, regs, w) if gated else V.V010z4.engage(lr, org, regs, w)
        for w in order:                                                 # carve in the order of the experiment
            cb, mb = np.repeat(cue_phases[w][None, :], Bn, 0), np.repeat(full, Bn, 0)
            r = np.random.default_rng(500 + w)
            with organ_off(org):
                free, _ = V.langevin(ow.init_state(r, Bn, org.N), org, r, V.STEPS, cb, mb, mu_extra=mu(w))
                lr.n_acc[w] = 0
                lr.crm_key(org, free, regs[w], w)
            lr.carved[w] = True
        for k in range(3):
            for w in order:
                cb, mb = np.repeat(cue_phases[w][None, :], Bn, 0), np.repeat(full, Bn, 0)
                r = np.random.default_rng(1000 * w + k)
                m_ = mu(w)
                with organ_off(org):
                    free, _ = V.langevin(ow.init_state(r, Bn, org.N), org, r, V.STEPS, cb, mb, mu_extra=m_)
                    org.rng = np.random.default_rng(1000 * w + k + 7)
                    lr.write(org, free, regs[w], cb, mb, codes[(w + 1) % 4], +1.0, m_)
        return org.C.copy()

    cue0 = world.cue_codes[0]
    cue_copy = cue0 + rng.vonmises(0.0, 4.0, 16)                       # a noisy copy of cue 0: strongly overlapping addresses
    zc = [np.exp(1j * cue0), np.exp(1j * cue_copy)]
    ov = abs(np.vdot(zc[0], zc[1])) / 16.0
    cph = {0: cue0, 1: cue_copy}
    d_overlap = np.abs(reg_order([0, 1], cph) - reg_order([1, 0], cph)).max()
    check(f"D4 overlapping cues (|<c,d>|/|c||d| = {ov:.2f}) in SEGREGATED registers: the two orders give the bit-identical coupling (a shared bank would not, D2)", d_overlap == 0.0,
          fl(d_overlap), 0.0, "exactly 0.0 (disjoint bond support + gated settles + identical RNG per write)")
    d_overlap_q = np.abs(reg_order([0, 1], cph, gated=False) - reg_order([1, 0], cph, gated=False)).max()
    print(f"INFO  same experiment with quench-only engagement (pre-V011d): order defect {d_overlap_q:.3e} -- the overlap re-enters through the relayed drive")
    check("D5 ... but with quench-only engagement the overlapping registers no longer commute", d_overlap_q > 1e-6, fl(d_overlap_q), "> 0", "documents the role of gating", soft=True)

    # ------------------------------------------------------------------ (3) the dense store's REAL sleep write, both orders
    org0, lr0 = G13.build(G13.CAND, "native", 101, 0)
    X = triple_moments(st(z[10:14], y[10:14])[None])
    org0.T = project_T(0.1 * X / np.abs(X).max(), org0.t_cap, org0.t_scope)
    T0 = org0.T.copy()

    def sleep_entry(lr, org, entry, s_replay=2):
        lr.archive = [entry]
        org.rng = np.random.default_rng(entry["seed"])
        lr.s_replay, lr.commit_tol = s_replay, 10.0
        LV._sleep_v08(lr, org, world)                                   # the organism's own dense-store write (EP contrast, prune, clip), one bucket

    def run_pair(eA, eB, kappa_T):
        out = {}
        for order, seq in (("AB", (eA, eB)), ("BA", (eB, eA))):
            org = ow.Organism.from_checkpoint(org0.checkpoint_bytes())
            lr = type(lr0).__new__(type(lr0))
            lr.__dict__.update(copy.deepcopy(lr0.__dict__))
            lr.kappa_T = kappa_T
            for e in seq:
                sleep_entry(lr, org, e)
            out[order] = org.T.copy()
        return out

    def mk(cue, a, seedv, mask=None):
        return {"cue": np.array(cue), "mask": np.ones(16, bool) if mask is None else mask, "action": int(a), "reg": 0, "seed": seedv}

    def overlap_of(eA, eB):
        a, b = feat(eA["cue"], eA["mask"]), feat(eB["cue"], eB["mask"])
        return float(abs(np.vdot(a, b)) / math.sqrt(np.vdot(a, a).real * np.vdot(b, b).real))

    cases = []
    for e in (0, 3):                                                    # exactly orthogonal pair-features (Fourier phase ramps)
        ph = np.angle(np.exp(2j * np.pi * np.arange(16) * e / 16)); ph2 = np.angle(np.exp(2j * np.pi * np.arange(16) * (e + 1) / 16))
        cases.append((f"fourier{e}-{e + 1}", mk(ph, e % 4, 11 + e), mk(ph2, (e + 1) % 4, 21 + e)))
    for (c, d) in [(0, 1), (3, 4), (9, 10), (2, 12)]:
        cases.append((f"w1 {c}-{d}", mk(world.cue_codes[c], world.rule[c], 31 + c), mk(world.cue_codes[d], world.rule[d], 41 + d)))
    for name, sig in (("copy kappa=4", 4.0),):
        ph2 = world.cue_codes[0] + rng.vonmises(0, sig, 16)
        cases.append((name, mk(world.cue_codes[0], world.rule[0], 51), mk(ph2, (world.rule[0] + 1) % 4, 61)))
    cases.append(("identical cue, other action", mk(world.cue_codes[0], world.rule[0], 71), mk(world.cue_codes[0], (world.rule[0] + 1) % 4, 81)))
    rows = []
    for name, eA, eB in cases:
        Tt = run_pair(eA, eB, 0.04)
        dAB = np.linalg.norm(Tt["AB"] - Tt["BA"])
        size = 0.5 * (np.linalg.norm(Tt["AB"] - T0) + np.linalg.norm(Tt["BA"] - T0))
        rows.append((name, overlap_of(eA, eB), float(dAB), float(dAB / size)))
        print(f"INFO  dense sleep write, order AB vs BA, {name:<28s} overlap {rows[-1][1]:.3f}  |T_AB-T_BA| {dAB:.4f}  relative to the write {rows[-1][3]:.3f}", flush=True)
    ovs = np.array([r[1] for r in rows]); rel = np.array([r[3] for r in rows])
    orth_rel = float(rel[ovs < 1e-6].mean())
    rho = spearman(ovs, rel)
    # attribution: prune off for the orthogonal cases
    Tt = run_pair(cases[0][1], cases[0][2], 0.0)
    rel_noprune = float(np.linalg.norm(Tt["AB"] - Tt["BA"]) / (0.5 * (np.linalg.norm(Tt["AB"] - T0) + np.linalg.norm(Tt["BA"] - T0))))
    print(f"INFO  orthogonal pairs: mean relative order defect {orth_rel:.3f}; Spearman(overlap, defect) over {len(rows)} pairs = {rho:.2f}; fourier0-1 with prune off: {rel_noprune:.3f}")
    check("D6 (descriptive) in the dense store the order defect is NOT zero for exactly orthogonal cues and is NOT ordered by overlap (Lean's delta-rule commutator: 0 iff orthogonal, ∝ overlap)",
          orth_rel > 0.02 and abs(rho) < 0.7, dict(orthogonal_mean_relative_defect=fl(orth_rel), spearman_overlap_defect=fl(rho)),
          dict(Lean_orthogonal_defect=0.0, Lean_spearman="positive"), "descriptive; relative to the size of the write; EP settle is stochastic, prune/clip state-dependent", soft=True)

    n_pass = sum(c["ok"] for c in CHECKS)
    hard_fail = [c["name"] for c in CHECKS if not c["ok"] and not c.get("soft")]
    verdict = "MISMATCH" if hard_fail else "PARTIAL"
    row = dict(
        lean_module="NonorthogonalAddressedLearning",
        lean_decls=["addressedTargetError_after_other_delta", "addressedDeltaUpdate_order_defect", "addressedDeltaUpdate_order_defect_eq_zero_of_orthogonal",
                    "addressedTargetError_after_other_delta_of_first_error_zero", "addressedTargetError_after_other_delta_zero_rate"],
        organism_symbols=["organism_w1.triple_moments / triad_drift (carrier)", "learners_2s.TwoSystemEP.write + learners_v011_dev.V011d.engage (segregated registers)",
                          "learners_v08._sleep_v08 (dense-store EP replay write, prune, clip)"],
        check="Lean's delta writes through the organism's carrier reproduce the transported-residual and commutator formulas exactly; overlapping cues in segregated registers commute "
              "bit-exactly under gated engagement; the dense store's real sleep write has an order defect that is not governed by cue overlap",
        verdict=verdict,
        lean_prediction="residual at d after a write at c: err_d - eta_c err_c <c,d>; order defect = eta_c eta_d <c,d>(err_d c - err_c d) (0 iff orthogonal / zero gain / zero error)",
        organism_output=f"carrier: residual law {fl(worst_res)}, commutator formula {fl(worst_comm)}, orthogonal/zero-rate/zero-error {fl(worst_orth)}/{fl(worst_zero)}/{fl(worst_e0)}; "
                        f"segregated registers with overlap {ov:.2f}: order defect {fl(d_overlap)} (quench-only: {fl(d_overlap_q)}); dense sleep write: orthogonal-pair relative order defect "
                        f"{orth_rel:.3f} (prune-off fourier0-1: {rel_noprune:.3f}), Spearman(overlap, defect)={rho:.2f} over {len(rows)} pairs",
        tolerance="1e-11 for carrier algebra; exact 0.0 for gated registers; the dense-store defect is descriptive (stochastic EP settles)",
        test_file=os.path.basename(__file__),
        hypothesis_gaps="The Lean commutator is for error-driven delta writes on one linear bank. The organism has no such write on a shared bank: (i) segregated registers make the effective cue overlap "
                        "zero (D4), so overlap never produces an order defect there; (ii) the dense store's write is a stochastic EP contrast followed by a state-dependent soft-threshold prune "
                        "and a clip, so order matters even for orthogonal cues and the size of the defect is not set by <c,d>. The formula is exact only on the carrier algebra (D1-D3).",
        notes=f"Useful reading: Lean says WHY interleaved replay matters (write order changes the final state exactly when cues overlap and errors are non-zero); the organism sidesteps it in the fast "
              f"store by segregation, and in the dense store order sensitivity exists but is dominated by prune/clip/stochastic-settle effects (~{100 * orth_rel:.0f}% of the write for orthogonal cues). "
              f"{n_pass}/{len(CHECKS)} sub-checks pass; runtime {time.time() - t0:.1f}s.",
    )
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"rows_{row['lean_module']}.json"), "w") as _fh:   # read by ../run_all.py
        json.dump([row], _fh, indent=1)
    print(json.dumps(row))
    return 0


if __name__ == "__main__":
    sys.exit(main())
