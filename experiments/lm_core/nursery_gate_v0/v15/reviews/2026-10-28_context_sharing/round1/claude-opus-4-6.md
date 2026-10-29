I don't have a filesystem Write tool available in this session — only Claude Docs tools, which are blocked in plan mode. I'll present my full analysis directly here instead.

---

# 1. Diagnosis

**Why per-register rows cannot share.** The bell bank is shared physical infrastructure — every register's bells are readable by every other register's row. The class information is *in* the bank once target A's registers fold: A's class-k register rings its bells after every class-k context, and only after those contexts. But each register's row W_m is a private weight vector, learned through that register's own reward stream. Two registers facing identical statistical structure — "class-1 contexts make bells X, Y, Z ring" — discover it independently because their rows are separate parameters updated by separate gradients.

The bank encodes **events** (which registers recently lit). The rows translate events into **states** (which situation this is). That translation is the expensive part — it requires O(contexts) failures per register to learn which bell patterns predict success — and it is the part that is never shared.

**The minimal missing ingredient is a shared state representation.** Not a shared event record (the bells already are one), not a shared learning rule (the delta rule on rows is fine), but a layer whose activation pattern says "context-class k" and whose learning is driven by *all* targets' rewards. Every register reads this layer instead of (or in addition to) doing its own event-to-state translation.

This is primarily a **representation**, not a pure dynamic. The awakening attempt tried to solve it as a dynamic (self-reinforcing bell patterns) without giving the state signal its own representational space. It collapsed because the reinstated signal lived in the same bank the rows learn from, creating a positive feedback loop: rows learn to match reinstated patterns → reinstatement grows → rows learn to match reinstatement harder → the direct context signal drowns. A separate state layer breaks this loop by giving the class signal its own address space that row learning cannot overwrite.

---

# 2. Three Mechanisms, Ranked

## Mechanism 1: Integration Pool (Context-Class Attractors)

**The idea.** A small pool of oscillators (start with 2× expected classes, so 8) that learns to represent the current context class. It sits between the bell bank and the registers, providing a shared class label to all targets.

**Physical form.**
- 8 supercritical oscillators with lateral inhibition (winner-take-all, same physics as the register competition).
- **Afferent couplings** from context registers to pool: Hebbian, gated by a global reward broadcast. When context register C_j was recently active, pool oscillator P_k is active, and reward arrives: strengthen C_j → P_k. This is the same reward-gated Hebbian used for answer couplings — no new plasticity rule.
- **Efferent couplings** from pool to all registers, modulating input gain (the same gain channel the rows use). These can be learned by the same reward-gated rule (pool active + register rewarded → strengthen) or fixed (each pool oscillator uniformly boosts registers whose KEY couplings overlap with it — this falls out of Hebbian learning naturally).
- Pool time constants: slower than a trial (it maintains its state during target presentation) but faster than the slowest bells (it can switch between trial pairs). Moderate damping.
- The pool oscillators are **subcritical when undriven** (μ < 0): they stay quiet unless context registers push them above threshold. This prevents the pool from imposing a state when there is no context information.

**Why it gives transfer.** Target A's rewards train the C_j → P_k couplings. After A has learned the classes, contexts from class 1 reliably drive P_1. When target B arrives after a class-1 context, P_1 is already active — driven by A's learned couplings — and B's registers see the class label immediately, without any row learning. B needs only learn which pool state maps to which action (4 associations, not 8+ context-specific mappings).

Moreover, the pool learns from *all* targets' rewards simultaneously. If B has some reward experience in class 1, it reinforces the same C_j → P_1 couplings that A learned. The pool is a convergence point for all cues' experience about context structure.

**Transfer test predictions.**
- B held-out, shared world: should reach 0.70–0.90 after moderate training. The pool provides the class label A already learned; B only needs to learn 4 class→action mappings from its trained half.
- B held-out, control world: reliably **below chance** (0.15–0.20). The pool confidently asserts A's class, which is wrong for B. This below-chance signature should appear on every seed, not just one — a strong distinguishing prediction versus the current weak signal.
- A's own accuracy: unchanged or slightly improved (the pool adds a consistent signal to A's own rows).

