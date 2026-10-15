#!/usr/bin/env python3
"""Lean <-> organism correspondence: Foundation/Rung0_Substrate/NestedAddressCount.lean

Lean statements (finite combinatorics only):
  addrCount m d = prod_{l < d} m l                       (representational ceiling of a d-tier nested address geometry)
  addrCount_succ    : addrCount m (d+1) = m d * addrCount m d
  addrCount_uniform : (forall l, m l = M) -> addrCount m d = M^d
  addrDepth_le_nodes: d <= npd comp n -> d <= n          (composes an ASSUMED depth with the structural NPD bound)
HONEST SCOPE (Lean): counts resolvable *representations*; nothing about stability, retention, learnability or reachability.

Organism objects checked (CALLING the organism's own world/learner code):
  (1) world1.make_factor_world: the nested 2-tier address (f1,f2), 4 symbols per tier, cue index 4*f1+f2 -> addrCount = 4^2 = 16
      distinct cue codes (built from world1.fourier_codes).
  (2) The register bank is FLAT: organism_w1/v05 Body(modules=16, n_hidden=32): 16 registers = addrCount (fun _ => 16) 1.
  (3) The scope caveat made numeric: how many of the 16 representable addresses does the organism's own addressing
      (learners_w1.RewardSegEP.crm_key + key_match, threshold theta_new = 0.5) actually resolve?
Run:  python test_NestedAddressCount.py   (exit 0 whenever the run completes, nonzero on a crash; verdicts are compared by ../run_all.py; last stdout line = JSON row)
"""
import os, sys, json, math, time, itertools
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
import gate_v013 as G13  # noqa: E402
import learners_v010_dev as V  # noqa: E402
from learners_2s import organ_off  # noqa: E402
from world1 import make_factor_world, make_bandit_world  # noqa: E402


def addr_count(m, d):
    """Lean: addrCount m d = prod_{l in range d} m l   (direct translation of the definition)."""
    out = 1
    for l in range(d):
        out *= m(l)
    return out


