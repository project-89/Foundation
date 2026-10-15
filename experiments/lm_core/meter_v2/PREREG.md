# Meter v2: repair and certification of the NPD and B_fb readouts, and a replay test against QC-1 (pre-registration)

**Status:** frozen before the registered run. Requested by Michael on 2026-09-29 ("Work on 3"): repair the capital/NPD
meter so the next organism (v0.9) can be read against it. This Work is instrument evidence only.

## 1. Why

QC-1 (Work lmw2-7429dc4b, Decision complete, token QC1_PARTIAL) is the program's current capital meter. It computes the
canon composite C = I_phase · N_active · K̄ · B_fb · (1 + β·NPD) on the meta-oscillator quotient (`Q_C`). Its registered
replay found:
- `Q_C` tracks learning in v0.3 (T1 6/6, Spearman 0.70), while full-graph canon C does not;
- `Q_NPD` is identically 0, so the depth term contributes nothing;
- v0.5 is an exact blind spot: the quotient is bipartite, so B_fb = 0 and `Q_C` ≡ 0;
- phase alignment `Q_I_phase` moves the wrong way (Spearman −0.37).

Two instrument defects explain the first and second gaps:
1. **NPD (Def 1.7)** never sees nesting.
   - It counts a coarsening level that does not reduce the node count as depth. Two synced modules read 2 as cliques
     and 1 as single nodes (`theory/joint_ascent/npd_dynamics.log`; kernel witness in
     `NestedDepthProgress.lean`).
   - It uses one fixed threshold at every level, so modules separated at level 0 almost never merge at level 1.
   - It reads instantaneous phases, so it flickers: 10–80 down-jumps per scenario in `npd_dynamics.log`.
2. **B_fb (Def 1.9)** is 1 − SLEM of the non-lazy walk.
   - A periodic (bipartite) walk has eigenvalue −1, so B_fb = 0 on graphs Def 1.9's own intuition calls well
     connected ("feedback is fast on well-connected graphs"; K_{n,n} is well connected).
   - Def 1.9 itself names the lazy walk (I + P)/2, with a Cheeger bound (`01_coherence_capital_product_theorem.md`
     :152-154).

## 2. Canon and prior art (read before the instrument was written)

| Source | Use |
|---|---|
| LT-01 Defs 1.7, 1.9, 1.10, 2.1; vendored `v03/canon_metrics.py` (sha256 ab6c26c1…) | every other factor, unchanged |
| QC-1 `thesis_capital/` (`quotient_capital.py`, `replay_v03.py`, `replay_v05.py`, `analyze.py`) | bit-exact replays, quotient construction, frozen T1/T2 functions: reused unchanged |
| `docs/NPD_COMPLETE_2026-07-07.md` | "NPD" names three or more disagreeing instruments; NPD_spec `.min(5)` clamp false negative |
| `NestedDepth.lean` | the canon recursion, including its non-progressing branch; repaired in `NestedDepthProgress.lean` |
| `docs/ERRATA_2026-07-09.md` E1 | the quantized-ruler lesson: resolution must be explicit, and a zero below resolution is not a zero |
| `JointCoherenceAscent.lean` | free capital (a proven Lyapunov function); not the canon composite; not used here |
| Arenas, Díaz-Guilera & Pérez-Vicente, PRL 96, 114102 (2006) | hierarchy levels as plateaus of coherence averaged over initial conditions |
| Vinck et al., NeuroImage 51 (2010), pairwise phase consistency | an unbiased phase-consistency estimator (zero expectation under independence) |
| Average linkage (UPGMA); lazy-walk mixing and Cheeger inequality (Levin, Peres & Wilmer) | standard constructions |

The corpus is silent on Tononi–Sporns–Edelman neural complexity and integration/segregation measures. They are not
used, and there is no originality claim.

## 3. Instrument (`meter_v2.py`, implementation of record)

**NPD_ms (multiscale nested depth).**
- Input: an ensemble of S = 256 independent unclamped settles (the organism's `rest`, random init; S ≥ 128 is
  enforced).
