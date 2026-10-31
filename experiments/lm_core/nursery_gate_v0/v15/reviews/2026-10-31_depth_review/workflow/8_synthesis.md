SYNTHESIS: WHY NOTHING LEARNS AT DEPTH 16, AND WHAT TO DO ABOUT IT
(worktree eee792656, 2026-10-31 03:25. Read-only: no simulations, nothing edited. The only computation was light numpy on the saved traces; my scripts are listed at the end.)

Where tonight stands. 11.152 already builds three of the options this synthesis ranks: POOL (read_pool), the thermal floor source and recency_break "clip". Running now: S3 (floor 3, no gate) ends about 03:25 and S1 (floor 3, gate) about 03:37. d377 has 6 jobs (cap 5). The 11.152 twin suite, P1, P2, P3 and the R5 route lives are all still queued, behind S2, S4 and the R5 fragility lives.

## 1. The diagnosis

**First principle, made operational.** A memory can push a slot only with free energy: ringing above the thermal bath and above its own habit. A bell at equilibrium can do no work on a reader.
- The bank's write side already obeys this: only a lit slot strikes.
- The reading did not. Every bell's deviation acted, the fast bells were read loudest, and the sum was divided by its own length. So the thermal energy of idle fast bells became the force on the slots.

**What the depth-16 gate trace already proves** (seed 105, quarter budget):
- **The information is in the bank.** The 1/9 and 1/27 bands decode the context at 0.74-0.79. The bank itself holds keys at lag 128 (d317: 0.95).
- **The reading drowns it.** The two fastest bands hold 89% of the reading's power and decode at chance (0.15). The context home holds 3.5%.
- **The class share is below the line where learning fails.** The class's share of the reading's power (B as defined in D 11.140; I recomputed it) is 0.015.
  - d371's failing line is 0.022 and its depth-4 working value 0.066.
  - Depth 8 with the gate, which does learn (0.47 at a quarter), sits at 0.036.
- **The rows learn the noise.** In offline relearns, 64-85% of each row's |W|² lands in the noise-only bands.
- **The matches scatter**, with sd about 0.29 against the 0.15 bar.
- **So sibling routing is close to a coin flip:** 15 homes for 8 contexts, 134 re-recruitments.

**A second chain, specific to the gate** (I checked this in the presentation log):
- With the fillers silent, the reading barely changes within a trial.
- Routinely rewarded rows grow along it until |W| reaches about 1/|ā| ≈ 3.9. They then match the target's reading at +1.1, are lifted everywhere, and get co-lit: 988 multi-lit outcomes against X1's 61.
- Shared credit then ties the two duplicate filler homes born at trials 0-1 (homes 20/50 and 12/40):
  - With the gate their switch rate rises from 0.07 in the first twelfth of training to about 0.5 from the second sixth on. In X1 it stays 0.00 for the whole run. Depth 8 with the gate shows the same thing, later.
  - Each duplicate's successor estimate splits, so each strikes at about 0.5 at random.
- Under a pooled reading this trial-to-trial nuisance takes 32% of the power. The previous trial's TARGET home takes 20% and the context 28%.

**A third limit, specific to running without the gate:** register capacity. X1 at depth 16 ended with 63 of 64 registers in use, recruit_none 51, and only 8 target memories.

**Against the three-part diagnosis:**
- (a) Thermal noise dominating the reading: right, and first-order.
- (b) Earlier contexts interfering: minor at depth 16. Under a floored reading the previous context holds about 2% of the power. The large above-floor interferers are the previous trial's target (at lag D+1) and the duplicates. Only slot identity (the rows) or silence can separate them.
- (c) Fixed-step rows capped: wrong as stated.
  - The delta rule on unit readings is normalized LMS. The share sets the convergence time, about 1/(η·s²) consistent writes (roughly 130 as built, 30 floored); it is not a resting cap.
  - The organism's rows are under-written because their homes churn.
  - RowAveraging stands for its own leaky-imprint model; 11.146 over-applied it.
