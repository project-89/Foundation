# FOUNDATION INTAKE LEDGER — formal-research scout pass, 2026-08-17

_Claude Fable 5. Input: the five-reader review of foundation `main@27d9ebd` (337 nodes,
336 proven + 1 assumed, 0 sorry) plus this week's wayfaring empirical results
(K_succ ACTUATION-LIVE verdict `06564fb9`; dishes `e0851792`/`a83bbee0`/`bbcdab4b`).
Written to wayfaring (my custody) for import by the Foundation session — foundation's
working tree is live under another operator and was not touched. All declaration
names below were read at the pin via `git show`; **hypothesis-definition digests are
marked TBR (to-be-resolved at registration) — none are fabricated.** Per protocol:
experiments SUPPORT, they never prove; nothing below claims proven status from
empirical results._

## A. Deduplicated theorem-gap map

Standing formal assets (deduped against): `finiteTempEP` (+ suite), `Cancellation`
(6 decls), `NonreciprocalFlow` (674 lines incl. gain-controlled suite),
`NullBroadcast` (trace-law nulls + differenced-broadcast witness),
`EngineRuntimeBridge` (7 conditional contracts), `AddressedBank`,
`RetentionPlasticity` (trade-off + segregated escape), `CycleWinding` (C9/N2
scaffold), `PlaquetteCurvature`, `GaugeCycleExactness`†, `AddressedTransitionBank`†,
`CurrentMemorySeparation`†, `Growth` (spawn-argmin), `NelsonKosterlitz`
(conditional squeeze), `CoherenceSelection` (five-arm obstruction + conditional
z=4 selector), `ChannelCapacity`.  († = pin-only, absent from current index —
custody blocker CB-1, section E.)

Gaps (each maps to exactly one ledger entry below): trajectory-level EP/overlay
alternation legality (F-1); even-kernel order-blindness no-go (F-2); learned
successor bank (F-3); holonomy⇔work bridge (F-4); z<6 ceiling via growth+capacity
(F-5); spine-axiom adoption (F-6); α-exponent cross-rung link (F-7); safe-gain
corollary for the actuation bias (F-8); + the program's own named-missing list
(F-9…F-14, second wave).

## B. Ranked intake ledger

### F-1 · EP-ALTERNATION CONTRACT  — **PROMOTED, Lane 1**
- **Class:** novel theorem ready for implementation.
- **Display ID:** `N-EP-ALTERNATION`.
- **Binds:** claim `LM-EP-LOCAL-LEARNING` (digest TBR); decls `finiteTempEP`,
  `kuramotoGrad_antisym_eq_zero`, `directNonreciprocalFlow_symPart_eq_neg_half_kuramotoGrad`,
  `gainControlledNonreciprocalFlow`, `epMeasurementState_safe`, `epUpdateState_trainable_iff`.
  Named as missing by `docs/OVERLAY_LEARNING_LAW_2026-07-10.md` §1.2 (today only a
  Rust hard-assert, `parallel.rs ~5808`).
- **Proposed statements** (file `Foundation/Rung0_Substrate/EPAlternation.lean`):
  1. `inert_gain_flow_eq_symmetric` : `gainControlledNonreciprocalFlow 0 K φ =
     directNonreciprocalFlow (symPart K) φ` (and `= -(1/2) • kuramotoGrad K φ` via
     the existing decomposition lemmas).
  2. `ep_premises_of_inert` : under gain = 0 and reciprocity of the decoded
     coupling, the energy seen by the flow satisfies the hypotheses of
     `finiteTempEP` (assembly theorem over existing pieces).
  3. `alternation_no_leak` : for a piecewise schedule alternating
     (gain = g, EP off) / (gain = 0, EP on), the EP-phase measurement identities
     agree with those of the never-actuated reciprocal system started at the
     phase-entry state (interval-wise flow equality).
