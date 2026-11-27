# Audit: `d405_wseq_autonomous_clock` (W_seq v2.3)

**Verdict: PASS-WITH-REPAIRS.** A Round 2 is needed, but it only re-checks the regenerated `REPORT.md` and generator diff plus one shard-1 determinism re-run. The revised claim below needs no new fresh-seed runs.

**How I audited.** This session had no shell or file tools, so I worked only from the material you pasted:
- I read all three source files line by line.
- I recomputed the statistics by hand from the §6 per-seed table.
- I could not re-hash any file, open `results_fresh.json`, the shard files or the determinism files, or re-run any seed.
- Plan mode was on, so I changed nothing. The repairs below are ready to apply.

**What holds:**
- Every statistic I could reach matches: arm means, win/tie/loss counts, exact tied-rank Wilcoxon p-values, sign p-values and Holm adjustments.
- Seeds are disjoint from prior studies, the lock precedes the shards, and the clamp and teleport counts reconcile exactly.
- `refrac_mode = 5` truly reads no cue label, phase or episode index.
- The A2 D→A effect is real, and the per-seed data support its mechanism better than the report says.

**What must change before promotion:**
1. The "quenches at 10.8 tu" headline is an artifact of the metric.
2. The A1 "conserve `v_⊥ = rω`" framing names the wrong variable.
3. The C4 comparator leaks, so it is not d399's C4.
4. Several mechanism numbers are typed into the generator and appear nowhere in the fresh data.
5. Non-significant results are written up as if they showed equivalence.

---

## 1. Preregistration, locking and provenance

**Verified from the packet:**
- **Timing:** the lock (17:16:33.14) precedes shard 0 (17:16:48.69) by 15 s, with `fresh_files_present_at_lock = []`. The shards ran one after the other: shard 1 started 1.1 s after shard 0 finished. All result files embed the lock hash. The generator asserts lock ≤ start ≤ finish timestamps and file modification-time order.
- **Seeds:** 321–340 do not overlap the 35 prior seeds (101–105, 201–210, 301–320).
- **Derived random-number streams:** none collide between fresh and prior seeds. This covers seed+10000/20000, the cue streams at seed+50000/50500/50700, and the evaluation and probe offsets up to seed+199500.
- **Family membership:** the runner groups tests by prefix, which matches the 22 locked names. The generator asserts set equality.

**Findings:**
- **P-a (moderate) — no directions or margins were preregistered.** The lock names the tests but not their expected direction, any equivalence margin, or pass/fail criteria. Seven of the 22 tests are contrasts where "no difference" is the hoped-for outcome: 2 in A1, 3 in A3 and 3 in A4, minus overlap. The family counts ("4/6", "2/5"…) mix these with improvement tests. Non-significance at n = 20 cannot be promoted as equivalence (§3).
- **P-b (minor) — where the module trace was recorded.** The `lm_core` import trace was captured at lock time, merge time and report time, never inside the shard processes. Shard-time provenance therefore rests on three things:
  - an empty `git log --since` (commit dates can be backdated, and edit-then-revert would not show);
  - a clean `git status`;
  - the bit-exact re-execution of seed 321 — the strongest anchor, but it covers shard 0 only.
  
  Re-run one shard-1 seed (e.g. 322).
- **P-c (minor) — the dev results are not tied to a code version.** The generator checks `sha256(results_dev.json)` against the lock but not the `code_sha256` embedded in the dev file. This matters because dev C4 D→A = 0.0219 versus fresh 0.1569; confirm the dev run used the frozen code.
- **P-d (minor) — the "3-way determinism" check.** `-O` strips only asserts and cannot affect numba kernels. What the check actually shows is that re-execution is deterministic. That is valuable; state it that way.
- **P-e (disclosure) — the lock is self-attested.** It stays self-attested until the lock, code and results are committed. A commit made after the run cannot prove the lock came first. Keep the label.

---

## 2. Physics and code

### 2.1 A1: the `v_⊥ = rω` / Péclet diagnosis

**No coupling-strength confound.** The pacemaker touches the body only through the normalized gate `g_roll ∈ [0,1]`, plus C4's phase trough. Changing μ or N therefore cannot scale the coupling into the hidden layer. Specifically, `g_roll` gates the sequence push (`eff_seq_scale`) and turns fatigue charging on or off.

**But the arms do not isolate `v_⊥`.** Express each gate threshold as an angle (`thresh/r`, `width/r`):

