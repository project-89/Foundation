# Referee Report C: the learning / Living Mind core

Repo audited: `/Users/parzival/workspace/foundation-main` @ `d6ce82b5` (read-only). Parent-engine checks: `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice` (read-only). I did not run any Lean, build or experiment code. The only things I computed were `grep`/`wc` counts and reads of JSON result files that were already saved.

Scope rule: every file:line below is one I opened in this session. A literature item is marked **[read]** when I read the relevant text itself. It is marked **[record]** when I checked only the bibliographic record or abstract through search.

---

## 0. Verdict (short)

- **Claim (i), finite-T EP.** This is a correct, faithful Lean formalization of a published identity: Scellier & Bengio 2017, Appendix C, restated as Scellier 2021, Theorem 6.2. It covers the finite-state case only, which is *less* general than the published statement. It is not a new result. The Foundation repo never cites the stochastic-EP source. AGENT.md says the finite-T statement is "ours". That wording should go.
- **Claim (ii), oscillators as a body for a mind.** There is no experiment anywhere in the program where the oscillator substrate does something a trivial digital baseline cannot do.
  - The "one clean positive" (binding survives the reservoir null) is a difference in how much a medium *degrades* two decoders. Both decoders do best in the weakest medium. A digital greedy oracle solves every instance.
- **Claim (iii), the Aug–Sep Lean growth.** It is overwhelmingly conditional bookkeeping about finite digital objects: 2-cell Boolean samplers, orthonormal linear banks, integer counters, error-budget triangle inequalities, and scheduler records proved by `rfl`.
- **Claim (iv), the RR03 B-series.** In B1–B14 the oscillator is never in the learning loop: the treatments are a Boolean sigmoid sampler, then a rational projection learner. In B15–B16 a Kuramoto network is used as an analog dot-product calculator for weights that were learned digitally. By construction it can at best **tie** the digital arm. It did tie it (B16 inner states are identical to the digital arm at all 128 checkpoints), and it lost to KV.
- **Claim (v), −46% PPL.** The program's own adversarial audit already showed this result is contaminated and uncontrolled. The "backprop-off" arm also contains a supervised SGD update of an output logit accumulator. AGENT.md §1 still calls it "the one end-to-end positive".
- **Program structure.** As built, it cannot confirm or refute the thesis that "coupled oscillators supply a causally useful body for a mind". None of the running toys puts the oscillator dynamics in the causal path of learning *and* compares against a matched digital learner with the same function class. The Lean corpus proves conditional identities that no experiment can move. §7 gives a decisive design.

---

## 1. Ranked findings

