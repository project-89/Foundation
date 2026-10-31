This is a scientific review, not a build task, so I'll answer the six questions directly from the physics rather than run the code‑planning workflow — there's nothing to implement or edit, and the deliverable is the analysis itself.

---

# Review: long‑range memory in the oscillator organism

## Framing claim

The decoding table is the most important number in the brief and it should reframe everything else: at depth 16 the context is **89% linearly decodable** from the reading once you zero sub‑threshold entries. The information is *in the bank*. The organism cannot *use* it. So the depth limit is a **readout and normalization failure, not a memory‑capacity failure.** Almost every downstream conclusion should be re‑read in that light.

---

## Q1 — What limits depth? Is the diagnosis right and complete?

The three parts are all real, but they are not co‑equal, and one is mis‑stated.

**(a) Idle‑bell thermal noise dominates the normalized reading — binding, but the real culprit is *global* normalization.** The decode jumps 0.44 → 0.89 purely from thresholding; 89% of unit power sits in the two fast bands that hold only noise. The error is not "noise exists," it is that **divisive normalization over all 384 bells spends the unit budget on noise**. After normalization the signal subspace has norm² ≈ 0.11, so signal amplitude ≈ 0.33 before the row ever sees it. Global normalization is the single most damaging choice in the pipeline.

**(b) Earlier contexts interfere in the slow bells — real, but under‑diagnosed.** The deeper statement is: **an exponential‑kernel bank is a Laplace transform, not a delay line.** A bell slow enough to still ring at lag 16 (1/243) necessarily also rings from lags 33, 50, … so it holds a *running average of recurring context*, not "the context 16 back." There is no mechanism anywhere in the architecture to read a *specific lag*. That is why single bands decode (0.74–0.79) better than the whole reading (0.44): the naïve linear row cannot perform the (ill‑conditioned, sign‑alternating) inverse‑Laplace combination across rates that would localize in time. This also predicts the architecture will fail even earlier once K grows or two lags must be told apart — the current task is forgiving because contexts separate by slow‑band *signature*, not by *time*.

**(c) Fixed‑step rows cannot learn a small share — real but secondary.** Note the oracle decoder (leave‑one‑out nearest‑mean = an essentially optimal linear readout) *also* gets only 0.44 on the whole reading. **No row rule beats ~0.44 until the reading is fixed.** So (c) cannot be the binding constraint; it compounds (a). Fix the input and the capped‑SNR delta rule has a fighting chance.

**Missing fourth candidate — the running‑mean subtraction may be eating the signal.** The reading uses `|z| − m` with `m` a 100‑presentation average. At depth 16 the context recurs every ~17 presentations, so over 100 presentations `m` has *learned the periodic context* and subtracts it back out. This could be silently cancelling exactly the slow‑bell signal you depend on, and it worsens monotonically with depth (at depth 2 the period is ~3 and the subtraction is harmless). This is cheap to check and could be a dominant, unlisted limiter.

**Verdict:** diagnosis correct in its parts, but mis‑weighted. Binding order is (a, specifically *global* normalization) ≫ (b, re‑stated as *no lag readout*) > (c). Add the running‑mean‑cancellation candidate.

---

## Q2 — Mechanisms to carry context across 16 / 64 / 1000 and *use* it

Split the need into **preserve** (against noise + crowding) and **localize** (read a specific lag). Ranked by principle:

**Most principled (structural): cascaded / graded resonator chain = gamma‑kernel "time cells" = discrete inverse‑Laplace.** A single exponential `e^{−λt}` is one Laplace node. A chain where each bell drives the next gives a gamma kernel

$$g_n(t)=\frac{\lambda^n t^{\,n-1}}{(n-1)!}e^{-\lambda t},\quad \text{peaked at } t^\star=(n-1)/\lambda,$$

i.e. a unit *tuned to a lag*. Equivalently (Shankar–Howard TILT), hold the Laplace transform across your log‑spaced `λ`'s and apply the Post inversion — a **fixed finite difference across neighbouring rates** — to get a bump in real time:

$$\hat f(t)\ \propto\ \frac{(-1)^k}{k!}\,s^{k+1}\,\frac{d^k F(s)}{ds^k}\Big|_{s=k/t}.$$

In your hardware that is just a banded, sign‑alternating linear combination of adjacent bells — one extra coupling layer, physical, and it is *the same object* as "traveling waves in a graded chain" (a dispersive chain carries a wavepacket whose position encodes elapsed time). It directly supplies the missing localization, and with **log‑spaced rates weighted `w_r ∝ λ`** its envelope is `∫ λe^{−λt} d(log λ) ∝ 1/t` — power‑law memory *by construction*. (Your `w_r` schedule, ≈ 1/3 per step ≈ `λ`, is already approximately this. That looks intentional and correct; confirm the exponent.)
*Predicts for the trace:* a time‑cell readout combining adjacent rates reaches the thresholded 0.89 using a **fixed physical operator** instead of the leave‑one‑out oracle, and separates "context 16 back" from "33 back" because their gamma bumps sit at different rate‑space positions even when raw amplitudes crowd (8.1 vs 3.0). This is the fix for (b).

