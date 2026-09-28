# PRIOR_ART.md

**Experiment:** Joint Kuramoto-phase / CLR-coupling gradient-flow closure of Theorem L — `A_K = -η·R₀(K)·∂G/∂K` under a state-dependent (coupling-mobility) metric, with `G(φ,K) = -Σ_e K_e cos(Δφ_e) + Σ_e U(K_e)`, `U'(K) = 2K/(r·R₀(K))`, no two-timescale argument, living `c = cos(Δφ(t))`.
**Repo:** `foundation-main` (github.com:project-89/Foundation.git), HEAD `eab803d5` (2026-09-27). Grounding reads for this note: `docs/COHERENCE_FIRST_FOUNDATION.md`, `Foundation/Rung0_Substrate/{Capital,Ascent,CLR,CLRCouplingFieldDynamics}.lean` (read in full, 2026-09-28).

---

## 1. Verdict first

- **The exact object does not exist and is not a duplicate of a closed result.** No file in the tree states or proves a continuous-time joint `(φ(t),K(t))` gradient flow. Three independent files explicitly disclaim it: `Foundation/Rung0_Substrate/CLRCouplingFieldDynamics.lean:9-13` ("Nothing here claims a joint all-time phase/coupling process"), `Foundation/Rung0_Substrate/StuartLandauReciprocalCLR.lean:7-8` ("no… joint state/parameter potential"), and the prereg `experiments/lm_core/formalization/STUART_LANDAU_CLR_SEAM_PREREG_V1.md` §6 (forbids claiming "a joint state/parameter potential not actually proved"). Two independent 2026-09-22 external reviews (`docs/reviews/external_review_2026-09-22/inventory/L2_foundation_lib.md:294-353`, `.../gapmap/group_body-learning.md:89-98`) converge on the same conclusion. This is the recognized open keystone, named in `ARCHITECTURE.md:158` as `A_K=∇_K C reduction`.
- **The specific category of construction — a single fixed-weight scalarized joint functional — was already designed and empirically rejected once.** `docs/UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md` and `docs/LEARNING_THERMODYNAMICS_2026-07-02.md` (§3, "T1… DEFER") propose almost exactly this object and defer it on stated grounds: exp17 found the candidate joint terms orthogonal (`corr(ΔI_H,ΔL_CE)=0.095, p=0.46`), arguing a *constrained/Lagrangian* form is "the sharp target," not a plain scalarization. This is a near-duplicate design, not a duplicate result — the new experiment must either address this null result or explain why its `G` avoids the failure mode.
- **The "canon Thm 7.1 is circular" premise is not new and the ledger fix it names is already a known, unfixed, filed item.** Found 2026-06-23 (`git c22cd3a0`), replaced in-tree by the genuine (phase-only) result (`Ascent.lean`), and re-flagged independently by an external review on 2026-09-22 (`docs/reviews/external_review_2026-09-22/foundations/B_physics.md:76-82`). Verified directly in this pass: `docs/COHERENCE_FIRST_FOUNDATION.md` still states Theorem L "**PROVEN**" at lines 200-206 and in the ledger at lines 353/355, as of the current HEAD.
- **Every individual building block the proposal needs at fixed `c` is already proven**, and I independently re-verified the key algebraic reduction: `Foundation/Rung0_Substrate/CLR.lean:43-51` proves `K̇ = η[c·R₀(K)-2K/r] = -V'(K)`; rewritten, `K̇ = -η·R₀(K)·[U'(K)-c]` with `U'(K)=2K/(r·R₀(K))` exactly. **So the proposed mobility form of `A_K` is not new content at fixed `c` — it is a rescaling of N-CLR-GRAD, already kernel-proven.** The novel content is entirely in making `c` live and in the state-dependent metric.
- **The proposed metric hits a real Lean/mathlib obstacle, visible directly from the file I read.** `Ascent.lean`'s reusable Lyapunov lemma (`gradientFlow_hasDerivAt`/`gradientFlow_descent`) is stated over a **fixed** `[InnerProductSpace ℝ F]` instance. A metric that varies with `K(t)` along the trajectory (`⟨u,v⟩_K = u·(ηR₀(K))⁻¹·v`) is a genuine state-dependent (Riemannian/Onsager/metriplectic) structure, and no modality of the sweep found any such machinery anywhere in the tree (`Fisher metric`/`natural gradient`/`mobility`/`Riemannian gradient`/`Onsager`/`GENERIC`/`metriplectic` all grepped, all empty except the amplitude-sector precedent below). Closing this needs either new Riemannian gradient-flow infrastructure or a reparametrization trick.
- **Two Lean counterexamples and two Lean no-go results are load-bearing constraints**, not obstacles to the proposal per se, but hard boundaries any proof strategy must respect (see §6).

