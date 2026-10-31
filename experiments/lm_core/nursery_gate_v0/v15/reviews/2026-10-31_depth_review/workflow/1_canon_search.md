CANON SEARCH FOR THE DEPTH PROBLEM

Read at worktree HEAD 4b81e32b7 (2026-10-31). I edited nothing and ran no simulations. The only computation is light numpy on `tr_wg_d16.json.trace.npz`.

Legend
- D = `/Users/parzival/workspace/foundation-organism/experiments/lm_core/nursery_gate_v0/v15/DESIGN.md`, cited as "D 11.x:line".
- L = `/Users/parzival/workspace/foundation-organism/Foundation/Rung0_Substrate/`, cited as file.lean:line. "int" means imported by Foundation.lean. "sa" means standalone.
- O = `/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/`. organism.py lines are as of HEAD (the row_rpe commit shifted them by +16).
- P = `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice`. Two compression docs exist only in the worktree `/Users/parzival/workspace/oneirocom/project89/worktrees/fable-geometric-transfer/06_intelligence/coherence_lattice/coherence-lattice-compression/docs/analysis/`.

## 0. What matters most

1. **read_floor is canon-aligned and was anticipated.**
   - It is the read-side twin of the write-side lit gate. `SoftCeilingBank.lean` whisper_fill_tendsto:176 says an ungated read-in fills slow bells in proportion to their timescale, so a long-reach bank needs a read-in that is exactly zero below threshold.
   - Its race-side proof is `FeedforwardScreen.lean` admitted_eq_empty_of_crowd:93 plus rect_admitted_eq_singleton:138. Inhibition by total drive is shut by a crowd's baseline. Inhibition by drive above a floor admits a lone match at any size.
   - D 11.99:10181 lists "(iii) a context read gated by the bell's own amplitude would cut the quiet slots' noise (link 7) and would scale with the number of slots."
   - `O/scale/REPORT.md` point 4 projects "a sparse reading ... a rectifying threshold, like the lit threshold ... Projected; not built."
   - `O/scale/THRESHOLDS.md` (c) built it in a prototype.
2. **Never done anywhere: rows relearned under a thresholded reading.**
   - THRESHOLDS "Not checked" lists "Rows learned under the thresholded reading". Its decision 3 says whether gain_bar and gain_ramp are recalibrated or the rows relearn "was not tested".
   - Its offline test on d371 traces (R=64, fixed rows) showed no gain in the right slot lifted and up to +19 points more wrong slots lifted at D4-6. The reason is that the rows were written under the unthresholded reading and the threshold shrinks the reading before renormalization.
   - So an offline no-relearn probe says nothing either way. Only an online relearn counts.
3. **The depth wall and the scale wall are the same wall.**
   - THRESHOLDS: the deciding context's share at depth 2 falls 0.33, 0.044, 0.002 as R goes 64, 4,096, 125,000 as built. It stays 0.49, 0.51, 0.53 thresholded.
   - Tonight's depth-16 trace with the gate is the same failure at R=64. Silencing the fillers leaves thermal noise to fill the unit norm.
4. **Information is not the limit, and canon says so repeatedly.**
   - d317 in the organism (slot bank, lit-gated channel): the key is decoded at 0.99 at lag 64 and 0.94-0.95 at lag 128 (D 11.96).
   - d371: the context decodes at 0.89-1.00 even 8 back (D 11.140).
   - All of these used ridge or centroid readouts, never the organism's own delta rows.
5. **Canon is silent on cascades, gamma memory, time cells, traveling waves and inverse Laplace.** There is no Lean for any of them. TraceInformation names non-normal amplification as one of three ways past 1/t. See section 3.
6. **Row learning.**
   - Canon has a proven local thresholded coherent integrator (CoherenceGatedPlasticity + ConsistencyThreshold) for learning from noisy evidence. It was never applied to context rows.
   - Canon predicted the failure of averaging rows (RowAveraging.avgAfter_closer_old_iff:200).
   - row_rpe (D 11.151) was just built.
7. **The seed-106 revision pattern matches D 11.35 (d252) and D 11.130.** Details and the evidence-gate counters are in section 6.
8. **Stale or misleading statements in canon** are listed in section 10.

## 1. The reading

**Exists: as built**
- Reading: `a = context_read * (|z| - amp_mean)`, unit-normalized over all bells (organism.py `_gain_onset`:2272, `_squelch`:2260).
- amp_mean adapts with CONTEXT_ADAPT=100 presentations (organism.py:883). The "Revision 8" rationale is at :878: without adaptation "every memory's contexts looked about 80% alike".
- Rows: delta rule, row_rate 0.5, "no length cap" (organism.py:503), own bells zeroed. Match drives the bar rule: lift=clip((m-θ)/w,0,1), drop=clip((-m-θ)/w,0,1) (organism.py:2316-2330).
- Why the loss-channel weights: D 11.97:9776. They make fast bells loud and slow bells soft, so influence falls as a power law. "Read by amplitude, the slow bells of recurring memories sit near the ceiling whatever came just before." The weights equal (1-e^-r)/(1-e^-1) and reproduce the brief's 1, 0.45, 0.17, 0.058, 0.020, 0.0065.
- D 11.107:10828 geometry, class margin (own 5% minus foreign 95%) by reading:

  | reading | margin |
  |---|---|
  | envelopes relative to slow average | +0.40 |
  | no adaptation | +0.10 (mu 0.72) |
  | complex bells | +0.31 |
  | fast bells only | -0.80 |

