# Adversarial audit of `d428_grand_labyrinth_gauntlet` (Stage 8)

**Scope.** I only read. I had no file access or execution in this session, so I could not re-hash any file or re-run anything. Every finding below comes from the 17 pasted files. Each one is labelled:
- **[recomputed]**: I recomputed it from numbers in `audit_extract.json`.
- **[code]**: I traced it through the source.
- **[inferred]**: it follows from the code or data but needs a diagnostic to confirm.

---

## TOP-LEVEL VERDICT: `MAJOR_ISSUES`

**What holds up.** The confirmatory statistics are sound.
- Every primary and secondary p-value, Holm and BH adjustment, W/T/L count, sign test, Student-t CI and LOO range in `audit_extract.json` reproduces from that file's own fields.
- The 4/6 Holm outcome follows from those values.
- The exact DP Wilcoxon implementation is correct.

**What does not hold up.**
1. The addendum's "read-only quantitative receipts" cannot have come from the locked per-seed data.
2. The mechanism claimed for GL3 / S8 (and part of GL6) is confounded by a harness artifact. The C1 conclusion is unsupported and may be backwards.
3. Several headline "invariants" are true by construction, and two of the reported counts are inflated by aggregation bugs.
4. The d426 → d428 "remediation" comparisons are not like-for-like.

The six verdicts stand as statements about the contrasts as coded. Most of the explanatory prose in `REPORT.md` and `REPORT_ADDENDUM.md` needs repair before anything is cited.

---

## 1. Independent Arithmetic & Lock Verification

### 1.1 Primary family, Holm m = 6 [recomputed]

| Rung | Exact p (num / 2^n_nz) | Holm multiplier | p_adj | Step α | Verdict |
|---|---|---|---|---|---|
| GL5 | 2/2²⁰ = 1.907e-6 | ×6 | 1.144e-5 | 0.00833 | ✓ |
| GL4 | 50/2²⁰ = 4.768e-5 | ×5 | 2.384e-4 | 0.0100 | ✓ |
| GL3 | 4/2¹⁴ = 2.441e-4 | ×4 | 9.766e-4 | 0.0125 | ✓ |
| GL6 | 2344/2²⁰ = 2.235e-3 | ×3 | 6.706e-3 | 0.01667 | ✓ |
| GL1 | 46252/2¹⁷ = 0.35287 | ×2 | 0.70575 | 0.025 | ✗ |
| GL2 | 122760/2¹⁸ = 0.46829 | ×1, monotone → 0.70575 | 0.70575 | 0.05 | ✗ |

- **Denominators.** Each 2^n_nz equals 2^(W+L): 17, 18, 14, 20, 20, 20. All secondaries are also consistent (7, 20, 18, 20, 20, 19, 19, 20).
- **GL3.** p = 4/2¹⁴ means the single loss (−0.9016) must have the smallest |d| of the 14 non-zero differences. That fits score quantization: one capture difference in one of two lives gives (1.6 + 0.65·sp)/2, which lies in [0.80, 1.125]. The identical sign-flip p confirms it.
- **Sign tests.** All reproduce. Examples:
  - GL6: 2·21700/2²⁰ = 0.04139
  - S7: 2·94184/2¹⁹ = 0.35928
  - GL1: 2·41226/2¹⁷ = 0.62906
- **Student-t CIs** (t₀.₉₇₅,₁₉ = 2.0930) reproduce for all 14 contrasts to about 1e-6.
- **LOO ranges** reproduce from (n·mean − max)/(n−1) and (n·mean − min)/(n−1). GL1: (7.01544 − 3.97703)/19 = 0.15992 and (7.01544 + 4.55807)/19 = 0.60913.
- **Arm means → contrasts.** All reproduce (for example GL3 1.12329 − 0.08799 = 1.0353; S8 1.1455 − 0.1297 = 1.0158). GL3 is internally consistent: Intact made 23/40 captures at a mean capture time of about 219 steps, and (23·219 + 17·480)/40 = 329.9 steps ✓. DeadReckon made 2/40.

### 1.2 Secondary family, BH m = 8 [recomputed]

