# Opus 5.5 Independent Adversarial Audit — `d398_v1_mouth_arbitration`

- **Model:** `claude-opus-5-5` (1 independent agent, `--tools ""`)
- **Cost (USD):** `$3.7175385999999997`
- **Usage:** `{"input_tokens": 2, "cache_creation_input_tokens": 267846, "cache_read_input_tokens": 34913, "output_tokens": 78389, "output_tokens_details": {"thinking_tokens": 70798}, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 267846, "ephemeral_5m_input_tokens": 0}, "inference_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 78389, "cache_read_input_tokens": 34913, "cache_creation_input_tokens": 267846, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 267846}, "type": "message"}], "speed": "standard", "fallback_credit": null}`
- **ModelUsage:** `{"claude-opus-5-5": {"inputTokens": 2, "outputTokens": 78389, "cacheReadInputTokens": 34913, "cacheCreationInputTokens": 267846, "webSearchRequests": 0, "costUSD": 3.7175385999999997, "contextWindow": 1000000, "maxOutputTokens": 128000, "thinkingTokens": 70798, "cacheCreationEphemeral5mInputTokens": 0, "cacheCreationEphemeral1hInputTokens": 267846, "canonicalModel": "claude-opus-5-5", "provider": "firstParty", "costBasis": "list"}}`

---

# Adversarial audit: `d398_v1_mouth_arbitration`

## Verdict: PASS-WITH-REPAIRS, but only for a narrower claim

**What holds up:**
- I recomputed by hand the E1–E6 means, confidence intervals, pos/neg/tie counts, the E5 Wilcoxon statistic and the Holm table. They all match.
- The S1 "coupled" numbers reproduce the main evaluation exactly.
- The S9 pre-stream G2 scores match the factor-run G2 test accuracy on 10/10 seeds. That includes seeds 248–249, which the timestamps place in a different process. So the runs are deterministic across processes.

**What does not hold up:** the headline "E7 S9 arbitration PASS". Of its three numbers:
- the 85.5× trigger drop is real, but it measures the router, not arbitration;
- "0/8 flips" was guaranteed by how the code is built;
- "0/1440 Set-A flips" could not have failed in either arm.

What can be promoted is a router-selectivity result plus a well-measured null on the "silence the op during training" hypothesis. It cannot be promoted as an "arbitration fix".

---

## 1. Is the arbitration local, and are there hidden shortcuts?

- **No flag or cue-ID leak in the organism code.** `respond()` receives no split information. `inspect_learned_tables` reads `world.cue_codes`, but only for analysis.
- **One thing I can't check from these files:** `gate.evaluate(..., "train", 0, ...)` and `(..., "test", 1, ...)`. Confirm that the 4th argument is an RNG seed and that `gate` never sets an organism attribute per split.
- **g_v1 reads a real v1 signal, but here it works as a calibrated train/test switch.**
  - In all 100 fresh runs, train mean k_v1 is 0.630–0.707 and test is 0.413–0.429. The two ranges never overlap.
  - tau_v1 = 0.56 sits exactly at the midpoint, and s_v1 = 0.035 is about 4 widths from each cluster. So g_v1 is 0.02–0.28 on train cues and 0.96–0.975 on test cues.
  - The test level of 0.42 comes from the factor-world design: every held-out cue shares exactly one half with a stored training register.
  - tau_v1 was never varied in dev (it is 0.56 in every candidate and is the class default), and where it came from isn't documented.
  - So "zero train/test mode switch" is true of the code, but not of how it behaves in this experiment.
- **Untested ways it can fail under distribution shift:**
  - g_v1 measures familiarity, not whether v1 is right. Once v1 stores a register for a held-out cue (any online exposure), g_v1 drops to about 0 and the op goes quiet. v1 alone scores **0.000** on held-out cues (see S1).
  - Noisy or heavily masked training cues lower k_v1, so the op starts speaking on training cues. On about 60% of seeds the op's grid is wrong.
  - The threshold is tied to this cue width and register geometry.
