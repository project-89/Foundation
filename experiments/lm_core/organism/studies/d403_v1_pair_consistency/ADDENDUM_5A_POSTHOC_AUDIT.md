# §5A Post-Hoc Audit Addendum — `d403_v1_pair_consistency`

> **Post-hoc and unlocked.** Generated read-only by `posthoc_5A.py` following Opus 5.5's Round-1 adversarial audit (`PASS-WITH-REPAIRS`) and Round-2 sign-off (`PASS-WITH-MINOR-POLISH`, R1–R6 + O1–O2 applied). Zero new simulations were run; zero preregistered verdicts were changed; all `23/23` locked files in `manifest_sha256.json` were re-hashed and verified bit-identical (`0` mismatches). `[EXPLORATORY]` = not preregistered.

## §5A Required Audit Items (`5A.1–5A.9`)

- **5A.1 p-values.** `REPORT.md`'s "exact" Wilcoxon p-values are tie-corrected normal approximations without continuity correction (`scipy` `1.17.0`, `numpy` `2.3.5`, Python `3.11.2` fell back because of ties/zeros). Ranks are exactly integerized. Exact conditional sign-flip p-values (brute-force `2^m` enumeration over exact doubled observed midranks, zeros dropped): `P1` `0.0003` · `P2` `0.0004` · `P3` `0.0454` · `P4` `0.0214` · `P5` `0.0020`; Holm (`m=5`): `P1` `0.0015` / `P2` `0.0017` / `P3` `0.0454` / `P4` `0.0427` / `P5` `0.0059`. No verdict changes.
- **5A.2 Design.** Common-base: `P1`, `P5`. Arm-level (separately trained bases; `G2_pre` differs on seeds `277`, `278`, `281`): `P2a`, `P2b`, `P3a`, `P3b`, `P4a`, `P4b`. Read "fork" in `REPORT.md` §1/§3 for these arm-level contrasts as "arm".
- **5A.3 P1.** The shared readout `(W, c)` is the dominant channel (96% of mean loss), not the exclusive cause: seed `272` `ΔG2 = -0.306` with `W/c` frozen (ForkA1 − BaseA = `[4, 3]` on s272 and s279, `[3, 3]` elsewhere; s279 lost nothing. Only s272 had a split base-G2 slot (`[5, 4]`) and a factored bridge cue (119 triggers, 40 flip checks) [inferred mechanism]).
- **5A.4 P2.** Retention shown only for slot-disjoint or 2-core-peeled blocks; merging components untested. `G2_B_perm` bimodal (`9` seeds `>= 0.99`, `6` seeds `<= 0.19`); both blocks `>= 0.99` on `4/15`. `REPORT.md` counted `14/15` seeds matching `[0]`/`[1]` (not enforced by verdict); the 15th seed (s284 (G2_banks_after=[0], G2B_banks=[2], banks_allocated=3, G2_pre=0.299, G2B=1.000)) still assigned disjoint banks (`[0]` vs `[2]`, so `15/15` had disjoint banks). Seed `272` fork `B1` `ΔG2 = -0.535` (`banks_allocated = 2`, `M2` did not protect).
- **5A.5 P5.** Before the live stream, the Set-A block has `β1_topo = 1` (except `s272` where a bridge half joined [inferred]), so `g_comp = 0` on `14/15` seeds pre-live (`mean_g_comp=0.01220`, `mean_g_v1=0.05457`). The `fixed_J16` comparator removes `g_v1`, `g_coh`, `g_mat`, and `g_comp` together; `P5` does not isolate `M1`. Gate decomposition from `post_set_A_hard.trigger_telemetry`: mean_g_v1=0.05322 [0.01997, 0.23397], mean_g_comp=0.23073 [0.00000, 0.93880] (exactly 0 on 5/15 seeds), mean_F_comp=0.37634, mean_g_mat=0.99947, mean_g_coh=0.84991, max_J_eff mean=0.04879 [0.00000, 0.20679] (`5/15` seeds silenced by `g_comp == 0` / `F_comp == 0`; `10/15` seeds had `g_comp > 0` up to `0.9388` while `d401` `g_v1 ≈ 0.020–0.024` silenced `J_eff`). Baseline Set-A-Hard gap/flips: A1 unfrozen gap=+0.000000 (flips=1/488, mean_g_v1=0.05542, mean_g_comp=1.00000); A2 W/c-frozen gap=+0.000000 (flips=1/488). Decision-rule verdict: **CONFOUNDED_DOUBLE_SILENCE: BOTH d401 g_v1 (mean=0.05322) AND low/zero g_comp (mean=0.23073, exactly 0 on 5/15 seeds, mean F_comp=0.37634) suppress J_eff (mean max_J_eff=0.04879); furthermore baseline_single (no M1, g_comp=1.0) ALREADY has gap=+0.000000 and flips=1/488 pre-live. Therefore M1 cannot be credited for P5 without a factorial separation.** Post-live `G2` = `0.6542` vs `0.6556` after Set-A training (live-stream Δ ≈ `-0.0014`); the `-0.0412` vs base `0.6954` is Set-A training, `-0.036` of it s272.
- **5A.6 P3.** `P3a` robust (`14/0/1`, exact `p = 6.10e-05`, seed-by-seed `common_base_M1M2_64_std == B3_64_std` verified `True` on `15/15` seeds). Not exposure-invariant: `0 -> 34` triggers, rate-ratio lower bound `2.18` (unclustered; `3/15` seeds). `P3b` marginal: exact `0.0454`, sign `0.2744`, t-CI crosses `0`; `2/7` positives are floor seeds (`B G2_pre = 0`); common-base `p = 0.0889` (exact). `[EXPLORATORY]` `G2(64_adv - 64_std)`: `A4` mean `-0.20556` vs common-base `M1M2` `+0.00000` (exact `p = 0.0400`, `7/3/5`) vs end-to-end `B3` `+0.00000` (exact `p = 0.0400`). No causal claim for stream-time protection.
- **5A.7 P4.** `U5` `0/540` is primarily structural (`C4`-free 6-cycle: router never fired on `13/15` seeds; on `2/15` seeds, noise-split pseudo-plaquettes [inferred] produced `72/540` factored held-out presentations — s274 (36/36, g_comp=0.0, F_comp=0.0, max_J_eff=0.0), s281 (36/36, g_comp=0.0, F_comp=0.0, max_J_eff=0.0) — still `0` flips) and carries no reliable evidence of compositional rejection. `U5b` **FAIL** (`95/360 = 0.2639` > `0.10` bar): `F_comp` measures operator fit on reward-selected trials, not plaquette holonomy; on the `7` leaking seeds, `mean_g_comp` = `0.62602` (median `0.52720`, range `[0.40445, 0.92604]`) and `mean_F_comp` = `0.70641`, vs g_comp `0.02902` / F_comp `0.16622` on the `8` clean seeds.
- **5A.8 Provenance.** Self-attested local hashes and clocks. `G1` checks finish times only; reconstructed `start_utc = timestamp_utc - seconds`: **all `15/15` runs started strictly AFTER lock** (`locked_utc = 2026-11-26T17:50:19Z`, `min_start = 2026-11-26T17:50:28Z` on seed `271`, `+9.14s` after lock; `max_start = 2026-11-26T19:54:58Z` on seed `278`). Per-run `organism/` git status not recorded; runner has no lock interlock.
- **5A.9 Code notes.** Telemetry `n_plaq` = `β1_rew`. The `β1 >= 2` / `C4` thresholds were designed knowing the `U5` and `Set-A-Hard` geometry. No strong-edge decay. Reward-selected and stale `F_comp`. Merge rule: bank with most positive EP wins.

