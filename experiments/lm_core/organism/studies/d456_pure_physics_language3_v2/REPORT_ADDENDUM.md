# Stage S16 (`d456_pure_physics_language3_v2`) — Post-Audit Addendum (R1 Dual-Family Audits)

**Audit Status:** **`HOLD` (`LANGUAGE-3` NOT credited; `living-mind v0.1.0` tag HELD pending superseding `d457` + spine fixes)**
**Locked Files Mutated:** `0 / 24` (`PREREG_LOCK.json` and all 7 transitive binary cache SHA-256 digests remain strictly frozen and bit-intact as a permanent engineering receipt.)

---

## 1. Verbatim Dual-Family R1 Audit Verdicts

| Family | Model / Effort | Verdict | Tally | Archived Verbatim Review |
|---|---|---|---|---|
| **External** | `Claude Opus 5.5 [1m] xhigh` (read-only live-probing) | **`REJECT`** | `4B / 5M / 11m` | [r1_opus_5_5_xhigh_verbatim.md](reviews/r1_opus_5_5_xhigh_verbatim.md) |
| **Internal** | Fresh Cold-Start `Neon xhigh` (read-only live-probing) | **`REVISE`** | `3B / 5M / 6m` | [r1_neon_xhigh_verbatim.md](reviews/r1_neon_xhigh_verbatim.md) |

---

## 2. What Both Referees Independently Confirmed as Rock-Solid Engineering

Both families independently verified and passed the following foundations without discrepancy:
- **Custody & Reproducibility:** `24/24` `PREREG_LOCK.json` SHA-256 matches, `7/7` cache SHA-256 matches, `0` mismatches on independent exact `2^20` DP Wilcoxon + Holm–Bonferroni / BH-FDR recalculation, `0/83` differing keys and bit-exact `python3 == python3 -O` reproduction (`caa5e296...8341`), and `PoisonMKN4 = True`.
- **Exact `$O(128) \times O(192)` Equivariance (`G5`–`G7`):** Radial `(tanh(‖d‖)/‖d‖)*d` Centered EP completely resolved `d455`'s coordinate-wise `tanh` failure (`max_stored_vec_err = 2.50e-16`, `max_hraw_err = 4.44e-16`, `60/60` natural-prompt Gate 18 parity, `0/52` wrong-frame parity, `TV-01` covering `W_ep` and `n_lit >= 2`), alongside exact `0.0` `LMBODY01` R3 reboot (`G3`–`G4`).
- **External Public Corpus & Parameter Honesty:** `0` project-internal documents, `0.00%` word-8-gram cross-split overlap, honest labeling of the compact `35,397,329`-parameter (`35,516,791` total `.npz` elements, `135.8 MB` fp32) factored PMI-SVD + continuous fiber manifold, decoupled vocal-tract loop suppression (`S4`: `rep4 0.6662 → 0.0000`), and Wave-26 Theorem 2 phase-clock ordering advantage over its own unordered ablation (`+0.1926`, `20/0/0`).

---

## 3. Union of R1 Blockers & Majors Holding `LANGUAGE-3` and `living-mind v0.1.0`

1. **`L3-2` (`C0` Necessity — Opus `B1` / Neon `B1`):** Stateless `Softmax_kNN` tied `C0` `20/20` on VC (`0.5698 == 0.5698`), a 1-line linear Cue-EMA + `Softmax_kNN` tied the entire `L3-2` composite (`0.7849 == 0.7849`), VC cues were synthetically Gram–Schmidt orthogonalized, and `RecallOnly_ArgmaxKNN` significantly beat `C0` on `L3-1` (`-0.0260` `signed_ord_f1`, `-0.0441` `lemma_F1`).
2. **`L3-5` (`C3` Sleep vs `OnlineDedup` — Opus `B2` / Neon `M3`):** Fixing `OnlineDedup` at `0.72` (above noisy-pair cosine `≈ 0.58`) prevented online merges (`OnlineDedup ≡ StayAwake` on `19/20` seeds); at a matched threshold (`0.36..0.50`), `OnlineDedup` tied `Sleep_C3` at every `N` because `L3-5` lacked hard moderate-cosine distinct distractors and lacked a read-time-pooling `StayAwake` arm.
3. **`L3-3` & `G9` (`$Z_2$` Polarity — Opus `B3` / Neon `B2`):** Fitting `640D` `pos_weight=800` logistic hyperplanes on the `33+4+3` test-matched tokens compiles an in-sample lexicon (a 33-random-token control achieved identical `33/33` + `2` FP), failed unseen/compositional negations (`0/8` Neon, `10/27` Opus), stripped negation words from `No_Z2`, and emitted `100%` `' not'`/`' no'` tokens on Mouth (including `3/50` hits while abstained).
4. **`L3-1` (`Propositional Grounding & Prose Quality` — Opus `B4`, `M4` / Neon `M2`):** `9/16` (`56.3%`) gallery outputs exhibited mid-word BPE subword shredding (`aribut/ary`, `theumin/ofous`, `wh/acked/ump`), `31.6%` had double verbs, `ext_nll` still beat human text (`6.204` vs `6.423`, `15/20`), an `$O(D)`-safe slot-dump scored `0.71–0.76` on the content-order metric vs `C0`'s `0.43`, and `RecallOnly_ArgmaxKNN` + `Hybrid` beat `C0`.
5. **`L3-4` & `S1` (`SO(12)_self` Calibration — Opus `M2` / Neon `B3`):** Per-query reset of `s_self` zeroed dims `2..11` (`0.000e+00`) and made `SO(12)_self` change `0/240` decisions (`Δ = +0.0000`), `100%` of `S1` came from prompt-prefix `entity_grounding` (withheld from `NoSelf` and `ValTuned_2D`), and `REPORT.md:16` / `run_d456.py:215` mislabeled `L3-4` as `"vs Best Val/1D-Oracle Ctrl"` when `Oracle_1D` was excluded from the primary control (`Full - Oracle_1D = +0.0083, p = 0.7656`).
6. **`G1_behavioral_all3_pass = FAIL` (`3/20` seeds `45617/45619/45626` — Opus `M1` / Neon `M1`):** Pre-lock retune (`5465b3d`) lowered `h_bar` (`0.24 → 0.19`), causing wrong-frame noise ignitions on `6/100` seeds, combined with a flawed `L_∞ > 0.50` threshold on `S^{127}` in `living_mind/behavioral_gates.py:258, 285` (and `REPORT.md` failed to discuss the preregistered gate failure).
7. **Additional Majors & Minors:** `S3` cross-epoch Procrustes lexical F1 collapse (`0.0617` vs `0.6371`, Opus `M3` / Neon `M5`), `L3-6` EP vs plain recall framing (`Opus M3`), write-only spine fields (`U_oja`, `psi_disc`, `h_thought_outer`, `a_vocal_prev`, Neon `M4`), `S5` "Non-Inferiority" & `S6` "- Argmax Type II" reporting errors (`Opus M5`), hand-rolled argmax loops & `np.sort` in `living_mind/` (`Opus m1`), same-source Brown/Gutenberg document overlap (`Opus m2`), and unlocked FoldCore dependency (`Opus m4`).

---

## 4. Next Action

`d456_pure_physics_language3_v2` remains cryptographically frozen as the S16 engineering receipt. All blockers, majors, and minors above will be resolved systematically in **`living-mind v0.0.3-dev`** and a fresh, cryptographically locked superseding study **`d457_pure_physics_language3_v3`** audited independently by both families (`0B/0M` required before crediting `LANGUAGE-3` or tagging `living-mind v0.1.0`).