- **The arbitration only turns the op up or down; it never turns v1 down.**
  - J_eff scales I_op only. I_v1 is never reduced.
  - You can see the cost on G2_perm: the op's grid is exact on 9/20 seeds, but the coupled system reaches ≥0.95 on only 8/20. In S1, zeroing v1 scores 0.386 against 0.335 coupled.
  - The softmax mouth (mouth_beta = 6) also caps |I_op| at J_eff. On test cues I_op/I_v1 is about 2.1 for the student, against 3.45 for the baseline.
- **g_mat is local, but it is a counter that never decays.** It counts positive rewards per slot and saturates at 40. Repetition defeats it: 40 rewarded updates on a spurious pair sets g_mat = 1.

## 2. S9 / E7

| Headline number | What it actually shows |
|---|---|
| 8/40,960 triggers (85.5× lower) | A real router effect, lower on 10/10 seeds (Poisson ratio CI roughly 43–200×). The standard stream runs no EP updates, so the trigger count depends only on router settings and training history. **Arbitration plays no part.** |
| 0/8 stream flips | **Guaranteed by the code.** See the first bullet below. |
| 0/1440 Set-A flips, retention 1.000 | **Could not fail.** See the Set-A bullet below. |

- **Why 0/8 flips was guaranteed.**
  - The standard stream never calls `ep_update`, so every slot carved during the stream has pos_ep = 0. Set-A slots also have pos_ep = 0, since no Set-A presentation is ever routed to the op.
  - Every trigger is classed "new", which means at least one half is not an original G2 slot. So g_mat = 0, J_eff = 0 and I_op is exactly 0.
  - N4 shows that zero op current is bit-identical to switching the op off, so a flip is impossible.
  - The logged mean J_eff on triggers is 0.0 on all three seeds that had triggers. In the adversarial stream it is at most 0.02.
  - Even if it weren't built in, 0/8 only bounds the flip rate below 36.9% (95% Clopper–Pearson).
- **Mixed routes are hidden inside the "new" bucket.**
  - Seed 241's adversarial J_eff of 0.02 needs pos_ep of about 20 or more on one half, i.e. a trained G2 slot paired with a new slot. The "orig G2 / new" split requires *both* halves to be original, so mixed routes like this count as "new".
  - Slots carved during Set-A training (created after `g2_init_slots` was recorded) are also counted as "new".
- **The flip check never confirms the op actually fired.** `paired_clean_pickle_mouth_flip` re-routes with `learn=False` and reads ctx `J_eff`, which defaults to 0.0 when the route isn't factored. So in the student logs, "J_eff = 0" can't be told apart from "never routed". The baseline's mean of exactly 1.6 does show that all of its checks routed.
- **The Set-A clauses are vacuous.**
  - `run_256_stream` calls only `op_organ.sense_halves`. It never calls `respond` or `learn_from_reward`, so v1 never sees the stream.
  - Set-A presentations were routed to the op **0 times in both arms**, so there was no opportunity to flip. The 1440 counts presentations, not triggers.
  - The baseline passes these clauses equally (1.000 and 0). Only the trigger-rate clause separates the arms.
- **The "strictly beating trigger/flip rates" clause is only half-implemented.** The code compares trigger rates only. If "flip rates" meant Set-A flips (0 vs 0), the clause can't be satisfied at all. State which reading was used.
- **The stream was not uncapped.**
  - The code calls `expand_max_slots(320)`, and 19 of the 20 S9 records hit 320 slots on at least one half.
  - After saturation, unmatched presentations get s = −1 and can't route. That pushes trigger counts down in both arms, and possibly more for the stricter router.
  - The preregistered E7 text says "uncapped", so this is a protocol deviation.
- **The trigger drop is credited to the wrong setting.**
  - Every logged trigger had a minimum overlap of at least 15 (student 18–21, baseline 15–21). The min_overlap = 10 floor never decided a trigger.
  - The likely cause is raising min_partner_count from 3 to 8. No ablation separates the two.
  - min_partner_count is an absolute count, and the stream used 16 repetitions per cue, exactly twice the threshold. Any spurious pairing that repeats will eventually cross it, so this result is specific to 16 reps per cue.
  - The worst single seed is 245 at 4/4096 = 0.098%, just under the 0.1% bar.