---

## 2. Scope searched

Four independent passes (lean / ledger / experiments / parent), 74 items total (lean 19, ledger 18, experiments 17, parent 20). The `parent` pass re-reads the same Foundation files via a second worktree at the wayfaring `06_intelligence/coherence_lattice/foundation` checkout (confirmed same commit content) — its Lean-file findings duplicate rather than independently corroborate the `lean`/`experiments`/`ledger` passes; only its journal/`clr.py` findings are genuinely new corpus.

- **lean**: Full reads of `Capital.lean`, `Ascent.lean`, `CLR.lean`, `CLRCouplingFieldDynamics.lean`, `Fiedler.lean`, `FiniteTempEP.lean`; header+theorem-signature reads of ~12 adjacent files; declaration-list grep of `KuramotoFlowGlobal.lean`; full read of `docs/COHERENCE_FIRST_FOUNDATION.md` §4/§5/§8 and `T5_AMPLITUDE_PRECISION_2026-07-02.md` §0-3. **Not covered**: `RG_BRIDGE_IDENTITY`, `L1_STIFFNESS_SCOPING`, `EP_GAP_LEDGER`, `EP_KURAMOTO` (grep only); Rung1+ sectors; `docs/intake/`/`research_registry/` prereg listings; the original canon markdown (not present in either checkout — not re-verified at source); no Lean build / `#print axioms` run.
- **ledger**: Full read of `docs/COHERENCE_FIRST_FOUNDATION.md`, most Rung0_Substrate capital/CLR files, `UNIFIED_FUNCTIONAL_CONSTRAINED`, `LEARNING_THERMODYNAMICS`, external-review foundations/inventory docs, `mechanism_harvest_2026-09-26`, all 43 `experiments/lm_core/hypotheses/*.json` (grepped). **Not covered**: `experiments/lm_core/{intake,protocols,reconciliation/v2_receipts}` trees (explicitly, for time-budget reasons — flagged as the likeliest place to find more direct duplicate preregs); `program/`; no numeric/cert reproduction.
- **experiments**: Full/targeted reads of 15 Rung0_Substrate files; `git log --all` grep for circularity/two-timescale/Fisher/Stuart-Landau/Fokker-Planck terms, with commits `c22cd3a0` and `dc22bec0` inspected in full; repo-wide term greps; branch-name search for a literal `48_clr_two_timescale_formalization` (not found). **Not covered**: `FOUNDATION_LIVING_MIND_ALL_REF_AUDIT` + manifest (large, only grep-touched); `TPD_THEOREM`/`UNIFIED_FUNCTIONAL_CONSTRAINED`/`EDGE_LAW_PINNING`/`TWO_OVER_PI_FINAL_STATUS` read only by proxy citation; no numeric run outputs opened; no unfiltered `git log --all` walk.
- **parent**: Full/substantial reads of ~19 Rung0_Substrate files (same commit content), `CONTENT_K_ENERGY_THEORY_2026-07-17.md`, external-review B_physics/inventory/gapmap excerpts, repo-wide term greps (`two-timescale`, `Fisher metric`, `Onsager`, `GENERIC`, `metriplectic`, `A10.2` — all negative or as reported). Parent-repo (wayfaring, non-`foundation/`) directory-listed and grepped; `journal/2025-12-04-lyapunov-coherence-capital-implementation.md` read in full; `coherence_lattice/clr.py` and `coherence_lattice/coherence_capital.py` spot-checked. **Not covered**: the ~90-file canon corpus itself (cited only indirectly); numeric/log result files; the ~20.7k-line measure-theoretic jump-process layer; `lattice_engine/src/*.rs`; `coherence-lattice-compression/docs/`.

**Refuted/invalidated items found (≥6, named)**: (1) canon LT-01 Thm 7.1's proof — circular, invalidated by `git c22cd3a0`; (2) LT-214 "CLR self-tunes to `K_BKT`" — downgraded PROVED→REFUTED, `docs/COHERENCE_FIRST_FOUNDATION.md` §3; (3) the `KuramotoFlowGlobal.lean` node title "Ascent law UNCONDITIONAL" — flagged overclaiming by external review; (4) row-softmax coupling as a gradient flow — refuted by a Poincaré argument, `CONTENT_K_ENERGY_THEORY_2026-07-17.md` §0 verdict 3; (5) plain scalarized joint functional `F[θ,a,K]` as the right closure object — empirically rejected (exp17 orthogonality), `UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md`/`LEARNING_THERMODYNAMICS_2026-07-02.md`; (6)-(7) two Lean no-go proofs in `StuartLandauNoPotential.lean` (asymmetric coupling and rotation terms admit no global C² Euclidean scalar potential).

