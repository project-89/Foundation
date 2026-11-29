# Independent Adversarial Audit (Round 1) — `claude-fable-5-2` (Zero-Truncation)

- **Model:** `claude-fable-5-2` (`--tools ""`, zero file/shell access)
- **Input Bundle:** `363,510` bytes (`355.0 KB`, 100% of locked source files + `REPORT.md` + `PREREG_LOCK.json` + receipts)
- **Output Tokens:** `89568` (Thinking: `85134`)
- **Exact API Cost:** `$6.5705`
- **is_error:** `False`

---

**Verdict: `PASS_WITH_NOTES`.** The sealed result (PARTIAL, 4/6) stands: I found no position leak, no tunnelling path and no oracle on an intact arm, and every statistic I could recompute matches. Nothing is BLOCKING, but REPORT.md needs an erratum, chiefly because the gate C2 toggles is not the verified `ConfidenceSurpriseGate` recurrence.

**Scope.** This session has no file or shell access and plan mode is on, so I worked only from the pasted sources and wrote nothing to disk. I did not re-run code, recompute SHA-256 digests or inspect commit `4f7b5a332`. Per-seed differences were not in the paste, so the bootstrap CIs, permutation p-values and the Wilcoxon counts for C1, C3, C4, C5 and C6 are unchecked.

I use BLOCKING for anything that changes a preregistered verdict or breaks the seal, MINOR NOTE for a claim that is wrong or wider than the evidence, and OBSERVATION for design facts relevant to d422.

## 1. Leakage, tunnelling, contamination

- **Position: clean.** Every `observe()` channel depends only on relative geometry within sensor range and wall occlusion. The organism never reads `step`, `viability` or `last_outcome`.
- **Tunnelling: clean.** Each movement leg is tested against wall centrelines and a detected crossing cancels the move, so zero crossings is enforced, not just counted.
- **Sanitized consequence: clean.** Only `outcome_shock` and `starved` reach the organism.
- **Oracle: clean on intact arms.** `set_pose_oracle_control` is called only in the S5 control arm.
- **OBSERVATION (true heading):** `landmarks[8:16]` carries `exp(i(hd − grain_ang))`, a compass within 0.30 of any landmark. "Zero-GPS" holds for position only.
- **OBSERVATION (checks are schema-level):** the 261,982 obs/cons checks validate dicts that `observe()` and `sanitize_consequence()` build literally. They cannot fail and cannot see information content.
- **OBSERVATION (C1 restart alignment):** the byte restart coincides with respawn at the start, so the fresh pose is automatically aligned with the stored map (±0.03, ±0.20 rad). C1 does not test relocalisation from an arbitrary pose, and there is no continuous no-kill arm.

## 2. The four confirmed rungs

| Rung | Idle floor | What the contrast isolates | Stands? |
|---|---|---|---|
| C1 | Intact 6.60 vs idle 0 (1.9 goals, 7.6 nutrients) | Persisted learned state vs none, through serialization | Yes |
| C2 | Scores cannot go negative (maze has no toxins or nutrients) | Gate composite vs no extinction at all | Yes, narrowed |
| C4 | Scores cannot go negative | `W_seq` waypoints with SLAM matched; arms are identical until first goal capture | Yes, thin |
| C5 | Chance 0.5; Intact 0.779; BellsZero 0.196 | No held-out pair in training; plasticity frozen; scent carries bank only | Yes |

