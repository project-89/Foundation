# d403 audit (`d403_v1_pair_consistency`): PASS-WITH-REPAIRS

I worked only from the material you pasted. This session gave me no file, shell or plan-mode tools, so I couldn't open `runs/*.json`, run anything, or write the plan file. I recomputed every number by hand from the pasted per-seed data. Where a conclusion needs a field that isn't in `results.json`, it's marked **[read]** with the JSON path. Labels: **[verified]** means checked against the pasted data, **[derived]** means it follows from the code, **[hypothesis]** means it needs a read to confirm.

## Bottom line

- **The numbers are consistent.** I re-derived every Wilcoxon W, pos/neg/tie count and mean, two t-CIs, all three conditional-Poisson CIs, the intersection-union maxima (endpoint p = largest component p) and Holm. `results.json`, `REPORT.md` and `generate_report.py` agree, and no observed values are hardcoded.
- **"Exact" is mislabeled.** Every Wilcoxon p-value is a tie-corrected normal approximation. Exact permutation p-values change no verdict (§4).
- **P1, P2 and P3a are real and robust**, with scope limits.
- **P3b is a preregistered PASS, but marginal and arm-level only.** The common-base contrast doesn't reach significance (p = 0.084), and 2 of its 7 positive seeds are floor artifacts.
- **P4 FAIL is honest.** The U5 result (`0/540`) follows from the graph's shape alone. U5b shows the "flatness" gate measures how well the operator fits its training pairs, not holonomy.
- **P5 PASS stands as preregistered, but "0 flips" means the operator was silent on Set-A-Hard.** The comparator removes every gate at once, so nothing attributes that silence to M1. Data from the baseline arm suggest the gate d401 already had (`g_v1`, which mutes the operator on cues v1 already knows) may be enough on its own.
- **Two reads of existing files block promotion:** run start times (G1 only checks when runs finished) and the P5 gate telemetry. Round 2 is only needed for mechanism claims.

## 1. Provenance and gates (G1–G6)

| Gate | Holds? | Finding |
|---|---|---|
| G1 | **Partly** | Checks when runs *finished*, not when they started. `timestamp_utc` is written at the end of `run_single_seed`. Run files appear only at the end (`.tmp` → `os.replace`), so the lock scan can't see a run in progress. The earliest finish (18:09:48Z) is 19 min 29 s after the lock. If a seed takes about 20 min, the first runs may have started before the lock. **Blocking read:** start = `timestamp_utc − seconds` for all 15 runs. |
| G2 | Yes (self-attested) | Script, `n4_v1.json`, embedded run and d1244 hashes all match. The lock time is local and has no external anchor. |
| G3 | Yes | Max slot 12 < 32. Also enforced at run time by `check_pre_stream_bounds`. |
| G4 | **Partly** | Checked only when the report is generated. Each run embeds the HEAD *tree* hash (committed content) but not `git status`. An edited `organism/` during the runs, reverted afterwards, would go unnoticed. |
| G5 | Yes, narrow scope | Both N4 bit-identity checks pass, but on seed 101 with the M1+M2 config only. The d401 cross-commit identity is one seed and one config. The zero-leak test is synthetic: it confirms bank indexing, not merges or slot-operator (U/R) sharing. The gradchecks threshold cosine only; relative error at the training config (0.4–0.7%) is reported but not tested. |
| G6 | Yes | Covers the base organisms' configs. The fork-level changes (`freeze_Wc`, the mode switch, the fixed fork) are defined in code, so the runner hash covers them. |

Other provenance gaps:
- `run_d403.py --cohort fresh` doesn't require `PREREG_LOCK.json` to exist.
- The scipy version is never recorded, and the p-values depend on it.
- The `lock_prereg.py` docstring says `3e7b7ef5`, but the code enforces `792dbbc8` (cosmetic).

## 2. Code audit: M1 (`plaquette_core` + `plaquette_flatness`) and M2 (`cluster_multi`)

### 2.1 Task IDs