| Arm | thresh/r | width/r | r√N | v⊥ = rω | Predicted open* | Observed open (within-seed SD) |
|---|---:|---:|---:|---:|---:|---:|
| C2b unscaled | 0.160 | 0.030 | 8 | 0.031 | ≈5.7–6.1 | 5.73 (2.86) |
| C2b_scaled_N64 | 0.032 | 0.028 | 8 | 0.031 | ≈2.0 | 2.18 (1.94) |
| C2c μ25 N64 | 0.032 | 0.028 | 40 | 0.157 | ≈2.0 | 2.00 (0.46) |
| C2d μ9 N178 | 0.032 | 0.028 | 40.0 | **0.094** | ≈2.0 | 2.07 (0.43) |

*Predicted opening time = (thresh + width/2)/(rω), plus a 0.15-tu pre-π cue offset, plus about 0.4 tu because `wait_for_pacemaker_window` enters at `start − win_half`.

What this shows:
- **Latency.** The three angle-matched arms share the same deterministic opening latency. Their predicted and observed opening times agree well, which validates the timing model.
- **Noise.** They differ only in r√N. Within-seed opening SD falls 1.94 → 0.46/0.43 tu (ratio ≈4.2–4.5) for a 5× rise in r√N. Gaussian theory predicts jitter ∝ 1/(r√N), so this is close. Gate crossings fall 6.80 → 1.79/1.82.
- **`v_⊥` is the wrong name.** C2d has `v_⊥` at 0.6× C2c and gives the same result. `rω` matters only when the threshold is fixed in absolute `Im Z` units, which is the C2b unscaled → scaled step.

The supported physics is: **gate latency = angular threshold / ω, and gate noise ∝ 1/(r√N) at fixed ω.** This is a cleaner and stronger statement than the report's.

**Limits and confounds to disclose:**
- **"Both verify the r²Nω² scaling law" is an overclaim.** All arms share one ω. There are only two r√N levels, with one same-level check, and C2c and C2d both sit at the C0 ceiling (J12 ≈ 75%). The ω² term and "N = 1600 at μ = 1" are predictions.
- **Arm settings differ beyond μ and N:**
  - Encode windows differ: C2b uses [0.00, 0.12], C2b_scaled [0.25, 0.40], C2c/C2d [0.05, 0.18].
  - Gate width differs: 0.03 in C2b versus 0.14 in C2c.
  - `C0` uses the default `PM_UNITS`. "Matched to C0" requires `PM_UNITS = 64`; state the value.
- **The gate opened while the free-roll cue was still clamped.** "Cue Gate Max" is 0.448 for C2b and 1.000 for C2b_scaled, so in at least one rollout the sequence gate opened before the roll began. This fits the noise story, but it is a different failure mode from latency jitter. Report how many rollouts were affected.
- **`Jpg7.5` (scored from gate opening) is the most diagnostic A1 metric.** C2c beats C2b by 18.5 pp even after aligning to gate opening. Lead with it.

### 2.2 `refrac_mode = 5`: intrinsic, but stimulus-gated

**From the kernel:**
- The update reads only `total_above`, `state[0:n_sensory]` and `refrac[0:2]`. There is no `pm_ang`, no cue label and no episode index, and `pm_quiet_inh_strength = 0`.
- The ITI uses no −8 clamp: `cont_unforced` passes `suppressed=False` to both the 55-tu window and the wait.
- `gamma_v = 0.0481/du_half` uses √3/36, the extremum of the cubic. This makes `v` a hysteretic switch: it jumps up when `u > 0.58` and drops back when `u < 0.15`. Inhibition applies only when `v > 0.5`.
- **`refrac_decay = 0`.** So `u` falls *only* through `gain·E_sens·u`. Once triggered, the DOWN state is absorbing until sensory energy rises above 1.5.

**Is `E_sens` legitimate?** It is intrinsic in the information-flow sense. Functionally, it is a physical stimulus-presence detector:
- Outside recall and EP, only `CLAMP·e^{i·cue}` can lift `mean|s|²` above 1.5.
- It stays at zero during ITIs partly because the protocol switches sensory↔hidden coupling off there (`sensory_hidden_scale = 0`).

The honest label is "no oracle, but stimulus-gated". The "resting 1.0 / ~4.0 under cue" figures are typed into the generator; `E_sens` was never logged.

