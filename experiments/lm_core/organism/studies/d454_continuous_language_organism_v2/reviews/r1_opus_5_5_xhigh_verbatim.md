Warning: this sign-in can end at any time from now until 2026-12-06. Renewing it does not move that date. Run claude auth login now, or use claude setup-token for unattended jobs.
# Adversarial Referee Report: Stage S14-v2 (`d454_continuous_language_organism_v2`)

## Verdict: **REJECT** (4 Blockers, 5 Majors, 7 Minors)

The custody and arithmetic are clean. Both locks verify, every reported number reproduces, and two fresh rows reproduce bit-for-bit.

What fails is what the numbers measure. Four of the five primaries are confounded, tautological, or scored against a broken comparator, and several repeat defects the d440 referee already rejected (`d440/REPORT_ADDENDUM.md:31-35, 42, 46`). The live probes show the "C0 Stuart–Landau physics" is functionally argmax at both the recall level and the decoding level. The purity receipt that the 22/22 headline rests on is defeated by renaming attributes and by writing argmax as `flatnonzero(a >= max(a))`.

---

## 1. Custody, statistics and reproducibility (all pass)

| Check | Result |
|---|---|
| d454 `PREREG_LOCK.json` | 23/23 SHA-256 match, 0 missing |
| d453 `PREREG_LOCK.json` (frozen) | 21/21 match, 0 missing, no locked file mutated |
| Wilcoxon, Holm and BH, recomputed independently (exact midranks, own DP) | 0 mismatches across 13 contrasts; per-seed differences re-derived from row fields match |
| REPORT.md versus `results_d454.json` | 32/32 arm means match; all 22 gate values present |
| Live bit-reproduction of seeds 45411 and 45430 (test split) | 0 differing keys; gallery paragraphs verbatim 3/3 |
| Import, allow_pickle and assert hygiene | No scipy/torch/sklearn/transformers/pickle imports, no `allow_pickle=True`, no bare asserts, no beam search, no `ClauseChargeGauge` class: confirmed |

---

## 2. Blockers

### B1. CLG-5 is a capacity confound (repeats d440 B3)
- **How it's built:** The Sleep arm stores all 36 day-1–3 facts in an unbounded FoldCore archive (`d454_probes.py:609-617`). StayAwake-M16 is a 16-slot ring buffer (`d453_body.py:289-295`) that 48 writes overwrite. Recall uses the exact stored `k_topic` (`d454_probes.py:624`).
- **Result:** `StayAwake_EqualTotalCapacity M48` = **1.0000 on 20/20 seeds**, the same as Sleep. The sleep advantage at matched capacity is exactly zero.
- **Precedent:** d440 B3 (`REPORT_ADDENDUM.md:33`) rejected this exact design and required a matched budget. Disclosing it (`REPORT.md:49`) doesn't rescue a confirmatory primary.

### B2. CLG-2 is tautological, and negation is a hidden word list (repeats d440 B5)
- **Polarity is injected, not read from text:** `polarity_override=pol_val` (`d454_probes.py:338`, `d453_probes.py:114-115`).
- **Prompts are built to end in a copula** ("X is" / "X was", `d454_probes.py:329`), where " not" is the natural MKN-4 continuation.
- **The Full voice injects a negation list when polarity < 0:**
  - It adds `atlas.neg_seed_ids` = `[' not', ' never', ' no']` to the candidates (`d453_voice.py:254-255`, built at `d453_fiber_atlas.py:252-254`).
  - It adds +11.5 to tokens aligned with `e_pol = U_out[" not"]` (`voice:389-394`, `atlas:240-246`).
- **Live probe:** the only token with `pol_joint ≥ 0.85` is `' not'`. So `neg_realized` just means "the voice emitted ' not'" (`voice:460-462`).
- **The ablation deletes the only pathway:** No_Z2 scores 0.000, so the difference is **1.000 ± 0 on all 20 seeds**. That is a deterministic code toggle, not an empirical contrast.
- **False comment:** `atlas:238` says "ZERO negation word list!", which is untrue.