- **None at run time** [verified]. The organ consumes only cue phases and masks (to assign slots), co-occurrence counts (to make strong edges), the EP reward, and its own predictions.
- **The thresholds were tuned to the test shapes.** The `compute_plaquette_flatness` docstring names "U5 6-cycle and Set-A-Hard 2x2" as the β₁ = 1 cases its `β1_topo ≥ 2` rule excludes. The C4 and β₁ thresholds were therefore chosen knowing the test geometry. Results that follow from those thresholds (P4a, and P5 before the live stream) are consequences of the rule, not evidence of learning.

### 2.2 The flatness gate does not measure holonomy

- **It never sums around a plaquette.** `F_comp` is the minimum, over mature edges, of an exponential moving average (EMA) of "the operator's free-phase argmax equals the rewarded action". Plaquettes are only counted.
- **It accepts any table the operator can fit, not just Z₄-additive ones.** The operator's phase is additive (u_i + r_j), and its readout is 4 learnable arcs on the circle, so any table of the form cell(u_i + r_j) can drive F_comp to 1.
  - Worked example on the U5b training table: arcs A = [−20°, 40°], C = (40°, 100°], B = (100°, 250°], D = (250°, 340°), with u = (0°, 30°, 300°) and r = (0°, 30°, 200°). All 7 training cells come out correct.
  - The held-out cells then land at 230° (B) and 330° (D), and both differ from the table's labels.
  - So the U5b leak is the expected behaviour of this gate, not noise.
- **It is biased by reward selection.** `ep_update` returns before recording pair statistics when `reward == 0` and `neg_scale == 0`. Operator mistakes that cost the reward are never recorded, so once the operator drives the action, `F_comp` is estimated on the trials where it was right.
- **It goes stale.** An edge's EMA updates only when that edge is presented and rewarded. Updates through other pairs that share its slots' U/R or its bank's (W, c) can corrupt the mapping without moving `F_comp`. The P5 live stream does exactly this to the Set-A block.
- **The worst edge decides for the whole component.** One bad mature edge silences everything in its component.

### 2.3 M2 edge cases

- **C4 detection is correct** [verified]: two left slots with at least 2 common right neighbours, enumerated within the 2-core. A C4 always survives 2-core peeling.
- **Isolation was never stress-tested.** G2_B_perm shares no halves with G2. Set-A-Hard shares two G2 halves through the bridge cues 0 and 1, but each bridge's partner half has degree 1 in the core. The stream adds a second partner (`h1_st0` / `h2_st0`), which also has degree 1. So the bridges are always peeled, and no shared half ever enters the 2-core.
- **Predicted failure if a shared half does enter the core** [hypothesis]. The components merge, and the merge rule keeps the bank with the most positive EP, which would be G2's bank 0. The loser's readout is abandoned, and the merged component's worst-edge `F_comp` would silence G2 as well.
- **Strong edges never decay**, so the graph only grows. Spurious edges should eventually join G2's component at higher exposure (relevant to "exposure-invariant").
- **Pseudo-plaquettes.** When noise splits one factor's half into two slots, the copies can form a C4 without a real 2×2 recombination. This is a likely source of some of the 34 residual stream triggers.
- **Latent bank-0 fallback.** `get_bank_id` maps bank −1 to bank 0. That path is unreachable for factored pairs under `plaquette_core` + `cluster_multi`, but a future `per_slot` + `cluster_multi` arm would silently write into bank 0.

### 2.4 Minor

- `compute_plaquette_flatness` returns β₁_rew as its third value, and callers store it as `n_plaq` / `world_plaquettes`. Telemetry is mislabeled.
- The "read-only" inspectors can call `_rebuild_graph_cache`, which can allocate banks and consume the operator's RNG. That's harmless here because the cache is clean after every `respond`, but it isn't read-only by construction.

## 3. Endpoints

**Which contrasts are common-base:**