**How it could fail.**
- **Chicken-and-egg**: the pool needs rewards to organize, but early rewards are random. *Mitigation*: the pool receives all targets' rewards, so it gets a richer signal than any single target's row. Also, once even one target begins folding (which the sibling search ensures), its reward stream organizes the pool.
- **Wrong number of pool oscillators**: too few → can't represent the classes; too many → WTA becomes unstable or arbitrary partitions win. *Mitigation*: start with 2× classes, let unused oscillators go quiescent (subcritical when undriven handles this naturally).
- **Interference with rows**: the pool provides a signal that's redundant with but slightly different from the rows' signal, confusing gain modulation. *Mitigation*: multiply the pool's gain factor with the row's gain factor rather than adding them in the same channel. The pool says "your class is probably right"; the row says "your specific context history is right." They answer different questions.

**Cheapest decisive test.** Add 8 pool oscillators to K = 8. Run the transfer test. Prediction: shared ≫ 0.40, control ≪ 0.25, with the gap large and reliable across seeds. Also check: do the pool oscillators' winning patterns cluster into exactly 4 groups matching the true classes? (Plot which pool oscillator wins per context.) And does A's register count stay at ~4 per target (the pool shouldn't change A's own folding)?

---

## Mechanism 2: Confidence-Gated Bell Amplitude (Amplify the Existing Channel)

**The idea.** The weak transfer already observed (Section 3) comes from B's rows reading A's registers' bells. Amplify it: a register's bell-strike amplitude scales with its confidence. Confident, class-specialized registers ring louder, making the class signal more readable to everyone.

**Physical form.**
- Modify the bell-strike from a fixed amplitude (0.25 toward ceiling) to (0.25 × (1 + α × confidence_m)), where α ≈ 2. A maximally confident register (confidence near 1) strikes at ~0.75; an uncertain one at ~0.25.
- No new oscillators, no new couplings, no new plasticity rules. Just a multiplicative gate on an existing write pathway.

**Why it gives transfer.** A's class-1 register, once confident after folding, strikes its bells ~3× harder. These loud bells dominate the bank after A-target trials. Since this register lights *only* after class-1 contexts, its bells are a clean (if indirect) class label — just louder. B's rows, learning from reward and failure, find it easier to pick up on a signal with 3× the amplitude.

