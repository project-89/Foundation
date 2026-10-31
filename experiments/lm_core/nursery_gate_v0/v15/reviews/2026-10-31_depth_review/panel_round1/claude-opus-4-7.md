I'll answer in chat — this is a review, not a code-change, so plan-mode's restrictions don't need a plan file.

One frame before the six answers: the organism's physics wants **sparse, lag-cascaded, phase-coherent** memory (that's what a chain of complex oscillators with Hermitian coupling gives you for free), and the current reading is **dense, parallel, magnitude-only**. Every depth problem you see is a version of that mismatch.

---

**Q1 — What limits depth**

Your three-part diagnosis is correct. It is also incomplete.

Thermal-noise dominance is sharp. If each bell sits at Langevin equilibrium ⟨|z|²⟩ = T/γ and w_r scales as γ (your table does, to within a factor), each bell contributes ≈ w_r²·T/γ ≈ T to pre-normalization noise power — 384·T total. The signal in bell 1/243 struck at amplitude A, read 16 presentations later, has power (w_r · A · e^(−16/243))² ≈ (0.0065·0.94)² ≈ 4×10⁻⁵. Divisive normalization against 384·T is why the per-band decode (0.74–0.89) crushes the whole-reading decode (0.44).

Slow-bell interference has an energy side and a phase side. For K=8 contexts hitting a slot at random times with amplitude A, bell 1/243 accumulates ≈ A²·243/(2K) ≈ 15·A² of expected energy per slot. But the K drivers' phases differ, so the sum is *coherent in ℂ* — reading |z| discards exactly the dephasing that would separate them. Your "context-home 8.1 vs others' mean 3.0" at 1/243 is consistent with one coherent recent strike vs K² partially-dephased strikes read through magnitude.

