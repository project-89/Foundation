I'll answer this as a panel reviewer — this is a reasoning deliverable, not a code-change task, so there's nothing to implement or plan; the useful thing is the analysis itself. Here it is.

---

## 0. The one idea everything else hangs on

**Once any single cue has folded, its 4 sibling registers already *are* the class representation this whole problem is missing.** Target A's four siblings partition all K contexts into the four classes, with purity 1.00. That is a clean, four-state, *shared* latent — it exists in the substrate the moment A folds. "Context sharing" is therefore not primarily about building a new representation from scratch; it is about letting every *other* cue **read the folded cue's siblings instead of re-deriving classes from the raw contexts.** Hold that thought; it unifies the diagnosis, the two best mechanisms, and the puzzle.

---

## 1. Diagnosis

**The bank's basis is identity, and you engineered it that way.** The whole success of the context signal — p99 overlap ≈ 0.05, each context's reading closest to itself 97–100% of the time — means same-class contexts are *nearly orthogonal*. The bank was built to tell contexts apart. But "which contexts belong together" is precisely a statement that same-class contexts should be *near* each other. The reading `a` lives in a coordinate system (per-register bells) where class has **no projection at all**. A per-register row `W_m · a` is a linear map from an identity basis. To make eight orthogonal readings produce the same gain, a row must store eight independent facts. There is no compression available, because the inputs share nothing. So every cue must pay K, and the rows *cannot* share: there is no common variable for them to agree on.

**The missing ingredient is a representation — a low-dimensional CLASS coordinate — but one whose only possible teacher is the shared CONSEQUENCE.** Note what the world denies you: the contexts are random phase patterns, and (in the transfer test) the context cues' own answers carry no class information. So class is **not recoverable from the input side by any amount of unsupervised clustering.** Two contexts are in the same class *only* because the targets want the same action after them. Equivalence must be distilled from the **action/reward**, flowing *backward* from the mouth, not forward from the senses. This is textbook acquired equivalence: stimuli predicting the same outcome become equivalent. The organism has coordinates for cue-identity (senses), register-identity (bank), and answer (mouth) — but **no coordinate for class**, and the class can only be minted on the answer side.

So, to the sub-question: it is **a representation** (a class/state layer), **built by a dynamic** (reinstatement/clustering driven by consequence), and **read by the existing delta-rule rows**. The learning rule is fine; the substrate is missing an intermediate variable, and that variable must be fed from the reward side.

A second, structural half of the diagnosis: the **per-register row is a private weight.** It is the exact opposite of weight-sharing. Transfer requires *factoring* each private row into **(context → class)**, shared across all cues, composed with **(class → answer)**, private per cue. The organism currently fuses these two into one unfactored map per register. Nothing can share until they are pulled apart.

---

## 2. Mechanisms, ranked

### Mechanism 1 (lead): a shared class bank driven by consequence — "acquired equivalence as a read-only sub-bank"

**Physical form.** Add a *small, non-per-register* bank of class cells (start hand-wired at 4; the honest version makes their count emergent — see failure). Drive them **only from the mouth / the four fixed action codes**: when an action is taken and rewarded, its class cell lights. Context cues acquire Hebbian couplings *to* whichever class cell is lit on that pair (bind context → its consequence). These class cells have their own slow bells, which every cue's rows read as a tiny shared sub-vector appended to `a`.

**Why it transfers.** The context→class-cell coupling is now a *single shared object*. Any cue reads the same four class bells. A same-class set of eight contexts collapses to one reading on that sub-bank — so a cue learns **4 facts (class→answer), not K**. Crucially, B's *held-out* contexts already carry correct class-cell couplings, because during training **A lit the class cells after every context**, and the context bound to them. B never needed to visit those contexts to know their class.

**Transfer-test prediction (the clean double dissociation).**
- *Shared world:* B held out **high**. B reads class cell → applies its own class→answer map learned from the one trained context per class.
- *Control world:* B held out **at or below chance**. The class cells are defined by A's consequences; the control regroups contexts so B's wanted answers are mixed *within* each A-class cell → B's class→answer map is unlearnable, and to the extent B commits to A's grouping it is actively wrong → **below chance**. This reproduces the observed below-chance control signature *by construction*, which is the strongest sign the mechanism is the right shape.

**How it fails (heed the awakening collapse).** The awakening collapse was positive feedback: reinstatement struck the *same* bells the matcher reads, so a register that matched lit itself and swamped the signal. The discipline here: the class bank must be **read-only with respect to its own lighting** — lit *only* by the mouth, never by the match that reads it — and its contribution to `a` must be **normalized to a fixed small fraction**. Second failure: a fixed count of 4 cells is a scaffold; if true classes exceed cells you get collisions. Making cell *count* emergent (supercritical recruitment of class cells under reward novelty) is itself an open sub-problem and the real work.