---

## 3. Results that prove / disprove / clarify / limit the question

**Proves (reusable, fixed-`c`/fixed-`K` slices):**
- `Foundation/Rung0_Substrate/CLR.lean:43-51` (`clrDrift_eq_neg_grad_vonMisesPotential`, N-CLR-GRAD) — bulk CLR drift `= -∇_K V` at fixed `c`. **status: lean_proven, verified confirmed.** Independently re-verified by me: algebraically identical to the experiment's proposed mobility form.
- `Foundation/Rung0_Substrate/Ascent.lean:31-51` (`gradientFlow_hasDerivAt`, `gradientFlow_descent`) — abstract `φ̇=-∇H ⇒ dH/dt=-‖∇H‖²≤0` over any real Hilbert space `F`. **status: lean_proven, confirmed.** Directly reusable if `(φ,K)` can be cast into one fixed inner-product space — see §7.
- `Foundation/Rung0_Substrate/LaSalle.lean:27-38` (corrected locator, was ~24-40) — LaSalle stated over an arbitrary topological space/flow/Lyapunov function. **status: lean_proven, narrowed** (axiom-basis quote misattributed in the original citation to this file rather than `Ascent.lean:20`, substance holds).
- `Foundation/Rung0_Substrate/KuramotoFlowGlobal.lean:338,354` — unconditional PLM convergence, fixed-`K` only. **status: lean_proven.**
- `Foundation/Rung0_Substrate/UniversalCoherenceProduction.lean:404,429` (`pasCapital_monotone_of_kuramotoFlow`) — capital ascends under reciprocal rank-one Kuramoto flow, `ρ` fixed, `K` not CLR-evolved. **status: lean_proven, confirmed.**
- `Foundation/Rung0_Substrate/OscillatoryCoherenceCapitalGrowth.lean:49,87` — `C'=ρ·‖∇H‖²` (reciprocal) vs. `C'=ρ·(½‖∇H‖²-gain·residualPower)` (directed, can go negative). **status: lean_proven, confirmed.**

**Disproves (counterexamples/no-gos — hard constraints, see §6):**
- `Foundation/Rung0_Substrate/UniversalCoherenceProduction.lean:215-225` (`positive_capital_does_not_force_nonnegative_derivative`). **confirmed.**
- `Foundation/Rung0_Substrate/OscillatoryStructuralCapitalGrowth.lean:223-228` (`depthIncrease_alone_does_not_force_capitalGrowth`). **lean_proven.**
- `Foundation/Rung0_Substrate/StuartLandauNoPotential.lean:46-92,115-168` — no global C² scalar potential for directed coupling or rotation terms (mixed-partial obstruction). **lean_proven.**

**Clarifies (bridges proven only in narrow scope):**
- `Foundation/Rung0_Substrate/PhaseAlignmentInstantiation.lean:107,119` — `I_φ ↔ -H` proven only single-band, fixed-weight, rank-one `K_ij=w_iw_j`. **confirmed.**
- `Foundation/Rung0_Substrate/UniversalCoherenceProduction.lean` header, lines 7-17 — explicit "does NOT prove" list covering exactly gaps 1 and 3. **confirmed.**
- `docs/T5_AMPLITUDE_PRECISION_2026-07-02.md:127,154` (corrected from ~114-133) — the *only* Fisher-metric/natural-gradient/mobility construction in the corpus, and it is for amplitude `a`, not coupling `K`. **status: measured_adjudicated (DERIVED+NUMERIC), confirmed.** I independently re-verified `docs/COHERENCE_FIRST_FOUNDATION.md:92-93`: the Fisher-metric remark there is explicitly in the `A_a` (amplitude) bullet, not `A_K`.
- `docs/COHERENCE_FIRST_FOUNDATION.md:200-206,353,355` — Theorem L still stated PROVEN at current HEAD despite the in-tree circularity finding. **I independently re-verified these exact lines by direct read; status: measured_adjudicated.**

