# Report Addendum — Stage S14-v2 (`d454_continuous_language_organism_v2`): Dual-Family Adversarial R1 Custody & Honest Rejection Record

> **Dual-Family R1 Verdicts (Verbatim Archived in `reviews/`):**
> - **External Referee Family 1 (`Claude Opus 5.5 [1m] xhigh`):** **`REJECT (4B / 5M / 7m)`** (`reviews/r1_opus_5_5_xhigh_verbatim.md`)
> - **Independent Referee Family 2 (Fresh Cold-Start Live-Probing `Neon xhigh`):** **`APPROVE_WITH_SCOPING (0B / 0M / 6m)`** (`reviews/r1_neon_xhigh_verbatim.md`)
>
> **Final Program Disposition (Dual-Family Unanimity Rule):**  
> **`REJECTED` for `LM-LANGUAGE-INTERFACE` promotion (`0` rung credit). Retained strictly as an immutable engineering receipt alongside frozen `d453_continuous_language_organism` (`PARTIAL 18/22`). ZERO locked files were modified.**

---

## 1. What Both Independent Referees Verified as Genuine Engineering Receipts

- **Custody, Locks & Reproducibility (`0` mismatches):** `d454/PREREG_LOCK.json` (`23/23` SHA-256) and frozen `d453/PREREG_LOCK.json` (`21/21` SHA-256) verified cleanly; exact Wilcoxon/Holm/BH arithmetic reproduced independently (`0` mismatches); `python3 == python3 -O` bit-exact parity confirmed live; `R3` zero-pickle mid-paragraph serialization roundtrip verified (`0.0` diff, `20/20` exact strings).
- **Exact `O(128)` Frame Covariance (Gate 18, Non-Vacuous):** Both referees verified live on fresh unseen seeds (`det Q = +1` and `det Q = -1`) that `PureGeometricFoldCoreDock` (`24`-row `R^128` pages with zero bit-packed integers) + `MetriplecticGaugeWireS14` + `FiberBundleOrganismVoice50K` achieve `<= 1.08e-15` vector/phase equivariance, `8/8` (`Opus`) and `3/3` (`Neon`) exact paragraph parity across random Haar frames, AND `0/8` (`Opus`) / rejected (`Neon`, `anchor_rel_err = 0.9310 > 0.35`) on negative wrong-frame controls.
- **Causal Dependence on Retrieved Content & Live `SO(128)` Phase Path:** Both referees independently verified live that disrupting `FoldCore` page content (`-0.279` F1), zeroing `Phi_seq` (`-0.244` F1), freezing `R_tok = I` (`-0.072` F1), or permuting rows while keeping `(V_j, Phi_j)` binding intact (`+0.1074`, `10/10` wins) causally governs spoken outputs, alongside genuine train-only `Weld 2` geometric alignment gain (`Δcos = +0.0155`, `20/0/0`).

---

## 2. Why Stage S14-v2 Is Honestly Rejected for `LM-LANGUAGE-INTERFACE` Promotion (Opus 5.5 `4B / 5M`)

We adopt Claude Opus 5.5's exact blockers and majors verbatim with zero defensiveness:

1. **`B1` (`CLG-5` Capacity Confound):** `Sleep_FoldCore (M_fast=16)` uses an unbounded cold archive vs `StayAwake (M_fast=16)`'s 16-slot ring buffer, while `StayAwake_EqualTotalCapacity (M_fast=48)` ties `1.0000` on `20/20` seeds. Sleep shows `0` gain at matched total capacity.
2. **`B2` (`CLG-2` Tautological Polarity + Hidden Seed List):** Polarity is injected (`polarity_override`) on copula-ending prompts (`"X is"`/`"X was"`), the voice injects `atlas.neg_seed_ids = [' not', ' never', ' no']` and adds `+11.5` on `U_out[" not"]`, and `No_Z2` deletes the only pathway (`1.000 ± 0` code toggle).
3. **`B3` (`CLG-3` Arm-Label Comparator & Cosine Threshold):** `Fair_AlwaysAssert` receives `-1.0` on every OOD query by label (capping its score at `0.0`), no `MaxCosine > θ` baseline was included in the primary family (a trivial `max_cos > 0.47` rule matches `C0`), and ID queries (`cos = 0.91–0.95`) were near-exact copies of stored keys.
4. **`B4` (Functional `argmax` & Lint-Only Purity Audit):** Because the vocal-tract `C0` ODE starts from near-equal amplitudes on static 1-shot energies with monotone growth, it equals `np.argmax(scores)` on `552/552` steps (`12/12` identical paragraphs when replaced by `np.argmax`); `C0` recall equals `Argmax_kNN` on `20/20` seeds. Meanwhile the AST audit missed `neg_seed_ids`, `q_seed_ids`, `np.argpartition` in Voice, and FoldCore radar top-k.
5. **`M1–M5` (Prose Factuality/Grammar, Self-Scored PPL, Tautological Gates, Post-Test Fixes, Near-Uniform CLG-4 NLL):** Unedited prose still contains factual confabulations (*"archdeacon of Canterbury"*, *"South Africa"*, *"1869"*, *"the ship was reagents"*) and clause splices (*"is an organic molecule is predicted"*); `Lex-IDF F1` rewards false content and includes the copied 4-word prompt; `MKN-4 PPL` is self-scored and Full (`PPL ~28`) is `2.2×` worse than Severed (`~12.8`); `d454` probe fixes were designed after inspecting `d453`'s test outputs on the same 61 test articles; and `CLG-4` Gibbs NLL (`9.51` vs `10.83` uniform) is a geometric alignment diagnostic, not a language-modeling gain.

---

## 3. Mandatory Redesign Requirements Carried Directly into Next Stage (`d455`)

Every Opus 5.5 condition is promoted into hard requirements before any resubmission for `LM-LANGUAGE-INTERFACE`:
1. **Solve genuine factual accuracy & clause coherence in pure physics first:**
   - Add **off-manifold factual hallucination repulsion** (penalizing unsupported high-information names/dates/places inside `delta_sem` before Wave 25 `- log Z_open(β)`),
   - Replace global word-ban Pauli with **per-occurrence episode-slot demand** (curing `"Central America, South America"` → `"South Africa"`),
   - Add a **persistent continuous-time leaky clause-charge oscillator $Q_{\mathrm{clause}}(t)$** on the analytical Noun-vs-Predicate dipole in `W_cent` (curing double-verb splices AND making recurrent dynamical oscillator state genuinely beat stateless 1-step `np.argmax`!).
2. **Eliminate all hidden seed word lists (`neg_seed_ids`, `q_seed_ids`) & infer `$Z_2$` polarity genuinely from natural text** (no `polarity_override`, non-degenerate ablation).
3. **Evaluate on a strictly unseen held-out corpus split** (broad multi-domain corpus — NOT `WT-103 test`!) using **strictly independent evaluators** (disjoint external fluency model + **continuation-only propositional factual precision & confabulation rate**, excluding prompt tokens!).
4. **Hard hostile primaries:** Every primary must compare against & beat matched stateless `np.argmax` decoding, matched `MaxCosine > θ` thresholding, equal-capacity / equal-compute baselines, and a live data-flow purity test verifying that replacing dynamical oscillator state with stateless `argmax` changes and degrades output!