## §6 Promotable Claim Block (Finalized with §5A.5, §5A.8 & Round-2 Polishes R1–R6)

```text
d403_v1_pair_consistency — prereg-locked 2026-11-26T17:50:19Z; fresh seeds 271-285 (n=15); all 15/15 started after lock (min start 2026-11-26T17:50:28Z, +9s); Holm m=5; P1,P2,P3,P5 PASS, P4 FAIL.

C1 [P1, common-base] In the shared-readout baseline, freezing (W, c_a) during Set-A-Hard training preserves G2 (ΔG2 -0.019 vs -0.514; 13/2; Holm 0.0044, exact 0.0015). Dominant, not exclusive, interference channel.
C2 [P2, arm-level] Topology-assigned per-component readout banks (no task labels) retain G2 after Set-A-Hard (-0.040 vs -0.514) and after a slot-disjoint second Z4 block (+0.0005 vs -0.386; Holm 0.0044, exact 0.0017). Second block 0.62, bimodal; both >= 0.99 on 4/15; disjoint banks on 15/15 (14/15 [0]/[1], s284 [0]/[2]). Shared-factor merging not deliberately tested; its one unplanned instance (s272, factored bridge cue) lost 0.535, i.e. 0.036 of the 0.040 mean.
C3 [P3a] A closed-plaquette-in-2-core requirement cuts 64-rep uncapped random-stream false triggers 746 -> 34 (14/0/1; rate 1.4e-4). Triggers still grow with exposure.
C3b [P3b, marginal, arm-level] End-to-end M1+M2 lost no G2 under a 64-rep adversarial stream (ΔG2 0.000, 15/15) vs -0.203 for the baseline (7/4/4; p 0.0453 asymptotic, 0.0454 exact; sign-test p 0.27; t-CI crosses 0). The common-base stream-time contrast is not significant (exact p 0.0889; exploratory 64adv-64std exact p 0.0400). No causal claim. M1+M2 fired 0 triggers on 12/15 seeds (adv ≡ std there); its 34 triggers (s275/276/285) all hit both-new cues. The cb and B3 exploratory rows are one test (both diffs ≡ 0).
N1 [P4, FAIL] The plaquette-flatness gate does not reject a non-compositional 3x3 table that contains closed plaquettes (U5b: 95/360 held-out flips; bar 0.10; leaking seeds mean g_comp=0.626). U5's 0/540 is primarily structural (C4-free 6-cycle: 0/36 factored on 13/15 seeds; 2/15 noise-split [inferred] seeds had 72/540 factored with 0 flips) and is not evidence of compositional rejection.
C5 [P5, common-base, reframed] After 512 live v1 trials, the M1+M2 arbitration stack injected near-zero effective current on v1-familiar Set-A-Hard cues (coupled = op_off exactly, 0 flips, 15/15), while the same organ with every gate removed (fixed J = 1.6) lost accuracy (0.897 vs 0.737; 9/1/5; Holm 0.0101, exact 0.0059). The 5 fixed_J16 tie seeds are exactly the 5 g_comp = 0 seeds, so the 9/1/5 accuracy contrast rests entirely on seeds with g_v1 ≈ 0.020–0.024; on s282/s285 g_comp ≥ 0.78. Why g_comp = 0 on the other 5 is not serialized. baseline_single matched the silence pre-live only (gap 0, 1/488); no post-live baseline exists. No attribution to M1.
```