**MINOR NOTE N1 (C2, erratum required).** C2 cannot be recorded as confirming `ConfidenceSurpriseGate`.
- **Dead code:** `surprise_gate_step_failure/success` are called only inside `verify_all_pillar_invariants`; `surp_leak` and `surp_thresh` are unused at runtime.
- **Runtime rule:** `_nb_apply_surprise_gate_patch` uses `s += 0.9·mis·max(c, 0.65·M)` against threshold `max(0.45, c)`.
- **Opposite property:** at a full-strength remembered site it opens in 1 tick at c = 0.5 and 2 ticks at c = 0.9. The pillar check certifies "c = 0.50 protected".
- **Erase mask:** on opening it multiplies `M_bank` by a Gaussian erase (radius 0.28, about e^−6.5 at centre), stamps exposure and zero-fills all of `W_seq`. "Pure-ODE, zero heuristic masks" is not accurate.
- **What C2 shows:** threshold-triggered erasure beats an arm with no extinction path. Without the gate `M_bank` never decays, and the `mem_res` depression is undone by the 1800-tick inter-life rest.
- The `mem_res` resource is a genuine continuous rule, but it runs in both arms.

**OBSERVATION (C4).**
- It is the weakest pass: p = 0.01387 against a Holm step threshold of 0.01667, sign test 0.096.
- There is no symmetrised or shuffled `W_seq` control, so directedness is untested.
- `W_seq` acts by placing a gain-28 source at the next landmark's remembered position.

**MINOR NOTE N2 (S5).** Intact also has `W_seq` and captures more goals, so `stop_on_goal` shortens its trials and its drift time. The cleaner comparison, NoWSeq 0.144 vs dead-reckoning 0.298, still holds.

**OBSERVATION (C5).**
- SlotOnly is a coin flip on held-out pairs by construction: the maximum partial match is 0.5, below the 0.72 screen floor.
- The triad's form `w_b·(1 + w_c·f)` is the task's generative rule.
- The avoid response is a scripted ±1.08 rad heading.
- The triad "EP" is a scalar score function with an explicit chain rule.

**OBSERVATION (C1).** The sign test is 13/7 (p = 0.26), so the effect is carried by magnitude. EP_Off (0.97) scores below Wiped (3.07): maps without learned valences are worse than no memory.

## 3. Mathematical accuracy

| Claim | How I checked | Result |
|---|---|---|
| Holm adjusted p, six rungs | Recomputed step-down | All match |
| BH q, nine secondaries | Recomputed | All match |
| p = num/den, all 15 | Division | Match |
| Sign tests (six primaries, S1, S3) | Binomial tails | Match |
| Student-t CIs, six | t₁₉ = 2.093 | Match |
| Leave-one-out min/max, six | (20·mean − x)/19 | Match |
| 15 arm-mean differences | Per-arm summary | Match |
| DP Wilcoxon unit check 74/512 | Enumerated by hand, 37 subsets per tail | Match |
| C2 14/2¹⁴, S1 10/2²⁰, S8 4/2²⁰ | Subset counts | Consistent with W/T/L |
| EP O(β²) | Ratios 3.9993 and 4.0001 from listed errors | Match |
| Bessel | Recurrences match A&S 9.7.1; 15-term truncation at κ = 26 is about 2e-16 | Holds |
| Lyapunov | dt ≤ 1.6/(8D + κ_max) < 2/λ_max | Zero violations expected |
| ChiralRing 0.81986 | Four Euler substeps from \|p\| = 1 | Match, but see N5 |
| BudgetRule | λ = Re⟨C,g⟩/(2‖C‖²) cancels first-order norm change | Correct per block; see N4 |
| R3 bytes | `tobytes`/`frombuffer` is exact; 84,610 B plausible | Match |

- **MINOR NOTE N3 (wall counts):** the code gives 25 − n_braid, so C1 has 21, C6 21, C3 22, C2 23 and C4 25. The report says 23–25.
- **MINOR NOTE N4 (budget total):** four blocks each get B/3, so the real cap is 0.96, not 0.72. Observed mean maxima are 0.944 (C1) and 0.875 (C6).
- **MINOR NOTE N5 (chiral current):** 0.81986 is the first-tick value of an autonomous recursion, identical in the lock and in every arm. With the ring on, thrust gain saturates at 1.0; its only live effect is a ±12% curiosity modulation. FrozenPacemaker is a 12%-thrust arm.
- **MINOR NOTE N6 (inert pillars):** the report lists these as integrated, but no rung exercises them.
  - Every task sets `n_sheets = 1`, so ContextGain never runs.
  - CenteredReading and the bell phase row feed only sheet selection.
  - The slot bank is unused in the intact arm (`n_slots_used` 0.0).
  - The asymptotic Bessel branch never runs (max κ 14.05).
