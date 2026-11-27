# Round-2 sign-off: `d408_journal_controls`

**Scope.** I invoked no tools. I checked everything by hand against what you pasted: the R1→R2 diff, the regenerated `REPORT.md`, `generate_report.py` and `provenance_check.log`. `results_jcontrols.json` and `audit_extract.json` were not pasted. Per-seed claims are therefore checked only through internal consistency (exact identities, sums, BH/BY ratios, table-to-prose agreement) and against the code that produced them. Statistics I computed myself are marked **(AR)**.

## Verdict: **PASS-WITH-MINOR-POLISH**. No Round 3.

The report can be promoted to Foundation once fixes F1–F6 (§4) are applied and the generator is re-run with `provenance_check.log` still ending `EXIT=0`. None of the fixes can change a J1–J4 number.

---

## 1. Blocking repairs B1–B7

| Item | Status | Evidence / remaining issue |
|---|---|---|
| **B1** §2B rewrite | **Closed**, one wording issue left (F3) | "does NOT collapse" and "cleanly refute" are gone. §2C now has a full 12-row arm × group × mode table with Δ vs sweep-0 and paired `inv − ord4`. §2D is titled "No Pre-Registered Decision Rule". Remaining: the order-4 "pushing above Haar" phrase (see §2C below). That phrasing came from my R1. |
| **B2** H_type restated | **Closed** | Qualification 2 and the H_pow row state that FS sign ⇔ 19/11 involutions ⇔ 12/20 √z ⇔ 4,864/2,816 intercalates, one invariant of an isoclinic pair. |
| **B3** nested-class framing | **Closed** | Executive takeaway and §2B: simple effects, exact decomposition. The SO4 leg is assigned to H_emb in Qualification 1 and in the rival table. |
| **B4** retract monotonic ordering | **Closed** | §2D bullet 3. The FF chain numbers are deleted. |
| **B5** J3 | **Closed**, BY nuance left (F4) | Relabelled; single-instance and inherited-hyperparameter caveats added; below/above 1/24 stated; 1/24 identified as not the Latin null; §3A added. |
| **B6** J4 | **Closed** | Interaction distinguished from crossover; FF described as architecture-plus-rule; EP − FF stated as not equivalent; `oct24_ff/SU2_ch4` grid edge disclosed. |
| **B7** generator strings | **Mostly closed**; two claim-accuracy problems left (F1, F2) | Nine `_require` guards now cover the claims most able to flip. I checked each guard's predicate against its prose, and they match. † marking is complete and the ‡ false positive is guarded. However, the new header claims that "every interpretive summary statement is guarded" and that "thresholds [are] read from locked records". Neither is true (see §3). |

**J1–J4 regressions: none.** Every numeric cell is unchanged in the diff, apart from labels, markers and new rows/columns. That covers §1 (mean, SD, t95, boot95, median/IQR, signs, exact p, Holm), §1B, the M7 table, §4, §5, §6 and §7. The lock and results digests are pinned to their R1 values, and all 5 locked code/dev digests are byte-identical.

## 2. New post-hoc tables

**§2B simple effects and decomposition: verified.**
- EP simple effects: +0.2240 (14/1, 20/32768) and −0.1587 (3/12, 592/32768). Both match my R1 recomputation, and their difference reproduces J1 (0.3827 vs 0.3826, a rounding difference).
- The identities close exactly:
  - EP: 0.1911 + 0.1915 = 0.3826.
  - FF: 0.1175 + 0.1259 = 0.2434, which equals `J4s_FF_SU2_vs_U2`.
  - `ho = coset − zpr` is `_require`d per seed to 1e-12.
- The z-partner means rebuild the sign component: −[(0.002 − 0.184) − (0.105 − 0.095)] = 0.192.
- The 1286/16384 denominator is correct for the one zero difference (10/4/1).
- The FF E₊ leg has p = 0.061, so FF shows an interaction rather than a crossover. The report claims the crossover for EP only. ✓
- **(AR, optional sharpening.)** Leg by leg, the two halves are not symmetric:
  - E₋: +0.224 ≈ coset +0.042 + sign +0.182.
  - E₊: −0.159 ≈ coset −0.149 + sign −0.010.
  - So SU2 wins E₋ almost entirely on the central sign and loses E₊ almost entirely on the (Z₂)⁴ quotient, even though that quotient is the same abstract group in both. SU2's coset accuracy moves 0.59 → 0.84 across the extension; U2's moves only 0.74 → 0.79.
  - Split differences between E₊ and E₋ could contribute.
  - One sentence on this would make "roughly half" more informative.

**§2C involution vs order-4 audit: arithmetic verified; reading needs correction.**
- **Haar value.** I re-derived it: (8/π)·8(2/15 − 2^{−3/2}/3 + 2^{−5/2}/5) = 1.03566 ✓.
  - The Monte Carlo value 1.0386 is within about 1.4 SE (per-element SD ≈ 0.28).
  - Sweep-0 means sit on the MC Haar value for all three arms. That also confirms the distance normalization matches the engine's.