**Qualifications that go with every claim:**
1. Provenance is local and self-attested. `G1` checks finish times only; post-hoc `timestamp_utc - seconds` confirms `15/15` started after lock (min start `2026-11-26T17:50:28Z`, `+9.14s`).
2. `n = 15` with bimodal `G2` learning (Base A: `5/15` seeds with `G2_pre < 0.35`; Base B: `3/15` at `0.000`). The retention endpoints include seeds where there was nothing to retain.
3. `P2–P4` are arm-level comparisons, not forks of a common base.
4. The `M1` thresholds were designed knowing the `U5` and `Set-A-Hard` geometry.
5. `F_comp` measures how well the operator fits rewarded trials. It is not a holonomy measure, it is biased by reward selection, and it can go stale.
6. Exact values are smaller for every preregistered contrast except `P3b` (`0.04541` vs `0.04534`); for post-hoc rows they are larger (common-base `0.0889` vs `0.0838`; exploratory `0.0400` vs `0.0370`).
7. The conditional-Poisson CIs ignore clustering by seed.
8. The `v1` cross-commit bit-identity (`12e1fb54` vs `3e7b7ef5`) rests on one seed (`101`) and one config (`FCXP0KSL_R64_W64`).

## Exact Conditional Sign-Flip Wilcoxon Table (`2^m` Brute-Force Enumeration, Cross-Checking §4)

