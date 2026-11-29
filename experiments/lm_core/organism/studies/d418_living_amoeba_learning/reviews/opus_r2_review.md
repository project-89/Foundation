# Stage 4 Round 2 Audit: `d418_living_amoeba_learning`

**How this review was done:** Same conditions as Round 1. Plan mode was on and I had no shell or file tools, so I ran nothing and wrote nothing. That includes the plan file and `reviews/opus_r2_review.md`. Everything below comes from reading the bundle and redoing the arithmetic by hand.

I couldn't hash any files myself. The SHA-256 values come from your pasted receipts, and they match `PREREG_LOCK.json` and `audit_extract.json` value for value.

## Overall Verdict: `PASS_WITH_MINOR_NOTES`

All four Round 1 blocking findings are resolved. The locked files are unchanged according to the receipts, and no confirmatory number moved.

What remains are factual slips and loose wording in the new addendum and diagnostics, plus some provenance tidying. Three of the slips were copied from my own Round 1 text (notes 2, 4 and 5). None of them changes a verdict or the direction of a narrowed claim.

## Round 1 Blocking Findings Resolution Table

| # | Round 1 finding | Status | Evidence |
|---|---|---|---|
| 1 | Bessel sign error for κ > 18 | **RESOLVED** | The fixed function differs from the locked one by a single expression, `(odd2*odd2 - 4.0)`, which is correct A&S 9.7.1 with μ = 4 (I checked the first two terms, −3/(8κ) and −15/(128κ²)). The two diagnostic kernels match the locked code line for line, apart from κ logging and the patched/locked switch. The locked replay reproduces `results_d418.json` on 20/20 seeds. Homeostatic arms peak at κ = 6.88 with 0 of 52,000 calls unconverged. NoHomeostasis exceeds κ = 18 on 94.4% of calls, and the patched L4 contrast still holds (18/0/2, p = 2.10e-4). §2 discloses the defect, retracts the docstring claim and queues the fix for d419. See notes 1, 3 and 9. |
| 2 | Invariants reported as measurements | **RESOLVED** | §3 relabels all five, and each matches the code: (1) the color-permutation and uniform-init zeros are tautological when motor↔hidden = 0; (2) the C1 zeros are literals (the four from `ep_measure_contrast`, plus `max_c4_delta` in the audit), the audit runs an unused `in_c1_ep=True` path, and C1 purity is restated as structural; (3) `ep_grad_rel_err` was mislabeled, and the true errors are given (3.565e-3, 8.942e-4, 2.238e-4); (4) `fresh_files_present_at_lock` is hardcoded; (5) Hermiticity holds by construction. |
| 3a | Hand-coded steering, `bank_vecs[0]`, matched EP_Only control | **RESOLVED** | §4.1 retracts "100% learned" and "strictly driven by learned valences," and lists every hand-coded component from Round 1, including `bank_vecs[0]` = `goal_vector()`. I recomputed the matched EP_Only vs EP_Only_Shuffled control: +4.0145, 19/0/1, W⁻ = 1 → 4/2²⁰; precision 15/3/2, W⁻ = 7 → 38/2¹⁷. See notes 2 and 6. |
| 3b | `W_seq_c` ring | **RESOLVED** | §4.2 discloses that the ring is fixed and never updated, that it crosses banks Gold→Green→Red→Rim, that every arm has the same ring, and that production dynamics are not color-permutation-equivariant. See note 5 (the gain bound). |
| 3c | L4 bundle and hard projections | **RESOLVED** | §4.3 narrows the claim to "reward-baseline centering plus hard norm projections." It lists what the switch toggles, discloses that ‖elig_ep‖ is pinned at 4.050 and ‖body_C‖ sits at its cap, and describes NoHomeostasis as rail-bounded rather than unbounded. See note 4 (one wrong value, incomplete list). |
| 3d | L3 inversion is partial | **RESOLVED** | §4.4 gives: post-flip Red +0.0297 ± 0.056 (minimum −0.050); Green-vs-Red precision 0.640 ± 0.316, with 0.0 on seeds 41811 and 41815; net viability −1.10; Gold included in "overall" precision; `Frozen_PostFlip` chasing Green. All match `audit_extract.json`. |
| 3e | L2 ledger, 4.62×, secondary labels, attribution, N1, N2 | **RESOLVED** | All 20 rows of the ledger match `r1_audit_diagnostics.json`. Red totals of 54 and 31 give means of 2.70 and 1.55, and 0.30 − 0.4025 = −0.1025. The wall-stuck ratio is 4.6176×. S6–S8 are labeled exploratory, and the causal attribution is withdrawn. Seed 41811 at (0 Gold, 1 Red) settles the "0/20 zero-capture" claim. N1 (think/act gate) and N2 (routine-tick curl) are included. See note 10. |
| 3f | Bank-3 locality and tumbling | **RESOLVED** | §4.6 states that Bank-3 locality holds by construction and that tumbling has no ablation arm. |
| 4 | d414 reconciliation and N12 | **RESOLVED** | §5 lists both diffs and the untracked UI directory. The diagnostic reads the adapter at `HEAD` with `git show`, compares its SHA to the working tree, and runs 120 replay frames plus live HTTP and WebSocket snapshots through the `HEAD` version. Any failure raises, so the reported `True` is earned, though it is self-reported because the adapter isn't in the bundle. The N12 guards are present in code, and the probes return 403/400/400. The four `.py` files I can see have 0 bare asserts; the other six were clean in Round 1 and are hash-unchanged. See notes 7 and 8. |

