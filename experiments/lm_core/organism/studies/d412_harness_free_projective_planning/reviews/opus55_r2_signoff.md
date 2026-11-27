# Stage 1A (`d412`): Round-2 sign-off audit

**Scope.** The constraints match Round 1. This session is in plan mode with no shell, and it has no file tools either, so I could not write the plan file; the audit is below. I recomputed everything by hand from the pasted material.

Five things are still unverified:
- every SHA-256;
- `reviews/generate_report_locked_to_r2.diff`, which D1 cites but which was not supplied (I had the locked→r1 diff and the full current generator);
- the driver that produced the halt log;
- the script behind `n3_tol_vs_beta_isolation.json`;
- `d412_engine.py` and `run_d412.py`, which were not re-supplied (their locked hashes are unchanged since Round 1).

---

## Verdict: **PASS-WITH-REPAIRS**

- **The inference stands.** All seven blocking repairs are in. No remaining issue touches the inference: the four Holm rejections, the 41 secondaries, the per-seed values, the gradcheck rows and the dev grid are unchanged from Round 1. Every number I re-derived matches.
- **The Round-1 escalation condition is not triggered.** The locked→r1 generator diff touches only five things:
  - the hash self-exemption for `generate_report.py`;
  - the gradcheck guard;
  - the provenance disclosure prose;
  - the §7 heading and note;
  - the §9 status label.

  It does not touch `classify_crossover`, `struct_map`, the statistics code or the executive prose.
- **Nine repairs remain (R2-1 to R2-9), all to text or code.** Four of them fix statements that are currently false: a wrong parameter percentage, an inverted S_4 sentence, a self-contradicting mechanism claim and a τ-selection claim. None needs any confirmatory run.
- **Sign-off becomes unconditional, with no Round 3, once three things show the repairs:** a diff of `REPORT.md`, a diff of `generate_report.py`, and a regenerated `provenance_check.log`.
- **This becomes a BLOCK if either of these turns up:**
  - The locked→current diff changes the meaning of `exact_tie_perm_p`, `sensitivity_suite`, or any `verify_provenance` check other than the self-hash and the gradcheck guard.
  - The halt-log driver patched anything beyond paths and the self-hash.

---

## Blocking repairs

| ID | Status | Evidence | Residual |
|---|---|---|---|
| **B1/F1** | Repaired, 3 residuals | Details below the table | (a) the r2 diff is cited but not supplied; (b) the halt-log driver is not archived; (c) the "ZERO hand-typed result numbers" claim is still false (R2-5) |
| **B2/F2** | Repaired | `dev_sweep_d412.py` confirms it: it only adapts, predicts, runs gradchecks and homomorphism diagnostics. It imports neither the multi-hop nor the planning code. It never touches `quasigroup_24`. The selection key matches the report. Prototype hashes are in §9 and the tuning cell is named. | τ and the 550 sweeps were fixed, not selected (R2-4). No prototype logs. Planning outcomes on all 5 tasks were seen on seed 101 before the lock. That is acceptable with the disclosure: fresh seeds are untouched, and the E_+ simple effect (+0.370, 14/1) does not depend on the tuned E_-/Sp2 cell. |
| **B3/F3** | Repaired | Matches the Round-1 derivation | "Every stationary point has a_c ∥ u_c" needs u_c ≠ 0. At u = 0 the origin is a saddle with a ring of nonzero equilibria. Label u\*, r∞, 0.09/hop and the 0.35 ± 1 eigenvalues as analytic derivations, not computed results. |
| **B4/F4** | Repaired | Structural-check tags in §4 | "By construction" holds up to relaxation tolerance |
| **B5/F5** | Repaired | Values match §2 | The ranges "0.058–0.196" and "1.376–1.414" come from hard-wired endpoint cells, not min/max. They are correct today but fragile. |
| **B6/F6** | Partly repaired | The Qual 3 and HF4 text is now data-driven and correct | Fixed interpretive sentences remain; one is wrong and one contradicts itself (R2-2, R2-3, R2-5) |
| **B7/F7** | Repaired, 1 residual | D3, the §3 note, the §4 tags and the executive text are all fixed | "Equaling the analytic best-of-4 bound" holds for 3 of 7 rows, and the quantity is an upper bound (R2-7) |

**B1 evidence.**
- D1–D3 are present.
- The halt traceback points to locked line 230. That is where the `@@ -227` hunk places `all(g["all_passed"])`.
- The header now states 33/37 and 5/9.
- The §7 literals are now computed from the gradcheck blocks. I re-derived each one:

  | §7 literal | Value |
  |---|---|
  | fd_norm range | 5.16e-5–1.87e-4 |
  | abs_err range | 1.05e-6–2.88e-6 |
  | cos range | 0.999616–0.999888 |
  | twin min_cos | 0.99999986 |
  | twin max_rel | 5.78e-4 |

