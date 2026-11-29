# Independent Adversarial Audit (Round 1) — `claude-fable-5-2` (Zero-Truncation)

- **Model:** `claude-fable-5-2` (`--tools ""`, zero file/shell access)
- **Input Bundle:** `399,511` bytes (`390.1 KB`, locked source files + `REPORT.md` + `PREREG_LOCK.json` + compact 20-seed receipts)
- **Output Tokens:** `119516` (Thinking: `114910`)
- **Exact API Cost:** `$8.1160`
- **is_error:** `False`

---

# Stage 6B audit (`d423_causal_sequence_chaining`)

**Verdict: PASS_WITH_NOTES.** I found no BLOCKING defect in the material supplied, and every statistic I recomputed matches the report. The main caveat is that the SQ3 and SQ4 primary contrasts are against controls that score exactly 0.0 in all 20 seeds, so they could not have failed comparatively. "6/6" is better read as SQ1, SQ2, SQ5 and SQ6 confirmed comparatively (SQ6 with a confound), SQ4 standing on its secondary S4, and SQ3 as a demonstration.

**Scope limits.** This session has no file, shell or plan tools and plan mode is on, so I ran nothing and wrote no plan file. The audit is of the pasted text only.
- I did not verify the SHA-256 digests, commit `3bdd5f965`, or the lock-before-fresh ordering beyond the self-reported timestamps (lock 20:33:25Z, fresh 20:36:49Z).
- `__init__.py` was not pasted, and its locked hash is not the empty-file hash, so it has content I have not seen. The dev artifacts, `audit_extract.json` and the per-arm per-seed records were not pasted either.
- I did not recompute the bootstrap CIs (they need the seeded RNG) or rerun the EP gradcheck.

## BLOCKING

None.

## MINOR NOTES

**N1. SQ3 and SQ4 primaries test against a control pinned at the idle floor.**
- Report §4 shows DecoupledMaxPeak and Symmetrized both at `+0.0000 ± 0.0000`; in both rungs the intact mean ± SD equals the contrast mean ± SD to four decimals.
- Scores are never negative, so with the control at zero a loss is impossible and the Wilcoxon p is 2/2^n. Six seeds with any intact capture would have sufficed for either rung, the other five held as observed.
- **SQ4:** the symmetrized arm (0.00) is below the no-`W_seq` arm (1.45), so it is a harmful control, not a neutral ablation. The claim survives on S4 (directed vs NoWSeq: +1.30, 15/3/2, p = 0.00557), which would also pass Holm as the primary. The effect to cite is +1.30, not +2.75.
- **SQ3:** there is no neutral arm, and the zero is structural.
  - The bridge source is `decoupled_portal_gain = 88` against a real reward source capped near 25, at equal distance from the hub.
  - `eval_steps = 30`, where the direct route takes about 13 ticks and a detour needs at least ~32 by my path-length estimate.
  - Decoupled detours in 60/60 eval lives; intact detours in 18/60 (all three lives of the six tied seeds).
  - After relocation the goal is reachable on Floor 0, so a no-portal arm would probably also go direct. The rung shows the max-peak bridge hurts, not that coupling heals.
  - This escalates to BLOCKING for SQ3 if 88.0 is not the value d422 actually locked.

**N2. `regime_sig` is a perfect, global, noise-free regime id.** The orthonormal bank maps each world regime to exactly one floor, instantly and at any distance. The hygiene check bans the key name `regime_id` but passes the same information as `regime_sig`. The report discloses the channel. The consequence is that trigger-vs-decoy (SQ1, SQ2) and pad order (SQ6) are read from the world's state, not inferred.

**N3. The SQ6 control changes three things at once.**
- `OrderBlind_SingleFloor` removes floors (`max_floors=1`) and coupling (`none`) together.
- Only the intact arm is killed and restarted (`from_bytes(..., seed*1000+609)`), which reseeds its motor-jitter RNG and resets its pose to the map origin. This is the one init-RNG divergence I found.
- In 9 of 20 seeds the intact arm never met the dead-end regime (`sq6_intact_n_carved = 3`), so there the task is a 3-floor chain like SQ2.
- A multi-floor, no-portal arm with a symmetric restart would isolate the claim.

