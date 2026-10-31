The bank already holds the depth-16 context. Your own decoding numbers prove it: 0.79 from one band, 0.89 from a thresholded reading. What fails is the path from bells to rows. The substrate is not the limit at 16, 32 or 64; the read weights and the row's learning rule are.

## What limits depth

Your three-part diagnosis is right in direction but it names the symptoms, not the cause. The cause is one line of physics and one design choice.

**The physics.** A bell with decay γ struck to amplitude A reads A·e^(−γD) at delay D. The band tuned to the delay, γ ≈ 1/D, reads A/e whatever D is. Depth is free once a band exists at that rate. Thermal noise has the same spectrum as the signal within a bell, so no filter helps; the only handles are strike energy over kT and coincidence across the slot's bands. So nothing in the bank forbids depth 1000. The Lean result that reach is linear in N is a bound on simultaneous events, not on delay. Depth costs log D bells per slot; events cost N. Make sure nobody reads the theorem the other way.

**The design choice.** Your read weight w_r is close to γ^0.73. That is a power-law kernel, which is what the lead asked for, but it is the wrong place to put it. It attenuates exactly the band that carries depth 16 by a factor near 20 relative to 128 fast bells that hold only thermal noise. Then unit normalization hands the row a vector that is 96 percent noise. The fixed-step cap of 3·s²/σ² says the row only learns when the deciding bells hold more than roughly a quarter of the reading's power. You are at 3.5 percent. That single number explains the chance result.

**Part two of your diagnosis is a consequence, not a limit.** Earlier contexts ring in the 1/81 and 1/243 bands because those bands are tuned to delays of 80 and 240, not 16. Interference in the right band is scale-invariant: the previous trial's context sits at delay 2D, so in the band γ ≈ 1/D it rings at about e^(−1) of the current one at any depth. A row with a bar separates 1.0 from 0.4. So interference does not grow with depth. It only looks dominant because you read the wrong bands at full thermal weight.

**Two things the diagnosis misses.** First, the strike amplitudes in your trace do not fit one ceiling. Inferring A from each band gives 9.5, 5.8, 6.2 and 8.7 for the 1/9 through 1/243 bells. Either the ceiling is not reached in a presentation, or strikes add coherently across trials in slow bells. Check which, because coherent accumulation turns the slow bands into a count of appearances rather than a record of the last one. Second, check the noise scaling. Fluctuation-dissipation says the thermal amplitude variance is the same in every band. If you inject the same noise per step regardless of γ, the slow bells are unphysically noisy by √(γ_fast/γ_slow), and part of the slow-band crowding in the trace is an artifact. Cheapest test: standard deviation of |z| of never-struck bells, per band. It should be flat.

**Likely false negatives.** "Depth 16 does not learn" and "doubling the bells does not help" are both readout failures. "Averaging rows failed" was tested under moving sibling targets; it is a theorem about that rule under nonstationarity, not about slow rows. **Likely false positive:** the gate's 4× speedup is mostly the normalization denominator losing 15 fillers. A thresholded reading gives the same gain without the gate's side effects, and the gate's silence of fillers is specific to a task whose fillers are identical every trial.

## Mechanisms, with predictions

Each mechanism below is stated as a rule, then what it predicts for your depth-16 trace, where the context home's four slow bells read 1.6, 3.2, 5.1, 8.1 against others' means of 0.32, 0.6, 1.4, 3.0.

**1. Whitened, thresholded reading.** Necessary, cheapest, and physical: a threshold is a biased rectifier or a bistable listener, which you already have in the slots.

```
a_j = ReLU( (|z_j| − m_j) / σ_r − θ ),    θ ≈ sqrt(2 ln N)
```

θ is 3.4 at 384 bells and 5.3 at a million; it is the extreme-value scaling that keeps false positives below one per reading. Prediction from the trace: the home's share of the reading rises from 3.5 percent to about 13 percent with whitening alone and above 50 percent with the threshold. You already measured the decode at 0.89. Run depth 16 with flat w_r, a 3σ per-band threshold, rows unchanged. I expect 0.7 or better. Per-band normalization alone gives about 5 percent share and a decode near 0.55; it is six unit-power bands of noise instead of one. Hard winner-take-all within a band fails on this trace: in the 1/81 band another slot reads 6.3 against the home's 5.1.

**2. Delay-tuned cells.** Your bank is a Laplace transform of the strike history sampled at six real rates. Inverting a real Laplace transform is exponentially ill-conditioned, which is the deep reason the rows struggle. Three ways to make it well-conditioned:

- **Inverse-Laplace by adjacent inhibition, zero new hardware.** Read the difference between neighbouring rates of the same slot. The pair (1/9, 1/27) peaks at delay 14.8; the pair (1/27, 1/81) at 44. Formula for the peak: ln3 / (γ_fast − γ_slow).

```
c_{m,r} = ReLU( (|z_{m,r}| − m)/σ_r − (|z_{m,r−1}| − m)/σ_{r−1} )
```

  Trace prediction: the 15-cell reads 1.6 for the home against 0.28 for others. A row that reads only that cell sees a 34 percent share. It separates 16 from 32 only at 1.4 to 1, so it fixes noise and the old-context bands but not the previous trial.

