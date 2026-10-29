Looking at this from first principles, I'll work through the core problem and potential solutions.

## 1. Diagnosis

**Why per-register rows cannot share**: The bank encodes *which registers fired*, not *what kind of context it was*. When target A learns that contexts {2, 6, 10} belong together, this knowledge lives in the rows of A's registers—correlations between "my success" and "those other registers' bells." But target B has different registers serving the same context cues, so B's bank reading after context 2 shares nothing with A's reading after context 2. The bell traces are register-indexed, not context-indexed.

**The minimal missing ingredient**: A representation of context *type* that exists independently of which cue is being served. Currently, context identity is distributed across the rows of registers that have learned it—but rows are private to each register. What's needed is either:
- A shared state layer (explicit context representation), or  
- A dynamic that makes bells correlate across registers serving the same context class (so the bank itself becomes context-typed)

I believe the missing thing is **representation**: there is no substrate element that says "this is a class-2 context" in a way all registers can read.

## 2. Mechanisms (ranked)

### Rank 1: Context Templates (a state layer)

**Physical form**: Add 4–8 "template" oscillators—bistable like registers, but with no mouth couplings. They compete among themselves to represent the current context. Each has:
- A key (couplings from senses), learned Hebbian
- Bells that are visible to ALL target registers' rows

Unlike target registers, templates are not cue-specific. They must cluster across cues. The clustering rule: when context cue C lights template T, and the subsequent target trial succeeds, strengthen C→T; on failure, weaken it and try another template next time. Over training, contexts leading to the same target actions converge to the same template.

**Why it gives transfer**: Target B's rows learn from template bells, not register bells. When B encounters context 6 for the first time, template T (which target A already trained into class-2) lights and produces a bell pattern B has seen from contexts 2 and 10 (B's training set). B's registers already know "when T's bells look like this, class-2 answer works."

**Predictions**:
- Shared world: B held-out should approach A's accuracy (0.85+) once templates cluster. Early in training, while templates are still sorting, B held-out may be near chance.
- Control world: B held-out below chance. Templates cluster by A's classes; B's true classes contradict this; carrying over A's template assignments actively hurts.

**How it could fail**:
- Templates might not cluster by outcome-equivalence if the Hebbian key signal is stronger than the reward signal. Context cues with different phases would then split to different templates even when outcomes match.
- If templates are too few, contexts collapse; too many, they stay localist.

**Cheapest test**: Add 4 template oscillators. After training target A alone, freeze the templates and train B. If B held-out jumps from ~0.30 to ~0.70+, templates are carrying context classes. Measure template purity (do templates sort by mod-4 class?).

---

### Rank 2: Bell Coupling Through Key Similarity (resonance-based)

**Physical form**: Add lateral couplings *between bells* of different registers, gated by key similarity. If registers R and S have similar keys (their couplings from senses overlap), their bells should ring together—when R's bells move, S's bells move sympathetically, proportional to key overlap.

Implementation: Compute key similarity once (after keys stabilize) or continuously with slow adaptation. For each pair, set a weak coupling between their bell chains.

**Why it gives transfer**: Context cue 2 lights register R (for context cues) and later register M (for target A). If context cue 6 lights registers with similar keys to R (because phase patterns in the same class share structure—a big if), their bells sympathetically excite R's bells. Over time, the bank reading after context 2 and context 6 converge because their bell networks overlap.

This is closer to "the substrate continually rings" and "vibrations awaken sympathetic things."

**Predictions**:
- Shared world: Moderate transfer (B held-out 0.5–0.7). Depends on whether context cues of the same class actually have similar keys.
- Control world: Near chance or slightly below. The sympathetic ringing follows key similarity, which (if it exists) would be aligned with A's classes, not B's.

**How it could fail**:
- Context cues within a class are described as "random, unrelated phase patterns." If there is no key similarity, this mechanism is inert.
- If bell coupling is too strong, it causes awakening-like collapse—bells ring everywhere, losing discriminability.

**Cheapest test**: Measure key similarity (dot product of sensory couplings) between context cue pairs. If same-class pairs are not more similar than different-class pairs, this mechanism cannot work. If they are, try adding bell coupling and measure transfer.

---

### Rank 3: Reward-Broadcast Template Assignment (a learning rule)

**Physical form**: A global broadcast signal at reward time that carries the reward AND the current context's phase signature (or a hash of which oscillators were most active). All registers receive this broadcast. Each register maintains a small set of "template slots" (perhaps just 4 scalars, one per class), updated by a delta rule: on reward, the slot whose prior value is closest to the broadcast hash is nudged toward it.