**B1 residual (b), in detail.**
- The halt log cannot come from running the locked file unmodified. When imported from `reviews/`, its `OUT_ROOT` is `reviews/`, so the hash loop fails on files that are missing there.
- If `OUT_ROOT` is pointed at the study directory instead, the self-hash check on `generate_report.py` (now `a99df2bb…`) fails around line 160, before line 230 is reached.
- So the `<string>` driver changed module state. Archive it, or reproduce the halt cleanly (commands at the end).
- This is not blocking. The current generator runs every pre-guard check of the locked one and passes them all, so line 230 is where the locked file would stop.

---

## Non-blocking repairs

| ID | Status |
|---|---|
| **N1/F12** | ✓ §10A reproduces Round 1: E_- 5/0/10 (p = 2/32); 2T 3/12/0 (p = 0.057); S_4 8/7/0. Recommend one executive-summary sentence: shared-frame raw chaining is at parity with untied chaining plus the harness, not better than it, and 2T trends the other way. |
| **N2/F8** | Partial. Caveat (vi) and the count are in. I re-summed the 7 per-cell counts to 166,092 and confirmed 39 checks per query for all three query-set sizes (e.g. 505,440 = 39·864·15). Still missing: the Round-1 point that needing the backward wave is generic to any two-point boundary-value planner, so it is not specific evidence of "resonance". |
| **N3/F9** | ✓ Largely; see the §10E note below |
| **N4/F8** | ✓ |
| **N5/F12** | Partial. The enumeration oracle is asserted ("would reach ~1.000"), not computed (R2-8) |
| **N6/F12** | ✓ The bootstrap interval fits the 12/3 mixture: (12/15)¹⁵ = 0.035 > 0.025 puts the upper percentile at 1.000, and (12·1.000 + 3·0.707)/15 = 0.941. The planning split also reproduces: (12·0.750 + 3·0.488)/15 = 0.697. |
| **N7** | Identity equality holds by construction: `identify_right_identity_from_heldin` requires `cands == [0]`, and the generator checks `T[0,:]`. The S_4 sentence is inverted (R2-2). |
| **N8/F10** | ✓ The labels are computed by rule and agree with §6B |
| **N9** | ✓ |
| **N10** | Open: still untracked, no commit, no `--verify-seed` log |
| **N11** | ✓ Disclosed, but with my wrong "+25%" (R2-1) |
| **N12** | ✗ The added explanation is contradicted by the data (R2-3) |
| **N13** | ✓ |
| **N14/F11** | ✓ Except "raw 1–8 hop" in §10B, which should read L ∈ {3,4,6,8} |

**The §10E isolation diagnostic is convincing.** Two checks from the supplied numbers:

- **Effect of tightening tol from 5e-7 to 1e-12 at β = 0.004:**

  | Cell | Error reduction |
  |---|---:|
  | E_-/Sp2 untied | 31× |
  | E_+/Sp2 tied | 2.2× |
  | 2T untied | 608× |
  | S_4 untied | 5,760× |

  So tolerance noise dominates in 3 of 4 cells. For E_+/Sp2_tied, tolerance and β contribute comparably. "Dominant cause" should be stated per cell.
- **Scaling with β.** Compare the isolated relative errors with the ideal-regime U_tan errors (β = 1e-3): 1.03e-3/6.38e-5, 9.30e-3/5.78e-4 and 2.50e-5/1.54e-6 all come to about 16 = (0.004/0.001)². S_4 gives 9.0. That supports a finite-β residual that is quadratic in β. It is consistent evidence, not proof, because the ideal regime also differs in dt and step cap.
  - A quadratic dependence is what symmetric (±β) nudging produces. The header says "two-phase", which suggests one-sided nudging with linear bias. State which estimator production uses.
  - One more point at β = 0.002 and tol = 1e-12 would pin the exponent.
- **The diagnostic's JSON records no provenance.** Add the script SHA, β, tol, dt, step cap, n_dirs, direction seed and how each state was obtained. Also add a reproduction of the tol = 5e-7 row, to show the reconstructed state is the original (see R2-6).

---

## Numeric-table integrity, Round 1 → Round 2

Checked line by line against `report_r1_to_r2.diff`.