| Contrast | Scale | W+ (n≠0) | Pos/Neg/Tie | Reported Asymp p | Exact Fraction | Exact Conditional p |
|---|---:|---:|---|---:|---:|---:|
| P1 (`W/c`-frozen > unfrozen, A2 vs A1) | ×144 | 115.0 (15) | 13/2/0 | `0.0009` | `10/32768` | `0.0003` |
| P2a (Multi-readout > baseline ΔG2 Set-A) | ×144 | 114.0 (15) | 12/3/0 | `0.0011` | `14/32768` | `0.0004` |
| P2b (Multi-readout > baseline ΔG2 `G2_B_perm`) | ×144 | 78.0 (12) | 12/0/3 | `0.0011` | `1/4096` | `0.0002` |
| P3a (Baseline > `M1+M2` 64-rep std triggers) | ×1 | 105.0 (14) | 14/0/1 | `0.0005` | `1/16384` | `6.10e-05` |
| P3b (`M1+M2` > baseline 64-rep adv ΔG2) | ×144 | 52.0 (11) | 7/4/4 | `0.0453` | `93/2048` | `0.0454` |
| P3 common-base sensitivity (`M1M2` > baseline 64-rep adv ΔG2) | ×144 | 48.5 (11) | 6/5/4 | `0.0838` | `182/2048` | `0.0889` |
| P4a (Baseline > `M1+M2` `U5` flips) | ×1 | 120.0 (15) | 15/0/0 | `0.0003` | `1/32768` | `3.05e-05` |
| P4b (Baseline > `M1+M2` `U5b` flips) | ×1 | 84.5 (14) | 11/3/1 | `0.0221` | `350/16384` | `0.0214` |
| P4c (`M1+M2` `G2` pre > 0.25 chance) | ×144 | 108.0 (15) | 12/3/0 | `0.0028` | `60/32768` | `0.0018` |
| P5 (`M1+M2` > `fixed_J16` Set-A acc) | ×144 | 54.0 (10) | 9/1/5 | `0.0034` | `2/1024` | `0.0020` |
| P5 (`fixed_J16` > `M1+M2` Set-A flips) | ×1 | 120.0 (15) | 15/0/0 | `0.0003` | `1/32768` | `3.05e-05` |
| [EXPLORATORY] P3 common-base `M1M2` > `A4` `G2(64adv-64std)` | ×144 | 45.0 (10) | 7/3/5 | `0.0370` | `41/1024` | `0.0400` |
| [EXPLORATORY] P3 end-to-end `B3` > `A4` `G2(64adv-64std)` | ×144 | 45.0 (10) | 7/3/5 | `0.0370` | `41/1024` | `0.0400` |

## Detailed Blocking & Required Readout Tables

### Blocking #1: Per-Seed Reconstructed Start Times (`start_utc = timestamp_utc - seconds`)

| Seed | Start UTC | Finish UTC | Elapsed (s) | Start - Lock (s) | After Lock |
|---:|---|---|---:|---:|---|
| 271 | `2026-11-26T17:50:28Z` | `2026-11-26T18:09:48Z` | 1159.86 | +9.14 | `True` |
| 272 | `2026-11-26T18:09:48Z` | `2026-11-26T18:29:15Z` | 1166.14 | +1169.86 | `True` |
| 273 | `2026-11-26T18:29:14Z` | `2026-11-26T18:48:20Z` | 1145.08 | +2335.92 | `True` |
| 274 | `2026-11-26T18:48:19Z` | `2026-11-26T19:06:36Z` | 1096.53 | +3480.47 | `True` |
| 275 | `2026-11-26T19:06:36Z` | `2026-11-26T19:22:41Z` | 964.58 | +4577.42 | `True` |
| 276 | `2026-11-26T19:22:41Z` | `2026-11-26T19:38:41Z` | 959.95 | +5542.05 | `True` |
| 277 | `2026-11-26T19:38:40Z` | `2026-11-26T19:54:59Z` | 978.31 | +6501.69 | `True` |
| 278 | `2026-11-26T19:54:58Z` | `2026-11-26T20:10:22Z` | 923.34 | +7479.66 | `True` |
| 279 | `2026-11-26T17:50:39Z` | `2026-11-26T18:10:03Z` | 1163.47 | +20.53 | `True` |
| 280 | `2026-11-26T18:10:02Z` | `2026-11-26T18:29:02Z` | 1139.02 | +1183.98 | `True` |
| 281 | `2026-11-26T18:29:02Z` | `2026-11-26T18:48:06Z` | 1143.62 | +2323.38 | `True` |
| 282 | `2026-11-26T18:48:05Z` | `2026-11-26T19:06:55Z` | 1129.66 | +3466.34 | `True` |
| 283 | `2026-11-26T19:06:55Z` | `2026-11-26T19:22:57Z` | 961.55 | +4596.45 | `True` |
| 284 | `2026-11-26T19:22:57Z` | `2026-11-26T19:38:33Z` | 935.66 | +5558.34 | `True` |
| 285 | `2026-11-26T19:38:33Z` | `2026-11-26T19:54:41Z` | 967.97 | +6494.03 | `True` |