| Endpoint | Contrast | Common-base? |
|---|---|---|
| P1 | A2 vs A1 | Yes |
| P2a / P2b | B1 vs A1 / B2 vs A3 | No (arm-level) |
| P3a / P3b | B3 vs A4 | No; the common-base sensitivity check reproduces P3a, while P3b's gives p = 0.084 |
| P4a / P4b | B4 vs A5 | No |
| P5 | M1+M2 vs fixed_J16, both forked from o_B1 | Yes, but the comparator removes `g_v1`, `g_coh`, `g_mat` *and* `g_comp` |

Base A and Base B have different G2_pre on seeds 277 (0.021 / 1.000), 278 (1.000 / 0.000) and 281 (0.333 / 0.000). The other 12 seeds are identical.

### P1: PASS, robust

- **Effect.** Exact p = 3.05e-4. Freezing (W, c) removes 96% of the mean loss (ΔG2 −0.514 → −0.019).
- **Robust to the failed-G2 seeds.** On the 10 seeds with A G2_pre ≥ 0.8, all differences are positive (exact p ≈ 9.8e-4).
- **The shared readout is the main channel, not the only one.** Seed 272 loses 0.306 with W/c frozen, and 0.535 under M2 in fork B1. [hypothesis] Either a Set-A-Hard half was absorbed into a G2 slot when it was created, or the bridge cues raise `k_v1` on G2 test cues that share their factor-0 half, which mutes the operator there. **[read]** `pre_stream_slot_bounds_all.ForkA1_SetA_unfrozen − BaseA_G2` should be [3, 3].
- **Set-A-Hard accuracy is identical with W/c frozen and unfrozen** (0.94444 both). This matters for P5.

### P2: PASS, robust, arm-level

- **Effect.** Exact p from the intersection-union test = 4.27e-4.
- **Floor seeds count as perfect retention.** On 278 and 281, Base B had G2 = 0. On the 9 seeds where both arms had G2_pre ≥ 0.8, P2a is 8/1, exact p = 0.0039.
- **P2b's retention is nearly guaranteed by disjoint slots.** The informative number is G2_B_perm's own learning:
  - mean 0.624, bimodal: 9 seeds ≥ 0.99 and 6 ≤ 0.19 (four at exactly 0.000);
  - the t-CI's lower bound (0.358) sits below the 0.40 bar;
  - both blocks are ≥ 0.99 on only **4/15** seeds (273, 276, 280, 285).
- **Possible residual coupling.** G2_B_perm succeeded on 4/9 seeds where G2 was learned vs 5/6 where it wasn't (Fisher one-sided ≈ 0.17, not significant).
- **"In its own bank" isn't enforced** by the verdict code (14/15 have distinct banks).

### P3

**P3a (triggers): robust.**
- 14/0/1 seeds, exact p = 6.1e-5.
- The common-base fork reproduces exactly 34 triggers. That's expected: with no adversarial reward, triggers depend only on the slot graph (which doesn't depend on the router) and the routing rule. **[read]** Confirm per-seed equality.
- **Not exposure-invariant**, despite the endpoint's name. Triggers go from 0/61,440 to 34/245,760, and the lower bound of the 64-vs-16-rep rate ratio is 2.18.
- **The pooled CI is too narrow.** The 34 triggers sit in 3 seeds (22 / 7 / 5), so the unclustered 21.9× CI [15.6, 31.9] overstates precision.

**P3b (adversarial G2 retention): marginal.**

| Check | Result |
|---|---|
| Differences (×144) | +144, +96, +96, +76, +72, +24, +24 / −60, −31, −1, −1 / four zeros |
| Wilcoxon (W⁺ = 52, n = 11) | asymptotic 0.04534; exact 93/2048 = **0.04541** |
| Sign test (7/4) | p = 0.27 |
| t-CI on mean difference | [−0.010, +0.416], crosses zero |

