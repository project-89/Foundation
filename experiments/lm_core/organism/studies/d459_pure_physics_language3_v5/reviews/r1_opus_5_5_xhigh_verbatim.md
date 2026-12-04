# Referee R1: d459 (`d459_pure_physics_language3_v5`) and `living-mind v0.0.4-dev` @ `e84f0101`
*(Verbatim archive of `reviews/r1_opus_5_5_xhigh_raw.txt` from `claude-opus-5-5[1m]` `--effort xhigh`, strictly read-only.)*

**Verdict: `REQUEST_CHANGES`**

**Blockers: 2 | Majors: 2 | Minors: 12**

**LANGUAGE-3 is not met under d459's own stopping rule.** Custody, splits, statistics and reproducibility are all clean and reproduce exactly. But two gates failed, and three of the closure claims don't hold under live checks: L3-4 (d458 B2 / Neon M1), L3-3 (d458 M4), and L3-1 evaluator validity (d458 M2).

I wrote no files. All probes ran in memory, and the `living-mind` tree is still clean afterwards. A file `reviews/r1_opus_5_5_xhigh_raw.txt` already existed before this audit (timestamped 00:46); I did not open it.

---

## Verified clean (live, read-only)

- **Lock:**
  - 26/26 locked files match SHA-256 and size; the 5 binary cache SHAs match; the sealed test file `04605c6c…` matches both the lock and the manifest.
  - The three git HEADs (`e84f0101…`, `7360afc6…`, `72740286…`) all match.
  - The lock time (2026-12-04 00:18:37) is before the results (00:44:53).
  - `d459_corpus_tokens.npz` matches the locked manifest SHA (`15d31c54…`).
- **Splits:**
  - 0 of the 1,347 prior d457/d458 eval `doc_id`s appear; also 0 overlapping sources, 0 identical sentences, and 0 overlap between val and test.
  - I recomputed BPE 8-gram overlap independently, against 24.47M unique train and 6.05M unique ext 8-grams: 0 hits across all 5 evaluation split pairs.
  - Train and ext share 170,964 BPE 8-grams (2.8%). The prereg now scopes this correctly.
  - I did not recompute word 8-grams.
- **Statistics:**
  - All 6 exact Wilcoxon p-values and the Holm adjustments reproduce exactly.
  - All row means reproduce (0 mismatches), and 12/14 gates recompute as reported.
- **Spine:**
  - 28/28 tests pass under both `python3` and `python3 -O`. The tests use explicit `raise AssertionError`, so `-O` doesn't strip them.
  - The AST gate reports 0 violations, but only for `living_mind/` (see m9).
