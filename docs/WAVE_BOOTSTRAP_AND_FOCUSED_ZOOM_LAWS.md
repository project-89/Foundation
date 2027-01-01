# Wave Bootstrap and Focused Zoom Laws (Phase 9A Specification)

**Lean 4 Module:** `Foundation/Rung0_Substrate/WaveBootstrapAndFocusedZoomLaws.lean`  
**Parent Design Blueprint:** mother-repo `docs/STAGE57_WAVE_BOOTSTRAP_AND_FOCUSED_ZOOM_DESIGN.md` (§2.1–§2.4, §3.1–§3.2, §4)  
**Rung & Dependency Boundary:** Strictly Rung 0 (`Foundation.Rung0_Substrate.AdversarialBasinEscapePlanningLaws`, `Foundation.Meta`, and `Mathlib` only; zero upper-rung imports, zero `coherence-core` imports, zero game-specific rules).  
**Epistemic Tier:** `PROVEN (Lean 4)` under each theorem's stated real-valued mathematical premises (`0 sorry`, `0 admit`, `0 native_decide`, standard Lean axioms `[propext, Classical.choice, Quot.sound]` only, `-DwarningAsError=true` clean).

> **Global Scope & Non-Claims (Stop Rule):**  
> These theorems establish exact real-valued algebraic, order-theoretic, analytic, and state-machine laws under their explicitly stated premises. They do **not** discharge floating-point transport, fixed-point rounding, memory/aliasing safety, wall-clock deadlines, empirical game-play strength, or full-field generalization obligations. Every negative witness and failing premise is preserved explicitly below.

---

## §1. Anchored Wave Contraction & Structural Wave Laws (`anchoredWave_contracts`)

**Theorem:** `Foundation.Rung0.WaveBootstrapAndFocusedZoomLaws.anchoredWave_contracts` (`root := .mathematics`)

### Definitions Reused & Constructed
- Reuses `Actor`, `Actor.flip`, `Actor.sign`, `hardBackup`, `softBackup`, and `wave` from `AdversarialBasinEscapePlanningLaws`.
- Separates sharp extrema (`BackupMode.sharp`) from positive-temperature log-partition backups (`BackupMode.soft τ` requiring `ModeValid := 0 < τ`).
- Constructs `WaveTree S` recursively from four explicit constructors: `.terminal y` (clamped true terminal outcome), `.leaf s` (horizon leaf evaluated at root-oriented `v s`), `.pass t` (forced singleton pass preserving root-oriented value), and `.branch actor k p child` (finite nonempty signed backup over `Fin (k + 1)`).
- Explicitly tracks fixed-support weight validity (`ValidSupport`: `∀ a, 0 ≤ p a` and `∑ a, p a = 1` at every `.branch`) and terminal clamping (`TerminalInCube`: `-1 ≤ y ≤ 1` at every `.terminal y`).

### Proved Conclusions
1. **Structural Induction on `evalWave` (zero Lipschitz axiom):** For every valid `BackupMode` and `ValidSupport t`:
   - **Closed-cube boundedness:** `TerminalInCube t → v ∈ [-1, 1]^S → evalWave mode t v ∈ [-1, 1]`.
   - **Monotonicity:** `(∀ s, u s ≤ v s) → evalWave mode t u ≤ evalWave mode t v`.
   - **Sign duality:** `evalWave mode (negWaveTree t) (fun s => -v s) = -evalWave mode t v`.
   - **Sup nonexpansion:** `0 ≤ ε → (∀ s, |v s - u s| ≤ ε) → |evalWave mode t v - evalWave mode t u| ≤ ε`, derived inductively from monotonicity and local additive translation equivariance even in the presence of `.terminal` leaves.