- **Floor artifacts.** Seeds 278 (+96) and 281 (+24) are positives where Base B's G2 was 0. Seeds 277 and 279 are negatives where Base A's broken G2 was randomly perturbed *upward*.
- **Restricted to "both arms learned G2"** (n = 9): 5/1/3, exact p = 0.031.
- **Common-base contrast: p = 0.084, not significant.** Its ΔG2 is measured from before both the Set-A training and the mode switch, so it mixes all three effects. The fork's own 64-rep standard stream (no EP writes) would give a clean reference.
- **Mostly downstream of P3a.** Fewer triggers means fewer adversarial EP writes, and those go into non-G2 banks. It isn't independent evidence.

### P4: FAIL, correct; the framing needs a repair

- **P4a is a property of the graph, not of learning.** U5's training edges form one 6-cycle with no C4, so the router never fires. Even if it did, β₁ = 1 would force `g_comp` = 0.
  - It carries no evidence about rejecting non-compositional tables.
  - The same rule would also refuse an additive table trained on a 6-cycle (an untested false-negative cost).
  - **[read]** B4 U5 `heldout_factored_count` should be 0/540.
- **P4b is the real test, and it failed:** 95/360 held-out flips, in 7 seeds. This is the gate failure predicted in §2.2.
- **P4c passes, but G2 is bimodal:** 10/15 exact, 3/15 at exactly 0.000.
- **Holm still holds.** The PASS set is a subset of Holm's rejection set (all 5 adjusted p < 0.05), so the FAIL on P4's rate threshold doesn't invalidate P3.

### P5: PASS stands as preregistered; the attribution is unsupported

- **Before the live stream (fork B1)** [derived]. The Set-A block is a lone K₂,₂ (β₁ = 4 − 4 + 1 = 1), so `g_comp` returns exactly 0 and the operator's effective current `J_eff` is 0 on every block trigger. v1 learned Set-A-Hard alone.
- **After the live stream** [derived]. The overlap cues attach st1, st2, st1′, st2′ to the block: 10 edges on 8 slots, β₁ = 3, three plaquettes.
  - The stream edges get at most about 8 rewarded factored trials, below the maturity threshold of 10, so the mature set is still the four block edges.
  - Those edges' EMAs date from B1, because block cues aren't in the stream.
  - Meanwhile the stream rewrites the block's bank and its slots' U/R.
- **Three candidate causes of the silence.** (a) A shape-based early return. (b) A low `g_comp` because the operator never fit the block. (c) `g_v1` ≈ 0: k_v1 ≥ ~0.7 gives `g_v1` ≤ 0.02. The fixed_J16 fork can't tell these apart.
- **Circumstantial evidence for (c).** In baseline_single, which has no M1, the operator's readout state didn't move Set-A-Hard accuracy (0.94444 = 0.94444).
- **Decision rule.** Read `…P5_fork_B1_live_v1.live_v1_adv.post_set_A_hard.trigger_telemetry`:
  - `mean_g_comp` = `mean_F_comp` = 0 → shape-based: P5 holds by construction.
  - `mean_g_v1` ≪ 1 and `g_comp` ≈ 1 → the d401 gate did it; M1 gets no credit.
  - `g_comp` ≪ 1 and `g_v1` not small → genuine M1 protection.
  - Also read the baseline arm's `P1_fork_A1/A2…SetA_hard.{gap_coupled_minus_off, flips_happened}`. If the baseline already shows 0 / 0, "zero degradation" isn't an M1/M2 result.
- **Other P5 notes.**
  - "v1 changed 15/15" is guaranteed by the runner, which raises otherwise.
  - The non-vacuity check (triggers > 0) never checks that any current flowed.
  - The 96 block presentations can't account for trigger counts up to 119. Some bridge halves were probably absorbed into existing slots. **[read]** per-cue triggers.
  - On 5 seeds the fixed fork ties exactly despite having flips. Check the flip direction.
  - Post-live G2 drops by 0.041. This isn't in the claims.

## 4. Statistics recomputation