**What the homeostat actually is: a no-sensory-input timeout.**
- From `u ≈ 0` (held there by `E_sens` during every cue and EP window), it needs at least `ln(1/0.42)/0.04 = 21.7 tu` of fully lit hidden activity to fire.
- It works because ITIs (about 139 tu including the phase-locked wait) are far longer than the timeout, which in turn is far longer than the 0.6-tu within-episode gaps.
- The same mechanism caps autonomous rollouts. That is the measured 29.5 ± 2.2 tu self-quench.
- It never fires inside a scored rollout: T2 and T4 rollouts last ≈16 tu and T3 rollouts 6.5 tu, all shorter than the 21.7-tu minimum. Report `max_refrac_inh_during_roll`, which is already in the per-seed records, to confirm this.

**Why the EP gradient relative error is exactly 0.0.** The homeostat is *inactive*, not frozen and not at `v = 0`:
- The probe runs with the cue on, so `E_sens > 0` and `u ≈ 0`.
- `v` therefore sits on its lower branch at about −0.12.
- The inhibition term is gated by `v > 0.5`, so the excitability array is bit-identical with or without integration. The trajectories are identical, so the error is exactly 0.0 by construction.

This verifies that the homeostat is dormant, for one probe window per seed at the end of training. Two further points:
- `e2e ΔC = 0` is a **`W_seq`-isolation** test. `org_z` runs the homeostat too, so it says nothing about the homeostat.
- The 0.0 values for C3b and C4 are vacuous, since those arms have no homeostat.

To cover every training EP window, report `max_refrac_inh_during_ep_max`, which is already in the summary.

**"Live seq_scale during ITI" is a weak stress test.**
- No plasticity is enabled in ITI windows.
- Residual ITI activity ends at roughly the phase where the gate opens (θ ≈ π).
- C5 and C5_liveITI are identical on every reported metric (max |ΔC| = 1.5e-10). The case where the hidden layer is lit while the gate is open was never tested.

### 2.3 Major finding: "quenches at 10.8 tu" is a metric artifact

`quench_tu` is defined as the first sample at or below threshold inside the 55-tu base window only. It is averaged only over ITIs that contain such a sample. Four independent lines of evidence say it does not measure the homeostat:
1. **C3b gives 11.1 tu and C4 gives 11.1 tu.** C3b has no homeostat, and C4's trough starts only after the base window ends.
2. **The homeostat's own dynamics need ≥ 21.7 tu** from rest.
3. **The measured free-roll self-quench is 29.5 tu.**
4. **Lit fraction × ITI length gives the same answer at both clock periods.** 24.3% × ≈139 tu ≈ 34 tu on the 200-tu clock, and 17.2% × ≈199 tu ≈ 34 tu on the 260-tu clock. The ITI lengths are my estimates from protocol timing; please measure them. The near-zero variance across seeds (SD 0.55 pp) also points to a deterministic timeout.

So the real quench happens about 30–34 tu into the ITI. Delete the 10.8-tu claim and the "Quench" column, or relabel the column honestly.

**Related margin concern.** After the timeout, a fast trace needs `ln(1/0.12)/0.13 ≈ 16.3 tu` of quiet to fall below `fast_floor`. With a bare 55-tu ITI (no phase wait), the quiet margin would be only about 21 tu. "D→A = 0" therefore depends on the long, phase-locked ITIs.

### 2.4 C4: not a fair replica of d399's C4

- **The gap after the trough.** The trough ends at 6.26 rad and encoding starts at `enc_lo = 0.05`, leaving (2π − 6.26 + 0.05) × 200/2π = **2.33 tu** of uninhibited time. The arm this study labels as d399 (`C2b_…d399…`) uses [0.00, 0.12], which would give **0.74 tu**. C4 also runs here on the μ = 25 clock, not μ = 1.
- **Lit-fraction check.** C4's ITI lit fraction of 51.8% matches "lit everywhere except during the trough": about 73 of ≈139 tu. Hidden activity re-ignites and stays latched outside the trough.
- **D→A barely moves.** It is 0.157 versus 0.191 in C3b.

The encode-window explanation is plausible but untested. Because d399's 0/20 is not reproduced, "+6.0 pp vs protocol-clamped C4" cannot be read as "the homeostat ≥ the d399 clamp". The test is non-significant anyway; the prose is the problem.

### 2.5 A4 clamp accounting (reconciles exactly)

