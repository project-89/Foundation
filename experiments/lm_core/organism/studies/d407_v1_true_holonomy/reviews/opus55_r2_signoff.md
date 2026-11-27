# Round-2 Narrow Sign-Off: `d407_v1_true_holonomy`

**Scope.** I ran no tools. I recomputed every number below from the `posthoc_5A_results.json` you pasted. Facts about files on disk (23/23 SHAs, git diffs, the `-O` match) come from the script's own output, and I accept them on that basis. The key ones are enforced in code by `_require`: the manifest is checked before and after the write, and the run fails on any `.py` or `organism/` diff.

---

## 0. Verdict: **PASS-WITH-MINOR-POLISH**

- A1 and A2 are both closed.
- Every number I checked reproduces except one, and that one is my own Round-1 error.
- Five text fixes are needed (P1–P5, exact wording in §3):
  - two are in the claim section;
  - three correct sentences in the exploratory sections that claim more than the data show.
- None of them needs a new analysis or a Round 3. Make the edits in `posthoc_5A.py` and regenerate, so the script and the addendum stay consistent.

---

## 1. Blocking items

### A1 (HEAD drift): CLOSED
- **The deciding evidence is in each run.** All 15 run JSONs record:
  - `git_head = c51950498…`, which is the lock HEAD;
  - a clean `organism/` status;
  - the locked `v1_core_tree_sha256`;
  - `sys_flags_optimize = 0`.

  So every run executed on the locked commit. The move to `0b4a46d5` happened only at report time.
- **What the drift contains:**
  - 2 commits touching 10 files: 3 `.lean`, 3 formal-map files under `reconciliation/`, and 4 `generated/` views;
  - 0 `.py` files and 0 files under `organism/`. A `_require` enforces this.
- **The timeline is consistent.** There were two workers, and each start equals the previous run's finish. Durations match the `seconds` field (for example s293: 05:47:09 → 06:09:36 = 1347 s). The last start was 05:47:09.
- **Lock anchor and `-O`.** The lock is disclosed honestly as self-attested, and the `-O` claim is now correctly limited in scope. Both are acceptable as disclosed.
- **Residual, not blocking (for d408):**
  - gitignored `fast_lattice` build artifacts are still outside the tree hash;
  - run JSONs still don't embed the lock SHA.

  The 13-second gap between the lock and the first seed makes a rebuild in between implausible.

### A2 (§9 claim block): CLOSED, subject to P1
- **Diffed against my §9:**
  - all three renames are applied;
  - C1, C3, C4 and the not-promotable list match;
  - the C3 |Δ| addition is correct: 0.069444/15 = 0.00463, non-zero only on 291, 293 and 297.
- **C2 re-verified seed by seed:**
  - H3a: B +0.0213, D −0.3505;
  - H3b: B +0.0431;
  - B's new-table accuracy (`SH_acc`): 4.1528/15 = 0.277;
  - G2_pre = 0 in 6/15 seeds (288, 289, 290, 294, 297, 298).
- **One error, which is mine.** The post-hoc clause says "0 (5/6) or −1/144 (1/6)… for each test".
  - The s286 H3b value is −0.013889, which is **−2/144**, not −1/144.
  - The 5/6 split applies only to H3b. In H3a, all 6/6 deltas are zero.
  - The value came from my R1 §4 ("one −1/144"), and the addendum carried it over.
- **One hygiene gap.** The matched-subset retention result is reported without the matched-subset plasticity result. On the same 6 seeds, accuracy on the new G2_B_shared table was **0.193 (B) vs 0.500 (D)**. A retention win that comes with less new learning has to be stated alongside it.

---

## 2. Exploratory tabulations

| Item | Arithmetic | Claim hygiene |
|---|---|---|
| A3 | ✓ (U5c_B: phasor 11.139/15 = 0.7426, 4 seeds < 0.65; g_sep < 0.10 on 10; H 1.957/15 = 0.1305. D flips: 80 = 11+20+21+12+16 and 23 = 14+9) | Fine; the attribution sentence is imprecise (O1) |
| A4 | ✓. g_hol = σ((H−0.65)/0.08)·g_sep reproduces 14/15 logged g_hol; s290 logs a hard 0 | "This also explains…" claims too much → **P3** |
| A5/D4 | ✓ (p = 1/64 for both tests; D means −0.6609 and −0.8113; D4 never fired; settled ↔ distinct matches 12 ↔ 12) | "6 of those 12… decertified" is wrong → **P3** |
| A6 | ✓ (the both_G2 trigger is in s290; s286 numbers check) | Weighs the wrong cause → **P4** |
| A8 | ✓ (23 triggers in each of 4 streams, 0/23 flips; J_eff > 1e-4 in 1 seed only, CB-adv s286 at 6.4e-4; drift figures) | Fine |
| A10 | Matches my R1 list | D7 wording is garbled → **P5** |