| Contrast | W⁺ (n≠0) | Reported p (asymptotic) | Exact conditional p |
|---|---|---|---|
| P1 | 115 (15) | 8.83e-4 | 10/32768 = 3.05e-4 |
| P2a / P2b | 114 (15) / 78 (12) | 1.07e-3 / 1.10e-3 | 4.27e-4 / 2.44e-4 |
| P3a / P3b | 105 (14) / 52 (11) | 4.91e-4 / 0.04534 | 6.10e-5 / **0.04541** |
| P4a / P4b / P4c | 120 / 84.5 / 108 | 3.20e-4 / 0.0221 / 2.75e-3 | 3.05e-5 / ≈0.0214* / ≈1.83e-3* |
| P5 | 54 (10) | 3.38e-3 | 2/1024 = 1.95e-3 |

- **The reported values are scipy's fallback.** They match a tie-corrected normal approximation without continuity correction, which scipy uses once ties or zeros appear. I reproduced this for P1, P2b, P3a, P3b, P4a and P5.
- **Holm on the exact values:** P1 0.0015, P2 0.0017, P5 0.0059, P4 0.0427, P3 0.0454. Same decisions.
- *P4b and P4c are hand dynamic-programming results; confirm them with a script.
- **The other statistics check out:** both t-CIs (P1, P3b) and all Poisson bounds (including 2.18 and 14.21/84.97). The sign-test p-values are exact binomial.

## 5. Required §5A addendum

Put this in a new, unlocked file (e.g. `ADDENDUM_5A_POSTHOC_AUDIT.md`). Leave all locked files untouched.

```markdown
# §5A Post-Hoc Audit Addendum — d403_v1_pair_consistency
Post-hoc and unlocked. No preregistered verdict changes. [EXPLORATORY] = not preregistered.

5A.1 p-values. REPORT.md's "exact" Wilcoxon p-values are tie-corrected normal
approximations without continuity correction. scipy fell back because of
ties/zeros; scipy version unrecorded. Ranks are exactly integerized.
Exact conditional (sign-flip over observed midranks, zeros dropped):
P1 3.05e-4 · P2 4.27e-4 · P3 0.0454 · P4 0.0214 · P5 1.95e-3;
Holm 0.0015 / 0.0017 / 0.0454 / 0.0427 / 0.0059. No verdict changes.

5A.2 Design. Common-base: P1, P5. Arm-level (separately trained bases; G2_pre
differs on seeds 277, 278, 281): P2a, P2b, P3a, P3b, P4a, P4b. Read "fork" in
REPORT §1/§3 for these as "arm".

5A.3 P1. The shared readout (W, c) is the dominant channel (96% of mean loss),
not the exclusive cause: seed 272 ΔG2 = −0.306 with W/c frozen.

5A.4 P2. Retention shown only for slot-disjoint or 2-core-peeled blocks; merging
components untested. G2_B_perm bimodal (9 seeds ≥ 0.99, 6 ≤ 0.19); both blocks
≥ 0.99 on 4/15. Distinct banks 14/15 (not enforced by the verdict). Seed 272
fork B1 ΔG2 = −0.535 (M2 did not protect).

5A.5 P5. Before the live stream, the Set-A block has β1_topo = 1, so g_comp ≡ 0
and J_eff ≡ 0 by construction. The fixed_J16 comparator removes g_v1, g_coh,
g_mat and g_comp together; P5 does not isolate M1. Gate decomposition from
post_set_A_hard.trigger_telemetry: [mean_g_v1 / mean_g_comp / mean_F_comp /
max_J_eff per seed]. Baseline Set-A-Hard gap/flips: [fill]. Post-live G2 −0.041.

5A.6 P3. P3a robust. Not exposure-invariant: 0 → 34 triggers, rate-ratio LB 2.18
(unclustered; 3/15 seeds). P3b marginal: exact 0.0454, sign 0.27, t-CI crosses 0;
2/7 positives are floor seeds (B G2_pre = 0); common-base p = 0.084. No causal
claim for stream-time protection.

5A.7 P4. U5 0/540 is structural (C4-free 6-cycle: router never fires) and carries
no evidence of compositional rejection. U5b FAIL: F_comp measures operator fit on
reward-selected trials, not plaquette holonomy; the U5b training table is
realizable by the additive-phase / learnable-arc readout.

5A.8 Provenance. Self-attested local hashes and clocks. G1 checks finish times
only; start = ts − seconds: [min start]. Per-run organism/ status not recorded.
The runner has no lock interlock.

5A.9 Code notes. Telemetry `n_plaq` = β1_rew. The β1 ≥ 2 / C4 thresholds were
designed knowing the U5 and Set-A-Hard geometry. No strong-edge decay.
Reward-selected and stale F_comp. Merge rule: bank with most positive EP wins.
```