- All eight q-values reproduce: 7.63e-6, 7.63e-6, 0.01435, 0.03736, 0.09633, 0.18162, 0.59727, 0.60938.
- **Sensitivity.** S2 and S8 are close to guaranteed by construction (M1, B2). Removing them and recomputing BH over S1 and S3–S7:
  - S4: q = 0.0323, still confirmed.
  - S5: q = 0.018679 × 6/2 = **0.0560, not confirmed.**

### 1.3 Reported figures that are wrong or unsupported

| Figure | Problem |
|---|---|
| ADDENDUM D7: SD, Cohen's d, bootstrap and LOO columns | Irreconcilable with the locked data (B1). |
| "256 violations" | Double-counts pre-R3 violations (M9a). |
| "0 / 7,573,212 sweeps" | Denominator inflated by triple-counting in GL3 (M9b). |
| Cohen's d for GL3 / GL4 / GL5 | True values are 1.0708 / 1.2343 / 1.6989. The addendum's 1.0710 / 1.2344 / 1.6990 match its own wrong SD column (B1). |
| REPORT §5 EP row | Shows `1.000e-08` against the gate "< 1e-8". This is display rounding of a value just under tolerance; the code passes, but the row reads like a failure. |

Figures I checked and found correct:
- **D1 power numbers.** 12.3% / 3.2% and N = 255 / 393 for GL1; 12.6% and 245 / 377 for GL2. The arithmetic is right, but observed power is just a re-expression of p (m11).
- **M6 split.** 0.3332/0.73215 = 45.5% and 0.39895/0.73215 = 54.5% ✓.
- **D3 strata.** 13·0.2892 + 7·(−0.2503) = 2.007 = 20·0.1003 ✓.
- **REPORT d426 table.** Matches the diagnostic JSON on all 4 rows. Example: 10×10 pinched rate = (0.2909 + 0.25 + 0.137 + 0.2568 + 0.1474)/5 = 0.2164 ✓.

### 1.4 Lock integrity

- **Hashes.** "12/12 match" is self-reported, by `generate_report.py` and then by the render script. I could not independently re-hash.
- **`fresh_files_present_at_lock = []`.** This only proves that 4 candidate filenames were absent from the package directory.
  - `evaluate_single_seed()` has no lock guard. Only the `--single-seed` CLI path checks the lock.
  - The parity probe files are deleted after use.
  - So the receipt is necessary, not sufficient (see D14).
- **The locked `generate_report.py` was never exercised before locking.**
  - It calls `.items()` on a list, which is the crash.
  - Even without the crash, the d426 table reads keys that do not exist: `life2_mean_steps`, `slam_mean_err`, `doorway_pinched_frac`, `sm_grad_muted_in_contact_frac`. The real keys live under `summary` with different names, so the table would have printed zeros.
  - The reporting layer was therefore rewritten after the results were seen (M8).
- **Secondary family.** S1–S8 and BH q = 0.05 are fixed only through the code hash. `PREREG_LOCK.json` does not enumerate them.
- **Timeline.** Lock 10:50:27Z, cohort 622.9 s, parity 11:04:00Z. This is tight but consistent; confirm it in git (D14).

---

## 2. BLOCKING Findings

### B1. The addendum's D7 table cannot have come from the locked per-seed data [recomputed]

LOO extremes are deterministic functions of the mean, the minimum and the maximum, all of which are in `audit_extract.json`.
- **GL1.** D7 gives LOO [0.0956, 0.5818]. That would require max/min differences of 5.199 / −4.039. The locked values are 3.977 / −4.558.
- **GL5.** D7's lower bound of 1.5880 would require a max of 3.945 (locked: 4.252). Its upper bound of 1.7945 would require a min of 0.021 (locked: 0.330).
- **All six LOO rows are wrong.**
- **SD column.** Wrong in the 4th decimal on 5 of 6 rows: GL1 1.9511 vs 1.9514; GL2 0.8501 vs 0.8500; GL3 0.9667 vs 0.9669; GL4 7.3924 vs 7.3929; GL5 1.0040 vs 1.0041. The d column is mean / (that wrong SD).
- **Bootstrap CIs.** Differ from the locked B = 20,000, seed-20261130 bootstrap on 5 of 6 rows, with no other seed declared. Only GL4 matches.
- **Mean Diff column.** Matches exactly.