**Unchanged:**
- §1 and §1B numbers (only description and structure text changed);
- §4 (tags only);
- the §5 rows, §6B, all 37 §7 rows, and §8;
- the §9 hashes for the 5 locked artifacts, `PREREG_LOCK.json` and `results_d412.json`.

**Intended changes:**
- **§2 and §3 interval method (t95 → bootstrap).** Point estimates are unchanged. The new half-widths are about 0.87–0.90 of the old ones, close to the 0.88 expected (1.96·√(14/15)/2.145).
- **New "chance (best-of-4 bound)" column.** It matches my Round-1 values (0.282 / 0.252 / 0.449 / 0.442 / 0.474).
- The generator hash, the two prototype rows, and the new §10.

Nothing changed inadvertently.

---

## `d412_tasks.py` (new in this round): no flaw that biases an arm

What I verified:
- **E± construction.**
  - The D4 and Q8 product rules are correct semidirect formulas.
  - The central product's identification (a₁, a₂) ~ (z a₁, z a₂) covers all 64 pairs.
  - The element-order counts 19/12 and 11/20 match 2^{2n} ± 2^n − 1.
  - The Frobenius–Schur indicator and invariant-bilinear-form checks are sound.
- **The † (impossible embedding) claims hold for the multi-channel arms too.** Every Sp(2) representation of E_+ and every SO(4) representation of E_- sends z to the identity, so the product representation cannot be faithful.
- **2T.** Index 12 = −1. Generators 16 and 17 are order-3 Hurwitz units.
- **S_4.** Index 3 = (0,2,3,1) is a 3-cycle; index 9 = (1,2,3,0) is a 4-cycle.
- **Q24.** The Jacobson–Matthews moves are correct. Normalization keeps the identity at 0. Non-associativity is enforced.
- **Splits.**
  - Each split has row, column and class balance.
  - At most one orientation of each non-commuting pair is held out.
  - The required counts are feasible: E± has 30 non-central elements × 16 = 480 ordered pairs, so 160 ≤ 240 unordered; also 136 ≤ 204 and 152 ≤ 228.
  - The split is identical for every arm on a given (group, seed), so the design is paired.
- **Unseen-hop classifier.** It checks the correct (prefix, g_k) pairs.
  - Observed `n_has_unseen_hop` is 313/382/457/481, against 305/378/452/481 expected from 1 − 0.625^{L−1}.
- **Words.** All symbols are non-identity. The seeds do not depend on arm. The derangement construction is sound.
- **Planning.**
  - Exact BFS distances; chance computed by exact DP.
  - Query counts match the distance histograms (2T: 24 × {4,6,9}).
  - Draws are with replacement: without replacement, K = 2 and d = 2 would enumerate all 4 words.

Hygiene items (none affects results):
- **MILP settings.** `mip_rel_gap = 0.80` with `time_limit = 15`. Hitting the limit gives `success = False` and halts, so completed splits do not depend on timing.
  - They do depend on the HiGHS version, and the generator never re-derives `mask_hex` or `words_sha256`. Recommend adding both to `verify_provenance`.
  - The "single-threaded" claim is unverified for HiGHS, which runs its own thread pool outside the `OMP_*` variables.
- **`g_tag`.** The sum of character codes would collide on anagrams; none of the five names collide.

---

## `dev_sweep_d412.py` (new in this round)

Confirmed:
- No multi-hop or planning evaluation, and Q24 is never touched.
- Selection uses the key `(mean_ho, mean_tr, −caps, −cfg_idx)` within the configs that pass the gradcheck.
- The gradcheck runs at sweep 50, on seed 101, for both groups.
- The system seed does not depend on arm, so tied and untied arms share random numbers.

Findings:
1. **τ is not tuned.** All five configs use τ = 2.0. The ratio lr_r/lr_u is about 2.7 for cfgs 1–4, so the grid is a one-dimensional ray, and cfg 3 → 4 is a 4× jump. SWEEPS = 550 is also fixed. The report's "selected (lr_u, lr_r, tau)" is false (R2-4).
2. **The gradcheck filter fails open.** `pool = [... gc_pass] or grid_results` falls back to all configs if none passes. It was not triggered here; it should be a `_require`.
3. **The dev JSON records no source hash.** Its link to the locked script rests on the attestation. A deterministic re-run of the dev sweep would close that gap.

---

## Errata to my Round-1 review

- **N11:** "+25–41% parameters" is wrong. V adds 448/1088 = **+41%** on es32 and 288/864 = **+33%** on oct24. The 25% figure is V's share of the untied total, a different denominator. The report inherited my error.
- **F9:** I gave the smallest ideal-twin cosine as 0.99999993. It is **0.99999986** (E_+/Sp2_tied). The report's programmatic value is right and mine was wrong.

