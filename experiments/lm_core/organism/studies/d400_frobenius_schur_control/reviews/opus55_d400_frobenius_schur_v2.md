# Round-2 sign-off: `d400_frobenius_schur_control`

## Verdict: **PASS-WITH-REPAIRS** (no Round 3 needed)

All 15 §5A items and all 3 §5B items were addressed in substance. The preregistered result is unchanged, and every number I could reconcile matches across `REPORT.md`, `audit_round2_extract.json` and `generate_report.py`. I found no numeric discrepancies.

Some text and metadata problems remain:
- **`provenance_check.log` claims more than the code checks.**
- **One new overclaim in §4B.** It says the training crossover holds "across pairings", but it is not significant in one of the six.
- **A Part-1 scope gap.** Two of the C4 cap-hit episodes come from seeds outside the bit-for-bit replay set.
- **A handful of wording problems**, listed in §5.

None of these needs a rerun or another audit round. The author can fix them, regenerate the report, and self-certify through the provenance log.

**What I could check.** I had no file access in this session, so I recomputed no SHA-256 hashes. I did not see `raw_runs`, `ep_fs_engine.py`, `part1_d395_audit.py`, `part1_d395_audit.json` or `dev_sweep_fs.json`. I checked everything below by cross-reading the documents and recomputing by hand.

## 1. Status of the Round-1 repairs

| # | Item | Status | Evidence, or what remains |
|---|---|---|---|
| A1 | Retitle the verdict | Resolved | The generator chooses the title from the Holm results (met, partial, or not met). |
| A2 | Relabel FS4; add a post-hoc D8 control | Resolved | I recomputed the rank-4 crossover from `seed_diffs`: mean +0.0583, signs 10/3/2 (the 1.4e-17 value correctly rounds to a tie), W⁻ = 22.5, n = 13 nonzero. Wording nit in R6. |
| A3 | Remove static narrative and the "zero hardcoded" claim | Mostly resolved | The claim is gone and is now on the banned-phrase list, and most of the narrative is computed from data. Some data-dependent literals remain (R4). |
| A4 | Reframe C1 as an identity | Resolved | I checked the derivation against `_nb_relax_r4_clamped_o0`. It also holds for U1: with \|U\| = \|R\| = 1, conj(R)·βRU = βU. Wording nit in R7. |
| A5 | Relabel C4 | Resolved | I reproduced the error-drop ratios (18.4×, 26.8×, 33.1×) and the β² + β⁴ split (0.0117 / 0.0315). Nits in R3 and R7. |
| A6 | Correct the capacity paragraph | Resolved | — |
| A7 | Training-accuracy and generalization-gap crossovers | Resolved, but adds an overclaim | R2 |
| A8 | Homomorphism null and per-channel statistics | Resolved | The cited ranges (0.370–0.983 and 0.764–0.966) recompute correctly from the extract. Wording nits in R7. |
| A9 | Cap hits and evaluation residuals by arm × group × stratum | Resolved | Per-arm totals (free + nudge) out of 116,250 sweeps each: SU2_ch4 182, SO4_ch2 167, SU2_ch8 295, SO4_ch4 250, U1 0. 2/750 episodes have an unconverged evaluation residual. Nits in R5. |
| A10 | Dev disclosures | Resolved | The neg_scale arithmetic checks out: 11 × 0.22 = 2.42 and 15 × 0.16 = 2.40, against 7 × 0.35 = 2.45. The extract's "5/5 Order-16 arms at a grid edge" is correct; my Round-1 "four of five" contradicted my own list of five. |
| A11 | Hall–Paige citation; MILP claim | Resolved | The MILP claim was dropped. I re-derived the odd-plex obstruction independently (see below). |
| A12 | Latin-square and intercalate asymmetry | Resolved | The generator counts intercalates by brute force and asserts the formula I·(N/2)². |
| A13 | State that the claim rests on n = 2 pairs | Resolved | — |
| A14 | State the gradient-check threshold | Resolved, but the threshold is post hoc | R5 |
| A15 | Replace "No AI, No Neural Networks" | Resolved | Wording nit in R7. |
| B1 | Provide the replay library or a diff | Resolved | See §4. |
| B2 | Include full `results_fs.json` with `raw_runs` | Resolved | Listed in the bundle; I have not seen it. |
| B3 | Anchor the lock or label it self-attested | Resolved | Now labelled self-attested. |