**Exists: Lean share laws** (BankReadingHorizon.lean, int)
- sepA_le_inv_succ_rpow:133: no bell read at exponent a carries lag j louder than (1/(j+1))^a.
- share_le_inv_of_antitoneOn:229: a flat kernel is optimal, so the oldest of D items gets at most 1/D.
- share_powerKernel_le:281: the drowning law, D^-2a.
- share_powerKernel_ge:335: for a<1/2 the oldest keeps at least (1-2a)/D.
- share_critical_ge/le:365,387: at a=1/2 the oldest keeps between 1/(D(1+log D)) and 1/(D log(D+1)).
- proactive_sum_le:454: for a>1/2 the older same-kind items' total is at most P^-2a·2a/(2a-1).
- proactive_sum_tendsto_atTop:478: for a≤1/2 that total diverges.
- horizon_loss_channel_le_five:585: at a=1 and line B=1/25, readable depth is at most 5.
- critical_reads_eight:598: at a=1/2 depth 8 is readable.
- bank_share_le/ge:703,738: the constant is loose, about 400.
- Scope: no noise, one item per slot, no rows.

**Exists: CenteredReading.lean (sa)**
- centered_share_eq:80: removing a shared part multiplies the deciding share by 1/(1-σ).
- centered_context_share_ge:205: scale-free, at least (2a-1)/(2a) at every depth.
- noisy_horizon_le:265 / loss_channel_noise_horizon:285: horizon is at most (Bν)^(-1/2a). At a=1 and B=1/25 that is between √(23/ν) and 5/√ν.
- uncentered_share_le:302.
- Its scope note says ν "in the organism ... grows with the number of quiet bells (scale/REPORT.md, point 4)".

**Exists: experiments**
- d372 read_exponent (D 11.141:13530):

  | arm | D4 | D6 | D8 | K32 | other |
  |---|---|---|---|---|---|
  | a=0.5 | 0.92 (4/4) | 0.82 (2/4) | 0.60 (0/4) | 0.863 (2/4) | |
  | a=0 | | | | 0.259 (collapse) | D1 0.63 |

- d373 strike depression (D 11.142:13606): K32 0.70, D8 no gain. Depression quiets the context too, and the recurrence gap varies the strike's loudness.
- d374 row_center (D 11.143:13715):

  | depth | as built | row_center |
  |---|---|---|
  | D4 | 0.904 | 0.562 |
  | D6 | 0.614 | 0.298 |
  | D8 | 0.345 | 0.251 |
  | K32 | | 0.931 |

- D 11.145:13968+ offline, all on UNTHRESHOLDED readings:
  - Per-row receptive-field normalization: no gain at D2-6.
  - Per-bell gain adaptation: lowers the class share at every depth (0.024 vs 0.15 at D2).
  - Per-rate normalization: about 0.07 everywhere, but it halves D2's share.
  - Verdict: "No fixed reading escapes the trade; the limit at depth is the learning."
- D 11.99:10171, item 7: "At the race the P-vs-Q direction holds only 21-34% of the bells' power; quiet and stale rows hold 0.19-0.45."
- THRESHOLDS (c):
  - Floors: the exact (1-c/N) quantile, not μ+σ√(2lnN), because Rayleigh tails are wider. The fast-bell quantile is 3.35 sd at N=384, 4.31 at 4,096 and 4.88 at 24,576.
  - Quiet-bell model: sigma_read per rate is 0.0183, 0.0081, 0.0029, 0.00095, 0.00027, 0.00007. It matches d371's quiet bells to about 1%.
  - R=125,000: quiet share 99.6% as built, 0.3% thresholded.
  - At R=64 (c) "is not neutral": the soft threshold shrinks the reading to 0.52-0.67 of its length (hard 0.86-0.93), moves 3 of 14 gains, and flips cue 9's winner in 4 of 80.
  - Implementation: `O/scale/thresholds.py` read_floor_for:300 (floor = k × context_read × sigma_dev(rate), k=√(2lnQ)), quiet_bells:271, sigma_dev_table:312. All off by default; no organism file touched.
- D 11.151:14484 smoke at D4:
  - Complex-state decode equals amplitude decode (0.49 both).
  - Amplitude minus slow average decodes better than raw (0.66 vs 0.49), so the slow average does not cancel the context there.
  - Bank noise is flat across rates (stationary variance T in every band).

**Implications**
- a stays 1, so d372's proactive/retroactive trade (Parts B/C) is untouched. The floor attacks only ν. With the write gate silencing the shared middle, the gate and the floor together are the pair the Lean modules describe.
- GatedWriteReading's closed-gate SNR uses one σ². In the organism σ² is a sum over about 340 quiet bells. Without a floor the share falls as 1/N.
- After a per-band floor, per-band weights only set the relative loudness of detected signals. This is my derivation, not canon: within a band the weight cancels in detection SNR.
- The organism's `_squelch` estimates the band spread from the data (1.2533 × mean|d| per band per onset). That estimate is contaminated by strikes in slow bands. Canon's thermal-derived floor is signal-independent. Numbers in section 11.

## 2. Power-law memory

**Lean**
- PowerLawTraceBank.lean (int):
  - sep_le_inv_succ:59: no trace separates lag j by more than 1/(j+1).
  - sep_succ:81: one trace forgets geometrically.
  - logspaced_bank_sep_ge:154: with timescales b^m, every lag is separated by at least e^-1/(b(j+1)).
- PowerLawMemoryHorizon.lean (int): powerLaw_memoryHorizon_tendsto_atTop:86 (divergent for α≤1), geometric_memoryHorizon_le:38. It is "a persistence statement only".
- MemoryKernel.lean (int): gapped_cannot_dominate_powerLaw:79, phaseMemory_horizon_le:145 (phase diffusion D=T/a²).
- TraceInformation.lean (int):
  - traceInfo_le_inv_delay:86 and modes_traceInfo_le:104: no Hermitian medium beats 1/t.
  - traceInfo_tendsto_zero_gap:114: critical slowing alone loses the trace.
  - hopf_mean_activity:173: thermal floor 2√(T/(πg)).
  - The header lists the escapes: "input power, non-normal amplification (non-Hermitian couplings, which EP's energy picture excludes), or nonlinear attractors (latches, LatchWindow)".