## 6. Promotable claim block

```
d403_v1_pair_consistency — prereg-locked 2026-11-26T17:50:19Z; fresh seeds 271–285 (n=15); Holm m=5; P1,P2,P3,P5 PASS, P4 FAIL.

C1 [P1, common-base] In the shared-readout baseline, freezing (W, c_a) during Set-A-Hard training preserves G2 (ΔG2 −0.019 vs −0.514; 13/2; Holm 0.0044, exact 0.0015). Dominant, not exclusive, interference channel.
C2 [P2, arm-level] Topology-assigned per-component readout banks (no task labels) retain G2 after Set-A-Hard (−0.040 vs −0.514) and after a slot-disjoint second Z4 block (+0.0005 vs −0.386; Holm 0.0044, exact 0.0017). Second block 0.62, bimodal; both ≥ 0.99 on 4/15. Shared-factor merging untested.
C3 [P3a] A closed-plaquette-in-2-core requirement cuts 64-rep uncapped random-stream false triggers 746 → 34 (14/0/1; rate 1.4e-4). Triggers still grow with exposure.
C3b [P3b, marginal, arm-level] End-to-end M1+M2 lost no G2 under a 64-
```
C3b [P3b, marginal, arm-level] End-to-end M1+M2 lost no G2 under a 64-rep adversarial stream (ΔG2 0.000, 15/15) vs −0.203 for the baseline (7/4/4; p 0.045 asymptotic and exact; sign-test p 0.27; t-CI crosses 0). The common-base stream-time contrast is not significant (p 0.084). No causal claim.
N1 [P4, FAIL] The plaquette-flatness gate does not reject a non-compositional 3×3 table that contains closed plaquettes (U5b: 95/360 held-out flips; bar 0.10). U5's 0/540 is structural (C4-free 6-cycle, so the router never fires) and is not evidence of compositional rejection.
C5 [P5, common-base, reframed] After 512 live v1 trials, the M1+M2 arbitration stack injected no effective current on v1-familiar Set-A-Hard cues (coupled = op_off exactly, 0 flips, 15/15), while the same organ with every gate removed (fixed J = 1.6) lost accuracy (0.897 vs 0.737; 9/1/5; Holm 0.010, exact 0.006). Which gate withholds the current: [§5A.5]. No attribution to M1 until filled.
```

**Qualifications that go with every claim:**
1. Provenance is local and self-attested. G1 only confirms the runs finished after the lock.
2. n = 15 with bimodal G2 learning (Base A: 5/15 seeds with G2_pre < 0.35; Base B: 3/15 at 0.000). The retention endpoints include seeds where there was nothing to retain.
3. P2–P4 are arm-level comparisons, not forks of a common base.
4. The M1 thresholds were designed knowing the U5 and Set-A-Hard geometry.
5. `F_comp` measures how well the operator fits rewarded trials. It is not a holonomy measure, it is biased by reward selection, and it can go stale.
6. The reported p-values are asymptotic. The exact values are smaller everywhere except P3b, where they are effectively equal.
7. The Poisson CIs ignore clustering by seed.
8. The v1 cross-commit identity rests on one seed and one config.

## 7. Round 2

Round 2 is not needed to promote the restricted claims in §6. It is needed (with new fresh seeds from 286 and a new lock) before any of these claims: "M1 rejects non-compositional structure", "M1 protects Set-A-Hard", "M1+M2 causally protects G2 at stream time", or "M2 isolates blocks that share factors". It should include:

- **P5′, a common-base factorial on o_B1:** `full_local` + comp `none` / `full_local` + `plaquette_flatness` / `fixed` + `plaquette_flatness` / fixed_J16. This separates `g_v1` from `g_comp`.
- **M1′, a real holonomy statistic.**
  - For each mature plaquette, compute c_{a11}·c̄_{a12}·c̄_{a21}·c_{a22} from the bank's own targets for the rewarded actions; this uses no task labels.
  - Alternatively, constrain the readout to an evenly spaced lattice with a margin requirement.
  - Either way, record unrewarded trials and recompute when parameters drift.
- **New controls:** an additive table trained on a 6-cycle (false-negative cost), and a frustrated plaquette inside a β₁ ≥ 2 component.
- **M2 merge stress tests:** a Set-A variant whose bridge halves have at least 2 core partners, and a G2_B variant that shares one factor's halves with G2.
- **P3b′:** common-base, scoring losses only (max(0, −ΔG2)), restricted to seeds with G2_pre ≥ 0.9, measured from G2 after the mode switch and before the stream, and using the fork's own 64-rep standard stream as reference.
- **Runner hardening:** refuse `--cohort fresh` unless the lock exists and its hashes match; record start time, working-tree status and the scipy version for each run; compute p-values by exact sign-flip enumeration.

## Before promotion: reads of existing run files (no new runs)

**Blocking:**
1. **Start times.** For all 15 `runs/d403_fresh_s*.json`, compute start = `timestamp_utc − seconds` and require min(start) > `2026-11-26T17:50:19Z`.
   - If any run started before the lock, disclose it in §5A.8.
   - Given the matching hashes and the files being written only at the end of each run, that isn't disqualifying unless logs or history show an earlier fresh attempt.
2. **P5 gate telemetry.** Read `mean_g_v1`, `mean_g_comp`, `mean_F_comp`, `mean_g_mat`, `mean_g_coh` and `max_J_eff` from `trigger_telemetry` at:
   - `base_B_pair_consistency_multi.P5_fork_B1_live_v1.live_v1_adv.post_set_A_hard`;
   - `…P2_fork_B1_setA_multi.SetA_hard_pre_live`;
   - plus `gap_coupled_minus_off` and `flips_happened` at `base_A_baseline_single.P1_fork_A1_setA_unfrozen.SetA_hard` and `P1_fork_A2_setA_Wc_frozen.SetA_hard`.
   - Apply the §3 P5 decision rule and fill in §5A.5.

**Required to finalize the §5A wording:**
3. **P4.** `…P4_fork_B4_spurious.U5_6cycle_64.heldout_factored_count` should be 0 on all 15 seeds. Also read `U5b_frustrated7_64.heldout_telemetry.mean_g_comp` on the 7 seeds that leaked; I expect it near 1.
4. **P3.**
   - Check that `base_A…common_base_M1M2_64_std.triggers` equals `base_B…P3_fork_B3_streams.stream_64_std.triggers` seed by seed.
   - Read `trigger_buckets` for the adversarial streams.
   - [EXPLORATORY] Compute G2 (64-rep adversarial − 64-rep standard) for A4 and for the common-base A4 fork.

**Not blocking:**
- Seed 272: slot bounds (`ForkA1_SetA_unfrozen − BaseA_G2`, expected [3, 3]) and B1's `banks_allocated`.
- The one seed without distinct banks (`G2_banks_after` / `G2B_banks`).
- Per-cue triggers on the P5 bridge cues.
- Flip direction on the 5 seeds where the fixed fork ties.

Once plan mode is off, I can write a read-only `posthoc_5A.py` that does all four reads plus the exact sign-flip p-values, and fills in the placeholders in the §5A file.