| Arm / task | Per-seed counts | Reconciliation |
|---|---|---|
| T2 | pre-cue 3840 = 64 cues × 60; rerace 180 = 3 × 60; filing 750 = 3 × 250 | ✓ |
| T3 | 5760 = 96 × 60; 240; 1000 | ✓ |
| T4 | 4320 = 72 × 60; 120; 500 | ✓ |
| A4b | 750 + 14.05 × 250 = 4262.5 (shown as "4262") | ✓, implies no fallback reraces |
| A4c | 775 = 750 + 2 extra unused-register reraces (500 steps over 20 seeds) | extra new-register carving, i.e. filing breakdown |

Teleports also reconcile: 90, 148 and 100 per seed for C0 on T2, T3 and T4.

**Caveats on the A4 story:**
- **A4a's training is identical to C5_liveITI by construction**, because `freeroll_suppressed` only affects evaluation. "0 extra retries" is therefore guaranteed, not a finding. A4a's "ITI = 0" is inherited from C5.
- **A4c conflates two failures.** With retry disabled, `present_cue` goes on training keys and EP on the raced winner, which may be the wrong in-use register. The −57 pp drop mixes race failure with key overwriting.
- **"Lateral inhibition ≈ 7.2" was never measured.**
- **There is strong supporting evidence for the mechanism.** The 16 seeds that needed retries in A4b are exactly the 16 that lost accuracy in A4c. The 4 seeds with zero retries (327, 328, 336, 337) kept 70–80%.
- **A clean explanation follows from §2.2.** The homeostat's timescale cannot clear 0.6-tu within-episode transitions, because `u ≈ 0` during cues.

### 2.6 `generate_report.py`

**Independent:** it imports no functions or statistics from the runner, and the sign test uses `scipy.binomtest`, a genuinely separate implementation.

**Caveats:**
- **The P2 check imports both frozen modules**, in a subprocess. Rephrase "ZERO imports".
- **18 of the 22 Wilcoxon p-values are checked only by a re-implementation of the same dynamic-programming algorithm.** Add an exact sign-flip permutation check (2²⁰ ≈ 1.05M patterns, cheap).
- **"346 checks" counts asserts plus block-credited increments.** It is not a count of independent checks.

**Hardcoded or unasserted prose** (each must be computed or removed):
- "`0.0` on all `iti_seq_scale = 0` arms; `≤ 1.47e-10` on live-ITI arms"
- "sub-threshold thermal noise during quenched [π, 2π]"
- Kramers barrier ΔV/T = 0.24 / 0.066 and λ_max ≈ +0.09
- "purely local single-register fatigue cannot…" — no mode-1 or mode-2 arm was run on fresh seeds
- "~2.2 tu" (the computed value is 2.33)
- "≈ 7.2"
- "resting 1.0 / ~4.0"
- "exposing register A to thermal escape"
- "0 extra filing retries"
- "zero parameter retuning"

**Display problems:**
- `max e2e ΔC` is printed with `:.5f`, which hides values around 1e-10.
- "±" means across-seed SD in the J columns but the mean within-seed SD in the Gate Open column.
- The header "(`0/20` Zero)" actually holds the count of seeds exactly at zero.
- §6 shows C5_liveITI, but the A2 tests use C5_200tu. My recomputation matches only because the two arms appear identical per seed.

---

## 3. Statistics: independent recomputation

All of the following were computed by hand from §6, and every one matches the report:

| Test | Mean diff | W/T/L | Exact Wilcoxon p (recomputed) | Sign p (recomputed) |
|---|---:|---:|---:|---:|
| A1 C2c−C2b J12 | +18.0 | 13/5/2 | 32/2¹⁵ = 0.000977 | 242/2¹⁵ = 0.007385 |
| A1 C2d−C2b J12 | +17.5 | 15/1/4 | 804/2¹⁹ = 0.001534 | 10072/2¹⁹ = 0.019211 |
| A1 C2c−C0 J12 | −0.5 | 8/2/10 | — | — |
| A2 J12 C5−C3b | +20.0 | 10/8/2 | 68/2¹² = 0.016602 | 158/2¹² = 0.038574 |
| A2 D→A | — | 0/3/17 | 2/2¹⁷ | ✓ |
| A3 T3 C5−C3b | +16.0 | 14/5/1 | 6/2¹⁵ = 0.000183 | ✓ |
| A3 T3 C5−C0 | −3.0 | 8/1/11 | — | — |
| A3 T4 C5−C0 | −1.5 | 3/11/6 | — | — |
| A4a−C5 T2 | +1.0 | 2/18/0 | 0.5 | 0.5 |
| A4b retries | 14.05 | 16/4/0 | 2/2¹⁶ | ✓ |
| A4c−A4a | −57.0 | 2/2/16 | 8/2¹⁸ | 344/2¹⁸ = 0.001312 |

