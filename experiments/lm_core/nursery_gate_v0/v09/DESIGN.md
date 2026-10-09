# Organism v0.9: design (dev log; frozen only in a pre-registration)

Inputs:
- the v0.8 dev log (`../v08/DESIGN.md`);
- driven-lattice §6–10 (branch `claude/driven-lattice`);
- the SSC Decision (main: `experiments/lm_core/ssc/`).

Dev seeds are 101–108. Registered seeds will be fresh (11–15).

## D1/D1b: a DG-like sparse expansion of the raw cue (`probe_d1_dg_addressing.py`, `probe_d1b_factor.py`) — NEGATIVE

**Method:** A2's decision model. A fixed random complex expansion 16 → M with k-winners-take-all, against raw 16-site
matching, for M ∈ {64…1024} and k/M ∈ {1/32…1}.

**Result:** the expansion WORSENS single-presentation addressing at every setting. Total error (false-familiar +
false-novel + misroute):

| Set | raw16 | best DG |
|---|---|---|
| bandit12, n = 1 | 0.035 | 0.065 (512, k = 128) |
| factor16, n = 1 | 0.12 | 0.19 |

- At W1 noise (κ 4 on every site, 1/3 masked), sparse codes split noisy copies of the same cue as readily as they
  separate different cues.
- Raw-cue addressing is already near its floor: n = 2 pooled presentations give 0.0025.
- The v0.8 addressing failure is therefore physical-key selectivity (A4) and early-sample ambiguity (A6), not cue
  overlap.
- The driven-lattice §7 gain came from a lower-noise regime (30% randomized sites, no per-site jitter).

## D3: evidence-accumulated addressing — DEPRIORITIZED

W1 presents one cue per episode in shuffled order, so pooling same-cue evidence requires the identity the organism
does not have. Pooling noisy pending entries is A6's regime, which needs 8–16 samples.

## D4: consolidate only well-sampled clusters (`n_min`) (`../v08/probe_c2_g2fix.py`, D4=1) — NEGATIVE

**Setup:** G2 suite, dev seeds 101–104, generative prototype replay. `prototype_nocc` reproduces v0.8's C5 exactly
(4/4 seeds).

| Arm | G2 held-out (mean) | Organ-only |
|---|---|---|
| prototype_nocc (n_min 1) | 0.335 | 0.368 |
| n_min 3 | 0.260 | 0.293 |
| n_min 6 | 0.182 | 0.224 |
| n_min 6 + cold commit | 0.188 | 0.234 |

- Monotone harm. The C5 suspect ("early prototypes are too noisy, so wait for well-sampled clusters") is refuted:
  early consolidation of thinly sampled clusters helps more than its noise hurts.
- The G2 gap to the oracle (0.48–0.56, C1/C4) is not cluster purity (C5), coverage history (C4), or early prototype
  fidelity (D4).

## D2: register recruitment (`learners_v09.py`, `probe_d2_recruit.py`, `probe_d2b_dupes.py`) — NEGATIVE and CONFOUNDED

**Setup:** 4 dev seeds, vote_fam evaluation.

| | fixed16 | fixed32 | grow16_32 |
|---|---|---|---|
| A12 | **0.707** | 0.469 | 0.469 |
| A24 | **0.407** | 0.263 | 0.263 |
| A after A | **0.903** | 0.786 | 0.786 |
| B after B | **0.670** | 0.510 | 0.510 |
| A after B | **0.842** | 0.701 | 0.701 |

1. **grow16_32 ≡ fixed32 exactly, by construction.** fixed32 takes free registers in index order and never recycles until
   all are carved; recruitment activates dormant registers in the same order; uncarved registers are silent in both.
   On-demand activation adds nothing beyond having the pool.
2. **The 32-register body is worse everywhere, but not because of capacity or duplicates.** D2b and D2c, set A (6
   cues, no recycling in any arm):

| Arm (set A) | Accuracy | Registers per cue | Misroutes |
|---|---|---|---|
| fixed16 | 0.90 | about 2 | ≈ 0 |
| fixed32 | 0.79 | about 2 | ≈ 0 |
| 64-hidden body with 16 alive | 0.82 | — | — |
| 64-hidden body with dormant registers fully disconnected (mask and C zeroed) | 0.79 | — | — |