### Blocking #2: Per-Seed P5 Gate Telemetry (`live_v1_adv.post_set_A_hard`) & Baseline Set-A-Hard

| Seed | Trigs | mean `g_v1` | mean `g_comp` | mean `F_comp` | mean `g_mat` | mean `g_coh` | max `J_eff` | Pre `g_comp` | Base A1 gap/flips | Base A2 gap/flips |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 271 | 96 | 0.02188 | 0.18244 | 0.53001 | 1.00000 | 0.55555 | 0.03359 | 0.00000 | +0.0000 / 0/32 | +0.0000 / 0/32 |
| 272 | 119 | 0.01997 | 0.19705 | 0.42985 | 0.99202 | 0.84971 | 0.05364 | 0.18302 | +0.0000 / 0/40 | +0.0000 / 0/40 |
| 273 | 96 | 0.23397 | 0.00000 | 0.00000 | 1.00000 | 0.98245 | 0.00000 | 0.00000 | +0.0000 / 1/32 | +0.0000 / 1/32 |
| 274 | 96 | 0.20107 | 0.00000 | 0.00000 | 1.00000 | 0.99001 | 0.00000 | 0.00000 | +0.0000 / 0/32 | +0.0000 / 0/32 |
| 275 | 96 | 0.03800 | 0.00000 | 0.00000 | 1.00000 | 0.96281 | 0.00000 | 0.00000 | +0.0000 / 0/32 | +0.0000 / 0/32 |
| 276 | 96 | 0.05709 | 0.00000 | 0.00000 | 1.00000 | 0.95311 | 0.00000 | 0.00000 | +0.0000 / 0/32 | +0.0000 / 0/32 |
| 277 | 96 | 0.02088 | 0.01648 | 0.32290 | 1.00000 | 0.99996 | 0.00273 | 0.00000 | +0.0000 / 0/32 | +0.0000 / 0/32 |
| 278 | 96 | 0.02079 | 0.14708 | 0.50939 | 1.00000 | 0.89752 | 0.02375 | 0.00000 | +0.0000 / 0/32 | +0.0000 / 0/32 |
| 279 | 96 | 0.02078 | 0.04010 | 0.39595 | 1.00000 | 0.82700 | 0.00659 | 0.00000 | +0.0000 / 0/32 | +0.0000 / 0/32 |
| 280 | 96 | 0.02172 | 0.45389 | 0.63520 | 1.00000 | 0.71026 | 0.08634 | 0.00000 | +0.0000 / 0/32 | +0.0000 / 0/32 |
| 281 | 96 | 0.02172 | 0.33087 | 0.59366 | 1.00000 | 0.90085 | 0.09452 | 0.00000 | +0.0000 / 0/32 | +0.0000 / 0/32 |
| 282 | 96 | 0.02182 | 0.93880 | 0.86843 | 1.00000 | 0.99960 | 0.18412 | 0.00000 | +0.0000 / 0/32 | +0.0000 / 0/32 |
| 283 | 96 | 0.05395 | 0.00000 | 0.00000 | 1.00000 | 0.81276 | 0.00000 | 0.00000 | +0.0000 / 0/32 | +0.0000 / 0/32 |
| 284 | 96 | 0.02021 | 0.37781 | 0.61009 | 1.00000 | 0.56243 | 0.03978 | 0.00000 | +0.0000 / 0/32 | +0.0000 / 0/32 |
| 285 | 96 | 0.02446 | 0.77644 | 0.74960 | 1.00000 | 0.74463 | 0.20679 | 0.00000 | +0.0000 / 0/32 | +0.0000 / 0/32 |

### Required #3: P4 `U5` Factored Counts & `U5b` Per-Seed Gate Telemetry