**Odd-plex obstruction, re-derived.** Dic₃'s abelianization G/G′ is Z₄. Summing the image of every group element gives 3·(0+1+2+3) ≡ 2 (mod 4). In a k-plex, every element appears k times as a row, as a column and as a symbol. Since symbol = row·col, the plex sums satisfy k(2 + 2 − 2) = 2k ≡ 0 (mod 4), which forces k to be even. D₆, Q₁₆ and D₈ have abelianization Z₂², whose element sum is 0, so they have no obstruction. That is consistent with using k = 7 at order 16. The claim stands whatever the exact citation turns out to be.

## 2. Hashes and provenance

- **Locked digests.** The five locked digests (`fs_group_tasks.py`, `ep_fs_engine.py`, `dev_sweep_fs.py`, `run_fs_falsifier.py`, `dev_sweep_fs.json`) are identical, character for character, in `PREREG_LOCK.json` and REPORT §9. The `audit_round2_extract.json` digest matches the log. I could not recompute any of them.
- **No-rerun evidence.** The packet has no Round-1 anchor for the `results_fs.json` or `part1_d395_audit.json` hashes. But every Part-2 number I recomputed in Round 1 reappears unchanged: FS1/FS2 means, 274/32768, the BH table, 645/646, 876/876, 101/221, 164/214. The new post-hoc rows also reconcile exactly with the locked primaries:
  - held-out crossover = training crossover − gap crossover, to 4 d.p., in all six pairings (for example 0.3722 + 0.5250 = 0.8972 = FS1);
  - the FS4 Q16 arm difference (0.1417) equals the FS4 mean.

  This is consistent with no rerun, though it is not cryptographic proof.
- **The log claims checks the code does not run (R1).**
  - `[round2_extract_reconcile]` says per-channel and cap/eval rows were "verified on disk". `reconcile_disk_report` checks only the FS4 post-hoc mean ± SD strings and whether the training/gap row keys are present. It does not check the training/gap values, the per-channel rows or the cap/eval rows.
  - `[timestamp_order]` prints locked ≤ started ≤ finished, but the code asserts only locked ≤ started. The values do satisfy the full chain.
- **`d395_replay_lib.py` modification time.** It reads 2026-11-25 20:48 local, which falls during the fresh run if local time is Pacific. That is fine: the library is unlocked and used only in Part 1.

## 3. The new numbers: no numeric discrepancies

- **FS4 post-hoc table.** All three rows match the extract: arm differences come from `fs4_by_arm`, and the crossovers, sign counts and p-values agree.
- **§4B.** All six rows match. The algebraic identity above shows the generalization-gap crossover is not independent information.
- **§6.** I spot-checked the per-channel rows against the extract and recomputed the summary ranges.
- **§8B.** All 50 rows; per-arm totals as above.
- **C4.** Ratios and fit reproduced by hand. Cap-hit findings (i)–(iii) match the table, for example 4.2–6.2% error and cosine 0.9982–0.9997 for Q8 s333 in the ideal regime.
- **§1.** Matches `group_algebra_verified`.

## 4. `d395_replay_lib.diff`: instrumentation only in effect, but mislabelled

**The training path is numerically unchanged:**
- **Kernels.** `_nb_relax_r4_unified` and `_nb_relax_u1_fast` are only condensed. The `mtb`/`ma` sums keep their left-to-right order.
- **Random-number order.**
  - In `__init__` the SO4 `elif` became `else`, which does not change the order of random draws.
  - `sample_actions` still makes one `rng.random` draw per batch.
- **Gradients.** `compute_ep_gradients` has the same math.
- **`learn_step`.** It now copies parameters before the update (no random draws) and returns a (reward, snapshot) pair.

**Removed:** d395 helpers that the replay doesn't need (`param_counts`, the homomorphism and antipodality diagnostics, the old gradcheck, the spectral-norm and determinant helpers).

**Added:**
- **The six named symbols.** All are present. `compute_c1_diagnostics` matches the kernels:
  - The U1 readout uses `W.T`, as the kernel does.
  - Taking argmax of the dot product equals argmin of distance, because the codewords have equal norm.
- **About 200 lines of task, split, codebook and oracle code, inlined from a different d395 file.** The diff does not compare these against their source. The 240/240 exact replay validates them in practice: any change to splits or random-number usage would break the match on held-out accuracy and cap counts.

**What is mislabelled:** the report attributes "586 added lines" to new diagnostic routines. Most of those lines are reformatting or inlined code, and 725 lines were removed (R8).

`part1_d395_audit.py` is still not in the packet. It holds the C2 aggregation, the cap-hit batch selection and the C4 driver; it is hashed but I have not reviewed it.

## 5. Remaining repairs (text and metadata only)

**Required before promotion:**