### B3. CLG-3's comparator is scored by arm label, and the "physical gate" is a cosine threshold (repeats d440 B1/B2)
- **The comparator can't win:** `Fair_AlwaysAssert` gets −1.0 on every OOD item by label (`d454_probes.py:417`), so its best possible score is 0.0. It scored exactly 0.0000 on 20/20 seeds. This is the defect d440 B1 named.
- **No threshold baseline,** even though d440 B2 prescribed one.
  - **Live probe on 3 new seeds:** a trivial max-cosine > 0.47 plus argmax rule scores +0.375 / +0.500 / +0.458. The C0 gate scores +0.417 / +0.500 / +0.458.
- **Mechanism:** C0 abstention is just `h_peak ≤ h_bar`, because all μ go negative and nothing lights (`body:367`). In addition, 5/33 OOD abstentions fired in the FoldCore radar floor before any oscillator ran, the same pattern as d440 B2.
- **Near-exact-key queries:** the ID query is the first 6 tokens of the stored sentence, with cosine 0.91–0.95 to the stored key (live). An AUROC of 1.000 reflects this easy data corner, not calibration.

### B4. The purity receipt is lint-only and functionally false (repeats d440 M6), and the 22/22 headline includes it
- **The vocal tract is argmax.**
  - The ODE growth `2.2·h − 0.8` is monotone in energy from near-equal starting amplitudes. It then returns `act[flatnonzero(a >= max(a))[0]]` (`d453_body.py:426-445`).
  - **Live:** the winner equals `np.argmax(scores)` on **552/552 steps**. Swapping in `np.argmax` gives **12/12 byte-identical paragraphs**.
- **Recall is argmax-kNN.**
  - **Live:** `n_lit = 1` of 3 candidates on 34/36 recalls (the other 2 abstain), so the weights are one-hot.
  - **JSON:** `Full_Organism` F1 equals `Argmax_kNN` F1 on **20/20 seeds**.
- **The AST audit can't see any of this** (`run_d454.py:92-150`). It checks call names only inside `d453_body.py`, and only 12 fixed attribute names inside the voice. It misses:
  - `atlas.neg_seed_ids` and `atlas.q_seed_ids` (`[What, Who, Where, Which]`, `voice:255, 257`);
  - the +10 Wh-pole boost (`voice:384-386`);
  - `tok.vocab["Ġnot"]`;
  - `np.argpartition` in the voice (`voice:134`);
  - the FoldCore radar top-k.
- **Consequence:** the gate `ast_purity_zero_violations_and_zero_argmax_in_body = True`, `REPORT.md:15` and `SPEECH_GALLERY.md:3` are literally true and functionally false.

---

## 3. Majors

- **M1. CLG-1 doesn't isolate the organism, and its F1 rewards falsehoods (repeats d440 B4 and the d440 Opus M1/Neon M4 finding, line 42).**
  - **What it measures:** the contrast is really "retrieval versus no retrieval".
  - **No physics advantage:** Argmax_kNN ties on 20/20 seeds. The Unnorm ablation beats Full on F1 in 13/20 seeds (mean +0.037).
  - **F1 rewards false content:** gallery paragraphs score F1 0.61–0.65 while stating falsehoods:
    - "first archdeacon of Canterbury" (source says York);
    - "native Mexico, Central America, South Africa" (source says South America);
    - "completed in 1869" (source says 1976).
  - **Inflated absolute F1:** the score includes the 4-word prompt copied from S0 (`voice:215`).
- **M2. "Strictly Non-Tautological Gates" is mislabeled: at least 8 of the 22 hold by construction.**
  - **The 8:**
    - simplex error;
    - causal prefix (the loop at `d454_probes.py:492` reads only tokens ≤ `idx_t`);
    - future-mutated difference (it scores different target tokens);
    - outer drift (no outer writes happen);
    - O(2) commutator (hand-built blocks, `:639-650`);
    - Noether norm;
    - non-abelian commutator > 2;
    - polarity accuracy (see B2).
  - **Secondary S8** is also tautological (O(2) separation is −3.9e-17).
  - **Fix 2 rewires that same tautological causal-prefix gate,** so CLG-4's recorded d453 failure becomes a pass by construction.
