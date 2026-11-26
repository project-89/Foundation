# d403 Round-2 sign-off: **PASS-WITH-MINOR-POLISH**

I worked only from the material you pasted, as you asked: no tools, no files written, no plan file. I recomputed every number below by hand from the per-seed JSON. The labels mean the same as in Round 1: **[verified]** is checked against the pasted data, **[derived]** follows from the code or design, **[inferred]** is a hypothesis.

**Bottom line**
- Both Blocking reads clear, and every number in §6 checks out.
- No preregistered verdict, p-value or Holm decision changes.
- What's left is wording:
  - Three factual slips. Two of them come from my own Round-1 text.
  - Three places in the claim block where the per-seed data say something sharper than the pooled summary.
- Every fix uses numbers already in `posthoc_5A_results.json`. No Round 3 is needed.

## 1. Were the reads done faithfully?

| Read | Done? | Result | Against my R1 expectation |
|---|---|---|---|
| #1 Start times | Yes | 15/15 started after the lock. Earliest is s271 at +9.14 s, then s279 at +20.53 s. | As hoped |
| #2 P5 gates and baseline | Yes, at the exact paths | Both g_v1 and g_comp suppress the current. Baseline before the live stream: gap 0, 1/488 flips. | Fell between my three outcomes, so the added CONFOUNDED branch is legitimate |
| #3 P4 | Yes | U5: 72/540 held-out presentations factored, on s274 and s281, with 0 flips. U5b leaking seeds: mean g_comp 0.626. | I predicted 0/540 and "g_comp near 1". Both were partly wrong, and the addendum reports this honestly. |
| #4 P3 | Yes | Common-base triggers equal B3's on 15/15 seeds, for both the standard and adversarial streams. Buckets and the exploratory test done. | As expected |
| Non-blocking | 4/4 attempted | Per-cue triggers and flip direction weren't saved in the run files. The addendum says so. | — |

**Start-time robustness**
- The stamps are truncated to whole seconds, so the worst-case margin is about +8.1 s.
- `seconds` covers the timed region, not interpreter launch.
- The runs form two back-to-back worker chains (271→278 and 279→285), which fits a single launch after the lock.
- Given the matching hashes, none of this is material.

## 2. Does the addendum match the telemetry?

**Numerically, yes.** I re-derived:
- **P5 after the live stream:**
  - Means: g_v1 0.05322, g_comp 0.23073, F_comp 0.37634, max_J_eff 0.04879.
  - g_comp = 0 on 273, 274, 275, 276 and 283.
- **P5 before the live stream:** g_comp = 0 on 14/15 seeds (s272: 0.183).
- **Baseline:** A1 and A2 both have gap 0 and 1/488 flips (the flip is on s273).
- **U5b:**
  - 95 of 360 held-out presentations flipped (0.2639). The leaking seeds are {274, 275, 276, 278, 280, 281, 283}.
  - On those seeds, g_comp mean 0.62602 (median 0.5272) and F_comp mean 0.70641. On the clean seeds, g_comp mean 0.02902.
- **P3:**
  - Triggers: 746 for the baseline vs 34 for M1+M2. The buckets add up.
  - A4 baseline: mean G2(64-rep adversarial − 64-rep standard) = −0.205556.
- **Exact enumerations by hand:**
  - Exploratory test: 41/1024.
  - Common-base sensitivity: 182/2048.
  - Sign test: 562/2048 = 0.2744.
  - P4b = 350/16384 and P4c = 60/32768 confirm my Round-1 hand calculations.
- **Holm on the exact p-values:** 0.00153 / 0.00171 / 0.04541 / 0.04272 / 0.00586.
- **Claim-block means:**
  - C1: −0.0194.
  - C2: −0.0398.
  - C5: M1+M2 accuracy 0.8968.

**The gates multiply as assumed.** 1.6 · g_v1 · g_comp · g_coh reproduces each seed's mean J_eff (for example s285: 0.0226 predicted vs 0.0241 reported).

**Two things the data show that the addendum doesn't say:**

