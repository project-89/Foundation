# Opus 5.5 Independent Adversarial Audit — `d399_wseq_v22_falsifiers`

- **Model:** `claude-opus-5-5` (1 independent agent, `--tools ""`)
- **Cost (USD):** `$3.8280866`
- **Usage:** `{"input_tokens": 2, "cache_creation_input_tokens": 222932, "cache_read_input_tokens": 34913, "output_tokens": 101882, "output_tokens_details": {"thinking_tokens": 91674}, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 222932, "ephemeral_5m_input_tokens": 0}, "inference_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 101882, "cache_read_input_tokens": 34913, "cache_creation_input_tokens": 222932, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 222932}, "type": "message"}], "speed": "standard", "fallback_credit": null}`
- **ModelUsage:** `{"claude-opus-5-5": {"inputTokens": 2, "outputTokens": 101882, "cacheReadInputTokens": 34913, "cacheCreationInputTokens": 222932, "webSearchRequests": 0, "costUSD": 3.8280866, "contextWindow": 1000000, "maxOutputTokens": 128000, "thinkingTokens": 91674, "cacheCreationEphemeral5mInputTokens": 0, "cacheCreationEphemeral1hInputTokens": 222932, "canonicalModel": "claude-opus-5-5", "provider": "firstParty", "costBasis": "list"}}`

---

# Adversarial audit: `d399_wseq_v22_falsifiers`

## Verdict: **PASS-WITH-REPAIRS**

The numbers hold up. Every summary value in `REPORT.md` that I could check against the disclosed `results_fresh.json` matches. The per-seed table reproduces the headline means. The exact tests and the Holm adjustments are implemented correctly.

`REPORT.md` cannot be promoted as written, though:
- Its prose overclaims in about a dozen places.
- Most of its qualitative sentences are fixed template text that prints whatever the data says.
- One note about the collision fix is factually wrong.
- Several "confirmed" findings are much narrower than their headlines say.

A narrowed claim (§6) can be promoted after text, generator and provenance fixes, with no reruns. Reruns are needed only to keep the stronger wording.

Scope: I used only the disclosed text and ran nothing. I could not check `results_dev.json`, the dev scripts, the determinism script, or the per-seed fields that were left out of the compacted JSON.

---

## 0. What checks out

- **Statistics.**
  - The exact Wilcoxon (dynamic programming over doubled average ranks, two-sided by |2W⁺−S|, zero differences dropped) is correct. So are the sign test and the Holm step-down.
  - I recomputed these by hand and they match the reported values:
    - 20/0/0 → 1.9e-6
    - 19/1/0 → 3.8e-6
    - 19/0/1 with the loss at rank 1 (seed 303) → 3.8e-6, sign test 4.0e-5
    - 16/3/1 → 3.05e-5
  - T3 complex vs phase-preserving scalar, from the per-seed table: differences (−5, −5, −10, −10, +5, −10, −10) give doubled ranks {4,4,4,11,11,11,11} and W⁺=4, so p = 8/128 = 0.0625, as reported.
  - T2 3/15/2 and T4 1/19/0 also reproduce from the per-seed table, and every Holm-adjusted p reproduces.
- **Test structure.** The 35 tests in 6 families match the lock. The "690 checks" count reproduces exactly: 14 provenance checks + 2×329 per suite + 18 fresh re-checks of paired tests.
- **Per-seed table.** Its columns reproduce the headline means: T2 91.0/90.5/27.0, T3 85.75/88.0/24.75, T4 96.0/94.5/35.5, C2a ΔC 0.12785, C3b D→A 0.1605.
- **The F1 comparison is fair.** The gate is closed in every plasticity window, so training is identical whichever readout is used later. `W_seq_c`, `W_seq_r` and `post_vec` are learned together on one trajectory, and the arms differ only in the rollout kernel.
  - `post_vec` gets no target information.
  - It is not updated during evaluation: `seq_plasticity=0` in probes and rollouts.
- **Block 0.** Bit-exact EP is a correct structural invariant: when the gate is closed, `eff_seq_scale == 0` skips the coupling code entirely.

---

## 1. Mechanism: the phase-preserving scalar (F1)

**1.1 What it isolates.**
- The complex block pushes `ŵ_j (f̂_iᴴ z_i)`; the phase-preserving scalar pushes `ŵ_j · W_r · ‖z_i‖`.
- So the scalar arm drops exactly one thing: the presynaptic phase projection `f̂ᴴz`.
- `W_seq_c` is rank-1 by construction (its target is `w_max·w_j f̂ᴴ`), so "rank-1 is enough" is not what was tested.
- What was tested: *the presynaptic phase factor makes no functional difference.* That is the honest claim.