- **M3. The fixes were made after inspecting the test split, and "fresh seeds" are not fresh data.**
  - **Origin:** the D454 fixes (`PREREGISTRATION_D454.md:14-16`) were designed from d453's test outputs. Every seed permutes the same 61 test articles.
  - **Fix 3 (auditor):** I re-ran the original d453 auditor on all 60 regenerated d454 paragraphs. It finds 1 hit, "Since the 1990s, **the works** of art." (seed 45418). That is a false positive, so the fix is right in substance.
    - **But:** the gate now checks only about 70 curated verbs, while the gallery shows gross ungrammaticality. Examples: "is an organic molecule is predicted", "the ship was reagents", lowercase sentence starts, and verbless fragments.
  - **Fix 1 (Gate 18):** it now queries with the exact stored key. That hides d453's real finding that natural prompts abstain (live: 1/8 abstain on each new seed).
  - **Record:** d453 should stay on record as PARTIAL 18/22.
- **M4. "50,257-token" and fluency claims are overstated, and the MKN-4 perplexity is self-scored.**
  - **Candidate pool:** the voice chooses each token from MKN-4's top 280 continuations plus injected candidates (`voice:262-264`). Live: median **383** candidates per step (min 63, max 18,230), not 50,257.
  - **Circular score:** every "MKN-4 PPL" figure, including the question gate, is the generator's own log-probability (`voice:444, 477`).
  - **Undisclosed cost:**
    - **Live:** Full's MKN negative log-likelihood is 3.33 (perplexity ≈ 28) versus Severed 2.55 (≈ 12.8). Coupling the memory makes the text about 2.2× less fluent by this measure.
    - **Never recorded:** the JSON never stores this number.
- **M5. CLG-4, S6 and S7 operate near uniform likelihood.**
  - **Numbers:** 9.506 versus 9.568 nats, where uniform is 10.825 nats. That's perplexity 13,440 versus 14,306, and episodic return is about 33k.
  - **Scope:** it is valid as a geometric-alignment diagnostic (the router is built from the train split only). It is not a language-modeling gain.

## 4. Minors

- **m1.** The three `foldcore_archive/*.py` files have mtime 14:25:57. That is after both locks and during the fresh run. Their contents are hash-identical, so there's no effect, but the rewrite is unexplained.
- **m2.** The S3 flat-phase ablation also changes the `lift_gate` threshold (`voice:326-332`), so it isn't a matched ablation.
- **m3.** The WrongPageSwap arm uses `seed_offset` 7 and a hand-rolled loop (`d454_probes.py:211-231`), so it isn't matched to Full.
- **m4.** The D454 prereg is a 24-line delta that cites "D453 by reference". The D453 prereg isn't in the d454 lock; it is covered only by the d453 lock.
- **m5.** Gate 18 parity follows by construction: scoring uses only inner products, and the decoder is argmax. It is a valid implementation check, not evidence about language.
- **m6.** The question "grounding" metric only needs one shared token. The Wh-start is forced by the `q_seed_ids` injection plus the +10 boost.
- **m7.** "Zero sort/argmax" holds only inside `d453_body.py`. The voice, the atlas top-k and the FoldCore radar all use top-k selection.

---

## 5. Live probe outputs (run from /tmp with `python3 -I -B` via stdin; no files created)

**(a) Statistics and report numbers:** 0 mismatches (section 1).

**(b) Gate 18 on new seeds (90001 with det Q = −1, 90002 with det Q = +1, val split):**

| Measure | Result |
|---|---|
| Stored-key recall | 0/8 abstentions; max vector error 9.99e-16 |
| Natural 4-word prompt recall | 1/8 abstentions |
| 3-sentence paragraph parity, A versus B | **8/8 identical on both seeds** |
| Negative control (vault imported in the wrong frame) | **0/8 identical**, so the gate is non-vacuous |

**(c) Causal disruption (6 articles × 2 seeds; baseline F1 0.4503):**