Correct means paired with columns that cannot be derived from the data means the table was not produced from the locked vectors.

**Consequence.** Every addendum receipt is unverified until reconciled against `reviews/opus46_r1_diagnostics.json` and a fresh recomputation (D1). That covers:
- p = 0.00748, 0.00970, 0.1847 and 0.0289;
- the correlation +0.5368;
- the D6 doorway numbers.

### B2. GL3, S8 and part of GL6: the DeadReckon arm starts every respawned life with a stale pose and loses the waypoint channel [code]

**The stale pose.**
- `GrandLabyrinthWorld.respawn_at_start()` teleports the body back to the start and sets `ego_odom` to zero.
- `GrandLabyrinthOrganism.begin_new_life()` resets `z_hd`, `z_grid`, `x_hat` and `y_hat` only when `reset_spatial_map=True`. Every harness call uses the default, False.
- So at tick 1 of each respawned life, the organism believes it is wherever its previous life ended.
- **Intact** recovers. Its start cell carries landmark pattern 0 and its `C_grid_lm` has been learned, so it re-locks within ticks: `w_drift` reaches 1.8 once `err_coarse` > 0.42.
- **DeadReckon** (`enable_landmark_coupling=False`) never re-locks. For the whole eval life it carries an offset about equal to the previous life's terminal displacement, up to about 2.4 world units corner-to-corner on the 10×10 maze. All of its atlas writes land in the wrong place.

**The waypoint channel.** `C_grid_lm` is only learned inside the landmark-coupling branch. In DeadReckon, `_update_sequence_memory_and_waypoint` therefore computes `C_grid_lm @ u_next = 0`, so `fam_n = 0` and W_seq waypoints never fire. The "single factor" silently switches off the habit channel as well.

**The data agree.**
- Wiped is a fresh organism each life, so its pose is correct by construction and it has no memory. It completes **52.5%**.
- Intact completes 57.5%. DeadReckon completes 5.0%.
- So a correct starting pose accounts for about 47 of the 52.5 points. The persisted map adds about 5 points (S3, not significant).

**Consequences.**
1. GL3's verdict holds only as "landmark coupling ON vs OFF under this harness". "52D SLAM drift stabilization" is not established.
2. C1's conclusion ("predominantly intra-life drift correction rather than inter-life map reuse") is unsupported. The dominant effect may well be inter-life re-localization after a teleport the harness itself imposes.
3. S8 (20/0/0) is largely measuring that teleport offset (DeadReckon maximum error 4.06).
4. GL6 phase 2 is entered through `begin_new_life` with no R3, so the Ablated (SLAM-off) arm gets the same stale pose there. GL2 and GL6 avoid it in post-R3 lives only because `from_bytes()` happens to drop the pose.

**Repair.** Run D2 and D3. Withdraw the mechanistic labels until then. In future, reset pose at `begin_new_life`, or give every arm the same "reborn at nest" prior.

---

## 3. MAJOR Findings

### M1. The per-tick "thermodynamic ledger" holds by construction on 4 of 6 rungs; S2 is an accounting artifact [code]

margin = W/T + I − (I_φ(I + ln n) − C₀) = W/T + (1 − I_φ)·I + C₀ − I_φ·ln n

- W/T ≥ 0, I ≥ 0, I_φ ∈ [0, 1] and C₀ ≥ 0. So whenever n_carved = 1, **margin ≥ 0 automatically**.
- GL1, GL3, GL4 and GL5 have a constant, noise-free regime and never carve a second floor. Their "0 violations" is a theorem, not a measurement.
- A violation can only happen when ln(n_carved) jumps early, before W/T has accumulated. That is exactly what α = 1.00 produces under σ = 0.52 noise (6 floors).
- So S2's 20/0/0 and "FALSIFIED_AS_PREDICTED" test whether noise-driven carving happens early. They are not a second-law test.
- The "nats" unit mixes viability units with the EP temperature of the motor system.
- GL6's filtered minimum (+0.00425) shows the only non-trivial case came within 0.004 of failing.
- **Repair.** Rename this as a bookkeeping inequality. Report violations only over ticks with n_carved ≥ 2, and report what fraction of ticks qualify.

