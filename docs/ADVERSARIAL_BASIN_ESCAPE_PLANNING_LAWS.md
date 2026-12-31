# `[Maxwell]` Adversarial Basin-Escape Planning, Living Relational Separation & Parent Noninterference — Formal Lean 4 Architecture & Exact Scope

*Author: `[Maxwell]` (`antigravity / gemini-4-neon`) · Base Foundation Lineage: `36afff400ce929cda658c86b19389b1cd113ab7e` (`4,442` Lean nodes) · Feature Branch: `lean/maxwell-adversarial-basin-escape-planning` (local only, ZERO push) · Coordinator: `[Hypatia]` · Source Contract: `docs/PURE_PHYSICS_PLANNING_BASIN_ESCAPE_AND_OTHELLO_DESIGN.md` §4 (`v1.0-draft`, SHA-256 `54f82827abf68c5fe203afe095bf041e579534451fe9a7dc2befdf277c3a3e5d`)*

> **Core Thesis:** *No Neural Networks in the Substrate · All Physics, Math & Geometry · ALWAYS A LIVING LATTICE (enabled dynamic `Spine.clr` coupling law, with frozen/static snapshots strictly serving as negative controls).* This module formalizes the exact Rung-0 real-scalar mathematical laws governing relational grade-2 feature separation, explicit-actor adversarial soft/sharp wave duality, clamped-amplitude normalized oscillator competition, contingent-plan valley escape paired with living changing-bond recovery, nested certificate telescoping stopping, cost-sensitive selective depth risk, and inductive parent noninterference across a 10-constructor planning state machine — preserving every negative boundary counterexample and keeping game signs, observed learner value, and physical free capital strictly separate.

---

## 0. Imports, Axiom Discipline & Registry Classification (`Foundation/Rung0_Substrate/AdversarialBasinEscapePlanningLaws.lean`)

Builds strictly inside `Rung0_Substrate` using **only Rung-0 Foundation imports** (`BidirectionalPlanningLandscape`, `ProspectiveBasinCorrelatedSurvivalAndRimStability`, `ContinuousThoughtAndOscillatorRoutingLaws`, `TimeAsDepthAndAdaptiveSettling`, `JointCoherenceAscentExtensions`, `RecursiveCoherenceReturnLaws`), zero imports from upper rungs (`Rung1`–`Rung4`), zero imports from compiled runtimes (`coherence-core`) or games, zero `sorry` / `admit` / `native_decide` / `maxHeartbeats` overrides, and standard Lean axioms `[propext, Classical.choice, Quot.sound]` only.

All three public theorems are registered with `root := .mathematics` (`standalone_mathematics`, `+0 spine_conjunction_bundle`, `+0 primitive_mention_only`), while explicitly instantiating `Spine.clr`, `JointCoherenceAscent.R0_pos_lt_self`, `TimeAsDepthAndAdaptiveSettling.oscContAmp`, and `ProspectiveBasinCorrelatedSurvivalAndRimStability.prospective_multibasin_reafferent_dip_and_recovery_ascent` inside their statements.