**Cheapest decisive test.** Hand-wire 4 class cells lit by the 4 action codes; context→class-cell Hebbian; rows read only the class-cell bells. If B transfers in the shared world and fails (≤ chance) in the control, the principle holds and you've localized the win to the factoring, not to any representational cleverness.

### Mechanism 2 (cheapest, reuses the substrate): reinstatement through the folded cue's siblings, into a *separate* echo bank

**Physical form.** No new units. Keep per-register bells, but add a second, disjoint bell bank ("echo bells"). Before each onset read, a register fires its echo bells **gated by KEY-match to the current senses** (the stable cue), **not** by row-match to the bank (the unstable quantity that caused the loop). Context cues, having co-fired with A's sibling-j during training, learn to reinstate A's sibling-j; that sibling rings into the echo bank; all cues' rows read echo ⊕ recording bells.

This is Mechanism 1 with **A's siblings serving as the class cells** instead of minting fresh ones — the realization from §0. Same physics of transfer, cheaper, but **asymmetric**: it requires one cue to fold *first* and anoints it the teacher (biologically fine — the first-learned schema anchors; integrative encoding links the new memory to the recalled overlapping one).

**Prediction.** Same double dissociation as Mechanism 1 — control below chance, because B reinstates A's siblings = A's classes.

**Failure.** Bootstrapping: no transfer until some cue folds; inconsistent folds across cues give conflicting teachers. And it is the awakening mechanism — it only survives if the two fixes hold: (i) gate on cue-match not bank-match, breaking the loop; (ii) route to a *disjoint* bank so reinstatement cannot re-trigger itself; (iii) hard-normalize the echo fraction.

**Cheapest decisive test.** Re-run the awakening experiment with exactly those three changes and check **both** that A does not collapse (0.99 preserved) **and** that B transfers. That single experiment tells you whether awakening's idea was right and only its wiring was wrong.

### Mechanism 3 (highest ceiling, highest risk): a learned context-state bottleneck — the transformer-shaped answer

**Physical form.** Insert a layer of ~8–16 context-state oscillators between senses and registers, with senses→state couplings trained so the state is **predictive of the consequence**. Registers key on the *state*, not raw senses/identity. Same-class contexts, sharing a consequence, collapse to nearby states; the fold then happens **once, in state space, shared by all cues**. Cost → (contexts, to learn senses→state) + (cues, to learn state→answer).

**Why it's the real target.** It is literally weight-sharing + a content key: a shared representation feeding content-addressed registers.

**Why it's risky.** Training a predictive bottleneck inside a continuous Langevin substrate collides head-on with three of your own scars: equilibrium propagation is exact only at equilibrium (and the consequence arrives on the *next* trial — credit assignment across the pair under circulation); dense distributed learners *anti-generalized* on two-factor worlds; and this layer is dense. It also softens the localist commitment ("each register = one cue") toward "each register = one class," which is a genuine architectural tension worth stating out loud, not burying.

**Cheapest decisive test (offline, before touching physics).** Take the recorded readings; train a 4-unit bottleneck to predict the action; check whether same-class contexts cluster. If they don't cluster even offline, the representation isn't learnable from what the bank provides and you should not spend physics on it.

**Ranking rationale.** Mechanism 1 gives the cleanest causal story and reproduces the control-below-chance signature by construction. Mechanism 2 is the cheapest and directly rehabilitates the known failure, so it is the fastest experiment to run *first*. Mechanism 3 is the destination but the riskiest and should be gated behind its offline test.

---

## 3. The puzzle: why the sibling-search organisms already lean toward transfer

**I would trace the folded cue's sibling bells sitting in the shared bank, read by the other cue's rows — the accidental, un-engineered version of Mechanism 2.**

The argument: trials are (context, target) pairs, and A was trained after *every* context. The bells are slow (decay 1/3 per presentation and slower). So A's sibling-j bell, struck whenever A folded a class, **does not ring down** before B's turn; it persists across many presentations. B's rows learn over *all* bells (own excluded), so they inevitably pick up some weight on A's sibling bells. And A's sibling bells are a *class-pure* signal. Same-class contexts co-occur with the same A-sibling → B's reading over those bells is already shared across the class. Transfer leaks through the back door you already built: **the fold deposits a class code into the shared bank, and the all-bells reading can't help but see it.**