1. **The 5 seeds where the fixed_J16 fork ties M1+M2 are exactly the 5 seeds with g_comp = 0** [verified].
   - **Where the P5 signal sits.** The preregistered P5 accuracy contrast (9/1/5) therefore rests entirely on the 10 seeds where g_comp > 0 and g_v1 is 0.0200–0.0245.
   - **The M1 gate was open on two of them.** On s282 (g_comp 0.939) and s285 (0.776), M1 let most of the current through, and only g_v1 kept it out.
   - **M1's hard zeros didn't matter for accuracy.** On the seeds where M1 output exactly 0, fixed_J16 left accuracy unchanged anyway (7–14 flips, gap 0).
   - **A further coincidence.** The same 5 seeds are the ones where v1 missed 1 of the 6 Set-A-Hard cues before the live stream (accuracy 0.8333 = 120/144).
   - **Possible cause** [inferred]: a block edge that was never learned never matures, so there is no closed mature plaquette.

   All of this strengthens "no credit to M1".

2. **The baseline's adversarial damage involves no G2 cue.**
   - 745 of A4's 746 triggers are on cues where both halves are new; 1 is mixed and none are on G2 halves.
   - Yet A4 loses 0.206 of G2 relative to its own standard stream.
   - So the damage must travel through the shared readout (W, c), the channel C1 identified.
   - This is arm-level corroboration, not new evidence.

**CONFOUNDED_DOUBLE_SILENCE** is faithful as a pooled reading.
- The cutoffs (0.10 / 0.25 / 0.50) are constants chosen in the script after the data existed. Mean g_comp (0.2307) sits just under 0.25.
- But every branch the data can reach gives the same answer: no M1 credit. The only branch that would credit M1 needs mean g_v1 ≥ 0.25, and the observed value is 0.053. The verdict is robust.

**The U5 detail on 2/15 seeds** has the right numbers.
- "Noise-split pseudo-plaquettes" is my Round-1 hypothesis, not an observation: the slot graph wasn't saved.
- Those two seeds are weak evidence that the gate does close when the router fires (n = 2, cause unknown).

## 3. Remaining errors and overclaims

None of these blocks promotion. In order of weight:

1. **The post-live G2 drop uses the wrong reference.** This is my Round-1 error, inherited by the addendum.
   - 0.6954 is Base B's G2 before Set-A training: it equals the mean of B3_64adv, which matches G2_pre on all 15 seeds.
   - After Set-A training, B1's G2 is 0.6954 − 0.0398 = 0.6556.
   - So the live stream's own change is about −0.0014, roughly 3 presentations out of 2,160.
   - The −0.041 is Set-A training, and 0.036 of it is seed 272.
   - The 0.6954 / 0.6542 values are also typed into the script rather than read from the JSON.
2. **Qualification 6 is wrong for the post-hoc rows.** This is my Round-1 wording. The exact p-values are *larger* there:
   - common-base sensitivity: 0.0889 vs 0.0838;
   - exploratory: 0.0400 vs 0.0370.
3. **The seed-272 slot story.**
   - **The claimed signature isn't unique.** 5A.3 says "[3, 3] on clean non-absorbing seeds", but s279 is also [4, 3] and lost nothing (96 triggers, g_comp 0).
   - **My Round-1 mechanism had the wrong direction.** An extra slot is the opposite of a half being absorbed.
   - **What actually sets s272 apart:**
     - its base G2 already had a split left half ([5, 4]);
     - one bridge cue became factored (119 triggers, 40 flip checks). Set-A-Hard has 6 cues and 4 are block cues, so the fifth factored cue must be a bridge [derived].
   - **Wording fix.** Non-blocking diagnostic #1 says the data "confirm" an interaction with G2's slots. It should say they are "consistent with" one.
4. **C2 doesn't say that seed 272 is the merge case.**
   - s272 accounts for −0.036 of the −0.040 mean loss.
   - "Shared-factor merging untested" is true only in the sense that it wasn't tested deliberately. Its one unplanned instance failed, and did worse than freezing W/c (−0.535 vs −0.306).
5. **C3b's "15/15 lost no G2" mostly restates P3a.**
   - **Most seeds never saw an adversarial write.** M1+M2 fired 0 triggers on 12/15 seeds, and adversarial and standard G2 are identical there.
   - **The few writes went elsewhere.** On the three seeds with triggers (275, 276, 285; 34 triggers in total), every trigger was on a both-new cue.
   - **The two exploratory rows are one test.** The common-base and B3 differences are both exactly 0 on all 15 seeds, so the two p = 0.0400 rows are a single test of A4's own loss, not two results.