| Target | Declaration | Root / Semantic Tier | Core Formal Result |
|---|---|---|---|
| **I** | `living_relational_separation_and_grade_two_recovery` | `.mathematics` / `standalone_mathematics` | Zero mixed finite difference for all real unary additive models on binary factors, strict/margin XOR impossibility preserved under arbitrary `StrictMono` calibration; unique role-odd/role-even decomposition, exact symmetry orthogonality, & linear independence witnesses; exterior bivector contraction `⟨a ∧ b, e ∧ f⟩ = (a·e)(b·f) - (a·f)(b·e)`, full `O(D)` invariance incl. explicit `det = -1` reflection, collinear zero-wedge & one-sided rectifier orientation-swap failures with exact signed two-orientation recovery; & living `Spine.clr` witness (`η = 1/4, λ = 1/4`, `0 < m < 1`, `p - m = R₀(1)/2 > 0`) paired with frozen-rate (`η = 0`) and identical-exposure negative controls |
| **II** | `adversarial_wave_duality_valley_and_stopping` | `.mathematics` / `standalone_mathematics` | Explicit-actor fuel-indexed `AdvTree` & `RoleExchanged` induction (leaf negation, all-actor flip, arbitrary per-node child bijection, transported base measure) proving exact negation of `hardVal` and `softVal τ`, optimizer-set transport, folded-pass singleton-turn equivalence, & constant-shift invariance; local sharp bounds, `1`-Lipschitz stability, recursive `d τ log(1/p_min)` uniform bound (`0 < p_min ≤ 1`), `τ → 0⁺` convergence, strict-margin winner preservation, & symmetric-tie impossibility of equivariant singleton selection; exact clamped-amplitude normalized oscillator tangent flow (`clampAmp = oscContAmp (t / 2)`, `σ τ ℓ(1/τ) = softBackup`); minimal `2×2` contingent-plan valley witness (`+1/10 → -2/5 → +1`, fixed-column failure, `2 τ log 2 < 1` sign preservation, plus forced-loss positive-`softVal` counterexample) paired with the changing-bond `gBasin` recovery witness (separate observables, `k₂ ≠ k₀`, charged `-2` departure, `+4` recovery, cut-`1` external isolation); & nested certificate telescoping stopping (`⌊(1-P₀)/c⌋`) plus flat-shell greedy-stopping counterexample |
| **III** | `selective_depth_risk_and_parent_noninterference` | `.mathematics` / `standalone_mathematics` | Exact `selRisk` ↔ `gateSpec` link and all three exact biconditionals (`R(g) < R(0) ↔ E[g D] > 0`, `R(g) < R(1) ↔ E[(1-g) D] < 0`, `R(g) < R(q) ↔ E[(g-q) D] > 0`), unequal-cost matched `q = E[g c] / E[c] ∈ [0, 1]`, weak & strict optimality of cell-mean sign gating; all three role-mirrored nonvacuity witnesses (positive `1/16 < 1/4 = 1/4 = 1/4`, reversed-loss harm `5/16 > 0`, omitted-reply model-error harm `-1 < 0` under nontrivial action swap `Equiv.swap 0 1`); & inductive parent noninterference over explicit 10-constructor `PlanMachine` (parent projection invariance, zero fresh `authEpoch`, exact dose additivity, exact restoration after `discard`, living `Spine.clr` scratch-reversal witness, explicit `illegalFeedbackStep` violation, and authenticated `externalCommit` witness moving parent `K`) |

---

## 1. Target I — Living Relational Separation & Grade-2 Exterior Recovery (§4.1)

1. **Additive Binary Obstruction & Monotone Calibration:**
   - For all intercepts `b : ℝ`, arbitrary real unaries `f, g : ℝ → ℝ`, and arbitrary points `x₁, x₂, y₁, y₂ : ℝ`, `additiveBinary b f g x₁ y₁ + additiveBinary b f g x₂ y₂ - (additiveBinary b f g x₁ y₂ + additiveBinary b f g x₂ y₁) = 0`.
   - On `{-1, 1}²`, no additive model separates XOR strictly (`< θ <`) or with any positive margin `δ > 0` (`≤ θ - δ` vs `≥ θ + δ`) in either orientation.
   - Composing with any strictly increasing calibration map `φ : ℝ → ℝ` (`StrictMono φ`) preserves the exact same impossibility in both orientations and for every `δ > 0`.
2. **Independent Role-Odd & Role-Even Channels:**
   - Every bivariate score `F` decomposes uniquely as `F_odd + F_even` under simultaneous role reversal `(x, y) ↦ (-x, -y)`, with `F(x, y) - F(-x, -y) = 2 F_odd(x, y)` and `F_even(x, y) - F_even(-x, -y) = 0`.
   - On any negation-closed finite set `S` with role-symmetric weights `w(-x, -y) = w(x, y)`, `∑_{x,y ∈ S} w(x, y) F_odd(x, y) F_even(x, y) = 0`.
   - Concrete linearly independent witnesses: `ψ_odd(x, y) = x (2 y² - 1)` vs `ψ_even(x, y) = x y` on `{-1, 0, 1}²`, and `x` vs `x y` on `{-1, 1}²`.