| # | Sev | Finding | Key evidence |
|---|---|---|---|
| F1 | **FATAL** (to thesis-testing capacity) | The RR03 B-series never places oscillator dynamics in the learning loop. In B15/B16, where the oscillator appears, it only recomputes a digital dot product, so it can at most tie the digital arm. It tied the digital arm and lost to KV. No experiment in the ledger shows oscillator-specific capability. | §5 table; `rr03_b16_phase_feedback_v1/CONTRACT.md:14-17`; `v2_receipts/lmw2-a7252…/TOY_REVIEW.md:27,35-44,52`; `rr03_b13_projected_learner_v1/README.md` ("not SH06, EP, oscillator"); `sh06/runtime.py:1-4,41-46` |
| F2 | **FATAL** (to claim v) | The −46% PPL result has no appropriate controls: it is scored on the training stream after same-batch adaptation, the headline statistic was selected, there are 2 arms, n=1, and the endpoint PPLs are equal. The "backprop-off" arm includes an SGD update on a logit accumulator. AGENT.md still advertises it. | `AGENT.md:151-155`; `docs/ADVERSARIAL_AUDIT_2026-07-09.md:110-129`; parent `lattice_engine/journal/theory/2026-03-27-backprop-fadeout-living-mind.md:100-118`; parent `exp103_living_mind/backprop_fadeout.py:277-300`; `bsucc_steering.py:266-291` |
| F3 | MAJOR | `finiteTempEP` restates Scellier & Bengio 2017 App. C (= Scellier 2021 Thm 6.2) on a finite state space. It is not novel and the stochastic-EP source is uncited. The "ours" framing is a misattribution. | `FiniteTempEP.lean:15-22,182-211`; `AGENT.md:128-135`; Scellier thesis §6.2 **[read]**; grep for the prior art returns nothing |
| F4 | MAJOR | The formal core does not reach the substrate. (a) It covers `Fintype` states, while the torus/continuum case is "carried". (b) It proves only the λ-derivative; finite-nudge bias and variance are a doc-note. (c) The Zeeman docstring asserts "⇒ finiteTempEP applies" for a continuous system. (d) By its own K-face, the two-phase contrast is *unnecessary* in expectation: a single free-phase covariance estimator suffices. | `FiniteTempEP.lean:47-53,55-57,195-201,150-152`; `Zeeman.lean:73-77`; `EP_ENGINE_PORT_SPEC:386-387` |
| F5 | MAJOR | The "binding survives reservoir" positive is capability-negative. Both arms score highest in the weakest medium (joint J=0.958; sequential J=1.0 on G0/G2/G3). The structured medium's "lift" arises because criticality hurts sequential decoding more than joint relaxation. The digital greedy oracle's genuinely-joint fraction is g=0. The null is a frustrated signed-Gaussian medium, S=0.133 is below the program's own 0.15 absolute margin, and only 3 reservoir draws were used. | `binding_by_relaxation_results.json` (per_seed, VERDICT, gates.A3); `BINDING_RESERVOIR_NULL_PREREG_2026-07-09.md:26-32,64-72,92-95,113-118`; `binding_by_relaxation.py:38-40` |
| F6 | MAJOR | The Aug–Sep Lean growth (185/251 files, ~98k lines) is mostly conditional statements about finite digital objects under physics names. Node counts are inflated by `rfl`/`ring`/instantiation nodes, and 542/593 formal-frontier rows are claim-orphaned. | §4 samples; `generated/registry.yaml:4`; `generated/living_mind_status.md` (formal frontier) |
| F7 | MINOR | The cancellation lemma is xᵀAx=0 for antisymmetric A. That is correct but elementary, and the "two-timescale split as a theorem" gloss overreaches. | `Cancellation.lean:9-28,53-64,178-203` |
| F8 | MINOR | "CLR is a proven gradient flow" is a 1-D ODE in K with c=cos Δφ held constant. Every continuous scalar ODE is a gradient flow; the only content is I₀′=I₁. | `CLR.lean:1-8,28-50` |
| F9 | MINOR | AGENT.md and STATE.md say 189 nodes; the registry has 560. BINDING has zero mapped evidence records in the generated view despite being the "clean positive". | `AGENT.md:301`; `STATE.md:16`; `generated/registry.yaml:4`; `generated/living_mind_status.md` organ table |
| F10 | MINOR | Oscillator-EP prior art goes unengaged: Wang–Wanjura–Marquardt 2024 (Kuramoto EP), Laydevant–Marković–Grollier 2024 (Ising-machine EP), Ahmadi 2026 (EP on Kuramoto natural frequencies, which directly bears on the "ω-drive is not EP-clean" doctrine), Litman 2025 (finite-nudge stochastic EP), Wang & Roychowdhury 2019 (oscillator relaxation as a CSP solver). | §8 |
| F11 | MINOR | The notation invites the same-value/wrong-object trap. The header sets β = K/D and u = −H/K while the theorem differentiates in a parameter also called K with β fixed. | `FiniteTempEP.lean:8-9,206-209` |
| C1 | CREDIT | The Lean is correct and honestly scoped. The sign convention is right, and the "carried" boundaries are stated. | `FiniteTempEP.lean:34-57` |
| C2 | CREDIT | Negative results are reported faithfully. Every B-series Decision records the KV win. The EP vehicle BRANCH 4 recorded EP losing to BPTT. The program's own audit killed −46% (K4). All 54 rungs are reported open. | `EP_VEHICLE_VERDICT_2026-07-04.md:8-21`; `living_mind.json` experiment_ladder (54 × `open`) |
| C3 | CREDIT | The binding null was preregistered with symmetric nested selection, both-way tokens, a verdict-scale pre-cert and leave-one-seed-out checks. That is methodologically better than most of the literature. What it lacks is the *right* null. | `BINDING_RESERVOIR_NULL_PREREG_2026-07-09.md:47-58,120-140` |

---

## 2. Claim (i): `finiteTempEP` against the literature

### 2.1 What is actually proven

`FiniteTempEP.lean:206-211`: for finite nonempty ι, fixed β, a state energy `u K : ι → ℝ` differentiable in scalar K with derivatives `u'`, and a **K-independent** state loss `L`:

∂_K E_{p_K}[L] = −d/dλ|₀ E_{p_{K,λ}}[u′], with p_{K,λ}(i) ∝ exp(β(u_K(i) − λL(i))).

The proof is two quotient-rule lemmas plus covariance symmetry (`:103-141`, `:150-180`, `:89-94`). Both sides equal β·Cov_free(L, ∂_K u).

- **Loss.** Expected state-cost under the free Gibbs law. This matches Scellier's L_sto = E_{s∼p}[C(s,y)] (thesis Eq. 6.14 **[read]**).
- **Nudging vs clamping.** It is a *soft tilt by λL* (β-nudging), not clamping. The derivative is taken at λ=0. It is therefore the infinitesimal-nudge identity. The finite-nudge estimator and its O(λ)/O(λ²) bias are stated only as a doc-note ("CONTRAST COROLLARY … a doc-note, not a separate theorem", `:195-201`). The header's "exact — no small-λ approximation anywhere" (`:55-57`) is true only because nothing at finite λ is claimed.
- **Scope.** Only `Fintype` state spaces. The continuum/Langevin (torus) version is "carried" (`:50`).

### 2.2 Prior art