**1.2 Why that factor doesn't matter here (a required scope note).** The substrate has no carrier rotation:
- The organism's own drift coefficients are real (cast to `float64`).
- The within-register couplings are Hermitian (hermiticity error 0), so `dz/dt = Hz` has a real spectrum.
- The mouth score `|mean e^{i(φ−c)}|` ignores global phase.

So the absolute phase of `ŵ_j`, which is pinned by its first sample and then updated by a phase-aligned running average, is irrelevant. A fixed-phase injection has nothing to beat against. This gradient-flow structure is what EP needs. The result is untested in a substrate whose oscillators have a carrier frequency.

**1.3 Supporting evidence for the template story.** The naive scalar's deficit is in the readout, not the routing:
- T4: register ≥2 revolutions 97.0% vs mouth 42.0%.
- T2 at 7.5 tu: register 88% vs mouth 42.5%.

**1.4 The `|cos| = 0.99997` figure is close to circular.** `ŵ_j` and the left factor of `W_c` are both running averages of the same normalized `w_j` over the same plasticity samples. It is an implementation sanity check, not evidence.

**1.5 Drive is not matched.**
- `W_r` follows the same rule without losing phase coherence, so `W_r ≥ ‖W_c‖_F`.
- Also `|f̂ᴴz| ≤ ‖z‖`.
- So for the same state the scalar push is at least as large as the complex push. `W_r` is never reported, and the "Eff. Drive" column doesn't measure this (see 2.4).

**1.6 "No complex machinery" isn't quite true.** `W_r`'s presynaptic eligibility is `‖fast_vec_i‖`, the norm of a complex 2-vector running average, which is sensitive to phase coherence. "O(R²) real weights + O(R) templates" is true for storage and readout, not for the eligibility trace.

**1.7 Where the scalar arm loses ground.** At T2 12 tu, `reg_prefix4` is identical in both arms (92.5% vs 92.5%). The whole 3.5 pp gap comes from extra activity after D, i.e. stopping the chain, not producing it.

**1.8 The naive gap depends on mouth gain.**
- The naive arm is still climbing at gain 4.0 (1 → 19 → 38 → 49 → 57%).
- The phase-preserving advantage shrinks from 51 pp at gain 2.4 to 32 pp at gain 4.0.
- The naive arm also reads 27% vs 38% at gain 2.4 depending on which rollout noise stream is used.

---

## 2. Falsifier 2: the γ_f band and S9

**2.1 The band is schedule arithmetic.** The walls follow from `ln(1/θ_fast)/Δt` with θ_fast = 0.12 (ln = 2.120):
- Adjacent edges: Δt = gap + race = 3.1 tu, giving **0.684**.
- Skip edges: Δt = 3.1 + one item period (0.6 + 2.5 + 1.5 + 2.5 + 8.0 EP = 15.1) = 18.2 tu, giving **0.1165**.

That reproduces (0.116, 0.68) to three figures. So F2 confirms that the trace decays exponentially against a threshold on this training schedule. It is an implementation check, and it depends on the schedule (changing `ep_steps` moves both walls). It is not a property of the substrate.

**2.2 The lower wall has no functional effect.**
- J7.5 is 91.0% at 0.10, 0.11 and 0.13 (J12 is 75.5/76/76).
- The "cliff" is only the onset of the A→C skip weight (distinct-home means 0.2647 → 0.0534 → 0.0015).
- The wall isn't exact either: one distinct-home seed (316) still has A→C = 0.029 at γ_f = 0.13.

**2.3 The preregistered upper-wall test can't locate 0.68.**
- The J7.5 test of 0.13 vs 0.75 would pass with the wall anywhere above about 0.4, because J7.5 is already 0.0% at 0.50.
- The informative datum is descriptive: forward weight 0.254 at 0.50 vs 0.000 at 0.75.
- Functional failure at the fixed `seq_scale` of 26 happens between 0.30 (89%) and 0.50 (0%).
- Also, the "Distinct (19/20)" in the F2 table header is hardcoded; distinct-home counts at each γ_f are never computed.