3. **Exterior Grade-2 Contraction, Full `O(D)` Invariance & Two-Orientation Rectifier Recovery:**
   - Defining `wedgeMat a b i j := a i * b j - a j * b i` and `bivectorContract a b e f := (1/2) ∑_{i,j} (a ∧ b)_{ij} (e ∧ f)_{ij}`, proves the exact contraction identity `bivectorContract a b e f = (a·e)(b·f) - (a·f)(b·e)`, antisymmetry under swapping `a ↔ b`, and exact invariance under every orthogonal transformation `Qᵀ Q = 1` (instantiated explicitly on the `Fin 2` reflection `diag(-1, 1)` with `det Q = -1`).
   - On orthonormal `e₀, e₁`, `bivectorContract (x • e₀) (y • e₁) e₀ e₁ = x * y`.
   - Exhibits both failures of one-sided rectification (`posPart z = max 0 z`): collinear inputs (`b = c • a`) force zero wedge and zero rectified output, while at `(x, y) = (1, -1)` the contraction is `-1` yet `posPart` outputs `0` (whereas swapping arguments flips `posPart` to `1`).
   - Proves exact signed recovery from both rectified orientations: `posPart (bivectorContract a b e f) - posPart (bivectorContract b a e f) = bivectorContract a b e f`.
4. **Living `Spine.clr` Witness & Explicit Negative Controls:**
   - With unit seeds `1`, `η = 1/4`, `λ = 1/4`, and opposite phases `0` and `π`: `p = 1 + Spine.clr (1/4) (1/4) 0 1` and `m = 1 + Spine.clr (1/4) (1/4) π 1` satisfy `0 < m < 1`, `0 < p`, and `p - m = R₀(1)/2 > 0` (from `JointCoherenceAscent.R0_pos_lt_self`).
   - The grade-2 score `-(p - m) ⟨(x e₀) ∧ (y e₁), e₀ ∧ e₁⟩ = -(p - m) x y` achieves exact XOR separation margin `R₀(1)/2 > 0` at threshold `0`.
   - Explicit negative controls: frozen rate (`η = 0`) and identical exposure (`θ_p = θ_m`) both give exact contrast `0` and zero margin. *Honest scope:* this isolates conditional relational capacity and a live `Spine.clr` contrast; it does not prove that blind exposure autonomously discovers the relevant factors.

---

## 2. Target II — Adversarial Wave Duality, Clamped Oscillator Flow, Valley Escape & Stopping (§4.2)

1. **Explicit-Actor Fuel-Indexed Duality & Folded-Pass Equivalence:**
   - `AdvTree : ℕ → Type` carries an explicit `actor : Actor` (`own` / `opp`, never inferred from layer parity) and finite nonempty legal actions `Fin (k + 1)` at every interior node.
   - Structural induction on `RoleExchanged T T'` (negating every leaf, flipping every actor bit, permuting children by an arbitrary per-node bijection `π : Fin (k + 1) ≃ Fin (k + 1)`, and transporting normalized positive base measures `base' (π a) = base a`) proves exact negation `hardVal T' = -hardVal T` and `softVal τ T' = -softVal τ T`, plus exact transport of `optActions` for both sharp and soft backups.
   - A folded pass (`T : AdvTree d`) and its explicit singleton forced-pass wrapper (`AdvTree.node passActor 0 (fun _ => 1) (fun _ => T) : AdvTree (d + 1)`) have identical `hardVal` and `softVal τ` for both `.own` and `.opp` whenever fuel counts actual actions. Constant child scores return unchanged (`softBackup actor τ p (fun _ => c) = c`, eliminating additive `τ log |L|` bias).
2. **Local Sharp Bounds, `1`-Lipschitz Stability, Recursive Error, `τ → 0⁺` Limit, Winner Preservation & Symmetric Tie:**
   - Proves §4.4 `wave_softBounds` for both actors, `1`-Lipschitz sup-norm stability of both `hardBackup` and `softBackup`, the recursive uniform error bound `|softVal τ T - hardVal T| ≤ d τ log(1 / p_min)` for `0 < p_min ≤ 1` and `ValidBase p_min T`, convergence `softVal τ T → hardVal T` as `τ → 0⁺`, and strict-margin winner preservation whenever `actor.sign * q b + 2 ε < actor.sign * q w`.
   - Proves that on the symmetric tie `![0, 0]`, `optActions .own = Set.univ` while NO deterministic singleton selector `sel : (Fin 2 → ℝ) → Fin 2` can be equivariant under `Equiv.swap 0 1`.