- **Scellier & Bengio 2017, Appendix C; Scellier 2021 thesis, Theorem 6.2 [read].** "The gradient of the objective function with respect to θ is equal to d/dβ|_{β=0} E_{s∼p^β_θ}[∂E/∂θ]", with the nudged law ∝ e^{−E−βC} and L_sto = E_p[C]. The thesis proves it via the equality of cross-derivatives of ln Z (Eqs. 6.18–6.21). That is the same proof skeleton as `finiteTempEP` (covariance symmetry is the cross-derivative symmetry of ln Z). The thesis attributes it to "Appendix C of Scellier and Bengio [2017]". The published version is over a *continuous* state space (Z = ∫e^{−E}ds), so it is **more general** than the Lean version.
- **Boltzmann machine rule (Ackley, Hinton & Sejnowski 1985) [record].** This uses the same exponential-family identity (d ln Z/dθ = ⟨∂(−βE)/∂θ⟩) but a different objective (visible log-likelihood) and *clamping* rather than infinitesimal nudging. So `finiteTempEP` is the "small-tilt, expected-cost" member of the same family, not a new mechanism.
- **Contrastive Hebbian learning (Movellan 1990/91 [record]; Xie & Seung 2003 [record]).** CHL uses a clamped phase. It is not in general the gradient of E[L]; Xie & Seung prove equivalence to backprop only in a weak-feedback layered special case. The repo's claim that the Kuramoto EP update "is contrastive Hebbian in cos Δθ" (`docs/living_mind_paper/04_learning_ep.md:103-115`) is correct *structurally*. But its "Hebbian in the nudged phase" gloss should say that it is the λ→0 nudged phase, not the CHL clamped phase.
- **Litman 2025/26, "Equilibrium Propagation Without Limits", arXiv:2511.22024 [record: abstract].** Proves the *finite*-nudge stochastic contrast is the exact gradient of a Helmholtz free-energy difference. This addresses the finite-λ gap that `finiteTempEP` leaves open, for a different objective.

**Verdict on (i).** This is a formalization of a known identity. It is correct and faithful to stochastic EP. It is not novel, and it is strictly narrower than the 2017 statement (finite vs continuous state space). "PROVEN FORMAL CORE" is accurate as a kernel-checking claim. The accompanying "EP IS NOT OURS; ours is the certified finite-T statement" (`AGENT.md:135`) misattributes the finite-T statement. A repo-wide grep for `Appendix C`/`2103.09985`/`Theorem 6.2`/`stochastic EP` finds no citation of the stochastic source; the only `Appendix C` hits refer to the program's own EP ledger.

### 2.3 What the identity does *not* buy (F4)

1. **It is not about oscillators.** The theorem is architecture-free. The oscillator enters only through the choice of `u`, and only after discretizing the torus to a finite set. `Zeeman.lean:73-77` asserts "Periodicity buys the bound ⇒ a Gibbs equilibrium exists ⇒ `finiteTempEP` applies". But `finiteTempEP` needs `Fintype`, and a lower bound on ℝⁿ does not give a normalizable Gibbs law on ℝⁿ; only compactness of the torus does. `TorusHaarGibbsLimit.lean:12-30` proves weak convergence of grid Gibbs laws to the torus Gibbs law. Weak convergence of measures alone does not transport the *derivative* identity. None of the files that use `finiteTempEP` (grep: `BoundedLocalAssociationLearning`, `CenteredEPRefinesTwoSlotProtectedUpdate`, `EngineRuntimeBridge`, `EPAlternation`, `Mouth`, `LangevinEstimatorRefinement`, `ReciprocalTwoSlotSuccessorRepresentation`, `Zeeman`) is the torus limit file.
2. **The two-phase contrast is unnecessary in expectation.** The K-face (`:150-152`) shows ∂_K E[L] = β·Cov_free(L, ∂_K u). That can be estimated from *free-phase samples alone*, by broadcasting the scalar L as a third factor: the classical score-function / likelihood-ratio estimator. The nudged phase can only be justified by lower variance. The variance of (⟨·⟩_free − ⟨·⟩_λ)/λ grows like 1/(λ²N), which is exactly the `1/nudge` amplification `EngineRuntimeBridge.lean:174-189` exposes. That variance comparison is not done anywhere I found, and the program itself marks the finite-time estimator OPEN (`EP_ENGINE_PORT_SPEC_2026-07-05.md:386-387`).
3. **Gibbs settling is assumed.** The deployed engine's ω-drive breaks it (`AGENT.md` §6). Ahmadi 2026 (arXiv:2604.10272 [record: abstract]) reports T=0 EP learning of natural frequencies in Kuramoto networks. So "ω-drive is not EP-clean" holds only at finite-T Gibbs, not for EP in general.
4. **The gradcheck "1.7e-11"** (`AGENT.md:132`) checks an algebraic identity on a toy. It is not evidence about physical settling.

---

## 3. Claim (ii): oscillators as a causally useful body

### 3.1 Cancellation.lean (F7)

`antisym_dsum_symm_zero` (`:53-64`) is Σ_ij A_ij g_ij = 0 for A antisymmetric and g symmetric. With g = cos(φ_i−φ_j) this gives `kuramotoEnergy K = kuramotoEnergy K⁺` (`:132-150`), and the gradient version follows (`:178-203`). So yes, this is exactly "the gradient of a scalar energy sees only the symmetric part of a bilinear coupling": the quadratic-form fact xᵀAx=0.