- ReadInNoise.lean (int): normInfo_le_inv_cube:54 (normalized read-in falls as 1/t³). additive_horizon:78 (additive falls as 1/t).
- HeavyReadIn.lean (int): heavyInfo_le_inv_sq:54.
- RetrievedContext.lean (int): snr_slow_unit_inv_lag:93 (a non-forgetting unit gathers every filler's noise, so SNR is at most D/(jσ²)), recognized_beats_senses:82.
- OscillatorReach.lean (sa): see section 8.
- SpatialTemporalMemoryBridge.lean (int): conditional on three receipts.

**D 11.78 / 11.80 / 11.85 / 11.93 / 11.95 / 11.96 (read-in history)**
- d301b, normalized read-in: log bank at T=0.05 separates 4 items back, 8/12/16 at T/4, T/16, T/64.
- d301c: additive read-in gives horizon 64 at every T, with 0.95 at lag 64. Capped at 4x it gives 16/24/32/32. Normalized gives 4/8/12/16.
- d301d, heavy: 12/24/48/64.
- Additive plus heavy plus cap (D 11.85:9117): cap 2x gives 16, 4x gives 32, 8x or none gives 64.
- d317, the organism's real bank (D 11.96:9672): standalone gated-channel horizon is 256 (6 bells), 2,048 (8 bells), 2,048 (10 bells). In the organism slots6 decodes 0.99 at lag 64 and 0.95 at 128. slots10 reaches 0.94 at 128.
- Mechanical note: the channel deposit does not scale with the bell's rate (conductance times the ceiling gap), so it is additive-like with a soft ceiling and heavy noise.
- D 11.95 addendum, standalone one-bell-row-per-item world: 6, 8, 10 bells per row give horizons 256, 1,024, ≥16,384.

**Laplace-bank unification** (D 11.76:8433; memory note slow-bank-next-mechanism.md)
- Damped complex units compute the Laplace transform of the input history at s=λ-iω (Shankar and Howard). ω=0 is the slow bank. ω≠0 is a clock.
- Only canon statement about inversion, D 11.78:8652: "The log bank's six kernels give about six linear time channels (inverting a Laplace transform from six points)". Naming arbitrary past items is interference- and rate-count-limited. Separating histories is "the bank's job".
- D 11.93: one row of slow units per item is the Laplace-per-channel form.

**Behavioral power law**
- Accuracy vs depth is a cliff, not a power law:

  | depth | accuracy |
  |---|---|
  | D1 | 0.993 |
  | D2 | 0.986 |
  | D3 | 0.943 |
  | D4 | 0.904 |
  | D6 | 0.614 |
  | D8 | 0.345 |

  (d369, D 11.139:13337.) With X1 and the cue-time window, D6 is 0.888 and D8 is 0.523.
- Stage 2b (the power-law priming curve, "reawakening") is "not started" (O/LEDGER.md table; D 11.102).
- D 11.56:7059 (priming, v4): the mouth's held answer lasts at least 1,000 time units and survives every clear. "Phase memory survives amplitude collapse." Reawakening of the memory itself is +0.03 to +0.26 with no visible fade. "The body already rings for a very long time, mostly in the mouth ... not through a graded record." This is a one-item attractor memory.

**Docs and parent repo**
- `docs/TMEM_CAPACITY_2026-07-05.md`:
  - N1 total ≤ N in both regimes (Jaeger/Dambre). The T^(1-α) divergence is N2 persistence only.
  - "Reallocation, not manufacture." A fixed kernel cannot task-select.
  - Cites Ganguli-Huh-Sompolinsky: "non-normal networks can amplify specific delays".
- `docs/EDGE_MEMORY_V2_VERDICT_2026-07-05.md`: QLRO power-law autocorrelation, α down to 0.027.
- `docs/living_mind_paper/05_memory_criticality.md` §5.5: critical-carry was AMBIGUOUS (ratio 0.900, closes 31% of the gap, inverts the carry-ablation sign).
- Fold kernel (`RESONANCE_FOLD_SELF_2026-07-27.md` §2.2-2.3, worktree path): binary-counter fold. Linear-response kernel is a power law of exponent exactly 1 (m(a)>a/2 in 200,000 of 200,000 draws). "Resolution proportional to age is the unique schedule that holds window/timescale fixed ... at O(log T) state." Shipped FOLD_BINS_MAX=24. It is two-time, not a convolution. "The fold supplies no gain."
- `FULL_PHYSICS_LOOP_2026-07-22.md` S4: critical power-law memory is not task-relevant in the loop (exponential by AIC). living-K sustains the tail (0.72 vs 0.33 off-critical). Holonomy order memory: "carrier works; readout is the gap."
- Engine power-law question-age decay, `parallel.rs:107` α_q=(age+1)^(-γ), γ=0.7 (cited in the fold doc §2.5).
- `RESONANT_ORGANISM.md` §3 cautions:
  - The read-in must add each input (d236).
  - "Ringing below the noise cannot be revived" (1/t).
  - A power law buys reach, not content.
  - EP is exact at equilibrium; circulation is not.

**Implications**
- The bank's information side is settled to at least 128 items in canon and about 16 items in the live trace. The depth wall is reading and learning.
- D 11.139/11.140's "horizon 4 matches d301b" is a spurious match (section 10).
- OSCILLATORY_BIOLOGY Lesson 5 says passive ringing is bounded. The biological routes past it are refresh, activity-silent facilitation and NMDA latches. D 11.54 5c says latches are "not in the body; later".

## 3. Cascades, delay lines, traveling waves, gamma memory, bells driving bells

**Nothing in the code or Lean.**
- A grep of all Foundation Lean for delay line, time cell, gamma kernel, traveling wave and inverse Laplace finds nothing. The external gapmap says the same (`docs/reviews/external_review_2026-09-22/gapmap/group_language.md` #41).
- dynamics.py:371-408: each bell is driven only by its own slot through the lit-gated channel. There is no bell-to-bell coupling.

**Closest canon**
- D 11.80:8815, point (4) LAYERS: "A cascade in which fast resonators feed slower, heavier ones (Benna and Fusi 2016's synaptic chain; the piano's double decay, Weinreich 1977) is still a passive medium, so it cannot beat 1/t for the same input power; it can approach the ceiling with fewer driven units ... Not tested yet."
- D 11.54:6614, section 5b: "A physical candidate: units phase-locked to the sensory pattern with log-spaced weak couplings."
- D 11.54 5d: circulation and chirality (NonreciprocalFlow, BoundedNonsettling, CycleWinding).
- d299 clock (D 11.76):
  - Log-spaced inharmonic frequency banks are the best clock.
  - Single-unit thermal horizon is 5-10 tu, and a locked population of 16 reaches about 50 tu.
  - FrequencyChannels.lean (int): detuned_drive_bounded (push at most 2K/|Δ|), resonant_drive (only resonant drive adds up).
  - Phase horizon scales as a²/T (MemoryKernel). Bells at ceiling 8-16 are 64-256 times more phase-stable than amplitude-1 units.
- July `docs/ROUTING_IDEATION_SWARM_2026-07-08.md` cards: theta-gamma ordinal slots, phase precession, traveling waves. All HYPOTHESIS, never run. "Traveling waves are known to be fragile near criticality."
- Model panel 2026-10-21 (D 11.40:5208), Opus 4.6: phase velocity as a temporal index. "Probably wrong because the Langevin noise ... will wash out."
- Parent KV delay-line analysis (`KV_DELAY_QUESTION_STACK_2026-07-27.md`, `RECURSION_AND_UNIFICATION_2026-07-27.md` §1.4, worktree path):
  - A purely non-adjoint seam never destabilizes at zero delay.
  - Delay plus gain Γ>1 escapes settling: tau*=arcsin(s/d)/√(d²-s²).
  - "Round-trip time is necessary and not sufficient; gain is necessary and not sufficient."

**Slot-mediated bells-driving-bells (all collapse or are tamed)**
- awaken (D 11.120:12062): at 1.0 learning collapses, A 0.32-0.39 vs 0.99-1.00.
- class_chord (oracle, D 11.121:12139): sufficient.
- readiness_echo (D 11.122): computed.
- claim_bells (D 11.123:12320): physical. k=1 swamps the reading. k=0.3 gives B-held 0.57 same and 0.094 other. Later repaired (D 11.128-11.138).
- Swarm precedents for collapse: bank pollution loop, added drive, common-mode chord, conjunctive acceptance, late writes, co-lighting.
- The TCM loop gain condition is "owed: Lean" (D 11.89:9316).

**Implications**
- TraceInformation and OscillatorReach assume independent normal modes and an ideal Fisher reader. They do not cover a non-normal cascade, so neither bounds it nor forbids it.
- Nearest noise caution: RetrievedContext.snr_slow_unit_inv_lag:93. A non-forgetting chain accumulates noise linearly.
- A cascade's gain would be lag-localization, not reach. Canon's reach (section 8) is already about N/log N.

## 4. Why earlier trials interfere, and reset/segmentation/quench

**Interference in canon**
- Proactive (BankReadingHorizon Part C, proactive_sum_le:454): older same-kind contexts at lags Pn total at most P^-2a·2a/(2a-1) for a>1/2. With the shared middle removed, the deciding context keeps at least (2a-1)/(2a) at every depth (CenteredReading.centered_context_share_ge:205). The write gate does that physically.
- Frequency code (SoftCeilingBank.strikes_from_rest_norm:133, compressive): frequently struck slots' slow bells sit near the ceiling. Estimate from the soft-ceiling step: about 13 for a slot struck every trial, about 7 for a context struck every 8 trials, against the trace's 8.1 and others' max 10.2. amp_mean removes this (organism.py:878).
- D 11.99:10141 trace 2 (K=2, depth 1): context writes land after the context has decayed, the race-time class-direction share is 0.21-0.34, and write-time 0.08-0.13. The eligibility tag (D 11.100:10203) holds the onset reading to the outcome. Credit across the gap is therefore already local at the target onset.

**Reset, segmentation, quench**
- There is no bank reset anywhere, by design. D 11.80 and RESONANT_ORGANISM say the read-in must add, not reset. The bank is held only during EP windows (bank_hold).
- Slot-level erasers (broadcast, not applied to the bank):
  - The gap (clear_depth 8, decoupled). It "erases lit registers' amplitude, not phases" (LEDGER finding 1).
  - Between-item clear: d253 failed (D 11.36:4756). Dev revise 4/8 to 4/8, fresh 3/8 to 7/8, retain 8/8 to 6/8. "Incumbency was also stabilizing practice."
  - Mouth clear: d287 failed.
  - Quiet mouth: d298 helped.
  - Novelty quench (BRANCH_QUENCH).
- A timing-segmentation idea exists only in biology notes: OSCILLATORY_BIOLOGY Lessons 3 and 5. Reward is already a per-trial broadcast, but in the history world every presentation is rewarded, so reward does not mark the trial boundary.
- LatchWindow.lean (int) `coexist_iff`:149: for the W1 body, coexistence depth is 57.9 at λ=1 and "the measured drives leave the window EMPTY". Two engaged modules cannot coexist under between-module inhibition. A context kept by a lit slot would suppress the race (lam*=4, D 11.20). Maintenance by latch is not available without a separate non-competing layer.

**Implications**
- No canon exists for segmenting or quenching the bank.
- Older-trial interference is bounded for a>1/2, and canon models the shared middle as the main crowder. The write gate removes that crowder.

## 5. Row learning

**Rate and noise**
- RowAveraging.lean (sa):
  - snr_fixed:115: fixed step resting SNR is s²(2-η)/(ησ²), which is 3s²/σ² at η=1/2, whatever the training. The header says a 2% direction rests at about 0.06.
  - snr_avg_unbounded:131.
  - reach_fixed_iff:169 (a constant) vs reach_avg_iff:180 (a power of experience).
  - avgAfter_closer_old_iff:200 and fixedAfter_half_closer_new:225: the price is a stationary target.
- d376 row_average 0.02 failed (D 11.146, probe): oracle gate 0.557 to 0.286, no gate 0.266 to 0.247, recruits of existing slots 119 to 340. The Lean price predicted this. D 11.146 suggests "restart a row's count when its home's assignment changes". That form is not built.
- D 11.145:13968+:
  - Learned rows against ideal class-average rows: cos 0.63-0.66 at D2, 0.28-0.33 at D4, 0.13-0.14 at D6, -0.12 to -0.04 at D8.
  - Ideal rows on the slots that exist give 0.97-0.99 at D2-4, 0.97/0.57 at D6, 0.56/0.37 at D8.
  - "At DEPTH 8 the rows do not learn the history and the slots that would answer each class are not all there."
- D 11.143 post hoc (:13715+): at depth the organism finds answers by recruiting and retiring 20-27 registers per target. Answers wander because mouth avoidance acts while confidence <0.4. The emulation's perfect filing and fixed answers are not what the organism has.
- Contrastive rows (D 11.110:11038, ContextCapacity leaky_closed:156, contrastive_shorter:173): the row settles at 2pμ_S, shorter than the rewarded row when p<1/2. Result: d331 HC was far worse (K=8 0.275).
- row_fail "sure" (D 11.118:11865). deep_floor (D 11.130). 11.151 row_rpe: row step is row_rate × |r-c|. It targets the finding that "the top other row at the target is a filler home's in 94-100% of onsets" (smoke).
- Graded rate for answers: GradedRate.lean (int). Boost is 1+(B-1)(1-c), described as Pearce-Hall and "a Kalman gain does the same" (organism.py:777; D 11.84:9072). No canon applies it to context rows before 11.151.

**Thresholded coherent integration** (CoherenceGatedPlasticity.lean int; ConsistencyThreshold.lean int)
- Coupling strength is the rectified margin max(0,|Z|-ρV), with Z=Σ w_b u_b (phase-locked resultant), W=Σ w_b and V=Σ w_b r_b.
- locked_projection and drift_pos_iff: growth sign equals the consistency criterion.
- noisy_unanimous_resultant_ge extends it to noisy votes. The exact ρ*(N_eff) is zero-parameter. Unobserved entries abstain.
- Result: "every DENSE learner anti-generalizes"; held-out G2 0.88-0.96 vs dense 0.00-0.07. ρ must stay at exact ρ*: "a noise-lowered threshold admits training-consistent spurious entries".
- It was the v0.9.1 consistency organ. It is off in v15 and never used for context rows.

**Other prior art**
- Eligibility tag (D 11.100): a three-factor rule with the onset hold. DelayedSuccessorEligibility.lean (not imported by Foundation.lean by my grep).
- Replay: D 11.54 2d and 6e are scaffold only.
- Benna-Fusi appears only in D 11.24:3870 and Lesson 12, for maturity vigilance, not rows.

**Implications**
- The fixed-step ceiling is a function of the class share. On this trace, with the class share B4 as a proxy for s² (σ²≈1-B4), the ceiling rises from about 0.04 (as built) to about 0.17 (floored). Both are still well below 1.
- With floored B4 about 0.054 (section 11), the class share sits at canon's empirical working edge (D 11.140 post hoc: works at about 0.065, fails at 0.022). Expect marginal learning, not a clean pass.
- The Lean table in D 11.140 (margin ≤ √share) applies to unit rows. Delta rows are uncapped, and |W| reaches 2.6-5.9 (D 11.140 T3). I would not rely on a perfect-row ceiling.

## 6. Write gate and the Gate's R5 revision

**Write gate lineage**
- D 11.146:14075 and `GatedWriteReading.lean` (sa): snr_antitone:41, snr_closed_gate:58 (ratio w²/σ² at every depth), crowding_free_depth:62 (reach grows as 1/ε²).
- Oracle gate (fillers eps=0, D8 seed 105 at 1/4 budget): 0.557. Learned write_gate "successor": 0.719. X1 alone: 0.266. At 1/4 budget the gate lifts 3 of 4 seeds, mean 0.523 vs 0.288. 108 misses.
- Full budget: X2 (X1 + write gate) 0.693 (0.721, 0.891, 0.539, 0.620) vs X1 0.523 (0.714, 0.464, 0.435, 0.482).
- Depth 16/32 at 1/4 budget: nothing learns (gate 0.294, gate + copies 0.245; D32 0.253/0.292; nulls 0.26-0.29).
- Classification: SCAFFOLD (computed pointer T[prev,m]). The physical form is expectation suppression, a learned strike-to-channel coupling. Canon has no such coupling. That is a bank-to-slot loop whose gain condition is "owed: Lean" (D 11.89).
- Canon has no habituation or use-dependent resource other than strike depression (D 11.142). Lean StrikeDepression.lean and DepressedReading.lean (both int).
- Opus 4.5 and 4.7 suggested a random-closure control (suppress 93% of strikes randomly). Canon has the oracle but no random-closure control.

**Gate R5 world mechanics**
- gate.py:106,316: the revised cue is presented 10 times in a row. gate.py:169-180: `evaluate` presents each cue as a block of 24 consecutive same-cue presentations. gate.py:182 `evaluate_routes` already exists and records (cue, register, correct).
- Seed-106 life, from the d376 and d379 JSONs (my read):

  | arm | curve | new rule | restart (new/old) | phys_gate_opened | recruit_none | sibling_none | recruits_new | sibling_failures | allocated |
  |---|---|---|---|---|---|---|---|---|---|
  | X0 (d376) | 0001111111 | 1.00 | 1.00/0.00 | 1 | 0 | 0 | 1 (+1 existing) | 2 | 25 |
  | X1 (d376) | 0001111111 | 1.00 | 1.00/0.00 | 1 | 0 | 0 | 1 (+1 existing) | 2 | 25 |
  | X2 (d379) | 0001111111 | 0.50 (20→0.25, 40→0.58) | 0.21/0.46 | none | 1 | 1 | 1 | 2 | 26 |
  | X2D | 0001111111 | 0.33 (20→0.04, 40→0.42) | 0.17/0.67 | none | 2 | 2 | 2 | 4 | 27 |

- X0 and X1 are identical in the Gate (recency_period does not matter there). Seeds 107 and 108 pass in both arms without the evidence gate opening: a new sibling takes the cue (recruits_new 1-2).
- D 11.147:14302 ruled out self-succession (successor_distinct fails). D 11.150:14449 says the evidence gate never opened in X2 and X2D, so their correct answers "were likely the avoidance of failed actions, not a revised memory".

**Canon that bears on the pattern "practice learns it, the frozen test does not, more practice does not mend it"**
- D 11.35:4613 (d252, on the pre-physical FEMSG): "Practice and test differ only in what precedes the cue. Practice presents the revised cue back-to-back, so the last writer is the incumbent. A refile makes the copy the last writer, and the copy keeps every later practice episode. At test the cue follows other cues, so the stronger key wins, and that is the old home's." Item 4: "The old home never sees the practice failures after the copy's first win, so no gate statistic can reopen it."
- D 11.40:5208 (d257): "Under reward, protection and revision genuinely conflict, and practice does not resolve it ... The old memory is never explored: held failures write nothing, and refiled ones go elsewhere."
- D 11.130:12640: a marked sibling at the gain floor still beats spares in the recruitment race and still routes. That gives recruit_none, and `recruit_exclude "marked"` (X) fixes it. "In a world whose readings never repeat (the Gate's), ... X should do nothing there."
- D 11.118-11.119 (sibling search with `sibling_recency`, i.e. the sibling search asks for a recent reward):
  - d346 trace R5: "NONE [of 40 revision failures] with a recent reward trace". Memory kept its answer, siblings took trials, and the old answer returned after restart.
  - d346b smoke: FS4R revision 1.00 and 0.83, restart new 1.00/0.92, old 0.00/0.12. Even with the guard, R5 was seed-fragile in canon.
- D 11.103 (reward trace e^-1), D 11.146 / CueTimeWindow.lean (sa) `break_stale`:137: trace is stale at age ≥ N·M. R5's break is about 576 presentations against a window of at most 36.
- D 11.67-11.68 (quiet mouth, clear the answer when the evidence gate opens), D 11.77 (directional write, "closed loop" of an empty register), D 11.84 (avoidance: transient Hermitian mouth-mouth term, a reward clears it).
- D 11.56 v4: the mouth's held answer survives every clear. D 11.87 / d308: R5 passed on 15/16 fresh seeds. Seed 324 scored 0.33 at 10 trials and reached 1.00 by 20, which differs from seed 106's failure to recover.

**Implications**
- Gate counters, distinct from X1's, plus the old schedule asymmetry (back-to-back practice vs test) and the recruit_none mechanism, make the "revision learned by avoidance and the mouth, not by a revised home" reading consistent with canon. I did not verify it. The existing instrument `evaluate_routes` at gate.py:182 would show which register answers c* before and after revision in X1 vs X2.
- Seed-106's X0=X1 vs X2 divergence appears earlier: X2 allocates 26 slots and X1 25, with different born_open counts. The R5 fragility probes (D 11.150) address whether this is the organism or the gate.

## 7. Physical constraints

- LEDGER (`O/LEDGER.md`:1-30): PHYSICS = oscillator dynamics; BROADCAST = one signal for all units, no address; COMPUTED = a decision about a particular memory (owed to physics).
- D 11.102:10349 closure rule: a stage CLOSES only when its primary mechanisms are physics or broadcast; "Primary" is shown by a knock-out. Michael confirmed on 2026-10-27 (D 11.109): broadcasts count as physics; closure covers what a stage adds; a per-slot gain set at onset from couplings counts as physics.
- Substrate vision (memory note substrate-vision-2026-10-11): classes are substrate dynamics, global broadcast scalar, temporary scaffold.
- Hermitian and directed couplings:
  - Cancellation.lean (int): a directed affinity inside H cancels. The escape it forces is "a fast NON-GRADIENT overlay ... OUTSIDE ∇H".
  - NonreciprocalFlow.lean (int): a directed real field has no C² scalar potential.
  - NullBroadcast.lean (int): a bond-symmetric global scalar times an antisymmetric trace projects to zero. A per-site differenced signal does not.
  - ReciprocalBackAction.lean (int): torque_reciprocal. Any EP-legal readout term pushes back on its input. "A feedforward (non-reciprocal) readout has no such ceiling."
  - `docs/DELTA_QUESTION_2026-07-08.md`: a directed real coupling cancels, a Hermitian phase twist J·e^{iδ} survives and is EP-trainable (so chirality via δ is legal).
- Bank status: the bells are outside the EP energy (read-only channel, bank held during EP windows). A bell-to-bell chain would be a one-way overlay of the same kind.
- Non-normal amplification: TraceInformation says EP "excludes" non-Hermitian couplings. That applies to couplings inside H. No canon file tests a bell cascade.
- Rectifiers already canonical: lit threshold (LIT=0.553, SoftCeilingBank.quiet_slot_only_decays:141), FeedforwardScreen rect (above-floor drive), CooperativeExcitation.lean (NMDA-style cooperative term).
- read_floor's physical form (organism.py comment): one inhibitory pool per rate band, a broadcast within the band. That fits canon's closure convention, since the normalization is already a divisive broadcast (D 11.109).

## 8. Scaling

**OscillatorReach.lean (sa)**
- reach_le_power:113, reach_le_count:125: t ≤ N c0² τ²/(2eTI), linear in the number of oscillators.
- bankInfo_ge:196, bank_reads_of_le:224, bankInfo_le:239, bank_reach_le:258: n copies of a log-spaced bank reach about N/log N within e·b·(M+1). Rates needed grow as log(reach).
- Scope: independent modes, ideal reader, no crowding. "Once the predictable items stop writing."
- bank_copies is built (D 11.146). Batch 4: depth 16 with gate and copies 2 gave 0.245 (nulls 0.289/0.263); depth 32 gave 0.292. "Cannot show here" because nothing learns.

**scale/REPORT.md** (`O/scale/REPORT.md`)
- 10,000,128 oscillators, every one stepped: 5.1 ms/step on a fused Metal kernel (about 2e9 updates/s). A whole evaluation presentation took 16.4 s.
- 1M event-driven: 135 ms per evaluation presentation, 239 ms per learning presentation. Torch matches numba to 4e-15 over 10,400 steps.
- QuietBellClosedForm.lean (int): lazy quiet-bell jump exact in law, and composes.
- Limits are physics, not compute:
  - Chance key matches above fixed floors.
  - The quiet registers' summed push on the senses (E): 0.08 at R=64, 5.2 at 4,096, 191 at 125k.
  - The reading's noise floor (point 4).
  - The dense C and ctx_w cannot be stored at 125k.
- THRESHOLDS: with floors (a), lit-gated feedback (b) and thresholded reading (c) all on, R=125,000 runs at the R=64 operating point (7.8 race candidates, senses 1.84, right memory 16/16). Each option fixes only its own term, so all three are needed.
- Learning at scale and rows relearned under the thresholded reading are "Not checked".

**Implications**
- Depth needs only O(log) rates (D 11.95 addendum: each pair of slower rates multiplies reach about ×9). Millions of oscillators buy breadth and noise averaging.
- The first wall at scale is the same read noise floor as tonight's depth wall.

## 9. Panel proposals against canon

(Panel answers are in `/private/tmp/claude-501/.../scratchpad/panel_depth/round1/`: Opus 4.5, 4.7, 4.8 and Fable 5 had finished. Opus 4.6 and Fable 5.1 had not.)

| proposal | canon status |
|---|---|
| above-thermal gated reading | THRESHOLDS (c), D 11.99:10181, REPORT pt 4. Online relearn untested. |
| per-band normalization | D 11.145 offline: about 0.07 flat, halves D2, "no fixed reading escapes the trade", unthresholded only. |
| running mean cancels the context | Rationale in organism.py:878 and D 11.107 (mu 0.72 without adaptation). 11.151 smoke at D4 says it does not cancel (0.66 vs 0.49). |
| phase-coherent reading | 11.151 smoke at D4: complex = amplitude (0.49). D 11.107 geometry: complex-bell margin +0.31 vs envelope +0.40. Canon supports resonant addition (FrequencyChannels) and heavy bells' phase stability (MemoryKernel). Needs ω≠0 for lag. |
| cascade / gamma / time cells | Silent. Only D 11.80 (4) and TraceInformation scope. |
| traveling waves / dispersive chain | Silent. July swarm cards, HYPOTHESIS. |
| inhibition between bells | Only between-slot inhibition exists (SpineInhibition.lean int, FeedforwardScreen). |
| Benna-Fusi two-timescale row | Cited only for maturity vigilance. RowAveraging price applies. |
| eligibility traces | Already built: the onset tag (D 11.100). |
| replay | Scaffold only (D 11.54 2d, 6e). |
| Kalman-like step | GradedRate for answers; row_rpe (11.151) now. |
| relative fold bar | Ties known (D 11.140 post hoc). |
| reopen gate on failure | Not in canon. ConfidenceSurpriseGate/LeakySurpriseGate exist as units. |
| two-stage test (floor, then slow rows) | Matches THRESHOLDS "rows relearn" gap. |

## 10. Stale, inconsistent, or risky statements in canon

- **D 11.139:13337 and 11.140:13423** say the depth-4 horizon "matches d301b's readout of the bank (4 back 0.87, 8 back 0.64)". d301b used the normalized read-in, superseded by d301c (additive, 64) and d317 (the organism's real bank, 0.99 at lag 64 and 0.95 at 128). The match is spurious and reads as if the bank is bounded near 4-8.
- **Active-set kernel.** d369-d374 and the claim runs d347, d353, d360, d368, d370 ran on it. The trap hit 4 of 895 stored runs. D 11.145:13968: per-seed outcomes at depth move by up to 0.18 under any numerics change. D 11.144's "training budget REFUTED" rests partly on active-set runs. D 11.144's "split_recent 84 ruled out" was withdrawn.
- **Single-seed 1/4-budget probes** are weak. At D8 seeds 106 and 108 more than doubled from 1/4 to full budget (X2: 0.549 to 0.891, 0.281 to 0.620). X1 itself rose from 0.288 to 0.523. S1-S4 are one seed at 1/4 budget, with per-seed noise of about ±0.18 (D 11.146 says so).
- **GatedWriteReading** uses one σ². The organism's reading has σ² as a sum over about 340 quiet bells.
- **OscillatorReach and TraceInformation** assume independent normal modes and an ideal reader. They do not bound a learned, normalized reading or a non-normal cascade.
- **RowAveraging's** premise (stationary target) fails under the sibling search. The theorem itself stands and predicted the d376 failure.
- **11.130**: `recruit_exclude` X is "inert in the Gate". Whether it is inert in R5's same-cue run is unknown.

## 11. Checks I ran on tr_wg_d16.json.trace.npz (384 evaluation readings, 8 contexts, band-major R=64)

- Reproduced the brief: as built whole-reading leave-one-out nearest-centroid (LOO8) 0.44; per-band LOO8 [0.15, 0.15, 0.74, 0.79, 0.62, 0.53]; band power [0.695, 0.189, 0.081, 0.029, 0.005, 0.000].
- Floor variants (LOO8, B4 = class share on class = context mod 4):

  | variant | LOO8 | B4 | bells nonzero per row |
  |---|---|---|---|
  | as built | 0.44 | 0.0146 | 384 |
  | positive only | 0.63 | 0.0140 | 158 |
  | k=2, per-reading mean|d| spread | 0.83 | 0.0294 | 17 |
  | k=3, per-reading mean|d| spread | 0.85 | 0.0536 | 9 |
  | k=4, per-reading mean|d| spread | 0.73 | 0.0546 | 4.6 |
  | k=3, whole-band mean|d| spread | 0.86 | 0.0526 | 9.1 |
  | k=4, whole-band mean|d| spread | 0.70 | 0.0510 | 4.7 |
  | k=3, whole-band MAD spread | 0.89 | 0.0596 | 18.2 |
  | k=4, whole-band MAD spread | 0.90 | 0.0701 | 14.5 |
  | canon thermal-model floor, k=2 | 0.83 | 0.0293 | 34.7 |
  | canon thermal-model floor, k=2.5 | 0.89 | 0.0413 | 28.1 |
  | canon thermal-model floor, k=2.88 | 0.91 | 0.0509 | 25.2 |
  | canon thermal-model floor, k=3 | 0.91 | 0.0540 | 24.4 |
  | canon thermal-model floor, k=3.5 | 0.91 | 0.0653 | 22.2 |

  The thermal-model floor uses THRESHOLDS' sigma_read ratios per band, calibrated by one robust spread of the fast band per reading.
- The mean|d| spread is contaminated by strikes: k=4 collapses to 0.70-0.73 with it, while MAD stays at 0.90. The organism's `_squelch` uses mean|d|. k=3 is safe either way; k=4 is not.
- Class share: B4 0.0146 as built (below d371's failing line 0.022) to 0.054-0.065 floored (about the d371 working line 0.065 at DEPTH 4). B4 includes a sampling floor of about 0.007.
- Context-home bells' power share: median 3.2% as built (the brief's 3.5%) to 20% at the thermal floor k=3. Home-bell deviations in robust band spreads: [-0.6, -0.7, 4.3, 8.6, 9.6, 8.7] by rate (1, 1/3, 1/9, 1/27, 1/81, 1/243). All four slow bands are detectable well above 3 spreads.
- Centering amplification law (CenteredReading) holds: predicted 1/(1-σ) with σ the shared share. As built σ=0.065 (centering buys at most ×1.07). Floored σ=0.128, predicted B 0.0619, measured 0.0631. With the gate, centering has little to remove, so row_center is mostly moot.
- Between-class power in the as-built reading is partly noise sampling: 41% sits in the fast band that decodes at chance.

Cheapest canon-sourced checks not in tonight's plan:
(a) `evaluate_routes` on c* for X1 vs X2 at seed 106, before and after R5;
(b) a thermal-model floor option, not data-driven, in the organism;
(c) the row steps graded by the slot's confidence, which canon has only for answers.

Key absolute paths
- `/Users/parzival/workspace/foundation-organism/experiments/lm_core/nursery_gate_v0/v15/DESIGN.md`
- `/Users/parzival/workspace/foundation-organism/experiments/lm_core/nursery_gate_v0/v15/RESONANT_ORGANISM.md`
- `/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/organism.py`
- `/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/dynamics.py`
- `/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/gate.py`
- `/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/LEDGER.md`
- `/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/scale/REPORT.md`
- `/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/scale/THRESHOLDS.md`
- `/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/scale/thresholds.py`
- `/Users/parzival/workspace/foundation-organism/Foundation/Rung0_Substrate/` (BankReadingHorizon, TraceInformation, PowerLawTraceBank, PowerLawMemoryHorizon, MemoryKernel, SoftCeilingBank, FeedforwardScreen, RetrievedContext, ReadInNoise, HeavyReadIn, OscillatorReach, RowAveraging, GatedWriteReading, CenteredReading, CueTimeWindow, CoherenceGatedPlasticity, ConsistencyThreshold, LatchWindow, FrequencyChannels, QuietBellClosedForm, Cancellation, NullBroadcast, ReciprocalBackAction)
- `/Users/parzival/workspace/foundation-organism/docs/TMEM_CAPACITY_2026-07-05.md`, `EDGE_MEMORY_V2_VERDICT_2026-07-05.md`, `DELTA_QUESTION_2026-07-08.md`, `ROUTING_IDEATION_SWARM_2026-07-08.md`, `living_mind_paper/05_memory_criticality.md`
- `/Users/parzival/workspace/oneirocom/project89/worktrees/fable-geometric-transfer/06_intelligence/coherence_lattice/coherence-lattice-compression/docs/analysis/` (RESONANCE_FOLD_SELF_2026-07-27.md, KV_DELAY_QUESTION_STACK_2026-07-27.md, RECURSION_AND_UNIFICATION_2026-07-27.md)
- `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/coherence-lattice-compression/docs/analysis/FULL_PHYSICS_LOOP_2026-07-22.md`
- `/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/trace/tr_wg_d16.json.trace.npz`