2. **Anchored Operator Contraction on `[-1, 1]^S` (§2.3):** For finite `[Fintype S]`, `0 ≤ ρ < 1`, `ModeValid mode`, `∀ s, 0 ≤ lam s ≤ ρ`, `yTerm` clamped to `[-1, 1]` on terminals, `a s ∈ [-1, 1]`, and trees `tree s` satisfying **both** `ValidSupport (tree s)` and `TerminalInCube (tree s)`:
   - `T := anchoredOp mode isTerm yTerm a lam tree` maps `ClosedCube S` into `ClosedCube S`;
   - Exact sup-norm contraction: `‖T v - T u‖ ≤ ρ * ‖v - u‖` for all `v, u : S → ℝ`;
   - Existence and uniqueness of `v* ∈ ClosedCube S` with `T v* = v*` (via Mathlib `ContractingWith` on complete `S → ℝ` and closedness of `ClosedCube S`);
   - Exact a posteriori residual bound: `∀ v, ‖v - v*‖ ≤ ‖v - T v‖ / (1 - ρ)`.

### Explicit Non-Claims
- Applies to a fixed finite table with fixed exact transitions, fixed supports, and fixed anchors `a`. Does not establish contraction for sparse nonlinear CLR projections, moving lagged teachers, adaptive admission, or unseen states.

---

## §2. Anchor Gap, False Fixed Points & Finite-Rank Propagation (`anchor_gap_and_false_fixed_point`)

**Theorem:** `Foundation.Rung0.WaveBootstrapAndFocusedZoomLaws.anchor_gap_and_false_fixed_point` (`root := .mathematics`)

### Proved Conclusions
1. **Two-State Fixed-Point Lower Bound & Common-Continuation Strengthening:** At any two nonterminal states `s₁, s₂` sharing weight `λ ∈ [0, 1)` on a closed-cube fixed point `v* ∈ ClosedCube S`, under `ModeValid mode`, `ValidSupport (tree sᵢ)`, and `TerminalInCube (tree sᵢ)` for `i ∈ {1, 2}`:
   - `(1 - λ) * (a s₁ - a s₂) - 2 * λ ≤ v* s₁ - v* s₂`;
   - If `evalWave mode (tree s₁) v* = evalWave mode (tree s₂) v*`, this strengthens to exact equality `v* s₁ - v* s₂ = (1 - λ) * (a s₁ - a s₂)`.
2. **Three Concrete Finite Witnesses (§2.3):**
   - **Strict `±1/2` interior separation:** `S = Fin 2`, `λ = 1/2`, `a = ![1, -1]`, common `.terminal 0` continuation → unique fixed point `![1/2, -1/2]`, gap `= 1`.
   - **Complete cancellation:** `S = Fin 2`, `λ = 1/2`, `a = ![1, -1]`, opposite continuations `![.terminal (-1), .terminal 1]` → unique fixed point `![0, 0]`, attaining `(1 - 1/2) * 2 - 2 * (1/2) = 0`.
   - **Wrong-sign `1/4`-contracting fixed point:** `S = Fin 2` with clamped winning terminal `yTerm 1 = 1`, nonterminal state `0` with anchor `-1`, `λ = 1/4`, and `tree 0 = .leaf 1` → proves exact `1/4`-contraction and unique fixed point `v* = ![-1/2, 1]` (so iterative convergence to `v* 0 = -1/2 < 0` follows directly from `anchoredWave_contracts` despite the true winning continuation `+1`).
3. **Finite-Rank Exact Terminal Propagation (`λ = 1`):** Under an acyclic rank function `rank : S → ℕ` bounded by `R` with strict descent (`isTerm s = false → TreeRankLt rank (rank s) (tree s)`), `pureOp` admits a unique fixed point `vExact = P^[R + 1] 0` reached from every initial table in at most `R + 1` steps (and in at most `R` steps when terminals are already clamped and nonterminals satisfy `0 < rank s`).
4. **Missing-Coverage Self-Loop Counterexample:** On `S = Fin 1` with `isTerm 0 = false` and `tree 0 = .leaf 0`, `pureOp (fun _ => c) = fun _ => c` for every `c : ℝ` (including `-1, 0, +1`), destroying uniqueness and blocking terminal propagation.

---

## §3. Living Rational Contrast Response & Wake-Up Pulse (`living_contrast_response`)

**Theorem:** `Foundation.Rung0.WaveBootstrapAndFocusedZoomLaws.living_contrast_response` (`root := .mathematics`)