It says **nothing** about the non-reciprocal Kuramoto *vector field* θ̇_i = Σ_j K_ij sin(θ_j−θ_i), which is non-zero for antisymmetric K and is simply non-gradient. The header's "the escape it FORCES … a two-timescale split as a theorem, not a design choice" (`:27-28`) overreaches. The theorem constrains only designs that put a directed K inside a symmetric scalar energy. Alternatives it does not exclude include phase-offset couplings cos(φ_i−φ_j−δ_ij), which the program itself concedes survive (AGENT.md §0.1 item 4). Non-symmetric EP generalizations are known and cited in-repo (Scellier et al. 2018, arXiv:1808.04873, `docs/EP_KURAMOTO_2026-07-02.md:432`). "Reproduces ROUTING-FAILS analytically" means a design error was predictable from undergraduate linear algebra; it is not a discovery.

### 3.2 EngineRuntimeBridge.lean

Of the seven nodes:

- **Definitional or `rfl`.** `refinement_preserves_carriers` (`:73-77`, `⟨rfl,rfl,rfl⟩`) and `epMeasurementState_safe` (`:262-266`, `⟨rfl,rfl,fun _ => rfl⟩`).
- **`ring` over definitions.** `centeredFiniteEP_decomposition` (`:164-172`).
- **Triangle inequality.** `centeredSettleError_abs_le` (`:183-206`).
- **One non-trivial node.** Only the factor-of-two normalization (`:108-131`) has content. It is a useful but tiny consistency fact.

The file is honest that these are contracts, not conformance (`:4-29`), and they are real engineering hygiene. They still inflate the "proven" count with scheduler specifications checked by `rfl`.

### 3.3 BindingRelaxation / BindingContraction

- **Leg (i)** (`BindingRelaxation.lean:90-110`) is the chain rule for H∘(affine).
- **Leg (ii)** (`:120-131`) instantiates a LaSalle theorem *conditional on the unproven `hflow`* (Flow existence).
- **Leg (iii)** (`:148-155`) says a strictly monotone gradient has at most one zero. That is a three-line fact; the substantive part (convexity on the relevant branch) is a hypothesis.
- **The contraction corollary** (`BindingContraction.lean`, header `:1-40`) composes (ii) and (iii) under an additional into-C trapping hypothesis.

None of this is oscillator-specific. It is standard convex-analysis bookkeeping for clamped gradient flows.

### 3.4 Mouth / Zeeman

- `mouthCouplingEP` (`Mouth.lean:74-79`) *is* `finiteTempEP` (the proof term is `finiteTempEP β u u' L J₀ hu`).
- `mouth_bond_hasDerivAt` (`:86-90`) is d/dJ[(J−J₀)w]=w.
- The WTA lemmas are `ring`/`linarith` identities for 2×2 determinants (`:124-150`).
- `zeemanEnergy_bddBelow` (`Zeeman.lean:78-91`) is cos ≤ 1.
- `zeemanEarMagEP` and `zeemanEarPhaseEP` (`:170-205`) are instantiations of `finiteTempEP` with affine or cosine derivatives.

These are real but trivial facts, each registered as a separate "proven" node.

### 3.5 The "one clean positive": binding survives the reservoir null (F5)

The task is linear constraint satisfaction (EQUAL/SHIFT mod M) on clamped bands in a 2D-XY torus (`binding_by_relaxation.py:17-24`), scored on joint satisfaction J. The saved per-seed results (`binding_by_relaxation_results.json`, `per_seed`) show:

| op-point (K_int) | G1 joint/seq | G2 joint/seq | G3 joint/seq |
|---|---|---|---|
| disordered (0.3) | 0.91/1.00 | 1.00/1.00 | 1.00/1.00 |
| critical (0.9) | ~0.43/~0.60 | ~0.68/~0.25 | ~0.77/~0.16 |
| ordered | ~0.13/~0.06 | ~0.02/0.00 | ~0.01/0.00 |

(seed 101–103; ranges in the file.) VERDICT: `J_by_op = {critical 0.556, ordered 0.074, disordered 0.958}`, `g_reported 0.0`, `uniqueness_coupled.frac_unique 1.0`.

What this shows:

- **The weakest medium is best for both arms.** Joint relaxation and the "fair sequential" decoder both reach their highest joint satisfaction in the weakest medium, where there is no lift. The prereg says so itself: "at the disordered op-point J_joint=0.958 … but the lift over sequential is NEGATIVE" (`BINDING_RESERVOIR_NULL_PREREG:26-32`).
- **The lift is differential damage.** The +0.133 lift at criticality exists because the medium destroys sequential decoding (0.16–0.25 on G2/G3) faster than it destroys joint relaxation (0.68–0.77). The lift measures how two decoders are *damaged* by the medium, not a capability the medium supplies.
- **A digital oracle solves everything.** The rig ships a brute-force GLOBAL-MIN oracle (`binding_by_relaxation.py:38-40`). The genuinely-joint fraction g = P[global-min solves ∧ no greedy order solves] is **0** for every family (gates.A3). A digital greedy propagator therefore solves every instance.
- **The selection target is lift.** The null's nested CV selects each arm's op-point by *maximizing inner lift*, not J (`prereg:98-100`). The structured arm will therefore pick the damaging critical point.
- **The null is weak.** The reservoir is i.i.d. *signed* Gaussian (`binding_by_relaxation.py:1336`), a frustrated, spin-glass-like medium. It is unsurprising that it yields zero lift (seed_R = 0.0/0.031/0.006). Stronger nulls were not run: a positive-weight random (non-frustrated, heterogeneous) medium, a zero-medium (constraint bonds only), and a digital propagator.
- **It is sub-margin and thinly sampled.** S=0.133 is below the program's own 0.15 absolute JOINT_LIFT margin (`prereg:113-114,178-179`). R rests on 3 medium draws (`prereg:64-72`).

