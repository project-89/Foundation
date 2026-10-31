This is a beautiful problem. Let me work through it from first principles.

## 1. What limits the depth? Diagnosis assessment

Your three-part diagnosis is correct but incomplete. I see **four** fundamental limits:

### (a) Thermal noise dominates normalized reading ✓
At depth 16, the fast bells (rates 1, 1/3) hold only thermal noise—nothing struck them recently. Yet with your read weights (1, 0.45, ...), they contribute ~89% of the reading's power before normalization. After normalization to unit length, you're reading mostly noise.

**The math**: For a damped oscillator with Langevin noise, the stationary amplitude variance is σ² ∝ kT/(mγ) where γ is damping. Your fast bells have high γ, so they equilibrate to thermal noise between strikes. The read weight w_r = γ is physically motivated (you read the dissipation channel), but it amplifies noise when nothing struck.

### (b) Earlier contexts interfere ✓
At decay rate 1/243, after 16 presentations: |z| ~ (1 - 1/243)^16 ≈ 0.936 of original. After 100: ≈ 0.66. The slow bells accumulate all history. Your trace shows the context home's 1/243 bell at 8.1 against others' max at 10.2—the interference is substantial.

### (c) Fixed-step rows can't learn small shares ✓
With Δw = ±0.5, after n presentations the weight variance grows as 0.25n. Your proven SNR cap of ~3s²/σ² at step 1/2 means that if the signal contributes only 3.5% of reading power, the learnable discrimination is proportionally weak.

### (d) **Missing from your diagnosis: Divisive normalization erases depth structure**
This is the core issue. By normalizing to unit length over all 384 bells, you force:

‖a‖ = 1, where a_i = w_r(|z_i| - m_i)

This treats fast and slow bells as commensurable. But they encode *different temporal horizons*. A deep context lives in slow bells; a recent event lives in fast bells. Global normalization means a lot of fast noise drowns a small slow signal.

**Prediction if I'm right**: Your decoding result proves this. Whole reading: 0.44. Just 1/27 band: 0.79. The information is there but normalization destroys it for the rows.

---

## 2. Mechanisms for depth 16, 64, 1000

### Mechanism A: Threshold reading (above-thermal only)

**Physics**: A nonlinear read-out that activates only when |z|² exceeds a threshold θ = μ + kσ, where μ is thermal mean and σ thermal variance.

**Equation**:
```
a_i = w_r · max(0, |z_i|² - θ_i)
```
where θ_i is learned as EMA of |z_i|² over unstruck intervals.