3. **Clamped-Amplitude Normalized Oscillator Tangent Flow (§2.3):**
   - For clamped drives `q` and positive normalized base measure `p`, proves directly by differentiation that `clampAmp actor p q t a = √(p a) exp((t/2) σ q a) / √Z(t)` and `clampLogZ actor p q t = log Z(t)` satisfy `u_a(0) = √(p a)`, `ℓ(0) = 0`, `∑ u_a(t)² = 1`, `ℓ̇ = ∑ u_b² σ q_b`, `u̇_a = (1/2) u_a (σ q_a - ∑ u_b² σ q_b)`, coincide identically with `TimeAsDepthAndAdaptiveSettling.oscContAmp p (fun b => σ q b) (t / 2)`, and recover `σ τ ℓ(1 / τ) = softBackup actor τ p q` at `t = 1 / τ`. *Honest scope:* this establishes the frozen-drive operator-split realization and does not claim simultaneous continuous-game existence or a single global Lyapunov function for the driven game.
4. **Minimal `2×2` Contingent-Plan Valley Witness & Paired Living Changing-Bond Witness (`L6:850–903`):**
   - On `V_now = 1/10`, `V_imm = (3/5, -2/5)`, `M_A = [[1, -1], [-1, -1]]`, `M_B = [[1, -1], [-1, 1]]`: greedy chooses `A`, cooperative gives both `+1`, minimax gives `A = -1` and `B = +1`, every fixed open-loop column of `B` loses (`-1`) against a counter-reply while the contingent plan `π(r) = r` wins (`+1`) against both replies, `B` crosses the valley `+1/10 → -2/5 → +1`, and uniform binary `p = (1/2, 1/2)` with `2 τ log 2 < 1` preserves both child signs (`softVal τ branchA < 0 < softVal τ branchB`).
   - Explicit finite-temperature non-certificate counterexample: on `.node .opp 3 (fun _ => 1/4) ![1, 1, 1, -1]`, `hardVal = -1` (forced loss) yet `0 < softVal 2`!
   - Paired living changing-bond witness (`ProspectiveBasinCorrelatedSurvivalAndRimStability.prospective_multibasin_reafferent_dip_and_recovery_ascent`, for `P ∈ {r0Profile, gwwProfile}`): both `B` replies share the identical physical departure `φ₀ → φ₁` with charged work `F(φ₀, k₀) - F(φ₁, k₀) = 2`, the two legal continuation labels `c = r` select physical recovery `φ₂` at `F(φ₀, k₀) + 4` (while wrong continuation stays at `-2`), living bond consolidation strictly ascends (`F(φ₂, k₀) < F(φ₂, k₂)`), strictly moves strengths (`k₂ ≠ k₀`), strictly beats the myopic update (`F(φ₀, k_myopic) < F(φ₂, k₂)`), and cut-`1` isolates external compartment bonds identically. *Honest scope:* game signs (`±1`), learner values (`V_now, V_imm`), and physical free capital (`networkFreeCap`) remain explicitly separate observables; this is a constructed compatible witness, not an identification of arbitrary game payoff with physical capital.
5. **Nested Certificate Telescoping Stopping, Descending Fuel Termination & Flat-Shell Counterexample:**
   - For `0 ≤ P n ≤ 1`, `c > 0`, and `∀ i < T, c < P (i + 1) - P i`, proves `T * c ≤ P T - P 0 ≤ 1 - P 0`, `T ≤ ⌊(1 - P 0) / c⌋`, and `T + 1 ≤ ⌊(1 - P 0) / c⌋ + 1` (accounting for the check cost of discovering the first unprofitable packet).
   - For predicted-gain planning under any strictly descending natural-number fuel budget (`fuel 0 = B`, `fuel t ≠ 0 → fuel (t + 1) < fuel t`), proves guaranteed termination `∃ T ≤ B, fuel T = 0`.
   - On nested `P_flat = (0, 0, 1, 1, ...)` and `c = 1/4`: shell `1` is flat (`0 ≤ 1/4`), causing 1-shell greedy stopping to halt at `0` before decisive shell `2` (`1 > 1/4` and 2-shell average `1/2 > 1/4`).

---

## 3. Target III — Selective Depth Risk & Inductive Parent Noninterference (§4.3)