### A3: U5b/U5c telemetry
- **It answers my R1 question.** `cancel_min = 1` on all 15 U5c seeds, so cancellation never closed U5c.
- **It supplies the denominator I asked for.** U5b and U5c were routed 720/720 in both arms. Flips were 0/720 for M1' vs 103/720 for the comparator.
- **But several closers were active at once.** The binding factor per seed:
  - purity·live_fit ≈ 0, with phasor ≥ 0.65: 9/15 seeds;
  - phasor ≤ 0.30: 3 seeds (294, 298, 300);
  - g_sep alone: s289, where H = 0.840 is above the open threshold (0.915 × 0.078 = 0.071, matching the log);
  - a mix: 292 and 293.
- So the phasor term still has no confirmatory support, consistent with the not-promotable list.

### A4: G2 root cause (the most informative new result)
- **It overturns my R1 guess.** On all 9 exact-rule-match seeds, purity·live_fit ≥ 0.872. So the `live_fit` EMA mechanism I proposed is not the limiting term. On s288, s293 and s298 the limiting term is **phasor** (0.083, 0.664, 0.532).
- **Gate value tracks G2 accuracy monotonically** across the 9 exact-rule seeds:

  | g_hol | 0.0007 | 0.057 | 0.363 | 0.530 | ≥ 0.895 |
  |---|---|---|---|---|---|
  | G2 accuracy | 0 | 0 | 0.431 | 0.986 | 1.0 |