1. **R1: Make the provenance log honest.** Either add assertions for the per-channel rows, the cap/eval rows, the training/gap values and finished ≥ started, or reword those log lines to say what is actually checked.
2. **R2: Fix the §4B overclaim and qualification 2.**
   - The training crossover is not significant for O12 rank-8 (+0.070, CI [−0.043, 0.183], p = 0.21, signs 7/4/4; both arms train at ≥ 0.93). Say "5 of 6 pairings".
   - State the sign convention. A negative gap crossover means the held-out crossover exceeds the fitting crossover. Here 39–84% of each held-out crossover is not explained by the fitting difference. The gap crossover is therefore an algebraic consequence of the other two numbers, not a separate test.
3. **R3: Part-1 scope.**
   - The C4 cap-hit episodes s333 and s335 are outside the replayed seeds 326–330. Say whether their replays were checked against d395, and over which population "highest count" and "largest residual" were chosen.
   - Also mention that the production-regime gradient on Q8 s333 is 13–23% off (W cosine 0.977).
4. **R4: Remaining data-dependent literals.** Compute these or soften the opening "all tables computed programmatically" line:
   - "15/0/0" in qualification 4;
   - `min_SO4_det = 1.000000`;
   - "10 random tangent directions";
   - "8s";
   - "Each is 15/15" and the p-value, both taken from FS1 alone;
   - "Non-Latin random-table controls are at chance";
   - the C4 dt/cap column, which is inferred from tol rather than read from the record;
   - the batch-selection labels;
   - the §1 quotient, SU(2)-embedding and split-spec cells.
5. **R5: Gradient-check and cap-hit wording.**
   - The 0.05 threshold sits just above the observed 0.040, so it was set after seeing the data; say so. The pre-lock gate was min cosine ≥ 0.99, and it ran on dev seed 101 only.
   - The ideal-regime checks on trained models exist only for Dic3 and Q16. The worst row (SU2_ch4 on D6, relative error 0.040) has no ideal-regime counterpart; disclose this.
   - "0.14–0.25%" leaves out U1's 0, and it counts free and nudge hits per sweep, so a sweep that hits both caps counts twice. Call it "cap hits per 100 sweeps".
   - Converged evaluation residuals print as "1.00e-06" next to "0/15 ≥ 1e-6". Print 3 significant figures or "<1e-6".

**Recommended (wording):**

6. **R6: Balance the FS4 qualification.** The D8-controlled crossover is positive in all three pairings (+0.058, +0.106, +0.111). It is nominally significant for the width pairing (p = 0.027), but not after Holm over the three (0.081).
7. **R7: Interpretation wording.**
   - **C1.** The "= 0" equations are the fixed-point conditions; the dynamics follow the scalar forces F_α and F_β. α(t) and β(t) are the same for every cell, so b_{o=0} is β times the feedforward transport, cell by cell.
   - **C4.** "Showing … at a soft mode" should read "consistent with". The two-point β² + β⁴ fit has zero degrees of freedom, so it is a decomposition, not a test.
   - **§6, "near the random null".** 0.764 is not "near the random null"; say "far from homomorphic". D6 and D8 do have exact SU(2) homomorphisms whose image is central (trivial, or a sign map); the learned channels simply don't use them.
   - **§6, the "near-faithful spin channel" claim.** The best residual (`opt_min`) and the most negative center trace (`ztr_min`) may come from different channels. Either report a joint per-channel statistic or soften the claim.
   - **The isoclinic account.** It predicts Q16 < Dic3, and dicyclic below dihedral. It does not predict D8 < D6, which compares across orders.
   - **"Evolving via Equilibrium Propagation".** Write "trained by Equilibrium Propagation"; EP is the learning rule, not the relaxation dynamics.
   - **The "16 argmax regions" remark** sits next to D6, which has 12.
   - **C2.** Label the rank columns "(free)".
8. **R8: Describe the diff accurately.** "586 added / 725 removed lines, mostly reformatting and d395 task code inlined from another file; six new diagnostic symbols." Add `part1_d395_audit.py` to the review packet.
9. **R9: Show the locked verdict wording.** The lock's rule says "Frobenius-Schur hypothesis CONFIRMED AT BOTH ORDERS". The report says the rule is "preserved verbatim" but never shows it. Quote it once, attributed, and allow that quoted instance in the banned-phrase guard. Give the full Wanless 2002 reference with its theorem number; I couldn't check the number from here.

## Promotable claim

Approved as written once R1–R5 are applied, with the R2 exception added to qualification 2. The eight qualifications must travel with any citation, as the report already says.