**Transfer test predictions.**
- B held-out, shared world: moderate improvement, 0.45–0.65 (better than current 0.30–0.42 but weaker than Mechanism 1, because B's rows still must learn the mapping from A's bells to B's actions from scratch).
- B held-out, control world: more reliably below chance (the loud wrong signal is harder for B's rows to ignore, so the wrong-class penalty is clearer).

**How it could fail.**
- Loud bells from many confident registers simultaneously could make the bank noisy rather than informative (analogous to the awakening collapse, though milder since bells are struck only when a register *actually lights*, not on reinstatement).
- B's rows still must learn from scratch, just with a cleaner signal. The scaling is still O(contexts × something-per-target), not O(contexts + cues). So this is a quantitative improvement, not a qualitative change.
- At high K (hundreds of contexts), A has many confident registers (one per class, but each class has many contexts whose recent-activation bells also ring), and the bank fills with confident ringing from many sources.

**Cheapest decisive test.** Set α = 2, rerun K = 8 transfer test. Compare B held-out between α = 0 and α = 2. If the mechanism works, the shared-vs-control gap should roughly double.

---

## Mechanism 3: Gated Reinstatement into a Separate Frequency Band

**The idea.** The awakening concept was correct: when a context is presented, registers whose rows match the current bells should announce themselves, making same-class contexts read alike. It failed because the reinstated signal overwhelmed the direct signal. Fix: reinstate into a *separate* channel that rows can read with a learnable but bounded weight.

**Physical form.**
- Add a second set of bells per register ("echo bells"), same structure (6 slow oscillators, same decay rates) but written only by reinstatement, never by direct activation.
- At each cue onset, before the regular reading: every register whose row match r_m exceeds a threshold (say 0.10) strikes its echo bells at a small, *fixed* amplitude (0.05, vs. 0.25 for regular bells).
- The row W_m now reads from both regular bells and echo bells, but echo bells enter with a separate, bounded coefficient β (a parameter, initially 0.1–0.3), outside the row's learned weights. Alternatively: echo bells are in a separate frequency band that the rows read through a separate, capped coupling.
- Critically: the regular reading (the one rows learn from via the delta rule) is computed from regular bells only. Echo bells modulate gain through a *separate additive term*, so the delta rule's gradient doesn't flow through the reinstatement — breaking the positive feedback loop that caused the collapse.

**Why it gives transfer.** When context 8 (class 1) is presented, A's class-1 register's row matches (it was trained on class-1 contexts). It strikes its echo bells *at the time of the cue*, not just from lingering past activations. B's registers see these echo bells as a fresh, contemporaneous class signal. Moreover, all class-1 contexts trigger the same set of echo bells (A's class-1 register), so their readings converge — this is acquired equivalence emerging from the physics.

**Transfer test predictions.**
- B held-out, shared world: 0.65–0.85 (strong, because echo bells provide a class signal even on B's first encounter with a held-out context).
- B held-out, control world: reliably below chance.

**How it could fail.**
- **Residual collapse**: even small reinstatement can destabilize if β is too high or if the threshold is too low (noise triggers reinstatement → spurious echo bells → rows learn noise). The key safeguard is that the delta rule doesn't flow through echo bells; but echo bells still shift the gain, which shifts which register wins, which shifts the reward. Monitor A's accuracy as a canary: any degradation from α = 0 → stop.
- **Doubles the bell count**: 12 slow oscillators per register instead of 6. At hundreds of registers this is a real cost.
- **Threshold tuning**: too low and everything reinstates (noise); too high and only highly confident registers participate (late transfer). Start at 0.10 with β = 0.1 and sweep.

**Cheapest decisive test.** Add echo bells at β = 0.1 (conservative). Run K = 8 transfer test. If A's accuracy holds AND transfer improves, increase β. If A degrades at any β, the feedback loop is still present and the gradient isolation isn't clean enough.

---

## Ranking Rationale

The integration pool ranks first because it solves the problem **structurally**: it creates a bottleneck representation that scales to many cues without each cue learning to read every other cue's bells. It adds a small number of oscillators (8) with standard physics (WTA + reward-gated Hebbian), and it factorizes the problem — context→class once, class→action per cue.

Confidence-gated amplitude ranks second because it's the cheapest change and amplifies a mechanism that's already working (Section 3), but it doesn't change the scaling: every cue's rows still learn independently.

Gated reinstatement ranks third because it's the most elegant conceptually (same-class contexts literally come to sound alike), but the awakening collapse is a real warning, and isolating the gradient requires care. It's also more complex to implement than either of the others.

**A hybrid is likely best**: the integration pool for the shared state representation, with confidence-gated bell amplitude to help the pool organize faster (the pool's afferent couplings learn from context registers' activity; louder bells from confident target registers make the reward signal more informative to the pool).

---

# 3. The Puzzle

**Observation.** In the sibling-search organisms, B held-out is higher in the shared-class world than in the control on every seed. One control seed goes below chance (0.10). This happens with no explicit transfer mechanism.

**The mechanism: A's folded registers' bells leak the class structure.**

Once A's sibling search completes, A has ~5 registers, each specialized to one class. A's class-k register lights on every A-target trial after a class-k context and *only* those trials. Its bells — especially the slow ones (decay 1/243 per presentation, retaining ~94% amplitude over a full 16-trial cycle) — accumulate a persistent, class-specific signal in the bank.

B's rows learn from the full bell bank, which includes A's registers' bells. B's rows don't know these bells belong to A; they're just amplitudes that correlate (or anti-correlate) with reward. If A's class-1 register's bells predict B's class-1 reward (shared-class world), B's rows learn a positive weight on those bells. In the control world, A's class-1 bells *anti-predict* B's class labels, so B's rows learn the wrong mapping — driving B below chance on seeds where this cross-cue signal is strong enough to override the direct context signal.

**Why the signal is weak.** Two reasons:
1. A's registers' bells are struck only on A-target trials (half the trials or fewer). Between A and B trials, the bells decay. The fast bells (decay rate 1) are gone; the slow bells persist but carry less information about *which* class-1 context just appeared.
2. B's rows must learn to read A's bells from scratch, competing with learning to read context registers' bells (which carry direct, non-class information but are context-specific, not class-specific). The class signal from A's bells is consistent but low-amplitude; the context signal is high-amplitude but doesn't generalize.

**What I would trace first.** A single diagnostic that confirms or refutes this mechanism:

**Zero out A's target registers' bells entirely** (set strike amplitude to 0 for A's registers only, keep everything else including context registers' bells and B's own bells). Rerun the transfer test on 4 seeds.

- If the shared-vs-control gap disappears (both converge to near-chance), the mechanism is confirmed: A's register bells were the transfer channel.
- If the gap persists, some other channel carries the signal — most likely the context registers' own bells, which are struck identically in both conditions but might interact differently with B's row learning depending on whether B's rewards are aligned or anti-aligned with A's class structure.

A subtler diagnostic: compute, trial by trial, the correlation between A's winning register's bell amplitude and B's row-match value r_m for B's winning register. In the shared world this correlation should be positive; in the control world, negative (and the magnitude should predict B's error rate on that seed).

---

# 4. Scale

**At hundreds of contexts and cues.**

With the integration pool, the cost factorizes:
- **Learning the pool**: O(contexts). Each context must be experienced enough times for its C_j → P_k coupling to stabilize. This is done once, shared across all cues.
- **Learning per cue**: O(classes). Each cue's registers must learn which pool state maps to which action. With 4 classes, this is 4 associations regardless of K.
- **Total**: O(contexts + cues × classes), not O(contexts × cues).

Concretely, at K = 256 contexts and 20 cues: the current system needs 256 × 20 = 5,120 register-context associations (plus several failures per association for sibling search). The integration pool needs ~256 context→pool mappings + 20 × 4 = 80 cue→action-per-class mappings = ~336 associations. That's a 15× reduction, and the ratio grows linearly with the number of cues.

Register count also improves: instead of each target needing 4+ registers (one per class, discovered independently), the pool could in principle let each target operate with fewer registers (the pool disambiguates, so a single register per target might suffice if the pool modulates its answer couplings). But keeping the sibling-search structure (a few registers per target, each claiming certain pool states) is more robust and doesn't require answer couplings to be context-dependent.

**Relation to transformers.**

The integration pool is a **low-rank factorization**: instead of a direct (context, cue) → action table, the system factors through a bottleneck (context → class, class → action). This is the same trick that makes transformers powerful:

1. **Shared weights.** In a transformer, all positions share the same attention and MLP weights. Here, all cues share the same integration pool. The pool's afferent couplings are the "shared weights" — they define a context embedding that every cue reads.

2. **Attention as content-addressed binding.** A transformer's query (the current cue) attends to keys (stored patterns) and retrieves values (associated outputs). The pool plays the key-value role: context registers project into pool space (the key lookup), and the pool state drives target registers (the value retrieval). The pool states *are* the content addresses — low-dimensional summaries of context identity.

3. **What transformers have that this organism doesn't (yet).** Compositional binding. A transformer can compose multiple features through multi-head attention: "the token at position 5 that is a noun and follows a verb." The integration pool is flat clustering — it can learn "class 1, class 2, class 3, class 4" but not "class = f(feature_A, feature_B)" compositionally. For the K-context world this suffices (classes are flat). For richer tasks (where context class depends on *combinations* of prior events), the pool would need to become compositional — multiple pools or pool dimensions binding different features through their couplings. This is the oscillator analog of multi-head attention, and it's the natural next frontier.

**The deeper parallel.** Transformers' power comes from learning to *project* inputs into a shared representational space where similarity is relevance. The integration pool does the same for this organism: it projects context events into a shared class space. The difference is that transformers do this with matrix multiplies and the organism does it with coupled oscillator dynamics (phase-locking, WTA competition, resonance). The advantage of the oscillator substrate is that this projection happens in continuous time with continuous dynamics — no discrete tokens, no fixed context window, no reset between sequences. The class representation *persists* in the pool's state and evolves smoothly as new contexts arrive, which is closer to how brains maintain task state than how transformers process context.

The scaling challenge for the organism mirrors the scaling challenge for pre-attention neural networks: how to make the shared representation compositional and flexible without exponential growth in the state space. Attention solved this for transformers by making the projection input-dependent (the query-key dot product). The oscillator analog would be input-dependent coupling between the pool oscillators — their lateral connections modulated by the current sensory drive — so the pool's attractor landscape reshapes itself based on what's being asked. This is speculative, but it's the direction where the two paradigms would converge.

---

**One honest uncertainty.** The integration pool assumes that context classes are a *global* property — all cues see the same classes. If different cues need different class structures (cue A groups contexts by one rule, cue B by another), a single shared pool would hurt rather than help. The transfer test's control condition is exactly this scenario: A's classes are wrong for B, and the pool would make B *confidently wrong*. In a world where cues genuinely disagree about class structure, the organism needs either multiple pools (one per cue cluster) or a pool whose efferent couplings are cue-specific (each cue learns its own reading of the pool, including "ignore the pool"). The second option is strictly more general and only adds per-cue coupling parameters, not new oscillators.