### Proved Conclusions
1. **Unclipped Two-Bank Contrast Step:** For rational response `R(K) = K / (1 + K)` at `K⁺ = K⁻ = k` with identical common drift `η(c R(k) - 2k/r) - η_c (2 a k / r)`, one step changes `K⁺ - K⁻` by exact `2 η_c h R(k)` (preserved identically by `clipStep` when both proposals lie inside `[Kmin, Kmax]`), which is strictly nonzero whenever `k > 0`, `η_c > 0`, and `h ≠ 0`.
2. **Zero-Floor Extinction & Same-Cap Clipping Failure:**
   - At `k = 0`, `R(0) = 0` and the contrast change vanishes identically for all parameters.
   - Whenever both proposals clip to `Kmax` or both clip to `Kmin` (`Kmin ≤ Kmax`), the clipped contrast change is `0`, exhibited on a concrete witness at `k = 8`, `η_c = 1/10`, `h = 1/10`, `Kmax = 8` where unclipped contrast is `4/225 > 0` yet clipped contrast is `0`.
3. **Common-Mode Wake-Up Pulse Invariance (§2.4):** Adding `δ = min(Kmax - max K⁺ K⁻, max(0, Kstar - min K⁺ K⁻))` to both banks preserves `K⁺ - K⁻` identically for all inputs and satisfies `0 ≤ δ` with both shifted values inside `[Kmin, Kmax]` whenever `(K⁺, K⁻) ∈ [Kmin, Kmax]²`.
4. **Frozen-Exposure Local Potential Derivative (§2.1):** For `K > -1`, `localCapPot` has exact derivative equal to the unclipped rational increment `ΔK_±`.

### Explicit Non-Claims
- Proves local single-step two-bank algebra only. Does **not** prove full-field calibration, Bessel equivalence, or empirical win-rate benefit of a wake-up pulse.

---

## §4. Opponent-Reply Horizon Flips & Constant-Depth Pass (`opponent_reply_horizon_flip`)

**Theorem:** `Foundation.Rung0.WaveBootstrapAndFocusedZoomLaws.opponent_reply_horizon_flip` (`root := .mathematics`)

### Proved Conclusions
1. **d1 → d2 Trap-to-Safety Flip:** With root alternatives scored `(3/4, 1/4)` at d1 and `.opp` replies `(-1, 1)` vs. `(1/2, 1/2)` at d2, sharp d1 uniquely selects trap `0` (`hardVal = 3/4`) while sharp d2 uniquely selects safety `1` (`hardVal = 1/2`).
2. **Embedded 3 → 4 Reversals:** Wrapping below two forced singleton actions (`wrapTwoSingletons`) yields both the prefix depth-3→4 value reversal (`3/4 → 1/2`) and the root-choice 3→4 reversal (`{0} → {1}`).
3. **Reverse Witness (Refuting "Even Always Wins"):** Exhibits a concrete depth-3 tree where accurate d1 (`![1/2, -1/2]`) and true d3 (`![1, -1]`) both uniquely select winning action `0`, whereas even d2 (`![-3/4, 1/4]`) wrongly selects losing action `1`.
4. **Forced Pass Changing Actor at Constant Placement Depth:** Proves `placementDepth (.pass :: s) = placementDepth s` while `finalActor a (.pass :: s) = (finalActor a s).flip`, and exhibits `[.place, .place]` (`depth = 2`, `.own`) vs. `[.place, .pass, .place]` (`depth = 2`, `.opp`).

### Explicit Non-Claims
- Explicitly rejects any universal "even depth always wins" claim and shows that even placement depth does not fix actor parity when forced passes occur.

---

## §5. Focused-Mass Error Bounds, Tree Lift, Shadow Intervals & Equivariance (`focused_mass_error_and_shadow`)

**Theorem:** `Foundation.Rung0.WaveBootstrapAndFocusedZoomLaws.focused_mass_error_and_shadow` (`root := .mathematics`)