**2.4 S9's "matched drive" is a narrow match.**
- `effective_drive` = `seq_scale` × the predecessor register's release-gate value at the sample just before a hop. That is an instantaneous value, not drive integrated over time, and it leaves out W and the projection.
- For the `nofat` arms the value is assigned, not measured.
- The treatment's release ramps from 0 (fatigue below 0.42) up to about 0.33 at the hop. `nofat_8` delivers 8.0 from the first gated step, so it supplies more drive before the hop and the hop comes early (dwell 0.48 vs 1.01 tu).
- The valid claim: a constant release at the hop-moment amplitude fails. Only two constant levels {8, 26} were tested, so this does not show that no constant drive could substitute.

---

## 3. Falsifier 3: the continuous clock

**3.1 C4 is not an intrinsic rest state.**
- `pm_quiet_inh_strength = 8.0` is the same value as `clear_depth`: the same global −8 excitability offset on every hidden unit, now switched on by a rectangular window on the pacemaker's mean-field phase.
- The window [4.20, 6.26] was tuned on dev seeds into the only phase range the protocol leaves unused:
  - encoding runs from about 0.06 to 1.96 rad;
  - rollouts run from about 3.08 to 3.65 rad;
  - the trough ends 0.023 rad (about 0.7 tu) before the experimenter's encode window [0, 0.12].
- C4's ITI lit fraction (51.9%) is about the share of ITI-plus-wait that falls before 4.20 rad (~71 of ~139 tu). Registers stay lit until the trough clamps them; nothing local ends the activity.

**3.2 The external clamp is still there.**
- `run_gap` applies −`clear_depth` for 0.6 tu before every cue and every carving re-race.
- In `free_roll(continuous_clock=True)`, `run_gap(100)` plus `wait_for_pacemaker_window(suppressed=True)` applies about 180 tu of external −8 before every C3b and C4 rollout.
- So "zero external −8 ITI clamping" is true for training ITIs only; the C3b and C4 evaluations are not unforced.

**3.3 Stimulus onset is still phase-locked.** `wait_for_pacemaker_window` reads the internal phase and holds the next episode or rollout until it is in the window. There are no teleports, but the world waits on the clock. By construction, each C2b/C4 episode takes about one 200-tu cycle.

**3.4 The 6.39 tu gate delay is real, but largely a parameter choice.**
- `pm_gate_thresh = 0.16` is kept in amplitude units while the clock slows 5×. Half-open then comes about 0.18–0.20 rad past π, which is 5.6–6.2 tu at 0.0314 rad/tu (versus about 1 tu on the 40-tu clock).
- Encoding finishes around 1.96 rad, leaving about 1.3 rad of margin before the gate opens. A threshold scaled to the slower clock could recover most of the delay.
- The REPORT doesn't disclose that C2b, C3b and C4 also change `pm_gate_width` from 0.14 to 0.03.

**3.5 The cost of the 200-tu clock is not just latency.**
- Even with the scoring window extended by the measured gate delay (Jpg7.5), the joint score drops from 82% to 59% (C2b) and 60% (C4). J12 drops from 72.5% to 45% and 46%.
- That leaves a deficit of about 23 pp after latency correction, which is unexplained and was not tested.
- Meanwhile the leak this clock fixes has no measured T2 cost: C2a leaks (ΔC 0.128) yet scores J7.5 89% / J12 72%, versus 86% / 72.5% for C0. **On T2, the 200-tu repair is a net functional loss.**
- Untested candidate explanations:
  - the gate flickering on and off at width 0.03 under pacemaker noise;
  - the A state decaying during the ~6 tu closed interval.

**3.6 The C1 test couldn't detect anything by design.**
- In T2 rollouts `ctx_gain = 0` and plasticity is off, so `fast_vec` and `slow_bell` have no effect on the dynamics.
- The only residual that matters is fatigue, mostly on D, which has no outgoing edge. The all-tied 0/20/0 result was guaranteed.
- Only the secondary T3 check is informative: −1.75 pp when chained, 7/10/3, not significant, with slow bells keeping about 81% across the gap plus cue.

**3.7 Teleport accounting is incomplete.**
- C0's teleport count leaves out protocol pauses (`pm_active=False` in the `run_iti` gap, in carving re-races and in the `free_roll` gap).
- Home probes still teleport in every condition. They run on clones, so it is evaluator-side, but "enforced" should read "measured on the trained organism and the evaluation clone".
- C0/C1's "ITI lit 0.0%" means not measured (the list is empty), and should print as n/a.

---

## 4. Falsifier 4: S2 and S10