The token "BINDING-SURVIVES-RESERVOIR" is technically correct under the frozen rule (`binding_reservoir_null_results.json` VERDICT: S=0.1329, R=0.0125, LOO ×3). Scientifically, it is *not* evidence that coupled oscillators supply a useful body. Relaxation of phase oscillators as a heuristic constraint/Ising solver is well established (Wang & Roychowdhury 2019, OIM [record]).

---

## 4. Claim (iii): what the Aug–Sep Lean files prove (F6)

**Volume.** 185 of the 251 `Rung0_Substrate` files were added in Aug–Sep 2026 (152 Aug, 33 Sep; `git log --diff-filter=A`; list at `scratchpad/review/lean_dates.txt`). Together they total 98,092 lines. As a crude proxy, 126/185 contain none of the tokens `Real.cos`, `Real.sin`, `kuramotoEnergy`, `kuramotoGrad`. Transitive imports may carry oscillator content, so this is only a proxy. The registry has `node_count: 560` (`generated/registry.yaml:4`). `generated/living_mind_status.md` lists 593 formal-frontier rows, of which 542 are `claim_orphaned`, and "Formal-frontier true credit bits: 0".

Sampled files:

| File | What it proves | Oscillators? |
|---|---|---|
| `AddressedBank.lean:35-53` | ⟨Σ pᵢcᵢ, c_a⟩ = p_a for orthonormal cues; #orthonormal family ≤ finrank. | No. Linear algebra (the header concedes "no learning, settle…", `:14-20`). |
| `CueWithdrawalRecall.lean:1-80` | *If* the released state lies in a certified basin (a supplied `CueEntryReceipt`), the autonomous flow converges there. | The conclusion restates the `StrongPLMBasin` hypothesis. |
| `BoundedDegreeLearningGadgets.lean:165-290` | One Euler step of the CLR update on a hand-built graph adds a scaled mask vector, *given* the phases are assumed to take task-specified cosines (`haligned`) and the field is assumed at `taskBaseNat`. | Phases enter only as hypotheses. There are no dynamics and no settling. |
| `ExecutableAssociationKernel.lean:13-60` | An integer-arithmetic Boolean unit: sigmoid via a 12th-order Taylor polynomial of exp at scale 65536, lazy Bernoulli resampling over 6 steps, 16384 trials, contrast-of-counts update of an integer counter. Refinement theorems are `rfl`. | No. A stochastic binary unit (Glauber-type), i.e. a 1-spin Boltzmann unit. |
| `ContinualAssociationControls.lean:1-60,80-353` | A protocol state machine with `Fin`-bounded counters over finite tape measures; permission/refusal cases. | No. |
| `ExplicitOscillatorLearningWitness.lean:1-30,108-230` | A 2-site, 4-phase system. "Learning event" = the plastic phase moves index 2→1 (π→π/2) and energy falls 2→0. The phase index is *declared* to be a representation coordinate with target "fixed in advance at phase index one" and learning rate 1. | Relaxation relabelled as learning. The CLR field is "instantiated honestly but trivially (zero CLR learning-rate …)" (`:26-29`). |
| `EnergyAccountedLearningStep.lean:1-40` | A ledger of 8 non-negative reals has a non-negative total. | No (the header: "do not identify … with joules", `:4-6`). |
| `FiniteOscillatorFluctuationTheorem.lean:1-40,303-400` | The Crooks/integral fluctuation theorem for strictly positive finite Markov kernels with detailed balance. | This is textbook stochastic thermodynamics on finite chains, applied to a discretized Kuramoto jump model. It is correct, but general Markov-chain content. |
| `CurrentMemorySeparation.lean:1-24` | Symmetric and antisymmetric subspaces as distinct types. The trajectory theorem is "an explicit supplied-coordinate positive control … agree … by construction". | Typing and definitional. |
| `LangevinEstimatorRefinement.lean:1-30` | The observed error is bounded by the sum of seven supplied error allowances. | This is a triangle inequality. Mixing, basin law and escape rates are "explicit typed bridge receipts". |
| `SubstrateHybridLearningRegistry.lean:21-33` | SH-01: "from the specified **two-cell** initial domain, **one** bounded sampled update improves fresh expected error with probability ≥ 31/32". | A finite Boolean sampler. |

**Characterization.** The growth is overwhelmingly (a) exact statements about small finite digital objects (two-cell memories, integer counters, orthonormal banks, finite Markov chains), (b) conditional compositions whose load-bearing premise is a hypothesis or an externally supplied "receipt", or (c) definitional/`rfl` scheduler and custody specifications. The headers are commendably honest about this. But the aggregate "560 proven nodes" gives no evidence about oscillator learning, and the physics names ("Oscillator", "Kuramoto", "Nursery", "Thermodynamics") overstate the content.