**What I recomputed by hand:**
- **L4 patched mean:** the per-seed patched deltas sum to 119.73, so the mean is 5.9865.
- **L4 patched exact tests:** losses on seeds 41815 and 41822 have ranks 1 and 13, so W⁻ = 14. There are 110 subsets with sum ≤ 14, giving 220/2²⁰. The sign test gives 422/2²⁰.
- **EP_Only matched control:** the per-seed deltas sum to 80.29, mean 4.0145. Its one loss has rank 1, giving 4/2²⁰.
- **L4 locked replay:** for both arms it matches REPORT on max|E| and max‖body_C‖ to 5 decimals, not just on net viability.
- **EP_Only reproduction:** per-seed net viability and precision reproduce REPORT on 20/20 seeds, which validates the diagnostic's world and Lie setup.
- **κ ceiling:** κ = 171.43 = 24/0.14, where 24 = 16 motors × 0.25 × the amplitude rail of 6.

## New Notes (all minor, none blocking)

1. **The cause and scope of non-convergence are asserted, not measured.**
   - "(rail-clipped)" and "cannot reach an interior fixed point" are not measured; the diagnostic logs neither rail hits nor steps used.
   - Several NoHomeostasis seeds stall at residuals of only about 0.3 (41811: 0.295; 41814: 0.41; 41822: 0.32; 41826: 0.36). That fits an exhausted 160-step budget, since `inv_diag` ≈ 0.5/(3.3 + ‖C‖_F) ≈ 0.01 at ‖C‖_F ≈ 50. It fits non-convexity just as well.
   - "L1–L3 never approach κ = 18" and "100% of production EP calls" were measured only in L1 Intact and L4 Intact. The other arms are inferred from the per-bank cap. That inference is sound, but it should be labeled as inference.
   - The L1 Intact viability (+1.9960) in the §2.2 table is copied from REPORT. The diagnostic neither recomputes it nor checks that its L1 Intact run reproduces the locked one.

2. **"SR + E_plan supply ~+0.95" is untested and not significant.**
   - Intact beats EP_Only on 12/20 seeds.
   - By hand: W⁻ = 60 (two-sided p ≈ 0.10 by normal approximation), sign test p ≈ 0.50, paired t ≈ 1.73.
   - This came from my Round 1 N5 wording ("supply roughly half"), which was loose.
   - Suggested wording: "Intact exceeds EP_Only by +0.95 on average (12/20; exploratory, not significant)."

3. **The patched-L4 sentence picks the one statistic that improved.**
   - "Even higher win rate … confirming" is true only of the win count. The mean fell (6.55 → 5.99), the SD rose (4.23 → 4.96), and p rose about eightfold (2.67e-5 → 2.10e-4).
   - Individual seeds swing hard under the fix (41815: +11.76 → −0.05; 41822: −0.83 → −7.62), so the comparator arm behaves chaotically.
   - What the data support: "the L4 direction survives the fix."
   - State explicitly that about 95% of the comparator's EP calls are unconverged under either kernel, so L4 compares well-posed plasticity against ill-posed plasticity.

4. **The §4.3 toggle list has one wrong value and is incomplete.**
   - The W_ctx decay is `elig_w_decay`, 0.018 → 0, not 0.0015 → 0. The value 0.0015 appears nowhere in the code or the lock.
   - `use_homeostasis` also gates the e_ctx cap of 2.5 (which never binds in Intact; its max there is 0.48) and the per-tick w_r/M_sr decay of 0.003. My Round 1 "at least eight" list missed both.
   - The γ_e change applies only at credit time. Accumulation decays the trace by 0.90 in both arms, so the effective per-tick decay goes from 0.81 to 0.87.