- **MINOR NOTE N7 (doc/code drift):** the gate patch docstring says 0.13, BOTH L-paths and 0.24 where the code has 0.14, EITHER and 0.28. `body_C(0)=0` is true only for the motor–hidden block.
- **OBSERVATION (seal):** the lock proves code at lock equals code at run. It cannot show the deterministic fresh seeds were never executed earlier. The timeline is consistent: lock 09:16:01, run about 09:19:37 to 09:22:58.

## 4. Why C3 and C6 failed

These are diagnoses from the code and arm means, not from re-running.

**C3**
- **Noise is learned too late.** `noise_var` is stamped at the organism's own position, so it can only act after the organism is already in the turbulence, where exposure has already suppressed curiosity.
- **There is no fork.** The maze is a random Kruskal tree. Two of the start cell's three neighbours lie inside the first turbulence disc, and the goal route can run through the noisy columns.
- **The penalty is severe.** In turbulence the intact arm's curiosity drops about 50× and absorption rises about 40×.
- **It moves the wrong way.** Intact collects fewer quiet-wing nutrients (1.8 vs 2.5) and takes more toxin hits (1.6 vs 1.35).
- **Floor effect.** Goal rate is about 20%, and Intact does not beat RandomExplore (S4 p = 0.76).
- **The flag toggles two things.** `enable_snr_curiosity` changes the curiosity rule and adds an absorption term.
- **Estimator false alarms.** The lag-1 estimator also fires on motion reversals in quiet regions.

**C6**
- **The budget binds but does not reach behaviour.** S8 confirms the bind. Valence enters planning through `v/(0.008+v)` and `min(1, |v|/0.045)`, which saturate well below the per-bank cap (about 0.087 mean coupling).
- **No competition.** Budgets are per bank, so nothing is reallocated between banks. It acts as a norm clip.
- **The control is also clipped.** The median S8 difference is 13.48 against a ceiling of 13.84, so NoBudget sits near its own 14.44 clip in at least half the seeds.
- **The metric is too noisy.** Toxins re-arm every 10 ticks; the difference SD is 7.49 on a mean of −0.28. Even the 12%-thrust arm is not separable (p = 0.068).
- **Three disruptions at once.** Flip, relocation and gate opening land on the same tick.

## 5. Lessons for d422

1. Make each pillar check call the function the tick loop calls. Either wire the verified gate recurrence into the runtime or stop citing it.
2. Add specificity controls to the confirmed rungs:
   - C2: a naive-extinction arm, and `M_bank` erase separated from the `W_seq` wipe.
   - C4: symmetrised and order-shuffled `W_seq`.
   - C5: a direct test against 0.5 and an additive-factor baseline.
   - C1: a no-kill arm and a restart away from the origin.
3. Rebuild C3 around a real fork whose goal route never crosses turbulence.
   - Estimate noise during stationary think ticks.
   - Ablate the curiosity rule and the absorption term separately.
   - Tune on dev until Intact clearly beats RandomExplore.
4. Rebuild C6 with one budget shared across banks and a non-saturating readout, or make reversal latency the primary.
   - Use a matched plain clip as control.
   - Apply one disruption per run.
   - Use a bounded metric.
5. Exercise `n_sheets = 2`, ContextGain and CenteredReading in a rung, or drop them from the claim list.
6. Size n from dev-seed variance, and replicate C4.
7. Generate report prose from measured values, not fixed text.

Pasting `per_seed_compact` from `audit_extract.json` would let me close the remaining Wilcoxon, bootstrap and permutation checks.