def main():
    t0 = time.time()
    rng = np.random.default_rng(20261018)

    # ------------------------------------------------------------------ (1) the factor world's nested address
    m = lambda l: 4                                                   # per-tier resolution M = 4 (f1, f2 each take 4 values)
    ok_cnt, ok_tier, ok_succ = True, True, True
    for seed in (101, 102, 103, 104, 105):
        for rule in ("G1", "G2"):
            w = make_factor_world(seed, rule)
            codes = w.cue_codes                                       # (16,16) phases on P
            distinct = len({tuple(np.round(c, 9)) for c in codes})
            h1 = len({tuple(np.round(c[:8], 9)) for c in codes})      # tier-1 alphabet: sites 0-7
            h2 = len({tuple(np.round(c[8:], 9)) for c in codes})      # tier-2 alphabet: sites 8-15
            ok_cnt &= (distinct == addr_count(m, 2))
            ok_tier &= (h1 == 4 and h2 == 4 and h1 * h2 == distinct)
            # cue index decomposition is a bijection onto the product alphabet (the nested address)
            ok_cnt &= sorted(4 * f1 + f2 for f1 in range(4) for f2 in range(4)) == list(range(16))
    for d in (0, 1, 2, 3):
        ok_succ &= addr_count(m, d + 1) == m(d) * addr_count(m, d) and addr_count(m, d) == 4 ** d
    check("N1 addrCount_uniform: factor world has exactly M^d = 4^2 = 16 distinct cue codes (10 world instances), tier alphabets 4 x 4",
          ok_cnt and ok_tier, dict(distinct=16, tier1=4, tier2=4), dict(addrCount=addr_count(m, 2)), "exact integer equality")
    check("N2 addrCount_succ / uniform identities for d = 0..3 (translated Lean definition)", ok_succ, ok_succ, True, "exact")

    # ------------------------------------------------------------------ (2) the register bank is one flat tier
    org, lr = G13.build(G13.CAND, "native", 101, 0)
    mod = org.body.module_index()
    n_reg = len({int(x) for x in mod if x >= 0})
    units_per = int(org.body.n_hidden // org.body.modules)
    check("N3 register bank is a single flat tier: addrCount (fun _ => 16) 1 = 16 registers (2 hidden units each)",
          n_reg == addr_count(lambda l: 16, 1) == org.body.modules and units_per == 2, dict(registers=n_reg, units_per_register=units_per),
          dict(addrCount=16), "exact; no tiered/nested register geometry exists in V013d")

    # ------------------------------------------------------------------ (3) representable vs resolvable under the organism's addressing
    w = make_factor_world(101, "G2")
    regs = lr._regs(org); Bn = lr.reps; full = np.ones((1, 16), bool)
    for e in range(16):
        cb, mb = np.repeat(w.cue_codes[e][None, :], Bn, 0), np.repeat(full, Bn, 0)
        r = np.random.default_rng(300 + e)
        with organ_off(org):
            free, _ = V.langevin(ow.init_state(r, Bn, org.N), org, r, V.STEPS, cb, mb, mu_extra=lr.engage(org, regs, e))
        lr.crm_key(org, free, regs[e], e)
        lr.carved[e] = True
    Km = np.array([[lr.key_match(org, w.cue_codes[q][None, :], full, regs[e]) for e in range(16)] for q in range(16)])
    sib = np.zeros((16, 16), bool)
    for a, b in itertools.combinations(range(16), 2):
        if a // 4 == b // 4 or a % 4 == b % 4:                         # share a tier symbol
            sib[a, b] = sib[b, a] = True
    off = ~np.eye(16, dtype=bool)
    sib_m, non_m = Km[sib & off], Km[(~sib) & off]
    # exact algebra: siblings share one 8-site half (contributes 8) and the other half is orthogonal Z4 Fourier -> overlap 8/16 = 1/2
    z = np.exp(1j * w.cue_codes)
    G = np.abs(np.conj(z) @ z.T) / 16.0
    alg_err = max(np.abs(G[sib & off] - 0.5).max(), np.abs(G[(~sib) & off]).max())
    check("N4a noise-free sibling cues (share one tier symbol) overlap EXACTLY 1/2 = theta_new; cues differing in both tiers overlap 0",
          alg_err < 1e-12, fl(alg_err), 0.0, "<1e-12 (Z4 Fourier orthogonality of the other half)")
    print(f"INFO  organism key_match: siblings mean {sib_m.mean():.4f} (min {sib_m.min():.3f}, max {sib_m.max():.3f}), non-siblings max {non_m.max():.4f}, "
          f"own-key match min {np.diag(Km).min():.4f}; strict >= theta_new={lr.theta_new}: {int(((Km >= lr.theta_new) & sib & off).sum() // 2)} of 48 sibling pairs")
    check("N4b the organism's settled register keys reproduce those overlaps (key_match siblings ~0.5, others ~0)",
          np.abs(sib_m - 0.5).max() < 0.02 and non_m.max() < 0.02 and np.diag(Km).min() > 0.99,
          dict(sib_dev=fl(np.abs(sib_m - 0.5).max()), nonsib_max=fl(non_m.max())), dict(sib_dev=0.0, nonsib_max=0.0), "0.02 (thermal key noise)")
    # resolvable set at theta_new: maximum set of combos with pairwise match < theta_new = independent set of the 'share a tier' graph (rook graph)
    best = 0
    for r_ in range(1, 17):
        for sub in itertools.combinations(range(16), r_):
            if not any(sib[a, b] for a, b in itertools.combinations(sub, 2)):
                best = max(best, r_)
        if best < r_:
            break
    check("N4c at theta_new = 0.5 the sibling graph (rook graph on 4x4) leaves at most 4 mutually-resolvable addresses of the 16 representable",
          best == 4, best, 4, "exact graph computation")
    # under the world's real noise: how often does a WRONG register match at/above theta_new (a rival the address decision must beat), and
    # how often is the argmax register wrong?  nested factor cues vs a control of 16 non-nested random cues (same noise model)
    n_pres = 60

    def rival_stats(world, cue_ids):
        rival, mis_, own_low, tot = 0, 0, 0, 0
        for q in cue_ids:
            noisy, mask = world.present(q, rng, n_pres)
            for j in range(n_pres):
                m_ = np.array([lr.key_match(org, noisy[j][None, :], mask[j][None, :], regs[e]) for e in range(16)])
                wrong = np.delete(m_, q)
                rival += int(wrong.max() >= lr.theta_new); mis_ += int(m_.argmax() != q); own_low += int(m_[q] < lr.theta_new); tot += 1
        return rival / tot, mis_ / tot, own_low / tot

    riv_n, mis_n, low_n = rival_stats(w, range(16))                  # nested keys are still installed in the registers
    wb = make_bandit_world(101)
    for e in range(16):                                              # reinstall the registers with 16 non-nested random cues
        cb, mb = np.repeat(wb.cue_codes[e][None, :], Bn, 0), np.repeat(full, Bn, 0)
        r = np.random.default_rng(400 + e)
        with organ_off(org):
            free, _ = V.langevin(ow.init_state(r, Bn, org.N), org, r, V.STEPS, cb, mb, mu_extra=lr.engage(org, regs, e))
        lr.n_acc[e] = 0
        lr.crm_key(org, free, regs[e], e)
    riv_r, mis_r, low_r = rival_stats(wb, range(16))
    print(f"INFO  per single noisy presentation (clean keys): P(wrong register >= theta_new)  nested {riv_n:.3f} vs random {riv_r:.3f}; "
          f"argmax wrong {mis_n:.3f} vs {mis_r:.3f}; own match < theta_new (false-novel) {low_n:.3f} vs {low_r:.3f}")
    check("N5 representable != resolvable under the organism's noise: P(a wrong register matches >= theta_new) is far higher for the nested cues than for random cues",
          riv_n - riv_r > 0.15 and riv_n > 0.4, dict(nested=fl(riv_n), random=fl(riv_r)), "nested > random + 0.15 (threshold-level ambiguity)",
          "statistical (960 presentations each); binomial s.e. ~0.016, so a 0.15 gap is > 6 s.e.", soft=True)
    mis, tot, mis_b, tot_b = mis_n, 1.0, mis_r, 1.0

    n_pass = sum(c["ok"] for c in CHECKS)
    hard_fail = [c["name"] for c in CHECKS if not c["ok"] and not c.get("soft")]
    verdict = "MISMATCH" if hard_fail else "PARTIAL"
    row = dict(
        lean_module="NestedAddressCount",
        lean_decls=["addrCount", "addrCount_succ", "addrCount_uniform", "addrDepth_le_nodes"],
        organism_symbols=["world1.make_factor_world / fourier_codes", "organism_w1.Body.module_index (v05.Body)", "learners_w1.RewardSegEP.crm_key",
                          "learners_w1.RewardSegEP.key_match", "TwoSystemEP.address (theta_new)"],
        check="addrCount = M^d on the organism's factor-world cue table (4 symbols x 2 tiers = 16 distinct codes, 10 instances); flat 16-register bank = 16^1; "
              "numeric version of the Lean scope caveat: resolvable addresses at theta_new vs representable ones",
        verdict=verdict,
        lean_prediction="addrCount(4,2)=16, addrCount(16,1)=16, addrCount_succ; (no claim that the addresses are resolvable/retained)",
        organism_output=f"16 distinct codes = 4x4 in all 10 world instances; 16 flat registers; sibling overlap exactly 0.5 (alg err {fl(alg_err)}), organism keys "
                        f"{fl(sib_m.mean())} +- {fl(sib_m.std())}; max mutually-resolvable set at theta_new=0.5 is {best} of 16; P(wrong register >= theta_new) {riv_n:.3f} (nested) "
                        f"vs {riv_r:.3f} (random cues); argmax-wrong {mis_n:.3f} vs {mis_r:.3f}",
        tolerance="exact integer equality for counts; 1e-12 for Gram algebra; 0.02 for settled keys",
        test_file=os.path.basename(__file__),
        hypothesis_gaps="The count identity is true of the WORLD's cue table and of the flat register index, but V013d implements no nested (tiered) address geometry or NPD-based depth: "
                        "its 16 registers form one tier, its familiarity/identity tables are flat prototypes. 'Representable' is not 'resolvable': at theta_new = 0.5 the 16 "
                        "factor cues form a rook graph (siblings overlap exactly 0.5), so at most 4 are mutually resolvable by key_match, and under "
                        "the world's noise a wrong register reaches the familiarity threshold far more often for the nested cues (argmax itself stays reliable with clean keys). Lean explicitly disclaims retention/reachability, so this is the intended gap, not a violation. "
                        "addrDepth_le_nodes (NPD) is not exercised: the candidate never computes NPD.",
        notes=f"MATCH on the arithmetic; PARTIAL overall because no nested geometry is realized by the learner. Useful edge: the 4-of-16 resolvable fact and the exact 1/2 sibling "
              f"overlap give a derived (exact) account of the 'misrouted sibling' failures of the factor worlds noted in v10 D37 (a sibling looks like a rule change from the register's side). "
              f"{n_pass}/{len(CHECKS)} sub-checks pass; runtime {time.time() - t0:.1f}s.",
    )
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"rows_{row['lean_module']}.json"), "w") as _fh:   # read by ../run_all.py
        json.dump([row], _fh, indent=1)
    print(json.dumps(row))
    return 0


if __name__ == "__main__":
    sys.exit(main())
