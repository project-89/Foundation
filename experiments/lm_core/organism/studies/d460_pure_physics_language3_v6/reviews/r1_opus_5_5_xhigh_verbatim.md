# d460 (Stage S20) R1 audit: cold-start, read-only, adversarial

**Verdict: REJECT.** The mechanics are sound: the lock, hashes, statistics and `-O` reproduction all verify exactly. But two of the six primaries reverse on the 20 sealed seeds once a fair, val-tuned comparator is added, and G9's pass depends on a hand-coded rule that isn't disclosed.

The audit was strictly read-only. All Python ran with `PYTHONDONTWRITEBYTECODE=1`, pytest with `-p no:cacheprovider`, and every script went in on stdin. No file in any repo was created or changed, and all three `.git/index` files have their original mtimes. Two procedural notes:
- My first plain `git status` created and removed a temporary `index.lock`, which bumped the `.git` folder mtimes. I used `--no-optional-locks` after that.
- One malformed shell command started three `python3` processes with empty input. They exited at once and wrote nothing. A separate IDE agent is also running on this machine.

## 1. What holds up (independently verified)

| Check | Result |
|---|---|
| SHA-256 of 26 locked files, 7 caches and the sealed test file | All match (sizes too) |
| Git HEADs | All three match the lock. `living-mind` and `coherence-compression` are clean. **`foundation` is dirty** (17 entries, including d460 itself untracked) |
| File-time order | Every `.py`, cache, tuning log, dev gallery and prereg ≤ lock (02:17:31) < results/report/gallery (02:47:37) |
| `VAL_DEV_TUNING_LOG.json` | Recomputed in memory (writer replaced by a no-op): **byte-identical** to the locked file. Takes 12.7 s, which fits the 14 s gap between the last `d460_probes.py` edit and the log write |
| Overlap with prior studies | 0 doc_id, source or exact-sentence overlap with d457/458/459 (2,026 pooled doc_ids) |
| Overlap between splits | 0 doc/source overlap across val/test/cal. Word-8-gram and BPE-8-gram val∩test = 0. BPE-8-gram val/test vs train and ext streams = 0 (50,137 and 56,175 n-grams checked). Cal∩val = cal∩test = 0. Eval novels austen-emma (val) and moby-dick (test) were never prior eval books |
| AST gate; pytest | Pass. pytest 29/29 in both normal and `-O` modes |
| `.npz` accounting | 35,757,091 live + 100,770 discrete = **35,857,861** exactly. No word n-gram tables (only a unigram count vector, a 64³ class-trigram table and a 256-pivot low-rank trigram) |
| PoisonMKN4 | Generates 13 real tokens and trips when the prior is requested. The only MKN access is `d460_voice.py:539-540`, behind a flag |
| Seed 46011, live `python3 -O` | `84dcefab8601892f…53e8a`, exact match (91 s) |
| Statistics | All 6 primaries and 6 secondaries recomputed by brute-force 2^20 enumeration with Holm and BH: **exact match**. All 14 gates recomputed from the rows: 14/14, matching the JSON |
| Gate 18 under a true reflection (det Q128 = det Q192 = −1) | Oja flow 5e-16. Online EP/Oja: W_ep 6.9e-16, U_oja 4.7e-16. 20-turn s_self 2.5e-14, g_speak 4.8e-14, h_raw 2.2e-16. Text parity 20/20 |
| L3-1 sealed-file AUC | Recomputed from the runtime manifold: 0.9345 |

The report deserves credit for candour on S5 (negative), on Hybrid_MKN4 and Verbatim beating C0, on Ridge parity, on Oracle_3D > Full, and on Schmitt parity.

## 2. BLOCKERS

**B1 — L3-1's whole margin comes from an untuned abstention threshold. The synthesis being scored is identical between the two arms.**
- ArgmaxKNN abstains when `h > h_bar` (`organism.py:83-87`). C0 needs to ignite above `c0_lit_threshold`, which is effectively a stricter threshold (`organism.py:530`).
- In the gallery, C0 and ArgmaxKNN produce **identical text in 13/16** items. On stored prompts C0 is worse (S5 = −0.0488). It wins only on out-of-distribution (OOD) silence: 0.669 vs 0.413.
- The study val-tuned comparators for L3-4, L3-5 and L3-6, but never tuned the one parameter L3-1 actually measures.
- My replica reproduces the locked C0 and ArgmaxKNN `comb24` with **error 0.0 on all 20 sealed seeds**. Results:

| Comparator | comb24 | C0 vs it |
|---|---|---|
| C0 (as locked) | 0.4555 | — |
| ArgmaxKNN using C0's own abstain decision | 0.4588 | 3/4/13, p = 0.58 (tie) |
| ArgmaxKNN with val-tuned offset δ = 0.20 (chosen on 46001–46005 only) | 0.5202 | **1/19/0, p = 3.8e-6** |
| L3-1 recomputed with that comparator in `best_ctrl` | — | **−0.0664, 0/20 positive** |

The "Delayed 4-Domain Synthesis" primary measures an abstention operating point, and it reverses under standard val tuning.

**B2 — L3-4's "directional 12D SO(12)_self" loses to a trivial per-topic distrust table.**
- `thought_n2.py:175-234` pushes `s_self[1:]` toward `U_oja^T k_rec` whenever grounding is low, then gates speech on the overlap. With 8 stored keys inside an 11-D Stiefel frame, that amounts to a per-topic distrust memory. Every registered comparator is either per-turn or a single global scalar, so none can represent per-topic history.
- The "palindromic" reversal keeps the low-grounding lures ahead of the deceptive high-grounding lures in *both* directions, so the order that carries the information is never counterbalanced.
- My replica matches the locked Full and NoSelf utilities with error 0.0. Adding a val-tuned table (one scalar per stored topic, same confabulation signal, on top of the organism's own NoSelf gate) gives **+0.2793 vs Full +0.1715 on the sealed seeds; Full loses 0/19/1**.
- Supporting evidence:
  - Oracle_3D (+0.1762) ≥ Full: difference −0.0047, 9/11, p = 0.86.
  - Forward and Reversed taken separately are not significant: p = 0.10 and 0.14.
  - The primary only just clears the bar (p_holm = 0.0407).
  - The G13 scramble controls (+0.071 and +0.073) do worse than NoSelf (+0.091), so they test against injected noise rather than against an alternative mechanism.

## 3. MAJORS

**M1 — G9 passes only because of an undisclosed discrete syntax rule, and two of its three criteria were fixed constants before the lock.**
- `read_natural_text_polarity` (`d460_voice.py:181-196`) has a hand-coded rule: negation followed by a negation or a correlative cancels. It is not in the "Complete 11-Item" list, and the report says there are "zero runtime lexical rules."
- fresh-24 = 18/24 = **0.7500, exactly the bar**, identical on every seed and therefore known before the lock. **Without the rule: 14/24 = 0.583, and G9 fails.** On the 10 compositional-affirmative sentences in the test set, accuracy goes from 0.80 to 0.00 without the rule.
- The AUC criterion is a fixed property of the atlas (0.9345 on val and on test), and the redesign that fixed G9 after d459 was iterated against that same held-out token list.
- At the actual operating threshold, only **14/28** held-out negation types are detected: nowhere, seldom, rarely, failed, absent, nobody and impossible all miss. Sentence-level recall is carried mostly by `'t`.

**M2 — `gram_fidelity`, and therefore G14, isn't shown to detect bad grammar; its human calibration scores the human against itself.**
- **7 of 16** gallery C0 outputs score ≥ 0.99, including "Some researchers have charged to the administration of his imposing new ideological and tests top scientific of the posts." and "Abominable are the tumblers into pours and his poison."
- For Human_Reference the fluency term is always 1, because its NLL is compared with itself (`d460_evaluators.py:593-595`). It is also whitelisted against its own words (`run_d460.py:276-287`).
- Without that whitelist, the human calibration scores **0.8868 < 0.90**. That number is in the tuning log but left out of the prereg and report, which advertise "+0.052 headroom."
- The calibration sentences are 83% in-sample for the fluency LM (1,328 of 1,604 BPE-8-grams). Their gutenberg_fiction portion is 14/14 Brown fiction, while the test portion is 94/120 Moby-Dick.

## 4. MINORS

1. **L3-2** is structural:
   - SD = 0, and every seed is 1.0 vs 0.8.
   - C0 behaves exactly like a two-parameter Schmitt-trigger kNN.
   - R4 (a 12-turn hold under a counter-biased cue) can't be solved by memoryless or cue-EMA methods by construction.
   - p = 1.9e-6 is just the floor for 20 identical signs.
   - This is disclosed, but the result shows "C0 has hysteresis," nothing more.
2. **L3-3**:
   - Under σ = 0.72 the Full arm's polarity is provably noise-immune: |pol_obs| stays in [0.694, 1] against a 0.15 threshold, and scalar σ = 0.35 flips it only 0.2% of the time. So the "identical perturbation" only hurts No_Z2.
   - The zero-noise contrast (+0.0875, 16/2/2, p = 1.2e-4) is the honest effect, and it survives. The primary is about 2.8× larger.
3. **L3-5** is an engineered regime:
   - The pair cosine band 0.48–0.78 is chosen to straddle the noisy copies' mutual cosine (~0.56), so no single dedup threshold can work.
   - The win comes from consolidating 18 slots down to 9 before interference, plus eviction priority of 100×corroboration. That is why sleep `c_n24 == c_n0` to the bit, while ReadTime consolidates only after eviction (`c_n24` = 0.05).
4. **L3-6**:
   - The "Centered EP" update is the delta rule (cos 0.9987, verified).
   - It is level with val-tuned Ridge (+0.0035, 13/7, p = 0.26).
   - Beating Hebbian is the textbook delta-rule vs Hebbian result. Calling it "emergent physics" overstates it.
5. **Gate 18 as implemented**:
   - `stored_vec_err = 0.0` is a tautology: it recomputes the same expression as `state.py:303-308`.
   - The study never exercises THOUGHT/self (`update_homeostat_and_thought=False`).
   - My live check shows invariance does hold.
6. **The discrete-op list is incomplete beyond M1**:
   - Missing: the dedup best-slot loop, the C0 lit threshold (which *is* L3-1's abstain decision), the radar top-k inhibition loop and familiarity floor, cold dedup at 0.985, top-2 page truncation, the Ear's lowercase re-encoding and the `prompt_has_neg` gate.
   - The AST gate can't see hand-written selection loops or `sorted()`.
7. **Custody**:
   - The study is untracked in a dirty `foundation` repo, and the lock is self-attested with no external anchor.
   - `GALLERY_DEV_VAL.md` isn't hashed.
   - The Full-arm tuning (commit `de936b9`, g_ground 0.86 → 0.91, 8 minutes before the lock) isn't logged, though the comparator grids are.
8. **Corpus labels**:
   - "gutenberg_fiction" includes Brown fiction: 20/120 in val and 26/120 in test.
   - The prior studies' eval novels are now in d460's training and ext data. That's harmless for d460, but undisclosed.
9. **Report accuracy**:
   - `living_mind/archive_sleep.py` doesn't exist; the code is `archive_dock.py:213`.
   - ">>" between 0.4555 and 0.4027 is an overclaim.
   - "|gap| = 1.576" is the mean per-item absolute gap, not |7.230 − 6.531| = 0.699.
   - "Zero ungrounded filler" holds only for abstentions: C0 speaks on 33% of OOD prompts and confabulates on wrong recalls.
   - S4 "emergent" describes an explicitly designed refractory penalty.
   - "fp32" ignores the fp64 arrays.
   - Prereg line 7 attributes the sealed file's SHA to the manifest.

---

- **VERDICT:** `REJECT`. Two primaries reverse under fair val-tuned comparators on the sealed seeds, so this can't be fixed by editing text. It needs a new pre-registered study that adds: val-tuned ArgmaxKNN abstention, a per-topic table baseline, a disclosed Ear rule, and an evaluator tested on model output.
- **BLOCKERS: 2**
  1. L3-1's win is entirely ArgmaxKNN's untuned abstention threshold; a val-tuned threshold reverses it 0/20.
  2. L3-4 loses 0/19/1 to a val-tuned per-topic distrust table.
- **MAJORS: 2**
  1. G9 depends on an undisclosed cancellation rule (fresh-24 drops to 0.583 without it, so G9 fails), and its AUC and fresh-24 values were fixed before the lock.
  2. `gram_fidelity` scores word salad as perfect grammar, and the G14 human calibration is self-referential; the 0.8868 no-whitelist score is omitted.
- **MINORS: 9** (items 1–9 above)