The tied-rank Wilcoxon p-values were checked by enumerating subsets of the doubled ranks. Also recomputed and matching:
- 14 arm means;
- the C2c−C2b CI (SD 0.20417, half-width 0.09555);
- every Holm step in all four families, for both the primary and secondary tests.

**I found no numerical errors.**

**Inference slips:**
- **Equivalence wording on non-significant results:**
  - "tracks C0 closely" — CI [−7.1, +1.1];
  - "preserves accuracy" — A4a; A4b versus A4a was never tested;
  - "remains +6.0 pp vs C4";
  - "similarly recovered";
  - "transfers";
  - "eliminates" (0.0007 is not zero).
- **The secondary sign test disagrees in three places,** and this is omitted from the headline: A2 J12 and Jpg7.5 (sign-test Holm p = 0.105) and A1 C2d (0.058).
- **The sixth A2 test duplicates the first.** Both C5 D→A vectors are all zeros, so the vectors are identical. "5/6" counts one result twice. This makes Holm more conservative, not less.
- **T4 does not discriminate the homeostat.** Unforced C3b scores 97.5%, at least as high as C5's 95.5%.
- **The 260-tu arm is untested and not a clean single-variable change.** It has no preregistered test and no 260-tu control. `pm_mu` was retuned to 42.25 and `freeroll_suppressed=False` was also changed.

**A supporting finding the report misses:** the six C3b seeds with J12 ≤ 20% (323, 329, 332, 333, 336, 337) are exactly the six with the largest C3b D→A values (0.295–0.680). The three seeds at 90% have D→A ≈ 0. This is post-hoc but strong evidence for the D→A → collapse mechanism.

---

## 4. §5A — Required repairs

**Text and claim block:**
1. **Quench time:** delete "quenches at 10.8 tu" and drop or relabel the Quench column, noting that C3b and C4 also show 11.1 tu.
2. **A1 physics:** replace the `v_⊥` framing with "angular threshold sets latency; r√N sets noise at fixed ω". Make within-seed opening SD the primary A1 observable.
   - Downgrade "verify the r²Nω² law" to "consistent with r²N at fixed ω".
   - Label the ω dependence and N = 1600 as predictions.
   - Disclose the encode-window and width differences, `PM_UNITS`, and the cue-window gate openings.
   - Note that C2d does not conserve `v_⊥`.
3. **C4:** relabel it as leaky (D→A 0.157 on 17/20; dev 0.022). Say it does not reproduce d399's 0/20 and that the 2.33-tu-gap explanation is a hypothesis. Remove "remains +6.0 pp".
4. **Unsupported mechanism text:** move the Kramers numbers, λ_max, the local-adaptation claim, "≈7.2", the sensory 1.0/4.0 levels, "thermal escape of register A" and the 1.47e-10 explanation to "dev hypotheses (not tested on fresh seeds)", or delete them.
5. **Equivalence language:** replace it with CI statements. Split each family count into improvement tests versus "no difference" contrasts, and mark A2 test 6 as a duplicate.
6. **Sign tests:** report the secondary sign-test Holm results next to the Wilcoxon results in the claim.
7. **EP isolation:** explain the dormancy, label ΔC as a `W_seq`-isolation test, and mark the C3b/C4 EP-error entries as not applicable. Report `max_refrac_inh_during_ep_max` and `max_refrac_inh_during_roll`.
8. **260-tu arm:** label it descriptive and disclose μ = 42.25 and `freeroll_suppressed=False`.
9. **A4:** call A4a's "0 retries" by-construction; describe A4c's write-into-the-wrong-register path and the extra carving (775 vs 750 steps); add the 16/16 seed correspondence.
10. **Scaffold list:** add the externally switched coupling gains per window (which also keep `E_sens = 0` in the ITI), the argmax/key-match carving controller, C5's free-roll −8 pre-phase, and the phase-locked wait that stretches ITIs to about 139 tu.
11. **T4:** disclose that T4 does not discriminate the homeostat.