**N4. Inert or untested pillars.**
- **Chiral ring:** it has no inputs. `intact_min_chiral_current` is 0.819863 in every seed, identical to the lock value, and `cpg_drive` is a constant 1.0.
- **Bessel asymptotic branch:** it never executes at runtime (`max_ep_kappa_all = 7.86`, switch at 26).
- **EP:** valence ends at the per-bank budget cap (0.96/4 = 0.24) in every seed, so it acts as a one-shot switch. No rung depends on gradient fidelity.
- **Toxin, nutrient, negative valence, metabolism:** no such entities exist, and `step()` never reads `viability`, `last_outcome`, `starved` or `step`.

**N5. Pillar-invariant gaps.**
- The suite's docstring claims a `depth1_only` isolation check; no such check exists.
- `_build_effective_gamma_and_decoupled`, which implements all three control modes, has no unit invariant.
- The Theorem 7 test uses nested conductances, but at runtime each carved floor starts with fresh walls, so the premise is not guaranteed. That is a candidate cause of the 6/20 intact detours (my hypothesis from reading the code, not measured).

**N6. "Zero-bleed" holds for the gradient stencil, not the field.** Cut bonds floor at `g_min = 1e-6`, and steering uses `log(psi + 1e-12)`, so a 1e-6 leak still sets direction. This plausibly makes the single-floor SQ6 control hover at the locked vault. It is inferred from the code and no invariant exercises it.

**N7. Report wording.**
- "3,364,784 multi-floor product-graph substeps" also counts single-floor ticks (SQ4 has one regime).
- "Intact arms strictly above 0.0 idle floor" is true of means only; intact is exactly 0 in six SQ3 seeds and five SQ4 seeds.
- The "Seed 0" pillar invariants run on hardcoded seed 42301.

**N8. Gate wiring.**
- The py/pyO parity gate is an optional flag and is not part of `overall_pass`.
- A hash mismatch would not change the report's verdict string.
- The lock's `hyperparams` block lists defaults, while SQ4 and SQ5 run `wave_kappa0 = 0.42` (15× the default). The code hash does cover this.

## OBSERVATIONS

- **O1.** S3, S5 and S7 are not independent evidence. S3 duplicates SQ3 (same 14/6/0, same p), S5 is zero by code path, and S7 is a `tobytes`/`frombuffer` identity.
- **O2.** The engine hardcodes some episode semantics: portal stamping is skipped when `_life_tick <= 1`, `shock >= 0.48` is treated as terminal, `begin_new_life` is an undisclosed harness signal, and decoupled mode assumes `active_floor == 0`.
- **O3.** Absolute intact reliability is modest: SQ3 42/60 eval lives, SQ4 about 31/60, SQ5 about 38/60, SQ2 roughly one in three.
- **O4.** The disjointness scan catches literal seeds only. The lock cannot prove fresh seeds were never evaluated by direct import, and the Numba cache is outside the hash lock.
- **O5.** The locked source has stale comments: 22 vs 24/25 walls, an SQ3 "nutrient", and wrong SQ4/SQ5 cell counts.
- **O6.** `sj` and `cj` are shadowed in `step()` after their last use as indices; harmless.

## What held up

- **GPS:** `step()` reads only `ego_odom`, `whiskers`, `whisker_range`, `scents`, `landmarks` and `regime_sig`. The organism holds no world handle.
- **Consequences:** only the two-key sanitized dict reaches the organism, and triggers and pads carry zero reward.
- **Tunneling:** every leg is checked against wall centrelines and rejected on a crossing, with a net-chord check on top.
- **Init RNG:** all arms share seeds. In SQ1–SQ5 life 1 is bit-identical across arms, because the modes are inert until the first reward; a failed life 1 therefore gives an exact 0.0 tie.
- **Totals:** ticks, legs, substeps and activation sums all reproduce from the per-seed records.

