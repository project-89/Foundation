#!/usr/bin/env python3
"""Lean <-> organism correspondence: Foundation/Rung0_Substrate/AddressedBankInterference.lean

Lean statements (cue : iota -> V arbitrary, payload : iota -> R, priorReadout w c = <w,c>):
  addressedBank_readout_eq_gram            : <bank, cue q> = sum_i payload i <cue i, cue q>
  addressedBank_readout_eq_payload_add_crosstalk (unit cue q) : <bank, cue q> = payload q + sum_{i != q} payload i <cue i, cue q>
  addressedBank_update_readout_delta       : replacing payload t by v shifts EVERY query q by (v - payload t) <cue t, cue q>
  abs_addressedBankCrosstalk_le            : |payload i| <= A, |<cue i,cue q>| <= mu (i != q)  =>  |crosstalk| <= (|iota|-1) A mu
  identical_unit_cues_full_collision / orthonormal_cues_zero_crosstalk / zero_coordinate_write_no_effect  (hostile controls)

Organism object checked: the DENSE TRIADIC ORGAN T (16 x 120) as a linear bank over the 120 pair features phi_jk = z_j z_k of the
sensory phasors.  organism_w1.triple_moments is the organism's Hebbian/EP statistic (T <- T + eta dT, dT = contrast of triple moments),
organism_w1.triad_drift is the organism's READ (dL = pairs @ T.T, called every settle step), organism_w1.project_T its cap.
Cues are the W1 world's OWN 24 random-phase bandit cues (world1.make_bandit_world); the register-key analogue (key_match) is also checked.
The complex organism is mapped onto Lean's REAL inner-product space by realification: c ~ (Re phi, Im phi), and a complex payload
y = y_r + i y_i is the real payload (y_r, -y_i) on the doubled family {c_e, J c_e} (J = multiplication by i).
Run:  python test_AddressedBankInterference.py   (exit 0 whenever the run completes, nonzero on a crash; verdicts are compared by ../run_all.py; last stdout line = JSON row)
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
    """soft=True: a descriptive/supporting statistic that is reported but cannot by itself make the verdict MISMATCH."""
    CHECKS.append(dict(name=name, ok=bool(ok), observed=observed, predicted=predicted, tol=tol, note=note, soft=soft))
    print(("PASS " if ok else ("WARN " if soft else "FAIL ")) + f"{name}  observed={observed}  predicted={predicted}  tol={tol}" + (f"  [{note}]" if note else ""), flush=True)
    return bool(ok)


def fl(x, nd=6):
    x = float(x)
    return float(np.round(x, nd)) if abs(x) > 1e-3 or x == 0 else float(f"{x:.3e}")


import organism_w1 as ow  # noqa: E402
from organism_w1 import IU, JU, P, L, triad_drift, triple_moments, project_T, decode  # noqa: E402
import gate_v013 as G13  # noqa: E402
import learners_v010_dev as V  # noqa: E402
from learners_2s import organ_off  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

N_BODY, NPAIR = 64, 120


def pair_feat(z):
    return z[..., IU] * z[..., JU]                                   # = `pairs` inside organism_w1.triad_drift


def state(z, y=None):
    w = np.zeros(z.shape[:-1] + (N_BODY,), complex)
    w[..., P] = z
    if y is not None:
        w[..., L] = y
    return w


def realify(v):
    return np.concatenate([v.real, v.imag], axis=-1)


def rot_i(v):                                                         # J: multiplication by i, in the realification
    return np.concatenate([-v.imag, v.real], axis=-1)


def lean_readout_real(cues_real, payload, query_real):
    """Lean: priorReadout (addressedBank cue payload) query = < sum_i payload_i . cue_i , query >.   payload (n_cue, n_out)."""
    bank = np.einsum("en,ed->nd", payload, cues_real)                # (n_out, dim) one bank per output unit
    return query_real @ bank.T                                        # (n_query, n_out)


def lean_readout_complex_payload(phi, y, phi_q):
    """Complex payload y (n_cue,n_out) through the doubled real family {c_e, J c_e} (see module docstring)."""
    c, cj = realify(phi), rot_i(phi)
    q = realify(phi_q)
    fam = np.concatenate([c, cj], 0)
    pay_re = np.concatenate([y.real, -y.imag], 0)
    pay_im = np.concatenate([y.imag, y.real], 0)
    return lean_readout_real(fam, pay_re, q) + 1j * lean_readout_real(fam, pay_im, q)


def main():
    t0 = time.time()
    rng = np.random.default_rng(20261016)
    worst = {}

    def upd(k, v):
        worst[k] = max(worst.get(k, 0.0), float(v))

    # ------------------------------------------------------------------ W1 cues -> organism T bank (3 seeds)
    for seed in (101, 102, 103):
        w = make_bandit_world(seed)
        M = 24
        z = np.exp(1j * w.cue_codes[:M])                              # clean, full-mask: the world's own codes
        phi = pair_feat(z)                                            # (24,120)
        c = phi / math.sqrt(NPAIR)                                    # UNIT cues (|phi_p| = 1  =>  |phi|^2 = 120)
        gram_c = np.conj(c) @ c.T                                     # complex Gram of unit cues
        gram_re = realify(c) @ realify(c).T                           # Lean real Gram <c_i,c_j> = Re gram_c
        upd("gram_re_vs_complex", np.abs(gram_re - gram_c.real).max())

        # real scalar payloads, one bank per output unit
        p = rng.uniform(-1, 1, size=(M, 16))
        X = triple_moments(state(z, p)[None])                         # (1/M) sum_e p_e conj(phi_e)
        T = X * (M / NPAIR)                                           # T_i = (1/120) sum_e p_e,i conj(phi_e)  <=> bank over UNIT cues
        R = triad_drift(state(z), T)[0]                               # organism's read of every cue (M,16) complex
        # I1 Gram law (Lean): readout = sum_i payload i <cue i, cue q>
        lean_re = lean_readout_real(realify(c), p, realify(c))        # Lean priorReadout(addressedBank c p)(c_q)
        gram_pred = np.einsum("ei,eq->qi", p, gram_c)                 # complex-Gram form of the same law
        upd("I1_real_part_vs_Lean_bank", np.abs(R.real - lean_re).max())
        upd("I1_complex_vs_Gram", np.abs(R - gram_pred).max())
        # I2 payload + crosstalk (unit cue q)
        xt = np.stack([np.einsum("e,ei->i", np.where(np.arange(M) == q, 0.0, gram_re[:, q]), p) for q in range(M)])
        upd("I2_payload_plus_crosstalk", np.abs(R.real - (p + xt)).max())
        # I2b complex action-code payloads (what the organism actually stores): doubled family
        y = np.exp(1j * w.action_codes[[w.rule[e] for e in range(M)]])
        Xy = triple_moments(state(z, y)[None]); Ty = Xy * (M / NPAIR)
        Ry = triad_drift(state(z), Ty)[0]
        upd("I2b_complex_payload_vs_doubled_Lean", np.abs(Ry - lean_readout_complex_payload(phi / math.sqrt(NPAIR), y, phi / math.sqrt(NPAIR))).max())
        # I3 exact collateral delta, every (target t, query q, output i)
        worst_delta = 0.0
        for t in range(M):
            newv = rng.uniform(-1, 1, size=16)
            dp = newv - p[t]
            dX = triple_moments(state(z[t][None, :], dp[None, :])[None])      # one synthetic sample: P = z_t, L = payload delta
            T2 = T + dX * (1.0 / NPAIR)
            dR = triad_drift(state(z), T2)[0] - R                       # organism: change of EVERY query's readout
            pred = np.outer(gram_re[t, :], dp)                         # Lean: (v - payload t) * <cue t, cue q>   (real part)
            worst_delta = max(worst_delta, np.abs(dR.real - pred).max())
        upd("I3_collateral_delta", worst_delta)
        # I4 coherence bound (Lean abs_addressedBankCrosstalk_le), A = max|payload|, mu = max_{i != q}|<cue i, cue q>|
        off = np.abs(gram_re - np.diag(np.diag(gram_re)))
        mu, A = off.max(), np.abs(p).max()
        bound = (M - 1) * A * mu
        ratio = np.abs(xt).max() / bound
        upd("I4_ratio_crosstalk_over_bound", ratio)
        worst.setdefault("mu_seed%d" % seed, float(mu))
        # I5 hostile controls
        # (a) identical unit cues collide fully: two slots, same pattern, payloads p0, p1 -> readout at that cue = p0 + p1
        zz = np.stack([z[0], z[0]]); pp = rng.uniform(-1, 1, size=(2, 16))
        Tc = triple_moments(state(zz, pp)[None]) * (2.0 / NPAIR)
        Rc = triad_drift(state(z[0][None]), Tc)[0][0]
        upd("I5a_identical_cues_collision", np.abs(Rc.real - (pp[0] + pp[1])).max())
        dX = triple_moments(state(z[0][None], (0.7 * np.ones(16))[None])[None]) * (1.0 / NPAIR)     # update slot 0's payload by +0.7
        dRc = (triad_drift(state(z[0][None]), Tc + dX)[0][0] - Rc).real
        upd("I5a_full_collision_delta", np.abs(dRc - 0.7).max())
        # (c) zero write: no effect anywhere (bit-exact)
        dX0 = triple_moments(state(z[3][None], np.zeros((1, 16)))[None])
        upd("I5c_zero_write_bitexact", np.abs(triad_drift(state(z), T + dX0 / NPAIR)[0] - R).max())
        # I8 cap: project_T is the identity below t_cap
        upd("I8_project_T_identity_below_cap", np.abs(project_T(T, 0.5, "all") - T).max())
        worst.setdefault("maxT_seed%d" % seed, float(np.abs(T).max()))
    # (b) orthonormal cues: zero crosstalk (8 Fourier pair-feature cues, exact)
    z8 = np.exp(2j * np.pi * np.outer(np.arange(8), np.arange(16)) / 16)
    c8 = pair_feat(z8) / math.sqrt(NPAIR)
    p8 = rng.uniform(-1, 1, size=(8, 16))
    T8 = triple_moments(state(z8, p8)[None]) * (8.0 / NPAIR)
    R8 = triad_drift(state(z8), T8)[0]
    upd("I5b_orthonormal_zero_crosstalk", np.abs(R8.real - p8).max())

    check("I1 Gram law: organism triad_drift(T)[q] == Lean priorReadout(addressedBank)(cue q) (3 seeds x 24 cues x 16 outputs)",
          worst["I1_real_part_vs_Lean_bank"] < 1e-11 and worst["I1_complex_vs_Gram"] < 1e-11,
          dict(real_vs_Lean=fl(worst["I1_real_part_vs_Lean_bank"]), complex_vs_Gram=fl(worst["I1_complex_vs_Gram"])), 0.0, "<1e-11 (sums of 120 terms of O(1))")
    check("I2 payload + crosstalk decomposition at unit cue q", worst["I2_payload_plus_crosstalk"] < 1e-11,
          fl(worst["I2_payload_plus_crosstalk"]), 0.0, "<1e-11")
    check("I2b the organism's real payloads (complex action-code phasors) through the doubled real Lean bank",
          worst["I2b_complex_payload_vs_doubled_Lean"] < 1e-11, fl(worst["I2b_complex_payload_vs_doubled_Lean"]), 0.0, "<1e-11")
    check("I3 exact collateral delta: readout shift of EVERY query = (new - old payload) * <cue t, cue q>", worst["I3_collateral_delta"] < 1e-11,
          fl(worst["I3_collateral_delta"]), 0.0, "<1e-11 (24 targets x 24 queries x 16 outputs x 3 seeds)")
    check("I4 |crosstalk| <= (M-1) A mu on the organism's 24 W1 cues", worst["I4_ratio_crosstalk_over_bound"] <= 1.0,
          dict(max_ratio=fl(worst["I4_ratio_crosstalk_over_bound"]), mu={k: fl(v) for k, v in worst.items() if k.startswith("mu_seed")}), "<= 1",
          "deterministic inequality; ratio = observed max|crosstalk| / ((M-1) A mu)")
    check("I5a hostile control: identical unit cues collide completely (delta == whole payload change)",
          worst["I5a_identical_cues_collision"] < 1e-11 and worst["I5a_full_collision_delta"] < 1e-11,
          dict(sum=fl(worst["I5a_identical_cues_collision"]), delta=fl(worst["I5a_full_collision_delta"])), 0.0, "<1e-11")
    check("I5b hostile control: orthonormal cues have zero crosstalk", worst["I5b_orthonormal_zero_crosstalk"] < 1e-11,
          fl(worst["I5b_orthonormal_zero_crosstalk"]), 0.0, "<1e-11")
    check("I5c hostile control: a zero-amplitude write changes no readout anywhere", worst["I5c_zero_write_bitexact"] == 0.0,
          fl(worst["I5c_zero_write_bitexact"]), 0.0, "exactly 0")
    check("I8 project_T (the organism's |T|<=t_cap clip) is the identity on the unit-cue bank, so the linear law is not clipped in this regime",
          worst["I8_project_T_identity_below_cap"] == 0.0 and max(v for k, v in worst.items() if k.startswith("maxT_seed")) < 0.5,
          dict(max_abs_T=fl(max(v for k, v in worst.items() if k.startswith("maxT_seed")))), "< t_cap = 0.5", "exact identity below cap")

    # I8b: above the cap project_T is nonlinear -> the collateral law breaks (documents the hypothesis gap)
    w = make_bandit_world(101); z = np.exp(1j * w.cue_codes[:24]); p = rng.uniform(-1, 1, size=(24, 16))
    GAIN_BIG = 12.0
    Tbig = triple_moments(state(z, p)[None]) * (24.0 / NPAIR) * GAIN_BIG
    Tcl = project_T(Tbig, 0.5, "all")
    frac_clipped = float((np.abs(Tbig) > 0.5).mean())
    dev = np.abs(triad_drift(state(z), Tcl)[0] - triad_drift(state(z), Tbig)[0]).max()
    print(f"INFO  at {GAIN_BIG:g}x payload gain {frac_clipped:.2%} of T entries exceed t_cap; clipped bank deviates from the linear bank by {dev:.3f} (readout scale ~{np.abs(triad_drift(state(z), Tbig)[0]).max():.2f})")

    # ------------------------------------------------------------------ register-key analogue (key_match = |Gram|/16)
    org, lr = G13.build(G13.CAND, "native", 101, 0)
    regs = lr._regs(org); Bn = lr.reps; full = np.ones((1, 16), bool)
    ph = make_bandit_world(101).cue_codes[:24]
    Km = np.zeros((24, 24))
    for e in range(24):
        cb, mb = np.repeat(ph[e][None, :], Bn, 0), np.repeat(full, Bn, 0)
        r = np.random.default_rng(900 + e)
        with organ_off(org):
            free, _ = V.langevin(ow.init_state(r, Bn, org.N), org, r, V.STEPS, cb, mb, mu_extra=lr.engage(org, regs, 0))
        lr.n_acc[0] = 0
        lr.crm_key(org, free, regs[0], 0)
        for q in range(24):
            Km[q, e] = lr.key_match(org, ph[q][None, :], full, regs[0])
    zc = np.exp(1j * ph)
    Gc = np.abs(np.conj(zc) @ zc.T) / 16.0
    kerr = np.abs(Km - Gc).max()
    check("K1 register address score key_match(q, key e) == |<z_e,z_q>|/16 (the register-level Gram law, phase-invariant)", kerr < 0.02,
          fl(kerr), 0.0, "<0.02 (thermal noise of the settled CRM key, T=0.05)")

    # ------------------------------------------------------------------ pattern separation of SIMILAR cues (the v0.13 `similar` suite, rho = code-level overlap)
    # Lean: readout error / collision of a second address is exactly the Gram entry; identical cues (rho = 1) collide completely.  Here: what do the organism's own
    # readouts (register key_match; dense bank) give for the suite's near-copies S_i of A_i at rho = 0.5, 0.8, 0.9?
    S13 = G13.S13
    sim = {}
    for rho in (0.5, 0.8, 0.9):
        wsim, overlaps = S13.similar_world(101, rho)
        A_ids, S_ids = wsim.cues("A"), wsim.cues("S")
        km_list, pair_list, pair_pred = [], [], []
        for i in range(len(A_ids)):
            ph_a, ph_s = wsim.cue_codes[A_ids[i]], wsim.cue_codes[S_ids[i]]
            cb, mb = np.repeat(ph_a[None, :], Bn, 0), np.repeat(full, Bn, 0)
            r = np.random.default_rng(1200 + i)
            with organ_off(org):
                free, _ = V.langevin(ow.init_state(r, Bn, org.N), org, r, V.STEPS, cb, mb, mu_extra=lr.engage(org, regs, 0))
            lr.n_acc[0] = 0
            lr.crm_key(org, free, regs[0], 0)
            km_list.append(lr.key_match(org, ph_s[None, :], full, regs[0]))
            # dense bank holding only A_i (payload = its action code phasor): readout at S_i, normalised by the payload
            za, zs = np.exp(1j * ph_a), np.exp(1j * ph_s)
            ya = np.exp(1j * wsim.action_codes[wsim.rule[A_ids[i]]])
            Ta = triple_moments(state(za[None], ya[None])[None]) / NPAIR
            Rs = triad_drift(state(zs[None]), Ta)[0][0]
            pair_list.append(float(np.abs(Rs / ya).mean()))
            pair_pred.append(abs(0.5 * (np.vdot(za, zs) ** 2 - np.vdot(za ** 2, zs ** 2))) / NPAIR)
        sim[rho] = dict(code_overlap=float(np.mean(overlaps)), key_match=float(np.mean(km_list)), dense_crosstalk=float(np.mean(pair_list)),
                        dense_pred_dev=float(np.abs(np.array(pair_list) - np.array(pair_pred)).max()), key_dev=float(np.abs(np.array(km_list) - np.array(overlaps)).max()))
    ok_sim = all(v["dense_pred_dev"] < 1e-11 and v["key_dev"] < 0.02 for v in sim.values())
    check("K2 similar cues: organism key_match(S_i, key(A_i)) == the code-level overlap rho (Gram law) and the dense-bank crosstalk == the pair-feature Gram entry, at rho = 0.5/0.8/0.9",
          ok_sim, {r_: dict(code_overlap=round(v['code_overlap'], 3), key_match=round(v['key_match'], 3), dense_crosstalk=round(v['dense_crosstalk'], 3)) for r_, v in sim.items()},
          dict(key_match="= code overlap", dense_crosstalk="= pair Gram"), "key 0.02 (thermal), dense 1e-11")
    print(f"INFO  rho = 0.8: key_match {sim[0.8]['key_match']:.3f} >= theta_new = {lr.theta_new} -> every presentation of the near-copy S_i is ROUTED to A_i's register (a misroute by construction); "
          f"dense bank leaks {sim[0.8]['dense_crosstalk']:.3f} of A_i's payload into S_i (Lean: identical cues, rho = 1, collide completely)")

    # ------------------------------------------------------------------ what the Gram law alone says about capacity: accuracy of an EXACT Hebbian bank at 12 / 24 cues
    # (noisy masked presentations, drive-phase decode through the organism's own triad_drift + decode).  Compare with the organism's measured organ-only accuracy.
    cap = {}
    for M_ in (12, 24):
        accs = []
        for seed_ in (101, 102, 103, 104):
            wc = make_bandit_world(seed_)
            rg = np.random.default_rng([seed_, 4242, M_])
            zc_ = np.exp(1j * wc.cue_codes[:M_])
            yc_ = np.exp(1j * wc.action_codes[[wc.rule[c] for c in range(M_)]])
            Xc = triple_moments(state(zc_, yc_)[None])
            Tc = 0.1 * Xc / np.abs(Xc).max()
            ok_, n_ = 0, 0
            for c in range(M_):
                cn, mk = wc.present(c, rg, 48)
                dr = triad_drift(state(np.where(mk, np.exp(1j * cn), 0.0)), Tc)[0]
                ok_ += int((decode(dr, wc.action_codes) == wc.rule[c]).sum()); n_ += 48
            accs.append(ok_ / n_)
        cap[M_] = float(np.mean(accs))
    print(f"INFO  exact Hebbian bank (Gram-law readout), noisy masked presentations, mean of 4 seeds: accuracy {cap[12]:.3f} at 12 cues, {cap[24]:.3f} at 24 cues; "
          f"organism organ-only (v09 DESIGN D9, trained by EP sleep): 0.825 and 0.395-0.473")
    check("Q1 the Gram-law bank ceiling on the world's cues is high at 24 cues (crosstalk alone does not explain the organism's A24 organ-only 0.40-0.47)", cap[24] > 0.8,
          dict(bank_12=fl(cap[12]), bank_24=fl(cap[24])), dict(bank_24=">0.8", organism_organ_only_24="0.395-0.473 (DESIGN D9, measured elsewhere)"),
          "descriptive cross-check of DESIGN C1 (Hebbian 0.974 / 0.874); the shortfall is realization (EP sleep does not write the Hebbian bank)", soft=True)

    # ------------------------------------------------------------------ dynamics: is the organ's ANSWER the phase of its Gram-law drive?
    w = make_bandit_world(101)
    M = 12
    z = np.exp(1j * w.cue_codes[:M])
    y = np.exp(1j * w.action_codes[[w.rule[e] for e in range(M)]])
    Xs = triple_moments(state(z, y)[None])
    org.T = project_T(0.1 * Xs / np.abs(Xs).max(), org.t_cap, org.t_scope)       # organism-scale bank (S_T = 0.1, as cgp_organ)
    rngp = np.random.default_rng(555)
    n_per = 8
    cues, masks, truth = [], [], []
    for e in range(M):
        cn, mk = w.present(e, rngp, n_per)
        cues.append(cn); masks.append(mk); truth += [w.rule[e]] * n_per
    cue_r, mask_r = np.concatenate(cues), np.concatenate(masks)
    w0 = ow.init_state(np.random.default_rng(556), cue_r.shape[0], org.N)
    fin = lr._gated_settle(org, np.random.default_rng(557), w0, cue_r, mask_r)       # the organism's own organ-only (gated) read
    ans = decode(fin[:, L], w.action_codes)
    zq = np.where(mask_r, np.exp(1j * cue_r), 0.0)
    drive = triad_drift(state(zq), org.T)[0]                                         # Lean/Gram-law drive for the same presentation
    pred = decode(drive, w.action_codes)
    agree = float((ans == pred).mean())
    acc = float((ans == np.array(truth)).mean())
    acc_drive = float((pred == np.array(truth)).mean())
    print(f"INFO  organ-only settle: decode(settled L) == decode(Gram-law drive) on {agree:.3f}; accuracy settled {acc:.3f} vs drive-only {acc_drive:.3f} (12 cues)")
    check("D1 the organ's settled answer equals the phase of its linear (Gram-law) drive on most noisy masked presentations", agree >= 0.9,
          fl(agree), ">= 0.9", "statistical; 96 presentations, binomial s.e. ~0.03 at p=0.95")

    n_pass = sum(c["ok"] for c in CHECKS)
    hard_fail = [c["name"] for c in CHECKS if not c["ok"] and not c.get("soft")]
    verdict = "MISMATCH" if hard_fail else "MATCH"
    row = dict(
        lean_module="AddressedBankInterference",
        lean_decls=["addressedBank_readout_eq_gram", "addressedBank_readout_eq_payload_add_crosstalk", "addressedBank_update_readout_delta",
                    "abs_addressedBankCrosstalk_le", "identical_unit_cues_full_collision", "orthonormal_cues_zero_crosstalk", "zero_coordinate_write_no_effect"],
        organism_symbols=["organism_w1.triad_drift", "organism_w1.triple_moments", "organism_w1.project_T", "organism_w1.decode",
                          "learners_w1.RewardSegEP.key_match", "learners_w1.RewardSegEP.crm_key", "learners_v091.TwoSystemV091Heb._gated_settle",
                          "world1.make_bandit_world (24 W1 cues + action codes)"],
        check="Dense organ T as a linear bank over pair features: Gram law, payload+crosstalk, exact collateral delta, coherence bound, 3 hostile controls "
              "on the world's 24 cues (3 seeds); register key_match as the |Gram| readout; organ-only settle vs its Gram-law drive",
        verdict=verdict,
        lean_prediction="readout(q)=sum_i payload_i<cue_i,cue_q>; = payload_q + crosstalk; update shifts every query by dpayload*<cue_t,cue_q>; "
                        "|crosstalk|<=(M-1)*A*mu; identical cues collide fully; orthonormal cues give 0",
        organism_output=f"max abs deviation over all checks {fl(max(worst[k] for k in worst if k.startswith(('I1','I2','I3','I5','I8'))))} (float64 level); "
                        f"crosstalk/bound max ratio {fl(worst['I4_ratio_crosstalk_over_bound'])} (mu~{fl(np.mean([v for k, v in worst.items() if k.startswith('mu_seed')]))}); "
                        f"key_match vs |Gram|/16 max dev {fl(kerr)}; similar cues rho=0.8: key_match {fl(sim[0.8]['key_match'])} (>= theta_new 0.5 => routed to the old register), dense crosstalk {fl(sim[0.8]['dense_crosstalk'])}; "
                        f"organ settle agrees with Gram-law drive on {agree:.3f} (accuracy {acc:.3f}); exact-bank accuracy at 24 cues {fl(cap[24])} vs organism organ-only 0.395-0.473",
        tolerance="1e-11 for algebraic identities (float64 sums of 120 terms); 0.02 for settled register keys (thermal); >=0.9 agreement for dynamics (binomial)",
        test_file=os.path.basename(__file__),
        hypothesis_gaps="(1) T here is the exact Hebbian bank built with the organism's own triple_moments; the organism's learned T (EP replay + heterosynaptic "
                        "prune + |T|<=0.5 clip, sleep-gated) is not exactly in the span of the stored cues, so the identity is about the READ/WRITE algebra, not "
                        "about what sleep stores. (2) project_T clip and prune are nonlinear: the linear law is exact only while max|T|<=t_cap "
                        f"(here max|T|={fl(max(v for k, v in worst.items() if k.startswith('maxT_seed')))}); at {GAIN_BIG:g}x gain {frac_clipped:.0%} of entries clip and the law breaks (dev {fl(dev)}). "
                        "(3) Real inputs are noisy/masked (kappa=4, 1/3 masked), so cues are not unit/exact; the settled L answer is the PHASE of the drive "
                        "(decode is amplitude-blind). (4) Lean is real-linear; the complex organism is mapped through a doubled real family.",
        notes=f"All algebraic identities hold to float rounding on the organism's own read/write code paths. mu (max off-diagonal pair-feature coherence of the 24 W1 cues) "
              f"= {fl(np.mean([v for k, v in worst.items() if k.startswith('mu_seed')]))} (mean over 3 seeds) vs the 0.0 needed for exact addressing, yet an exact Hebbian bank still decodes "
              f"{fl(cap[24])} at 24 cues (Q1; DESIGN C1 reports 0.874): the Gram-law crosstalk does NOT explain the organism's organ-only A24 of 0.395-0.473 (D9) -- that is a realization/back-action limit "
              f"(DESIGN C2-C4), which this module's algebra cannot see. "
              f"PATTERN SEPARATION (v0.13 `similar`, rho=0.8): the Gram law gives from cue geometry alone that cosine/linear addressing cannot separate near-copies: key_match = rho = 0.8 > theta_new = 0.5 "
              f"(misroute), dense crosstalk {fl(sim[0.8]['dense_crosstalk'])}; only a nonlinear separation stage (or theta_new > rho, which the own-cue p05 ~0.54 forbids) can. "
              f"{n_pass}/{len(CHECKS)} sub-checks pass; runtime {time.time() - t0:.1f}s.",
    )
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"rows_{row['lean_module']}.json"), "w") as _fh:   # read by ../run_all.py
        json.dump([row], _fh, indent=1)
    print(json.dumps(row))
    return 0


if __name__ == "__main__":
    sys.exit(main())