- **The factorial cells confirm it within the same organism** (the addendum didn't use this). On s288, s293 and s298:
  - the cells without the holonomy gate (F2 and F4) give G2 = **1.000**;
  - F3 gives 0.007 / 0.569 / 0.007, and F1 gives 0.007 / 0.493 / 0.007.
  - So the gate, not the learned weights, suppressed G2.
  - Caveat: the cells are forks taken after the live stream, so this assumes the stream doesn't move bank 0.
- **How to record it.** This is evidence that the phasor term falsely rejects correctly learned tables. It is negative and exploratory: fine to record, but keep it out of the promotable block.
- **The geometric mechanism is correctly labelled `[inferred]`.** `min_gap_deg` tracks phasor across the exact-rule seeds, except s288 (59.9° → 0.083).
- **Where it claims too much.** The phasor story accounts for only 3 of the 6 sealed-but-unlearned seeds:
  - s294 ends at H = 0 on a non-additive table;
  - s291 (H 0.771, g_hol 0.502) and s295 (H 0.954, g_hol 0.706) stayed sealed and still partly or fully certified on `non_additive_or_degenerate` tables, with G2 of 0.181 and 0.167.
  - That is certification of a wrong table, which is the opposite failure from over-attenuation.

### A5: H3 matched subset and the D4 fix
- D's G2_pre is ≥ 0.993 on all 6 matched seeds, which closes the condition I left open in R1.
- The D4 empty-set loophole never fired.
- **It resolves my R1 puzzle:** the seal latch persisted while H fell afterwards.
- **The parenthetical is wrong.** End-of-G2 H_hol across the 12 sealed banks:
  - ≥ 0.80 on 6: 287, 292, 295, 296, 299, 300;
  - 0.65–0.80 on 2: 286, 291;
  - < 0.65 on 4: 288, 293, 294, 298.

  If "decertified" means H < 0.80, the six are {286, 288, 291, 293, 294, 298}. That set includes the learned s286 and excludes the unlearned s295.

### A6: H4 root cause
- **It refutes my R1 hypothesis.** The only both_G2 trigger is in s290, which is not in the learned subset.
- **The addendum's own table weakens its preferred cause.**
  - The common-base (CB) arm allocated 1 bank in all 15 seeds, including the three seeds with triggers (286, 290, 291).
  - The B5 arm allocated 2 banks on those same three seeds.
  - That includes s290, where B5's bank 0 was also unsealed.
- So an unsealed bank does not by itself force the merge. The more specific candidate is D1, the bank-0 merge bug at the CB mode switch. Neither cause is verified, and both are correctly excluded from promotion.
- "Exact same 5 triggers" overstates what we know. Step indices weren't serialized, so only the count (5) is known to match.

### A8 (optional note, O3)
In CB s286, the 5 new-cue triggers were merged into bank 0 and inherited its gate (mean g_comp 0.53 on the standard stream, 0.60 on the adversarial). J_eff stayed ≈ 0 only because the full_local bundle closed them. That is a concrete instance of D8 (bank-wide minimum) and another reason not to claim M1' selectivity.

---

## 3. Required polish (exact text)

**P1. §5A.2, C2 post-hoc clause.** Replace with:
> *Post-hoc, exploratory:* in the 6 seeds where both arms had `G2_pre ≥ 0.9`, the M1'+M2' arm's ΔG2 was 0 in 6/6 (`G2_B_shared`) and 5/6 (`SetA_bridge2`; s286 −2/144), vs comparator loss in 6/6 for each test (`p = 1/64` each). On the same seeds its `G2_B_shared` accuracy was 0.193 vs 0.500 (learned in 1/6 vs 2/6).

**P2. §5A.2, F3 paragraph.**
- Retitle it: **"Within-organism differential gating (exploratory, outcome-selected; not selectivity evidence)"**.
- Replace the sentence that starts "Because F3 has g_v1 = 1…" with:
> This is consistent with Bank 0's gate staying open through Set-A-Hard and the live stream while Bank 1's stayed closed. It does not test selectivity: the seeds were selected on `G2_pre ≥ 0.90`, which is itself the open-gate signature (end-of-G2 `g_hol` 0.53–0.97), and Bank 1 closed structurally (cancellation/β1; C1 scope).

**P3. §5A.4, last sentence.** Replace with:
> Phasor-limited decertification accounts for 3 of the 6 sealed-but-unlearned seeds (288, 293, 298). s294 ends at `H_hol = 0` on a non-additive table; s291 (`H 0.771`) and s295 (`H 0.954`) stay partly or fully certified on `non_additive_or_degenerate` tables (G2 0.181/0.167). Sealing certifies internal consistency, not correctness.

**P3 (continued). §5A.5 parenthetical.** Replace with:
> (the seal latch persisted on all 12; end-of-G2 `H_hol` ≥ 0.80 on 287/292/295/296/299/300, 0.65–0.80 on 286/291, < 0.65 on 288/293/294/298)

**P4. §5A.6.**
- Change "the exact same 5 `both_new` triggers" to "the same count (5) of `both_new` triggers".
- Replace the final "Thus…" sentence with:
> Thus s286's collapse was not caused by a `both_G2` trigger. CB allocated 1 bank in 15/15 seeds, including all three triggered seeds, whereas B5 allocated 2 on those seeds, including s290 where its bank 0 was also unsealed. Unsealed status alone does not force the merge; `D1` is the more specific candidate. Both remain unverified.

**P5. D7.** Replace with:
> Sealing is topological only: `ep_update` never checks `bank_settled[bk]` before writing, so a sealed bank's W, C, U, R and pair statistics stay fully plastic.

**Applying and checking.**
1. Edit the hard-coded strings in `posthoc_5A.py`.
2. Re-run it.
3. Confirm the manifest still checks 23/23.
4. Confirm `python3` vs `python3 -O` still gives `MATCH=YES`.
5. Confirm the addendum no longer contains "1/144".

You can certify this yourselves; no Round 3 is needed.

---

## 4. Optional (not blocking)
- **O1. A3.** Add the binding-factor counts per seed from §2.
- **O2. Two new defect-register rows:**
  - **D11 (HIGH):** `phasor_hol_min` falsely rejects correctly learned tables (288, 293, 298: phasor 0.08–0.66 with cancellation = 1 and purity·live_fit ≥ 0.87; F2/F4 recover G2 = 1.000 there). Inferred cause: the term tests whether the learned target phasors are uniformly spaced (Z₄→U(1)), not whether the table is additive.
  - **D12 (MEDIUM):** the seal latch can't be undone, but the certificate it rests on keeps changing. 4 of 12 sealed banks end with H < 0.65, and s295 stays certified on a non-additive table.
- **O3.** Record the CB s286 g_comp = 0.53/0.60 observation from §2 as a D8 instance.
- **O4.** C2 says new-table accuracy was "near chance (0.277)". That wording is mine, and it hides a split: the arm learned the table (≥ 0.99) in 4/15 seeds and scored ≤ 0.16 in 11/15.
- **O5.** The script comment "All numbers computed from disk!" is not accurate. Hand-typed prose is exactly where P1's error came from. Add `_require` checks for those numbers, or reword the comment.
- **O6. For d408:**
  - embed the lock SHA and the `fast_lattice` artifact hash in every run JSON;
  - commit the lock before seed 1.

---

## 5. Final verdict

**PASS-WITH-MINOR-POLISH.** Once P1–P5 are applied, d407 is cleared for promotion to Foundation with the §9 restricted claim block, as amended by P1. The promoted claims are:

- **C1:** the comp gate closes under fixed arbitration, on a block that violates cancellation.
- **C2:** arm-level retention, now stated together with its plasticity cost.
- **C3:** a router effect.
- **C4:** H1 and H4 FAIL.

The not-promotable list is unchanged.

The addendum also adds a new exploratory record, not promotable: the phasor term falsely rejects correctly learned tables (3 of 9 exact-rule seeds), and seals can certify wrong tables (s295). That points d408 directly at the D10 positive controls and the per-factor ablations of H_hol.