- **Cascaded bells, gamma memory.** Three stages at γ = 3/16, each driven by the previous, give a kernel (γt)²e^(−γt) peaking at 16 and reading 32 at one fifth of the peak. Each stage also low-passes the thermal noise. Trace prediction: home 16-cell near 2.0, others below 0.4, share near 20 percent raw and near 60 percent thresholded. Cost is 30 bells per slot for Weber coverage to 1000. One-way drive is non-Hermitian, but so is your strike channel; the Hermitian embodiment is a traveling wave in a coupled chain, where position is delay and a graded coupling J(x) ∝ 1/x makes position log-delay. That is the cochlea run in time. Defer it; dispersion makes it the hardest to keep above noise.

- **Constant-Q complex bank, the most principled.** Your bells are complex but you read |z|, which throws away the phase that makes inversion well-posed. Give each bell a frequency proportional to its decay and read the complex value with a complex row:

```
z_{m,r} ← z_{m,r} · exp(iω_r − γ_r) + strike + ξ,    ω_r = Q · γ_r
match_m = Re( W_m^† a ),    W_m complex
```

  This is a wavelet transform of the strike history instead of a Laplace one. Delay becomes phase, which a complex row matches like a filter, and thermal noise averages coherently. Couplings stay Hermitian; the complex delta rule is the same rule. It is literally sympathetic resonance: the row's phase pattern resonates with a strike at the right delay. Trace prediction at Q = 2: in the 1/27 band the previous trial's context drops from 0.56 of the signal to about 0.2 because its phase differs by 1.2 radians. Also, with Q small and ω log-spaced, the lossless-sum kernel falls as 1/t, which is the "continually ringing" power law the lead wants, obtained from density of rates rather than from attenuating slow bands.

**3. Rows that read a sparse signal.** The gap is bridged by the bells, not by the row; the row learns at the target from the onset reading, so it needs no eligibility beyond one presentation. What it needs is a step that anneals and does not chase siblings.

```
δ   = r − v_m,            v_m ← v_m + 0.2 (r − v_m)         (scalar, broadcast)
ΔW_m = η · δ · a · [m won]
W_m = Σ_k u_{m,k},   Δu_{m,k} = η_k (δ·a − u_{m,k}),   η_k = 1, 1/3, 1/9, …
```

The reward-prediction error δ shrinks the step to zero once the row predicts correctly, so the fixed-step cap no longer applies, and it reopens when the world changes. The second line makes the row itself a log-spaced bank: fast components do the sibling search, slow ones consolidate, and the association's forgetting is a power law. That is the cascade synapse, and it is the physical answer to "power-law memory in couplings." Add one-shot imprinting at recruitment, W_new = a, so a sibling's target never moves after birth. Prediction: with mechanism 1 plus these rows, depth 16 reaches 0.85 and depth 32 reaches 0.8 with the existing bank; depth 300 needs one more band.

**4. Scaling to millions.** The bank is one complex multiply-add per bell per presentation; a million bells is microseconds. What does not scale is the dense row, M slots times M·R bells. Two physical fixes: the thresholded reading is a sparse event list of a few hundred entries, so rows only touch nonzeros, and the bells can radiate into a shared bus read through fixed random antenna patterns of width around 1000, which preserves inner products and is a legitimate broadcast. Strike energy must exceed about θ²·e² kT, near 200 kT per bell, for a read at D = 1/γ. If you want the population trace to fall as a power law, scale the number of bells per band as γ^α rather than the read weight; no band is then starved of signal-to-noise.

## The gate's revision failure, and the tests

My hypothesis: the revised rule was stored in a new sibling, not in the slot's answer, and the frozen test is a race tie. The 0.50 is the tell. Without the gate, the cue's own strikes saturate its bells, the slot's row zeroes them, so the three misses look like the same context and equilibrium propagation revises the answer in place. With the gate, nothing strikes during the run, the baseline m drifts, the misses look like a new context, a sibling is recruited and keyed to a gated, depleted bank, and the old sibling keeps the old answer keyed to the full-strike statistics that dominate the frozen mean. The 0.50 and 0.33 are single-seed numbers, so "excluding self-succession does not fix it" is not yet evidence either way.

One measurement discriminates: log sibling recruitment for the revised cue in the failing seed, with and without the gate. If a sibling appears only with the gate, the fix is to recruit on reading novelty, the distance between the reading and the slot's running key, rather than on failure, and to revise in place when the reading is familiar. Independently, soften the gate: conductance max(0.3, 1 − T), or gate only the two fastest bands, so the bank's statistics stop drifting with the organism's own predictions. A memory written under one T state must be readable under another.

Cheapest tests, in order:

1. Flat read weights plus 3σ per-band threshold, nothing else changed, depth 16. Expect at least 0.7.
2. Add the δ-modulated row and sibling imprinting. Expect 0.85 at 16 and 0.8 at 32.
3. Standard deviation of never-struck bells per band. Flat confirms thermal noise; rising means the slow-band crowding is partly an artifact.
4. Sibling count in the revision test, failing seed, gate on versus off.
5. Then the constant-Q complex read at Q = 2 as the stage-closing physical mechanism, since it subsumes the threshold and the time cells in one Hermitian change.