---

## Required before sign-off (text or code only)

- **R2-1.** Replace "+25–41%" with "+33–41%", computed from `param_counts`.
- **R2-2.** The §5 S_4 note is inverted. Write: "only 6/15 seeds have a faithful lift (min-channel residual < 0.25; mean 0.278), yet raw multi-hop is 0.974." Replace "indicating … distributed" with the two untested alternatives: the threshold is too strict for S_4, or the structure is spread across channels. A joint all-channel residual would decide between them.
- **R2-3. §10C untied note.** Delete the "because … even powers" clause, or label it a conjecture and note the counter-evidence.
  - Twisted inputs number L − 2 (1, 2, 4, 6). The story therefore predicts L = 6 and L = 8 doing at least as well as L = 4.
  - The data fall instead: E_- 0.131 → 0.057 → 0.043; S_4 0.117 → 0.065 → 0.053.
  - The sentence also calls itself "unexplained".

  In the same note, make the Q24 sentence data-driven. All-held-in accuracy is 0.227 at L = 3, against 0.92 expected from the 0.96 per-hop fit. So the collapse happens at the second hop; it is not a "rapid drop with length".
- **R2-4.** Header, Qual 4 and §6: "(lr_u, lr_r) on a 5-point ray at fixed τ = 2.0 and 550 sweeps". State where τ and 550 came from.
- **R2-5.** Compute these literals, make them conditional, or narrow the docstring and header claims about programmatic numbers:
  - "0/0/15, p = 1";
  - "cfg 1 vs cfg 3";
  - "28,080,000", which appears twice;
  - "τ = 2.5";
  - "~1e-11";
  - "seed 529, the sole negative seed".

  These fixed interpretive phrases print regardless of the data and must be made conditional:
  - "All 3 … positive" in §1B;
  - "reliably positive" in Qual 3;
  - "confirming R1_bwdOFF is not a gradient flow", which would print even at zero violations;
  - "dominant cause" in §10E.
- **R2-6.** §10E needs the seed-521 states at sweep 550. Unless those are stored, they were re-derived by re-running seed 521, as I recommended. That makes "no other fresh run of seeds 521–535 … partial" literally false.
  - Scope the attestation to confirmatory runs and list the post-hoc re-derivations.
  - Add the provenance fields to the diagnostic's JSON (listed in the §10E note above).
- **R2-7.** mean_d[1 − (1 − c̄_d)⁴] is a Jensen **upper bound** for 4 independent draws scored by a perfect oracle.
  - R4_rand sits at the bound, within about 1 SE (≈ 0.006), for three cells: E_-/Sp2, 2T and S_4.
  - It falls below the bound in the other four: SO4/E_- 0.265 vs 0.282; Sp2/E_+ 0.202 vs 0.252; SO4/E_+ 0.244 vs 0.252; Q24 0.199 vs 0.474.
  - Replace "equaling" in the §3 note and in the executive summary accordingly.
- **R2-8.** §10B: label the "~1.000" enumeration figure as expected, not measured, or compute it. That is a read-only pass of 256 words × 192 queries × 15 seeds.
- **R2-9.** Supply `generate_report_locked_to_r2.diff` and either archive the halt-log driver or reproduce the halt cleanly.

## Recommended

- Write the §10E conclusion per cell, using the reduction table above.
- §7: of the two stationary-zero rows, one is in the finite-β 5/9 and the other in the ideal 9/9.
- Turn the fail-open checks into `_require`: `if locked_copy.exists()`, the prototype `if p.exists()`, and the dev fallback.
- Re-derive split masks, word SHAs and planning-query counts inside `verify_provenance`.
- Add the N2 caveat on "resonance".
- Close N10: commit all artifacts.
- Add the 10A parity sentence to the executive summary.

## Commands to close the gaps

- `diff -u reviews/generate_report_locked_b79824ac.py generate_report.py`. This is the missing locked→current diff.
- Clean halt reproduction:
  1. Copy the 5 locked artifacts, `PREREG_LOCK.json` and `results_d412.json` into an empty temporary directory.
  2. Add the locked copy there under the name `generate_report.py`.
  3. Run `python3 -I generate_report.py`.
  4. Expect only `RuntimeError: One or more EP gradchecks failed!` at line 230.
- `shasum -a 256` on the ten §9 artifacts and the `reviews/` files, compared against §9 and the provenance log.
- After the repairs: `python3 -I generate_report.py --verify-determinism`.