- **SU2 rows.** `inv − ord4` = −0.095 (13/2, p = 0.0215) and −0.221 (14/1, p = 0.0015), matching my R1. The Δ columns agree with the printed means to within rounding.
- **What the table actually shows (AR, from the printed rows):**
  - Involution distances fall below sweep-0 in **all 12** cells (nominal p ≤ 0.035). Involution contraction is generic, not specific to SU2.
  - Order-4 distances fall in 10 of 12 cells. The only exceptions are **SU2/E₋ in both modes** (+0.048, p = 0.30; +0.044, p = 0.14).
  - That non-contraction, together with the `inv − ord4` gap it creates, is the SU2-specific signature.
- **Correction to my R1.** My §4.2 said order-4 elements are "pushed toward the pure-quaternion sphere in E₋". The sweep-0 baseline I asked for shows that level is indistinguishable from initialization. The report inherited my wording, and F3 corrects it in both places.
- **Multiplicity.** §2C contains 36 uncorrected tests. Under Holm over those 36, only the E₋ `inv − ord4` gaps survive (EP ≈ 0.027, FF ≈ 0.013; AR). The E₊ gaps (0.0215 and 0.048) do not.
- The `inv − ord4` contrast is tested against 0, not as a difference-in-differences against sweep-0. Since the sweep-0 gaps are all ≤ 0.023, this does not change any conclusion.

**§2D rival matrix: verified.** The H_emb, H_cap, H_loc, H_pow and hyperparameter rows are mathematically correct and match R1 §4.3. The figures 17.2 cells/seed and the +0.14 / +0.07 bounds are computed from data. The U2 vs SO4 entry is correctly left unresolved. The only problem is bullet 1's order-4 phrasing (F3).

**§3A Latin baselines: verified.** Five tasks, 15/15 unique masks, and the Q24 values match R1. **(Observation, optional.)** SU2 on S₄ (EP 0.358, FF 0.384) sits barely above the weak naked-singles reference (0.336). The dominant S₄ leg of J2/J4 is therefore SU2 performing near a Latin-propagation floor. That deserves a clause in the J2 discussion.

**§4 `q_BY`: verified.**
- With m = 29, c₂₉ = H₂₉ = 3.961655.
- I checked every row: `q_BY = min(1, c₂₉ · q_BH)` to the displayed precision (e.g. 0.0788923 × 3.961655 = 0.312544).
- I also re-checked the BH column rank by rank. The step-up code is correct.
- **The text never states the sensitivity outcome.** Exactly two BH rejections fail under BY:
  - `J4s_FF_SU2_vs_U2_Eminus_vs_Eplus`, the FF replication of J1 (q_BY = 0.065).
  - `J3s_EP_SO4_Q24_minus_chance24` (q_BY = 0.151).
  - All other BH rejections survive. → F4.

**§5 † and ‡ marking: verified complete and correct.**

Faithful lifts marked † (impossible):
- SU2 and U2 on E±: there is no 2-dimensional irrep.
- SO4 on E₋: ρ₄ is quaternionic, so its realification is 8-dimensional.
- SO3pad1 on 2T: every nontrivial normal subgroup of 2T contains Z, and the trace bound applies.
- SU2 on S₄: SU(2) has a single involution, so neither S₃ nor S₄ embeds.

Non-abelian quotients marked † (impossible):
- All arms on E±: every nontrivial normal subgroup of an extraspecial group contains Z.
- SU2 on 2T: A₄ has three involutions.
- SU2 on S₄.

No possible cell is wrongly marked: E₊ ↪ SO(4), 2T ↪ SU(2) ⊂ SO(4), and A₄, S₃, S₄ ⊂ SO(3) ⊂ SO(4) all remain unmarked. The ‡ false positive (seed 415, ch 3, z_trace +0.976) is unique and guarded.

## 3. New issues introduced in Round 2

1. **Unsupported "confirmed via replay"** (Qualification 5 and §7).
   - The report says the stationary-point account was "confirmed via post-hoc read-only replay of seed 401". No numbers, artifact or digest are provided, and the string is hardcoded in the generator.
   - It also contradicts your note of "zero re-runs".
   - Separately, "(full fresh-seed bitwise replay is separate)" reads as if such a replay exists.
   - Given this project's integrity record, this is the most important fix, even though it concerns a non-primary caveat.
2. **B7 header overclaim.**
   - Qualification 3 hardcodes `+0.7367`, `15/0/0`, `+0.1478`, `11/4/0` and `±0.16 to ±0.22`. The last range also omits the ±0.034 SO4-mean contrast.
   - §5 hardcodes the 0.25 / 0.50 thresholds, and the §4 note hardcodes `n = 15`.
   - The H_loc bullet and the rival table are static, unguarded prose.
   - All of these values are currently correct; the claim describing them is not.
