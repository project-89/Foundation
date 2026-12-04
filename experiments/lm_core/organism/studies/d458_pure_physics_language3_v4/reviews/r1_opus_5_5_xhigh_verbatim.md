**VERDICT: `REQUEST_CHANGES`**

**COUNTS: `2B / 7M / 12m`**

The integrity, reproducibility and statistics checks are clean. Every preregistered primary passes as specified. The mechanistic claims that would make up the `LANGUAGE-3` record do not survive simple baselines that the preregistration left out:
- **L3-2:** a two-parameter hysteresis kNN ties C0 exactly.
- **L3-4:** the effect disappears when the same items are shuffled, and 11 of the 12 `SO(12)_self` dimensions have zero causal effect.
- **L3-6:** plain Hebbian learning beats EP.

Because d458 is locked, the fix is a report addendum that rescopes the claims, plus a successor stage that preregisters the missing baselines. I didn't recommend REJECT because there is no custody or statistics failure, and no fabrication.

---

## Verified clean (commands run, all read-only)

**Lock and anti-mutation**
- I recomputed SHA-256 for all 26 locked files: 0 mismatches.
- All lock paths are repo-relative, and no `/Users/` string appears in study code, the lock or the docs.
- Sealed episodes hash is `b8f2b2e8…0f36cf` and matches the lock.
- The large binaries are covered transitively through hashes inside the locked meta files, and all match:
  - corpus tokens `44eab407…`
  - manifold `b9cd574d…`
  - epoch0 `5b93fe7a…`
  - org MKN-4 `970ccc3e…`
  - ext MKN-4 `58a6de23…`
  - val episodes `743e85d4…`
- Lock time is 2026-12-04 05:19:31 UTC, before the results were written.
- `living-mind` HEAD is `3e07799f…`, clean before and after my probes.

**Split**
- The salts are `d458_split_v1` and `d458_src_split_v1`.
- The Gutenberg test novels (`edgeworth-parents`, `chesterton-ball`, `burgess-busterbrown`) are disjoint from d457's test novels.
- I independently recomputed BPE-8-gram overlap for val and test against train, ext and val, in all 4 domains: 0 hits. I did not independently recompute the word-8-gram counts.
- Val and test share 0 sentences.
- The tuning-log thresholds equal the constants in `d458_probes.py`: 0.54, 0.825, (0.70, 0.20) and (0.45, 0.00, 0.99).

**Spine tests**
- `pytest -q -p no:cacheprovider`: 26 passed.
- `python3 -O -m pytest`: 26 passed, with 1 warning that asserts are stripped.
- `ci/check_ast_invariants.py`: 0 violations.

**Lie-group math (live probe, 400 steps)**
- ‖QᵀQ−I‖ ≤ 1.45e-15 and det = 1 ± 2e-15 for `Q_self`, `Q_polar` and `Q_perp`.
- The psi recurrence is exact to about 1e-16.

**O(128)×O(192) invariance (3 Haar draws, including det = −1)**
- Polarity score max change is 6.4e-15, correlative score 4.4e-16, syntax energy ≤ 3.6e-14.
- 0 cluster-ID flips, and greedy choices are identical.
- The polarity envelope is also exact under independent O(192)×O(192) rotations.

**Voice**
- One syntactic `np.argmax` in the C0 generation path (`d458_voice.py:648`).
- No hardcoded negation IDs in the Mouth.
- MKN-4 is reached only under `use_mkn4_prior` (lines 561 and 602).
- Word heads are re-encoded with a leading space (lines 253–261).

**Reproducibility**
- `python3` and `python3 -O` `--one-seed-hash 45811 test_sealed` both give `fb196f87e2355cc36063e89ad2715f90222cd69050ac54cdc84e2bd4a65d9c30`, about 67 s each.