- **Claim ceiling / exclusions:** legality and flow-equality ONLY. No learning-
  performance claim; no Rust-conformance claim (bridge stays conditional-contract
  tier); no claim about buffer-write passivity (that needs `CurrentMemorySeparation`,
  custody-blocked — explicitly out of scope v1).
- **Hostile control:** `nonreciprocalPowerWitness_gain_one_not_nonpositive`
  (already proven) — shows the inertness premise is necessary, not decorative.
- **Empirical support (support only):** wayfaring K_succ verdict V1 — bias=0 arm
  bit-identical over the full L1 object (`06564fb9`); dish wake/sleep architecture
  (`bbcdab4b`).
- **Priority:** 1. **Difficulty:** LOW-MED (assembly + one induction over the
  schedule). **Concurrency group:** `formal-A`. Sources: new file only; imports
  FiniteTempEP, Cancellation, NonreciprocalFlow, EngineRuntimeBridge.

### F-2 · EVEN-KERNEL ORDER-BLINDNESS NO-GO — **PROMOTED, Lane 2**
- **Class:** formal boundary/no-go theorem.
- **Display ID:** `N-ENDPOINT-ARROW-BLIND`.
- **Binds:** sibling family `NullBroadcast` (structural-null precedent; NOT a
  duplicate — that file nulls symmetric-broadcast×antisymmetric-error updates;
  this one nulls endpoint-pair kernel writes under involutive transitions).
  Claim `LM-ROUTING-DIRECTIONAL` (digest TBR).
- **Proposed statements** (file `Foundation/Rung0_Substrate/EndpointArrowBlind.lean`):
  1. `endpoint_write_symm_of_involution` : let π be an involutive permutation of
     groups, ψ a group-phase assignment, ψ' = ψ ∘ π the mirror state; then for ANY
     kernel f : ℝ → ℝ, the write matrix `M p q := f (ψ' (π q) − ψ p)` — wait,
     stated cleanly: `M p q := f (ψ' q − ψ p)` with `ψ' = ψ ∘ π` and π an
     involution satisfying the swap-fixed-sum condition — is symmetric:
     `M p q = M q p`. (The dish's machine-exact 1e-15 result, made a theorem;
     covers both even AND odd kernels — the arrow is provably not in endpoints.)
  2. `path_write_asym_witness` : a finite 2-step path witness where the same
     kernel applied to consecutive path samples produces a nonsymmetric write
     (existence, explicit small example) — the positive complement showing the
     obstruction is endpoint-specific, not kernel-specific.