Over time, each register develops a mapping: "when the broadcast looks like X, I should use answer-slot-1." The template slots are shared across all registers because they all receive the same broadcast.

**Why it gives transfer**: Target B's registers hear the same broadcasts that trained target A's registers. Even before B encounters context 6, B's template slots have been shaped by A's experiences in context 6.

**Predictions**:
- Shared world: Strong transfer (0.8+), as direct as templates can be.
- Control world: Below chance, because the broadcast template assignment follows A's class structure.

**How it could fail**:
- "Phase signature at reward time" is ambiguous—what exactly is broadcast? If it's just the sensory phase, context cues of the same class have unrelated phases, so the hash doesn't cluster them.
- This requires a global broadcast of phase information, which may violate the "physics-first" constraint (the broadcast is digital unless there's a way to encode it in a carrier oscillator).

**Cheapest test**: After training, check whether registers have consistent template-slot associations across cues. Inspect what "broadcast" would need to look like to make this work.

---

## 3. The Puzzle: Why Partial Transfer Already?

The sibling search shows B held-out above the control on every seed, with one control seed below chance (the signature of carrying A's classes where they hurt).

**Hypothesis I would trace first**: The sibling recruitment dynamics create indirect bell correlations.

When target A fails in context 6 (after having succeeded in contexts 2, 10), the sibling search recruits a new register. But the *original* register's bells are still ringing at that moment. If contexts {2, 6, 10} all trigger recruitment from the same original register (because they belong to A's class-2), the recruited siblings all have correlated bell traces—they were born when the same "parent" bells were ringing.

Now target B arrives. B's rows learn from the bank, which includes these sibling bells. Even though B has never seen context 6, the bells of A's class-2 siblings are somewhat correlated with the bells B saw during contexts 2 and 10. B's rows may weakly learn "when these bells are active, class-2 answer works."

**How to trace it**:
1. After training A, examine the bell correlation matrix across A's registers. Are registers serving the same context class more correlated in their recent bells than registers serving different classes?
2. Perturb the sibling search to randomize which register recruits (rather than the confident-but-failed one). If transfer disappears, the "parent's bells at recruitment" hypothesis is supported.
3. Check whether the control-below-chance seed had particularly strong bell correlations that then misled B (correlations aligned with A's classes, which contradict B's).

---

## 4. Scale

At hundreds of contexts and cues, the current system scales as O(cues × contexts) registers, each with O(registers × bells_per_register) row weights. This is roughly cubic.

**What makes transformers scale**:
- *Shared weights*: Every position uses the same query/key/value projections.
- *Attention as content-addressing*: The query (current context) matches against keys (stored patterns) to retrieve values (actions/biases). The keys and values are reused across queries.

**The analog in this substrate**:

Replace per-register rows with a small set of *context heads* (like attention heads). Each head has:
- One shared row (couplings from the bank) that all registers read through
- A "head activation" computed as the dot product of the current bank reading and the head's row

Registers don't have private rows. Instead, each register has 4–8 scalars (one per head) saying "when head H is active, my gain should be X." These are cheap to learn—just O(heads) parameters per register instead of O(bank_size).

**What this looks like at scale**:
- 4 heads, each with ~500 bells-worth of row weights: 2000 parameters, shared
- 1000 registers × 4 head-couplings each: 4000 parameters, specialized
- Total: O(heads × bells) + O(registers × heads), roughly linear in each dimension

This is the transformer insight: factor the O(registers × bells) matrix into O(registers × heads) × O(heads × bells). The heads learn *what dimensions of context matter*; the registers learn *how to respond to each head's activation*.

**Relation to attention**: The heads are like attention keys (patterns in the bank). The current bank reading is like a query. The head activations are like attention weights. The registers' head-couplings are like values. The system computes a context-dependent gain modulation by matching the query (what's ringing now) against learned keys (what contexts exist) and applying learned values (how to respond).

---

## Uncertainty and Caveats

I am uncertain whether:
- Context cues of the same class have ANY shared structure in their phase patterns. If not, mechanisms relying on key similarity (Rank 2) are dead on arrival.
- The "templates must cluster by outcome-equivalence" dynamics (Rank 1) can be made stable in continuous oscillator physics. The failure of awakening is a warning that adding cross-register interactions can swamp the signals rows need.
- The sibling search's partial transfer is a reliable effect or noise. The numbers (+0.17, +0.13, +0.09, +0.05 in one arm; +0.10 to +0.30 difference in another) are small relative to the variability. I would want more seeds before building a theory on it.

The overall framing seems right to me: this is an acquired-equivalence / task-state-abstraction problem, and the substrate needs either explicit shared representations or implicit correlational structure that serves the same function.