**Statistics**
- Brute-force enumeration of all 2^m sign patterns (a different algorithm from the runner's DP) reproduces all 12 exact p-values, Holm and BH to under 1e-12.
- 6/6 primaries pass, and all 12 gates (G1–G12) recompute as PASS.

---

## Blockers

**B1 — L3-2's "bistable C0 necessity" claim is not established.**
- The +0.2000 effect has zero variance across seeds: C0 scores 1.0 on every seed and the best comparator 0.8 on every seed.
- The task requires both holding against a 54% counter-cue for 12 turns (R4) and switching in 1 turn (R5). Only hysteresis can do both, yet every comparator is non-hysteretic.
- I tuned a two-parameter Schmitt-trigger kNN on val_dev only (θ = 0.30, δ = 0.15). It scores 1.000 on all 20 sealed seeds, a difference of 0.000 from C0. Untuned values (0.45, 0.20) also score 1.000.

**B2 — L3-4's "12D `SO(12)_self` calibration" claim is not established.**
- *11 of 12 dimensions have no causal effect.* `g_speak` reads only `s_self[0]` (`thought_n2.py:230`).
  - Rotating the other 11 coordinates by a random SO(11) element (change of 1.57) changes `g_speak` by at most 8.3e-16 over 400 steps.
  - The mechanism is a one-dimensional clipped leaky stress integrator. The reported ‖s_self[2:]‖ = 0.682 is not evidence of function.
- *A scalar baseline ties.* A stateful EMA "alarm" comparator, tuned on val_dev and using only peak, grounding and abstention, scores +0.220 against Full's +0.231. Full is better on 8 seeds, worse on 7, tied on 5. My reimplementation reproduces all 20 recorded Full and ValTuned_3D utilities exactly.
- *The effect is an ordering artifact.* With the same 50 items shuffled:
  - Full drops to −0.001, below ValTuned_3D (+0.093).
  - Full's lure assert rate rises from 5.8% (block order) to 23.7% (shuffled), about the same as ValTuned_3D (22.3%).
  - Lures are rejected because they follow a run of out-of-distribution prompts, not because the system detects them.

## Majors

**M1 — L3-6's controls are null by construction.**
- `EP_Off` is exactly 0, `PostEvict` sees only evicted slots, and `RawCue` compares unrelated articles.
- A one-line Hebbian associator trained on the same 12 pairs scores 0.149, and ridge 0.151, against EP's 0.113.
- EP beats Hebbian on only 5/20 seeds and ridge on 8/20.

**M2 — L3-1's comparator set and metric are weak.**
- Two of the four comparators score exactly 0 (`BlurredCap`, `Severed`).
- `OD_SlotDump` has a *higher* ordered F1 than C0 (0.715 vs 0.538). It loses only through the evaluator's ×0.35 "verbless" rule and its NLL penalty.
- `gram_fidelity` doesn't measure grammaticality:
  - The real human sentence scores 0.677; it is flagged `bpe_splice` on 16.3% of items and `dbl_verb` on 20.3%.
  - C0 scores 0.650 and `Unordered_NoPhaseClock` 0.667.
  - The gallery gives GGS = 1.000 and `gram_fid` = 1.000 to "…second root of the very called square by a root of his third to be an root called it was a cube of their root".

**M3 — S5 is mislabelled.** It is called a "Non-Inferiority Margin" but has no margin defined.
- The result is significant inferiority: −0.0386, 0/13/7, p = 2.4e-4.
- `RecallOnly_ArgmaxKNN` beats C0 on GGS, ordered F1 (0.590 vs 0.538), gram (0.668 vs 0.650) and lemma F1 (0.752 vs 0.698).
- Neither PREREG nor REPORT states this trade-off.

**M4 — L3-3's comparison is asymmetric.**
- The σ = 0.72 noise is applied only to `v_seq`, which is the baseline's only polarity carrier.
- Full's `polarity_scalar` comes from clean text and is stored noise-free.
- Full also suppresses negators on affirmatives (−5.5·pol_field), which the baseline lacks. That explains the affirmative gap (0.867 vs 0.775).
- Two factors change at once, so the contrast mostly shows that a noise-free bit beats a noisy vector.

**M5 — Discrete operations are under-disclosed, and two gates hold by construction.**
- A hard −1e9 vocabulary mask built from character classes (`voice:109-138, 641`) makes G10 (`bpe_splice` = 0) and G11 (`markup_leak` = 0) structurally guaranteed.
- Other undisclosed discrete operations:
  - A hard continuation lock and a schedule of period-token penalties.
  - A phase-bin while-loop.
  - Hand-written argmax loops (`voice:510-516`, commented "no secondary argmax!"; `organism.py:431-443`).
  - `sorted()` top-k (`organism.py:547`, `voice:337`) and a hard `np.argmax` cluster assignment (`atlas:833`).
- The AST purity gate only checks for the tokens `np.argmax` and `np.sort`, so rewriting them as loops passes it.
- Beyond the 6 pairs, the atlas also contains hand-picked word lists: `w_corr_curr` (only/just/merely vs 6 words) and the `OFFLINE_JUNC/PRED/NOUN_STRINGS` lists.

**M6 — "Strictly fresh split" is overclaimed.**
- 41 of 378 sealed docs (10.8%, 337 sentences) were in d457's evaluation sets. 23 were in d457's opened sealed test and 18 in d457's val (used for tuning). All 41 are WT103, PTB or Brown.
- The three d458 test novels were in d457's training set (`edgeworth-parents`) or ext-fluency reference (`chesterton-ball`, `burgess-busterbrown`).

**M7 — The prose isn't honestly scoped.**
- Neither document contains a fluency disclaimer.
- The gallery shows word salad and confabulation from the wrong memory ("The market today for a trend of his first to be an If business…").
- C0 also produces generic filler instead of abstaining when recall fails.
- Calling L3-1 "Grounded Grammatical Synthesis" overstates what is a content-ordering score on cued-recall paraphrase.

## Minors

- **m1:** Psi is not strictly monotonic under stress. Near the ceiling it falls by up to 0.0033 rad at stress 0.30–0.34 (6/400 steps).
- **m2:** train_org and ext_fluency_ref share 190,366 BPE 8-grams (3.2%), contradicting "all 6 split pairs". C0's external NLL (6.00) is lower than the human text's (6.41).
- **m3:** The sealed-test guard is only a boolean flag. The runner never re-checks the binary caches when loading them; I confirmed they match.
- **m4:** The best L3-4 3D threshold sits on the grid boundary (ground = 0.99). L3-4 has no per-seed oracle, unlike L3-2 and L3-5.
- **m5:** In L3-1, only the C0 arm runs with thought/homeostat updates, and it always runs first. No effect on the output was observed.
- **m6:** The "live" parameter count (35,738,402) leaves out arrays the code actually uses (`w_pol`, `mu_x_freq`, `shannon_info`, `Q_rebase`). It also silently drops `pivot_ids`; excluding the listed arrays gives 35,688,401. The total of 35,857,861 is correct.
- **m7:** The d456 and d457 locks no longer verify against the current `living-mind` (9 spine files and `thought_n2.py` respectively). d457 is recoverable at commit `9c774c3`; I matched `thought_n2` hash `5bbdde1c…`. No lock JSON records the spine commit, and `living-mind` is untracked in the parent repo.
- **m8:** The G9 "fresh" probes are curated. 3 of 10 use the `w_corr_curr` fit words, and the negation probes use the top-ranked unseen words (hardly #4, lacked #22, refused #29, scarcely #31, nothing #100). Poorly ranked words are left out (seldom #15772, failed #4051, nowhere #2438, rarely #2369, lacks #2078, nor #1718).
- **m9:** The held-out negation token list includes ordinary-word pieces (" won", " don", " haven", " isn").
- **m10:** L3-5 is built to suit the mechanism (size-2 clean pairs vs size-4 noisy clusters under a `|clique| >= 3` rule), and no read-time clique-pooling comparator is included.
- **m11:** S6 holds by construction, because argmax recall can only light one page.
- **m12:** `-O` parity is checked on one seed only, and library asserts are stripped under `-O`.

## Scoping notes for the official LANGUAGE-3 record

- **L3-2:** "C0 realises hysteresis"; it is not necessary.
- **L3-4:** "A 1-D stress integrator exploits session-level reliability blocks." It is not calibration, and it fails under shuffled order.
- **L3-6:** "A synaptic trace survives slot eviction"; EP is beaten by Hebbian learning.
- **L3-3:** "A noise-free polarity side channel beats noisy in-band storage."
- **L3-1:** An ordering score, not grammaticality. Report S5 as an explicit inferiority to argmax recall.
- **General:** State plainly that the output is not grammatical prose and not transformer-grade. Describe the model as a factored, count-based n-gram plus class-trigram model.

**What the successor stage should preregister:**
- The missing baselines: Schmitt-kNN, a scalar EMA comparator, a shuffled or interleaved stream, an ablation of the 11 inert dimensions, Hebbian and ridge associators, and a polarity bit under matched noise.
- `RecallOnly_ArgmaxKNN` inside L3-1's comparator max.
- A grammaticality metric that scores real human text well above the generated output.
- A full inventory of discrete operations.
- A split that excludes every doc that has appeared in any earlier d45x val or test set.

All counter-probes were in-memory runs on test_sealed after the fact. The Schmitt and EMA parameters were tuned on val_dev only. I wrote no files; the only files created were the tool's own background logs in `/private/tmp`.