**4.1 The S10 note is factually wrong.** The REPORT says "17/20 non-colliding seeds tie identically while all 3/3 baseline collisions are eliminated". The data says otherwise:
- The three T3 wins are seeds **308, 310 and 315**. They are the only baseline seeds below 85% (all at 50%), the bar-0.65 minimum is 85%, and the test shows exactly 3 wins and 0 losses.
- Seed 310 has **distinct homes**, so bar 0.65 rescued a failure that was not a collision. The distinct-homes probe therefore misses some failures.
- Only 2 of the 3 baseline collisions are in T3. The third (T2, seed 303) can't affect a T3 endpoint.
- Of the 18 non-colliding T3 seeds, 17 tie.

**4.2 The retry-logic fix was never exercised.**
- The retry counter is 0 in all 60 S10 task draws (20 seeds × 3 tasks), and 0 in Block 0's carving stats for all 20 seeds.
- The branch condition is checked before the fix flag, so "fix logic only" is the same as baseline, and "fix + bar 0.65" is the same as bar 0.65 alone.
- What caused the collisions: seed 303 in Block 0 carved 3 registers for 4 cues with 0 retries, i.e. a false accept on the first race at bar 0.50.
- The original diagnosis (the retry bug) is not the mechanism on seeds 301–320.

**4.3 There is a latent collision bug.** The unused-register search, and the fix's own fallback path, take `argmax` after suppressing in-use registers by −10, then set `in_use`/`carved_new` without checking that the winner was unused. If no unused register lights up, two cues silently share a register.
- Over-splitting at bar 0.65 isn't checked. `t3_carved_new` is in the per-seed data but not reported; the expected counts are 5, 4 and 3.

**4.4 The S2 null can't test its hypothesis.**
- The baseline reverse-edge weight is already near zero (`max_rev` ≈ 0.0015), so there is no room to show an effect.
- The direction is consistently negative: T2 0/19/1, T3 1/12/7, T4 0/19/1. For T3 the t-based CI is [−3.9, −0.1] pp.

---

## 5. Statistics, generator and provenance

**5.1 Failing to find a difference is reported as confirmation.**
- The generator prints "CONFIRMED" whenever no `F1_scalar_eq` test is significant.
- Holm correction makes non-significance easier to reach, so it favours this claim. Citing Holm p = 1.0 / 0.64 / 0.25 as evidence of parity is wrong.
- The 95% CIs for (complex − scalar) are:

| Endpoint | 95% CI | Note |
|---|---|---|
| T2 7.5 tu | [−1.9, +2.9] pp | |
| T2 12 tu | [−1.1, +8.1] pp | |
| T3 | [−4.3, −0.2] pp | excludes 0: the scalar arm is better |
| T4 | [−1.6, +4.6] pp | |

- **Noise floor:** C0 in F3 uses the same 20 trained organisms as F1 `directed_complex`. The only difference is rollout length (1600 vs 1200 steps), which shifts the noise streams from rollout 2 onward. J7.5 is 86% vs 91%, a replicate spread of about 5 pp that the 3.5 pp gap sits inside.

**5.2 The generator writes its qualitative sentences as fixed template text.** Only the bold verdict labels depend on the data. These phrases print regardless of the results:
- "match full 2×2", "decisively outperforming", "not required";
- "jump sharply", "collapses";
- "breaks EP", "restores", "confirming Opus 5.5's prediction";
- "leaves T2 max_rev unchanged".