- Not binding yet:
  - The bells run at 0.515 of their nominal rate: 16 of every 33 time units are held in the EP windows (verified in organism.py). Effective e-folds are 1.9, 5.8, 17.5, 52, 157 and 472 presentations.
  - The single 100-presentation habit clock. It will bind from depth of about 100.

**One principle covers every channel: only departures from equilibrium may act.**
- Writes: only on surprise (expectation suppression, the gate's physical form).
- Reading: only above the bath and the habit (floor plus slow mean).
- Couplings: only on reward beyond expectation (row_rpe).
- Revision: only on failure beyond expectation (the evidence gate).

Each defect found tonight is a channel that let equilibrium act: thermal energy in the reading, routine reward in the rows, and in the R5 recency window a long break counted as part of the slot's usual gap.

## 2. Ranked mechanisms

### M1. The free-energy reading (POOL; built, 11.152). Tonight.
- **Principle.**
  - Only free energy passes: a barrier at the thermal extreme-value line.
  - Each timescale is its own channel with its own shunting pool, so no band sets another's scale.
  - Each band's voice falls as τ^(-1/2). That is BankReadingHorizon's critical exponent: proactive interference is bounded only for a > 1/2, and the oldest of D items keeps a share of at least (1-2a)/D only for a < 1/2.
  - So a lone item's influence falls as age^(-1/2) out to the slowest band. This is a power-law memory read, by construction.
- **Rule.**
  - u = (|z| - m)/σ_r, with σ_r from the temperature alone (0.146 to 0.079 by band; quiet bells measure 0.97-1.09 of the model).
  - e = u·[u > k]; r = e/(σ_p + ‖e_band‖); r ← r·min(1, (w_r/w_1/9)^a); a = r/‖r‖.
  - The barrier: k = (√(2 ln(N_band/δ)) - 1.2533)/0.655, in deviation sds. This is ThermalReading's σ√(2 ln(N/δ)) on |z|, translated to d = |z| - m. It reproduces THRESHOLDS' 3.35 at N=384 and 4.31 at 4,096.
- **Classification:** physics plus broadcast.
- **Signature, offline on tr_wg_d16:**
  - LOO 0.44 → 0.91; class share 0.015 → 0.066, the depth-4 working level.
  - 25 of 384 bells nonzero.
  - Fast-band false passes 0.37 + 0.54 per reading at k 3; 0.13 + 0.27 at k 3.5 (LOO 0.90, share 0.071).
- **Without the gate (tr_x1_d16):** share 0.002 → 0.021 at a 0.5, 0.053 at a 0, 0.011 at a 1. The fillers' fixed fast-band pattern keeps full voice and holds 88% of the power at a 0.5.
- **d371 no-gate traces, a 0.5:**

  | depth | as built | POOL |
  |---|---|---|
  | D2 | 0.15 | 0.12 |
  | D4 | 0.066 | 0.087 |
  | D6 | 0.022 | 0.077 |
  | D8 | 0.010 | 0.058 |

  Depth 8 with the gate goes from 0.036 to 0.084.
- **Online signature:** training rises over the eighths; the target home's row match climbs past the best other row; homes per context fall toward 1-2; in_use falls.

### M2. Credit only for surprise (row_rpe; built, 11.151). Tonight, as a new arm.
- **Principle:** three-factor learning. A coupling grows by how much the ringing predicts success beyond the slot's expectation. That cuts the chain from routine rewards to universal +1 rows, co-lighting, shared credit, duplicate ties, split gates and leaked strikes.
- **Rule:** ΔW = row_rate·|r - c|·(t - W·a)·a.
- **Classification:** physics.
- **Signature:**
  - The best other row at the target falls from 1.1 to 0.4 or less.
  - outcome_lit_multi falls from 988 toward 100.
  - The duplicate filler homes stop alternating (switch rate below 0.1, channels toward 0).
  - Offline, silencing the duplicates lifts the pooled share 0.066 → 0.102. Also silencing the previous target gives 0.154 (ceiling 0.25).
- **Costs:**
  - Slower early learning, 1.5-2x in the learning lens's joint toy.
  - Context-free slots keep short rows, so watch the sibling routing.
- **Test:** P2 + row_rpe, one 0.8 h slot. Add a lit-set log if possible.

### M3. A break is judged by the window before it (recency_break "clip"; built, 11.152). Tonight, 4 min per life.
- **The bug.** _hear_own_cue folds the gap into the usual gap before _reward_recent reads the trace. I read the code and it does this. The result is τ = (N-1)·p_old + gap ≥ age, which violates CueTimeWindow.break_stale's hypothesis.
- **Classification:** a correction of an existing slot-local slow unit.
- **Signature:**
  - X2-106: phys_gate_opened at least 1, new rule at least 0.9, old rule after restart at most 0.1.
  - X1-108: follows X0's path.
- **It is not inert.** The smoke showed 16 clips in 40 trials, a birth transient. Re-run X1's battery before adopting it. The critic's minimal variant (keep the order, skip gaps longer than N·p) is bit-identical until the first long gap.

### M4. Duplicate hygiene. Later, only if M2 leaves the alternation in place.
- **Principle:** one cue, one home, unless the rows separate contexts.
- **Rules:**
  - (a) The canon merge (DuplicateHygiene, d249), restricted to same-key homes whose rows do not separate.
  - (b) Learn the successor on key engagement, so duplicates and siblings close together. Expectation should predict the stimulus, not the memory slot.
- **Classification:** scaffold as built.
- **Signature:** the duplicates' channels go from 0.5 to about 0, and the pooled share rises about 55%.
- **Cheapest test:** the cue-level oracle (d376 probes/probe_oracle.py) at depth 16 with POOL.

### M5. Habit on each band's own clock. Later, needed for depth of 64-100 or more.
- **Principle:** "now" must scale with the bell.
  - With one 100-presentation habit, a single strike's deviation crosses zero at about 37, 71, 124 and 197 presentations (bands 1/9 to 1/243, at the effective rates), whatever bells are added.
  - Emulator: depth 256 gives 0.10 as built against 0.85 with per-band habit.
- **Rule:** A_k = max(100, c_A·τ_k), with c_A 1-3 and the warm-up counted per slot. A global count would leave late slots unsettled for thousands of presentations.
- **Classification:** physics.
- **Test:** probe_trace2 at depth 32, comparing current-context and previous-context contrast per band, with and without. Then raise MAX_FILLERS to 63 for depth 64.

**Deferred or rejected:**
- **Cascades:** a one-way chain loses the strike in transit (offline: chance for a log-spaced chain struck at its first bell, 0.49 for a passive same-rate chain), and a Hermitian chain is Purcell-limited.
- **Complex rows:** no gain now (complex decode = amplitude decode, 0.49 and 0.49).
- **Detuned phase clock:** only for same-slot timing; a later world.
- **Partner bells:** 11.152 calls them "Hermitian". As written (dz = iJp) the coupling is a conservative exchange. In the organism's gradient convention with real symmetric J, one mode grows once J > λ.
- **Averaging or Benna-Fusi rows:** RowAveraging's stationarity price applies.
- **Replay:** scaffold only.
- **Inhibition between bells:** the pools subsume it.

### Is read_floor the right first test, and what k?
- It is the right principle in a form to control with, not to decide on. Keep S1 and S3: they are the matched controls for P2 and P1.
- S3 should fail: the floor keeps the fillers' strikes (offline decoding 0.35-0.56, share ≤ 0.001).
- S1 is marginal. Offline its share is 0.054 against POOL's 0.066; strikes inflate its data-driven spread; the loss weights amplify fast-band false passes.
- k for the data-driven source: 3 only. At k=4, strikes inflate mean|d| and decoding collapses to 0.70-0.73. k=2 lets too much through (share 0.029).
- k for the thermal source: 3 as queued (δ ≈ 0.36 false passes per 64-bell band per reading). 3.6 is the δ=0.1 line and halves the fast-band false passes at no offline cost. The barrier must grow with N: 6.8 deviation sds at 10⁶ bells per band.
- Drop S4. Run S2 only if a slot idles.

### Tonight's order (two to three development slots)
1. P2 (gate + POOL): the likeliest positive.
2. X2c-106, then X2-106's routes as built. These take about 4 min each; run them in the first free gap.
3. P1 (no gate + POOL, at 64 registers):
   - Read in_use and recruit_none before reading a negative. If in_use ≥ 60 or recruit_none ≥ 20, rerun at registers 128 and bank 768.
   - If it is flat while its pooled reading decodes (probe_trace2 now records _read_bells; LOO above 0.8), run a=0. Note that the critic's learning proxy favoured a=0.5, against my share numbers.
4. P2 + row_rpe.
5. P3 (depth 8, no gate + POOL).
6. The R5 fragility lives.

**Rough predictions.** The offline proxies (0.90-0.95) are ceilings. As built, the organism realized only 0.2-0.45 of a proxy's margin over chance.
- P2: 0.40-0.60.
- P1: 0.30-0.45, if capacity holds.
- P3: 0.45-0.65.
- S1: 0.30-0.40.
- S3: 0.27 or less.

## 3. Seed 106's revision failure

**The practice curve says nothing about the memory.** 0001111111 appears in every arm. It is mouth avoidance (3.0, keep 0.8) stepping through the three wrong actions. The memory evidence is the frozen test (learning off, 24 presentations per cue) together with phys_gate_opened.

**Best hypothesis: the recency bug, with the gate tipping the match.**
- At R5's first trial the break (about 1,300 presentations) stretches the window it is judged by, so the pre-break reward reads as recent by about 3-5%.
- _sibling_failure then files the miss as a sibling failure if the old home's onset match is below 0.15.
- X1-106's match was above the bar: own failure, the gate opened, 1.00.
- The gate had perturbed X2's whole life (26 slots allocated against 25), and its match fell below the bar. Result: a sibling failure, then recruit_none.
- The evidence gate never opened, the old answer was never cleared, and the frozen test split: 0.50, and after restart old 0.46 against new 0.21.
- The same bug sent X1-107 and X1-108 down the sibling route in d376 (phys_gate_opened went from 1 to 0). They passed only because the newborn happened to win the test.

**What is not explained.** By trial 2 the window has shrunk and the trace is stale (age/τ about 1.2). Trials 2 and 3 should then have been two own failures and opened the gate. Either another register won them, or my reading of the routing is wrong. The whole-life counters cannot place events inside R5.

**The decisive checks.**
1. X2c-106 (queued).
   - If it revises (phys_gate_opened at least 1, new rule at least 0.9, old rule after restart at most 0.1), the bug is the cause.
   - If not, the race at trials 2-3 is the cause. The remedy then lies in recruitment: no newborn takes a revised cue before the old home has had two own failures, or the old home is re-tested after the newborn's first win (d252 item 4).
2. A per-trial log added to r5_routes.py. For each of the 10 trials:
   - the winner, and whether it is the old home;
   - its onset match against 0.15;
   - confidence and surprise before and after;
   - the trace's age/τ and its verdict;
   - the route taken, the recruit result and any gate events;
   - in X2, the channel of c*'s home.
3. The queued as-built routes for X2-106 distinguish two cases:
   - one holder, the old home with a mixed answer: a single register, correct about half the time;
   - two holders racing: two registers, with correctness following the register.

**Audit** d377's fresh-seed R5 results for phys_gate_opened 0 combined with old_rule_after_restart > 0.

## 4. Roadmap

**Budget.** Depth costs rates, O(log T) bands, not oscillators. Oscillators buy breadth and noise margin. Floors and pools keep each band's share independent of N: THRESHOLDS found the depth-2 share at R=125,000 stays 0.49-0.53 floored, against 0.002 as built.

**Depth 16-32 (now).**
- POOL + row_rpe + clip.
- If positive: seeds 106-108, then the guards:
  - d369 depth 2-6 with X1 + POOL;
  - the K32 world (context at lag 1; POOL gives the slow bands 10-30x their as-built voice, which is d372's a=0 collapse risk);
  - the Gate R1-R6 with clip;
  - the transfer world, only after defining how claim bells enter the pooled reading.
- Then depth 32 at 128 registers, and full budget.
- If P1 holds without the gate, depth 16 closes on physics plus broadcast.

**Depth 64-128.**
- Raise MAX_FILLERS from 31 to 127. Add M5.
- Run a varied-filler world. Nothing can silence unpredictable fillers, so slot identity must carry the decision. With near-orthogonal home patterns, LMS cost grows roughly linearly with the strikes sharing the deciding band: a power-law cost, not a wall.
- Lean owed:
  - the pooled-share law;
  - LMS convergence and misadjustment for delta rows;
  - the age^(-a) influence of a lone item;
  - a Purcell no-go for Hermitian cascades.

**Depth 256-1000.**
- Add 1/729 and 1/2187 bands (effective e-folds about 1,400 and 4,200 presentations). M5 becomes essential.
- Use a detuned phase clock (ω = Qγ) only if a world needs same-slot lag discrimination.

**Millions of oscillators.**
- The barrier rises from 3.0-3.6 to 6.8 deviation sds at 10⁶ bells per band.
- Quiet bells are stepped lazily and exactly (QuietBellClosedForm). The reading is sparse.
- Rows grow synapses only onto bells that were above the floor at their writes, so storage scales with writes × passes rather than R² × rates.
- The race's floors and lit-gated feedback already scale (THRESHOLDS a and b; 10M oscillators at 5.1 ms per step).
- Power law in time comes from log-spaced rates, the τ^(-1/2) band voice and per-band habit.

## 5. False negatives and false positives

**False negatives (likely):**
- "Depth 16/32 learns nothing." Measured while 89% of the force was thermal; one seed at a quarter budget; X1 at depth 16 also ran out of registers.
- "Copies and doubled bells don't help." Under global normalization more quiet bells drown the same strikes (ThermalReading share_bound_tendsto_zero).
- D 11.145's "the limit is the learning." It used unthresholded readings. Rows relearned on pooled readings reach 0.87-0.95.
- d372's read exponent 0.5. It ran without a floor; under a floor it becomes POOL's prior.
- RowAveraging's cap as the reason rows fail. Rows are under-written by churn, not capped.
- d374 row_center. Worth one retest if P1 is flat, since 88% of P1's reading is a constant filler pattern that per-row centering would remove.

**False positives (likely):**
- The gate's 4x speedup. It is partly a normalization effect, and the gate destabilizes filing. The random-closure control was never run.
- d376 G3 "X1 passes R5 on 4 of 4". Two passes came through a newborn because of the recency bug.
- The R5 practice curve as evidence of revision.
- The panel's cascade consensus (5 of 6 models).
  - One-way chains lose the strike in transit.
  - Hermitian chains are capped at γ_b/γ_a per stage.
  - Parallel striking is already the efficient write.
  - Linear rows over a floored per-band reading can already form the finite-difference (Post) inverse-Laplace operators if lag tuning is ever needed.
- Phase as the missing channel. Struck phases are reproducible (resultant 0.99-1.00), so phase carries only slot identity here.
- "The slow mean cancels the context." Refuted at depth 4 (0.66 against 0.49); it becomes true only past about 100-200 presentations.
- "The noise scaling is unphysical." Refuted: T is flat by construction.
- The closed transfer stage's claim bells. They decay by elapsed/PRESENTATION_TU, and elapsed counts the held EP windows. That gives e^-3 per learning presentation but about e^-1.5 per evaluation presentation. Worth an audit.
- 11.149's e^(-16/243) arithmetic. The bells run at about half their nominal rate.

**Caveats.** Every positive number here is offline: banks frozen as recorded, ideal siblings in the proxies, one seed at a quarter budget. Online filing (recruitment, the 0.15 bar calibrated under the old reading, register capacity) is the main unknown.

Scripts, in /private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad/synth/:
- s1_pool.py
- s2_share.py
- s3_pres.py
- s4_who.py
- s5_prior.py