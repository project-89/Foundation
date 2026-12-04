# Pre-Registration — Stage S14-v2 (`d454_continuous_language_organism_v2`): Superseding Probe-Fixed Confirmatory Study for Pure-Physics Zero-Harness `50,257`-Token Continuous Language

> **Supersedes (Full Custody Preserved):** Frozen `d453_continuous_language_organism` (`PREREG_LOCK.json`, `results_d453.json`, `REPORT.md`, `SPEECH_GALLERY.md` preserved 100% untouched).  
> **Zero Organism/Physics Changes:** `d454` imports the EXACT UNCHANGED pure-physics organism (`d453_body.py`, `d453_voice.py`, `d453_fiber_atlas.py`, `d453_weld2_router.py`, `d453_mkn4_cache.py`, `d453_wt103_data.py` — zero hyperparameter or architecture edits!).  
> **Fresh Disjoint Confirmatory Seeds:** `45411..45430` (`n = 20`) on `WikiText-103 test` (`286,178` tokens, `61` articles).

---

## 1. Exact Forensic Accounting of Frozen `d453` (`5/5` Primary Holm, `8/8` Secondary BH-FDR, `18/22` Gates)

In frozen `d453` (`n = 20`, seeds `45311..45330`), the pure-physics zero-harness organism passed **ALL `5/5` primary Holm contrasts unanimously (`20/0/0`, `p_holm = 9.54e-6`)** and **ALL `8/8` secondary BH-FDR contrasts (`q <= 1.99e-3`)**, plus `20/20` Gate 18 exact identical spoken sentence parity across random Haar `O(128)` frames, `1.0000` unfiltered OOD AUROC, `1.0000` `$Z_2$` polarity accuracy, `0.0` mid-paragraph `R3` reboot diff, and `py == pyO` bit-exact parity.

Forensic inspection of the `4` failed gates in `d453` revealed **3 probe-only measurement bugs** (zero organism/physics failures):
1. **Gate 18 (`g18_vec_err = 99.0`, `g18_pol_match = False` on Seeds `45324`–`45325` despite `g18_exact_speech_match = True`):** On 2 seeds, both Mind A and Mind B abstained identically on a generic 4-word prompt, causing the probe's `else: g18_vec_err = 99.0` sentinel to fire instead of querying `art0`'s actual stored episode key `k_topic`. **Fix in `d454_probes.py`:** Query `art0`'s stored `k_topic` (and `Q @ k_topic` on Mind B) so both minds genuinely unfold the page on all `20/20` seeds.
2. **`CLG-4` Causality (`clg4_causal_prefix_invariance_exact_zero` on Seeds `45316` & `45320`):** `d453_probes.py` sliced the sample list by `min(len_a, len_b) // 2` instead of token index `idx_t < t_split`; when the future-mutated tail had fewer `EOS_ID` skips than the prefix, `len // 2` spilled past `t_split` into the mutated future. **Fix in `d454_probes.py`:** Key samples strictly by integer token index `idx_t` and compare `idx_t < t_split` vs `idx_t >= t_split`.
3. **External `Det+Verb` Auditor (`2` hits across `180` sentences on Seeds `45313` & `45321`):** Both hits were literally `"the works of art."` (`"works"` = plural noun, NOT a finite verb!). **Fix in `d454_probes.py`:** Evaluate `count_unambiguous_det_verb_glitches` strictly against `UNAMBIGUOUS_FINITE_VERBS_LOWER` (excluding plural-noun and prenominal-participle homographs).

---

## 2. Locked Confirmatory Design (`n = 20` Fresh Seeds `45411..45430`)

- **Identical Primary Family (`CLG-1..CLG-5`, Holm `m = 5`, `alpha = 0.05`):** Exact `2^20` DP two-sided Wilcoxon signed-rank test on all 5 primaries (`CLG-1` Lex-IDF F1 vs Severed, `CLG-2` `$Z_2$` Polarity vs No-`$Z_2$`, `CLG-3` Physical `C0` Gate vs Fair Ungated `AlwaysAssert` Neutral Epistemic Utility, `CLG-4` `Weld 2` Dynamic `$O(128)` vs Static Global `$O(128)` Causal 50K Gibbs NLL, `CLG-5` `Sleep_FoldCore M16` vs `StayAwake M16` Days 1–3 Recall Cos with `StayAwake_EqualTotalCapacity M48` disclosed).
- **Identical Secondary Family (`S1..S8`, BH-FDR `q = 0.05`):** WrongPageSwap (`S1`), Wave 25 Within-Class Fluency (`S2`), Live `SO(128)` Phase-Clock Trajectory Swap (`S3`), Wave 24 SPD Sense (`S4`), `Weld 2` Causal Cosine (`S5`), Episodic Return Pure-Geom (`S6`), Equal-Cache Episodic Return (`S7`), Non-Abelian `SO(128)` vs Fair Commuting `O(2)^64` (`S8`).
- **Identical 22 Non-Tautological Gates & Honest Disclosures** as `PREREGISTRATION_D453.md`, hashed into `d454_continuous_language_organism_v2/PREREG_LOCK.json` (`23` files) prior to `--mode fresh`.