- **An unreported finding, and the real retention signal in this data.** G2 accuracy after the adversarial stream:
  - Baseline: 0.495 → **0.143**. Seed 242 went 1.000 → 0.333, seed 245 went 1.000 → 0.014, seed 247 went 0.854 → 0.000.
  - Student: 0.500 → 0.493. But seed 245 went 1.000 → 0.931 after at most 4 triggers, roughly one rewarded update.
  - The readout weights W and phases c_a are shared across all slots, with lr_c = 0.5. So a single spurious rewarded update damages held-out generalisation.
  - This is exploratory and confounded (the student had fewer triggers and neg_scale = 0), but it must be reported. `results.json` leaves out post-adversarial G2.

## 3. The G2 negatives (E1–E6)

- **E5 passes as preregistered, but it is fragile.**
  - Checking G2 vs XOR: W+ = 125.5, z = 1.746, p = 0.0404. That uses the normal approximation with tie correction; with continuity correction it is 0.042.
  - The sign test is 10/8 (p = 0.41), and the G2 difference CI includes 0: [−0.028, 0.430]. G2_perm vs XOR is p = 0.00996.
  - Holm-adjusted p values are 0.137 and 0.060. Neither survives any family-wise correction.
  - XOR is structurally impossible for a single-channel U(1) op (Z2×Z2 can't be embedded in U(1)), so it is a weak control.
- **E4 passes by failing to reject, not by showing equivalence.**
  - A proper equivalence test (TOST) at ±0.15 gives a 90% CI of [−0.249, +0.192], which fails.
  - The "|diff| < 0.15" OR-clause lets the point estimate alone carry the pass.
  - S4 equivariance is built into the architecture (i.i.d. readout phases), so E4 is only an underpowered sanity check.
- **"Falsifying early op shouting" overclaims.**
  - Beyond silencing, the student changes seven things that are active in the comparison: min_overlap, min_partner_count, wd_W, neg_scale, the gating itself, the softmax mouth, and γ.
  - The quantity d393 actually cares about, the share of seeds stuck in the non-exact basin, is unchanged: G2 8/20 and G2_perm 8/20 (op grid 9/20) against a baseline of 8/20. Seeds where only one arm is exact split 3 vs 3 (McNemar).
  - The 95% Wilson CI for 8/20 is [0.22, 0.61]. The honest wording is "no rescue detected; an effect of about ±0.3 can't be excluded".
  - Dev data already predicted parity. The chosen config had a dev pooled score of 0.460 against the baseline's 0.461, and it was not the dev leader (student_g035 scored 0.494; student_g15 had 4/10 exact). How it was chosen isn't recorded.
- **The "dihedral / topological trapping" diagnosis is not supported by these files.**
  - REPORT.md contains no such analysis. The per-seed initial and final readout-phase classes (`init_readout_phases` / `readout_phases`) are on disk but were never tabulated.
  - The four readout phases are independent points with nothing keeping them apart, so they can cross. Their cyclic order is therefore not a topological invariant of these dynamics. At most this is an energy basin, which would need a barrier to be demonstrated.
  - The pooled exact rate of 16–17/40 is consistent with a ⅓ prior on cyclic order (p ≈ 0.14–0.23), but that is not a test.
  - In every arm, the count of "bijective additive" grids equals the exact count, so failed seeds end in non-bijective grids. That is neutral evidence.
  - What would settle it: cross-tabulate initial class × final class × exact solve.
- **Two things that should be in the headline.**
  - The exact-solve rate is 8/20 against 0/20 for both XOR and the rate-matched null (8 vs 0 seeds solved only by G2, p = 0.0039). This is exploratory.
  - v1 alone scores **0.000 on held-out cues in all 20 S1 counterfactuals on the rule arms**. Recalling the nearest stored register is always wrong for any rule that is bijective in each argument.
- **A seed-heterogeneity warning.** G2_perm exact solves by seed block: student 1/10 (241–250) vs 7/10 (251–260); baseline 2/10 vs 6/10. Since determinism across processes checks out, this is most likely genuine world-to-world variation. Note it as a warning about n = 20.
- **Minor:** the Mann–Whitney r is an unpaired rank-biserial on paired data. Label it as such.

## 4. Provenance, N4, EP gradchecks and prereg

- **The timeline is consistent.** N4 ran at 00:58:26, before the lock at 01:07:10 (`dev_tune.json` was generated in the same second). The first fresh runs started around 01:07:25–31. All script SHAs in the run records match the lock, and the N4 SHAs match too.
- **The git HEAD moved between N4 and the lock.** N4 ran at `9bdcd974` and the lock at `bf889d76`, with the same organism tree hash.
  - The tree hash comes from `git ls-tree` of the committed organism/ directory. It doesn't cover the working tree or any `lm_core` modules outside organism/.
  - Fresh run records carry no v1 provenance of their own.
- **One input is unhashed.** The v1 gate config at `foundation-runs/d1244/gate_l/FCXP0KSL_R64_W64_life_101.json` is loaded at runtime but neither locked nor recorded in the runs.
- **The `generate_report.py` edit needs its diff published.**
  - REPORT.md prints the *locked* SHA, not the SHA of the generator that produced it.
  - The edit was plausibly forced: the "|diff|" in E4 breaks the table lint. `results.json` is written before the lint runs, so the locked generator should produce an identical `results.json`.
  - Escaping alone wouldn't get past a plain `split("|")` lint, though. The escape-aware `(?<!\\)\|` regex suggests the lint was edited too, which would make this more than a one-line change.
- **The peeking guard has a gap.** The lock only looks for `fresh_*` and `s9_fresh_*` files. Running `dev_tune --seeds 241` or `s9 --cohort dev --seeds 241` would slip past it. Listing `runs/` would rule this out.
- **N4 is sound for what it tests.** Zero current is bit-identical to v1 alone, the op's RNG is isolated, and there is exactly one op branch per factored read (1344 = 960 + 384). It does not test the path where op current is nonzero.
- **The EP gradchecks pass, but one label is wrong.** "Mixed-reward" is false for the student: neg_scale = 0 skips the reward-0 trials, leaving 2 positive trials across 14 dimensions, several of them identically zero. These checks don't bear on any scientific claim.
- **S10 is close to a tautology.** The trace action is `resp.action`, so it only catches misalignment. The "verified" flags are guarded by `assert`, which disappears under `python -O`, and the "120/120" sentence is a literal string in the generator.
- **The "2×2 physical ablation" isn't one.** Each dev candidate changes 3–10 settings at once, and `student_g15_mat40_simple`, which was never run, is silently dropped.
- **The "exact d393 baseline" is a reimplementation.** Nothing bit-matches it against a real d393 record.

---

## 5. MUST-FIX

### A. Code changes or reruns

1. **Rerun S9 uncapped** (max_slots ≥ 4096), or downgrade E7 to "PASS with a protocol deviation (320-slot cap, saturated)". The rerun should also:
   - log when the slot bank saturates and how many presentations got s = −1;
   - log per-trigger factored, k_v1, g_v1, g_coh, g_mat and J_eff;
   - assert `factored` inside the flip check;
   - classify triggers as both-G2, mixed, Set-A or both-new.
2. **S9 2×2 to separate the effects:** {d393 router, strict router} × {fixed J, full_local}, plus a min_overlap-only router arm and an mpc-only router arm. These are cheap (about 2.5 minutes per run). Needed for any claim about which mechanism did what.
3. **Only if a retention claim is kept: an S9 variant that can actually fail.**
   - v1 processes the stream through `respond` / `learn_from_reward`.
   - Set A includes cues that share halves with G2 or stream cues.
   - Repetitions per cue of {16, 64, 256}.
   - An adversarial stream that repeats spurious pairs until they reach maturity (g_mat → 1).
4. **Baseline fidelity:** replay at least one d393 seed and bit-match the d393 record, or rename the arm "d393-style".

### B. Text or generator changes only (no rerun)

5. **Rewrite E7 along the lines of §2:**
   - the trigger drop is a router effect;
   - 0/8 flips is true by construction (J_eff is exactly 0);
   - Set-A had 0 routes, so no opportunity to flip, and the baseline matches;
   - the stream was capped at 320 slots and saturated in 19/20 runs;
   - the "flip" clause was only implemented as a trigger-rate comparison.
6. **Report post-adversarial G2 for both arms** (exploratory).
7. **Tabulate per seed:** initial and final readout-phase class, min_gap, grid category and exact solve. Then either support the trap diagnosis or drop it. Drop the word "topological" either way.
8. **Re-word the endpoints:**
   - E4: "non-rejection; TOST at ±0.15 fails".
   - E5: "passes at raw α; does not survive Holm; sign test 10/8".
   - E1–E3: "no rescue detected (8/20 vs 8/20, discordant 3:3)", not "falsified". List the seven bundled changes.
9. **Add exact-solve rates with Wilson CIs**, and the v1-alone 0.000, to the headline tables.
10. **Provenance:**
    - print the current `generate_report.py` SHA and its diff against the locked version;
    - regenerate `results.json` with the locked generator and diff it;
    - run `git diff 9bdcd974..bf889d76`;
    - recompute the tree hash and latest mtime now;
    - hash the d1244 gate config;
    - list `runs/`.
11. **Smaller corrections:**
    - retitle the dev table;
    - disclose how the config was chosen, that dev already predicted parity, and the dropped empty candidate;
    - disclose where tau_v1 came from and that the arbitration only scales the op;
    - fix the "mixed-reward" gradcheck label;
    - correct the "strict masked overlap" attribution.

**Minimum path to promotion:** all of B, plus A1 (or the E7 downgrade). A2–A4 are only needed for claims about mechanism or baseline fidelity.

---

## 6. Promotable claim for `project-89/Foundation`

> **d398 (`v1_mouth_arbitration`), prereg locked 2026-11-26T01:07:10Z, fresh seeds.**
>
> **(1) Router selectivity.** Raising the half-key router's thresholds (min_partner_count 3→8, min_overlap 4→10) cut op routing of never-seen random bandit cues, during a 256-cue × 16-rep stream, from 684/40,960 presentations (1.67%) to 8/40,960 (0.020%). It was lower on 10/10 seeds (241–250). Factored coverage of G2 train and test presentations stayed at 100%. Which threshold is responsible has not been isolated.
>
> **(2) Maturity gating.** The per-slot positive-EP maturity factor made op current exactly zero on all 8 remaining routes, so mouth flips were impossible by design (0/8). This is a design property, not a measured rate.
>
> **(3) Silencing the op during training does not rescue the basin.** Gating op current to J_eff ≈ 0.08–0.11 on familiar cues, bundled with six other changes, left the held-out exact-solve rate unchanged: G2 8/20 and G2_perm 8/20 (op grid 9/20), against a d393-style baseline of 8/20 on G2_perm (discordant seeds 3 vs 3). E1, E2, E3 and E6 fail. E5 passes at raw α only (Holm 0.137 and 0.060). E4 is a non-rejection; equivalence at ±0.15 is not shown.

**Required qualifications:**
- (a) Set-A retention was **not tested**. v1 never saw the stream, and no Set-A presentation reached the op in either arm.
- (b) g_v1 behaves as a familiarity switch calibrated to this task: train k_v1 ≥ 0.63, test ≤ 0.43, threshold 0.56. It measures familiarity, not confidence, and it only scales the op.
- (c) The router threshold is an absolute count, and S9 used 16 reps per cue, twice the threshold. No claim is made for longer exposure.
- (d) The stream's slot bank was capped at 320 and saturated in 19/20 runs (unless A1 is rerun).
- (e) The cause of the ~60% non-exact basin is still open. No trapping diagnosis is promoted.
- (f) v1 alone scores 0.000 on held-out cues.
- (g) Exploratory: under adversarial reward the baseline op loses G2 (0.495 → 0.143) while the student barely moves (0.500 → 0.493). This is confounded by trigger count and neg_scale, and it shows that shared readout parameters are fragile.