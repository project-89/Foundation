# First-Principles Review: Long-Range Memory in an Oscillator Organism

## 1. What Limits the Depth?

Your three-part diagnosis is correct but incomplete. There are four limiting factors, not three, and their relative importance shifts with depth.

### 1a. Fast-band noise dominates the normalized reading — YES, and this is the proximate bottleneck

The divisive normalization over all 384 bells is the single most damaging design choice for long-range memory. Here's why quantitatively:

At depth 16 with the gate, the read weights amplify noise catastrophically. Rate-1 bells have w_r = 1; rate-1/243 bells have w_r = 0.0065. That's a 154× weight ratio, or ~24,000× power ratio per bell. There are 128 bells in the two fastest bands (rate 1 and 1/3), all carrying pure noise at depth 16. The normalization to unit length forces the signal into the denominator. Your own trace confirms this: 89% of the reading's power sits in bands that hold only noise.

This isn't subtle — it's an impedance mismatch. The read weights were designed for short-range memory (fast-loud, slow-soft), and they actively suppress the bands that carry long-range signal.

### 1b. Earlier contexts interfere in the slow bells — YES, and it's worse than it looks

At rate 1/243, the half-life is ~168 presentations. At depth 16 between trials, the previous trial's context has decayed by only exp(−16/243) ≈ 6%. After N trials, the slow bells contain a superposition of ~N contexts with nearly equal amplitudes. Your trace shows this: context home 8.1, others' max 10.2. The current context is literally quieter than the loudest ghost.

But here's what your diagnosis misses: **the current reading discards the phase of the complex oscillators**. Reading |z| throws away exactly the information that could separate these overlapping signals. Two contexts that struck at different times or with different slot phases have different complex values but potentially similar amplitudes. This is the fourth factor.

### 1c. Fixed-step rows can't learn a small share — YES, but it's downstream of 1a

The Lean bound (SNR ≈ 3s²/σ² at step 1/2) means the row needs the signal to be a non-negligible fraction of the reading. At 3.5% signal share, the row's SNR is capped at about 3 × 0.035² / σ² — hopelessly small. But this is a consequence of the noise-dominated reading, not an independent factor. Fix the reading and the rows might be adequate.

### 1d. The missing fourth factor: amplitude-only reading discards phase

The bells are complex oscillators. The phase encodes slot identity (which cue struck) and potentially timing (if the oscillators have nonzero natural frequency). By reading only |z|, the system collapses complex-valued information to a real positive scalar per bell, halving the information content and — critically — destroying the ability to separate overlapping signals by phase in the slow bands.

**Summary of depth limits by regime:**

| Depth | Primary bottleneck | Secondary |
|---|---|---|
| 2–8 | Works. Fast bells carry signal. | — |
| 8–16 | 1a: noise normalization drowns slow-band signal | 1c: rows can't find the signal |
| 16–64 | 1b: ghost contexts at similar amplitude | 1d: no phase separation |
| 64+ | Fundamental reach bound (linear in N oscillators) | Need more bells or cascades |

---

## 2. Physical Mechanisms for Longer Contexts

I'll evaluate each mechanism with an equation, a prediction for your trace numbers, and a test.

### 2A. Noise-gated reading — most cost-effective, test first

**Equation:**

```
a_i = w_{r,i} · max(|z_i| - m_i - κ · σ_i,  0)
â = a / ‖a‖
```

where σ_i is the running standard deviation of |z_i| (same time constant as m, ~100 presentations), and κ ≈ 2–3.

**Physics:** This is a threshold detector. A physical oscillator coupled to a readout channel only drives the channel when its amplitude exceeds thermal fluctuations. It's the most natural reading a physical substrate would have — sub-thermal oscillations don't couple to anything.