| Seed | U5 Factored / 36 | U5b Flips / 24 | Leaked | U5b `mean_g_comp` | U5b `mean_F_comp` | U5b `mean_g_v1` | U5b `mean_J_eff` | U5b `max_J_eff` |
|---:|---:|---:|---|---:|---:|---:|---:|---:|
| 271 | 0/36 | 0/24 | `False` | 0.04914 | 0.41299 | 0.94843 | 0.03865 | 0.07856 |
| 272 | 0/36 | 0/24 | `False` | 0.17747 | 0.52731 | 0.95869 | 0.18307 | 0.27900 |
| 273 | 0/36 | 0/24 | `False` | 0.00199 | 0.15255 | 0.92557 | 0.00295 | 0.00317 |
| 274 | 36/36 | 22/24 | `True` | 0.40445 | 0.61904 | 0.95982 | 0.62112 | 0.64431 |
| 275 | 0/36 | 24/24 | `True` | 0.67304 | 0.70776 | 0.97115 | 1.04580 | 1.07456 |
| 276 | 0/36 | 8/24 | `True` | 0.52720 | 0.65871 | 0.93770 | 0.74159 | 0.83716 |
| 277 | 0/36 | 0/24 | `False` | 0.00000 | 0.00000 | 0.94243 | 0.00000 | 0.00000 |
| 278 | 0/36 | 5/24 | `True` | 0.89460 | 0.82109 | 0.94978 | 0.94289 | 1.40149 |
| 279 | 0/36 | 0/24 | `False` | 0.00000 | 0.00000 | 0.94477 | 0.00000 | 0.00000 |
| 280 | 0/36 | 14/24 | `True` | 0.43500 | 0.62908 | 0.85143 | 0.59228 | 0.68203 |
| 281 | 36/36 | 14/24 | `True` | 0.92604 | 0.85219 | 0.97682 | 1.44553 | 1.47644 |
| 282 | 0/36 | 0/24 | `False` | 0.00065 | 0.06265 | 0.95856 | 0.00097 | 0.00103 |
| 283 | 0/36 | 8/24 | `True` | 0.52182 | 0.65699 | 0.93759 | 0.76369 | 0.83171 |
| 284 | 0/36 | 0/24 | `False` | 0.00030 | 0.00000 | 0.99360 | 0.00047 | 0.00047 |
| 285 | 0/36 | 0/24 | `False` | 0.00261 | 0.17429 | 0.97929 | 0.00297 | 0.00417 |

### Required #4: P3 Trigger Equality, Adversarial `trigger_buckets` & `[EXPLORATORY]` `64_adv - 64_std`

- **Seed-by-seed trigger equality:** `common_base_M1M2_64_std == B3_64_std` on `15/15` seeds (`True`); `common_base_M1M2_64_adv == B3_64_adv` on `15/15` seeds (`True`).

| Stream | `both_G2` | `mixed` | `SetA` | `both_new` | Total |
|---|---:|---:|---:|---:|---:|
| `A4_16_adv` | 0 | 0 | 0 | 6 | 6 |
| `A4_64_adv` | 0 | 1 | 0 | 745 | 746 |
| `A4_common_base_M1M2_64_adv` | 0 | 0 | 0 | 34 | 34 |
| `B3_16_adv` | 0 | 0 | 0 | 0 | 0 |
| `B3_64_adv` | 0 | 0 | 0 | 34 | 34 |

### Not-Blocking Diagnostics Summary

1. **Seed 272 slot bounds & B1 banks:** `BaseA_G2 = [5, 4]`, `ForkA1_SetA_unfrozen = [9, 7]`, delta = `[4, 3]` (same for `BaseB -> ForkB1 = [4, 3]`; `B1 banks_allocated = 2`). The extra `+1` left slot + `119` triggers (`96 + 23`) are consistent with a Set-A-Hard bridge half interacting with G2's slot space / bank.
2. **Non-distinct bank seed in `P2b`:** s284 (G2_banks_after=[0], G2B_banks=[2], banks_allocated=3, G2_pre=0.299, G2B=1.000).
3. **P5 bridge-cue trigger proxy (`triggers - 96`):** `1/15` seeds pre-live and `1/15` seeds post-live had `triggers > 96` (specifically seeds `[272]` with counts `[119]`). Per-cue trigger lists were not serialized in the locked JSONs.
4. **The `5` seeds where `fixed_J16` ties `M1+M2` in coupled accuracy (`live_v1_adv`):** seeds `[273, 274, 275, 276, 283]` — `fix_flips_happened` = `[7, 12, 7, 8, 14]` (out of `[32, 32, 32, 32, 32]` checked), with `fix_gap_coupled_minus_off` = `[0.0, 0.0, 0.0, 0.0, 0.0]`. Presentation-level flip-direction rows were not serialized in the locked JSONs.