6. **C5's "structural/low g_comp" asserts a cause that wasn't saved.**
   - By my Round-1 derivation, β1_topo is 3 after the live stream.
   - So the g_comp = 0 on those 5 seeds may come from an immature or zero-fit block edge rather than shape.
7. **Minor issues.**
   - **An ambiguous number in 5A.7.** "vs 0.02902" is the clean seeds' g_comp, but it sits right after F_comp. The clean F_comp is 0.16622.
   - **N1 per seed.** The gate leaks on 7/15 seeds and is nearly closed on 8/15.
   - **"Zero hardcoded values" is false.** The script comment says this, but about 20 literals were transcribed by hand, and items 1 and 3 above are among them.

**My own Round-1 errors, for the record:**
- I wrote "distinct banks 14/15". It's 15/15, and the addendum correctly fixed this.
- U5 factored count (predicted 0/540).
- U5b g_comp (predicted near 1).
- Items 1, 2 and 3 above.

## 4. Verdict and exact fixes

Make these edits in the string templates of `posthoc_5A.py` and regenerate, so the addendum stays generated by the script. Where possible, compute the numbers instead of typing them. Read 0.6542 from its JSON field.

**Required:**
- **R1 (5A.5, last sentence).** Replace with:
  > Post-live `G2` = `0.6542` vs `0.6556` after Set-A training (live-stream Δ ≈ `−0.0014`); the `−0.0412` vs base `0.6954` is Set-A training, `−0.036` of it s272.
- **R2 (Qualification 6).** Replace with:
  > Exact values are smaller for every preregistered contrast except `P3b` (`0.04541` vs `0.04534`); for post-hoc rows they are larger (common-base `0.0889` vs `0.0838`; exploratory `0.0400` vs `0.0370`).
- **R3 (5A.3, the parenthetical).** Replace with:
  > (ForkA1 − BaseA = `[4, 3]` on s272 and s279, `[3, 3]` elsewhere; s279 lost nothing. Only s272 had a split base-G2 slot (`[5, 4]`) and a factored bridge cue (119 triggers, 40 flip checks) [inferred mechanism].)

  In diagnostic #1, change "confirm" to "are consistent with".
- **R4 (C2).** Replace "Shared-factor merging untested." with:
  > Shared-factor merging not deliberately tested; its one unplanned instance (s272, factored bridge cue) lost 0.535, i.e. 0.036 of the 0.040 mean.
- **R5 (C3b, append).** Add:
  > M1+M2 fired 0 triggers on 12/15 seeds (adv ≡ std there); its 34 triggers (s275/276/285) all hit both-new cues. The cb and B3 exploratory rows are one test (both diffs ≡ 0).
- **R6 (C5).** Replace everything from "Gate telemetry" to the end with:
  > The 5 fixed_J16 tie seeds are exactly the 5 g_comp = 0 seeds, so the 9/1/5 accuracy contrast rests entirely on seeds with g_v1 ≈ 0.020–0.024; on s282/s285 g_comp ≥ 0.78. Why g_comp = 0 on the other 5 is not serialized. baseline_single matched the silence pre-live only (gap 0, 1/488); no post-live baseline exists. No attribution to M1.

**Optional:**
- **O1 (5A.7).** Change "vs `0.02902`" to "vs g_comp `0.02902` / F_comp `0.16622`". Tag "noise-split pseudo-plaquettes" and "where a bridge half joined" as [inferred].
- **O2 (script comment).** Change "zero hardcoded values" to "computed fields + values transcribed from REPORT.md / R1".

**Check after regenerating:**
- The manifest still verifies 23/23.
- The six revised passages appear in the addendum.
- Nothing in §5A.1 or the exact-test table changes.

That's a diff check, not a review, so no Round 3.

**For the Round-2 lock (exploratory; keep it out of the claims).** On the 9 seeds where the A4 baseline learned G2 (64-rep standard G2 ≥ 0.9), its adversarial loss is 6/0/3 (exact one-sided p = 1/64). That's the P3b′ design, so use it for the power calculation.