| Rung | Control differs by | Control at floor | Standing |
|---|---|---|---|
| SQ1 | portal coupling only | no (1.86) | clean |
| SQ2 | coupling depth only | no (0.95) | clean, weak in absolute terms |
| SQ3 | bridge rule at gain 88 | yes, structural | demonstration (N1) |
| SQ4 | symmetrization | yes, below NoWSeq | stands on S4 |
| SQ5 | where consolidation writes | no (1.32) | clean, three real losses |
| SQ6 | floors, coupling, restart | no (1.04) | confounded (N3) |

## Statistics recomputed by hand

| Contrast | n ≠ 0 | W− | Count / 2^n | Raw p | Holm or BH |
|---|---|---|---|---|---|
| SQ1 | 18 | 1 | 4 / 262144 | 1.5259e-05 | 7.6294e-05 |
| SQ2 | 12 | 2 | 6 / 4096 | 0.00146484 | 0.00292969 |
| SQ3 | 14 | 0 | 2 / 16384 | 1.2207e-04 | 3.6621e-04 |
| SQ4 | 15 | 0 | 2 / 32768 | 6.1035e-05 | 2.4414e-04 |
| SQ5 | 19 | 22 | 1060 / 524288 | 0.00202179 | 0.00292969 |
| SQ6 | 20 | 0 | 2 / 1048576 | 1.9073e-06 | 1.1444e-05 |
| S1 | 17 | 0 | 2 / 131072 | 1.5259e-05 | 3.0518e-05 |
| S2 | 12 | 3 | 10 / 4096 | 0.00244141 | 0.00292969 |
| S3 | 14 | 0 | 2 / 16384 | 1.2207e-04 | 1.8311e-04 |
| S4 | 17 | 20 | 730 / 131072 | 0.00556946 | 0.00556946 |
| S5 | 20 | 0 | 2 / 1048576 | 1.9073e-06 | 1.1444e-05 |
| S6 | 18 | 0 | 2 / 262144 | 7.6294e-06 | 2.2888e-05 |

All twelve rows match the report. The following also match:
- all six primary means;
- the Student-t CIs, given the reported SDs (I checked the SQ3 SD independently);
- every reported sign test;
- leave-one-out bounds for SQ1, SQ2 and SQ5;
- the sign-flip permutation counts I enumerated: SQ1 4, SQ2 6, SQ5 1,896, S2 8, S4 904;
- the DP unit check, 74/512.

## Mathematics checked

- **Lyapunov descent:** the code's step is 80% of the 2/λ_max limit, using a Gershgorin bound that equals its denominator exactly. Zero violations is therefore guaranteed by construction; it is a regression check, not an empirical result. The unit-test `dt` 0.159363 equals 1.6/10.04.
- **Bessel:** both recursions match A&S 9.7.1 and the power series. At the switch point κ = 26 the sixteenth term is about 1.4e-16, so fifteen terms meet the gate with roughly 5× margin.
- **EP gradcheck:** the reported errors give ratios 4.0000 and 4.0001 and a constant implied finite-difference norm, consistent with O(β²).
- **`W_seq`:** the partitioned norm 1.06394 equals 1.65 × 0.65 × 0.996², and the asymmetry 1.50463 is √2 times that. Symmetrization is Hermitian with the norm restored.
- **Surprise gate:** opening at step 2 reproduces (charge 0.648, then 1.271 against a threshold of 0.831).
- **Local depression:** `(I − uu†)W` removes transitions into `u` exactly. The target vector carries a heading-dependent phase, so at a different approach heading the removal is partial; the unit test does not exercise this.
- **R3 round-trip:** exact by construction.

## Suggested follow-up (non-confirmatory, as an addendum)

1. Verify the hashes and that `3bdd5f965` contains the lock and no fresh results.
2. Confirm that 88.0 is the d422 value.
3. Run SQ3 with a `none` arm, plus a sweep over gain and eval window.
4. Run SQ6 with a multi-floor no-portal arm and a restart on both arms.
5. Run a fresh seed block (for example 42331–42350) to test the tightly tuned eval windows.