5. **The `W_seq_c` gain bound is wrong.** The effective gain is 0.02 × 4 × g_roll × ctx_mod, which reaches 0.124 at the ctx_mod cap of 1.55. It is 0.08 only at ctx_mod = 1. My Round 1 figure was wrong and §4.2 copied it. §4.2 also reads as if the ring has four links. It has 16 (each register m drives m+1), of which 4 cross banks.

6. **"Hence all directional attraction/repulsion" (§4.1) is too broad.**
   - That holds for the body_C motor channel, which is the whole story in EP_Only. In Intact, E_plan also adds direction computed by the world, as the same paragraph says. Scope the sentence to the motor channel.
   - The matched control leaves W_ctx plasticity on in both arms, so it doesn't separate body_C from W_ctx. Avoid "body_C learning drives."

7. **The d414 attribution rests on assertion and file timestamps.**
   - "d418 made zero edits" is asserted, not shown. The CSS edit (16:45:46) postdates `__init__.py`'s mtime (16:42:03), and an mtime is not a creation time.
   - The host timezone matters. On PST, 16:42:03 local is 00:42:03Z, 4 min 42 s *after* the 00:37:21Z lock. The hash is unchanged, so no content changed, but the file would have been rewritten during the confirmatory window, and "d418 creation at 16:42:03" would be wrong.
   - Suggested wording: "attribution not established; both edits are display-only and outside the schema path."
   - Add that `d418_server.py` serves the working-tree `web/` directory, so the live UI includes both uncommitted edits. The `HEAD` check covers only the Python normalizer.

8. **Some artifacts now mix Round 1 and Round 2 runs.**
   - The diagnostic rewrites `observatory_verification.json` but updates only some keys. `ws_cmds_tested` still lists Round 1's 10 commands, and `server_exit_code` is still Round 1's −15.
   - The hardened server was re-tested on only 6 commands: `flip_entity`, `drop_distractor` and both ablation commands were not re-run.
   - The observatory block in `audit_extract.json` is now stale.
   - `REPORT_ADDENDUM.md` was rewritten in place rather than followed by a second addendum, so the first version now survives only in my Round 1 quotes. Keep it, or add a revision log.
   - "Bit-exact" overstates the check, which compared rounded summaries. That is strong evidence, but it is not a state hash.

9. **Some N12 issues remain, and the d419 plan needs a test.**
   - The 10 MB body limit is enforced only after `await request.body()` has buffered the whole request. Check `Content-Length` first.
   - `MAX_SEED` bounds the seed value, not the number of cached sessions. Each new seed still adds `.numba_cache` session files and costs a Lie-adaptation run; that needs an LRU or count cap.
   - The organism-only behavior of `set_manifold_mode` is still undocumented.
   - For d419: even fixed, the asymptotic branch is only about 9e-11 accurate just above κ = 18, so "~1e-15" stays false. Add a unit test over a κ grid up to about 200, crossing the branch switch, against `scipy.special.i0e`/`i1e`. Add a gradcheck case with κ > 18.

10. **L2 wording.**
    - "Simply spends more time traversing the interior" states the alternative explanation as fact; both explanations are untested.
    - The exact decomposition also relies on `n_nutrients = 0`. That holds per the ledger (every net viability equals 0.4G − 0.35R − 4.80), but §4.5 doesn't say it.
    - REPORT §1.2's "eliminate … trap" is retracted only through the blanket supersession notice. One explicit line would be clearer.

## To reach a clean PASS

- An errata section (§6) in the addendum covering notes 1–7 and 10.
- Re-run the 10 WebSocket commands, or record the Round 2 command list separately.
- Commit the study directory (N11), with your approval.
- These read-only checks, run from the study directory:

```
date +%z
stat -f "%SB | %Sm | %N" -t "%Y-%m-%dT%H:%M:%S%z" __init__.py PREREG_LOCK.json results_d418.json artifacts/*.json ../d414_resonant_amoeba_observatory/web/css/observatory.css ../d414_resonant_amoeba_observatory/web/js/app.js
git log --oneline --since=2026-11-27 -- ../d414_resonant_amoeba_observatory
grep -rn "4.0 - odd2" ../d419_resonant_maze_navigation
```