---

## 5. Claim (iv): the RR03 B-series

**What the primitive is.**

- The "bank" in B1–B12 is the SH06 port of `ExecutableAssociationKernel`. `sh06/runtime.py:1-4`: "semantic reference is ExecutableAssociationKernel/Controller". `:41-46` is the Taylor-polynomial cutoff; `Memory = tuple[int, int]`.
- The argument named `oscillator_outcome` (`runtime.py:71,93`) is a Boolean.
- B13/B14 replace the primitive with an exact-rational projected learner: "not SH06, EP, oscillator or transformer learning" (`rr03_b13_projected_learner_v1/README.md`).
- B15/B16 add a 36-node Kuramoto "phase reader" whose job is to compute the learned score w·s (`rr03_b16_phase_feedback_v1/CONTRACT.md:19-24`: "36 nodes … 512 steps of dt=1/16 … Each reader request contains ONLY weights/signs/mode/steps").

| B | Question | Treatment | Strongest null | Outcome (source) |
|---|---|---|---|---|
| B1 | Controller/mission world + bank controller formal | Controller code + 16 Lean candidates over the SH06 primitive | n/a (engineering) | Engineering/formal decisions only (`rr03_b1…/README.md`) |
| B2 | Semantic memory engineering | Typed memory worker | n/a | g0 SOFTWARE FATAL, g1 repair (`RR03_B2_SOFTWARE_FATAL_2026-09-15.md`, README) |
| B3 | Sampled-read margin bound | Lean bound on read-mean drift for the SH06 sampler | n/a | Formal bridge; conditional (README) |
| B4 | Frozen-LM + changing-memory pilot | SH06 bank behind a frozen transformer | KV/retrieval/attention; grammar oracle | bank **6/28**, 0/4 missions, *ties mismatched-bank*; KV **18/28**, 4/4; bank worker compute ≈502.7 s vs KV ≈0.161 s (`RR03_B4_PILOT_DECISION:19-21`) |
| B5 | Clean-input memory diagnostic | SH06 bank, no language confound | exact KV; no-write | bank **14/36**, KV **36/36** (`RR03_B5_TOY_DECISION`) |
| B6 | Five-arm memory repair | Checked/partitioned/combined SH06 bank | exact KV | best (combined) **45/56**, KV **56/56**; history falls 4/8→2/8 (`RR03_B6_TOY_DECISION`) |
| B7 | Protected-write admission | Guarded admission, 8/24 history ring | exact KV; paid reject | base24 **44/56**, guard8 4/56, guard24 0/56, KV **56/56** (`RR03_B7_TOY_DECISION` table) |
| B8 | Can an exact pseudoinverse construction find joint writes? | Privileged exact-response coordinate construction (not the sampled learner) | original writer; acquisition-only | Finite witnesses in some snapshots; "acquisition with retention remains" hard (`RR03_B8_DECISION:11-20`) |
| B9 | Margin-constrained construction trajectories | Global exact construction | exact KV | margin 56/112 vs acquisition-only 90/112 vs KV 56/56 (per-bank denominators) (`RR03_B9_DECISION:15-23`) |
| B10 | Feasibility of first blocked write | Exact LP | n/a | original admission feasible; nominal infeasible (`RR03_B10_DECISION:3,16-23`) |
| B11 | Aligned proposals | LP-aligned proposals | exact KV | aligned 52/112 vs nominal 56/112 vs KV 56/56 (`RR03_B11_DECISION:13-21`) |
| B12 | Obstruction diagnosis | Exact dual certificates | n/a | original joint admission set **empty** at the selected state (`RR03_B12_DECISION:3,13-15`) |
| B13 | Does a projected (Gram–Schmidt) learner fix retention? | Exact-rational **non-oscillator** projected delta rule | matched delta; strong KV | projected 912/912 current, 488/488 window; KV ties and also answers 424/424 expired; projected 1400/1824 vs KV 1824/1824; checkpoint 1318 B vs 452 B (`RR03_B13_TOY_DECISION`) |
| B14 | Finite-precision version of B13 | Fixed-point projected learner | KV | same pattern: 1400/1824 vs KV 1824/1824; 1084 B vs 452 B (`RR03_B14_TOY_DECISION`) |
| B15 | Can a Kuramoto network *read* the digitally learned scores? | 36-node phase reader, 512 steps, computes w·s | frozen/severed reader (0/1400) | 912/912 + 488/488; full 1512/1936; KV 1936/1936; phase state up to 6381 B/query (`rr03_b15…/RESULTS.md`) |
| B16 | Can the phase reader supply the learner's feedback? | Phase-measured score → digital protected update | digital feedback; B14 digital; KV | **Phase 1512/1936 = digital feedback 1512/1936 = B14 1512/1936**; KV **1936/1936**; "Digital/B14 inner states match at all 128 checkpoints"; run exit 1 (FATAL lifecycle bug) (`TOY_REVIEW.md:17,27,35-44,52`) |

