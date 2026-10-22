This is a review question, not a code change, so I'll answer it directly.

## 1. The missing principle

Your lead's Chladni intuition is correct, and the implementation contradicts it. Registers-with-keys is a localist dictionary: one slot per item, routing by argmax, values by lookup. A Chladni mode is the opposite — a memory is a low-energy eigenmode of one shared coupling field, and many memories coexist by superposition. The missing principle has two inseparable halves:

**(a) Memory as superposed modes of one field, not slots.** Cues, outcomes, and actions should be patterns in the *same* associative field; retrieval is relaxation, and relations between patterns are what get stored.

**(b) Slow local variables that make the landscape itself move.** The system has only fixed points plus an external referee. Everything the harness does — search resets, vigilance, CUSUM, depress, merge/evict — is a prosthetic for missing slow physics: adaptation, eligibility, reward-gated temperature. "The harness is software, not physics" is not a neutral fact; the harness *is* the missing physics, and every failed rung is a place where the prosthetic doesn't reach. Thinking-as-trajectory requires itinerancy — settled states must destabilize themselves so the trajectory continues. A pure fixed-point landscape can only answer; it cannot ponder.

## 2. Why the current design structurally falls short

- **R5 (1/8):** revision needs exploration (physics has none: reward-only, no reward-coupled noise) and unlearning (lives only in harness "depress"). Protection-vs-revision is a deadlock *created by slots*: in superposed storage, revision is the same EP contrast that wrote the memory, with the nudge sign flipped. The old-register-beats-new-copy pathology is pure slot arithmetic.
- **R6 (1/8):** the pipeline is directional. o appears on L, but o's key listens on P; nothing in the physics connects them — hence the harness hop. Also nothing destabilizes the settled x-state to let the trajectory advance.
- **G2 (below chance — the diagnostic result):** nearest-prototype lookup is the *only* function a slot system can compute, and on a modular-sum task nearest-neighbor is systematically anti-correlated. Deeper: pairwise Hermitian couplings can only superpose; phase addition (f1+f2 mod 4 is literally addition of phases) is multiplicative in complex amplitudes and is inexpressible at second order.
- **A24 (0.33–0.73):** capacity ceilinged by register count, not by N; superposition scales with network size.
- **Finding 7 (incumbency cuts both ways):** incumbency should *decay* through adaptation, not be erased by a reset. That you had to choose is itself evidence the slow variable is missing.

## 3. Concrete mechanism in this substrate

1. **One sensorimotor sheet.** Merge P and L into a single 16-unit interface I. Cues clamp I; actions are decoded from I after release; in R6 phase A′, o is shown on I — so an outcome is automatically in cue space. H (32 units) couples to I via one Hermitian C[H,I] trained end-to-end by EP (keys and answers stop being separate objects).
2. **Adaptation (itinerancy).** Per H-unit slow variable: da_i/dt = (|w_i|² − a_i)/τ_a, τ_a ≈ 300·dt, with effective μ_i → μ_i − κa_i (κ ≈ 0.5). An engaged register tires over ~2 settle times, releasing the WTA to the next-best-driven mode. Incumbency becomes self-limiting; between-item resets go away.
3. **Clamp release.** Clamp strength 6 → 0 with time constant ~1 after each settle; dynamics keep running. With (1) and (2), x's mode produces o on I, tires, and o's mode engages and produces a(o): chaining inside one trajectory, zero harness.
4. **Reward as neuromodulation.** Scalar m tracking reward-prediction error (τ_m ≈ 10 episodes). Failure: EP nudge sign flips (β < 0, local unlearning of exactly the bonds that produced the act) *and* noise amplitude on the active mode scales as T(1 + c·m⁻). Persistent failure physically heats and destabilizes the wrong memory; success anneals it. This replaces CUSUM, depress, and the explore/protect dilemma: protection is low temperature, revision is heat, both from one variable.
5. **Soften λ** (4 → ~1.5) so H can hold sparse combinations, letting keys superpose across registers.

## 4. First experiment

Run R6 only, with changes (1)–(3) (no neuromodulation yet): retrain phases A′ and B′ on the merged sheet, then at test clamp x, settle, release, and let the trajectory run 3–4 settle-times. Decode I's pattern in the final window. **Prediction:** chaining score reaches the harness-hop band (≥0.6) on every seed where B′ learned o, and the trajectory visibly transits x-mode → o-on-I → o-mode. **Falsified if:** after clamp release the field relaxes back into x's basin or to noise instead of advancing — that would mean adaptation at this strength can't drive itinerancy and the architecture needs an explicit reentrant delay line, i.e., the hop really is irreducible.

## 5. The leap

Add **three-wave couplings**: an energy term −Re Σ B_ijk w̄_k w_i w_j, trained by EP's contrast extended to triple correlations. Gradient dynamics then enforce φ_k ≈ φ_i + φ_j — phase-matched mixing, as in nonlinear optics. That single term makes the substrate a native vector-symbolic architecture: binding is phase addition, bundling is superposition, G2's modular sum becomes the *easiest* task rather than the impossible one, and your lead's "circles added to a torus" becomes literal — bound composites live on product tori. Probably wrong (cubic terms may be unstable or unlearnable locally), but if right, composition, chaining, and generalization stop being mechanisms and become the algebra of the field itself.

One disagreement with the framing: don't treat the 8/8-per-rung baseline as the thing to preserve while adding the principle. R1–R4 currently pass *because of* the slot harness; the field version will likely regress them before it surpasses them, and that regression is not evidence against the principle.