### Proved Conclusions
1. **Local Partition-Ratio & Absolute Bounds (§3.2):** For finite fixed full support (`∀ a, 0 < p a`), `τ > 0`, `δ ≥ 0`, omitted subset `O`, and vectors agreeing outside `O` with `|q' a - q a| ≤ δ` on `O`:
   - `1 - ε + ε e^{-δ/τ} ≤ Z(q') / Z(q) ≤ 1 - ε + ε e^{δ/τ}`;
   - `|softBackup actor τ p q' - softBackup actor τ p q| ≤ τ log(1 + ε (e^{δ/τ} - 1))`, derived cleanly via the exact product identity `A · B - 1 = ε(1 - ε)(e^{δ/(2τ)} - e^{-δ/(2τ)})² ≥ 0`.
2. **Finite-Tree Lift:** On any valid `FocusedDiffTree d`, `|softVal τ T.fullTree - softVal τ T.hybTree| ≤ focusedTreeBound τ T`, where at each node the omitted Gibbs mass `ε` is evaluated on the **post-active-update** mixed vector `qMid` (`qMid a = hyb` for `a ∈ O` and `qMid a = full` for `a ∉ O`), added to the maximum propagated active-child error; when all leaf values lie in `[-1, 1]`, applying the range bound at the root tightens this to `≤ min 2 (focusedTreeBound τ T)` (the cap at `2` is applied at the root, not per internal node).
3. **Single-Packet Frontier-to-Root Interval Containment, Explicit Two-Placement Packet Witness, & Strict Gap Certification:**
   - For a **single** valid-support packet map `pkt : S → WaveTree S` substituting frontier leaves of `t`, assuming frontier leaf containment `L' s' ≤ Vtrue s' ≤ U' s'` together with the explicit outer envelope refinement premise `L s ≤ evalWave mode (pkt s) L'` and `evalWave mode (pkt s) U' ≤ U s`, the theorem **derives** the two inner packet-root inequalities `evalWave mode (pkt s) L' ≤ evalWave mode (pkt s) Vtrue ≤ evalWave mode (pkt s) U'` directly by monotonicity of `evalWave` and proves full 5-term nesting `L_old ≤ L_new ≤ V_true ≤ U_new ≤ U_old` for both `.sharp` and `.soft τ` (`τ > 0`).
   - Exhibits an explicit `IsSimultaneousTwoStepSubst` two-placement packet witness on `Fin 2` (replacing leaf `0` by a complete 2-placement `.opp → .own` subtree while leaving unselected sibling `1` as `.leaf 1`), proving full containment across all valid modes and exact sharp tightening `[-1, 1] → [1/2, 1]`.
   - Whenever `certifiesGap actor L U w` holds, `w` is the unique exact optimal action across every completion `q ∈ [L, U]`.
4. **Child-Bijection Equivariance with Transported Ties:** Under any child bijection `π : Fin (k + 1) ≃ Fin (k + 1)` transporting weights, scores, intervals, and injective tie-break keys `tie`, `localBackup`, `omittedMass`, `certifiesGap`, and the unique tie-broken selector `IsBestWithTie` are strictly equivariant.

### Explicit Non-Claims
- Local focused-mass bounds require `ε` evaluated at the post-active-update vector `qMid` (after active children `a ∉ O` have been updated, while omitted children `a ∈ O` retain their hybrid values) and at the actual positive backup temperature `τ > 0`, not a pre-update hybrid mass or a sharp planner's scheduling weight.
- Outer envelope refinement (`L s ≤ evalWave mode (pkt s) L'` and `evalWave mode (pkt s) U' ≤ U s`) is an explicit premise reflecting sound coarse bounds at the replaced frontier leaves, whereas inner packet containment (`eval(L') ≤ eval(Vtrue) ≤ eval(U')`) is derived from frontier containment `L' ≤ Vtrue ≤ U'`.

---

## §6. Omitted-Sacrifice Regret & Complementary Certification (`omitted_sacrifice_regret`)

**Theorem:** `Foundation.Rung0.WaveBootstrapAndFocusedZoomLaws.omitted_sacrifice_regret` (`root := .mathematics`)

