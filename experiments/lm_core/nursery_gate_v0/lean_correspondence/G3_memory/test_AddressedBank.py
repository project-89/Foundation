#!/usr/bin/env python3
"""Lean <-> organism correspondence: Foundation/Rung0_Substrate/AddressedBank.lean

Lean statements (real inner-product space V, finite cue family `cue : iota -> V`, payload : iota -> R):
  addressedBank cue payload = sum_i payload i . cue i                      (a linear superposition bank)
  cue_conditioned_linear_addressing : Orthonormal cue -> <bank, cue a> = payload a          (exact addressing)
  orthonormal_address_capacity_le_finrank : Orthonormal cue -> card iota <= finrank V        (capacity)

Organism (candidate v09/learners_v013_dev.V013d; body w1/organism_w1.py) realizes banks in three places, all checked
by CALLING the organism's own code on synthetic or world-generated inputs:
  (A) DENSE ORGAN T (16 x 120) is a linear bank over the 120 PAIR FEATURES phi_jk = z_j z_k of the sensory phasors:
      organism_w1.triad_drift reads it (dL = pairs @ T.T) and organism_w1.triple_moments is its Hebbian/EP statistic.
  (B) MOUTH / ACTION CODES: world1 Z4 Fourier codes read by organism_w1.decode (global-phase-invariant, PHASE-ONLY).
  (C) REGISTER KEYS: learners_w1.RewardSegEP.crm_key writes a key into C[register, P]; key_match reads it. A key is a
      vector in C^16 (16 sensory sites) so at most 16 mutually non-interfering addresses exist (finrank_C = 16).
Run:  python test_AddressedBank.py     (exit 0 whenever the run completes, nonzero on a crash; verdicts are compared by ../run_all.py; last stdout line = JSON row)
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


def check(name, ok, observed, predicted, tol, note=""):
    CHECKS.append(dict(name=name, ok=bool(ok), observed=observed, predicted=predicted, tol=tol, note=note))
    print(("PASS " if ok else "FAIL ") + f"{name}  observed={observed}  predicted={predicted}  tol={tol}" + (f"  [{note}]" if note else ""), flush=True)
    return bool(ok)


def fl(x, nd=6):
    return float(np.round(float(x), nd)) if abs(float(x)) > 1e-3 or float(x) == 0 else float(f"{float(x):.3e}")


import organism_w1 as ow  # noqa: E402
from organism_w1 import IU, JU, P, L, triad_drift, triple_moments, decode  # noqa: E402
import gate_v013 as G13  # noqa: E402  (the registered v0.13 harness: builds the candidate V013d)
import learners_v010_dev as V  # noqa: E402  (carries the gated langevin the learner uses)
from learners_2s import organ_off  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

N_BODY = 64


def pair_feat(z):
    """Exactly the `pairs` that organism_w1.triad_drift forms: wP[:, IU] * wP[:, JU] (masked sites are 0)."""
    return z[..., IU] * z[..., JU]


def state(z, y=None):
    w = np.zeros(z.shape[:-1] + (N_BODY,), complex)
    w[..., P] = z
    if y is not None:
        w[..., L] = y
    return w


def main():
    t0 = time.time()
    rng = np.random.default_rng(20261015)

    # ------------------------------------------------------------------ (A) dense organ T as an exact orthonormal bank
    # 8 Fourier phasor cues z_e[k] = exp(2 pi i e k / 16), e = 0..7.  Pair-feature Gram (derived, not assumed):
    #   <phi_e, phi_q> = 1/2 (<z_e,z_q>^2 - <z_e^2, z_q^2>)  = 120 delta_eq   for e,q in 0..7 (q-e = 8 would collide).
    z8 = np.exp(2j * np.pi * np.outer(np.arange(8), np.arange(16)) / 16)
    phi8 = pair_feat(z8)
    gram8 = (np.conj(phi8) @ phi8.T) / 120.0                    # unit-normalised cues c_e = phi_e / sqrt(120)
    orth_err = np.abs(gram8 - np.eye(8)).max()
    check("A0 Fourier pair-feature cues are exactly orthonormal (hypothesis of the Lean theorem holds)", orth_err < 1e-12,
          fl(orth_err), 0.0, "<1e-12 (float64 rounding of 120-term sums)")
    payload = rng.uniform(-2, 2, size=(8, 16))                  # scalar payloads, one bank per output unit i
    # organism's own Hebbian statistic: triple_moments over one synthetic sample per cue (P = z_e, L = payload_e)
    X = triple_moments(state(z8, payload)[None])                # (16,120) = (1/8) sum_e payload_e . conj(phi_e)
    T = X * (8.0 / 120.0)                                       # -> T_i = sum_e payload_e,i conj(c_e) / sqrt(120) * ...
    R = triad_drift(state(z8), T)[0]                            # organism's READ of the bank at each cue (8,16)
    err_re = np.abs(R.real - payload).max()
    err_im = np.abs(R.imag).max()
    check("A1 cue_conditioned_linear_addressing: triad_drift(T)[cue q] = payload q (real part)", err_re < 1e-12,
          fl(err_re), 0.0, "<1e-12")
    check("A2 ... and the imaginary part is zero (real payload, real Gram on this family)", err_im < 1e-12, fl(err_im), 0.0, "<1e-12")

    # same bank, but fed noisy+masked presentations (the organism's real input): Lean hypothesis (exact cue) is violated
    world = make_bandit_world(101)
    kap = 4.0
    ph = np.angle(z8)[:, None, :] + rng.vonmises(0.0, kap, size=(8, 64, 16))
    mk = np.ones((8, 64, 16), bool)
    for e in range(8):
        for j in range(64):
            mk[e, j, rng.choice(16, 5, replace=False)] = False          # 1/3 masked (W1)
    zq = np.where(mk, np.exp(1j * ph), 0.0)
    Rn = np.array([triad_drift(state(zq[e]), T)[0] for e in range(8)])   # (8,64,16)
    rel_err = np.abs(Rn.real - payload[:, None, :]).mean() / np.abs(payload).mean()
    print(f"INFO  noisy/masked-query mean |R - payload| / mean|payload| = {rel_err:.3f} (the exact-cue hypothesis fails; see AddressedBankRobustness)")

    # ------------------------------------------------------------------ (B) action codes: exact orthonormality + phase-only mouth
    gerr, dec_ok = 0.0, True
    for seed in (101, 102, 103, 104, 105):
        codes = make_bandit_world(seed).action_codes                # (4,16) Z4 Fourier codes on L
        u = np.exp(1j * codes)
        gerr = max(gerr, np.abs(np.conj(u) @ u.T / 16.0 - np.eye(4)).max())
        dec_ok &= bool((decode(u, codes) == np.arange(4)).all())
    check("B1 world1 action codes are exactly orthonormal (a 4-address bank on L; C-inner product /16)", gerr < 1e-12, fl(gerr), 0.0, "<1e-12")
    check("B2 organism_w1.decode(code_a) = a for every code (each address reads back its own)", dec_ok, bool(dec_ok), True, "exact")
    codes = make_bandit_world(101).action_codes
    u = np.exp(1j * codes)
    agree, n_tr = 0, 2000
    lin_err = 0.0
    for _ in range(n_tr):
        p = rng.uniform(0.0, 1.0, size=4)
        s = (p[:, None] * u).sum(0)                                  # bank state sum_a p_a . code_a  on L
        lin = np.real(np.conj(u) @ s) / 16.0                         # Lean linear readout <code_b, bank>
        lin_err = max(lin_err, np.abs(lin - p).max())
        agree += int(decode(s[None], codes)[0] == int(np.argmax(p)))
    check("B3 Lean linear readout of the superposed code bank returns the payloads exactly", lin_err < 1e-12, fl(lin_err), 0.0, "<1e-12")
    print(f"INFO  organism MOUTH (phase-only) argmax == argmax(payload) on {agree}/{n_tr} random positive 4-payload banks "
          f"({agree / n_tr:.3f}); the mouth discards amplitudes, so it is NOT the Lean linear readout")
    mouth_agree = agree / n_tr

    # ------------------------------------------------------------------ (C) register key bank: capacity <= finrank = 16
    org, lr = G13.build(G13.CAND, "native", 101, 0)                 # candidate V013d, fresh
    regs = lr._regs(org)
    Bn = lr.reps
    full = np.ones((1, 16), bool)

    def install_key(phases, w):
        """Carve register w for a clean full-mask cue using the learner's own settle + crm_key (the CRM running-mean key)."""
        cb, mb = np.repeat(phases[None, :], Bn, 0), np.repeat(full, Bn, 0)
        mu = lr.engage(org, regs, w)
        r = np.random.default_rng(int(1000 + w))
        with organ_off(org):
            free, _ = V.langevin(ow.init_state(r, Bn, org.N), org, r, V.STEPS, cb, mb, mu_extra=mu)
        lr.n_acc[w] = 0
        lr.crm_key(org, free, regs[w], w)

    fourier = np.angle(np.exp(2j * np.pi * np.outer(np.arange(16), np.arange(16)) / 16))   # 16 orthogonal cue phase patterns
    for e in range(16):
        install_key(fourier[e], e)
    Km = np.array([[lr.key_match(org, fourier[q][None, :], full, regs[e]) for e in range(16)] for q in range(16)])
    off = Km - np.diag(np.diag(Km))
    check("C1 16 mutually orthogonal cues -> organism key_match gives 1 on-address and ~0 off-address", off.max() < 0.02 and np.diag(Km).min() > 0.99,
          dict(off_max=fl(off.max()), diag_min=fl(np.diag(Km).min())), dict(off_max=0.0, diag_min=1.0),
          "off<0.02, diag>0.99 (thermal phase noise of the settled key, T=0.05, measured ~5e-3)")
    # a 17th address cannot be orthogonal to all 16: Parseval on the orthonormal basis gives max overlap >= 1/sqrt(16) = 0.25
    best = 1.0
    for _ in range(300):
        cand = rng.uniform(-np.pi, np.pi, 16)
        best = min(best, max(lr.key_match(org, cand[None, :], full, regs[e]) for e in range(16)))
    # anneal a bit towards the minimum to be fair to the bound
    cand = rng.uniform(-np.pi, np.pi, 16)
    cur = max(lr.key_match(org, cand[None, :], full, regs[e]) for e in range(16))
    for _ in range(300):
        c2 = cand.copy(); c2[rng.integers(16)] = rng.uniform(-np.pi, np.pi)
        v = max(lr.key_match(org, c2[None, :], full, regs[e]) for e in range(16))
        if v < cur:
            cand, cur = c2, v
    best = min(best, cur)
    bound17 = 1.0 / math.sqrt(16.0)
    check("C2 17th cue: best achievable max key_match against the 16 orthogonal keys >= 1/sqrt(16) (capacity bound, exact via Parseval)",
          best >= bound17 - 0.01, fl(best), f">= {bound17}", "tolerance 0.01 = thermal key noise (C1 measured offsets < 0.02)")

    # 24 cues (the W1 capacity-ladder size): sequentially install each key in register 0 and read all 24 cues against it
    def match_matrix(phases):
        M = len(phases)
        Km = np.zeros((M, M))
        for e in range(M):
            install_key(phases[e], 0)
            for q in range(M):
                Km[q, e] = lr.key_match(org, phases[q][None, :], full, regs[0])
        return Km

    welch24 = math.sqrt((24 - 16) / (16 * (24 - 1)))
    res24 = {}
    for seed in (101, 102, 103):
        w = make_bandit_world(seed)
        Km24 = match_matrix(w.cue_codes[:24])
        off24 = Km24 - np.diag(np.diag(Km24))
        res24[seed] = dict(max_cross=fl(off24.max()), n_pairs_ge_theta_new=int((np.triu(off24, 1) >= lr.theta_new).sum()))
    ok24 = all(v["max_cross"] >= welch24 - 0.01 for v in res24.values())
    check("C3 the 24 W1 cues in the 16-site key space cannot be orthogonal: max cross key_match >= Welch bound %.4f" % welch24,
          ok24, res24, f">= {fl(welch24)}", "tolerance 0.01 (thermal key noise)")
    pairs_ge = sum(v["n_pairs_ge_theta_new"] for v in res24.values())
    print(f"INFO  W1 24-cue ladder: {pairs_ge} cue pairs over 3 seeds have key_match >= theta_new={lr.theta_new} (false-familiar source)")

    # ------------------------------------------------------------------ verdict
    hard = [c for c in CHECKS if not c["ok"]]
    n_pass = sum(c["ok"] for c in CHECKS)
    verdict = "MISMATCH" if hard else "PARTIAL"
    row = dict(
        lean_module="AddressedBank",
        lean_decls=["cue_conditioned_linear_addressing", "orthonormal_address_capacity_le_finrank", "addressedBank"],
        organism_symbols=["organism_w1.triad_drift", "organism_w1.triple_moments", "organism_w1.decode",
                          "learners_w1.RewardSegEP.crm_key", "learners_w1.RewardSegEP.key_match", "world1.make_bandit_world(action_codes)",
                          "gate_v013.build -> learners_v013_dev.V013d"],
        check="(A) dense-organ T as an exact bank on 8 orthonormal pair-feature cues; (B) Z4 action codes orthonormal + mouth; "
              "(C) register-key capacity <= finrank 16 (Parseval/Welch) with the organism's own key_match",
        verdict=verdict,
        lean_prediction="triad_drift readout at cue q == payload q exactly for orthonormal cues; <= 16 orthogonal addresses in C^16 "
                        "(17th cue has max overlap >= 0.25; 24 cues >= Welch 0.147)",
        organism_output=f"A: max|R-payload|={fl(err_re)} (float level); B: codes Gram err {fl(gerr)}, mouth(phase-only) argmax "
                        f"agrees with payload argmax on {mouth_agree:.3f} of random banks; C: 16 Fourier keys off-diag max {fl(off.max())}, "
                        f"17th-cue best max-overlap {fl(best)} (>=0.25), W1 24-cue max cross {[v['max_cross'] for v in res24.values()]}",
        tolerance="algebra 1e-12 (float64); key readouts 0.02 abs (thermal noise of settled keys, T=0.05)",
        test_file=os.path.basename(__file__),
        hypothesis_gaps="Orthonormal+exact cue holds only for the constructed 8 Fourier pair-feature cues, the Z4 action codes and the 16-Fourier register keys. "
                        "The organism's real sensory cues (24 random-phase cues, von Mises kappa=4, 1/3 masked) are non-orthogonal: key_match cross terms reach 0.54-0.70 "
                        "and noisy/masked queries break exact addressing (rel. error %.2f). The MOUTH is phase-only (amplitude-discarding), not the linear readout "
                        "(agrees with argmax payload on %.3f of random banks). Lean counts REAL dims; the organism's matching is phase-invariant |complex inner product| so "
                        "capacity is 16 complex (not 32 real) addresses." % (rel_err, mouth_agree),
        notes="Segregated registers realize the orthonormal-address hypothesis by construction at the second stage (one-hot engagement; see RetentionPlasticity/"
              "SequentialAddressedLearning tests); the first stage (cue->register by key_match) is where the finrank=16 bound bites: 16 registers = finrank_C(P). "
              "The 24-cue ladder (A24) therefore exceeds the exact-addressing capacity (CyclicLRUThrash covers the replacement consequence). "
              f"{n_pass}/{len(CHECKS)} sub-checks pass; runtime {time.time() - t0:.1f}s.",
    )
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"rows_{row['lean_module']}.json"), "w") as _fh:   # read by ../run_all.py
        json.dump([row], _fh, indent=1)
    print(json.dumps(row))
    return 0


if __name__ == "__main__":
    sys.exit(main())