### M2. The BH family is padded with near-guaranteed contrasts, and S5's confirmation depends on it [recomputed]

- S2 (M1) and S8 (B2, drift with vs without correction) were near-certain; the pillar check had already demonstrated S2's mechanism on dev seeds.
- Removing them gives S5 q = 0.056, not confirmed. S4 survives at q = 0.032.
- **Repair.** Report S5 as fragile. In future preregistrations, keep mechanism sanity checks out of the hypothesis-bearing family.

### M3. GL4, S4 and S5: a degenerate control, an implicit wall-follower, and an untested parity claim [code]

**(a) The SM-OFF control is a constant-forward bouncer.**
- GL4 sets `curiosity_source_gain=0` and `fatigue_beta_grad=0`, has no toxins, and has no learned valence until the first goal capture.
- So ψ_cur is zero everywhere and `eff_repel` is zero, and `cur_ego` falls back to (1, 0).
- SM-OFF cells are therefore a constant-forward wall-bouncer. GL4 tests "any steering signal vs none". It does not test "corridor-unblocked SM vs the normal curiosity field".

**(b) The chiral ring implements wall-following.**
- α_hall = 0.35·I, which ranges over about 0.03–0.26 rad, rotates F_wall. That is an asymmetric slide along walls, i.e. wall-following.
- In unbraided spanning-tree mazes, wall-following is the classic complete traversal.
- The study's own forbidden-words list includes `wall_follow` and `wall_hug`. The lexical gate passes while the behaviour is implemented mechanically.
- Without a constant-α control, attributing the effect to Aharonov–Bohm / Peierls dynamics is unsupported.

**(c) Mirror parity is untested.** S5 only shows that Ω = −0.55 also beats Ω = 0. A parity claim needs an equivalence test (TOST) on (u11 − u1m) and (u01 − u0m).

**(d) Unique cells conflate distance travelled with exploration.** A goal captured mid-window also stays as an M_bank attractor afterwards.

**(e) Retract "positive synergy".** The A×B interaction has p = 0.18 per the addendum itself.

### M4. GL5: FrozenMap is a necessity check, not evidence of Tolman-style re-planning [code]

- After rewiring, the frozen atlas keeps `e_open` cut (g ≈ g_min) and keeps `e_block` open, while the world has sealed it. Neither can be repaired.
- Failure is guaranteed, so 20/0/0 is expected.
- The informative contrast (live map vs no map or wiped map after rewiring) is not run. S6 tests W_seq pooling, not plasticity.
- **Repair.** Restate GL5 as "bond plasticity is necessary".

### M5. GL6 / S7 [code]

- **(a) S7 is not single-factor.** In "IsolatedBank_HeadroomMatched" each bank block is capped at 0.08, so total capacity is ≤ 0.32 against ≤ 0.08 for the shared pool. The arms differ in competition **and** in 4× total capacity; the pillar check itself shows the isolated bank-2 holding 0.32.
- **(b)** The 45.5 / 54.5 decomposition depends on the order of ablation.
- **(c)** The Ablated arm also carries the stale pose in phase 2 (B2).
- **(d)** p = 0.0289 is an unadjusted post-hoc test.
- **(e)** The 1.0-hit toxin difference (×0.36) accounts for about half of the 0.73 gain.

### M6. The doorway "remediation" invariant is a geometric property, not a measurement [code]

`_audit_conductance_doorway_widths(w_audit, base_cfg)` uses only the true walls and the config. No organism is involved. Its differences from the d426 measurement:
- **Grid.** It builds its own lattice with dx = 2L/(G − 1) = 0.0455; the engine uses 2L/G = 0.045.
- **Frame.** It works in an unrotated, axis-aligned frame. The comment claims it audits both frames; the code does one.
- **SLAM error.** None.
- **Criterion.** It counts single bonds > 0.25. d426 required the minimum of two bonds ≥ 0.25 and gated on exposure.
- **Maze scale.** The d428 10×10 maze is 13% larger (cell width 0.192 vs 0.170; half-extent 0.96 vs 0.85), giving 4.27 vs 2.83 grid cells per corridor before any engine change.