**Immediate wins (cheap, fix (a)): rectify above thermal + per‑band normalization + lateral inhibition across rates.**
$$a_r = w_r\,\mathrm{relu}\!\big(|z|-m-c\sigma_r\big),\qquad \hat a^{(\text{band})}=\frac{a^{(\text{band})}}{\|a^{(\text{band})}\|}.$$
Rectifying at the noise floor is physically just a loss channel with a threshold (every real detector has one); per‑band normalization is within‑population shunting inhibition. Lateral inhibition between adjacent rates *is* an approximate surround/finite‑difference → a poor‑man's time cell.
*Predicts:* whole‑reading decode 0.44 → ~0.89 immediately; the 70%/19% noise bands stop stealing the budget. **Cheapest test in the whole brief.**

**Under‑used free channel: phase‑coherent reading against a broadcast clock.** You read `|z|` and throw phase away, yet a damped oscillator's phase at readout is `φ₀ + ω·(elapsed time)` — **phase directly encodes lag (mod 2π).** Demodulating `z·e^{−iωt}` against a broadcast reference (allowed) gives a timing channel orthogonal to amplitude and immune to amplitude crowding.
*Cheapest test, and do it first because it costs nothing:* in the existing exact sim, decode context from the complex `z` (phase included) instead of `|z|`. If phase‑decode ≫ amplitude‑decode at depth 16, a large channel is being discarded.

**Ranking:** time‑cell cascade (structural root fix) > rectify+per‑band‑norm (immediate, cheapest) ≈ phase reading (free to test, possibly large). Inhibition‑between‑bells is subsumed as the cheap implementation of both normalization and the finite‑difference.

---

## Q3 — How should the rows read a sparse, depth‑dependent signal across long gaps, physically?

Two moves.

**1. Fix the input first (Q2), then the delta rule is reading a sparse, high‑SNR vector** — most entries zero, only struck/above‑threshold bells nonzero. Sparse input → stable sparse weights, and the credit‑assignment problem is already solved: **the bank *is* the eligibility trace.** Reward arrives at the target; the onset reading already carries the lagged context, so the local delta update at target onset is correct — no backprop‑through‑time needed. Keep that; it is the architecture's best feature.

**2. Beat the fixed‑step SNR cap with a two‑timescale (consolidating) synapse — the Benna–Fusi cascade, which is literally the bell cascade applied to the weights:**
$$w^{\text{fast}} \mathrel{+}= \eta(\text{target}-\text{match})\,a,\qquad w^{\text{slow}} \mathrel{+}= \varepsilon\,(w^{\text{fast}}-w^{\text{slow}}),\qquad \text{match}=w^{\text{slow}}\!\cdot a.$$
`w^slow` averages over ~1/ε trials (defeats the `~3s²/σ²` cap because the effective averaging window is no longer frozen at step ½) while `w^fast` still tracks fast. The reason naïve `1/n` averaging failed — sibling search moves the target — is handled correctly here: a genuine context change **recruits a new sibling** (a fresh slow variable), rather than corrupting an existing average. Note this means *the Lean "averaging fails" result is likely a false negative about averaging per se* (see Q6).
*Predicts:* target‑home row match climbs from +0.10 toward the +1.1 of the best competitor; depth‑8 recovers to depth‑4 levels; depth‑16 crosses above chance.
*Cheapest test:* two‑stage. (i) Swap in the rectified per‑band‑normalized reading and retrain with the **existing** delta rule — isolates "input vs rule." (ii) Then add `w^slow`. Compare row‑match trajectories and accuracy.

---

## Q4 — Scaling to millions of oscillators while staying power‑law in time

Three separate resource axes — don't conflate them:

- **Time range is cheap (logarithmic).** Covering lags 1…T with power‑law memory needs **O(log T) rates per slot**, not O(T), because the rates are geometric. T = 1000 needs ~8–9 rates (you have 6, reaching ~243; add 1/729, 1/2187). The brief's own result — "doubling the bells doesn't help at depth 16" — *confirms* the bottleneck is not bell count but the transform (more exponentials ≠ localization). This is strong evidence against spending oscillators on depth.
- **Oscillators buy noise margin and breadth, scaling with √population.** The Lean `N/log N` reach is a noise‑limited statement: copies/populations average thermal noise (SNR ∝ √N). So millions of oscillators = SNR headroom and many contexts/slots, *not* more depth. Budget `N ∝ 1/(\text{signal share})²` per context.
- **Hardware cost is dominated by the rows, and sparsity rescues it.** Each bell is one complex multiply‑add per presentation — a million is megaflops, trivially parallel. The dense `W_m·a` is the expense; with the **rectified sparse** reading, evaluate rows over the *active set only* (O(active), not O(total)), and keep the time‑cell transform **banded** (nearest‑rate, O(bells)). Sparsity + banding is what makes it scale.