### Proved Conclusions
1. **Primal Quiet-Line Sacrifice Tree (`.own` root, §3.2):** Safe line `0` vs. quiet line scored `-1/2` at frontier with two `.opp` continuations forced to `+1`:
   - Sharp regret of selecting the safe line equals `1`;
   - Quiet Gibbs mass equals exact `1 / (1 + exp(1 / (2 τ_z)))` for all `τ_z > 0` and converges to `0` as `τ_z → 0⁺`;
   - Retaining the unresolved frontier interval `[-1, 1]` blocks certification of `0` (`¬ certifiesGap .own ![0, -1] ![0, 1] 0`), whereas collapsing it to the shallow point `[-1/2, -1/2]` produces a false certificate.
2. **Actor- and Sign-Exchanged Dual (`.opp` root):** Proves `RoleExchanged primalTree dualTree`, exact `.opp` sharp regret `1`, identical vanishing Gibbs mass `1 / (1 + exp(1 / (2 τ_z))) → 0`, and unresolved interval blocking `.opp` certification.
3. **Complementary Exact Certification Witness:** Exhibits a concrete 3-action `.own` root (`L = ![1/2, -1, -1/2]`, `U = ![3/4, 1/4, 0]`) where every unchanged sibling's upper bound lies strictly below the selected action's lower bound, certifying `optActions .own q = {0}` for all `q ∈ [L, U]`.

---

## §7. Packet-Planner Parent Noninterference & One-Shot Real Tickets (`packet_parent_noninterference`)

**Theorem:** `Foundation.Rung0.WaveBootstrapAndFocusedZoomLaws.packet_parent_noninterference` (`root := .mathematics`)

### Proved Conclusions
Models `parent`, `workspace` (carrying structural obligation/coverage sets `required`, `examined`, `terminalItems` and base-anchored ply counter `baseDepth`, `plySteps`), `published` checkpoint, `meter`, and `authority` as five distinct fields of `PacketMachine P`. No packet constructor accepts untrusted completeness/terminal Booleans or arbitrary target depths.
1. **Inductive 10-Constructor Safety:** Across every finite sequence of `begin`, `expand`, `pass`, `cache`, `refine`, `interrupt`, `timeout`, `invalidDescriptor`, `commit`, and `abort`:
   - `parent` and `authority` remain identically unchanged;
   - `meter.work` and `meter.timeTicks` are monotone and exactly additive;
   - `published.depth` is non-regressing (`st.published.depth ≤ st'.published.depth`);
   - `PublishedEvenComplete` is preserved structurally: every published checkpoint satisfies `required.Nonempty ∧ examined = required` (`isComplete`), and every nonterminal published checkpoint satisfies `Even depth`; exact terminal closure requires structural evidence `terminalItems = required` across the entire nonempty packet, and advancing a ply via `.expand` clears prior-ply examination sets.
2. **Arbitrary-History Mixed-Trace One-Shot Real-Ticket Authority:** Over `MixedOp P` interleaving arbitrary packet operations and arbitrary real tickets (`runMixed`), `consumedEvents`, `writeCount`, `meter`, and `published.depth` are monotone and `PublishedEvenComplete` is preserved. After a fresh `eventId` writes `parent` once, **any** replay of that `eventId` following **any** arbitrary finite mixed trace of intervening packet operations and other fresh real tickets is rejected (`accepted = false`) with zero mutation of `parent` or `authority`.
3. **Concrete Witnesses:**
   - Odd nonterminal complete packet (`depth = 3`, `{0, 1}` both examined) followed by `.commit` fails closed (`published = pub₀`, `parent = 0`);
   - Even incomplete packet (`depth = 4`, only `0` of `{0, 1}` examined) followed by `.commit` fails closed (`published = pub₀`, `parent = 0`);
   - Even complete 2-ply extension (`depth = 4`, `{0, 1}` both examined) publishes cleanly (`parent = 0`), and structural terminal closure (`depth = 3`, `{0, 1}` both resolved to `TerminalSign.win`) publishes cleanly (`parent = 0`);
   - Multi-step mixed-trace replay of `eventId = 7` after intervening packet commit (`depth = 4`) and fresh real ticket `eventId = 8` (`1 → 2`) is rejected (`accepted = false`, `parent = 2 ≠ 99`, `writeCount = 2`);
   - Negative countermodel `speculativeWriteCountermodel` mutates `parent` from `0` to `1` while `authority.consumedEvents = ∅`, explicitly demonstrating the violation excluded by the machine invariants.
