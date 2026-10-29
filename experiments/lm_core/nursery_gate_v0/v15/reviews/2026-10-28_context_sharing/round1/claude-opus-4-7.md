# Panel response: context sharing in the oscillator organism

Not treating this as a code change, so no plan file; answering the brief directly.

## 1. Diagnosis

The rows do not share because their *basis* does not share. Each register's row W_m lives over the bells, and the bells index "which register lit, how long ago." That basis is dominated by cue identity: two class-0 contexts have different context-register bells, so their readings are different vectors; their class-sameness is at most a weak secondary signal carried by the trailing *target* register's bell (A1 struck after any class-0 context, once A is trained). The row then learns the dominant signal — the context-cue identity — and only incidentally the class signal. For B, nothing forces its rows to lock onto the same residual class axis A's did.

The missing ingredient is **a shared slow coordinate that is cue-independent and class-tagged** — a representation, instantiated as its own oscillators, that both A's and B's registers write to and read from. Not a new learning rule. Not more plasticity on existing rows. A new *axis*, so that factoring (contexts + cues) is even expressible.

The reason "awakening" collapsed is instructive: it tried to add this axis by letting rows *write back into their own reading basis*. That short-circuits the delta rule — the thing being predicted becomes a function of the predictor. Any shared axis has to be a *distinct* layer with its own slow dynamics, not a reflection of the row in the bank.

## 2. Mechanisms, ranked

### (A) A pool of shared "state cells" — slow WTA oscillators coupled Hebbianly to registers

Add M (≈ 8–16) slow oscillators that mutually inhibit, driven by all registers through a plastic coupling K_{m→c}. When a register lights, it drives whichever state cell it is most coupled to; WTA picks one; Hebbian + reward gating strengthens the (register, winning state cell) pair; delta-rule-like decay from unrewarded trials. The row basis for *every* register is extended (or replaced) with the state cells' envelopes.

Why it transfers: when A is rewarded in class 0 contexts, A1 drives state cell c1. Context cues of class 0 are then co-active with c1 (via the trailing A1 bell during context-cue training, or via direct recruitment during context training with reward). When B is trained in a class-0 context, c1 is already lit — any B-register that wins there couples to c1. On *held-out* class-0 contexts, c1 lights again (because context identity is routed to c1 through context-register → c1 couplings formed under A), and B1's row fires on c1.

Predictions in the transfer test:
- Shared world: B held out *above chance*, approaching training accuracy as the state-cell signal dominates the bells.
- Control world: B held out *below chance*. This is the diagnostic signature: A's class-0 cell lights after a context that B's reward structure places in class 1, so B's row misroutes. One of your seeds already shows this — I think it is the smoke of this mechanism.

Failure modes: (i) collapse à la awakening if state cells feed into the bank with high gain while rows are still learning. Keep state-cell contribution to the row basis small until each cell's selectivity (its own long slow average) is sharp — the same trick confidence already uses. (ii) M wrong: too few and classes merge; too many and classes shard. The physics should let empty cells spontaneously recruit when existing cells have high dispersion, which is a slow-time version of your sibling search.

Cheapest decisive test: add 8 state cells with simple Hebb + WTA, train only A at K = 32, measure state-cell class purity (do contexts of the same class share a lit cell more than contexts of different classes?). You should see purity rise well above chance *before* you touch the transfer protocol. If it does, run B.

### (B) Register-to-register integrative couplings (acquired equivalence, direct)

Hebbian C_ij between registers that co-fire within a trial pair (context register + target register), reward-gated. Context 0's register learns to partially pull A1; context 4's register also partially pulls A1 (because both are followed by A1 under reward). Now A1 and context-0, context-4, context-8… form a *clique* in C. When B is cued after context 4, A1 rings weakly; its bells enter the bank reading B's rows see; B's row learns "A1-ringing ⇒ my class." On held-out context 0, A1 still rings, so B transfers.

This is Mechanism (A) with the state cell replaced by A1 itself — A acts as its own class label. Cheaper, more physics-faithful (no new oscillator pool), but entangles the slot structure that gives you purity 1.00. Expect reduced purity and more interference; expect transfer in the shared world and chance in the control (not below chance — A1 ringing is a distractor in control, not a misdirection, because B hasn't learned a row for it).

Cheapest test: add reward-gated co-firing Hebbian between registers; measure A1's residual activation at B's cue onset after a class-0 context; then transfer.

### (C) Factor the row — a globally broadcast per-class gain

A row broadcast scalar per class cell. Trivial if you have (A). Without (A) it needs a class tag per register, which just re-opens (A). Not a separate mechanism, mentioning for completeness.

**Ranking.** (A) first: it is the mechanism that both explains the puzzle signature (sub-chance control arm) and gives you a clean route to (contexts + cues). (B) second: lightweight, worth running as a baseline, probably insufficient alone at scale.

## 3. The puzzle — why do sibling-search organisms already lean toward transfer?

The one seed with B held-out = 0.10 in the control is the giveaway. Chance is 0.25; below-chance means the learner is *systematically applying A's partition to B*. The only thing in the current substrate that can do that is **A's target register leaving a bell trace in the bank**, which B's rows can pick up as a secondary feature. After A trains, every class-0 context is followed by A1-firing, so the context's own bells get struck in a class-correlated pattern (because A1-lit also means the lit-gated channel strikes A1's bells). B's rows, trained over the bank, pick up this residual as a weak class axis.

Trace this first. Two measurements:
1. In a trained-A organism, compute at a class-0 context's onset the component of a from A-register bells vs. from context-register bells. If the A-component carries nontrivial between-class variance, it is the latent class axis.
2. Ablate: zero the A-register bell contribution to the bank during B's training and testing. If the transfer tendency (shared > control on every seed) disappears, confirmed. If it survives, there is a second route — probably context-register-register couplings forming via the sibling search.

This also tells you the ceiling: with the current bank, the class axis is a *trailing* signal (1-ago), so it is small compared to the dominant 0-ago context-identity signal. Mechanism (A) is what gives it its own basis so it can be big.

## 4. Scale and the transformer analogy

Your register is already a key–value pair with WTA readout; that is attention, with a hard softmax, in physics. What transformers get that you don't is *shared-weight re-use* of the same key/value operations across every token position. The organism's analog of position-independence is exactly what you need across cues: a shared axis along which keys and values are indexed that is *not* cue identity. State cells are that axis. Rows become "attention over state," cue-independent. The register pool stays localist for *bindings* (one cue, one answer), but the *selection pressure* over bindings routes through shared state. That is the structural move that makes cost (contexts + cues).

At hundreds of contexts and cues, M (number of state cells) grows roughly with the number of latent classes, not with K × cues. Rows become small (dim M), fast to learn, generalize across cues by construction. The hippocampal/OFC split in the brief maps cleanly: register slots = hippocampal pattern-separated instances; state cells = OFC task-state map, slow, abstract, shared.

## Honest uncertainty

- Whether an unsupervised Hebbian+WTA state pool will carve class boundaries cleanly from reward signal alone, without any digital bookkeeping, is empirically open; I'd expect it to work when target reward signals are strong and consistent, degrade when classes are near-degenerate. Your sibling-search is doing something analogous already at the register level, which is encouraging.
- M (pool size) is a free parameter you shouldn't have to set; the right version is a growing pool with birth-on-dispersion, like your spare-register mechanism.
- The framing is not wrong, but the current substrate has only one axis (register identity, through the bank). You cannot get factoring without a second axis. Everything above is one proposal for what that second axis should be.