This predicts exactly the observed fingerprint:
- **Above control on every seed** — the leak is real and directional.
- **Below the 0.40 line** — it is weak and noisy, because the A-sibling bells compete against the dominant context-*identity* bells, and the leak depends on A's sibling bell for that context not having fully decayed.
- **One control seed below chance** — the smoking gun: a seed where B's rows happened to lean *hard* on A-sibling bells. In the shared world that helps; in the control, those same bells actively mispredict (A's grouping is the wrong grouping) → below chance. Below-chance is not noise; it is proof the organism is carrying A's classes.

**How to trace it, concretely and cheaply.**
1. For each B-register, measure the fraction of row-weight magnitude on *cross-cue* bells (A's siblings) versus same-context *identity* bells. Correlate that fraction with per-seed transfer magnitude. The below-chance control seed should be the high-cross-cue-weight seed.
2. Then the decisive ablation: zero out *only* the cross-cue bell entries from B's reading and re-run. If transfer collapses to the memory-per-context baseline (0.23–0.33) and the control returns to chance, the leak is the whole effect — and Mechanism 2 is just that leak, made deliberate, separated into its own bank, and amplified without the runaway.

If instead transfer survives that ablation, the leak is coming through the context→sibling *coupling* (reinstatement) rather than residual bells, which would point you straight at Mechanism 2/1 as the thing to formalize.

---

## 4. Scale, and the relation to transformers

**At hundreds of contexts and cues the identity scheme is quadratic and dies.** Per-register bells scale O(registers); rows scale O(cues × registers). The class scheme scales O(classes) for the bank and O(cues × classes) for the rows — the (contexts + cues) regime **iff classes ≪ contexts and the class count is emergent, not fixed.** The single hardest scaling requirement is therefore not in any of the three mechanisms' read path; it is that the number of class cells must *grow with the true number of classes, discovered from reward novelty*, and no more. Get that wrong and you are back to identity.

**The transformer mapping is tight, and it's clarifying:**

- **Attention as content-addressed binding — you already have it.** The driven winner-take-all over registers *is* retrieval: the cue is the query, the register KEY is the key, the ANSWER is the value. You did not need to invent attention; the physics does it.
- **What you lack is a *content* key.** A transformer's keys are *learned projections* of content; your register KEYs are *cue identity*. Acquired equivalence is nothing more than **learning a key projection that maps different contexts to the same key.** The class bank (Mechanism 1) is a hand-built key projection keyed on consequence; the state bottleneck (Mechanism 3) is the learned one. "Content-addressed by consequence rather than by identity" is the single phrase that connects your substrate to what makes transformers generalize.
- **Shared weights ↔ the factored map.** Transformers apply one function at every position; your per-register row is a private weight per slot — the anti-pattern. Transfer = factoring the private row into a *shared* (context→class) composed with a *private* (class→answer). The shared half is exactly the "shared weight."

So the leap for scale: push the class code to be a **learned key projection fed from consequence**, and let the existing WTA retrieval do the attention. That is a recognizable, defensible route to a continuous, physics-first system with a transformer's core trick — content-addressed binding over shared keys — without its discreteness.

---

## Honest uncertainty / where the framing might be wrong

- **The localist register is both your asset and your ceiling.** It gives you the provable fold and the clean WTA. But sharing fundamentally wants *content* keys, which is in tension with "each register owns one cue/context." Mechanisms 1 and 2 bolt sharing on top without disturbing the localist core (safe, probably fast). Mechanism 3 quietly reinterprets a register as owning a *class* — the better long-run object, but a real departure. I would not pretend these are the same bet.
- **Beware proving the wrong thing.** The leak in §3 means the organism can look like it transfers for a reason that is *not* a mechanism you'd want to keep (residual slow bells that happen to carry A's fold). The ablation is what separates "we built sharing" from "the schedule leaked it." Run that before celebrating any new mechanism, or you'll credit Mechanism 1/2 for an effect that was already there.
- **The consequence-as-teacher claim is the load-bearing assumption.** If any future world makes same-class contexts share *input* structure, unsupervised clustering reopens and the whole picture changes. In *this* world it cannot, and that is what forces the backward, reward-driven class code. I'm confident about that for the K-context world; I would not generalize it past worlds where class is defined purely by shared outcome.

**Bottom line:** the missing thing is a shared, low-dimensional class coordinate that can only be minted from consequence; the substrate half-built it already as the folded cue's siblings, and the shared bank is already leaking it. Make that leak deliberate — a consequence-driven, read-only class sub-bank (Mechanism 1), tested first by rehabilitating awakening with cue-gating and a disjoint bank (Mechanism 2) — and you have turned your existing WTA retrieval into content-addressed, shared-key attention, which is the transformer trick in oscillator form.