**Generator:**
- **(G1)** Compute and assert max |ΔC| separately for `iti_seq_scale = 0` arms and live-ITI arms. Print ΔC per arm in scientific notation.
- **(G2)** Compute the C4 gap from the config.
- **(G3)** Assert that `results_dev.json["code_sha256"]` equals the frozen hashes.
- **(G4)** Add the sign-flip permutation cross-check for all 22 Wilcoxon p-values.
- **(G5)** Label what each "±" means and fix the D→A header. Show the arm that was actually tested in §6. Add the full four-way −8 breakdown (ITI / pre-cue / rerace / free-roll) for the A2 arms.
- **(G6)** Rephrase "ZERO imports" and "346 independent checks".

**Round 2:** verify the regenerated report and generator diff, plus a determinism re-run of seed 322 from shard 1. No new fresh runs are required.

**Non-blocking follow-ups (each needs its own preregistration):**
- a faithful C4 (trough running up to encoding, or `enc_lo = 0`);
- ITI last-lit time and `E_sens` instrumentation;
- a bare 55-tu ITI without the phase wait;
- off-contour r√N arms and a varied-ω arm;
- a mode-1/2 local-adaptation arm;
- C3b at 260 tu.

---

## 5. Promotable claim

```markdown
> ## Promotable Claim (preregistered; self-attested local lock; independently audited)
> **`d405_wseq_autonomous_clock` (W_seq v2.3).** Continuous-time coupled-oscillator simulation; fresh seeds `321–340` (`n = 20`, disjoint from the 35 seeds in 27 prior W_seq JSON files); frozen code `1b073127…`/`7d3b2944…`; local lock `a1dcc46f…` (`2026-11-26T17:16:33Z`, self-attested until committed). 22 preregistered paired tests in 4 Holm families; primary exact two-sided Wilcoxon signed-rank (zero differences dropped), secondary exact sign test; all 20 seeds in every mean. Directions and equivalence margins were not preregistered; non-significant contrasts are reported as 95% CIs, not equivalence.
>
> **A1 — Pacemaker noise explains the 200-tu clock deficit (all 4 improvement tests Holm-significant; both C0 contrasts ns).** With gate thresholds fixed in absolute units at `μ = 1` (`C2b`), the gate opens `5.73 tu` into the roll and T2 `J12 = 57.0%`. Rescaling threshold and width to a fixed phase angle (`thresh/r = 0.032`, `width/r = 0.028`) equalizes the deterministic latency (all three such arms open at `2.0–2.2 tu`); they then differ only in pacemaker noise, set by `r√N`. At `r√N = 8` (`μ = 1, N = 64`): within-seed opening SD `1.94 tu`, `6.80` gate crossings/rollout, `J7.5 = 53.0%`. At `r√N = 40` (`μ = 25, N = 64`): SD `0.46 tu`, `1.79` crossings, `J7.5 = 93.0%` (`+40.0 pp`, `20/0/0`, Holm `p = 1.1e-5`). Versus `C2b`, `μ = 25` raised `J12` to `75.0%` (`+18.0 pp`, CI `[+8.4, +27.6]`, Holm `p = 0.0039`) and gate-aligned `Jpg7.5` to `85.0%` (`+18.5 pp`, Holm `p = 0.0030`). A second `r√N = 40` arm at lower radius and speed (`μ = 9, N = 178`) gave `J12 = 74.5%` (`+17.5 pp`, Holm `p = 0.0046`; sign-test Holm `p = 0.058`), opening SD `0.43 tu`. Versus the teleported 40-tu scaffold `C0`: `J12 −0.5 pp` (CI `[−10.3, +9.3]`), `Jpg7.5 −6.5 pp` (CI `[−13.5, +0.5]`). One clock frequency, two `r√N` levels: the `r²N` combination is supported only at fixed `ω`; `ω`-scaling and "`N = 1600` at `μ = 1`" are predictions.
>
> **A2 — A stimulus-gated intrinsic homeostat clears unforced ITIs (5/6 Holm-significant; test 6 duplicates test 1).** A global two-variable hysteretic (FHN-type) inhibitory switch (`refrac_mode = 5`) whose update reads only body state — summed supra-threshold hidden power and sensory energy `E_sens = max(0, mean|s_j|² − 1.5)` — with no cue labels, pacemaker phase, episode index or external `−8` ITI clamp, acts as a no-sensory-input timeout: sustained hidden activity without sensory drive latches a global DOWN state that only sensory drive releases (`refrac_decay = 0`); unforced rollouts self-quench at `29.5 ± 2.2 tu`. On unforced ITIs it cut ITI lit fraction `96.7% → 24.3%` (Holm `p = 1.1e-5`), set cross-episode `D→A` to exactly `0` on `20/20` seeds (unforced `C3b`: `0.191`, nonzero on `17/20`; Holm `p = 7.6e-5`), and raised T2 `J12` `53.0% → 73.0%` (`+20.0 pp`, CI `[+4.6, +35.4]`, Holm `p = 0.033`) and `Jpg7.5` `66.5% → 85.5%` (Holm `p = 0.018`); neither accuracy contrast is significant on the secondary sign test (Holm `p = 0.105`). The gain comes from the six seeds on which `C3b` collapsed (`J12 ≤ 20%`), which are exactly the six with the largest `C3b` `D→A`. Versus this study's phase-trough clamp `C4` — which, unlike d399's, leaked (`D→A = 0.157`, nonzero on `17/20`) — `J12 +6.0 pp` (CI `[−0.7, +12.7]`, ns). During the post-training EP probe the switch stays on its inactive branch, so the homeostat contributes exactly zero inhibition and the EP gradient is bit-identical to the frozen one (`20/20`). Leaving `seq_scale = 26` on during the ITI changed no reported outcome (max `|ΔC| = 1.5e-10`). On a 260-tu clock (`μ` rescaled to `42.25`, homeostat unchanged, free-roll clamps also removed): `D→A = 0`, `J12 = 76.0%` (descriptive; untested, no 260-tu control).
>
> **A3 — T3 generalization; T4 non-harm only (2/5 Holm-significant; the three C0 contrasts ns).** T3 cross-episode leak `0.1931 → 0.0007` (Holm `p = 9.5e-6`); strict joint accuracy `72.0% → 88.0%` (`+16.0 pp`, CI `[+8.4, +23.6]`, Holm `p = 7.3e-4`); versus `C0` `−3.0 pp` (CI `[−7.1, +1.1]`). T4 does not discriminate the homeostat (unforced `C3b 97.5%`, `C5 95.5%`, `C0 97.0%`; `C5 − C0 = −1.5 pp`, CI `[−5.6, +2.6]`).
>
> **A4 — Clamp-removal boundary (2/5 Holm-significant).** Removing the free-roll `−8` pre-phase (training identical to `C5` by construction) left per-seed outcomes unchanged on `18/20` (T2; `+1.0 pp`, CI `[−0.4, +2.4]`), `20/20` (T3) and `20/20` (T4) seeds. Also removing the within-episode pre-cue and rerace `−8` gaps (zero `−8` steps) kept T2 `J12 = 71.5%` only by triggering `14.05` `−10` match-retry reraces per seed (vs `0`; Holm `p = 1.5e-4`; `−10` filing steps `750 → ≈4262`). With retry disabled, `J12 = 17.0%` (`−57.0 pp`, CI `[−73.8, −40.2]`, Holm `p = 1.5e-4`). The 16 seeds that needed retries are exactly the 16 that failed without them.
>
> **Required qualifications.**
> - Lock and timestamps are self-attested until committed; shard-time module provenance rests on clean git state plus bit-exact re-execution of seed `321`.
> - `E_sens` carries no labels but is stimulus-driven: it exceeds threshold only under cue drive, and stays at zero in ITIs partly because the protocol switches sensory↔hidden coupling off outside cue windows. Sensory energy levels were not logged.
> - The homeostat is a timeout (`≥ 21.7 tu` of lit activity to fire at `α_u = 0.04`). It works here because ITIs, lengthened by the phase-locked wait, far exceed it; it cannot clear 0.6-tu within-episode transitions, and it cuts off any autonomous rollout after about 30 tu. The bare 55-tu ITI and the lit-while-gate-open regime are untested.
> - EP dormancy is verified in one probe window per seed; `ΔC = 0` tests `W_seq` isolation, not the homeostat.
> - Remaining protocol scaffold: pre-cue `−8` gaps (or `−10` retries); `−10` carving suppression (750–1000 steps/seed); phase-locked episode and rollout onset; per-window externally switched coupling gains; argmax/key-match filing controller; EP nudging with a frozen inhibition field; free-roll `−8` pre-phase in `C5`.
> - Not established in this study (dev-only hypotheses): failure of local single-register adaptation, Kramers barrier values, lateral-inhibition magnitude, homeostatic quench time inside the ITI.
```