**Prediction for your trace**: Setting θ at 3σ would eliminate the fast bands entirely (they're pure noise), leaving the 1/9 through 1/243 bands. Your 0.89 decoding with this approach confirms it works.

**Test**: Simplest—replace |z| - m with max(0, |z|² - θ) in one run.

### Mechanism B: Per-band normalization

**Physics**: Each decay-rate band forms a separate "layer" with its own normalization.

**Equation**:
```
a_band = (1/‖a_raw_band‖) · a_raw_band for each of 6 bands
a = concat(α₁·a_band₁, α₂·a_band₂, ..., α₆·a_band₆)
```
where αᵢ are fixed or learned band weights.

**Prediction**: Each band contributes equally to the reading (modulo αᵢ). Slow bands get boosted from 0.5% to 16.7%. If contexts are separable within bands (your decoding shows 0.79 for 1/27 alone), the rows can learn.

**Test**: Change normalization from global to per-band, measure depth-8 and depth-16 accuracy.

### Mechanism C: Cascaded bells (Laplace memory / time cells)

**Physics**: Instead of parallel bells struck simultaneously, chain them:

```
dz₁/dt = -γ₁z₁ + strike(t)
dzₖ/dt = -γₖzₖ + cₖ·zₖ₋₁   for k > 1
```

Each bell's peak activation occurs at a different delay after the strike. With γₖ = γ₁/k, the peak of bell k occurs at time t_peak ∝ k. The envelope of peak amplitudes follows a power law.

**Prediction for your trace at depth 16**:
- Bell 1 peaked at depth 1, now decayed
- Bell k peaked at depth ~k, currently shows |z_k| ∝ 16^(-α) for k = 16
- The "active" bell shifts rightward as time passes—a traveling bump
- Earlier contexts' bumps have moved to higher-k bells and attenuated

**Why this works**: Each bell becomes a "time cell" tuned to a specific delay. No normalization needed—you just ask "which bell is ringing loudest for this slot?" The cascade implements a Laplace transform; inversion recovers temporal order.

**Test**: Replace parallel bells with cascade. Keep same 6 stages but connect z₁→z₂→...→z₆. Strike only z₁. Read all. Measure decoding accuracy vs. delay.

### Mechanism D: Phase-coherent reading

**Physics**: Thermal noise has random phase; a struck oscillator has coherent phase (inherited from the slot's phase at strike). Read phase coherence, not amplitude.

**Equation**: For each bell, keep a reference phase φ_ref from the strike. Define coherence:
```
c_i = Re(z_i · e^{-iφ_ref_i}) = |z_i| · cos(φ_i - φ_ref_i)
```
This is positive when phase is preserved, zero in expectation for thermal noise.

**Prediction for trace**: Fast bells (recent noise) show c ≈ 0 on average (phase randomized). Slow bells from context show c ≈ |z| (phase preserved). Natural threshold emerges.

**Test**: Track φ_ref at each strike. Read c instead of |z|. Measure SNR vs. thermal-only reading.

### Mechanism E: Inhibition between bells (within slot)

**Physics**: Lateral inhibition within a slot's bank sharpens the representation.

```
dz_i/dt = -γ_i·z_i + strike_i - β·Σⱼ≠ᵢ |zⱼ|·z_i
```

The loudest bell suppresses others. This implements winner-take-all over time scales.

**Prediction**: At any moment, one bell dominates per slot (the one tuned to time-since-strike). Old contexts are pruned because their bells get inhibited by newer contexts' bells at overlapping rates.

**Test**: Add lateral inhibition with β = 0.1. Check if depth-16 improves and if old contexts stop interfering.

---

### **Most principled**: Cascaded bells + threshold reading

The cascade is most principled because:
1. It's a single mechanism (chained coupling) rather than an architectural patch
2. It naturally produces time cells without tuning
3. It respects causality (information flows forward in time)
4. It maps to known neuroscience (hippocampal time cells, spectral timing theory)
5. The math is a Laplace transform, which is the natural basis for temporal memory

Add threshold reading to handle thermal noise. Together:
- Cascade gives you power-law reach in time
- Threshold gives you noise immunity
- No normalization needed—each slot's "active bell" directly encodes time-since-strike

**Cheapest test**:
```python
# Replace parallel bells with cascade
z[0] += strike_amplitude * slot_phase  # only z[0] is struck
for k in range(1, 6):
    z[k] += coupling * z[k-1] * dt  # cascade coupling
    z[k] *= (1 - gamma[k] * dt)     # decay
# Read with threshold
a = [max(0, abs(z[k])**2 - theta[k]) for k in range(6)]
```

---

## 3. How should rows learn sparse, depth-dependent signals?

The problem: the signal is sparse (3.5% of power), depth-dependent (slow bands for deep context, fast for shallow), and noisy (fixed-step SNR is capped).

### Mechanism: Learned per-band attention

**Physics**: Each slot m learns a vector of 6 attention weights g_m,k for the 6 bands. These gate the row's reading.

**Equation**:
```
match_m = Σ_k g_m,k · (W_m,k · a_k)
```
where W_m,k is the row's weights for band k, and g_m,k is a learned gate.

**Learning rule**: When slot m wins:
- If rewarded: g_m,k ← g_m,k + η·(signal_k - noise_k), where signal_k is the reading's deviation from mean in band k
- If failed: g_m,k ← g_m,k - η·(signal_k - noise_k)

Slots that need long-range context learn g large for slow bands; slots for immediate context learn g large for fast bands.

**Physical interpretation**: Variable synaptic time constants. Different synapses read different temporal horizons.

**Prediction**: Slots answering depth-16 targets will have g_m,5 >> g_m,1 (upweighting 1/81 and 1/243 bands). Slots answering immediate cues will have g_m,1 >> g_m,5.

**Test**: Add 6-element attention vector per slot, initialized to 1. Learn with η = 0.1. Measure g values after training and correlation with effective depth.

### Alternative: Surprise-weighted learning

**Physics**: Learn more from surprising signals (above baseline), less from predictable.

**Equation**:
```
Δw = η · (r - baseline) · (a - ā) · surprise(a)
```
where surprise(a)_i = max(0, |a_i| - 2σ_a). Only unusual readings drive learning.

This naturally focuses learning on informative dimensions.

---

## 4. Scaling to millions of oscillators

### Current bottleneck
64 slots × 384 bells = 24,576 interactions. Reading is O(bells). Learning is O(slots × bells).

### Scaling strategies

**A. Sparse event-driven simulation**

Only track oscillators that have been struck recently (within 5τ of their decay constant). A slot with decay 1/243 stays active for ~1200 presentations; a slot with decay 1 drops out after ~5.

Data structure: priority queue of (slot, bell, extinction_time). At each step, process only active bells.

**Complexity**: O(active bells) per step, where active ≈ strikes × mean_lifetime ≈ N_strikes × τ_mean.

**B. Log-spaced rates maintain power law**

With 6 rates spanning 243x, you cover 2.4 decades. For 10⁶ oscillators:
- Keep 6 rates per slot
- Scale to 166,000 slots
- Or: 12 rates per slot (spanning 3¹² ≈ 500,000x) with 83,000 slots

Either way, the log-spacing ensures O(log T) bells suffice for reach T.

**C. Hierarchical / spatial clustering**

Group oscillators spatially. Each cluster has:
- Local bells (fast, precise)
- Global bells (slow, approximate, shared across slots in cluster)

Reads within a cluster are dense; reads across clusters are sparse (only global bells).

**D. Content-addressable shared bank**

Instead of each slot owning private bells, use a shared bank with content-addressable writing:

```
bank[hash(slot_phase)] += strike
```

Slots that fire with similar phases share bells. Natural clustering by phase similarity.

**Power-law prediction**: With log-spaced rates and cascaded bells, the reach scales as:
```
reach(N_bells) ∝ exp(N_bells) for parallel log-spaced
reach(N_bells) ∝ N_bells^α for cascade
```
The cascade is less greedy but more robust (graceful degradation vs. cliff at max rate).

---

## 5. Gate's revision failure: hypothesis

**The bug**: After many exposures, the context cue itself becomes predictable.

**Trace**:
1. Training: context → filler → ... → target_old. T[prev, context] → 1 for whatever precedes context.
2. The context's strike channel closes: conductance = 1 - T[prev, context] ≈ 0.
3. Revision: target_new should win. But target_new's row must be learned from context's bells.
4. Problem: context's bells aren't being refreshed (channel closed). The row can't update.

**Evidence**: You said the frozen test answers the old rule at 0.50, meaning the new answer's row never fully learned the context association.

**Test**: Log T[prev, context_home] after training. Predict T > 0.9. If confirmed:

**Fix**: Gate only unpredictable-content strikes, not unpredictable-timing strikes. Define:
```
surprise_timing = 1 - T[prev, m]           # current gate
surprise_content = H(current_cue | history) # entropy
gate = min(1, surprise_timing + α·surprise_content)
```
A cue with high content-surprise (not predictable from history) always strikes, even if its timing is predictable.

**Simpler fix**: Only gate filler items (identifiable by their position in sequence or by their answer being non-target). Context and target always strike.

**Cheapest test**: Hardcode context cues to have gate = 1. Rerun revision test. Predict 1.00 frozen accuracy.

---

## 6. False negatives and false positives

### Likely false negative: Depth 16 learning is possible

Your decoding (0.89 with threshold) proves the information reaches the target. The failure is in the row's ability to extract it, not in the bank's ability to carry it.

**Test**: Train depth-16 with:
1. Per-band normalization
2. Threshold reading
3. Longer training (4x current)

Predict: accuracy > 0.7 achievable without architectural change.

### Likely false negative: 12 bells didn't help because of normalization

Doubling bells without fixing normalization adds equal noise and signal. You'd need per-band normalization to see the benefit.

**Test**: 12 bells + per-band normalization at depth 16.

### Possible false positive: Gate's benefit at depth 8

The gate helps (0.69 vs ~0.52), but is it specifically because predictable items don't strike, or just because fewer total strikes = less interference?

**Control**: Random gate (suppress 93% of strikes randomly, matching gate's behavior). If random gate also helps, the benefit is just sparsity, not predictability.

### Possible false positive: Log-spaced rates are optimal

You chose γ_k = 3^k. Is this optimal? Neuroscience suggests denser spacing near recent times (Weber's law: Δt/t ≈ const).

**Test**: Compare γ_k = 3^k vs γ_k = 2^k vs Weber-spaced (γ_k = e^{k/2}). Measure depth-8 accuracy.

---

## Summary: Recommended path

1. **Immediate** (1 run each):
   - Threshold reading: `a_i = max(0, |z_i|² - θ_i)`
   - Per-band normalization
   - Cascade bells: strike z₁, couple z_k ← z_{k-1}

2. **For gate fix**: Hardcode context cues to gate = 1.

3. **For scaling**: Event-driven sparse simulation, tracking only active bells.

4. **For rows**: Per-band attention weights, learned by reward correlation.

Each test is one hyperparameter or one equation change. The cascade is the biggest conceptual shift but predicts the largest gain (time cells naturally disambiguate depth).