- **Determinism:** I re-ran seed 45911 live: `python3` and `python3 -O` both give `6d5853f8…aaf3`, matching `results_d459.json`.
- **Parameters:** 35,757,091 live + 100,770 discrete (`uni_cnt`, `is_cont_mask`, `pivot_ids`) = 35,857,861, which matches the npz.
- **Path leaks:** none (the only hit is the AST gate's own forbidden-string constant).

---

## Blockers

**B1 — L3-4 (d458 B2 / Neon M1) is not closed.** The "12D `SO(12)_self`" is three scalar integrators, and the gain is an ordering artifact.

- **Explicit claim being tested:** "zero OOD→Lure ordering trick" (`PREREGISTRATION_D459.md:18`). The stream still places 6 `OOD_burst` turns immediately before 12 `LURE_afterOOD` turns (`d459_probes.py:858-861`).
- **Per-regime breakdown (20 test seeds × 2 sessions):**
  - Full asserts on 25.0% of lures that come before any OOD (utility −0.500 per turn).
  - It asserts on only 7.1% of lures that follow the OOD burst (−0.142 per turn).
- **Reorder probe:** I kept the same 59 items and the registered comparator constants, and only moved the OOD burst after the second lure block.
  - Full drops from +0.1191 to **+0.0140**.
  - Full − best registered comparator becomes **−0.0441, 3/16/1**. My replay of the original order gives +0.0246, 15/4/1 (scramble excluded).
  - The reported shuffled control already shows the same direction: Full −0.0267 vs Val3D +0.0119 (`REPORT.md:45`). Shuffled_IID is a control that Full *loses* to, not a comparator it beats.
- **Geometry:**
  - `g_speak` reads only the norms of the three subspaces (`living_mind/thought_n2.py:238-257`); `self_trust` (line 246) is never used.
  - I applied a random norm-preserving SO(3)×SO(3)×SO(5) rotation every turn. `g_speak` changed by at most 1.5e-13 over 2,950 turns (25 seeds).
  - So the mechanism is three clipped leaky integrators with decays 0.68 / 0.92 / 0.75 (`thought_n2.py:173-175`). The other 8 directional degrees of freedom and `Q_sub` have no causal effect.
  - G13's SO(11) scramble mixes the three channels. It shows the channels are distinct, not that 12D geometry is needed.
- **Credit where due:** Full beats both val-tuned 1D EMAs. It also beats an abstention-EMA comparator I added and tuned on dev (ρ=0.95, th=0.20, gd=0.94): test 0.047, Full +0.072, 18/2/0.

**B2 — The preregistered stopping rule is not satisfied.**

- `PREREGISTRATION_D459.md:92` requires 6/6 primaries **and** 14/14 gates **and** parity **and** 0B/0M from both referees.
- The result is 12/14: G9 (`run_d459.py:489-495`) and G14 (`run_d459.py:511-514`) fail.
- This is an outcome, not misconduct. But no referee verdict can waive a failed preregistered gate.

---

## Majors

**M1 — L3-3 (d458 M4) is not closed.** The "matched noise" is not matched in information terms.

- `polarity_scalar` is exactly ±1 (`d459_voice.py:238`), and the Z2 path triggers at polarity < −0.15 (`d459_voice.py:576`).
- With σ_pol=0.35, the bit flips about 0.76% of the time on negated items and about 0.05% on affirmatives. Meanwhile each `v_seq` slot gets noise of norm 0.72, leaving cosine ≈0.81 to the clean vector (`d459_probes.py:706-717`).
- The justification at lines 713-714 compares per-coordinate σ, which is not the relevant signal-to-noise measure.
- **Zero-noise control reverses the sign:** Full_Z2 0.8250 vs No_Z2 0.8792, Δ −0.0542, 1/15/4 by seed.
- Accurate scope: "a nearly noise-free side-channel bit beats corrupted in-band storage; with clean storage, in-band negation wins."

**M2 — L3-1 / evaluator validity (d458 M2) is only partly closed.**

- **Weak comparators:**
  - Two of the four comparators still score exactly 0: `BlurredCap` 0.0000 (max 0.0004) and `Severed` 0.0000.
  - `OD_SlotDump` has a higher ordered F1 than C0 (0.714 vs 0.572) and a higher lemma F1 (0.877 vs 0.755). It loses only through the ×0.30 verbless / function-ratio rule (`d459_evaluators.py:517-518`).
  - d458 recommended adding `RecallOnly_ArgmaxKNN` to the comparator max. That wasn't done; with it included, L3-1 becomes **−0.0276, 1/15/4**.
- **The metric doesn't measure grammaticality:**
  - `gram_fid = 1.000` on 6/16 C0 gallery items, including word salad: "…for a response of an gains were also, and the stock of a losses."
  - Real human sentences get 0.30, e.g. "But we don't minimize the challenges of the near term." is flagged `verbless`.
  - On test human references the false-flag rates are: `verbless` 6.2%, `dbl_verb` 7.8%, `syntax_clash` 4.4%, `bpe_splice` 2.5%, `markup_leak` 1.9%.
  - `markup_leak` flags a parenthesis that opens in the prompt and closes in the continuation ("Stimson (born … 1967)").
  - `bpe_splice` misses gallery non-words: "Shectic", "alsoctic", "activityers".
- G14, the gate meant to validate this evaluator, failed.

---

## Minors

1. **G9 key renamed.** The key went from `…_ge_85pct` (`run_d457.py:447`, `run_d458.py:463`) to `…_ge_80pct` (`run_d459.py:489`), but the 0.85 threshold is unchanged. The label invites reading the miss as a pass.
2. **No milestone line in the report.** REPORT.md has no stopping-rule or milestone status; it should state "LANGUAGE-3: NOT MET (12/14)".
3. **Custody chronology.**
   - The locked `d459_probes.py` (00:17:21) is newer than `GALLERY_DEV_VAL.md` (00:16:51), the only completed val_dev artifact. So the dev numbers quoted in the prereg (Human ≈0.91, `PREREGISTRATION_D459.md:14`) aren't tied to the locked bytes.
   - The d458 and d459 study directories are untracked in foundation git.
   - The docstring at `run_d459.py:248` still says seeds "45801..45805".
4. **G14 threshold had almost no headroom.** The evaluator was hand-calibrated on val_dev (`d459_evaluators.py:497`), and dev Human scores 0.9057 (my replication) — 0.006 above the 0.90 bar.
5. **L3-4 comparator tuning.** The EMA optima sit on grid edges: ρ=0.90 and gd=0.94 at the grid maximum, th=0.01 at the minimum (`VAL_DEV_TUNING_LOG.json:55-75`). Val2D and Val3D are identical on every seed. There is still no per-seed oracle (d458 m4 carried over).
6. **L3-6 scoping.**
   - The EP update matches the delta rule: cosine 0.9994 with the error `y − h_free`.
   - The Zipf skew was added after d458's Hebbian win.
   - Ridge λ=0.5 was neither registered nor tuned. Against dev-best λ=5, EP − ridge is +0.0056, 15/5; EP is ahead for every λ from 0.01 to 10.
7. **L3-2 scoping.**
   - SD is 0 (C0 = 1.0 and best comparator = 0.8 on every seed), so the p-value reflects the design, not sampling.
   - The R2/R4 cues are synthetic blends (`d459_probes.py:412,484`), not "100% natural keys".
   - The Schmitt-kNN comparator is the per-seed best over a grid on test (`d459_probes.py:594-598`), not the registered (0.30, 0.45).
8. **Discrete-ops inventory still incomplete.** Missing: the phase-bin while-loop (`d459_voice.py:638-642`), the period-token schedule (661/664/698-700), the −1e9 continuation lock (625), the `pol_debt`/`step<=10` window (686), the hard `g_speak>=0.45` decision (`d459_probes.py:965`), and `sorted(lit_indices)` (`organism.py:549`).
9. **AST gate scope.** It skips selector checks on extra paths passed on the command line (`check_ast_invariants.py:126-131`), and its success message is hardcoded (143-146). Running it on the study directory therefore doesn't check study code.
10. **Gallery coverage.** The prereg promises "every" continuation (`PREREGISTRATION_D459.md:14`); the gallery holds 16 of 320 (`d459_probes.py:324`).
11. **Fresh-probe set.** The docstring claims coverage of "nowhere" and "haven't" (`d459_probes.py:83-85`), but neither is in the list. The worst-ranked words from d458 m8 (seldom, failed, nowhere, nor) are still absent. Score is 19/20 (miss: "rarely").
12. **Carried design issues.** The L3-5 design is still tailored to the mechanism (size-2 clean pairs vs size-4 noisy cliques under the ≥3 rule). S6 holds by construction (Argmax `min_cov` is exactly 0) and the report doesn't say so.

---

## d458 closure assessment

| Item | Status | Evidence |
|---|---|---|
| B1 (L3-2) | **Closed** (framing) | Schmitt-kNN at 1.000 parity is reported; residual issues in m7 |
| B2 / Neon M1 (L3-4) | **Not closed** | Blocker B1 above |
| M1 (L3-6) | **Closed** | EP beats Hebbian 20/0/0 (+0.0377) and ridge at every λ; scoping in m6 |
| M2 (L3-1) | **Partial** | Human calibration and scaffold penalty added; see Major M2 |
| M3 (S5 label) | **Closed** | S5 −0.0276, 1/15/4, labelled as a trade-off |
| M4 (L3-3) | **Not closed** | Major M1 |
| M5 (discrete ops) | **Partial** | Voice max-loop removed; seed lists and structural masks disclosed; see m8, m9 |
| M6 (split) | **Closed** | 0 overlap, verified live |
| M7 (prose scope) | **Closed** | Disclaimer present; abstention gives silence (`d459_voice.py:566-573`) |
| m1 | Superseded | psi dynamics replaced |
| m2, m5, m6, m9, m12 | **Closed** | |
| m3, m7, m8, m10 | Partial | m3, m11, m12 above |
| m4, m11 | Not closed | m5, m12 above |

---

## G9 / G14 determination

**`APPROVE_WITH_SCOPING` is not available for LANGUAGE-3.** The stopping rule is conjunctive, so scoping G9 and G14 as "calibration margins" would relax preregistered thresholds after the fact. Neither miss is a rounding artifact:

- **G9:**
  - On the full test pool (128 unseen-negation and 2,312 affirmative sentences), `unseen_bal` is **0.8397**, below the 0.8458 seed-sampled mean. The seed bootstrap 95% CI is [0.816, 0.874].
  - Affirmative specificity is about 0.80 on both splits, i.e. roughly 20% of affirmatives are misread as negated.
  - Passing the other G9 sub-criteria (probes 0.95, AUC 0.8226 > 0.7774) doesn't help, because the conditions are ANDed.
- **G14:**
  - The seed 95% CI is [0.860, 0.895], which excludes 0.90.
  - The cause is structural false positives in the evaluator, not luck. By domain, test PTB scores 0.787, while dev PTB scored 0.846.
  - The +0.2264 human–C0 separation passing doesn't rescue the absolute criterion.

**What is permissible:** freeze d459 as a custody-clean confirmatory record marked "LANGUAGE-3 NOT MET (12/14; G9, G14 FAIL)", with its passes reported as MEASURED at the scoped strength above.

**Claiming LANGUAGE-3 requires a fresh zero-overlap d460.** Re-running as-is would likely fail G14 again. d460 would need to preregister:
- Order-counterbalanced L3-4 streams (burst→lure and lure→burst) plus a matched 3-channel EMA comparator.
- Bit-error-matched (or zero-noise) L3-3 noise.
- `RecallOnly_ArgmaxKNN` inside the L3-1 comparator max.
- An evaluator validated on an independent human-calibration set, with headroom stated in advance.
- A plan for the Ear's ~20% affirmative false-negation rate, rather than a change to the 0.85 bar.

Any threshold set after seeing d459's test numbers must be disclosed as informed by them.