Despite the "ZERO hardcoded" claim, these observed values are hardcoded literals:
- `19/20` in the F2 table header;
- `1/20` and `19/20 distinct-home` in the collision note;
- `17/20 … 3/3` in the S10 note;
- `20/20`, twice, in the F3 headline;
- `0` teleports (×3), `0` retries and `100.0%`;
- "0 rail hits across every arm" (the T3 and gain-sweep arms aren't instrumented for rail hits);
- "all 5 blocks".

**5.3 The verifier is not independent.**
- `verify_all` imports `seed_stats`, `paired_seed_test` and `holm_bonferroni` from `run_v2_2`, so it would repeat a bug, not catch it.
- Only 6 of the 35 paired tests are recomputed from per-seed data.
- Shard contents are never compared with the merged file, and shard code hashes aren't checked.
- File-timestamp ordering is not "cryptographic" provenance.

**5.4 Anchoring and provenance gaps.**
- The lock and code hashes are self-attested: no git commit, no external timestamp.
- Shards don't record the lock's hash. The analysis is pinned by the frozen code, but the lock's prose could be edited after the fact without detection.
- The imported `lm_core.organism` modules aren't hashed and no HEAD commit is recorded.
- The REPORT shows a scoped `git status` taken at report time. The status recorded at run time in `results_fresh.json` shows `foundation-lean-integrate2` with uncommitted changes outside the organism path. That is consistent with the scoped result, but neither pins a commit.
- The determinism script and the dev scripts aren't disclosed.

**5.5 Seed freshness can't be verified.** I can't confirm that seeds 301–320 weren't used for evaluation in d394 or v2.1, whose results shaped v2.2. If they were, they aren't fresh.

**5.6 Several F3 tests are degenerate.** Several compare against a control that is 0 by construction, and C2a-vs-C0 duplicates C2a-vs-C2b exactly. Their p-values sit at the n = 20 floor and certify only "nonzero on every seed".

---

## 6. MUST-FIX

### Text and generator only (blocking for promotion, no rerun)
1. **F1 wording.** Drop "parity", "match" and "CONFIRMED". Report raw p plus the CIs and the ~5 pp noise floor, and fix the verdict logic (§5.1). Add the scope notes from 1.2 and 1.4–1.8.
2. **S10 note.** Rewrite it per §4.1: the wins are seeds 308, 310 and 315. State that the retry fix was never exercised, that the collisions are false accepts at bar 0.50, and report `t3_carved_new` (§4.2–4.3).
3. **F2.** Present the walls as schedule arithmetic, state that the lower wall has no functional effect, state that the upper-wall test can't locate 0.68, and compute distinct-home counts at each γ_f (§2.1–2.3).
4. **S9.** Relabel "Eff. Drive" as the instantaneous gate value at the hop, mark the `nofat` values as assigned, and limit the claim to the two levels tested (§2.4).
5. **F3 clock cost.**
   - Call C2b/C4 a functional cost, not a latency cost, and note that this comparison was not tested.
   - Disclose the gate-width change to 0.03.
   - Note that the delay comes from the threshold choice, and that the leak it prevents costs nothing on T2 (§3.4–3.5).
6. **C4 labels.** Call C4 a protocol-tuned, phase-gated global clamp, not intrinsic rest. List the external clamps that remain and the phase-locked stimulus onset. Fix the teleport and pause accounting and print ITI-lit as n/a for C0/C1 (§3.1–3.3, 3.7).
7. **C1.** State that the T2 test was structurally insensitive and that only the T3 check is informative (§3.6).
8. **Generator.**
   - Make every qualitative sentence depend on a computed condition, or delete it.
   - Compute or delete every literal in §5.2.
   - Drop "ZERO hardcoded" and "cryptographic".
   - Disclose that the verifier isn't independent, and add an independent cross-check (scipy or brute-force enumeration, no simulation rerun).
9. **Minor.** Fix the rail-hit scope wording, give S2's floor effect and its negative direction, and disclose the F3 duplicate test.

### Provenance checks (blocking, no simulation rerun)
- **P1.** Confirm that seeds 301–320 weren't evaluation seeds in d394 or v2.1.
- **P2.** Record now the HEAD commit and file hashes of the imported organism modules, and disclose the run-time `git status`. State that the seed-301 rerun is the only evidence those dependencies didn't change. Add the determinism script and dev scripts to the manifest.

### Code and reruns (needed only to keep the stronger claims)
- **R1. Parity.** Preregister an equivalence or non-inferiority test with a margin, on new seeds, with ≥20 rollouts per seed. Add:
  - a drive-matched scalar arm (`W_r` rescaled to `‖W_c‖`);
  - random or permuted template controls;
  - a variant with a scalar eligibility trace.
- **R2. S9.** Sweep constant drive, e.g. `seq_scale` ∈ {2, 3, 4, 5, 6, 8}.
- **R3. S10.**
  - Run a test that forces the retry branch.
  - Fix the unchecked `argmax` in the unused-register search and the fallback.
  - Measure what bar 0.65 does to T2 and T4 performance.
- **R4. C4.**
  - Sweep the trough bounds and strength.
  - Evaluate with unforced waits before each rollout.
  - Run T3 and T4.
- **R5. C2b deficit.** Explore on dev seeds, then preregister:
  - count gate flicker (crossings of 0.5 after the first opening);
  - break down failure modes (stalled at A, wrong first hop, extra hops);
  - try a threshold scaled to the clock speed;
  - compare gate width 0.03 vs 0.14.
- **R6. Pipeline.** Write the lock hash and dependency hashes into every shard, and commit the lock and frozen code to git before any fresh run.

---

## 7. Promotable claim (exact wording)

> **d399_wseq_v22_falsifiers.** Preregistered simulation; fresh seeds 301–320 (n = 20); frozen code `c91132…`/`50256…`; lock `d61f4217…`. Primary test: exact two-sided Wilcoxon, Holm within 6 declared families.
>
> **0. EP isolation.** When the pacemaker gate is closed through all encoding and EP windows, the directed couplings have exactly zero effect on EP-learned couplings: bit-identical to a W = 0 twin on 20/20 seeds. This holds by construction. With the gate forced open, the EP gradient's relative error is 25.6% ± 8.0%.
>
> **1. Readout kernel.** On a shared trained organism, a scalar weight `W_r[j,i]` injected along a locally learned postsynaptic unit template `ŵ_j` replaced the 2×2 complex block. This drops the presynaptic phase projection `f̂ᵢᴴzᵢ`.
> - No significant difference in strict joint accuracy: T2 90.5% vs 91.0% (7.5 tu) and 72.5% vs 76.0% (12 tu); T3 88.0% vs 85.75%; T4 94.5% vs 96.0%. Raw p ≥ 0.0625.
> - 95% CIs for (complex − scalar): [−1.9, +2.9], [−1.1, +8.1], [−4.3, −0.2], [−1.6, +4.6] pp.
> - It beat the naive scalar that copies the presynaptic pattern on all three tasks (19/1/0 each, Holm p = 1.1×10⁻⁵) at mouth gain 2.4. The naive arm fails in the mouth readout, not the routing (T4: register 97.0% vs mouth 42.0%).
>
> **2. γ_f band.** At fixed `seq_scale` 26:
> - The A→C skip weight appears between γ_f = 0.11 and 0.13 /tu, and the forward weight vanishes between 0.50 (0.254) and 0.75 (0.000).
> - This is consistent with the schedule band `ln(1/θ_fast)/Δt` = (0.116, 0.68), with Δt = 18.2 and 3.1 tu.
> - The lower boundary has no functional effect on T2 (J7.5 = 91.0% at 0.10–0.13). Fixed-drive rollout fails between 0.30 (89%) and 0.50 (0%).
>
> **3. S9.** On T3, a constant release with no dwell timer at `seq_scale` 8.0, close to the treatment's gated amplitude at the hop (8.56), halved hub dwell (0.48 vs 1.01 tu) and cut joint accuracy from 85.75% to 24.75% (20/0/0, Holm p = 1.0×10⁻⁵). Only levels 8 and 26 were tested.
>
> **4. Clock (T2 only).**
> - Without per-cue phase resets, a 40-tu pacemaker opens the gate during encoding and EP (ΔC 0.128; 20/20 seeds), with no measured T2 cost.
> - A 200-tu pacemaker with gate width 0.03, with cue onsets timed to its phase, keeps C bit-identical, but degrades rollout. J12 falls to 45% from 72.5%, and latency-corrected J7.5 to 59% from 82% (descriptive).
> - Unforced 55-tu ITIs stay lit about 97% of the time and create cross-episode D→A couplings (Holm p ≤ 9.2×10⁻⁵).
> - A global inhibition gated by pacemaker phase (−8 over Φ ∈ [4.20, 6.26] rad, tuned on dev seeds) removed D→A on 20/20 seeds. External −8 gaps remain before every cue, every re-race and every rollout.
>
> **5. F4.**
> - Clearing the mouth during gaps had no significant effect (0/3; negative trend).
> - `accept_bar` 0.65 gave 60/60 distinct homes (up from 57/60) and rescued T3 seeds 308, 315 and 310 (85.75% → 92.5%; not significant, p = 0.25).
> - The re-race retry branch was never entered, so the logic fix is untested. The observed collisions are false accepts on the first race at bar 0.50.

**Required qualifications:**
- **Not equivalence.** These are non-significance results, not equivalence tests. The replicate noise floor is about 5 pp.
- **Scalar arm.** Its drive isn't matched (scalar push ≥ complex push), and its eligibility trace is still the norm of a complex trace.
- **Substrate scope.** Only this phase-static gradient-flow substrate (real drift, Hermitian couplings, no carrier frequency), with 2 units per register, R = 16, tasks T2–T4, and 10 rollouts per seed.
- **Schedule dependence.** The γ_f walls depend on the training schedule.
- **Scaffold labels.** The carving controller, `argmax`/`accept_bar` bookkeeping, phase-window waits, the rectangular trough, per-cue clamps and EP are protocol scaffold, not substrate physics.
- **Provenance.** Dependency commit pending (P2); seed freshness pending confirmation (P1).