- Units: those with mean soft activation ≥ 0.5.
- Coherence: P_ij = sign(PPC)·√|PPC|. This is gauge-aware: a pair locked at any fixed offset scores ≈ 1.
- Hierarchy: average linkage on 1 − P, tracking the component count c as the similarity falls.
- **NPD_ms = the number of plateaus with 2 ≤ c < n whose width is ≥ W_MIN = 0.15.**
  - W_MIN comes from the finite-sample null: maximum spurious width is 0.073 at S = 128 and 0.033 at S = 256 (20 draws each).
  - The c < n guard counts only genuine coarsening, the rule `npdProgress` formalizes.

**B_fb_v2.**
- Canon `compute_B_fb` with ONE change: the SLEM of P_lazy = (I + P_active)/2 instead of P_active.
- This equals (1 − λ₂)/2. It equals canon/2 whenever canon's SLEM is the positive λ₂ (every modular graph tested), and
  it differs where a negative eigenvalue dominates.
- Canon's [0, 1] clip, active-set rule and weights are unchanged.

**Composites (`v2_panel.py`),** per state. Here base = I_phase·N_active·K̄ (canon), and β = the canon postulate 0.1.

| Composite | Definition |
|---|---|
| `C_canon` | base · B_fb · (1 + β·NPD_canon); asserted equal to canon C to 1e-9 |
| `C_bfb2` | base · B_fb_v2 · (1 + β·NPD_canon) |
| `C_npd2` | base · B_fb · (1 + β·NPD_ms) |
| **`C_v2`** | base · B_fb_v2 · (1 + β·NPD_ms), the Meter v2 capital |