So "0 vs 21.64%" is not a like-for-like comparison. If D6 swept the engine kernel from cell centres, each pose cuts only about 8 small patches (σ_cut = 0.024), so doorways stay open almost trivially. The d426 failure accumulates from many poses under SLAM error.

### M7. The d426 → d428 headline comparisons are not like-for-like [code]

- **"57.5% vs 20.0%".**
  - Different metric: 2 eval lives after a 920-step discovery, vs life 2 of 1100.
  - Different maze scale and noise: d428 GL3 uses σ_gyro = 0.024.
  - Different n: 20 vs 5.
  - Different tuning: d428 was tuned per rung on dev seeds; d426 ran untuned defaults.
- **SLAM "0.130 vs 0.911".**
  - d428 places landmarks on a parity checkerboard: about 50% of cells, up to 49 on 10×10.
  - The d426 diagnostic uses a stride-2 grid: about 25% of cells, 25–26 landmarks on 10×10. If d426's bank is 16-D as REPORT states, the diagnostic's own placement forces aliasing.
- **"Muted 95.6–99.3% vs engaged 39–51%".**
  - d426's "muted" is the wall-proximity fraction of act ticks, and only 37–95% of those ticks had a non-zero gradient. It was measured on braided mazes with curiosity on.
  - d428's "engaged" comes from GL4, with curiosity off, on branching mazes.

### M8. The reporting layer was rewritten after the lock, with conclusions hard-coded [code]

`render_report_postlock.py` hard-codes:
- the banner's verdict list;
- numeric literals in the per-rung bullets ("+0.3508, 10/3/7, p = 0.3529", "+0.1559, 9/2/9", "+0.3332 … p = 0.1362", "CONFIRMED 20/0/0");
- the "CONFIRMED" tags in §3;
- `--workers 3`;
- the "positive synergy" interpretation.

I checked the literals against `audit_extract.json` and they match, so this is not fabrication. But it breaks the locked generator's "never hardcodes" principle and was written after the results were in. It must be disclosed.

### M9. Aggregation bugs inflate reported invariant counts [code]

- **(a) Thermo violations are double-counted.** `per_tick_thermo_violations` is persisted in the R3 header. GL2 and GL6 then sum the pre-R3 organism's stats with the post-R3 organism's stats, so the reported 256 = 2·V₁ + V₂. The 19/20 seed count is unaffected.
- **(b) GL3 Lyapunov counters are triple-counted.** In GL3's non-wiped arms, `_collect_org_stats(org)` snapshots the same cumulative object after each of three lives, and the snapshots are summed. Life-1 counters count ×3 and life-2 ×2 (`lyapunov_substeps_checked`, `total_pde_substeps`, …), so "7,573,212" is overstated.
- No verdict changes, but the reported quantities are wrong.

### M10. The observatory does not show what the addendum implies

- **(a) Presets are not the confirmatory regimes.**

  | Preset | Observatory | Study |
  |---|---|---|
  | `causal_quest` | regime noise 0.38 / dropout 0.16 | 0.52 / 0.22 |
  | `grand_gauntlet` | σ 0.0085 / 0.020 | 0.0095 / 0.024 |
  | `full_stack` | regime noise 0.18 | 0 |
  | `rat_labyrinth` | κ_slow 0.0022, ε 1e-12 | 0.55, 1e-2 |

- **(b) The live organism is mutated beyond the study's dynamics.** Config flips mid-life, `chiral_p` is reset, a 36-sweep re-equilibration runs when portals are toggled, and counters are grafted onto the organism after R3.
- **(c) "Read-only" hooks have side effects.** `get_narrator_telemetry()` and the ledger function initialise C₀ on first call.
- **(d) World snapshots break preset hooks.** `load_snapshot()` replaces the wall dicts, but `_shortcut_wall` and `_tolman_*_wall` still point to the old ones. Relocation and rewiring then silently do nothing, and `_initial_entities`, RNG state and counters are not restored. The addendum §4 calls these interfaces "verified".
- **(e) Security receipts are self-tests only.** [inferred] By size, the 13-file Opus bundle (537,272 bytes) matches these files minus the observatory, server, test and addendum (537,203 characters; the gap is consistent with multi-byte UTF-8). The server code was apparently never independently reviewed.