| Variant | ΔF1 versus baseline | Identical paragraphs |
|---|---|---|
| Vocal tract replaced by `np.argmax` | **+0.0000** | **12/12** |
| Argmax_kNN recall | +0.0004 | 11/12 |
| C0 weights uniform / amplitudes corrupted / anti-page | −0.259 / −0.242 / −0.238 | 0/12 |
| Phase anchors zeroed | −0.244 | 0/12 |
| `Phi_seq` order reversed | −0.074 | 1/12 |
| Frozen clock (`R_tok = I`) / random Haar clock | −0.072 / −0.239 | 1/12 |
| FoldCore page swap / severed | −0.279 / −0.288 | 0/12 |

So speech does depend causally on the retrieved page content and on the SO(128) phase path. The oscillator dynamics themselves contribute nothing beyond argmax.

**(d) Gallery reading:** the text is retrieval-stitched MKN-4 word salad. Polarity is the literal "is not" after a prompt that ends in a copula ("Temple Beth Israel is not a member of the East 29th Avenue"). The text carries factual confabulations. "Non-cherry-picked" is true (first two seeds), but the gallery omits the Argmax_kNN outputs (which are identical), the candidate-pool restriction, the injected word lists and the fluency cost.

---

## 6. What d454 earns versus what to withhold

**Earned (as an engineering receipt only):**
- A reproducible pipeline: deterministic, NumPy-only, bit-exact under `python3` and `python3 -O`, with an exact R3 serialization round-trip.
- O(128) frame-covariance of the vault, recall and voice to about 1e-15, with paragraph-exact parity across Haar frames and a negative control that fails as it should.
- Retrieved content causally drives lexical overlap with the stored article.
- Small, consistent Weld2 alignment gains (Δcos +0.0155).
- A modest phase-ordering effect (S3).

**Withhold:**
- Any claim that C0 oscillators contribute beyond argmax.
- The "zero argmax", "zero negation/POS dictionary" and "zero harness" claims.
- Any sleep-consolidation benefit.
- Inferred Z₂ polarity.
- Superior epistemic calibration.
- "50,257-token continuous language", grammaticality, factual faithfulness and fluency gains.
- Any "d453 18/22 → 22/22" supersession.

## 7. Recommended ledger wording

> **S14-v2 (`d454`): REJECTED for LM-LANGUAGE-INTERFACE promotion (0/5 primaries earned as stated). Retained as an ENGINEERING RECEIPT.** A reproducible NumPy-only generator built on a train-split MKN-4 4-gram, whose open-class word choices are conditioned by FoldCore page retrieval. Its outputs are O(128)-frame-covariant (Gate 18 ≤ 1.1e-15, paragraph-exact on unseen seeds, with a failing wrong-frame control). Retrieved content causally drives lexical-IDF overlap (0.49 versus 0.15 severed). However, the C0 layers are functionally argmax: the vocal tract equals `np.argmax` on 552/552 steps, and recall is equivalent to argmax-kNN on 20/20 seeds. Outputs are neither grammatical nor factually faithful. CLG-5 is a capacity effect (StayAwake-M48 = 1.000). CLG-2 is an injected flag realized as the literal token " not", via a hard-coded [not, never, no] list. CLG-3 is scored against an arm-label comparator and is roughly a cosine threshold. CLG-4 is a 0.06-nat alignment diagnostic at about 88% of uniform entropy. d453 remains PARTIAL (18/22).

**Conditions for resubmission:**
1. The primary family includes matched Argmax_kNN recall, an argmax decoder, a cosine-threshold gate and an equal-capacity StayAwake arm, and the organism must beat each of them.
2. The [not, never, no] and Wh-word lists are removed, or disclosed in the purity receipt.
3. The purity audit becomes a data-flow test: swap in `np.argmax` and require the output to change.
4. Polarity is read from the text, and its ablation doesn't delete the only pathway.
5. Evaluation uses a split that wasn't inspected while designing the probes.
6. Grammaticality and factuality are judged independently, not by self-scored MKN-4 or bag-of-words F1.

No repository files were touched. I couldn't write the plan-mode plan file or call ExitPlanMode because those tools weren't available in this session; this report is the deliverable.