**Limits (scope fences that bound the experiment's reach):**
- `Foundation/Rung0_Substrate/CLRCouplingFieldDynamics.lean:9-13,62,202` — operator-split Euler write, explicitly not a joint continuous process. **I read this file in full; confirms the disclaimer verbatim and confirms the mechanics** (see §7 for a concrete reuse note).
- `Foundation/Rung0_Substrate/Fiedler.lean:25-32` (`fiedler_sum_zero`) — structural channel budget-neutral, cannot move `⟨K⟩`. **lean_proven.**
- `docs/RG_BRIDGE_IDENTITY_2026-07-05.md` §4.3 — PLMs are generically a manifold, not an isolated point varying Lipschitz-continuously with `K`; "living `c`" is not obviously well-defined. **hypothesis_open, confirmed.**
- `Foundation/Rung0_Substrate/CoherenceCapitalThermodynamics.lean:101,116` — generalized-second-law bound: a closed/autonomous system cannot have strictly positive calibrated capital production without an identified resource. **lean_proven**, read only at header level in the source pass — flagged for a fuller read (§8).

---

## 4. Mechanisms available

**Use:**
- `Ascent.lean:gradientFlow_hasDerivAt/gradientFlow_descent` — the Lyapunov-descent core. Directly applicable *if* `(φ,K)` can be packaged as one fixed `InnerProductSpace ℝ F` instance for the duration of the proof (see §7 caveat on state-dependent metrics).
- `LaSalle.lean` — generic topological-space LaSalle. Reusable the moment a genuine `Flow` object on the joint state space exists (none does yet — building it is new work, not a citation).
- `CLR.lean:clrDrift_eq_neg_grad_vonMisesPotential` — the fixed-`c` bulk-channel gradient identity; algebraically identical to the proposed `U'(K)` term. Use as the base case / regression target for any living-`c` generalization.
- `Bessel.hasDerivAt_log_I0` (underlying `CLR.lean`) — axiom-free, use as-is.
- `OscillatoryCoherenceCapitalGrowth.lean` reciprocal-rate formula — use as the required reduction check: any new joint-`G` theorem must specialize to `C'=ρ·‖∇H‖²` when `K` is frozen.
- `StuartLandauNoPotential.lean`'s mixed-partial (`second_derivative_symmetric`) obstruction check — use as the *required* consistency test on the literal proposed vector field before trusting that `∂G/∂K` and `∂G/∂φ` reproduce CLR and Kuramoto simultaneously.
- `T5_AMPLITUDE_PRECISION_2026-07-02.md` §3's natural-gradient reparametrization template — use as a strategy precedent for turning the "state-dependent metric" into an ordinary Euclidean gradient via a change of variables (see §7), since it is the one place in the corpus this exact move has been executed and adjudicated.

**Decline, with reason:**
- `Cancellation.lean:antisym_dsum_symm_zero` — confirms only symmetric `K` enters `H`; **decline** extending `G` to directed/asymmetric `A_K` (consistent with, and reinforced by, the `StuartLandauNoPotential` no-go).
- `Fiedler.lean`/`FiedlerEdgeIntegrity.lean` structural-channel mechanisms — **decline** folding the Fiedler/structural channel into the same scalar `U(K)` as the bulk channel; proven budget-neutral and the spine doc keeps the two channels separate by design.
- `FiniteTempEP.lean:gibbsLossGrad_hasDerivAt` (score identity) — **decline** citing directly; it's proven for an arbitrary task loss `L` under thermal phase sampling, never instantiated on the Kuramoto energy or on `C` itself. Reuse requires new instantiation work.
- `docs/L2_ATTRACTOR_THEOREM_2026-07-07.md` / `docs/TPD_THEOREM_2026-07-05.md` two-timescale SA machinery — **decline**; this is exactly the route the experiment states it wants to avoid, it is not kernelisable in mathlib now (no SA/ergodic theory), and it carries a documented target-smuggling null result (`l2_precheck.py:212,220`).
- `Foundation/Rung0_Substrate/CLRCouplingFieldDynamics.lean:selectedReciprocalCLREuler` — **decline** as a base to extend into a continuous joint ODE; it is discrete and operator-split by explicit design (see §7 for what it *is* useful for).
- `ThermalEpochCapitalLegality.lean` legality-gate wiring — **decline** unless the closure is meant to interoperate with the certified execution layer; it is a different (conditional-hypothesis, not derived) mechanism.

---

## 5. Duplicates and near-duplicates

- **`experiments/lm_core/formalization/STUART_LANDAU_CLR_SEAM_PREREG_V1.md`** (LMFORMAL-0020/21/22) — closest prior preregistration for exactly "a joint state/parameter potential," explicitly filed OUT OF SCOPE with the note that such a law "requires a new preregistration and theorem family." **This experiment is the unfiled successor to this prereg**, not a new proposal in a vacuum — it should be filed as extending/superseding LMFORMAL-0020/21/22 and cross-linked.
- **`docs/UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md` + `docs/LEARNING_THERMODYNAMICS_2026-07-02.md` §3 (T1)** — near-duplicate design (one `F[θ,a,K]` whose gradient generates phase+CLR+noise dynamics), explicitly deferred for a stated empirical reason (exp17 orthogonality). Differs from this experiment in: (a) it wanted a *constrained/Lagrangian* form, this proposes a *plain scalarized* form (the category exp17 argued against); (b) it never used the mobility-metric device this experiment proposes. The exp17 null result is the single most important thing this experiment must address or distinguish itself from.
- **`experiments/lm_core/hypotheses/LMHYP-0020.json`** — open hypothesis "the coupled CLR, Fiedler, and vortex fixed point at `K_BKT` is an attractor," same joint-dynamics territory, different target (`K_BKT` vs. unconditional `dC/dt≥0`). Cross-link recommended, not a duplicate.
- **`docs/reviews/external_review_2026-09-22/foundations/B_physics.md:76-82`** — duplicates the pasted report's "one thing to fix now" (stale ledger line), already filed 6 days before this task.
- **`docs/reviews/external_review_2026-09-22/inventory/L2_foundation_lib.md:294-353`** — a near-exact duplicate of this whole sweep's gap enumeration, with a 5-item gap list matching the pasted report's 4 gaps almost 1:1; should be the primary prior-art anchor.
- **`docs/CONTENT_K_ENERGY_THEORY_2026-07-17.md`** — a working proof template for "one functional whose gradient gives both the state flow and the K flow," but for algebraic `K=g(state)`, not an independently-evolving CLR ODE — an important structural near-duplicate that also contains the row-softmax negative result (§6).

---

## 6. Do-not-do constraints

- **Do not infer ascent from state positivity or structural growth alone.** `UniversalCoherenceProduction.lean:215-225` and `OscillatoryStructuralCapitalGrowth.lean:223-228` are proven counterexamples to exactly that move; any `dG/dt≤0` argument must use the actual dynamics.
- **Do not claim a global C² Euclidean scalar potential for directed/asymmetric coupling or for intrinsic-frequency/rotation terms.** `StuartLandauNoPotential.lean` proves this is impossible (mixed-partial obstruction) — bounds any extension of `G` beyond symmetric, reciprocal `K_e`.
- **Do not claim `V=C` or `PAS=-H` outside the single-band, fixed-weight, rank-one bridge** without explicitly superseding `UniversalCoherenceProduction.lean`'s own "does NOT prove" scope list (lines 7-17) and `PhaseAlignmentInstantiation.lean`'s scope.
- **Do not claim a joint continuous-time `(φ,K)` process or a joint state/parameter potential already exists.** Contradicted on record by `CLRCouplingFieldDynamics.lean:9-13` and `StuartLandauReciprocalCLR.lean:7-8`.
- **Do not assume the bulk-CLR cost term settles near `K_BKT=2/π` as a minimum.** `docs/COHERENCE_FIRST_FOUNDATION.md` §3 proves/measures it is a *repelling* fixed point of the derived channel (LT-214 refuted).
- **Do not fold the Fiedler/structural channel into the same scalar `U(K)` as the bulk channel.** Proven budget-neutral (`Fiedler.lean:fiedler_sum_zero`); the spine doc keeps the channels separate by design.
- **Do not treat the plain scalarized joint functional as license-free.** `UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md` reports this exact category measured and rejected (exp17); reuse requires addressing why that null result doesn't apply to this `G`.
- **Do not assume "living `c`" is a well-defined function of `K`.** `RG_BRIDGE_IDENTITY_2026-07-05.md` §4.3: PLMs are generically a manifold; an isolation/genericity argument is missing, not just a two-timescale averaging step.
- **Do not claim unconditional strict capital ascent for a literally closed/autonomous system** without reconciling against `CoherenceCapitalThermodynamics.lean`'s generalized-second-law bound (closed system ⇒ no strictly positive calibrated production without a resource).

---

## 7. Consequences for this experiment's design or interpretation

1. **The `U'(K)=2K/(r·R₀(K))` mobility term requires no new proof at fixed `c`.** I verified directly: `CLR.lean:43-51` gives `K̇=η[c·R₀(K)-2K/r]=-V'(K)`; algebraically, `K̇=-η·R₀(K)·[U'(K)-c]` when `U'(K)=2K/(r·R₀(K))`. The proposal's `A_K = -η·R₀(K)·∂G/∂K` restricted to the bulk channel, fixed `c`, is a rescaling of N-CLR-GRAD, not new content. State this explicitly rather than re-deriving it.
2. **The φ-side of `G` is also not new.** `-Σ_e K_e cos(Δφ_e)` is literally the Kuramoto/XY energy `H` (`Ascent.lean`, `Cancellation.lean`); `∂G/∂φ = ∂H/∂φ` exactly when `K` is momentarily frozen (`K` enters `H`'s φ-partial only as a coefficient, no extra chain-rule term). The genuinely open content is entirely the K-side and the mixed partials.
3. **The core technical obstacle is that `Ascent.lean`'s reusable lemma is stated over a *fixed* `InnerProductSpace ℝ F`.** A metric that varies with `K(t)` along the trajectory (mobility `ηR₀(K)`) is a state-dependent/Riemannian structure that this typeclass cannot directly represent, and no Fisher/Onsager/GENERIC/metriplectic machinery exists anywhere in the tree to fall back on. Two honest paths: (a) build new Riemannian gradient-flow infrastructure in Lean (substantial, unprecedented in this repo), or (b) find a change of variables `κ_e=f(K_e)` under which the *ordinary* Euclidean gradient flow in `κ` pushes forward to the CLR drift in `K` — exactly the reparametrization trick already executed and adjudicated for the amplitude sector in `T5_AMPLITUDE_PRECISION_2026-07-02.md` §3, never attempted for `K`. Route (b) is the more tractable next step and should be tried first.
4. **"Living `c`" plumbing already exists as data, not as a theorem.** `CLRCouplingFieldDynamics.lean:66-67` already reads `c = Real.cos(phase i - phase j)` from the *current* phase argument at call time — the syntactic shape of "living `c`" is present. What's missing is any continuous-time ODE or Lyapunov statement attached to it; the existing theorem (`selectedReciprocalCLREuler_symmetric`) proves only a symmetry-preservation fact about the discrete write. A tractable intermediate goal: prove a discrete-time Lyapunov *decrease* statement for this exact operator-split map (which already exists), before attempting a continuous joint ODE — this reduces the new-math burden and gives a concrete target that reuses existing code.
5. **Proving `dG/dt≤0`, even completely, does not by itself close Theorem L.** `Capital.lean:capital_deriv` (product rule, pure algebra) means `dC/dt≥0` still needs the `I_φ↔-H` bridge (proven only single-band/rank-one, `PhaseAlignmentInstantiation.lean`) and the `ρ` growth law (held fixed in every existing capital-ascent theorem: `UniversalCoherenceProduction.lean`, `OscillatoryCoherenceCapitalGrowth.lean`). The proposal's `S·Ābar - ΣU` "free capital" term is not shown to bridge to the proven composite `ρ=N_active·K̄·B_fb·(1+β·NPD)` — this bridge does not exist anywhere in the corpus and is a distinct, unaddressed piece of work from the `G`-descent claim. State the experiment's scope explicitly as closing gaps 1–2 (bond landscape, living `c`) only; gaps 3–4 remain separate frontiers.
6. **Scope the construction to bulk/Shannon-channel, symmetric/reciprocal `K_e` only**, matching `Cancellation.lean`'s proven symmetric-part-only result and the `StuartLandauNoPotential.lean` no-go for directed coupling — this is already the corpus's licensed scope, not a weakening.
7. **The ledger staleness fix (`docs/COHERENCE_FIRST_FOUNDATION.md:200-206,353,355`) is independent of and prior to this work** — it should be done regardless of whether the joint-gradient-flow closure succeeds, and doing it does not require or presuppose any part of this experiment.

---

## 8. Completeness critique

- **No Lean build or `#print axioms` was run independently in any pass.** Every "no sorry"/"blessed three axioms" claim underlying this whole prior-art review is sourced from docstrings/commit messages. Before relying on `Ascent.lean`/`LaSalle.lean`/`KuramotoFlowGlobal.lean`/`CLR.lean`/`Capital.lean` as a clean foundation, run `lake build` and `#print axioms` on the actual chain.
- **The original canon markdown (`papers/.../canon/v4_2026-02-14/01_coherence_capital_product_theorem.md:720,740`) was never located or read in either checkout.** The circularity claim (A10.2 assumes `dC/dt≥δ₊`) rests entirely on the adjudicating commit message, not on re-reading the source proof. Find this file and re-verify.
- **`experiments/lm_core/{intake,protocols,reconciliation/v2_receipts}` were not searched** for additional preregistrations of "joint gradient flow" or "natural gradient CLR" — the likeliest place to find a more direct duplicate than what's reported here.
- **The stochastic/Fokker-Planck angle the task explicitly asked about was not resolved.** `LangevinEstimatorRefinement.lean` exists but was not read in depth (flagged as a noise estimator, not a joint free energy — unverified). No modality confirmed or ruled out a Fokker-Planck free-energy treatment of the joint system.
- **`CoherenceCapitalThermodynamics.lean` and `FiniteNonequilibriumFreeEnergy.lean`** (the closed-system/generalized-second-law tension in §6) were read only at header/first-40-lines level — read in full before treating that constraint as settled.
- **The exp17 orthogonality null result (`corr=0.095, p=0.46`)** that drives the most load-bearing duplicate finding in §5 was not independently rerun or its source script located.
- **No search checked whether the Borkar-style two-timescale machinery (`ADIABATIC_SPEEDLIMIT_2026-07-04.md`, built for the EP/routing-weight `K`) has since been pointed at the actual CLR `K` elsewhere** — a targeted `grep -i borkar` across the full tree was not reported by any modality.
- **My own §7 point 3 (typeclass mismatch: fixed `InnerProductSpace` vs. state-dependent metric) is my analysis of the read files, not confirmed by attempting or compiling the construction** — should be checked by whoever formalizes it, since Lean/mathlib specifics can surprise.
- **Rung1+ sector files were explicitly excluded** as out-of-scope for this substrate question but never checked for a reusable joint-dynamics Lyapunov pattern that might exist in a different physical sector.

---

## 9. Builder's responses to this sweep (2026-09-28; written before registration)

1. **The circularity is verified at source.** The canon file
   `papers/current/lattice_theory/canon/v4_2026-02-14/01_coherence_capital_product_theorem.md` (parent repo), §7.2,
   proves Theorem 7.1 item (1) with "Item (1) is exactly assumption (A10.2)", and A10.2 (§7.1) assumes
   `dC/dt ≥ δ₊` outside intervention intervals.
2. **The metric obstacle (§7 point 3) does not arise.** `JointCoherenceAscent.lean` never builds a Riemannian
   structure.
   - It proves the joint dissipation identity directly in coordinates: the chain rule per bond term, an index swap
     (`sum_mul_phaseGrad`), and the two sums of squares.
   - It elaborates with `lake env lean`, and `#print axioms` for all five theorems gives the blessed three only
     (`/private/...` check reproduced by `formal_check.py`).
   - The mobility appears only as a nonnegative coefficient.
3. **"Living c" (§6):** the theorem never treats `c` as a function of `K`. It reads `c_e = cos Δφ_e(t)` from the
   phase state on the joint trajectory, so the PLM-manifold issue in `RG_BRIDGE_IDENTITY` §4.3 does not enter.
4. **The exp17 null** (`UNIFIED_FUNCTIONAL_CONSTRAINED`, `corr(ΔI_H, ΔL_CE) = 0.095`) concerns whether coherence
   change co-moves with a TASK loss. That is an empirical tracking question. The theorem here has no task loss and
   makes no tracking claim. It is a mathematical Lyapunov statement about the unsupervised substrate dynamics
   (A_φ + bulk A_K), so the null does not bear on it. Whether 𝒞 tracks learning is a separate empirical question;
   the registered QC-1 replay addressed a related capital (Decision 6a54924e).
5. **The generalized second law** (`CoherenceCapitalThermodynamics.lean`): the free capital 𝒞 = −G is the negative of
   a free-energy-like function of an overdamped dissipative flow. Its increase is relaxation: dissipated power
   `‖∂H/∂φ‖² + η Σ R₀(U′ − c)²` leaves to the bath. No negentropy is stored. 𝒞 is also bounded
   (`𝒞 ≤ Σ_e k_e − Σ_e U(k_e)`, maximized over k), so the theorem gives settling into coherent structure, not
   sustained growth. Sustained growth still requires resource input, consistent with
   `noInput_capitalChange_nonpositive`, whose conversion premise (capital stored as negentropy) this 𝒞 does not
   satisfy.
6. **Near-duplicates and lineage.** This is the successor the Stuart–Landau seam prereg deferred
   (`STUART_LANDAU_CLR_SEAM_PREREG_V1.md` §6: a joint state/parameter potential "requires a new preregistration and
   theorem family"). It is cross-linked to LMHYP-0016 (that seam) and LMHYP-0020 (coupled CLR/Fiedler/vortex
   attractor). The Fiedler channel is kept out of `U`, as the sweep's §6 requires.
7. **Proven scope stays as stated in LMHYP-0044.** It closes gaps 1-2 of the pasted analysis (bond landscape vs
   capital; living `c`) for the bulk channel. Gaps 3-4 (the `I_φ ↔ −H` bridge for PAS; the full composite ρ with
   NPD) remain open.

## 10. Thermal extension: builder's canon check (2026-09-28; before any registration)

This covers `ThermalJointCoherenceAscent.lean`: noisy phases on a finite grid, master equation in detailed balance with
the Gibbs law of the current couplings, and A_K driven by the ensemble alignment ⟨c⟩. The sweep in §1-§8 predates
this extension, so the builder checked the thermal sources directly. The search is a grep of Foundation Lean/docs and
the parent repo for Fokker, R₀², partition function, variational free energy, Boltzmann machine, Neal–Hinton and
log Z. The hits below were then read.

**In-tree results the file builds on (reused, not re-proved):**
- `FiniteMarkovThermodynamics.lean`: strict rates, master-equation velocity, detailed balance, entropy production ≥ 0,
  and `relativeEntropyVelocity_eq_neg_entropyProduction` (the H-theorem identity; used directly).
- `FiniteNonequilibriumFreeEnergy.lean`: `F[p] − F_eq = T·D(p‖eq)`. It gives the bridge
  `𝒞_T = T log Z − ΣU − T·D`.
- `FiniteNoisyOscillatorThermodynamics.lean`: energy-biased Boltzmann rates satisfy detailed balance. It gives
  realizability (`boltzmannRates_realize`).

**Results that limit or clarify:**
- `passive_noisyKuramoto_capitalRate_nonpositive` bounds a NEGENTROPY-calibrated capital (∝ D). 𝒞_T has the opposite
  sign (−F), so its passive rise is relaxation, not stored negentropy. This is the same reconciliation as §9 item 5.
- `GibbsEntropy.lean` (LT-18 core) proves the exponential-family fluctuation identities at a single scalar β
  (uniform coupling). It is related but covers no coupling learning.
- The corpus entropy-bridge note (2026-02-11) has Theorem 8A.1: relative free energy dissipates under reversible
  phase diffusion at FIXED K. This is the passive half only.

**Near-duplicates (the file must cite them, and does):**
- `CLR.lean` N-CLR-GRAD: `K̇ = η[c·R₀ − 2K/r] = −∇V`, `V = η[−c log I₀ + K²/r]`. It is single-bond, at fixed `c`.
- LT-67 (`journal/theory/2026-02-17-lt67-clr-potential-theory.md`): "CLR = gradient descent on
  V = η[−log I₀(K) + K²/r]".
  - This is exactly the adiabatic, single-bond, continuum (T = 1, `log Z = log I₀`) shadow of the Hebbian-decay
    instance `thermal_joint_ascent_hebbian`.
- Max-entropy note (`journal/theory/2026-03-08-kbulk-maxent-derivation-attempt.md`): "CLR = gradient ascent on
  ψ(K) − K²/r".
  - This is the same adiabatic single-bond statement in capital form.
  - The note's verdict: max-entropy "provides language, not derivation" of K_bulk. Nothing here changes that; no
    K_bulk value follows from this theorem.

**External (standard; not re-derived):**
- The identity is the nonequilibrium free-energy balance of stochastic thermodynamics with a time-dependent protocol
  (`dF/dt = Ẇ − T·σ`; Esposito & Van den Broeck 2011).
- Joint descent in a distribution and in parameters is the variational-EM / Boltzmann-learning structure
  (Neal & Hinton 1998; Ackley, Hinton & Sejnowski 1985).
- These citations are from the builder's knowledge and have not been verified against the papers.

**What is new, stated narrowly:**
- the joint, non-adiabatic, any-finite-graph statement;
- for the spine's own A_K with its R₀ mobility, and for the Hebbian-decay form;
- on the canon's own Markov kernel;
- Lean-checked, with `[propext, Classical.choice, Quot.sound]` only.

The adiabatic single-bond version was already in the corpus. The contribution is removing "adiabatic" and
"single bond", and putting it in the kernel.

**Numerical companion:** `check_thermal_joint.py` / `check_thermal_joint.log`.
- The setup is a 3-oscillator triangle on a 6-point grid (216 configurations), with full-support Boltzmann rates and
  6 (T, η, r) settings.
- 𝒞_T never decreased and the couplings stayed positive.
- The finite-difference rate matched `T·σ + Σ ηR₀(U′ − ⟨c⟩)²` to 3.2e-4 relative, which is the limit of the
  finite-difference step near small q.
- The Gibbs bound held at every step.

**Erratum (from the extensions sweep, `PRIOR_ART_EXTENSIONS.md` §1/§6).**
- Item 14 of §1 says no Fisher/mobility-metric machinery exists anywhere in the tree. That should read "no
  *Lean-formalized* machinery."
- An informal Fisher–Rao metric on K, `g_FR(K) = R₀′(K)`, exists in the parent repo's
  `coherence_landscape_manifold.md` (with a fixed-`c = 1`, single-equilibrium Proposition 2.1).
- The obstacle and the conclusion are unchanged.