**Prediction for your trace at depth 16:**
- Rate-1 and rate-1/3 bands: all 128 bells read zero (noise below κσ). Their 89% power share vanishes.
- Rate-1/9 band: context home at 1.6, noise floor ~0.3, σ ≈ 0.3. At κ=3, threshold ≈ 1.2. Context home reads 0.4; most others read zero.
- Rate-1/27: context home at 3.2, threshold ~1.2. Reads 2.0. Others at 0.6 read zero. Others' max at 3.2 reads ~2.0 (interference survives).
- Rate-1/81 and 1/243: both signal and ghosts survive threshold, but fast-band noise eliminated.
- Context home's share of reading: from 3.5% → estimated 20–30%.
- Depth-16 accuracy prediction: from 0.25 → 0.5–0.7 (based on the thresholded decoding jumping to 0.89).

**Cheapest test:** Add the threshold. One parameter (κ). Run depth 16. Measure (a) context share of reading, (b) row match differential, (c) accuracy. ~10 lines of code.

### 2B. Band normalization — complementary to 2A

**Equation:**

```
For each rate band b:
  a_b = (|z_b| - m_b)       # per-bell in band b
  â_b = a_b / ‖a_b‖         # normalize within band
  
a = concat(α_1 · â_1, ..., α_6 · â_6)
```

where α_b are fixed band weights (start with α_b = 1/√6 for equal power contribution).