3. **Pre-registered contrasts relabelled without a flag.**
   - J1's pre-registered label was "Prospective Dyson commutant (H vs C) at matched non-embeddability". It now reads "Nested-class inductive-bias & FS/power-map crossover".
   - The new label is accurate and more conservative, but a reader cannot recover the pre-registered framing.
   - It also hides a point in the study's favour: J1's direction was predicted prospectively.
4. **Sweep-0 "exact" reconstruction is unverified.**
   - No `_require` compares the reconstructed initialization against anything stored.
   - **(AR)** 4 of 12 cells show identical `inv`/`ord4` sweep-0 means to three decimals: EP SO4/E₊ 1.274/1.274; FF U2/E₊ 1.182/1.182; FF SU2/E₋ 1.030/1.030; FF U2/E₋ 1.184/1.184.
   - Independent Haar draws would produce about 0.5 such matches, so 4 has P ≈ 2×10⁻³, before allowing for the fact that I went looking for patterns.
   - This is probably chance, but it is cheap to rule out.

## 4. Exact fixes (each 1–2 lines)

- **F1 (Qualification 5, §7).**
  - Replace both "confirmed via … replay of seed `401`" phrases with: *"this account is consistent with the serialized values (`W` exact, `train_acc = ho_acc = 1.000`, `opt_res_best_ch = 0.0000`) but not directly demonstrated, since tangent-gradient norms were not logged."*
  - Replace "(full fresh-seed bitwise replay is separate)" with *"(training itself was not bitwise-replayed)"*.
  - If the replay did happen, instead ship its script and output (‖g_an‖ and ‖g_FD‖ per block) with a §8 digest, and amend the cover note to "zero confirmatory re-runs; one diagnostic replay".
- **F2 (header, Qualification 3).**
  - New header clause: *"key interpretive claims are guarded by data-conditional `_require(...)` predicates in `build_report`; the rival table, algebraic constants, calibration history and attestations are human-authored discussion."*
  - Wire the four J4 literals to `R["primary_tests"]["J4_Feedforward_SU2_vs_SO3pad1_2T_vs_S4_FF"]` and `sec["J4s_FF_2T_SU2_vs_SO3pad1_ho"]`.
  - Write "the three crossover EP − FF contrasts" instead of the "±0.16 to ±0.22" range.
- **F3 (§2D bullet 1).**
  - Replace the "pushing order-4 elements above Haar…" clause with: *"while leaving order-4 elements uncontracted in `E_-` (`Δ_sw0 = +0.048`, `p = 0.30`; FF `+0.044`, `p = 0.14`), the only arm × group cell in either mode where order-4 distances do not fall, and contracting them in `E_+`. Involution contraction occurs in all 12 cells; §2C p-values are nominal over 36 tests, and only the `E_-` `inv − ord4` gaps survive Holm-36."*
  - Change "matches" to "is consistent with".
  - Swap the guard `ord4_mean > haar` for `ord4_minus_sw0.mean_diff > 0` on SU2/E₋ in both modes.
- **F4 (§4 note, §3).**
  - Append to the §4 note: *"Under `q_BY`, exactly two BH rejections do not survive: `J4s_FF_SU2_vs_U2_Eminus_vs_Eplus` (the FF replication of J1, `q_BY = 0.065`) and `J3s_EP_SO4_Q24_minus_chance24` (`q_BY = 0.151`)."*
  - In §3, change "lies significantly *below*" to "lies *below* (BH only)".
- **F5 (footnote under the §1 table).** *"Contrast descriptions revised in Round 2 for accuracy; locked keys, contrasts, data and tests unchanged. Pre-registered J1 label: 'Prospective Dyson commutant (`H` vs `C`) at matched non-embeddability'. J1's direction was predicted prospectively; its mechanistic reading (§2B–§2D) is post hoc."*
- **F6 (§2C).**
  - Change "reconstruct the exact initializations" to *"reconstructed from the `run_jcontrols.py` seed formula (not checked against a stored init fingerprint)"*, or add a `_require` against any stored initialization quantity.
  - Print one seed's per-element sweep-0 distances for FF SU2/E₋. If they are not i.i.d.-looking, drop the FF sweep-0 columns. No prose claim depends on them, so the verdict stands either way.

**Deferred** (not required; carry into the paper or the next release): ship the split masks and Q24 table as data (P5); log gradcheck norms, use a mixed tolerance and add a non-stationary checkpoint (E3); anchor the lock externally (P3); bitwise replay of training (P4); a diffed cleanup release of the locked files (T2); experiments X1–X5.

## Bottom line

The Round-2 report now says what the data show:
- A subgroup beats its own supergroup on the FS = −1 group, which makes this an inductive-bias result.
- Half of the interaction is perfectly generalized central-sign resolution.
- H_type and H_pow cannot be separated within E±.
- Nothing ranks U2 against SO4.

Every remaining defect concerns the accuracy of claims, not the results. Five of the six are one-sentence text edits, and F6 is a one-line check. After F1–F6, the report is cleared for Foundation.