**Is the B16 pattern recurring?** Yes, and it is structural. In every toy with an end-task score, exact KV wins or ties on useful recall and additionally answers the expired-history queries (B4–B7, B9, B11, B13–B16). No bank or reader ever beats KV.

Where an oscillator is present (B15, B16), it is *not* the learner. It evaluates a linear score that the digital learner could compute exactly in a handful of integer operations. Its best possible outcome is therefore to reproduce the digital answer to within the decoder error (B15 max error ≈ 0.0013 < 1/64). It did exactly that, and B16's treatment is bit-for-bit the digital arm in effect. The frozen/severed controls in B15/B16 remove the computation entirely, so they are strawmen: of course removing the adder breaks the sum.

**Is there any experiment where the oscillator does something a trivial digital baseline cannot?** Not in RR03. Not in the evidence list either: `generated/living_mind_status.md` "Evidence records" LMEV-0001…0071 are positive only for protocols, formal cohorts, a BODY dynamics demonstration and narrow composition repairs. Routing, readout and retention mechanism tests are negative, void or mixed. The EP vehicle (`EP_VEHICLE_VERDICT_2026-07-04.md:8-21`) found EP 0.637 < BPTT 0.720 held-out accuracy, a properly baselined negative.

**Capability ladder.** `program/architecture/living_mind.json`: 18 organs, 77 interfaces, 54 `experiment_ladder` rungs, **all 54 `open`** (parsed). `generated/living_mind_status.md:9` shows "Rungs: 54". This matches AGENT.md (`:158`). `experiments/lm_core/README.md:3-4,27-44`: "development scaffold … 17 of 18 organ adapters are still intentionally no-ops … closes no rung".

---

## 6. Claim (v): the −46% PPL prototype (F2)

**Location.** It is cited from parent `lattice_engine/src/l0_clr.rs:11-17`: "EXP-103 backprop fadeout (Python `sparse_clr.py`) achieved −46% PPL with backprop OFF … apr-q1 (Rust) plateaus at F1 ≈ 0.025". The scripts are at parent `experiments/coherence_head/exp103_living_mind/{backprop_fadeout.py, sparse_clr.py, 103_living_mind_harness.py}`. The results are recorded in parent `lattice_engine/journal/theory/2026-03-27-backprop-fadeout-living-mind.md:88-118`.

**Numbers (journal :100-118).**
- Baseline PPL "with backprop at step 5K" is **385.9**, while the same checkpoint's training PPL is ~86 (`:92`).
- Copy A: start 358.5 → end **218.1**, late mean 206.3.
- Copy B (L0 only): start 370.8 → end **218.9**, late mean 306.8.

(386→206 is where "−46%" comes from; `papers/current/hybrid_lm/architecture/living_mind_master_plan.md:1459`.)

**Controls.**
- **Two arms only.** There is no frozen-weights / no-CLR arm and no matched backprop-on arm.
- **Endpoint PPLs are equal** (218.1 vs 218.9). The reported gap uses late-quarter means.
- **Evaluation stream.** Evaluation is teacher-forced on the *training* stream (`103_living_mind_harness.py:280-288`, `split="train"`). PPL is measured after `l1.step(current batch)` and the B_succ logit bias on that same batch (`backprop_fadeout.py:277-300`).
- **Not backprop-free.** The "no backprop" arm runs `bsucc.sgd_update` every 10 steps (`backprop_fadeout.py:292-294`). That is a KL-gradient update of a logit accumulator toward the observed token distribution (`bsucc_steering.py:266-291`): a supervised output-layer/cache-LM update, not coherence-driven oscillator learning.
- **n=1**, and loss is capped at exp(20) (`:300`).

The program's own audit reached the same conclusion: "K4 — EXP-103's '−46% PPL, backprop-off' is the single most dangerous still-trusted result … The contamination CLASS … is irrecoverable" (`docs/ADVERSARIAL_AUDIT_2026-07-09.md:110-129`). Yet `AGENT.md:151-155` still labels it "The one end-to-end positive". The appropriate baselines (a unigram/cache-LM bias with the same SGD, frozen model, held-out split, multiple seeds) are absent. **Verdict: uncontrolled and void as evidence; remove it from the positive column.**

Search scope: the parent coherence_lattice tree excluding `node_modules`, `.git`, `target` and foundation copies; grep for `EXP-103|exp103`, `sparse_clr.py`, and −46% variants.

---

## 7. Is there a testable thesis, and what would decide it?

**The thesis as it could be stated.** A physical network of coupled phase oscillators, whose *own* dynamics perform both inference (settling) and learning (a local two-phase or free-phase rule), yields a capability or cost advantage over matched digital learners. Examples of such advantages: energy/latency per update, sample efficiency, or retention under interference with noisy or partial cues.

This is a legitimate, falsifiable hypothesis with active literature: Wang–Wanjura–Marquardt 2024, Laydevant et al. 2024, Ahmadi 2026 (all [record]).

**Why the current structure cannot decide it.**