Overall resource law: `~ K (contexts) × SNR‑need × log T` — roughly linear, fully parallel. Power‑law memory itself is free once `w_r ∝ λ` with log‑spaced `λ` (which you approximately have).

---

## Q5 — Best hypothesis for the gate's revision failure

**The gate suppresses the very strikes that would rewrite the changed association — "expectation suppression" conflates predictable *occurrence* with *nothing to learn*.**

The channel conducts `1 − T[prev,m]`. The successor *identity* is unchanged by a rule revision (the same cue still follows; only its rewarded *action* changed), so after the first few trials `T[prev,m]` stays high and the cue's strike stays gated near zero. Consequences, each matching the data:

- **Online learning still works (0001111111):** the slot wins the race and its *answer coupling* (key→output) learns the new action directly. No bank write needed.
- **Frozen test returns the OLD rule (0.50):** the frozen/shuffled test relies on what was *written into the bank*. Because the strike was suppressed, the new association was never written to the slow bells — the bank still holds the pre‑revision context. Exactly 0.50 (= old rule), not noise, points to a write‑suppression mechanism, not variance.
- **More practice doesn't mend it:** the gate keeps suppressing forever.
- **Excluding self‑succession doesn't help (0.33):** the suppression is cross‑item (predict next from prev), not self.

**Fix (physical, a broadcast):** re‑open the gate on *outcome* surprise, not just occurrence surprise. Conduct `max(1 − T, RPE)` where RPE is a global reward‑prediction‑error neuromodulatory broadcast — a miss forces a strike regardless of how predictable the occurrence was. The speedup and the bug are the *same coin* (the gate accelerates by not writing the predictable), so the fix must decouple "predictable occurrence" from "settled outcome."
*Predicts:* frozen test recovers to 1.00 after revision while the 4× training speedup survives.
*Cheapest test:* log the changed cue's strike amplitude across the 10 revision trials — hypothesis says it collapses to ~0 by ~trial 4 even as online accuracy hits 1.0, and the cue's slow‑bell content never updates.

---

## Q6 — Likely false negatives / false positives

**Biggest false negative — "depth 16/32: nothing learns."** This is false about the *substrate*. 89% of the context is linearly recoverable at depth 16; the bank carries it, the organism just can't read it. Reported as "the oscillator memory can't reach depth 16" it would be wrong and could trigger abandoning a working substrate. The "doubling bells doesn't help" test probed the wrong axis (capacity, not localization) and reinforces the false conclusion.

**Second false negative — "averaging rows (1/n) failed."** It failed *because it was coupled to a moving sibling target*, which is a property of that coupling, not of averaging. A two‑timescale consolidating row (Q3) averages without a hard `1/n` schedule and survives target moves. The blanket "averaging fails" is likely false.

**Biggest false positive — "the write gate is a good mechanism / 4× faster."** The revision failure shows a latent correctness bug intrinsic to the same mechanism that produces the speedup. "The gate works" is a false positive unless reported together with the revision bug; they are inseparable until RPE‑gating is added.

**Measurement caveat (possible false result in the trace itself):** the `|z| − m`, tc=100 running‑mean subtraction may be cancelling the *recurring* context at large depth. The reported slow‑bell contrast (8.1 vs 3.0) is post‑subtraction and may understate raw signal — or the subtraction may be creating an apparent "crowding" that is really self‑cancellation. Check raw `|z|` vs mean‑subtracted before trusting (b)'s magnitude.

**Reassuring true positive:** the nulls near 0.25 at depths where accuracy is high (2–4) correctly confirm the bank is essential there. Keep reporting nulls *at high‑accuracy depths*, not only at depth 8 where real accuracy (0.52) is itself close to chance.

---

## Single cheapest decisive experiment

Before any mechanism change, run three zero‑cost probes in the existing exact sim at depth 16:
1. decode context from **complex `z`** (phase) vs `|z|` — tests the free phase channel;
2. decode from **rectified, per‑band‑normalized** reading with the existing rows — isolates input vs row rule (predict ≈0.89 vs 0.44);
3. plot raw `|z|` vs `m` for the context‑home slow bells — tests the running‑mean‑cancellation caveat.

If (2) lands near 0.89 with the *existing* delta rule, the entire depth wall is a normalization bug, and the time‑cell cascade + two‑timescale rows become the clean path to 64 and 1000.