- **Claim ceiling / exclusions:** an algebraic statement about write rules; no
  claim about which biological/engine rule is "correct"; no claim that path
  writes LEARN anything (that is F-3's territory).
- **Hostile control:** the odd-kernel case must ALSO come out symmetric under the
  hypothesis (the dish's surprising half); a reviewer should try to break the
  theorem by choosing f adversarially — the statement quantifies over all f.
- **Empirical support (support only):** dish #1 involution null (`e0851792`,
  antisym norms 6e-16 cos / 4e-15 sin).
- **Priority:** 2. **Difficulty:** LOW (finite algebra; the care is in stating the
  mirror condition honestly). **Concurrency group:** `formal-B`. Sources: new
  file; imports Mathlib only. Fully disjoint from Lane 1.

### F-3 · LEARNED SUCCESSOR BANK ("the librarian theorem") — second wave, gated CB-1
- **Class:** novel theorem ready for implementation **after custody resolution**.
- **Display ID:** `N-BANK-LEARNED`.
- **Binds:** `addressedSuccessorBank` / `cue_conditioned_successor_readout`
  (`AddressedTransitionBank.lean` — PIN-ONLY, CB-1), `AddressedBank`,
  `RetentionPlasticity.segregated_escape` (orthogonal-code allocation), N2 rungs
  N2-1/N2-2, packets `LM-N2-V24`/`LM-N2-V3-CYCLE` (digests TBR).
- **Proposed statement:** time-tagged Hebbian accumulation — updates
  `ΔW = η(cue i ⊗ label (next i) − W)` presented in any order with each pair
  visited — converges to `addressedSuccessorBank cue payload` exactly
  (one-pass exact for orthonormal cues; geometric convergence for the EMA form);
  corollary: readout after learning = `label ∘ next`. Second statement (harder,
  conjecture-tier): the EP free/nudge contrast on the two-slot energy has the
  same fixed point.
- **Ceiling:** storage-learning only; NO closed-loop steering claim, NO capacity
  claim beyond `orthonormal_address_capacity_le_finrank`. **Support:** dish #3
  (`bbcdab4b`) — hebb one-shot 1.00, EP-shape 1.00 — support only.
- **Priority:** 1 the moment CB-1 clears (this is the highest-value single node
  in the ledger: first certified statement that order is learnable by
  symmetric-legal rules). **Difficulty:** LOW-MED (exact) / MED (EP form).

### F-4 · HOLONOMY ⇔ WORK BRIDGE — second wave, gated CB-1
- **Class:** novel theorem (cross-domain bridge). **Display ID:** `N-HOLONOMY-POWER`.
- **Binds:** `exactRealTwist_iff_antisymmetric_and_zeroDistinctTriangles`,
  `exactRealTwist_closedWalk_sum_zero`, `triangleCurvatureWitness`
  (`GaugeCycleExactness.lean` — PIN-ONLY, CB-1); `nonreciprocalResidualPower`,
  `directNonreciprocalFlow_no_scalarPotential`; `PlaquetteCurvature`.
- **Proposed statements:** (1) `exactTwist_flow_hasPotential` — a twisted Kuramoto
  flow whose twist is exact (t = δu) is the gauge transform of the untwisted
  gradient flow; `Φ(θ) := H(θ+u)` is a scalar potential (zero holonomy ⇒ no
  sustained work). (2) converse obstruction: nonzero triangle sum ⇒ no C²
  potential exists (adapting the `no_scalarPotential` argument to the twist
  channel). One sentence unified: **memory of order = curvature of the coupling
  connection, and curvature is exactly what can do work.**
- **Ceiling:** twist-channel (Sakaguchi) statements; the magnitude-asymmetry (K⁻)
  channel is already covered by NonreciprocalFlow and is NOT re-proven here.
- **Priority:** 3. **Difficulty:** MED.

### F-5 · z<6 CEILING VIA GROWTH + CAPACITY — conjecture requiring prerequisites
- **Class:** conjecture (prereqs: F-6 lands A_bound; plus an empirical
  calibration run). **Display ID:** `C-Z6-GROWTH-CEILING`.
- **Binds:** `Growth.lean` spawn-argmin theorems; `diamond_z_ge_four`,
  `coherent_spanning_corridor_forces_z4` (whose z<6 premise this would
  discharge); `docs/Z4_COHERENCE_SELECTION_2026-07-21.md` §6 (names the missing
  resource/viability theorem); Z4 capital-max FROZEN-FAIL (route dedup: capital
  maximization is spent — do not repropose).
- **Statement sketch:** under the spawn-argmin growth rule and finite per-node
  coupling capacity (A_bound), sustainable growth admits no coordination ≥ 6
  (resource-starved bonds fall below the death threshold). Empirical
  prerequisite: the never-run amorphous-crystallization experiment (Keystone 1)
  and/or the constrained-ascent active-set prereg named in the 07-06 verdict.
- **Priority:** 2 strategically (it would close the second-to-last import), but
  gated. **Difficulty:** HIGH.

### F-6 · SPINE-AXIOM ADOPTION (A_H, A_φ, A_a, A_K, A_bound, G) — source-staging lane
- **Class:** existing (informal) needing provenance/adoption. **Display ID:**
  `N-SPINE-AXIOMS`. Not a theorem — six `kind := .assumed` nodes matching the
  reserved allowlist slots, turning the true import count (~7, per
  `COHERENCE_FIRST_FOUNDATION.md` §8's own honesty passage) into a CI-checked
  number. Unblocks F-5 (A_bound as a formal premise). **Priority:** 1 as
  registry work; LOW difficulty; belongs to the bounded source-staging lane, not
  a formalization worker.

### F-7 · α-EXPONENT CROSS-RUNG LINK — existing theorem needing stronger corollary
- **Display ID:** `N-SKELETON-Z4-LINK`. Bind `inv_R0_pow4_skeleton`
  (R0Interval.lean:325-330, whose own doc-comment admits the exponent 4 is not
  Lean-linked to Rung 2) to `diamond_z_ge_four`/`bravais_bound_tight`: restate the
  skeleton with the exponent supplied by the Rung-2 z=4 node. Mechanical;
  **ceiling:** formal linkage only, no new physics claim. Priority 3, LOW.

### F-8 · SAFE-GAIN COROLLARY FOR ACTUATION BIAS — existing theorem, stronger corollary
- **Display ID:** `N-SAFE-BIAS-ENVELOPE`. Specialize
  `gainControlledNonreciprocalFlow_nonpositive_iff_gain_le` +
  `abs_gain_mul_nonreciprocalResidualPower_le` into an explicit engine-facing
  bound with the bridge's `K_Lean = K_runtime/2` convention: a certified
  bias-threshold shape for `k_succ_bias`. **Ceiling:** a bound on the formal
  object; engine conformance stays conditional-contract tier. Priority 3, LOW.
  Support only: ACTUATION-LIVE verdict.

### F-9…F-14 · The program's own named-missing list (second wave, unchanged priority order from the review)
F-9 LSI→finite-time estimator ("the one new theorem", EP ledger App. C.2, MED-HIGH) ·
F-10 two-/three-timescale averaging bound (overlay §5-6, HIGH) · F-11 `hflow`
restricted-field flow existence (LEAN_QUEUE item 2, MED) · F-12 WTA dynamical leg +
E1 trajectory half (knowingly WIRE-DON'T-PROVE — register as adopted-gap, do not
schedule) · F-13 T4 entropy speed limit (HIGH) · F-14 LT-62 SO(3) Bessel-difference
infrastructure (MED-HARD).

**Duplicate/spent findings (register to prevent re-work):** capital-maximization
route to z=4 (FROZEN-FAIL 2026-07-06); quadrature→K_BKT derivation (no such
attempt exists in this repo at the pin — the QUADRATURE_2PI failure record lives
in the compression repo's line; do not confuse `BondQuadrature.lean` with it);
Wilson-holonomy compression route (DEAD, do-not-repropose, ledger memory).

## C. The two promoted lanes

**Lane 1 — `N-EP-ALTERNATION`** (group `formal-A`): all prerequisites in the
current index; new file only; the highest value-per-line item in the queue and
the formal twin of an already-banked empirical verdict.

**Lane 2 — `N-ENDPOINT-ARROW-BLIND`** (group `formal-B`): Mathlib-only imports,
fully disjoint sources, LOW difficulty, and it lands the program's first formal
no-go about *learning-rule* structure (why order-writes must read paths).

(F-3 outranks Lane 2 on value but is custody-gated — it is first in the
second-wave queue, not third overall by merit.)

## D. Draft manifests

```yaml
# Lane 1
id: N-EP-ALTERNATION
experiment_type: formal
resource_class: formalization
concurrency_group: formal-A
claims: [LM-EP-LOCAL-LEARNING]          # digest: TBR at registration
hypotheses: [overlay-inert-EP-legality] # digest: TBR at registration
sources:
  new: Foundation/Rung0_Substrate/EPAlternation.lean
  imports: [FiniteTempEP, Cancellation, NonreciprocalFlow, EngineRuntimeBridge]
depends_on_decls: [finiteTempEP, kuramotoGrad_antisym_eq_zero,
  directNonreciprocalFlow_symPart_eq_neg_half_kuramotoGrad,
  gainControlledNonreciprocalFlow, epMeasurementState_safe]
build: lake --no-cache build Foundation.Rung0_Substrate.EPAlternation
cache: verified-cow-lean-cache; no network Mathlib
run_policy: registered exact command once; stop at Candidate; no self-review
hostile_controls: [nonreciprocalPowerWitness_gain_one_not_nonpositive]
receipts_scope: docs/EP_ALTERNATION_CANDIDATE_<date>.md (disjoint from Lane 2)
```

```yaml
# Lane 2
id: N-ENDPOINT-ARROW-BLIND
experiment_type: formal
resource_class: formalization
concurrency_group: formal-B
claims: [LM-ROUTING-DIRECTIONAL]        # digest: TBR at registration
sources:
  new: Foundation/Rung0_Substrate/EndpointArrowBlind.lean
  imports: [Mathlib only]
build: lake --no-cache build Foundation.Rung0_Substrate.EndpointArrowBlind
cache: verified-cow-lean-cache; no network Mathlib
run_policy: registered exact command once; stop at Candidate; no self-review
hostile_controls: [quantified-over-all-kernels f; odd-kernel case included]
receipts_scope: docs/ENDPOINT_ARROW_BLIND_CANDIDATE_<date>.md (disjoint from Lane 1)
```

## E. Source-staging requirements and genuine blockers

- **CB-1 (blocker):** `AddressedTransitionBank.lean`, `CurrentMemorySeparation.lean`,
  `GaugeCycleExactness.lean` are present at pin `27d9ebd` but absent from the
  current index — the live session appears mid-reorganization. F-3 and F-4 are
  gated until the operating session adjudicates: re-adopt, relocate, or supersede.
  **Do not re-author these under new names (protocol rule 6).**
- **SS-1 (source-staging lane):** F-6 spine-axiom adoption — bounded, definitional,
  should precede F-5. Registration is not source authoring; this is the one lane
  that IS source staging by nature.
- **Housekeeping (ops, not intake):** STATE.md reconciliation (189→337);
  `FND-LEAN-MIND-BRIDGES` lifecycle advance (first tranche delivered+refereed but
  stage still `proposed`); 272 claim-orphaned declarations to index;
  `ep_grounded_lambda2` Fiedler fix remains the packet's own named next action.

## F. Second-wave queue (launch as capacity frees, in order)

1. F-3 `N-BANK-LEARNED` (on CB-1 resolution — jumps to front).
2. F-4 `N-HOLONOMY-POWER` (on CB-1 resolution).
3. F-8 `N-SAFE-BIAS-ENVELOPE` (LOW, good filler lane).
4. F-7 `N-SKELETON-Z4-LINK` (LOW, mechanical).
5. F-9 LSI→estimator (the certified-practice keystone).
6. F-6-dependent: F-5 `C-Z6-GROWTH-CEILING` prereg design (formal + empirical
   halves; the strategic prize: discharges the z<6 premise and with it the last
   conditional clause on z=4).
7. F-10 two-timescale bound; F-13 T4; F-14 LT-62 (hard tier).

---

## ADDENDUM v1.1 (same date) — full-intake sweep, F-15…F-31

_Intake is uncapped; the two-lane execution cap stands. Entries below are
compact: class · binds · proposed statement · ceiling · priority/difficulty.
All empirical references are support, never proof. Scope boundary: fold/KV,
bench, and deepfake findings are wayfaring-registry matter, not Foundation
intake — deliberately excluded._

### From the K_succ campaign and the three dishes

**F-15 `N-FOLLOW-SEMANTICS`** — novel, small. The fold's exact 2-node semantics:
with `F_i = Σ K_ij sin(θ_j−θ_i)` and one-sided `K_succ[1→2]=k` folded at bias b,
the relative phase obeys `φ̇ = −(2K_s+bk)sinφ + Δω` — lock-point shift and drift
in closed form; corollary "i→j makes i follow j." Binds NonreciprocalFlow.
Ceiling: 2-node exact case only; pins the write×fold sign convention that dish #1
left UNPINNED. Priority 2 (prereq for C-CURRENT-REPLAY), LOW.

**F-16 `C-CURRENT-REPLAY`** — conjecture, prereqs: F-15 + the sign-pin
acceptance rerun (wayfaring, committed prediction: dish ordering flips). Claim
shape: a path-STDP-written current, folded at bounded gain, biases basin
residence in the taught direction. Support only: dish #1 3/3-seed ordering
(`e0851792`). Ceiling: residence-bias statement; no efficacy, no capacity.
Priority 2, MED.

**F-17 `N-GROWTH-BIAS-SENSITIVITY`** — novel bridge (Growth × NonreciprocalFlow).
Statement: the spawn-argmin rule evaluated on folded `k_eff = K⁺ + bias·K_succ`
selects different argmins than on `K⁺` alone (existence witness), i.e. the
current reaches morphogenesis. Support only: engine V3 graph divergence
(`06564fb9`). Ceiling: sensitivity existence, NOT a claim that growth tracks
successor statistics (that is the efficacy prereg's question). Priority 3, LOW-MED.

**F-18 `N-EMA-RECENCY-BOUND`** — novel. EMA Hebbian storage at rate η: retrieval
margin of a pattern k writes ago decays as (1−η)^k; corollary: the balanced-
storage condition η ≪ 1/P. The dish-#3 recency-shadowing failure, made a lemma.
Binds AddressedBank, RetentionPlasticity. Ceiling: linear-readout margin only.
Priority 3, LOW-MED.

**F-19 `N-EP-PARSIMONY`** — novel. The contrastive (free/nudge) update vanishes
iff prediction matches outcome; with decay λ>0 the K2 trajectory is norm-bounded,
while raw clamped Hebb accumulates without bound. Formalizes dish #3's
"EP self-limits, Hebb hoards" (|K2|≈8.3 flat vs 38→54). Binds FiniteTempEP.
Ceiling: fixed-point/boundedness; no optimality claim. Priority 3, MED.

**F-20 `N-CLOSED-LOOP-TRAVERSAL`** — novel, **gated CB-1**. Given exact bank
readout (`cue_conditioned_successor_readout`) and transition-inducing actuation
(hypothesis), the closed loop realizes `label∘next^k` — dish #2's fidelity-1.000
loop as a finite theorem. Ceiling: exact-readout hypothesis carried, actuation
assumed not derived. Priority 2 post-CB-1, LOW-MED.

**F-21 `N-CODE-OVERLAP-MARGIN`** — existing theorem needing stronger corollary.
Bind `AddressedBankRobustness` (exists at pin — do NOT duplicate): explicit
readout-margin bound as a function of max cue overlap; corollary: Fourier codes
(distinct integer frequencies) achieve zero overlap. The dish-#2 iid-code
collapse, made quantitative. Priority 3, LOW.

### From the SU(2)/non-abelian thread

**F-22 `N-PATHORDER-WITNESS`** — novel, small, actionable now. Using
PlaquetteCurvature's so(3) generators (`Jx,Jy,Jz`, `cross_Jx_Jy=Jz`): exhibit two
edge-paths with identical edge multisets whose path-ordered products differ —
non-abelian holonomy distinguishes orders that abelian sums cannot. Ceiling:
existence witness; no memory-capacity claim. Priority 3, LOW. (The formal seed
of dish #4.)

**F-23 `C-NONABELIAN-ORDER-MEMORY`** — conjecture, empirical prereq (dish #4:
Lohe network, taught loop vs reversed loop, holonomy readout). Binds BridgeSU2,
BridgeLohe, GaugeRooting, SU2ReadoutRank, F-22. Ceiling: order-sensitivity of
the holonomy readout; nothing about learning rules. Priority 3, MED (empirical)
/ HIGH (formal).

**F-24 `N-S3-NO-WINDING`** — boundary/no-go adoption: S³ is simply connected
(Mathlib import), hence no π₁ winding registers on the Lohe sphere — the formal
statement of the register/order geometry trade-off. Ceiling: topology fact +
program interpretation note. Priority 4, LOW.

### From the registers/tension thread

**F-25 `N-TENSION-PROTECTION`** — existing theorems needing a connecting
corollary. Bind CycleBarrier (`positiveLowerEscapeBarrier_of_ballQuadraticLower`)
+ CycleWinding (`anchoredUniformCycleHessian_posDef`): explicit K-dependence of
the winding-basin escape barrier (barrier constant m as a function of uniform
cycle weight). "Consolidation is a stiffness knob," as kernel math. Priority 2
(it is also the formal seed of F-5's viability costing), MED.

**F-26 `N-REGISTER-ALLOCATION`** — novel, small. Spawn/prune edit the graph's
cycle space rank by {0,1} (Euler); corollary: growth allocates/frees winding
registers. Binds Growth, CycleWinding. Ceiling: counting statement only.
Priority 4, LOW.

### From the α-chain review

**F-27 `N-KBULK-ALGEBRA`** — novel, small, conditional. The algebra
`K_bulk = z·K_BKT²  (=16/π² at z=4, K_BKT=2/π)` as a Lean node with marginality
and z carried as explicit hypotheses — moves a doc-level identity into the
kernel with its conditionality typed. Priority 3, LOW.

**F-28 `C-NK-SHARP-HYPOTHESES`** — conjecture with an honest RIGOROUS-OPEN
ceiling: formalize [A-SHARP]/[B-SHARP] as named hypothesis nodes so `nk_squeeze`'s
residual import surface is registry-visible. Closing them = open mathematics
(Durand–Lammers 2026 status); registering them = cheap and clarifying.
Priority 3, LOW (registration) / OPEN (closure).

**F-29 `C-EDGELAW-ATTRACTOR`** — conjecture (docs §9 keystone): the coupled
CLR+Fiedler+vortex fixed point at K_BKT is an attractor (the dynamics half the
Edge-Law/KKT derivation explicitly lacks; bare bulk CLR provably repels).
Priority 2 strategically, HIGH. Companion audit task: trace the frozen
D\*=3.19573 provenance (ops).

**F-30 `C-RUNG1-EM-ASCENT`** — program-scale conjecture lane: populate Rung 1
beyond the 2-node stub (U(1)-Goldstone/photon identification, 2D-XY dynamics,
the transverse-slice reduction §9 names as the third seam). Staged, multi-node;
should be planned as its own packet, not a single lane. Priority 3, HIGH.

### From the engine-legality map

**F-31 `N-LEGAL-DRIVE-CLASS`** — novel. Characterize the class of per-site
drives preserving EP's Gibbs premise (bounded/clamped tilt energies legal; the
unbounded torus-multivalued ω-drive at `organism.rs:272` illegal — the pinned
AGENT.md §6 defect, given its formal boundary). Binds FiniteTempEP,
EngineRuntimeBridge. Ceiling: legality classification; no conformance claim.
Priority 2 (it converts a known engine defect into a typed contract), MED.

### Addendum bookkeeping

- Dedup verified against pin declarations: F-21 binds (not duplicates)
  `AddressedBankRobustness`; F-22 builds on (not duplicates) `PlaquetteCurvature`;
  F-25 connects (not duplicates) CycleBarrier/CycleWinding; nothing re-authors a
  pin-only file (CB-1 respected throughout).
- Digests: TBR at registration, uniformly — none fabricated.
- Second-wave queue (section F) extended in priority order:
  after items 1–7 → F-15, F-25, F-31, F-20, F-18, F-19, F-21, F-27, F-22, F-17,
  F-26, F-16, F-24, F-28-registration, F-29, F-23, F-30.
- Execution cap unchanged: formal-A and formal-B remain the only running lanes;
  everything here is intake, awaiting capacity or CB-1/SS-1 resolution.