1. **The Lean track** proves identities that are true for *any* finite energy-based model, or are conditional on premises (Gibbs settling, Flow existence, basin entry, error receipts) that are exactly the empirical questions. No Lean theorem here can distinguish "oscillator" from "any Gibbs sampler".
2. **The RR03 track** uses exact-recall tasks on known corpora, where a KV store is optimal by construction and the oscillator is not in the learning loop. A negative result cannot refute the thesis, because the thesis was never instantiated. A positive result would have been impossible, because the oscillator only recomputes a digital quantity.
3. **The binding track** scores differential damage relative to a handicapped decoder on problems a digital greedy solver completes (g=0).

**A decisive experiment (sketch; preregister all of it).**

- **Task.** Something where a lookup table is *not* optimal: generalization from noisy/partial cues or held-out compositions, or a continual-learning stream with distribution shift. Examples: pattern completion with corrupted cues; a small continual classification stream (split/permuted tasks); associative recall with held-out cue perturbations. Report accuracy, forgetting and cost.
- **Arms (same graph, same parameter count):**
  - (A) Kuramoto/XY network trained *only* by the oscillator-native local rule (finite-T EP or CLR), with no digital learner in the loop.
  - (B) The same network and energy trained by exact implicit differentiation or BPTT through the settle. This is the function-class upper bound and isolates learning-rule loss.
  - (C) The same graph with the oscillator replaced by a non-periodic continuous Hopfield / quadratic energy, trained by the same EP rule. This isolates "oscillator-ness".
  - (D) A matched digital network trained by backprop.
  - (E) A random reservoir with trained linear readout, using a *non-frustrated* positive-weight medium and a signed medium, at matched size.
  - (F) KV / nearest-neighbour with the same memory budget.
  - (G) Frozen-weight and label-shuffle nulls.
- **Symmetric budgets.** Nested CV over each arm's hyperparameters with identical budgets; held-out test split; ≥10 seeds; confidence intervals; prespecified margins.
- **Primary endpoints where oscillators could plausibly win:** (1) retention/forgetting under a fixed plasticity budget on held-out noisy cues; (2) an honest physical cost model (settle steps × N × energy per step on specified hardware, or analog hardware measurements) against FLOPs of (D).
- **Decision rules.**
  - If (A) fails to beat both (D) and (E) on every primary endpoint, the "causally useful body" thesis is refuted at that scale.
  - If (A) ≈ (C), periodicity is decorative and the result belongs to generic EBM/EP, not oscillators.
  - If (A) ≪ (B), the local rule, not the substrate, is the bottleneck.
  - Only (A) > (D), (E), (F) with (A) > (C) supports an oscillator-specific claim.
- **Formal work that would matter.** Instead of more finite bookkeeping: a continuum (torus) version of the finite-T EP identity with a finite-sample variance bound, compared against the single-phase covariance estimator. That would say whether the two-phase contrast buys anything at finite T.

---

## 8. Literature consulted

- Scellier, B. (2021). *A deep learning theory for neural networks grounded in physics*, arXiv:2103.09985. §6.2, Thm 6.2 (Eqs. 6.13–6.21), attributed to Scellier & Bengio 2017, App. C. **[read]** (PDF text extracted; §6.2 read at thesis pp. 97–99).
- Scellier, B. & Bengio, Y. (2017). *Equilibrium Propagation*, Front. Comput. Neurosci. 11:24 / arXiv:1602.05179. **[record]**. Content of App. C taken from the thesis attribution above.
- Litman, E. (2025, rev. 2026). *Equilibrium Propagation Without Limits*, arXiv:2511.22024. **[record: abstract]**
- Wang, Q., Wanjura, C. C. & Marquardt, F. (2024). *Training Coupled Phase Oscillators as a Neuromorphic Platform using Equilibrium Propagation*, arXiv:2402.08579. **[record: abstract]**
- Laydevant, J., Marković, D. & Grollier, J. (2024). *Training an Ising machine with equilibrium propagation*, Nat. Commun. 15:3671. **[record]**
- Ahmadi, M. R. (2026). *The Phase Is the Gradient: Equilibrium Propagation for Frequency Learning in Kuramoto Networks*, arXiv:2604.10272. **[record: abstract]**
- Ackley, D. H., Hinton, G. E. & Sejnowski, T. J. (1985). *A learning algorithm for Boltzmann machines*, Cognitive Science 9:147–169. **[record]**
- Movellan, J. R. (1991). *Contrastive Hebbian learning in the continuous Hopfield model*, Proc. 1990 Connectionist Models Summer School, 10–17. **[record]**
- Xie, X. & Seung, H. S. (2003). *Equivalence of backpropagation and contrastive Hebbian learning in a layered network*, Neural Computation 15(2):441–454. **[record]**
- Wang, T. & Roychowdhury, J. (2019). *OIM: Oscillator-based Ising machines for solving combinatorial optimisation problems*, UCNC 2019, LNCS 11493 / arXiv:1903.07163. **[record]**

## 9. Limits of this review

- I sampled about 15 of the 185 Aug–Sep Lean files in depth. The 126/185 "no trig token" count is a lexical proxy.
- I did not execute Lean, rigs, or checkers. B-series numbers are transcribed from committed Decision and Review files, not re-derived. The binding table is read from the saved JSON.
- I did not verify the Rust defects cited in AGENT.md §6.
- The Scellier & Bengio 2017 App. C content is taken from the thesis's own restatement and attribution, not from the 2017 PDF.