- These are computed on the quotient graph (`Q_*`, QC-1's construction and primary) and, for cue states, on the full
  graph (`full_*`).
- NPD_ms is a per-checkpoint structural factor read from the rest ensemble.

## 4. Certification (`certify.py`; registered seed block 20260929; gate for any tracking token)

| Criterion | Test |
|---|---|
| C1 | gas and sync nulls read 0 in ≥ 19/20 draws each |
| C2 | kinematic planted depths 1, 2, 3 read exactly in ≥ 18/20 seeds each |
| C3 | dynamical (thermal hierarchical Kuramoto) depths 1 and 2 read exactly in ≥ 16/20 seeds; depth 3 reported only |
| C4 | representation invariance: two modules of 2, 8 or 32 nodes read 1, two single nodes read 0 (5/5 each) |
| C5 | one coherent module amid independent units reads 1 in ≥ 19/20 (declared semantics) |
| C6 | B_fb_v2 is never below canon/2 on 300 random graphs, equals canon/2 on 100 modular graphs, and equals the analytic values on K4,4, C8 and P8 (canon 0 on all three) |
| C7 | the canon defect is documented: canon reads 2 on two static synced cliques (m = 2, 6) at an 85° lag and 1 on two nodes, while NPD_ms reads 1 for both clique sizes |

CERTIFIED = all seven pass.

## 5. Replay test (`replay_v2_v03.py`, `replay_v2_v05.py`, `analyze_v2.py`)

**Data.** QC-1's bit-exact replays, unchanged: v0.3 all 90 jobs; v0.5 the 40 oscillator jobs. The v2 panel is added at
every capital checkpoint:
- cue states are regenerated from QC-1's own streams;
- rest settles come from new streams ([seed, 35, tag] for v0.3, [seed, 45, tag] for v0.5);
- org.rng and org.C are never touched.

**Fidelity** (INVALID if any job fails):
- QC-1's registered-rung and capital-readout checks;
- `reproduced_qc1`: the regenerated states give QC-1's replayed `Q_C` to 1e-7 at every checkpoint.

**Tests.** QC-1's frozen `contrasts`, `t1` and `t2` functions verbatim. Contrasts are v0.3 `pre` → `A_96` per body and
v0.5 `A_0` → `A_96` per arm, on cue states.
- **T1 control specificity:** per learning unit (native mean dA ≥ 0.10), dC_native > max(shuffled, frozen) in ≥ 4/5
  seeds; the version passes with ≥ 2/3 of learning units.
- **T2 tracking:** Spearman(dC, dA) ≥ 0.5 over all oscillator runs, with one-sided permutation p ≤ 0.01 (10,000
  permutations, seed 20260927).

**PRIMARY:** `Q_C_v2`, both versions.

**TOKEN:**

| Token | Condition |
|---|---|
| METER_V2_UNCERTIFIED | certification failed |
| INVALID | fidelity failed |
| METER_V2_TRACKS_LEARNING | T1 and T2 pass in both versions |
| METER_V2_DOES_NOT_TRACK | all four fail |
| METER_V2_PARTIAL | otherwise |

**SANITY** (reported): `Q_C_canon` on the same states reproduces QC-1's registered primary T1/T2 outcomes.

**SECONDARY** (description only, same tests):
- the decomposition `Q_C_canon` / `Q_C_bfb2` / `Q_C_npd2`;
- full-graph composites;
- B_fb and B_fb_v2 alone;
- NPD_ms alone;
- `Q_I_phase`;
- rest family;
- NPD_ms occupancy per unit, role and checkpoint.

## 6. Predictions (stated before the registered run; informed by the dev smokes disclosed in §7)

1. **Certification passes** (all of C1–C7). It passed on dev block 1001, with both B_fb variants.
2. **Sanity:** `Q_C_canon` reproduces QC-1 (v0.3 T1 and T2 pass; v0.5 T1 and T2 fail).
3. **PRIMARY:** `Q_C_v2` does NOT track learning in v0.3 (T1 and T2 fail) and does not pass in v0.5. The expected token
   is **METER_V2_DOES_NOT_TRACK**.
   - Reason (dev smoke, one job): canon quotient B_fb rises through v0.3 learning (0.03 → 0.50) because learning
     shrinks a dominant negative eigenvalue. Learning strengthens direct P–L bonds, and these add odd cycles to a
     near-bipartite quotient.
   - The lazy B_fb_v2 is flat (≈ 0.90), so QC-1's v0.3 tracking would be carried by the periodicity side channel,
     not by connectivity.
4. **v0.5:** `Q_C_v2` is non-zero, which ends the blind spot (dev: 0.12 where canon is exactly 0). Native ≈ frozen, so
   T1 fails.
5. **NPD_ms:** positive before learning in v0.3 modular bodies, and falling toward 0 as learning integrates modules
   (dev: 2 at `pre`, 0–1 during A). About 0 throughout v0.5.
6. **Secondary:** canon `Q_B_fb` passes T1/T2 in v0.3 and `Q_B_fb_v2` does not. `Q_K_bar` and effective rank (QC-1)
   are unaffected by this Work.

**What would change the reading:**
- Q_C_v2 passing T1/T2 in v0.3 would refute the periodicity account.
- Certification failure withholds any meter claim.
- A sanity mismatch makes the pipeline suspect.

## 7. Dev disclosures (everything tried before freezing)

- **Beds and instrument, in dev order:**
  1. single linkage on raw PLV: failed on weak top levels;
  2. unbiased PPC with average linkage: fixed it;
  3. kinematic and dynamical beds recalibrated (analytic von Mises κ per level, with a composite-order-parameter
     correction for κ₃);
  4. S raised from 128 to 256 after kinematic depth 3 read 17/20 at S = 128.
- **Seed blocks** 1000 and 1001 were used in dev and are disjoint from the registered block 20260929.
- **B_fb repair:**
  - First tried the signed normalized Fiedler value clip(1 − λ₂, 0, 1).
  - Replaced it with the lazy walk named in Def 1.9 before any registered run, because it is the canon's own
    alternative.
  - Both differ from canon only where a negative eigenvalue dominates.
- **Smokes:**
  - v0.3 modular-herm/native/seed 1: 1 job, fidelity true, trajectory quoted in §6.
  - v0.5 v05-seg-crm/{native, shuffled, frozen}/seed 1: 3 jobs, fidelity true.
  - Q_C_v2 at A_0 → A_96: native 0.119 → 0.111, shuffled → 0.080, frozen → 0.119. NPD_ms 0 except shuffled B_96 (1).
  - These smoke jobs are a subset of the registered replay. They informed §6, and no criterion was changed after them.

## 8. Claim ceiling

Instrument evidence only:
- whether the two repaired readouts are certified on planted structure;
- whether the repaired quotient capital co-moves with learning in two registered toy runs.

It does not establish:
- that capital tracks intelligence, or the reverse;
- growth, causal, capability or physical-law claims;
- a test of LMHYP-0031's capacity statement;
- a change to β_npd (still the named free postulate);
- retirement of any canon definition (that is Michael's decision, informed by this record).