**Physics:** Each frequency band has its own gain control. This is divisive normalization within a frequency channel — exactly what auditory cortex does (and for the same reason: signals at different frequencies shouldn't compete for representational power).

**Prediction:** Each band contributes 1/6 of the reading's power. The 1/27 band, which gives 0.79 decoding accuracy alone, gets full representation instead of 3%. The combined reading should decode at ≥ 0.85 (weighted combination of the band-wise decoders).

**Cheapest test:** Replace global normalization with per-band normalization. Measure same metrics. ~15 lines of code.

**Key insight:** Band normalization and noise gating are complementary. Noise gating removes sub-thermal entries; band normalization prevents any single band from dominating. Use both.

### 2C. Phase-coherent (complex) reading — the most principled single change

**Equation:**

```
a_i = w_{r,i} · (z_i - m̃_i)       # complex-valued reading (m̃ is complex running mean)
â = a / ‖a‖                         # L2 normalize over complex vector
```

Rows become complex:
```
match_m = Re(W_m† · â)              # Hermitian inner product, real output for energy
W_m ← W_m + η · sign(reward) · â†  # conjugate delta rule
```

**Physics:** This is the most physically principled reading. In any oscillator substrate, one oscillator reads another by coupling — and coupling is phase-sensitive. Measuring only amplitude requires a rectifier, which is a nonlinear device that's MORE complex than direct coupling. The natural reading of a complex oscillator IS complex. You built complex oscillators and then threw away half the state.

**Prediction for your trace at depth 16:**

The 1/243 band has context home at amplitude 8.1 and others' max at 10.2. With amplitude reading, these are indistinguishable (both large). With phase reading, if they have distinct phases (they should — different slots have different oscillator phases), the complex row can project onto the context phase and reject the ghost:

- Best case: context home's complex projection is ~8.1, ghost's projection onto the wrong phase is ~0 (orthogonal). SNR jumps from 8.1/10.2 ≈ 0.8 to 8.1/noise ≈ 8.1/σ.
- Realistic case: phases aren't perfectly orthogonal but are distributed. With 8 context classes and random phases, the expected interference is reduced by √8 ≈ 2.8×.

The slow-band decoding (currently 0.79 for 1/27 alone) should jump to 0.9+ with phase information.

**Cheapest test:** Change the reading from |z| − m to z − m̃ (complex). Change rows to complex. Run depth 16. Also measure: compute the complex correlation between different contexts' bell patterns to verify phase separation exists.

**Why this is most principled:** The Hermitian coupling constraint already implies the system's energy depends on phase. The equilibrium propagation that learns the keys is phase-sensitive. The bells record phase. Only the reading discards it. This is an inconsistency in the architecture.

### 2D. Cascaded bells (Laplace memory / time cells)

**Equation:**

```
dz_k/dt = −γ_k · z_k + z_{k-1}    (k = 1, ..., K; z_0 = strike)
```

The k-th element's response to a unit strike at t=0 peaks at time t_k = (k−1)/γ_k with amplitude ∝ (γ_k · t_k)^{k-1} · exp(−γ_k · t_k) / (k−1)!.

To create time cells at delays τ_1, τ_2, ..., τ_K: set γ_k = (k−1)/τ_k.

**Physics:** This is a chain of coupled oscillators where each drives the next. The wave packet propagates down the chain, arriving at each element at a specific time. This is a physical delay line — it exists in any graded resonator chain (e.g., cochlea, neural delay lines).

**Prediction:** At depth 16, the cascade element tuned to τ = 16 would be at peak response, with amplitude comparable to the element tuned to τ = 1 at depth 1. No exponential decay. But dispersion causes temporal blurring: the peak width scales as √τ, so resolution degrades at long delays (power-law, not exponential).

**When to use:** This is the right mechanism for depth 64+, after the reading problems are fixed. It replaces the parallel-exponential bank with a temporal code that doesn't suffer from ghost accumulation (each delay is its own channel). But it's a bigger architectural change.

**Cheapest test:** Implement a 3-stage cascade at one rate (say, γ = 1/27, giving time cells at τ ≈ 0, 27, 54). Run depth 32. Compare the cascade's temporal coding with the parallel bells.

### 2E. Traveling waves in graded resonator chains

This is 2D in the limit of many cascade stages with weak coupling. The physics is right (wave propagation = memory in a spatial dimension), but the dispersion problem is severe: a wave packet in a discrete chain disperses as √(t/N), where N is the chain length. For depth 1000, you'd need a very long chain. I'd defer this to after cascaded bells are tested.

### 2F. Resonant reading (matched filter)

**Equation:**

```
a_i = (z_i - m̃_i) / σ_i²     # pre-whitened reading
```

This is the maximum-likelihood reading of a signal in Gaussian noise. Each bell's contribution is weighted inversely by its noise variance.

**Physics:** This is equivalent to coupling the readout to each bell through a conductance proportional to the bell's SNR. High-SNR bells (recently struck, slowly decaying) couple strongly; noisy bells decouple.

**Prediction:** The Wiener filter is optimal for linear readout. It subsumes noise gating (low-SNR bells contribute ~0) and partially subsumes band normalization (compensates for different noise levels across bands). Combined with complex reading (2C), this gives the matched filter — the theoretically optimal linear reader.

**Test:** Compute σ_i from the running statistics, divide the reading by σ_i², run depth 16.

### 2G. Inhibition between bells

Cross-slot inhibition within a rate band (winner-take-all among bells at the same rate) would select the strongest bell per rate. This is a nonlinear sharpening that's complementary to the linear mechanisms above.

**Equation:**
```
For each rate band b:
  z̃_b = softmax(|z_b| / T) ⊙ z_b    # T = temperature, ⊙ = elementwise
```

**Physics:** Lateral inhibition between oscillators at the same frequency. Well-known physical mechanism.

**Prediction:** In the 1/243 band, only the loudest bell survives. At depth 16, this might be the ghost (10.2) rather than the context (8.1). So inhibition alone is counterproductive in the slow bands. Phase-coherent reading must come first.

### My recommended order

1. **Complex reading (2C)** — most principled, fixes the deepest architectural inconsistency
2. **Noise gate (2A) + band normalization (2B)** — fixes the proximate bottleneck
3. **Pre-whitening (2F)** — optimal linear reading, subsumes 2A+2B
4. **Cascaded bells (2D)** — for depth 64+

Test 2C first, then 2A+2B, then combine. The combination of complex reading + noise gate + band normalization should unlock depth 16 and possibly depth 32. If it does, then the architecture's reach is limited by the oscillator count (384 bells → reach ~384/log(384) ≈ 65 by your theorem), and you need cascades or more bells for depth 64+.

---

## 3. How Should the Rows Learn a Sparse, Depth-Dependent Signal?

The row learning problem has two parts: (a) the signal is sparse and weak in the current reading, and (b) the fixed-step delta rule has bounded SNR.

**Part (a) goes away if you fix the reading.** With complex reading + noise gating + band normalization, the context's share of the reading jumps from 3.5% to an estimated 20–40%. At 30% signal share, the delta rule's SNR cap of 3s²/σ² ≈ 3 × 0.3²/σ² = 0.27/σ² is workable if σ is small (which it would be in a noise-gated reading).

**Part (b), the fundamental SNR cap, matters at very long depths.** Here are physical mechanisms:

### 3a. Eligibility-modulated learning

**Equation:**
```
e_m(t) = λ · e_m(t−1) + â(t) · I[m won at t]     # eligibility trace
W_m ← W_m + η · sign(reward) · e_m                 # update from trace
```

where λ ∈ (0.9, 0.99) is the trace decay.

**Physics:** The eligibility trace is a slow chemical signal (like a calcium transient) that marks recently-active synapses as eligible for modification. When reward arrives, only eligible synapses update. This is STDP + neuromodulation.

**Prediction:** The trace bridges the delay between the context reading (at depth 0) and the reward (at depth D). The row learns to associate the context reading with the eventual outcome. The effective learning rate is η · λ^D, which decays exponentially — not great for very long depths.

### 3b. Multi-timescale step sizes per band

**Equation:**
```
W_m[band b] ← W_m[band b] + η_b · sign(reward) · â_b
```

where η_b scales inversely with the band's rate: slow bands get larger learning rates because they change slowly (fewer effective updates).

For example: η_b ∝ 1/γ_b. Rate-1/243 bells get 243× larger step size than rate-1 bells.

**Physics:** The learning rate matches the signal's timescale. A slowly-changing bell needs a larger step per update because there are fewer opportunities to learn from it before it decays. This is a form of impedance matching between the signal dynamics and the learning dynamics.

**Prediction:** The row weights for slow bands converge faster, matching the available SNR in each band. The overall SNR is limited by the worst band (which is now the fast band with small signal, not the slow band with small step).

### 3c. Sparse row representation

If the reading is noise-gated, only k ≪ 384 entries are nonzero. The row's effective dimension is k, not 384. The fixed-step delta rule's SNR in a k-dimensional space is 3s²/σ² per component, and with k active components, the total SNR is k × 3s²/σ². This scales favorably with sparsity.

**This is the simplest path:** fix the reading to be sparse, and the rows learn naturally.

### My recommendation: Fix the reading first (§2). If rows still struggle, add band-specific learning rates (3b). Eligibility traces (3a) only if the task requires true credit assignment across the delay (which the current task doesn't, because the bank carries the signal — the rows just need to read it).

---

## 4. Scaling to Millions of Oscillators with Power-Law Memory

### Computational cost

The dominant cost per presentation is the row matches: O(M × B), where M = number of slots and B = number of bells.

With 10⁶ slots × 14 rate bands × 10⁶ bells, the naive cost is 10¹². That's infeasible.

**Sparsity is the key.** With noise-gated reading, only k_active bells contribute. The row match becomes O(M × k_active). If k_active ~ √B ≈ 1000, the cost is 10⁶ × 10³ = 10⁹ per presentation. At ~10⁹ FLOPS per modern GPU, that's ~1 second per presentation. Not great but feasible for simulation.

**Better: hierarchical grouping.** Partition the M slots into G groups of size M/G. Each group has its own bells. A slot's row reads only its group's bells plus a shared "long-range" bus of slow bells.

```
Row dimension per slot = (M/G) × R_local + N_bus
```

With G = 1000 groups of 1000 slots, R_local = 6 fast rates, N_bus = 8000 slow bells (8 slow rates × 1000 representative bells):

```
Row dimension = 1000 × 6 + 8000 = 14,000
Match cost per presentation = 10⁶ × 14,000 = 1.4 × 10¹⁰
```

Still large but parallelizable across groups (each group's matches are independent).

### Power-law memory

Log-spaced rates with R rates give exponential coverage: D_max ≈ base^R. For base = 3 (your current spacing) and R rates:

| R | D_max |
|---|---|
| 6 | 729 |
| 10 | 59,049 |
| 14 | 4,782,969 |

So 14 rate bands with base-3 spacing cover depth ~5 million. Each rate band needs enough bells to carry the signals at that timescale.

The reach theorem (reach ≤ O(N), with crowding removed reach ≈ N/log N) means: for depth D, you need ~D log D oscillators. For D = 10⁶, that's ~2 × 10⁷ oscillators. This is "tens of millions," achievable on a modern GPU as complex number arrays.

### Implementation on ordinary hardware

Each bell is a complex number: 16 bytes (two doubles). 2 × 10⁷ bells = 320 MB. The rows, if sparse, store only active entries: with 10⁶ slots × 100 active weights × 16 bytes = 1.6 GB. Total memory: ~2 GB. Fits on a laptop.

The per-presentation compute, with sparse reading: 10⁶ slots × 100 active bells × 2 (multiply-add) = 2 × 10⁸ FLOPS. At 10¹⁰ FLOPS (one CPU core), that's 20ms per presentation. 50 presentations per second. Feasible.

**Prediction:** Millions of oscillators with power-law memory is achievable on a single GPU, provided the reading is sparse (noise-gated). The bottleneck shifts from memory to row learning (convergence of 10⁶ row vectors in sparse 100-dimensional space).

---

## 5. The Gate's Revision Failure

### The mechanism

The gate conducts 1 − T[prev, m]. When a transition prev → m is predictable, T is high and the channel closes. The slot m doesn't strike its bells.

### Why revision fails

The failure mode is a positive feedback loop:

1. **Before the rule change:** Cue → old answer (slot A). T[filler_last, A] is high → A's channel is closed → A's bells are silent.

2. **Rule changes.** A fails. Sibling B is recruited.

3. **B starts winning.** B's channel is initially open (T[filler_last, B] is low). B strikes its bells. B learns the new answer. All good so far.

4. **B becomes predictable.** After a few successes, T[filler_last, B] rises (learning rate 0.2 → after 5 successes, T ≈ 1 − 0.8⁵ ≈ 0.67). B's channel closes to 0.33. B's bell strikes weaken.

5. **The frozen test:** Bank is set to mean (neutralized). The WTA is determined by key match + row bias. Both A and B match the cue. A has deeply entrenched key couplings from extensive pre-change training. B has 7–10 trials of key training. A's key may still be stronger.

6. **Why "more practice does not mend it":** During continued practice, B keeps winning (the bank, when not frozen, disambiguates). But B's gate keeps closing (T stays high because the transition IS predictable). B's bells remain silent. The bank carries little information about B. The row learning for B gets weak signal. The key differential between A and B barely changes.

### The core bug

The gate treats all predictable transitions equally, regardless of whether the slot's bank representation is mature. **A slot whose bells have never rung loudly in the bank should not have its channel closed, even if its predecessor is predictable.** The gate is optimizing for one objective (suppress redundant strikes) at the expense of another (establish bank representations for new slots).

### Concrete fix

**Option 1: Surprise-gated opening.** On a failure (or on a sibling recruitment), force the channel open for N presentations regardless of T:

```
gate_m = max(1 - T[prev, m],  surprise_m)
surprise_m decays at rate 0.2 per presentation, reset to 1.0 on failure
```

**Option 2: Maturity-gated closing.** Scale the gate by the slot's bank "confidence" — how much energy its bells hold:

```
maturity_m = Σ_k |z_{m,k}|² / (ceiling²)     # fraction of ceiling energy across bells
gate_m = 1 - T[prev, m] · maturity_m
```

New slots have maturity ≈ 0 → gate stays open. Mature slots with maturity ≈ 1 → gate closes as T rises.

**Option 3: Outcome-conditional gating.** The gate closes only when the successor AND the outcome are both predicted:

```
T[prev, m, outcome] learned at rate 0.2
gate_m = 1 - T[prev, m, success]     # only gate on predicted successes
```

Failures always leave the channel open, allowing the bank to update with the error signal.

**Prediction:** Option 2 is most physical (the maturity is just the bell energy, already computed) and most targeted (it fixes the specific problem without introducing new state). The frozen test should recover to ~1.0 once B's bells have been struck enough to build a strong bank representation.

**Cheapest test:** Implement Option 2 (one line: multiply T by maturity). Rerun the revision test on 4 seeds.

---

## 6. Likely False Negatives and False Positives

### False negatives (things that might work but appear to fail)

**1. Depth 16 is within reach — the architecture isn't the problem, the reading is.**

Your own thresholded decoding at depth 16 gives 0.89 accuracy. The signal is present in the bank. The reading just can't deliver it to the rows. This is the most important false negative: **the conclusion "depth 16 doesn't work" should be "depth 16 doesn't work with the current reading."**

I'd bet with complex reading + noise gating + band normalization, depth 16 reaches 0.80+ accuracy. The current 0.25 is a false negative for the architecture.

**2. Averaging rows (step 1/n) might work once the reading is stable.**

You note that averaging rows failed because "the sibling search keeps moving their targets." But the sibling search is driven by context mismatch, which is noisy when the reading is noisy. With a clean reading, the sibling boundaries stabilize, and averaging rows might converge. Worth retesting after the reading fix.

**3. Twelve rate bands (rather than six) might help more than it appeared.**

If you doubled the bells to 12 rates without fixing the reading, you added 384 more bells — half of which are in fast bands that contribute only noise. The noise floor got worse, offsetting the additional slow-band signal. Doubling bells should be retested after the reading fix.

### False positives (things that might be working for the wrong reason)

**1. The depth-8 success might be fragile.**

At depth 8, the signal lives primarily in the rate-1/3 and rate-1/9 bands (exp(−8/3) ≈ 0.07, exp(−8/9) ≈ 0.41). These bands still have relatively high read weights (0.45, 0.17). The system works because these bands' amplitudes are above the noise floor AND the read weights are high enough. This is a narrow operating regime. A slightly different noise level or task structure might break it.

**2. The filler structure is making the task easier than general context-dependence.**

"The fillers are the same items in the same order on every trial, each with its own rewarded action." This means the filler sequence is perfectly predictable. The write gate exploits this perfectly (all fillers' channels close). In a task with variable fillers, the gate can't learn the transitions, and the fillers would strike the bells, crowding the reading. The write gate's 4× speedup and the depth-8 success may be partly specific to deterministic filler sequences.

**Test for this:** Run the same depth-8 task with randomized filler ORDER (same items, shuffled per trial). If accuracy drops substantially, the system is relying on the deterministic structure, not general context memory.

**3. The null controls prove necessity but not sufficiency.**

SHUFFLED and FROZEN nulls show that the bank is necessary (accuracy drops to chance without it). But they don't show that the bank-row mechanism is the correct way to use the bank. An alternative reader (e.g., a nearest-neighbor classifier on the bank state) might far outperform the rows. If so, the bottleneck is the row mechanism, not the bank.

**Test:** At depth 8 and 16, compute the accuracy of a nearest-neighbor classifier on the raw bank state (or on the noise-gated reading). Compare with the row-based accuracy. If the classifier is much better, the rows are the bottleneck, not the bank.

---

## Summary: The Three Moves That Matter Most

1. **Read the phase.** You built complex oscillators and read only their amplitude. Switch to complex-valued reading and complex rows. This is the most principled single change — it aligns the reading with the Hermitian energy structure, doubles the information, and enables phase-based separation of overlapping contexts in slow bells.

2. **Stop normalizing noise into the signal.** Either gate below thermal (cheapest), normalize per band (cleanest), or pre-whiten (optimal). The current global normalization provably kills any signal that lives in the slow bands.

3. **Let new memories ring before gating them.** The write gate's revision failure is caused by gating slots before they've established a bank representation. Scale the gate by the slot's bell energy (maturity). This preserves the gate's benefits (suppressing redundant strikes) while allowing new slots to write.

These three changes are orthogonal, physically motivated, and testable independently. Together, they should extend the operating range from depth 8 to depth 32–64 without architectural changes. For depth 100+, cascaded bells (Laplace memory) become necessary, but that's the next stage — not tonight's.