---

## 4. MINOR Findings

- **m1. The trigger-reward gate cannot fail.** `_run_ticks` checks `captured_kind ∈ {pad_alpha, pad_beta}`, but the world only ever emits `switch_a`, `switch_b` or None. The actual guarantee comes from the world's `_require(value == 0.0)`.
- **m2. R3 is not a full-state restore.**
  - It restores 15 arrays and some scalars. It does not restore pose, ring, resonator, `active_floor`, `z_body`, counters or RNG; the RNG is reseeded with +50 / +70.
  - The round-trip check compares exactly what was serialized, so "0.0" holds by construction.
  - Non-R3 respawns keep `z_body` and pose; R3 zeros them.
- **m3. `S_sm` does not affect decisions.** Only the telescoping audit reads it. `gamma_portal` is written but never read under `"none"`.
- **m4. Overrides are not fully declared.**
  - Not listed in `RUNG_CONFIG_OVERRIDES` (which claims "zero undeclared"): starvation off in GL1–GL5 (the world default is on), random rotation per seed, respawn jitter (0.012/0.08; 0.010 in GL3; 0 in GL4), GL1 `reset_regime=False`.
  - The GL1 comment "identically on both arms" is false from the second capture onward, once the W_seq caps engage.
- **m5. Hygiene gates are lexical only.**
  - The `queue` module is not forbidden, and list-based BFS or `scipy.ndimage.label` would go undetected.
  - The unused-config check is a substring count ≤ 1.
  - The zero-GPS check is a key whitelist.
  - Two legitimate but undisclosed allocentric channels exist: the landmark orientation channel is an absolute-heading compass, and `regime_sig` is a noisy encoding of the world's door-state index.
  - I found no actual (x, y) leak and no BFS/DFS/A*/queue search anywhere (world, engine, tasks, observatory). Union-find enumeration and the two-L-path bond check are not search.
- **m6. The engine contains thresholds calibrated to the world's reward schedule.**
  - shock ≥ 0.48 (between nutrient 0.30 and goal 0.72);
  - shock > 0.15 for W_seq updates; shock > 0.05 for M_bank stamping;
  - r_scent = 0.30, equal to the world's scent range;
  - 0.0032 default step cost; urgency centred at 0.65;
  - landmark thresholds tuned to the world's σ = 0.115 envelope.

  These are not lexical labels, but "zero hardcoded task semantics" overstates it.
- **m7. The null-regime checks cannot fail.** Ω = 0 vs (Ω = 0 and gain = 0) multiplies by zero either way; W_seq off vs (off and η = 0) skips the same branch. The matched-init check passes trivially because initialisation never reads the config.
- **m8. Task premises are never verified.** The zero-search rule also bans harness-side checks of the tasks themselves: is the GL1 shortcut actually shorter? How long is the GL5 detour? Shortest paths computed in the evaluator never touch the organism.
- **m9. Common random numbers break down.** The world `rng` is shared by odometry (drawn only on act ticks) and respawn jitter. Once two arms' think/act sequences diverge, they get different noise draws.
- **m10. Locked-code docstrings are stale.** They say "32D SLAM", "96×96" and "76D SM"; the actual values are 52D, 88×88 and 116D.
- **m11. The addendum's post-hoc tests need labels.** The p-values in D3–D5 are unadjusted and must be marked exploratory. Observed power is just a re-expression of p.
- **m12. The D2 correlation is circular.** `portals_learned_count` increments on every regime transition, i.e. every successful switch, so it is a proxy for success.
- **m13. Metric choices.**
  - Efficiency (reward/energy, 0 on failure) is a heavy-tailed 1/steps transform; it drives GL1's SD of 1.95.
  - `slam_mean_err` is an unweighted mean of per-life means.