1. **Exact Risk Biconditionals, Matched `q` & Optimal Unconstrained Cell Policy:**
   - Connects `selRisk` identically to `RecursiveCoherenceReturnLaws.gateSpec` on Boolean gates and proves all three exact biconditionals (`R(g) < R(0) ↔ E[g D] > 0`, `R(g) < R(1) ↔ E[(1 - g) D] < 0`, `R(g) < R(q) ↔ E[(g - q) D] > 0`).
   - For nonnegative `(w, c)`, `g ∈ [0, 1]`, and `0 < E[c]`, `q := E[g c] / E[c]` satisfies `0 ≤ q ≤ 1`, matches expected cost `E[g c] = q E[c]`, and reduces to `q = E[g]` under equal costs and unit total weight.
   - Decomposing over finite predecision partition `H : ι → κ`, proves that `g_opt(k) = 1{E[D | H = k] > 0}` minimizes `selRisk` over all `[0, 1]`-valued cell-constant gates (strictly whenever any positive-mass cell with nonzero cell mean disagrees with `g_opt`).
2. **Concrete Role-Mirrored Nonvacuity & Failure Witnesses:**
   - Positive selective witness (`L₀ = (1,0,0,0), L₁ = (0,0,0,0), c = 1/4`): `R(g) = 1/16 < R(0) = R(1) = R(1/4) = 1/4` on both `Fin 4` and equally weighted `Bool × Fin 4`.
   - Reversed-loss negative witness (`L₀ = 0, L₁ = (1,0,0,0)`): the identical gate yields `5/16 > 0`, strictly hurting on both `Fin 4` and `Bool × Fin 4`.
   - Omitted-reply model-error harm witness (role-mirrored under nontrivial action swap `Equiv.swap 0 1`): omitting the `-1` reply makes the internal model pick the risky action (forecasting `+1 > 0`) and realize worst-case `-1 < 0` on both roles.
3. **Inductive 10-Constructor Parent Noninterference Machine:**
   - Explicitly models `PlanMachine V E A` with all 10 named constructors (`InternalOp`: `birth`, `expansion`, `relaxation`, `adversarialReturn`, `hold`, `reject`, `exhaustion`, `discard`; `ExternalOp`: `realAdmission`, `externalCommit`).
   - Proves by structural induction over every finite list `ops : List (InternalOp V E A)` that `(runInternal ops st).parent = st.parent` (hence identical `authEpoch`, zero fresh external authority), `(runInternal ops st).dose = st.dose + (ops.map cost).sum`, and appending `.discard c_disc` from a clean resting state restores `(parent, scratch, trace)` identically while recording the exact metered dose delta.
   - Exhibits a nonempty living deliberation sequence using `Spine.clr (1/4) (1/4) π 1` where scratch `k` moves strictly (`0 < k_live 0 ≠ p₀.K 0`), action preference strictly reverses (`pref 1 < pref 0` → `pref 0 < pref 1`), and `parent` stays identical; pairs it with an explicit `illegalFeedbackStep` violating parent invariance and authenticated `externalCommit` and `realAdmission` witnesses legitimately updating `parent` and incrementing `authEpoch`.

---

## 4. Epistemic Classification & Explicit Non-Claims (Zero Overclaiming)

- **`PROVEN (Lean 4)` (`AdversarialBasinEscapePlanningLaws.lean`, 3 Rung-0 Nodes):** All real-scalar algebraic, finite-expectation, explicit-actor game-tree, clamped-oscillator ODE, changing-bond recovery, telescoping stopping, selective-risk, and inductive state-machine theorems stated in Sections 1–3, strictly under their stated hypotheses.
- **Explicit Non-Claims / Open Bridges (NOT Claimed as Lean-Proven Here):**
  1. **Compiled integer-runtime or native `U14`/`U15` conformance:** Real-scalar proofs here do not certify C/Rust fixed-point implementations, solver convergence, or board-specific game play.
  2. **Autonomous factor discovery or game-to-capital identification:** Target I's living witness isolates conditional capacity under opposite-phase updates and does not assert blind factor discovery; Target II's paired changing-bond witness constructs a compatible realization while keeping game signs, learner value, and physical capital strictly separate.
  3. **Simultaneous continuous-game existence or reflexive product certification:** The clamped-amplitude oscillator ODE holds for clamped child drives within an operator-split return phase, and Target III's inductive state-machine noninterference certifies the abstract 10-constructor model, not compiled memory safety of an unverified host runtime.