Capped-row-SNR (c) is the real wall. With η=1/2 the row has OU-fluctuation variance ∝ η; to learn s/σ ≈ 0.1 (depth-16's slow-band share) you need η ≤ 0.01, which is slower than sibling target drift.

Missing from the diagnosis:

- **(d) Magnitude-only readout.** You throw away half the readout dimension (768 → 384 real) and the entire inter-context dephasing advantage.
- **(e) The baseline m with τ=100.** For the 1/27 bell (τ=27 ≪ 100), m averages over a window that *includes* the signal, so |z|−m underweights retained context. Your 1/27 decode of 0.79 is probably well below its intrinsic content.
- **(f) Noise-against-noise normalization.** 70%+19% of reading power is pure noise in the two fastest bands; divisive normalization shrinks the slow-band signal to √0.11·|s| ≈ 0.33|s| before the row even sees it. No new physics needed to fix.

---

**Q2 — Mechanisms, scored by physical principle, cost, and predictions on your trace**

1. **Read above-thermal energy.** Replace |z|−m with max(|z|² − ⟨|z|²⟩_th, 0). A quadratic rectifier with threshold set by equipartition. Prediction: whole-reading decode rises toward the 0.89 you already measured with band-threshold zeroing. Cheapest; this should ship.

2. **Band-local normalization.** a_k = w_r(|z_k|−m_k) / √(Σ_{j∈band(k)}(|z_j|−m_j)²). Physical form: lateral inhibition inside a rate pool, trivially Hermitian in the activation metric. Prediction: slow-band share of row input rises from 3.5% → 15–20%; row match grows ~5×; depth-16 should learn.

3. **Cascaded bells (Laplace/gamma / time cells).** Replace parallel strike with a chain: bell *k* driven by bell *k−1*, not by the slot. For N stages at rate γ_k and coupling κ, stage *k*'s impulse response is a gamma pulse peaking at t_k ≈ (k−1)/γ. This is de Vries–Principe memory and the hippocampal time-cell literature. Your Lean N/log N bound is the parallel bank's bound after crowding; cascades reach ~N distinguishable lags. Prediction on your trace: at the target's onset, *only* the bells with lag ≈ 16 are lit in each slot. Context-home at 1/243 stays loud (~8); others' max in that lag drops from 10.2 → ~1–2; interference disappears.

4. **Dispersive chain / traveling waves.** A 1D resonator chain with ω(k)=ω_0√(1+αk²). Group velocity ∝ k; site n reads the past at t ∝ n/v_g. ⟨|ψ|²⟩ ∝ 1/t at the origin — **power-law for free, from a conservation law not from tuned dissipation.** Most principled; closest to the lead's "ringing medium."

5. **Phase-coherent reading.** Learn complex matched filters W_m ∈ ℂ^N; read match_m = Re(W_m^†z). Hermitian via symmetric pair assignment. Doubles SNR, discriminates siblings whose magnitudes overlap but driving phases differ, makes "sympathetic resonance" literal. Prediction: target-home row match rises from +0.10 toward +0.5 at depth 16 without changing the bells.

6. **Inhibition between bells.** Subsumed by (2) within-band and sharpens (3)'s lag tuning.

Most principled single pick: **(4), traveling waves on a dispersive chain**, because the memory lives in a conservation law, not a tuned loss spectrum. Most practical pick, in order of installation cost: **(2) → (5) → (3)**. Each targets a distinct item in (a)–(f).

---

**Q3 — Row learning across long gaps, physically**

Fixed-η delta cannot cross the SNR cap. The physical fix that fits your Hermitian/EP substrate:

**Eligibility traces + offline replay.**

Local trace per coupling:
  e_mn(t+1) = (1 − 1/τ_e)·e_mn(t) + a_n(t)·s_m(t), τ_e ≈ D
At reward:
  ΔW_mn = η · r_m · e_mn

Physical: each coupling carries a slow local scalar ("tag"), updated by local activity, converted to a weight change only when a global reward signal arrives. Fits EP cleanly (longer settle, same geometry). Hermitian-safe because the tag is a modulus.

**Replay.** After a trial, cycle the slow-bell state into the row's input at compressed time, so the row makes many weak updates per real trial. Mechanism: a global gating oscillation (which your organism already has) that opens strike→row-input loops. This is how biology defeats the capped-SNR wall: freeze the target between sibling events and bank the 1/√N statistical gain.

Cheapest test: τ_e = D, η = 0.1, no architecture change. Compare depth-16 learning curves.

---

**Q4 — Scale to millions, power-law in time**

Three choices set complexity:

- **Per-slot bells.** 20 cascaded bells per decade × 6 decades = 120 bells/slot. Cascade cost O(stages) per step, trivially parallel on GPU.
- **Total.** 10⁴ slots × 120 bells = 1.2M. Comfortable in float16 on consumer hardware.
- **Rows.** Dense (10⁴ × 1.2M = 10¹⁰) does not fit. **Sparse rows**, K ≈ 100 bells each by locality in the chain or learned sparsity: 10⁴ × 100 = 10⁶ weights, O(K) updates per presentation per slot. Biological neurons do exactly this.

Power-law in time: log-spaced lags in a cascade give N/decade distinguishable past events — strict 1/t SNR, saturating your Lean bound. Dispersive-chain variant gives ⟨|ψ|²⟩ ∝ 1/t automatically.

Cheapest scaling test: swap parallel → cascade at current 6 lags, run depth 2–32, plot accuracy vs depth. Expect a slope instead of a cliff at 8.

---

**Q5 — Best hypothesis for the revision failure**

**The sibling discriminator trained on a protocol-specific context.**

During the 10-X-run, every reading of X is dominated by prior-X strikes still ringing in the slow bells. The recruited sibling X′ learned a row tuned to "X in an X-run," not to the frozen single-X context. At frozen test the signature is absent, so the old X slot wins and emits the old answer.

Evidence from your own numbers: excluding self-succession didn't fix it (0.33). The leak is distributional, not gate-mechanical. The gate's self-closure makes it worse by starving the old-X slot of ringing shadow during the run, widening the within-run / at-test distribution gap, but it is not the first-order cause.

Cheapest test: at trial 10 of the run, decode the slow-bell state against the frozen-test reading of a single X. Different clusters → confirmed. Fix: interleave revision with distractors so X-readings match test-readings, or restrict sibling-discriminating features to lag-local bells insensitive to run structure.

---

**Q6 — Likely false negatives and positives**

False negatives (give up too early):

- "Depth 16 nothing learns" after ¼-training. If depth-8's deciding share is ~10% and depth-16's is ~2%, the capped-SNR scaling says you need ~25× more training, not 1× — try one seed with 10–25× before concluding impossibility.
- Depth 32 null is probably the same.
- Depth-8 seed spread (0.72 / 0.89 / 0.54 / 0.62) looks bimodal — four seeds is thin for a learns/doesn't regime.

False positives (claim too much):

- The gate's 4× speedup at depth 8 may be sparsity, not learned prediction. Replace with a random-closed-channels gate at mean closure 0.07 and see if the speedup survives.
- The current gate uses a software T-matrix. The 0.07 figure may not survive translation to physical expectation-suppression couplings — a stage you've already said hasn't "closed."
- The 0.89 decode under threshold-zeroing is a linear nearest-mean decoder, not your row. The row's +0.10 is the harder number; don't let 0.89 inflate confidence in reach.

---

The single highest-leverage, cheapest change: **per-band normalization (Q2.2) + replace |z|−m with the thermal rectifier (Q2.1)**. Those two together are hours of code and should move depth-16 off the floor without touching the bank architecture; everything else (cascade, phase, replay) builds on that foundation.