- **m14. Residual security issues, all local** (I found no remote bypass in the server code):
  - Any loopback-port Origin is accepted.
  - No CSP or `frame-ancestors`, so the kill / relocate controls can be clickjacked.
  - No auth token on a shared loopback interface.
  - Interventions and the 8 MiB replay parse run synchronously on the event loop with no rate limit, so a local client can DoS it.
  - Replay frames are only checked for finite numbers, with no schema check. XSS exposure depends on `web/*.js`, which I was not given.
  - A deeply nested replay can raise `RecursionError` in the WS init path.
  - A replay file under 8 MiB can still exceed 8 MiB as an HTTP body once JSON-escaped.
  - The WS "1008" is really an HTTP 403 handshake rejection.
  - The 1003 test loop can flake when broadcasts arrive first.
  - The test covers only 3 of the 7 forbidden ports.
- **m15. The raw Opus CLI receipt is outside the repo**, in a `.gemini/antigravity` scratch path. Archive it with a hash.

---

## 5. Read-Only Quantitative Diagnostics Required

Run these as new scripts outside the locked set, label them exploratory, and touch no locked file.

- **D1.** Recompute SD, d, bootstrap (seed 20261130, B = 20,000) and LOO from `results_d428.json`. Diff against `reviews/opus46_r1_diagnostics.json` and report whether D7's numbers appear there at all.
- **D2.** Separate the GL3 effects.
  - From existing results: compare life-1 `disc_goal` for Intact vs DeadReckon (exact McNemar). Both start with a correct pose, so this is the clean intra-life SLAM effect.
  - Re-run with instrumentation and record SLAM error at tick 1 of each eval life.
  - Add two exploratory arms: DeadReckon with pose reset at respawn, and Wiped with dead reckoning.
- **D3.** Split GL6's composite by phase, and record the Ablated arm's SLAM error at tick 1 of phase 2.
- **D4.** For each arm: the fraction of ticks with n_carved ≥ 2, the minimum margin over those ticks only, and the true α = 1.00 violation count (V₁ + V₂).
- **D5.** Recount Lyapunov sweeps without GL3's triple counting.
- **D6.** For GL4, from existing results: unique cells per unit path length, act ticks per cell, and the tick of goal capture. Run TOST on (u11 − u1m) and (u01 − u0m).
- **D7.** GL4 exploratory cells:
  - a constant-α wall-follow control (α fixed at the per-seed mean |α_hall|, ring removed);
  - SM × curiosity cells with `curiosity_source_gain = 0.42`.
- **D8.** Apply d426's `_measure_doorway_pinching` (two-bond criterion, exposure gate, birth frame) to the learned end-of-run GL3 atlases, both at d428 scale and at d426 scale (half-extent 0.85).
- **D9.** Run d428 through the d426 harness: same 4 scenarios, seeds 9101–9105, 2 lives, same step caps, same landmark stride.
- **D10.** Compute shortest paths in the evaluator for GL1 (shortcut vs habit path) and GL5 (before vs after rewiring), and recompute efficiency normalised by path length.
- **D11.** An S7 capacity-matched control: isolated banks with b_tot/4 each.
- **D12.** Dump each arm's effective config (`dataclasses.asdict` at construction) and diff it against `per_rung_overrides`.
- **D13.** Measure dev → fresh effect-size shrinkage per rung from `results_dev.json`.
- **D14.** Provenance: git log of the lock commit vs the results commit, file mtimes, and a search for stray fresh-seed outputs.
- **D15.** Security:
  - grep `web/*.js` for `innerHTML`, `outerHTML`, `insertAdjacentHTML` and `document.write`;
  - load a replay containing an `<img onerror>` payload in the narrator and label fields in headless Chrome;
  - check response headers;
  - confirm whether `Origin: http://127.0.0.1:9999` is accepted;
  - measure `/api/health` latency while flooding WS with `step n=16`.

---

## 6. Gaps in the Prior `opus-4-6` Audit & Prose Corrections

### What the Opus review missed

- B1, which concerns its own diagnostics table.
- B2. Opus framed C1 as an intra-life effect; the code points to a stale-pose artifact.
- M1, the ledger that holds by construction.
- M2, the BH padding.
- M3: the degenerate SM-OFF control, the wall-follower, and the untested parity claim.
- M4, the FrozenMap necessity check.
- M5a, S7's 4× capacity difference.
- M6. It accepted the doorway invariant and D6 as "even cleaner".
- M7, the non-comparable d426 baselines.
- M8. It accepted the hard-coded render script.
- M9, both counting bugs.
- M10, including the apparent absence of the server code from its bundle.
- m1 and m12.