3. **Cause:** the body's construction depends on its module count.
   - The inter-module inhibition −2λ(Σ_{m'≠m} A_m')w sums over every module, dormant ones included.
   - `build_structure`'s random draws are laid out by module count, so the live registers get different initial
     couplings.
   - A clean growth test therefore needs a body where adding a module leaves existing modules' dynamics and
     initialisation unchanged (D5).

## D5: true structural growth (`learners_v09.StructuralGrowthV09`, `probe_d2_recruit.py` with D5=1) — NEGATIVE

**Primitive:** the organism IS the 16-register body until it recruits. Recruitment appends a module:
- new units are wired as `build_structure` wires a hidden module, with bonds drawn from a dedicated stream;
- the body, inhibition and module index grow with it.

**Regression:** A after A is bit-identical to fixed16 on 4/4 seeds, since nothing grows during A.

**Results (4 dev seeds):**

| | fixed16 | sgrow16 |
|---|---|---|
| A12 | **0.707** | 0.540 |
| A24 | **0.407** | 0.252 (chance) |
| B after B | **0.670** | 0.601 |
| A after B | **0.842** | 0.592 |

- Growth fires in almost every run and reaches the 16-module cap, because false-novel decisions keep requesting
  registers.
- Once the cap is reached, recycling is as frequent as before (A24 about 1,100–1,570 recycles for 24 cues).

**Verdict:**
- Register capacity is not the W1 bottleneck. Adding registers, whether pre-allocated (D2) or grown (D5), hurts.
- The bottleneck is REGISTER CHURN from false-novel addressing (the A2/A4/A6 noise floor): thousands of re-carvings.
- Growth gated on novelty amplifies the churn. Any future growth must be gated by a far stronger collision signal than
  one novel presentation.

## Where v0.9 stands (2026-10-01)

- None of D1 (DG expansion), D4 (n_min), D2 (recruitment) or D5 (structural growth) improves on v0.8. All four are
  negative, with reasons established.
- The best organism remains v0.8: the reconsolidation gate plus vote_fam read. It has dev evidence (B1/B2: G1 held-out
  0.88, A after B about 0.74) and is NOT yet registered.
- **Next lever:** reduce false-novel carving, i.e. register churn. For example:
  - carve only after a novel cue fails twice;
  - or let the organ answer novel cues until its own confidence fails.

## D6: churn levers (`learners_churn.ChurnV09`, `probe_d6_churn.py`, `analyze_d6.py`) — SMALL, MIXED; churn is a symptom

**Setup:**
- 4 dev seeds, ladder and bandit suites, vote_fam evaluation.
- Baseline: D5 fixed16. Regression job (none/bandit/101) reproduces it EXACTLY.
- Every lever acts only on the novel branch of the address decision. When it declines to carve, the presentation
  takes the existing no-register path: the organ answers, and the presentation is archived as reg −1 when rewarded.

**The three levers:**
- **staleonly:** recycle only uncommitted registers idle ≥ 48 episodes.
- **strike2:** carve only when a novel-read presentation matches (raw cue cosine ≥ 0.475, set from W1 noise
  statistics before any organism run) an earlier FAILED novel-read presentation.
- **organfirst:** the organ answers novel-read cues while it is confident (≥ τ_conf), unless they match a pending
  failure.

| Arm (4 seeds) | A12 | A24 | A after A | B after B | A after B | A24 recycles |
|---|---|---|---|---|---|---|
| fixed16 | 0.707 | 0.407 | 0.903 | 0.670 | 0.842 | about 1,000 |
| organfirst | **0.788** (+0.08, 3/4) | 0.459 (+0.05, 3/4) | 0.891 | 0.644 | 0.861 | about 800 |
| staleonly | 0.732 (+0.03) | 0.422 (+0.02) | 0.903 | **0.724** (+0.05, 3/4) | 0.819 | about 200 |
| strike2 | 0.752 (+0.05) | 0.395 (−0.01) | 0.877 | 0.622 | 0.859 | about 330 |

1. **No lever is a clear win.** Every effect is ≤ +0.08 and mixed across suites; with 4 seeds this is within seed
   noise. None moves a Gate rung: R4 still fails on the weak seeds (staleonly B by seed: 0.84, 0.81, 0.57, 0.68).
2. **CHURN IS A SYMPTOM, not the A24 bottleneck.**
   - staleonly cuts A24 recycling about 5× (about 1,000 → about 200).
   - strike2's pending matches are 70–75% true at A24 and about 90% true at A12/bandit.
   - Yet A24 moves by only +0.015 / −0.01.
   - With eviction blocked, only 5–8 of the 16 registers commit at A24.
   - The 8 overflow cues (600–780 refused evictions) learn only through the organ. Their archive entries
     (reg −1, about 70) fall into ONE register-balanced replay bucket, so each overflow cue receives about
     1/(17 × 8) of sleep replay.
3. **Revised diagnosis.** In the over-capacity regime the slow system has to absorb the overflow. With register-balanced
   replay it cannot, because overflow cues are starved of replay. Reducing churn without fixing consolidation of the
   overflow buys nothing.

**Next: D7.** staleonly + cluster-balanced replay against none + cluster, on the ladder. Clusters of archived cues
are balanced in place of register buckets, so each overflow cue gets its own share of replay.

## D7: overflow consolidation (`probe_d6_churn.py`, ARMS=… +cluster, SUITES=ladder) — SMALL

Ladder suite, 4 dev seeds. Paired deltas against D5 fixed16:

| Arm | A12 | A24 | A24 recycles | A24 committed |
|---|---|---|---|---|
| fixed16 (D5) | 0.707 | 0.407 | about 1,000 | about 2 |
| none + cluster replay | 0.694 (−0.01) | 0.449 (+0.04, 2/4) | about 1,040 | 1–4 |
| staleonly (D6) | 0.732 | 0.422 | about 200 | 5–8 |
| staleonly + cluster replay | **0.760** (+0.05, 3/4) | **0.461** (+0.05, 3/4) | about 200 | 3–5 |

- Balancing sleep replay over cue clusters, instead of register buckets, helps A24 a little: +0.04, or +0.05 together
  with the eviction guard.
- A24 stays near 0.45, far below the 0.70 that a usable over-capacity organism would need.

**Where the D series leaves v0.9 (D1–D7, 2026-10-07).**
- No lever on the v0.8 architecture moves any W1 measure by more than about +0.08 on dev seeds. The levers tried:
  - addressing (D1);
  - consolidation selection (D4);
  - capacity (D2, D5);
  - churn (D6);
  - replay balance (D7).
- In the over-capacity regime the binding constraint is the SLOW SYSTEM's consolidation rate. The organ T learns
  overflow cues through sleep replay, which is:
  - capped at 128 archived entries;
  - accepted only when slow accuracy does not drop;
  - limited to s_replay = 288 steps per sleep.
  
  It reaches about 0.45 on 24 cues. G2 organ-only is about 0.37 (C-series).
- The next step is an architectural question, not another lever: how fast and how much can the triadic organ learn
  from replay? That needs an organ-capacity probe (organ-only learning curves vs replay budget, archive size and
  acceptance rule) before any v0.9 design.

## L1: the addressing floor is a property of the world's channel (`law_l1_separability.py`, `scipy_free_bessel.py`) — LAW HOLDS

The literal match statistic of A2/A6 is derived in closed form from canon's Bessel ratio R₀(κ) = I₁/I₀
(`ChannelCapacity.lean`), with no fitted parameters. Here d is the number of sensory sites, f the observed fraction,
n the presentations pooled into the prototype, and K the number of carved keys competing.

**The three laws:**
- **Self:** S(n) = f R₀² / √(1/n + (1 − 1/n) f R₀²). It tends to √f·R₀ as n → ∞.
- **Other (one cue):** Rayleigh with σ² = 1/(2d). Mean √(π/4d), p95 √(ln 20 / d).
- **Best of K others:** P(max < x) = (1 − e^{−d x²})^K.

**W1 (κ 4, d 16, f 11/16; R₀ 0.8635) vs measured:**

| Quantity | Law | Measured |
|---|---|---|
| self mean, n = 1 / 4 / 16 / 32 | 0.513 / 0.644 / 0.696 / 0.706 | A6: 0.536 / 0.657 / 0.706 / 0.717 |
| other mean / p95 | 0.222 / 0.433 | A6: 0.222–0.226 / 0.420–0.438 |
| best of 11: mean / p95 | 0.426 / 0.579 | A2: 0.42 / 0.56–0.58 |
| false-familiar at θ 0.5, K = 11 / 23 | 0.18 / 0.35 | A2: 0.15 / 0.29 |
| self p05 (delta method) | 0.04–0.05 low at d 16 | accurate by d 64 |

**Design law, checked by simulating the generative model:**
- The other-cue floor scales as 1/√d (p95 0.433 / 0.306 / 0.216 at d = 16 / 32 / 64).
- The self-match mean is nearly d-independent.
- At d ≥ 32, ONE presentation separates cues (d = 32: self p05 0.375 > other p95 0.298). At d = 16 it does not.
- K (register count) enters only logarithmically, through ln(K/α).

**Reading:**
- The single-presentation ambiguity behind false-novel carving, churn and the gate's revision cost (A2–A6, D6) is a
  CHANNEL property of W1: κ, d, f. It is not an organism defect.
- More registers cannot fix it (K enters as ln K).
- A random expansion cannot fix it either (D1). Expansion adds dimensions but no independent noise samples, so the
  effective d is unchanged.
- Only more independent evidence can: more sites, or pooled presentations.
- The organism's PHYSICAL keys are worse than this literal-statistic limit (A4: own mean 0.677, other-best p95 0.737),
  so the coupling keys do not reach the channel limit. That gap is an organism property.

**Formalization target.** The mean law and the Rayleigh other-cue law are elementary given canon R₀. Lean would need
the von Mises characteristic function E e^{iε} = R₀(κ), which `ChannelCapacity`/`Bessel` already carry, plus a
finite-sum ratio bound.

## L2: cyclic LRU thrash, kernel-checked (`Foundation/Rung0_Substrate/CyclicLRUThrash.lean`)

**Proven** (Mathlib only; axioms propext, Quot.sound, Classical.choice; no sorry):
- `lru_every_access_misses` / `lru_zero_hits`: a strictly cyclic stream of n > R items through an LRU bank of R
  registers misses on EVERY access.
  - So a per-register success streak that advances only on hits never exceeds 1.
  - So no register reaches a commit streak ≥ 2.
- `admitRun_eq` / `admit_hit_iff`: the never-evict (admission) policy holds items 0, …, R − 1 once full. After that,
  exactly R of every n accesses hit.

**W1-sized instance** (#eval: 24 cues, 16 registers, 2,304 accesses): LRU gives 0 hits, admission 1,520.

**What it explains.** The A24 mechanism class: a cyclic working set larger than the bank under LRU recycling.

**What it does not cover:**
- the shuffled-cycle presentation order, where the LRU hit rate is small but nonzero;
- the reason the eviction guard's retained registers still commit rarely (D6: 5–8 of 16), which comes from addressing
  noise (L1) and gate dynamics.

**Status.** Dev file only. It is not yet imported in Foundation.lean or the registry. Admitting it as a node needs the
import, `foundationctl render` and a formal Work (formal_check.py + manifest, as for NestedDepthProgress).

## D8: is the W1 organism settle-limited? (`probe_d8_settle.py`) — NO

**Harness bug, found and corrected.** The first run patched the module constant STEPS, but every response path settles
for `org.phys.query_steps`, so "4×" was really 1×: identical numbers on all 48 evaluations.
- The bugged log is kept as `probe_d8_settle_BUGGED_noopPatch.{log,json}`.
- The fix swaps `org.phys` for a copy with 4× `query_steps` during evaluation only. A spy confirmed langevin receives
  3,200 steps.

**Result** (4 dev seeds; training unchanged; each evaluation at 1× and 4×):

| Suite | 4× settle vs 1× |
|---|---|
| G2 held-out | WORSE on 4/4 seeds (e.g. 0.31 → 0.19, 0.17 → 0.13) |
| G1 held-out | unchanged |
| bandit A | mixed (+0.10, +0.12, −0.01, −0.03) |

Meter dev K's finding (v0.3 EP is settle-limited) does NOT transfer to the W1 organism. Longer settles are not a lever.

## D9: organ capacity (`probe_d9_organ.py`) — THE ORGAN IS BETTER THAN THE READ, AND ITS CAPACITY BINDS AT 24 CUES

Ladder suite, 4 dev seeds. Organ-only means registers quenched, scored on fresh evaluation presentations.

| Arm | A12 | organ-only 12 | A24 | organ-only 24 | Δorgan24 vs base |
|---|---|---|---|---|---|
| base (v0.8) | 0.707 | **0.825** (> A12 on 4/4) | 0.407 | 0.395 | — |
| replay ×4 | 0.747 | 0.819 | 0.346 | 0.340 | −0.054 (0/4) |
| archive ×4 | 0.703 | 0.832 | 0.423 | **0.454** | +0.059 (3/4) |
| accept every sleep | 0.714 | 0.762 | 0.388 | 0.379 | −0.015 (0/4) |
| all (+ cluster replay + staleonly) | 0.756 | 0.785 | 0.436 | 0.408 | +0.014 |

1. **On 12 cues the organ ALONE beats the two-system vote_fam read (0.825 vs 0.707, 4/4).** The read policy discards
   about 0.12 of what the organ already knows. With the registered v0.8 result (the sleep-free v0.6 organ beats v0.8
   on G1, G2, B and A24), this is the clearest evidence so far that the registers act as a READ LIABILITY, not an
   asset. Their only registered benefit is immediate A-after-B interference protection.
2. **On 24 cues the organ is the ceiling:** organ ≈ system ≈ 0.40.
   - More archive helps a little.
   - More replay HURTS, plausibly interference inside T from overtraining recent clusters.
   - Acceptance is not binding: base sleeps are almost all accepted anyway.
   - No knob gets past about 0.45, close to the registered v0.6 organ's A24 of 0.473. So about 0.45 at 24 cues looks
     like the triadic organ's own capacity under W1, whatever trains it (online or by replay).

**Design consequence for v0.9 — invert the roles:**
- The ORGAN is the primary answerer.
- Registers protect the organ from interference by replaying their contents into it (CLS proper). They do not answer.
- Any register read must be gated to cases where the organ is not confident.

**The open scientific question is the organ's capacity law:** how T capacity scales with body size, t_cap and code
geometry. It is a theory target in the L1 style.

## C1–C4: the organ's capacity ceiling is BACK-ACTION, not representation (`law_c1..c4_*.py`)

**The organ.** H_T = −Re Σ T_{i,jk} conj(w_i) w_j w_k, with T a 16 × 120 complex tensor and |T| ≤ t_cap = 0.5. It is a
linear map from the 120 pairwise products of the sensory phasors to the 16 output units.

### C1: representational capacity (feature space; W1 cues, κ 4, 1/3 masked; 4 dev seeds)

| Cues | Optimal linear (ridge LS, capped) | Hebbian correlation memory | Organism organ-only (measured) |
|---|---|---|---|
| 12 | 0.979 | 0.974 | 0.825 (D9) |
| 24 | 0.909 | 0.874 | 0.395 (D9) / 0.473 (registered v0.6) |

T can REPRESENT 24 cues at about 0.9, so the ceiling is not capacity. The W1 ladder pool tops out at 24. An analytic
crosstalk column was mis-normalized and was dropped.

### C2: implant LS / Hebbian T into a real organism (fresh body, organ-only settle)

| Cues | LS (max \|T\| = cap) | Hebbian (max = cap) | Saturated scalings | Untrained |
|---|---|---|---|---|
| 12 | 0.63 | 0.51 | worse | 0.26 |
| 24 | 0.50 | 0.40 | worse | 0.25 |

A REALIZATION gap: the dynamics do not express the ideal T.

### C3: larger caps make it WORSE

| Cues | cap 0.5 | cap 1 | cap 2 | cap 4 | cap 8 |
|---|---|---|---|---|---|
| 12 | 0.61 | 0.43 | 0.32 | 0.28 | 0.27 |
| 24 | 0.52 | 0.34 | 0.28 | 0.26 | 0.25 |

### C4: back-action — raise the EAR clamp on P (W1 clamp 6)

| Cues | cap 0.5, clamp ×1 | ×4 | ×16 | cap 2, ×1 | ×4 | ×16 |
|---|---|---|---|---|---|---|
| 12 | 0.60 | 0.93 | **0.98** | 0.32 | 0.64 | 0.95 |
| 24 | 0.49 | 0.81 | **0.91** | 0.27 | 0.51 | 0.80 |

**Mechanism.** H_T is an energy term, so it is RECIPROCAL. The T that drives L from sensory pairs also exerts a torque
on P (dP_j = Σ conj(S) w_i conj(w_k)) and pulls the sensory phases off the cue.
- With a stiff clamp, the real organism reaches the feature-space optimum: 0.98 / 0.91, against LS's 0.979 / 0.909.
- At W1's clamp, back-action corrupts the very features the organ reads.
- A stronger T corrupts them more (C3).

**Candidate law (reciprocal-memory capacity).** The readable capacity of an energy-based (gradient, EP-legal) memory is
its representational capacity reduced by input corruption from the readout's back-action. The governing parameter is
the clamp stiffness relative to the back-action torque. A feedforward map of the same parameters has no such term.
This is the physical price of reciprocity, and it is a Lean target: a stationary-point bound on the sensory phase
deviation.

### Next: D10

Does the organism LEARN to use the capacity when it trains with a stiff clamp? Arms: v0.8 two-system ×16, v0.6
organ ×1, v0.6 organ ×16; ladder, G1 and G2, with organ-only readouts.

## D10: TRAINING with a stiff cue clamp (`probe_d10_clamp.py`) — v0.8 at clamp ×16 is a large step

Four dev seeds. Each cell is mean normal-read / ORGAN-ONLY accuracy. The ×1 baselines for v0.8 come from D5/D8/D9
(exact-regression harness).

| Arm | G1 held-out | G2 held-out | A12 | A24 |
|---|---|---|---|---|
| v0.8 two-system ×1 (baseline) | ~0.88 | ~0.24 | 0.707 / 0.825 | 0.407 / 0.395 |
| **v0.8 two-system ×16** | **0.988 / 0.993** | **0.497 / 0.599** | 0.712 / **0.814** | **0.567** / 0.528 |
| v0.6 organ ×1 | 0.926 | 0.417 | 0.627 | 0.374 |
| v0.6 organ ×16 | 0.292 (collapse) | 0.125 | 0.271 | 0.250 |

**v0.8 at ×16:**
- G1 is near-perfect.
- G2 doubles.
- A24 rises by 0.16.
- The organ-only read is best on G2 and A12, and the vote_fam read is best on A24.

**The online single-system v0.6 learner COLLAPSES at ×16.** The stiff clamp works when the organ is trained by
register-quenched sleep replay (v0.8), not by v0.6's online writes. Not yet diagnosed.

**Next: D11.** Bandit (R2/R4/R5/retention) dose at ×4/×16/×32; frozen and shuffled controls at ×16 for G1/G2; ladder
dose; chain at ×16. This is the evidence needed before a v0.9 registration.

## C5: the reciprocity tradeoff, tested (`law_c5_optimum.py`)

**Setup.** The implanted least-squares organ, 24 cues, organ-only accuracy, a 16-point log grid of caps
(2⁻¹² … 2³), at clamp ×1 / ×4 / ×16.

| Clamp | Back-action edge (half-drop cap) | Argmax cap | Peak | Noise edge (half-rise cap) |
|---|---|---|---|---|
| ×1 | 0.25 | 0.0625 | 0.876 | ≈ 0.006 |
| ×4 | 1 | 0.0625 | 0.933 | ≈ 0.003 |
| ×16 | 4 | 0.0625 | 0.949 | ≈ 0.0015 |

- **The back-action edge scales EXACTLY with clamp stiffness**, 4× per 4×. This is `ReciprocalBackAction` (C)'s
  prediction.
- **The argmax does not move.** Thermal noise sets a second edge on the low side, which also improves with κ. The
  theorem's g* = κ/(b√6) is the optimum of the noiseless certificate, not of the device. The usable window
  [noise edge, back-action edge] widens on both sides as κ grows.
- **W1 was OVER-COUPLED.** t_cap 0.5 at W1's clamp is 2× past the back-action edge (0.25). At the unchanged clamp, an
  implanted organ with cap 0.0625 reaches 0.876 at 24 cues; at cap 0.5 it reaches 0.488.
- **Two levers follow:**
  - a stiffer clamp: the trained ×16 case in D10/D11;
  - a smaller organ cap at the W1 clamp: an untested training probe.
- **Capture law (B) checked numerically:** the closed form matches brute-force energy minimisation to 5 decimals at
  six (κ, g, ψ) settings.

## D11: Gate evidence for the stiff-clamp two-system (`probe_d11_clamp_gate.py`)

Four dev seeds. Cells are vote_fam / organ-only.

**Bandit:**

| Clamp | A after A (min) | B after B | B organ-only per seed | A after B | Revision (new-rule) |
|---|---|---|---|---|---|
| ×1 (D5) | 0.903 | 0.670 | — | 0.842 | — |
| ×4 | 0.908 / 0.955 (0.85) | 0.773 / 0.863 | 0.86, 0.90, 0.81, 0.89 | 0.866 | 0.156 |
| ×16 | 0.948 / 0.962 (0.86) | 0.748 / 0.764 | 0.76, 0.82, 0.67, 0.80 | 0.920 / 0.929 | 0.156 |
| ×32 | 0.866 / 0.938 (0.81) | 0.648 / 0.731 | — | 0.911 / 0.950 | 0.385 |

**G1/G2 controls at ×16** (native from D10). The GEN rule is held-out ≥ 0.40 AND ≥ max(frozen, shuffled) + 0.15, per
seed.
- G1 passes 4/4 under both reads: native 0.98–0.99, controls ≤ 0.34.
- G2 passes 3/4 under vote_fam and **4/4 under the organ read**: organ 0.42–0.74, controls ≤ 0.32. This is the first
  time G2 has cleared its controls in this program.

**Ladder (A12 / A24):**

| Clamp | A12 | A24 |
|---|---|---|
| ×4 | 0.709 / 0.807 | 0.571 / 0.524 |
| ×16 | 0.712 / 0.813 | 0.567 / 0.528 |
| ×32 | 0.694 / 0.831 | 0.503 / 0.477 |

**Chain (R6), ×16.** Chained x → a is 0.04–0.44. It fails, with no chaining mechanism (as expected).

**Reading:**
- Clamp ×4 to ×16 is the useful range; ×32 overshoots.
- The ORGAN read is at least as good as vote_fam everywhere except A24.
- R4 (B ≥ 0.70 on every seed) is met under the organ read only at ×4 on dev.
- R5 (revision) stays blocked by the reconsolidation gate.
- D11b supplies the missing G1/G2 + controls at ×4, needed to choose the clamp.

## D11b: clamp ×4, G1/G2 with controls (`probe_d11b_x4.py`) — ×4 LOSES G2

| | G1 vote / organ | GEN_G1 | G2 vote / organ | GEN_G2 (vote / organ) |
|---|---|---|---|---|
| ×4 | 0.965 / 0.969 | 4/4 | 0.292 / 0.368 | 1/4 / 2/4 |
| ×16 (D10/D11) | 0.988 / 0.993 | 4/4 | 0.497 / 0.599 | 3/4 / 4/4 |

At ×4 the clamp is not yet stiff enough for the phase-addition rule. ×16 wins on G2 (the program's core claim), G1 and
A24. ×4's only advantage was task B's organ read.

## D12: smaller organ cap at W1's clamp, TRAINED (`probe_d12_smallcap.py`) — NO GAIN

| | G1 | G2 | A12 | A24 | B organ |
|---|---|---|---|---|---|
| cap 0.0625 | 0.877 / 0.880 | 0.151 / 0.181 | 0.720 / 0.826 | 0.378 / 0.382 | 0.766 |
| cap 0.125 | 0.887 / 0.891 | 0.234 / 0.250 | 0.707 / 0.817 | 0.407 / 0.405 | 0.753 |
| cap 0.5 (v0.8) | ~0.88 | ~0.24 | 0.707 / 0.825 | 0.407 / 0.395 | — |

The reciprocity tradeoff says only g/κ matters for READING a given organ (C4/C5: implanted, a small cap works at
W1's clamp). It is not sufficient for LEARNING one. A trained small-cap organ stays at baseline, while a trained
stiff-clamp organ (D10) jumps. Plausible reasons, not yet tested:
- the EP/replay learning signal scales with organ drive, so a weak organ learns weakly against noise;
- the stiff clamp also lowers sensory noise during learning (C5's noise edge moves left with κ).

## Choice for v0.9

**Candidate:** v0.8 two-system + cue clamp ×16 + ORGAN-ONLY read.

On dev seeds, the organ read is at least as good as vote_fam except on A24. It is the cleaner design: registers
protect and replay, they do not answer.

**Expected on fresh seeds:**
- R2 and GEN_G1 pass;
- GEN_G2 likely passes;
- R4 borderline (×16 task-B organ read has one dev seed at 0.67);
- R5 and R6 fail.

**The decisive registered claims:**
- GEN_G2_BEATS_DIGITAL_GUARDED: G2 against equal-storage KV and the reservoir, which score about 0 on G2.
- G2 above the plain v0.6 organ, which beat v0.8.

## Correction from the v0.9 Review (Work lmw2-c244997f, Review 0e900cf2): the back-action reading is CONFOUNDED

**The confound.** The referee measured that the stiff clamp also raises the observed sensory sites' AMPLITUDE (mean
2.07 → 4.67), so the organ's drive on observed pairs grows about 5×. This affects the dev evidence for the reciprocity
mechanism in two places:
- **C4/C5.** A stiffer clamp both (a) reduces back-action phase deviation, the theorem's mechanism, and (b) raises
  feature amplitude, i.e. organ signal against noise. C5's back-action EDGE scaling with κ fits (a) but does not
  exclude (b).
- **D12.** That training with a smaller cap did not help, while a stiffer clamp did, is ALSO what (b) predicts.

**What the registered run isolates:**
- The READ effect: +0.133 on G2, 5/5 seeds, identical training. This is clean.
- The body effect (+0.118, 3/5) is confounded. The run has no clamp ×1 + organ-read cell.

**Needed before citing "reciprocity" as the mechanism.** A PHASE-ONLY clamp: pin the sensory phases at stiffness κ
while holding their amplitude fixed at W1's level. Or the converse: raise amplitude without raising phase stiffness.
**The theorem (`ReciprocalBackAction.lean`) is unaffected as mathematics.** Its EMPIRICAL attribution in the organism
is open.

**Other Review corrections to this log:**
- The R5 failure is structural to the organ-only read: the same net revises under vote_fam (0.62). It is not "the gate
  blocks it".
- Retention is not improved over v0.8's own registration (0.853 vs 0.858).

## C6: phase stiffness vs amplitude (`body_modes.py`, `law_c6_phase_vs_amp.py`)

**Body modes.** W1's clamp plus 15× extra force of one kind, set per organism:
- "phase": tangential force, applied as an EXACT rotation;
- "amp": radial force.

Their sum is exactly clamp ×16. Organisms without a mode run the original langevin (regression exact).

**Untrained bodies** — a clean 2×2:

| Body | \|w_P\| observed | Phase deviation (rad) |
|---|---|---|
| ×1 | 2.08 | 0.074 |
| full ×16 | 4.67 | 0.010 |
| phase ×16 | 2.08 | 0.015 |
| amp ×16 | 4.67 | 0.078 |

**First C6 run: method bug, corrected.** The phase force was added as an Euler tangential force, which inflates
amplitude at order (dt F)². Fixed with the exact rotation.

**The more important finding from that run.** With an IMPLANTED organ (the C2/C4/C5 protocol, cap 0.5), sensory
amplitude sits at the dynamics' ceiling (amp_max 6.0) in EVERY body, ×1 included (5.97 vs 5.98). The implant
experiments C4, C5 and C6 were therefore amplitude-matched by saturation:
- their clamp gain (24 cues: 0.49 → 0.91, phase deviation 1.12 → 0.55) is a PHASE / back-action effect, not an
  amplitude effect;
- in C6 at matched (saturated) amplitude, the phase-stiffness body recovers 0.83 of full ×16's 0.91 (×1: 0.49).

The Review's amplitude confound (2.07 → 4.67) applies where the organ is weak or untrained: TRAINING (D10 and the
registered v0.9). D13 tests that directly.

## D13: phase stiffness vs amplitude in TRAINING (`probe_d13_phase_amp.py`) — PHASE IS CAUSAL; AMPLITUDE HELPS ONLY WITH IT

v0.8 learner trained in the C6 bodies. Four dev seeds; cells are vote / organ-only.

| Body | G1 | G2 | A12 | A24 |
|---|---|---|---|---|
| ×1 (D5/D8/D9) | ~0.88 / — | ~0.24 / — | 0.707 / 0.825 | 0.407 / 0.395 |
| **phase ×16** (\|w_P\| 2.08, deviation 0.015) | 0.934 / 0.938 | 0.349 / **0.413** | 0.823 / **0.872** | 0.519 / 0.490 |
| **amp ×16** (\|w_P\| 4.67, deviation 0.078) | **0.439 / 0.415** | **0.127 / 0.139** | 0.619 / 0.542 | 0.268 / 0.269 |
| full ×16 (D10) | 0.988 / 0.993 | 0.497 / 0.599 | 0.712 / 0.813 | 0.567 / 0.528 |

1. **Phase stiffness ALONE helps everywhere**, at W1's amplitude:
   - G2 +0.17;
   - G1 +0.06;
   - A12 +0.05, the best A12 of any body;
   - A24 +0.10.

   The back-action / phase-fidelity mechanism is CAUSAL in training too (dev). This resolves the Review's P2-5 confound
   in the mechanism's favour, pending registration.
2. **Amplitude ALONE is HARMFUL everywhere** (G1 0.88 → 0.42, G2 0.24 → 0.14). This is what reciprocity predicts.
   - Back-action torque on a sensory unit scales with the amplitudes in the triad.
   - Raising amplitude without raising phase stiffness raises corruption faster than signal.
3. **Together they are best** on G1, G2 and A24: amplitude adds signal only once the phases are held. This is an
   INTERACTION, not two additive effects. The signal-strength reading of the confound is refuted. The simple theorem
   (C) does not include amplitude; a two-parameter certificate in (amplitude a, tangential stiffness κ) is the natural
   Lean extension:
   - signal ∝ a²;
   - torque bound ∝ a;
   - so the fidelity penalty grows with (a/κ)²;
   - so raising a at fixed κ eventually HURTS, and raising κ raises the optimal a.

**For v0.9.1.** Full ×16 remains the best body for G2. The open G2-robustness lever is the (phase stiffness, amplitude)
pair beyond ×16. D11's full ×32 overshot on bandit and A24, but phase-only stiffening beyond ×16 at ×16 amplitude is
untested.

## Guard check (DERIVATION_MAP step 1): implants were OFF-REGIME; training results are clean

Trained G2 organisms (v0.8 learner, 48 per cue, dev seed 101), organ-only settle on held-out cues:

| Clamp | \|T\| max / mean | \|w_P\| observed mean (max) | \|w_L\| mean (max) | Units at the amp_max guard |
|---|---|---|---|---|
| ×1 | 0.087 / 0.0053 | 2.21 (2.47) | 1.39 (1.84) | 0 |
| ×16 | 0.159 / 0.0065 | 4.77 (4.94) | 2.01 (2.44) | 0 |

**Training runs are clean.** Trained organisms never reach amp_max = 6, which `organism.py` documents as a numerical
guard that never binds. So D10, D11, D13 and the registered v0.9 ran within the physics.

**The IMPLANT experiments (C2–C6) were off-regime:**
- they set the largest \|T\| to the cap (0.5), 3–6× what trained organs reach;
- they drove the sensory amplitude INTO the guard (5.97).

**Corrections:**
- **C5's "W1 was over-coupled (t_cap 0.5 is 2× past the back-action edge)" is WRONG for trained organisms.** The cap
  never binds in training. This also explains D12's null result.
- **C6's "amplitude-matched by saturation" was matching at an artificial clip.**
- **The reciprocity mechanism's support now rests on the TRAINING evidence:** D10, plus D13 (phase stiffness alone
  helps, amplitude alone hurts). Read the implant results only as qualitative.

## D14: gated organ read at full budget (`probe_d14_gated_read.py`) — v0.9.1 candidate

The v0.9 candidate (clamp ×16, v0.8 learner, 96 per cue), with every evaluation scored on the same trained state two
ways:
- v0.9's leaky organ read (hidden quenched by −4);
- the GATED read (every coupling touching the hidden layer disconnected for the read; T6).

Four dev seeds:

| Suite | Organ (leaky) | GATED |
|---|---|---|
| G2 held-out | 0.599 (0.736, 0.424, 0.604, 0.632) | **0.679** (0.785, 0.514, 0.694, 0.722) |
| G1 held-out | 0.993 | 0.996 |
| ladder A12 / A24 | 0.814 / 0.528 | 0.780 / 0.533 |
| bandit A / B / A after B | 0.962 / 0.764 / 0.929 | 0.952 / 0.733 / 0.903 |

- **G2 gains +0.08 on 4/4 seeds.** The weakest seed clears the 0.40 floor by +0.11.
- **Memory tasks lose 0.01–0.03.** The leak carried a little lookup memory, which helps memorized tasks and hurts
  generalization.
- **The gate has no parameter and was derived from T6, not tuned here.** Dev seeds only confirm it.

**v0.9.1 candidate:** v0.9 plus the gated organ read.