### Corrections required in `REPORT_ADDENDUM.md`

1. **Header, "100% of deterministic invariants PASS".** Change to: "…pass as coded; several hold by construction (single-floor ledger, Hermiticity, trigger reward, R3 round-trip), and two reported counts are inflated by aggregation."
2. **§1, "strictly empty before any fresh seed ran".** Change to: "the four candidate output filenames were absent at lock time." Also add that the locked generator would have mis-keyed the d426 table, and that the post-lock renderer hard-codes verdict text and numbers.
3. **§2.** State that the Opus bundle excluded the observatory, server and test files.
4. **C1 "Candid Conclusion".** Replace with: "GL3 shows that landmark coupling improves post-discovery completion under this harness. The mechanism is not established: DeadReckon begins each respawned life with its previous terminal pose estimate and also loses the W_seq waypoint decoder; Wiped (pose correct by construction, no memory) reaches 52.5%. No intra-life drift claim pending D2."
5. **D6.** Delete "(even cleaner…)". Label it a synthetic sweep, and say that neither audit measures the learned atlases.
6. **M4 / D2.** Replace "portal formation correlates strongly…" with "portals_learned_count counts switch-triggered regime transitions and is a success proxy; no causal inference."
7. **M5 / D4.** Add "A×B p = 0.18; 'positive synergy' withdrawn; D4 p-values are unadjusted and exploratory."
8. **M6 / D5.** Change "pure cross-bank EP shared-pool capital" to "shared pool vs per-bank caps with 4× total capacity; not single-factor; path-dependent split; p = 0.0289 unadjusted."
9. **D7 table.** Replace the SD, d, bootstrap and LOO columns with these values:

   | Rung | SD | d | Bootstrap 95% (seed 20261130) | LOO range |
   |---|---:|---:|---:|---:|
   | GL1 | 1.9514 | 0.1798 | [−0.5138, +1.1477] | [+0.1599, +0.6091] |
   | GL2 | 0.8500 | 0.1834 | [−0.2017, +0.5207] | [+0.0691, +0.2150] |
   | GL3 | 0.9669 | 1.0708 | [+0.6101, +1.4421] | [+0.9789, +1.1372] |
   | GL4 | 7.3929 | 1.2343 | [+5.9250, +12.2250] | [+8.4737, +9.9737] |
   | GL5 | 1.0041 | 1.6989 | [+1.3092, +2.1597] | [+1.5718, +1.7782] |
   | GL6 | 0.9210 | 0.7950 | [+0.3351, +1.1197] | [+0.6494, +0.8297] |

10. **D8.** Add "GL1, GL3, GL4 and GL5 never carve a second floor, so their margins are ≥ C₀ ≥ 0 by construction."
11. **"256 violations across 19/20 seeds"** (in both documents). Change to "violations on 19/20 seeds; the 256 total double-counts pre-R3 ticks."
12. **§4, "verified" interfaces.** Disclose the stale wall references and missing state in world snapshots, and that the organism snapshot is not a full-state restore.
13. **§5, "WS 1008".** Change to "HTTP 403 at handshake". Change "7/7 PASS" to "self-tested; server code not independently reviewed; frontend XSS, CSP and clickjacking untested". Disclose that observatory presets use different noise and κ than GL1–GL6.

### Corrections required in `REPORT.md`

1. Mark the §1 remediation bullets as non-comparable, giving the M6 and M7 reasons.
2. Delete "positive synergy" from §3.
3. S5: "CONFIRMED (q = 0.037); not robust to excluding S2/S8 (q = 0.056)."
4. §5 footnotes:
   - the Lyapunov denominator is inflated;
   - the EP residual display is rounding of a sub-tolerance value;
   - the trigger-reward row cannot fail as coded;
   - "0 engine task semantics" refers to a lexical check only.

---

Nothing was modified. Plan mode is on, but this session exposed no file-write or ExitPlanMode tool, so this audit is the whole deliverable.