# Promotion Packet 3: Reduced Sufficient `v2.3-dg` Confirmatory Gate (`su2_pattern_sep_v2_3/`)

**Directory:** `/Users/parzival/workspace/foundation-scratch/su2_pattern_sep_v2_3/`  
**Cohort:** Brand-new unused fresh seeds `231–240` (`n = 10`, paired stimuli across all arms)  
**Target Audit:** All 6 closing items from Opus 5.5's Track 2c audit (`opus55_track2c_ablation.md`, lines 137–145), all 8 round-1 MUST-FIX repairs (`opus55_packet3_v23.md`), and all round-2 sign-off repairs (`R1–R6`, lint asserts, §6–§7 in `opus55_packet3_v23_v2.md`, Option 4(a))  
**Philosophy & Framing:** Pure SU(2) quaternion coherence physics and manifold geometry (zero neural networks, zero gradient descent).  
**Generation:** Programmatically rendered from `results.json` and both lock files by `generate_report.py` with independent recomputation of all `183` stored primary paired permutation tests and automated markdown/reconciliation lint assertions (`EXIT=0`).

## Promotable Claim for `project-89/Foundation` (Option 4(a), Scope-Exact)

> **SU(2) organism pattern separation: confirmed on one fresh cohort (seeds 231–240, n = 10, paired, exact 2¹⁰ sign-flip tests).** Q2-Stress (24 cues, two phases, near-duplicate overlap 0.80/0.90, R = 24) and Open #4 (R = 24/20), drive-derived sensory mask unless stated.
> 1. **Reduction.** Removing `carve_only_uncommitted` and `mismatch_ep_scale` from v2.2 ("v2.3-dg") showed no detected loss in `A_after_B`: −0.008 [−0.024, 0.000] at ov 0.80 and −0.003 [−0.020, +0.010] at ov 0.90. It passed the pre-registered point-estimate sufficiency gate, but non-inferiority at −0.02 is not established. Also removing `repel_lr` failed the gate at ov 0.90 (−0.051; raw p 0.023, Holm 0.094). v2.3-dg beat it on 8/8 informative seeds (post-hoc, p 0.008). v2.3-dg is a sufficient reduced configuration; it has not been shown to be minimal.
> 2. **Adaptive thresholds (v2.2).** Freezing the reward-adapted per-register thresholds collapses `A_after_B` at ov 0.90 (0.978 → 0.595, Holm p 0.012) (freezing θ at 0.55 also silences the selectivity penalty). None of four fixed thresholds {0.85, 0.90, 0.93, 0.96} (with `pos_key_lr` on) matched adaptive v2.2 at both overlaps. At ov 0.90 the best one (0.85) trails v2.2 by 0.094 overall (p 0.004), and trails the matched-background adaptive arm by 0.066 (p 0.014).
> 3. **Reward contingency (v2.2).** Giving the pattern-separation plasticity a yoked donor reward stream lowers the action-selectivity index from 0.875 to 0.250 (R 24) and from 0.875 to −0.025 (R 20), p 0.002 each, and lowers overall accuracy at R 20 by 0.082 (p 0.002). Answer EP keeps the true reward sign, but mismatch damping follows the yoked stream. The pre-registered R 20 `B_after_B` endpoint was not met (p 0.070).
> 4. **Parity.** The kernel's v2.1-compatible branch is bit-identical (`np.array_equal`) to frozen v2.1 on Q, `key_weight`, q, and `bells` through init, World A, World B, and revision (seeds 201 and 231; in-process and in a spawned child).
>
> **Open limitations (measured on v2.2, not yet on v2.3-dg):**
> - Revising one twin of a shared register keeps the partner on 3/10 seeds (v2.1: 0/10; p 0.25). All three were revisions of the older twin (3/3 vs 0/7; twin chosen at random; post-hoc Fisher p ≈ 0.008). The mechanism has not been ablated.
> - Local `|q_s| > 1.15` gating passed the pre-registered mask-equivalence criterion in all five input conditions (point estimates; CIs cross ±0.03 in 3/5 conditions), falsifying the pre-registered failure prediction. Under graded drive, post-hoc settle-vector agreement is 0.886 with 2,868 missed sites. Its dependence on `sensory_mu = −0.35` is untested.
> - With zero spare registers (R 24), last-phase collisions occur (0.4 of 8 near-duplicate pairs). R 28 removed all of them (0/80) and repaired all three affected seeds (p 0.25, underpowered); orphaned registers did not fall (0.40 → 0.50), contrary to the pre-registered prediction.

## Executive Summary & Verdicts Across All 6 Opus Checks

Primary paired inference uses exact $2^{10} = 1024$ two-sided sign-flip permutation tests (exact under ties and zeros); Holm–Bonferroni adjustment is applied across each test/overlap family of pre-registered `A_after_B` contrasts; SciPy Wilcoxon p-values are reported as secondary and are **approximate under ties/zeros**. Pre-registered endpoints, locked-runner secondary diagnostics, and truly post-hoc analyses are distinguished explicitly throughout. **Scope discipline (Option 4(a)):** `v2.3-dg` (`prune_dg`) was tested in Test 1 ONLY; all Test 2, Test 3b, Test 4, and Test 5 measurements apply strictly to `full_v2_2` (and `prune_dfg` where explicitly run).

| # | Opus 5.5 Check | Scope Tested | Verdict | Headline Finding (Fresh `231–240`, `n = 10`; Raw + Holm `p`) |
|---|---|---|---|---|
| **1** | **Joint & Pairwise Pruning (`v2.3-dg`) + `sensory_mu` + `freeze_theta`** | `v2.2`, `prune_*`, `-μ`, `freeze_theta` | **MIXED — `prune_dfg` REJECTED; `v2.3-dg` PASSES point-estimate gate** | `prune_dfg` fails pre-registered `-0.02` margin at `ov=0.90` (`A2 = 0.927`, 6/10 ≥ 0.90, `ΔA2 = -0.0514`, raw `p = 0.0234`, Holm `p = 0.0938`); `prune_df` (`ΔA2 = -0.0653`, raw `p = 0.0156`, Holm `p = 0.0781`) and `prune_fg` (`ΔA2 = -0.0306`, raw `p = 0.0625`, Holm `p = 0.1875`) also fail the `-0.02` margin. Reduced sufficient **`v2.3-dg` (`prune_dg`)** passes the gate (criteria pre-registered for `prune_dfg`, applied post-hoc to `prune_dg`: `ov=0.90` `ΔA2 = -0.0035`, raw/Holm `p = 0.8125`; non-inferiority at `-0.02` NOT established by CIs) and beats `prune_dfg` directly on `8/8` non-tied seeds (`+0.0479`, **post-hoc** `p = 0.00781`). `sensory_mu = +1.0` shows no accuracy loss under drive-derived mask (`ov=0.90` `ΔA2 = +0.0132`, raw `p = 0.1562`, Holm `p = 0.3125`; SF1 interaction untested). `freeze_theta` collapses at `ov=0.90` (`ΔA2 = -0.3833`, raw `p = 0.00195`, Holm `p = 0.0117`). |
| **2** | **TRUE In-Conflict Revision of a *Shared* Same-Action Pair** | `v2.2`, `prune_dfg`, `v2.1` *(not `v2.3-dg`)* | **PARTIAL / ASYMMETRIC FAILURE (`3/10` clean, `p = 0.25`)** | On Open #4 (`R=24`), `10/10` seeds had a shared same-action cross-AB pair. `v2.2` (and identically `prune_dfg`): **clean split `3/10`** (`partner_after = 1.000`), **harmful split evicting absent partner `2/10`** (`partner_after = 0.000`), **overwrite in place `5/10`** (`partner_after = 0.000`). Overall `partner_drop = 0.700 ± 0.483` (`p = 0.2500` vs `v2.1`). Stratified (**post-hoc**): `3/3` older World-A twin revisions kept partner vs `0/7` recent World-B twin revisions (two-sided Fisher `p = 0.00833`). Unrelated cues: `worst_drop_excl_partner = 0.025` vs `0.150` in `v2.1` (`p = 0.0938`). |
| **3a** | **Steelmanned Fixed-Threshold Sweep `{0.85, 0.90, 0.93, 0.96}` (`pos_key_lr=0.22` ON)** | `v2.2`, `prune_dfg`, 4 fixed arms | **PASS over tested grid `{0.85, 0.90, 0.93, 0.96}`** | Matched-background (`prune_dfg`) lead comparison at `ov=0.90`: `fixed_085 - prune_dfg` `ΔA2 = -0.1229` (`p = 0.00391`), `Δoverall = -0.0663` (`p = 0.0137`); `fixed_090 - prune_dfg` `Δoverall = -0.0948` (`p = 0.00195`). Vs `full_v2_2` at `ov=0.90`: best tested fixed (`0.85`) trails by `ΔA2 = -0.1743` (raw `p = 0.00195`, Holm `p = 0.00781`), `Δoverall = -0.0941` (`p = 0.00391`); `0.90/0.93/0.96` exhaust `20.3–24.0` registers in World A (`B2 = 0.753 → 0.182`, `p = 0.00195`). Untested `0.86–0.89` gap and unswept maturity gate (`220×`) disclosed. |
| **3b** | **Yoked-Reward Control on Open #4 (`R=24` & `R=20`)** | `v2.2`, `yoked`, `prune_dfg`, `fixed_085` *(not `v2.3-dg`)* | **PARTIAL PASS (`overall` & `R24 sel_idx` pass; `R=20 B2 p = 0.0703` misses `<0.01` gate)** | `R=24`: `sel_idx +0.875 → +0.250` (`p = 0.00195`); `v2.2` ties `fixed_085` on accuracy (`1.000`). `R=20`: `sel_idx +0.875 → -0.025` (descriptive, `p = 0.00195`), `overall 0.980 → 0.899` (`Δ = +0.0816`, `p = 0.00195`), but **`B_after_B` `Δ = +0.0438` (`p = 0.0703`) misses the `<0.01` conjunction target**. Confound disclosed: yoked donor gates `mismatch_ep_scale` magnitude on Answer EP. Cleanest unconfounded `R=20` contrast (**post-hoc**): `prune_dfg - fixed_085` `Δoverall = +0.0833` (`10/10`, `p = 0.00195`). |
| **4** | **Graded-Input, Masked-Noise & Gain-Scaled SF1 Stress Test** | `v2.2` only *(not `v2.3-dg`)* | **PRE-REGISTERED FAILURE PREDICTION FALSIFIED (`5/5` pass point-estimate equiv.)** | `fixed_115_fails_prereg_equiv = false` in **`5/5`** conditions across all regimes (min settle per-site agreement `= 0.99166`, max abs `ΔA2 = 0.0146`, max abs `ΔB2 = 0.0167`; bootstrap 95% CIs cross `±0.03` in **`3/5`** conditions: `nominal_1x, graded_u025_100, masked_noise_035`, so equivalence is point-estimate only). Locked-runner secondary diagnostics under graded `U[0.25,1.0]·6`: `2,868` FN sites (`0.83%`), settle 16-site vector agreement `0.8858`, step-vector agreement `0.5571`, censored mean first-agree step `31.83` (`==75` never-agree calls mixed with ramps; censoring fraction unidentified). Secondary `0.45·max‖q_s‖` fails on masked noise (`vec = 0.1054`) and `0.5×` gain (`vec = 0.6662`). |
| **5** | **`R=28` Room Test & Reversed `B->A` Phase Order (`ov=0.80`)** | `v2.2` only *(not `v2.3-dg`)* | **PARTIAL — collisions → `0/80` and `B2 → 1.000` as predicted (`p = 0.25`, underpowered); pre-registered orphan reduction NOT met (`0.40 → 0.50`)** | `R=28` (4 spare regs) removes all collisions across `10/10` seeds (`0/80` vs `4/80` in `R=24`, `B2 = 1.000` on `10/10` seeds; `ΔB2 = +0.0326`, `p = 0.2500` because `7/10` seeds are at ceiling in `R=24`), **but orphaned registers rose `0.40 → 0.50`**, missing the pre-registered orphan-reduction sub-prediction. Reversed `R=24 B→A` drops `within_B_col` to `0.00/2` and shifts collisions to World A (`within_A = 0.10/2`, `cross_AB = 0.20/4`). |
| **6** | **True State-Level `np.array_equal` Differential Parity (Opus M3)** | `v2.1`-compat branch + `v2.2` child proc | **100% BIT-EXACT PASS** | `np.array_equal == True` (`max_abs_diff = 0.000e+00`) against read-only frozen `su2_organism_v2_1/su2_organism.py` on `Q`, `key_weight`, `q`, `bells` across `init`, `World A`, `World B`, `Revision` (`seed 201`, fresh `seed 231` main & child proc `pid=21677` vs `20847`), plus `full_v2_2` child vs main across all 7 state arrays. |

## 1. Provenance, Lock Transparency, Seed Disjointness & Analysis Inventory (P1–P5)

- **True pre-registration (`PREREG_LOCK_orig_184034Z.json`):** Written at `2026-11-25T18:40:34Z` (`lock_sha256 = 391168f9dfcccfbfee0ae2acb42bdc602d4bf56da22f48efd23bc5401969df20`) strictly **before** any fresh seed `231–240` was executed.
  - `su2_organism_v23.py` SHA-256: `60727f66fda1843b104881c433cb6872d7724d9b7ab40c79dc7ab1b7e821a9e7` (unchanged across Run 1 and Run 2)
  - Original `run_v23_confirmatory.py` SHA-256: `bcd649bee1752051c490d36799de45685d1c5507acc2300589de992ead8a1d35`
- **Post-visibility rerun lock (`PREREG_LOCK.json`):** Written at `2026-11-25T19:41:14Z` (`lock_sha256 = 0949928cdfbbe46b7841ade027e36b260b319d96a3220bc4964192a30e661714`) **after** Run 1's full stdout summary (`fresh_run_orig_184034Z.log`) was visible. It is a **rerun lock**, NOT an independent pre-registration.
- **P1 — Reconciled `foundation-lean-integrate2` commit sequence (with committer ISO timestamps):**
  - At `18:40:34Z` (`PREREG_LOCK_orig_184034Z.json`): HEAD = `ea49c95666032e12426553804e1980a127d834f3`.
  - Two commits were added to `foundation-lean-integrate2` by an external Lean agent between the `18:40:34Z` lock and the `19:41:14Z` rerun lock (`git log --format='%h %cI %s' ea49c9566..2be72ef75`):

    ```text
    2be72ef75 2026-11-25T12:40:31-07:00 views: render after MotherSpineSU2SL (13 nodes, 1897 total)
    9a811025e 2026-11-25T12:39:53-07:00 lean: add MotherSpineSU2SL quaternion EP & body energy (13 nodes, 1897 total)
    ```

  - Run 1 started at `2026-11-25T18:40:45Z` (per `fresh_run_orig_184034Z.log`) and exited at `19:39:40Z` (per orchestrator task-completion timestamp; not printed inside the stdout log) on line 1936's `assert ro_before == ro_after` when `9a811025e` (`12:39:53-07:00`) advanced `foundation-lean-integrate2` HEAD past `ea49c9566` (the ~13s difference reflects host orchestrator vs git committer clock/amend timing); `2be72ef75` (`12:40:31-07:00`) landed 43s before our `19:41:14Z` rerun lock. Run 2 (`2026-11-25T19:41:15Z → 2026-11-25T20:29:37Z`, `2902.56s`) finished with `read_only_scratch_files_unchanged = True` and `read_only_git_repos_unchanged = True`.
- **P2 — Runner overwrite disclosure & exact lock-JSON diff:**
  - **Honest disclosure:** The original `run_v23_confirmatory.py` (`sha256 = bcd649bee1752051c490d36799de45685d1c5507acc2300589de992ead8a1d35`) was **overwritten in place** to create the rerun runner (`sha256 = 645be0c6e5dc4d8cc4e5b6efb451c62fd1bb45ff4fbb0f53230dd90f647d7cc1`), so the original `.py` file is not separately archived on disk. The only edit made was replacing lines 1935–1955's combined `assert ro_before == ro_after` with `assert scratch_unchanged` plus separate `read_only_scratch_files_unchanged`, `read_only_git_repos_unchanged`, and `original_pre_touch_*` metadata fields in `provenance` (zero changes to `su2_organism_v23.py`, arms, worlds, RNG streams, or test logic).
  - **Exact unified diff between `PREREG_LOCK_orig_184034Z.json` and `PREREG_LOCK.json`** (only 3 lines differ: `locked_at_utc`, runner hash, and external Lean repo HEAD):

    ```diff
    --- PREREG_LOCK_orig_184034Z.json
    +++ PREREG_LOCK.json
    @@ -1,8 +1,8 @@
     {
    -  "locked_at_utc": "2026-11-25T18:40:34Z",
    +  "locked_at_utc": "2026-11-25T19:41:14Z",
       "scratch_dir": "/Users/parzival/workspace/foundation-scratch/su2_pattern_sep_v2_3",
       "files_sha256": {
         "su2_organism_v23.py": "60727f66fda1843b104881c433cb6872d7724d9b7ab40c79dc7ab1b7e821a9e7",
    -    "run_v23_confirmatory.py": "bcd649bee1752051c490d36799de45685d1c5507acc2300589de992ead8a1d35"
    +    "run_v23_confirmatory.py": "645be0c6e5dc4d8cc4e5b6efb451c62fd1bb45ff4fbb0f53230dd90f647d7cc1"
       },
       "fresh_seeds": [
    @@ -537,5 +537,5 @@
         "git_repos": {
           "/Users/parzival/workspace/foundation-lean-integrate2": {
    -        "head": "ea49c95666032e12426553804e1980a127d834f3",
    +        "head": "2be72ef7510fd60ffb6207c8f23a7de399eea1f3",
             "status_s": ""
           },
    ```

- **P3 — Log-parity qualification:** Comparing `fresh_run_orig_184034Z.log` vs `fresh_run.log` shows **`53/53` printed metric lines + `14/14` constant section headers (`67/67` total)** match character-for-character at printed precision (3 decimals; 4 decimals for SF1 rates, excluding OS PIDs). Because Run 1 exited before writing `results.json`, bit-level per-seed identity across Run 1 vs Run 2 is **unverified** (though `su2_organism_v23.py` is byte-identical and Test 6 proves cross-process bit-exact determinism).
- **P4 — Analysis Status Inventory (Truly Post-Hoc vs. Locked-Runner Secondary Diagnostics):**
  - *Pre-specified in `PREREG_LOCK_orig_184034Z.json` (selection criterion undefined):* Test 3a best fixed threshold per overlap and across both overlaps.
  - *Locked-runner secondary diagnostics (computed by the locked runner and printed in Run 1, not primary endpoints):* Test 3a contrasts vs `prune_dfg`; Test 4 settle 16-site vector agreement (`0.8858`), competition step-vector agreement (`0.5571`), FN site count (`2,868`), and censored ramp-step mean (`31.83`); Test 3b `R=20` `selectivity_index`.
  - *Truly post-hoc analyses (added after Run 1's output was visible):*
    1. Selecting `prune_dg` (`v2.3-dg`) from the three fallback pairwise prunes and applying `prune_dfg`'s gate criteria to it.
    2. Direct contrast `prune_dg - prune_dfg` at `ov = 0.90` (`+0.0479`, `8/8`, `p = 0.00781`) and subtype attribution (`~93%` from `A_cross_dup_0_3`).
    3. Test 2 stratification by revised twin recency (`3/3` older World-A vs `0/7` recent World-B) and two-sided Fisher exact test (`p = 0.00833`).
    4. Test 3b unconfounded `prune_dfg - fixed_085_poskey` contrast at `R = 20` (`+0.0833`, `10/10`, `p = 0.00195`).
- **P5 — Complete Seed Cohort Disjointness (Programmatically Asserted From Prior Lock/Result Files):**
  - Dev calibration / smoke seed: `101`
  - `v2.1` fresh cohort (`su2_organism_v2_1/results.json`): **`201–210`** (`seed 201` reused strictly as M3 parity reference)
  - Track 2b fresh cohort (`su2_pattern_sep/PREREG_LOCK.json`): **`211–220`**
  - Track 2c fresh cohort (`su2_pattern_sep_ablation/PREREG_LOCK.json`): **`221–230`**
  - Promotion Packet 3 fresh cohort (`su2_pattern_sep_v2_3/`): **`231–240`** (intersection with all prior cohorts = `∅`, asserted programmatically)
- **Bytecode & Numba cache hygiene check (`os.stat` UTC):** `/Users/parzival/workspace/foundation-scratch/su2_organism_v2_1/su2_organism.py` is 100% byte-for-byte unchanged (`sha256 = e707be51faa44efe013cee8796dcd72fee1d7cdf6634a58dde227e0b8e8e7aaa`), while `su2_organism_v2_1/__pycache__/` exists on disk (`mtime = 2026-11-25T19:01:02Z`, falling inside the Run 1 window (`2026-11-25T18:40:45Z` .. `2026-11-25T19:41:14Z`), containing `7` derived cache files: `su2_organism._nb_relax_full_body-50.py311.1.nbc, su2_organism._nb_relax_full_body-50.py311.nbi, su2_organism._nb_step_competition-377.py311.1.nbc, su2_organism._nb_step_competition-377.py311.nbi, su2_organism._phi1-42.py311.1.nbc, su2_organism._phi1-42.py311.nbi, su2_organism.cpython-311.pyc`). Note that `sys.dont_write_bytecode = True` only stops `.pyc` writes and does NOT stop Numba `.nbi`/`.nbc` writes; preventing both requires setting `PYTHONDONTWRITEBYTECODE=1` and `NUMBA_CACHE_DIR` in the environment before importing `numba`. These cache files are derived artifacts with zero effect on parity; per workspace preservation rules, nothing in `su2_organism_v2_1/` was deleted or modified.
- **Multiplicity & verification disclosure:** Across all 6 tests, `results.json` contains ~210 paired contrasts; `generate_report.py` independently recomputed and verified `183` stored primary paired permutation tests from per-seed arrays (`max |diff| < 1e-12`). Pre-registered primary endpoints are named explicitly in each section (and Holm-corrected within each Test 1 / Test 3a `A_after_B` overlap family); all remaining metrics are descriptive.

## 2. Test 1 — Joint & Pairwise Pruning (`v2.3-dg`), `sensory_mu`, and `freeze_theta`

**Setup:** `Q2-Stress`, `R = 24`, fresh seeds `231–240` (`n = 10`), `ov = 0.80` and `ov = 0.90` (drive-derived sensory mask `|drive_s|^2 > 1e-12`).  
**Point-estimate sufficiency gate:** Criteria **pre-registered for `prune_dfg`**, applied **post-hoc** to `prune_dg` and the other pairwise fallback arms: at BOTH `ov = 0.80` and `ov = 0.90`, `mean(A2 - full) >= -0.02`, `mean(B2 - full) >= -0.02`, `mean(ndCol - full) <= +0.5` collisions (lenient count reading; verdicts are identical under the `+0.5/8 = +0.0625` fraction reading), and exact $2^{10}$ perm `p >= 0.05` on `A_after_B`. (At `ov = 0.80` only 2 seeds differ for `prune_dg/df/dfg`, so the minimum attainable permutation `p` is `0.50`; and bootstrap CIs do NOT establish non-inferiority at `-0.02`.)

### `ov = 0.80` (`R = 24`, Fresh `231–240`)

| Arm | `A_after_B` (mean ± SD, min, ≥0.90) | `B_after_B` | `overall` | `ndCol/8` | `ΔA2 vs full` [95% Boot CI] | Exact $2^{10}$ Perm `p` (Holm) | Approx. Wilc `p`* | Gate (`by ov` / overall) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **`full_v2_2`** | `0.9979 ± 0.0034` (min `0.993`, 10/10) | `0.9674` | `0.9826` | `0.40` | ref | ref | ref | Reference |
| `prune_dfg` | `0.9903 ± 0.0237` (min `0.924`, 10/10) | `0.9757` | `0.9830` | `0.30` | `-0.0076` `[-0.0215, +0.0000]` | `0.5000` (`1.000`) | `0.5000` | **PASS** / **FAIL** |
| `prune_df` | `0.9903 ± 0.0237` (min `0.924`, 10/10) | `0.9757` | `0.9830` | `0.30` | `-0.0076` `[-0.0215, +0.0000]` | `0.5000` (`1.000`) | `0.5000` | **PASS** / **FAIL** |
| `prune_dg` | `0.9896 ± 0.0258` (min `0.917`, 10/10) | `0.9757` | `0.9826` | `0.30` | `-0.0083` `[-0.0236, +0.0000]` | `0.5000` (`1.000`) | `0.5000` | **PASS** / **PASS (pt-est, post-hoc)** |
| `prune_fg` | `0.9979 ± 0.0034` (min `0.993`, 10/10) | `0.9840` | `0.9910` | `0.20` | `+0.0000` `[+0.0000, +0.0000]` | `1.000` (`1.000`) | `1.000` | **PASS** / **FAIL** |
| `full_minus_sensory_mu` | `0.9979 ± 0.0034` (min `0.993`, 10/10) | `0.9674` | `0.9826` | `0.40` | `+0.0000` `[-0.0021, +0.0021]` | `1.000` (`1.000`) | `1.000` | PASS *(control)* |
| `freeze_theta` | `0.9688 ± 0.0347` (min `0.896`, 9/10) | `0.9750` | `0.9719` | `0.50` | `-0.0292` `[-0.0521, -0.0104]` | `0.00391` (`0.0234`) | `0.00391` | FAIL *(control)* |

### `ov = 0.90` (`R = 24`, Fresh `231–240`)

| Arm | `A_after_B` (mean ± SD, min, ≥0.90) | `B_after_B` | `overall` | `ndCol/8` | `ΔA2 vs full` [95% Boot CI] | Exact $2^{10}$ Perm `p` (Holm) | Approx. Wilc `p`* | Gate (`by ov` / overall) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **`full_v2_2`** | `0.9785 ± 0.0257` (min `0.917`, 10/10) | `0.9736` | `0.9760` | `0.20` | ref | ref | ref | Reference |
| `prune_dfg` | `0.9271 ± 0.0587` (min `0.833`, 6/10) | `0.9694` | `0.9483` | `0.50` | `-0.0514` `[-0.0868, -0.0181]` | `0.0234` (`0.0938`) | `0.0273` | **FAIL** / **FAIL** |
| `prune_df` | `0.9132 ± 0.0632` (min `0.833`, 5/10) | `0.9674` | `0.9403` | `0.60` | `-0.0653` `[-0.1062, -0.0264]` | `0.0156` (`0.0781`) | `0.0195` | **FAIL** / **FAIL** |
| `prune_dg` | `0.9750 ± 0.0300` (min `0.917`, 10/10) | `0.9771` | `0.9760` | `0.20` | `-0.0035` `[-0.0201, +0.0097]` | `0.8125` (`0.8125`) | `1.000` | **PASS** / **PASS (pt-est, post-hoc)** |
| `prune_fg` | `0.9479 ± 0.0565` (min `0.826`, 9/10) | `0.9889` | `0.9684` | `0.40` | `-0.0306` `[-0.0646, -0.0056]` | `0.0625` (`0.1875`) | `0.0547` | **FAIL** / **FAIL** |
| `full_minus_sensory_mu` | `0.9917 ± 0.0055` (min `0.979`, 10/10) | `0.9743` | `0.9830` | `0.30` | `+0.0132` `[-0.0000, +0.0299]` | `0.1562` (`0.3125`) | `0.2188` | PASS *(control)* |
| `freeze_theta` | `0.5951 ± 0.0466` (min `0.535`, 0/10) | `0.8417` | `0.7184` | `7.00` | `-0.3833` `[-0.4104, -0.3569]` | `0.00195` (`0.0117`) | `0.00195` | FAIL *(control)* |

### Test 1 Key Findings (Programmatically Verified)

1. **`prune_dfg` is REJECTED; failure rests on the pre-registered `-0.02` margin (not Holm `p < 0.05`):** At `ov = 0.90`, `prune_dfg` drops `A_after_B` by `-0.0514` (`6/10 >= 0.90`; raw `p = 0.0234`, Holm `p = 0.0938`), `prune_df` by `-0.0653` (`5/10`; raw `p = 0.0156`, Holm `p = 0.0781`), and `prune_fg` by `-0.0306` (`9/10`; raw `p = 0.0625`, Holm `p = 0.1875`). None of the three arms dropping `f` (`repel_lr`) is significant at `alpha = 0.05` after 6-arm Holm correction, but all three fail the pre-registered `-0.02` effect-size gate.
2. **Direct single-factor evidence for `repel_lr` (**post-hoc** `prune_dg - prune_dfg`):** `prune_dg` and `prune_dfg` differ ONLY in `repel_lr` (`0.08` vs `0.0`). At `ov = 0.90`, `prune_dg - prune_dfg` is **`+0.0479`** (`8/8` non-tied seeds positive, `2` ties, exact $2^{10}$ perm **`p = 0.00781`**; `95% CI [+0.0174, +0.0826]`). **`~93%`** of this gain (`+0.0444` of `+0.0479`) comes from cross-world near-duplicates `A_cross_dup_0_3` (`prune_dfg = 0.806` vs `prune_dg = 0.940` vs `full_v2_2 = 0.948`), with the remaining `+0.0035` from `A_within_dup_4_7` (`0.975` / `0.985` / `0.988`) and `A_indep_8_11 = 1.000` for all three. At `ov = 0.80`, `prune_dg - prune_dfg` is `-0.0007` (1 seed differs by `-1/144`, `p = 1.000`).
3. **`v2.3-dg` (`prune_dg`) is a *reduced sufficient configuration*, NOT proven minimal or non-inferior:** Applying `prune_dfg`'s point-estimate gate criteria post-hoc to `prune_dg`, it passes at both overlaps (`ov = 0.80`: `ΔA2 = -0.0083`, `p = 0.5000`; `ov = 0.90`: `ΔA2 = -0.0035`, raw/Holm `p = 0.8125`). However: (i) **non-inferiority at `-0.02` is NOT established**, because the 95% bootstrap lower bounds are `-0.0236` (`ov = 0.80`) and `-0.0201` (`ov = 0.90`), both below `-0.02`; (ii) no leave-one-out ablation has been run on the `prune_dg` background; (iii) `prune_dg` was selected **post-hoc** from the three fallback pairwise prunes; and (iv) `prune_dg` was NOT tested in Tests 2, 3b, 4, or 5.
4. **`sensory_mu` (`full_minus_sensory_mu`, `μ = +1.0`):** Under the **drive-derived mask** (`use_explicit_true_mask = False`), restoring `sensory_mu = +1.0` causes **no accuracy loss** (`ov = 0.80`: `ΔA2 = +0.0000`, `p = 1.000`; `ov = 0.90`: `A2 = 0.9917`, `ΔA2 = +0.0132`, nominally higher, raw `p = 0.1562`, Holm `p = 0.3125`). Its interaction with local `|q_s| > 1.15` amplitude gating was **NOT tested** in this packet (no arm combined `sensory_mu = +1.0` with `use_local_amp_mask = True`).
5. **`freeze_theta` qualification:** Freezing `reg_theta = 0.55` collapses `ov = 0.90` `A_after_B` to `0.5951` (`0/10 >= 0.90`, `ndCol = 7.00/8`, raw `p = 0.00195`, Holm `p = 0.0117`). However, because the selectivity penalty is `slope · max(reg_theta - match, 0)`, freezing `reg_theta` at `0.55` effectively silences the selectivity penalty as well AND triggers a plasticity cascade (`165.2` repel and `165.2` EP-damp events at `ov = 0.90`, vs `18.9` in `full_v2_2`). Thus `freeze_theta` demonstrates the necessity of mechanism 3 as a whole, not a clean isolation of `reg_theta` from `selectivity_slope`.

*Note: All SciPy `wilcoxon(..., method='exact')` p-values are approximate whenever paired differences contain ties or zeros; exact $2^{10}$ sign-flip permutation p-values are exact and primary.*

## 3. Test 2 — TRUE In-Conflict Revision of a *Shared* Same-Action Pair (`v2.2`, `prune_dfg`, `v2.1`)

**Scope:** Tested on `full_v2_2`, `prune_dfg`, and `v2_1_baseline` (**NOT** yet tested on `v2.3-dg`).  
**Setup:** Open #4 (`ov = 0.80`, `R = 24`, fresh `231–240`). Locate a same-action pair `(u, v)` sharing one modal register after A+B training, randomly select one twin `c*` via `crng`, and revise `c*` to `new_act != old_act` (28 trials).

### Three-Way Outcome Breakdown (`10/10` Seeds Shared a Cross-AB Same-Action Pair)

| Arm | Shared Before | Clean Split (`partner_after = 1.0`) | Harmful Split (Evicted Partner, `partner_after = 0.0`) | Overwrite in Place (`partner_after = 0.0`) | `rev_new` | `partner_drop` (mean ± SD) | `worst_drop_excl_partner` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `full_v2_2` | `10/10` | **`3/10`** | `2/10` | `5/10` | `1.000` | `0.700 ± 0.483` | `0.025` |
| `prune_dfg` | `10/10` | **`3/10`** | `2/10` | `5/10` | `1.000` | `0.700 ± 0.483` | `0.033` |
| `v2_1_baseline` | `10/10` | **`0/10`** | `0/10` | `10/10` | `1.000` | `1.000 ± 0.000` | `0.150` |

- **Primary paired comparison (`full_v2_2 - v2_1_baseline`, `n = 10`):** `Δpartner_drop = -0.300` (`95% CI [-0.600, +0.000]`, exact perm **`p = 0.2500`** — NOT significant); `Δworst_drop_excl_partner = -0.125` (`95% CI [-0.250, -0.025]`, exact perm **`p = 0.0938`**). `prune_dfg` shows **no detectable effect (identical per-seed outcomes)** on partner retention (`Δpartner_drop = 0.000`, `p = 1.000`).
- **Post-hoc stratification by revised twin recency:** Twin choice (`u` vs `v`) was randomized by `crng`. Revisions of the older World-A twin (`c* in {2, 3}`) achieved clean partner retention on **`3/3`** seeds (`231, 233, 239`), whereas revisions of the recent World-B twin (`c* in {14, 15}`) achieved clean retention on **`0/7`** seeds (two-sided **post-hoc** Fisher exact **`p = 1/120 ≈ 0.00833`**, `n = 10`).
- **Mechanistic caveat (unablated):** While logged `mean_gap` on negative revision trials aligns with this split (`+0.104` to `+0.202` on older-twin revisions vs `-0.011` to `+0.008` on recent-twin revisions), the code has two interacting recency tracks — `pos_key_lr = 0.22` (moving the key toward recent rewarded cues) and the `reg_pos_match` exponential moving average (`α = 0.25`, which centers on recent rewarded matches even if `pos_key_lr = 0`). Neither piece was separately ablated here.
- **Pairing caveat across arms:** Because each arm selects `c*` from its own `shared_same_pairs` pool using `crng`, `v2_1_baseline` revised a different cue than `full_v2_2` on seeds `232` (`c*=3` vs `15`) and `237` (`c*=15` vs `14`), as shown directly in the complete per-seed table below.

### Complete Per-Seed `shared_pair_revision` Table (All 3 Arms, Directly From `results.json`)

| Seed | `v2.2` Pair & `c*` (Phase) | `v2.2` Free | `v2.2` Reg `pre→(c*,p)` | `v2.2` Outcome | `v2.2` `th/rep` | `v2.2` `max_gap` (`mean`) | `v2.2` `p_drop` / `w_excl` | `dfg` `c*` & `p_drop` | `v2.1` `c*` & `p_drop` / `w_excl` |
|---:|---|---:|---|---|---:|---:|---:|---|---|
| 231 | `[2, 14]` `c*=2` (A-old) | 4 | `15→(14,15)` | **Clean split** | `1/1` | +0.133 (`+0.133`) | `0.000` / `0.000` | `c*=2` `0.000` | `c*=2` `1.000` / `0.167` |
| 232 | `[3, 15]` `c*=15` (B-rec) | 2 | `2→(2,2)` | Overwrite | `0/0` | +0.021 (`-0.011`) | `1.000` / `0.000` | `c*=15` `1.000` | `c*=3` `1.000` / `0.000` |
| 233 | `[3, 15]` `c*=3` (A-old) | 4 | `7→(11,7)` | **Clean split** | `1/1` | +0.202 (`+0.202`) | `0.000` / `0.000` | `c*=3` `0.000` | `c*=3` `1.000` / `0.000` |
| 234 | `[3, 15]` `c*=15` (B-rec) | 3 | `17→(17,17)` | Overwrite | `0/0` | +0.035 (`-0.004`) | `1.000` / `0.083` | `c*=15` `1.000` | `c*=15` `1.000` / `0.333` |
| 235 | `[3, 15]` `c*=15` (B-rec) | 4 | `18→(18,17)` | Harmful split | `1/1` | +0.053 (`-0.004`) | `1.000` / `0.000` | `c*=15` `1.000` | `c*=15` `1.000` / `0.000` |
| 236 | `[2, 14]` `c*=14` (B-rec) | 2 | `5→(5,5)` | Overwrite | `0/0` | +0.033 (`+0.006`) | `1.000` / `0.000` | `c*=14` `1.000` | `c*=14` `1.000` / `0.000` |
| 237 | `[2, 14]` `c*=14` (B-rec) | 4 | `14→(14,14)` | Overwrite | `0/0` | +0.025 (`+0.005`) | `1.000` / `0.000` | `c*=14` `1.000` | `c*=15` `1.000` / `0.583` |
| 238 | `[2, 14]` `c*=14` (B-rec) | 3 | `13→(13,13)` | Overwrite | `0/0` | +0.025 (`+0.008`) | `1.000` / `0.083` | `c*=14` `1.000` | `c*=14` `1.000` / `0.000` |
| 239 | `[3, 15]` `c*=3` (A-old) | 4 | `5→(9,5)` | **Clean split** | `1/1` | +0.104 (`+0.104`) | `0.000` / `0.083` | `c*=3` `0.000` | `c*=3` `1.000` / `0.333` |
| 240 | `[3, 15]` `c*=15` (B-rec) | 3 | `7→(7,22)` | Harmful split | `1/1` | +0.061 (`+0.008`) | `1.000` / `0.000` | `c*=15` `1.000` | `c*=15` `1.000` / `0.083` |

## 4. Test 3a — Steelmanned Fixed-Threshold Sweep (`pos_key_lr = 0.22` ON)

**Setup:** `Q2-Stress`, `R = 24`, fresh `231–240`, `ov = 0.80` and `0.90`. All four fixed thresholds `{0.85, 0.90, 0.93, 0.96}` run with `pos_key_lr = 0.22` ON and `carve_only_uncommitted = False, repel_lr = 0.0, mismatch_ep_scale = 1.0`. **Matched-background comparator:** Because fixed-threshold mode disables `d`, `f`, and `g`, the apples-to-apples adaptive comparator on the exact same background is **`prune_dfg`** (locked-runner secondary comparison shown first below, with `prune_dfg`'s own Test 1 Δ vs `full_v2_2` displayed in the right-hand columns), alongside `full_v2_2`.

| Overlap | Arm | `A2` | `B2` | **`overall`** | `ndCol/8` | `carvA` | `frag/24` | `purA / purB` | `ΔA2` vs **`prune_dfg`** (`p`) | `Δov` vs **`prune_dfg`** (`p`) | `ΔA2` vs `v2.2` (`p` / Holm) | `Δov` vs `v2.2` (`p`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `0.80` | **`prune_dfg` (matched bg)** | `0.990` | `0.976` | **`0.983`** | `0.30` | `12.1` | `0.8` | `0.994 / 0.994` | ref | ref | `-0.008` (`0.5000` / `1.000`) | `+0.000` (`1.000`) |
| `0.80` | **`full_v2_2` (adaptive)** | `0.998` | `0.967` | **`0.983`** | `0.40` | `12.3` | `0.6` | `0.997 / 0.993` | — | — | ref | ref |
| `0.80` | `fixed_085_poskey` | `1.000` | `0.967` | `0.983` | `0.30` | `12.4` | `0.3` | `0.997 / 0.998` | `+0.010` (`0.1250`) | `+0.000` (`1.000`) | `+0.002` (`0.2500` / `0.7500`) | `+0.001` (`0.8750`) |
| `0.80` | `fixed_090_poskey` | `0.995` | `0.718` | `0.857` | `2.10` | `20.3` | `5.4` | `0.950 / 0.899` | `+0.005` (`0.8125`) | `-0.126` (`0.00195`) | `-0.003` (`0.5000` / `1.000`) | `-0.126` (`0.00195`) |
| `0.80` | `fixed_093_poskey` | `0.998` | `0.182` | `0.590` | `3.40` | `24.0` | `18.9` | `0.769 / 0.549` | `+0.008` (`0.6875`) | `-0.393` (`0.00195`) | `+0.000` (`1.000` / `1.000`) | `-0.393` (`0.00195`) |
| `0.80` | `fixed_096_poskey` | `0.911` | `0.191` | `0.551` | `3.50` | `24.0` | `19.5` | `0.755 / 0.547` | `-0.079` (`0.0312`) | `-0.432` (`0.00195`) | `-0.087` (`0.0156` / `0.0625`) | `-0.432` (`0.00195`) |
| `0.90` | **`prune_dfg` (matched bg)** | `0.927` | `0.969` | **`0.948`** | `0.50` | `12.1` | `2.7` | `0.981 / 0.981` | ref | ref | `-0.051` (`0.0234` / `0.0938`) | `-0.028` (`0.0625`) |
| `0.90` | **`full_v2_2` (adaptive)** | `0.978` | `0.974` | **`0.976`** | `0.20` | `12.2` | `1.5` | `0.990 / 0.990` | — | — | ref | ref |
| `0.90` | `fixed_085_poskey` | `0.804` | `0.960` | `0.882` | `1.90` | `12.4` | `2.8` | `0.963 / 0.971` | `-0.123` (`0.00391`) | `-0.066` (`0.0137`) | `-0.174` (`0.00195` / `0.00781`) | `-0.094` (`0.00391`) |
| `0.90` | `fixed_090_poskey` | `0.953` | `0.753` | `0.853` | `2.20` | `20.4` | `5.5` | `0.945 / 0.924` | `+0.026` (`0.3633`) | `-0.095` (`0.00195`) | `-0.025` (`0.1133` / `0.2266`) | `-0.123` (`0.00195`) |
| `0.90` | `fixed_093_poskey` | `0.991` | `0.212` | `0.602` | `3.20` | `24.0` | `19.7` | `0.754 / 0.567` | `+0.064` (`0.00391`) | `-0.347` (`0.00195`) | `+0.013` (`0.2344` / `0.2344`) | `-0.374` (`0.00195`) |
| `0.90` | `fixed_096_poskey` | `0.928` | `0.201` | `0.565` | `3.70` | `24.0` | `20.4` | `0.738 / 0.524` | `+0.001` (`0.9922`) | `-0.384` (`0.00195`) | `-0.050` (`0.0469` / `0.1406`) | `-0.411` (`0.00195`) |

- **Matched-background result (`prune_dfg` comparator) at `ov = 0.90`:** Even against the weaker `prune_dfg` background, `fixed_085_poskey` loses **`ΔA2 = -0.1229`** (`p = 0.00391`) and **`Δoverall = -0.0663`** (`p = 0.0137`), while `fixed_090_poskey` loses **`Δoverall = -0.0948`** (`p = 0.00195`) due to World-A over-carving (`20.4/24`) starving World B (`B2 = 0.753`).
- **Corrected `full_v2_2` fragmentation profile (S1 repair):** From `results.json`, `full_v2_2` has `carved_after_A = 12.3` (`ov=0.80`) / `12.2` (`ov=0.90`), `frag = 0.6/24` / `1.5/24`, and `purity = 0.997 / 0.993` (`0.80`) and `0.990 / 0.990` (`0.90`). At `ov = 0.80`, `fixed_085_poskey` actually fragments *less* than `full_v2_2` (`0.3` vs `0.6` cues). Adaptive's genuine advantage is maintaining `A2` at `ov = 0.90` (`0.978` vs `0.804`, `p = 0.00195`) without suffering World-B starvation (`B2 = 0.974` vs `0.753` at `fixed_090`).
- **Self-match reference & scope of inference (R6):** For a unit quaternion with `σ = 0.22` noise renormalized back to $S^3$, radial noise is projected out, giving $\mathbb{E}[\cos] \approx 1 - \tfrac{3}{2}\sigma^2 \approx 0.927$. The only self-match scalar saved in `results.json` is the **shared-register EMA (`reg_pos_match_before_rev`) in Open #4 (`n = 10`)**, which averages **`0.9395 ± 0.0063`** (range `[0.9291, 0.9489]`). **Q2-Stress's per-trial self-match distribution was NOT logged**, so the over-carving mechanism at fixed thresholds `>= 0.90` (`carved_after_A = 20.3–24.0`) is **inferred from the carved-register counts, not directly measured** from per-trial match logs.
- **Scope qualification (pre-specified best-fixed reporting, criterion undefined in lock):** Over the four tested grid points **`{0.85, 0.90, 0.93, 0.96}`**, the best single fixed threshold by min/mean overall accuracy is `fixed_085_poskey` (`overall = 0.983` at `0.80`, `0.882` at `0.90`; trailing `full_v2_2` at `0.90` by `-0.0941`, **`p = 0.00391`**). The untested **`0.86–0.89`** interval (between under-splitting `0.85` and over-carving `0.90`) and the fixed maturity gate (`fixed_commit_kw_mult = 220.0`) were not swept.

## 5. Test 3b — Yoked-Reward Control on Open #4 (`R = 24` and `R = 20`)

**Scope:** Tested on `full_v2_2`, `full_yoked_reward`, `prune_dfg`, `fixed_085_poskey`, and (`R=24`) `v2_1_baseline` (**NOT** yet tested on `v2.3-dg`).  
**Verdict:** **PARTIAL PASS** — pre-registered `R = 24` `selectivity_index` and `R = 20` `overall_acc` pass at `p = 0.00195` (`R = 20` `selectivity_index` is descriptive), **but the pre-registered `R = 20` conjunction endpoint (`overall_acc AND B_after_B`, each at `p < 0.01`) was MISSED** because `B_after_B` came in at exact perm **`p = 0.0703`** (`ΔB2 = +0.0438`).  
**Confound disclosure (verified in `su2_organism_v23.py`):** In `full_yoked_reward`, Answer EP always uses the TRUE binary reward *sign*, **but** when the donor's yoked reward is `0` on a committed register with `gap > mismatch_gap`, the pattern-separation block sets `ep_scale_per_reg[m] = mismatch_ep_scale = 0.05`, scaling the magnitude of the true-reward Answer EP update `dQ_mh`. Therefore yoking tests the entire pattern-separation reward channel (including its EP-damping interaction), not an isolated single component; running yoking on `v2.3-dg` (where `g` is off) would remove this confound.

### `R24_ov080` (`ov = 0.80`, Fresh `231–240`)

| Arm | `A2` | `B2` | **`overall`** | `uniq` | `diff_sh/4` | `same_sh/4` | **`sel_idx` (mean ± SD)** |
|---|---:|---:|---:|---:|---:|---:|---:|
| `full_v2_2` | `1.0000` | `1.0000` | **`1.0000`** | `20.50` | `0.00` | `3.50` | **`+0.8750 ± 0.1768`** |
| `full_yoked_reward` | `0.9083` | `0.9583` | **`0.9333`** | `20.00` | `1.50` | `2.50` | **`+0.2500 ± 0.2635`** |
| `prune_dfg` | `0.9979` | `1.0000` | **`0.9990`** | `20.40` | `0.00` | `3.60` | **`+0.9000 ± 0.1748`** |
| `fixed_085_poskey` | `0.9993` | `1.0000` | **`0.9997`** | `23.40` | `0.10` | `0.50` | **`+0.1000 ± 0.1748`** |
| `v2_1_baseline` | `0.7507` | `0.9174` | **`0.8340`** | `16.50` | `3.60` | `3.90` | **`+0.0750 ± 0.1687`** |

- **Paired `full_v2_2 - full_yoked_reward`:** `Δsel_idx = +0.6250` *(pre-registered)* (`CI [+0.475, +0.775]`, perm `p = 0.00195`), `Δoverall = +0.0667` (`CI [+0.0458, +0.0875]`, perm `p = 0.00391`), `ΔA2 = +0.0917` (`p = 0.00391`), `ΔB2 = +0.0417` (`CI [+0.0167, +0.0667]`, perm **`p = 0.0625`**, approx. Wilc `p = 0.0625`).
- **Paired `full_v2_2 - fixed_085_poskey`:** `Δsel_idx = +0.7750` (`p = 0.00391`), `Δoverall = +0.0003` (`p = 1.000`), `ΔB2 = +0.0000` (`p = 1.000`).

### `R20_ov080` (`ov = 0.80`, Fresh `231–240`)

| Arm | `A2` | `B2` | **`overall`** | `uniq` | `diff_sh/4` | `same_sh/4` | **`sel_idx` (mean ± SD)** |
|---|---:|---:|---:|---:|---:|---:|---:|
| `full_v2_2` | `1.0000` | `0.9604` | **`0.9802`** | `19.70` | `0.30` | `3.80` | **`+0.8750 ± 0.2700`** |
| `full_yoked_reward` | `0.8806` | `0.9167` | **`0.8986`** | `19.20` | `2.30` | `2.20` | **`-0.0250 ± 0.2751`** |
| `prune_dfg` | `0.9979` | `0.9569` | **`0.9774`** | `19.80` | `0.40` | `3.70` | **`+0.8250 ± 0.2899`** |
| `fixed_085_poskey` | `0.9917` | `0.7965` | **`0.8941`** | `19.50` | `1.50` | `1.70` | **`+0.0500 ± 0.3291`** |

- **Paired `full_v2_2 - full_yoked_reward`:** `Δsel_idx = +0.9000` *(descriptive)* (`CI [+0.700, +1.100]`, perm `p = 0.00195`), `Δoverall = +0.0816` (`CI [+0.0556, +0.1083]`, perm `p = 0.00195`), `ΔA2 = +0.1194` (`p = 0.00195`), `ΔB2 = +0.0438` (`CI [+0.0021, +0.0833]`, perm **`p = 0.0703`**, approx. Wilc `p = 0.0195`).
- **Paired `full_v2_2 - fixed_085_poskey`:** `Δsel_idx = +0.8250` (`p = 0.00391`), `Δoverall = +0.0861` (`p = 0.00195`), `ΔB2 = +0.1639` (`p = 0.00195`).

- **Where the accuracy gain actually lives:** At `R = 24`, adaptive `full_v2_2` (`1.000`) gains **zero accuracy** over `fixed_085_poskey` (`1.000`); `full_yoked_reward` (`0.933`) shows that mis-rewarded plasticity degrades accuracy, not that adaptive gating raises `R = 24` accuracy. The accuracy gain appears specifically under capacity pressure (`R = 20`, 4 forced collisions), where the **cleanest unconfounded evidence (**post-hoc**, identical background with `g` OFF in both)** is **`prune_dfg - fixed_085_poskey`**: **`Δoverall = +0.0833`** (`10/10` seeds up, `CI [+0.0542, +0.1163]`, exact perm **`p = 0.00195`**) and **`ΔB_after_B = +0.1604`** (`9/10` seeds up, `1/10` down, exact perm **`p = 0.00391`**).

### Per-Seed True vs. Donor Reward Rates in `full_yoked_reward` (From `results.json`)

Cyclic yoking matches the `full_v2_2` cohort's reward rate exactly, while the yoked arm's pattern-separation block experienced donor reward rates averaging `+0.051` (`R=24 A`), `+0.059` (`R=24 B`), `+0.052` (`R=20 A`), and `+0.079` (`R=20 B`) above its own degraded realized training accuracy.

| Seed | Donor | `R=24` True A / Donor A | `R=24` True B / Donor B | `R=20` True A / Donor A | `R=20` True B / Donor B |
|---:|---:|---:|---:|---:|---:|
| 231 | 232 | `0.914 / 0.905` | `0.870 / 0.917` | `0.843 / 0.944` | `0.792 / 0.935` |
| 232 | 233 | `0.836 / 0.954` | `0.833 / 0.954` | `0.861 / 0.942` | `0.843 / 0.924` |
| 233 | 234 | `0.873 / 0.926` | `0.954 / 0.944` | `0.944 / 0.935` | `0.822 / 0.919` |
| 234 | 235 | `0.843 / 0.917` | `0.840 / 0.919` | `0.852 / 0.903` | `0.852 / 0.924` |
| 235 | 236 | `0.856 / 0.938` | `0.817 / 0.940` | `0.843 / 0.914` | `0.850 / 0.801` |
| 236 | 237 | `0.935 / 0.919` | `0.907 / 0.903` | `0.847 / 0.928` | `0.850 / 0.863` |
| 237 | 238 | `0.831 / 0.914` | `0.903 / 0.926` | `0.933 / 0.938` | `0.815 / 0.924` |
| 238 | 239 | `0.847 / 0.924` | `0.877 / 0.956` | `0.933 / 0.926` | `0.771 / 0.928` |
| 239 | 240 | `0.873 / 0.935` | `0.870 / 0.931` | `0.847 / 0.926` | `0.780 / 0.840` |
| 240 | 231 | `0.938 / 0.921` | `0.863 / 0.938` | `0.856 / 0.921` | `0.792 / 0.900` |

## 6. Test 4 — Graded-Input, Masked-Noise, and Gain-Scaled SF1 Stress Test (`v2.2` Only)

**Scope:** Tested on `full_v2_2` only (**NOT** tested on `v2.3-dg`, and **NOT** tested with `sensory_mu = +1.0`).  
**Pre-registered Failure Prediction — EXPLICITLY FALSIFIED:** We pre-registered that `j_local_amp_no_mask` (`|q_s| > 1.15`) would FAIL the equivalence criterion (`settle_site_agreement < 0.99 OR abs(ΔA2) >= 0.03 OR abs(ΔB2) >= 0.03`) under `graded_u025_100` and `masked_noise_035`. In fact, **`fixed_115_fails_prereg_equiv = false` in `5/5` conditions**. However, bootstrap 95% CIs cross `±0.03` in **`3/5` conditions (`nominal_1x, graded_u025_100, masked_noise_035`)** — e.g., under `graded_u025_100`, `ΔA2 = -0.0146 [-0.0382, +0.0035]` and `ΔB2 = +0.0167 [-0.0021, +0.0417]`, and under `nominal_1x` and `masked_noise_035` `ΔB2` CIs reach `+0.050` — so **equivalence holds on point estimates only, NOT as established non-inferiority**.

| Condition | Arm | `A2` | `B2` | Prereg Site Agr (FN / FP) | Secondary Settle Vec Agr | Secondary Comp Step Site / Vec Agr | Secondary Censored Ramp (/75) | Fresh `minD` global (mean) | Fresh `maxU` global (mean) | `ΔA2` / `ΔB2` [95% CI] | Prereg Fail Flag |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| `nominal_1x` | `explicit_mask` | `0.998` | `0.967` | `1.00000` (0 / 0) | `1.0000` | `1.0000` / `1.0000` | `0.00` | `1.730` (`1.789`) | `0.937` (`0.608`) | ref | — |
| `nominal_1x` | **`j_local_115`** | `0.998` | `0.984` | `1.00000` (0 / 0) | `1.0000` | `0.9400` / `0.9200` | `6.00` | `1.711` (`1.789`) | `0.902` (`0.609`) | `+0.000` `[+0.000, +0.000]` / `+0.017` `[+0.000, +0.050]` | **`False`** |
| `nominal_1x` | `j_rel_045` *(sec.)* | `0.998` | `0.967` | `0.99964` (0 / 123) | `0.9976` | `0.9700` / `0.9600` | `3.00` | `1.730` (`1.789`) | `0.930` (`0.608`) | `+0.000` `[+0.000, +0.000]` / `+0.000` `[+0.000, +0.000]` | *(secondary)* |
| `graded_u025_100` | `explicit_mask` | `0.988` | `0.934` | `1.00000` (0 / 0) | `1.0000` | `1.0000` / `1.0000` | `0.00` | `0.924` (`1.222`) | `0.925` (`0.597`) | ref | — |
| `graded_u025_100` | **`j_local_115`** | `0.974` | `0.951` | `0.99166` (2868 / 0) | `0.8858` | `0.8749` / `0.5571` | `31.83` | `0.954` (`1.220`) | `0.904` (`0.597`) | `-0.015` `[-0.038, +0.003]` / `+0.017` `[-0.002, +0.042]` | **`False`** |
| `graded_u025_100` | `j_rel_045` *(sec.)* | `0.989` | `0.916` | `0.99931` (0 / 236) | `0.9945` | `0.9487` / `0.8455` | `11.59` | `0.953` (`1.222`) | `0.943` (`0.597`) | `+0.001` `[-0.003, +0.005]` / `-0.018` `[-0.051, +0.015]` | *(secondary)* |
| `masked_noise_035` | `explicit_mask` | `0.998` | `0.967` | `1.00000` (0 / 0) | `1.0000` | `1.0000` / `1.0000` | `0.00` | `1.732` (`1.789`) | `1.226` (`0.911`) | ref | — |
| `masked_noise_035` | **`j_local_115`** | `0.998` | `0.984` | `0.99996` (0 / 14) | `0.9994` | `0.9400` / `0.9197` | `6.00` | `1.731` (`1.789`) | `1.226` (`0.911`) | `+0.000` `[+0.000, +0.000]` / `+0.017` `[+0.000, +0.050]` | **`False`** |
| `masked_noise_035` | `j_rel_045` *(sec.)* | `0.992` | `0.958` | `0.88907` (0 / 38093) | `0.1054` | `0.9181` / `0.4636` | `3.00` | `1.730` (`1.787`) | `1.228` (`0.914`) | `-0.006` `[-0.012, -0.002]` / `-0.010` `[-0.026, +0.000]` | *(secondary)* |
| `gain_05x` | `explicit_mask` | `0.988` | `0.958` | `1.00000` (0 / 0) | `1.0000` | `1.0000` / `1.0000` | `0.00` | `1.287` (`1.417`) | `0.908` (`0.589`) | ref | — |
| `gain_05x` | **`j_local_115`** | `0.980` | `0.966` | `1.00000` (0 / 0) | `1.0000` | `0.8855` / `0.8400` | `12.00` | `1.287` (`1.417`) | `0.907` (`0.591`) | `-0.008` `[-0.025, +0.002]` / `+0.008` `[-0.002, +0.025]` | **`False`** |
| `gain_05x` | `j_rel_045` *(sec.)* | `0.986` | `0.963` | `0.94351` (0 / 19424) | `0.6662` | `0.9500` / `0.9333` | `5.00` | `1.295` (`1.416`) | `0.940` (`0.597`) | `-0.001` `[-0.027, +0.024]` / `+0.005` `[-0.010, +0.025]` | *(secondary)* |
| `gain_20x` | `explicit_mask` | `0.998` | `0.967` | `1.00000` (0 / 0) | `1.0000` | `1.0000` / `1.0000` | `0.00` | `2.224` (`2.262`) | `0.966` (`0.625`) | ref | — |
| `gain_20x` | **`j_local_115`** | `0.998` | `0.967` | `1.00000` (0 / 0) | `1.0000` | `0.9700` / `0.9600` | `3.00` | `2.224` (`2.262`) | `0.983` (`0.626`) | `+0.000` `[+0.000, +0.000]` / `+0.000` `[+0.000, +0.000]` | **`False`** |
| `gain_20x` | `j_rel_045` *(sec.)* | `0.998` | `0.967` | `1.00000` (0 / 0) | `1.0000` | `0.9800` / `0.9733` | `2.00` | `2.224` (`2.262`) | `0.983` (`0.626`) | `+0.000` `[+0.000, +0.000]` / `+0.000` `[+0.000, +0.000]` | *(secondary)* |

### Secondary Diagnostic Breakdown & Censoring Disclosure (Test 4)

- **Censoring in the `31.83`-step graded mean (R5):** Inside `_nb_step_competition_v23`, `first_agree_step` is recorded as `75` whenever the 16-site mask vector **never** agrees across steps `0..74`. Thus `31.83` is a **censored mean**, NOT an uncensored ramp time, and the censored fraction $f_c$ is **not identified from `results.json`**: the settle-phase disagreement (`11.42%`, from `2,868` missed sites = `0.83%` of settle sites) comes from a **different phase and denominator** than competition `first_agree_step`, and step-vector agreement (`0.5571`) carries essentially the same aggregate information as `1 - 31.83/75 = 0.5756`. Writing $31.83 = 75 f_c + (1 - f_c) \bar{r}_u$ is **illustrative only**; per-call `first_agree_step` histograms are needed to separate right-censored (`== 75`) calls from the uncensored ramp distribution. By contrast, the fixed-gain ramps (`6.0` at `1×`, `12.0` at `0.5×`, `3.0` at `2×`) have `1.0000` settle vector agreement and follow directly from `1.15 / (dt · |drive|)` plus damping.
- **Observed overlap & apples-to-apples amplitude check:** In the explicit-mask `graded_u025_100` run, the global minimum driven amplitude (`0.924`) and global maximum undriven amplitude (`0.925`) show an **observed overlap** at the extreme tails. On `nominal_1x`, the fresh **mean of the per-settle maximum undriven amplitude** is **`0.609`** (consistent with Track 2c's dev typical range up to `0.67`), while the **global maximum across all settles/seeds** reaches `0.902` (vs global minimum driven `1.711`).
- **Secondary relative threshold (`j_rel_amp_045_secondary`, disclosed non-site-local pooled max):** Recovers graded vector agreement (`0.9945`, `0` FN) but degrades sharply under `masked_noise_035` (`38,093` FP, `vec = 0.1054`) and `gain_05x` (`19,424` FP, `vec = 0.6662`).
- **Remaining global scope:** `key_matches_driven` still normalizes by pooled sensory norm `s_drv_norm` across active sites.

## 7. Test 5 — `R = 28` Room Test & Reversed `B->A` Phase Order (`v2.2` Only, `ov = 0.80`)

**Scope:** Tested on `full_v2_2` only (**NOT** yet tested on `v2.3-dg`).  
**Verdict:** **PARTIAL — collisions → `0/80` and `B2 → 1.000` as predicted (`p = 0.25`, underpowered); pre-registered orphan reduction NOT met (`0.40 → 0.50`).**

| Regime (`full_v2_2`, `ov=0.80`) | `phase1_end` | `phase2_end` | `A_after_B` | `B_after_B` | `wA_col/2` | `wB_col/2` | `xAB_col/4` | `ndCol/8` | `uniq/24` | `orphans` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `R24_AB` (Test 1 ref) | `0.998` | `0.967` | `0.998` | `0.967` | `0.00` | `0.30` | `0.10` | `0.40` | `23.6` | `0.40` |
| **`R28_AB` (4 spare)** | `0.999` | `1.000` | `0.999` | `1.000` | `0.00` | `0.00` | `0.00` | `0.00` | `24.0` | `0.50` |
| `R24_BA` (reversed B→A) | `0.992` | `0.985` | `0.985` | `0.992` | `0.10` | `0.00` | `0.20` | `0.30` | `23.7` | `0.30` |

- **Paired `R28 - R24`:** `ΔB_after_B = +0.0326` (`CI [+0.0000, +0.0667]`, exact perm **`p = 0.2500`** — underpowered because `7/10` seeds are already at `1.000` in `R24`, while all `3/3` colliding seeds `235, 237, 238` jump from `0.924 / 0.917 / 0.833` to `1.000 / 1.000 / 1.000` and total collisions drop from `4/80` to `0/80`).
- **Missed pre-registered sub-prediction (`orphaned_registers`):** Pre-registered hypothesis (a) predicted that `R = 28` would reduce *both* `within_B_collisions` **and** `orphaned_registers` toward 0. In fact, `orphaned_registers` rose from `0.40` (`R=24`) to `0.50` (`R=28`, `Δ = +0.10`, `p = 1.000`), with `5/10` seeds carving `25` registers while `24` win at eval.
- **Transient orphan hypothesis *(untested)*:** One plausible interpretation is that noisy early carving occasionally strands ~0.4–0.5 transient registers per run — harmless when 4 spare registers exist (`R = 28`), but forcing a last-phase collision when headroom is zero (`R = 24`). Reversing training order (`R24_BA`) is descriptively consistent (`within_B_col` drops to `0.00/2`, `within_A_col` rises to `0.10/2`, `cross_AB_col` rises from `0.10` to `0.20/4`), though this transient-orphan hypothesis was not directly ablated or logged trial-by-trial.

## 8. Test 6 — True State-Level `np.array_equal` Differential Parity (Opus M3 Repair)

Read-only import of frozen `/Users/parzival/workspace/foundation-scratch/su2_organism_v2_1/su2_organism.py`, comparing raw `float64` state arrays across all 4 checkpoints (`after_init`, `after_world_A`, `after_world_B`, `after_revision`):

| Differential Parity Check | Arrays Checked | All 4 Phases `np.array_equal`? | `global_max_abs_diff` | PIDs (`ref` vs `got`) |
|---|---|---:|---:|---|
| `seed 201`: `v23_baseline` vs frozen `v2.1` | `Q, key_weight, q, bells` | **`True`** | **`0.000e+00`** | `20847` vs `20847` |
| `seed 231` (fresh): `v23_baseline` (main) vs frozen `v2.1` | `Q, key_weight, q, bells` | **`True`** | **`0.000e+00`** | `20847` vs `20847` |
| `seed 231` (fresh): `v23_baseline` (child) vs frozen `v2.1` | `Q, key_weight, q, bells` | **`True`** | **`0.000e+00`** | `20847` vs `21677` |
| `seed 231` (fresh): `v23_baseline` child vs main | `Q, key_weight, reg_theta, reg_pos_trace, reg_pos_match, q, bells` | **`True`** | **`0.000e+00`** | `20847` vs `21677` |
| `seed 231` (fresh): `full_v2_2` child vs main | `Q, key_weight, reg_theta, reg_pos_trace, reg_pos_match, q, bells` | **`True`** | **`0.000e+00`** | `20847` vs `21677` |

In addition, `v23_baseline` `reg_theta` remained identically `0.48` (`ff_floor`) on both seeds (`seed_201 = True`, `seed_fresh = True`).

## 9. Recommended Reduced Sufficient Configuration (`v2.3-dg`) & Artifacts

- **Reduced sufficient configuration (`v2.3-dg` = `prune_dg`):** Retains 5 mechanisms (`use_driven_match`, `ff_exclude_self`, reward-adapted `reg_theta` + `selectivity_slope`, `pos_key_lr`, and `repel_lr = 0.08`) while dropping `carve_only_uncommitted` (`d`) and `mismatch_ep_scale` (`g`). Verified in Test 1 ONLY (point-estimate gate PASS when `prune_dfg`'s criteria are applied post-hoc; non-inferiority at `-0.02` and minimality not yet established; Tests 2–5 measured on `v2.2`/`prune_dfg` only).
- **Artifacts:**
  - [su2_organism_v23.py](file:///Users/parzival/workspace/foundation-scratch/su2_pattern_sep_v2_3/su2_organism_v23.py)
  - [run_v23_confirmatory.py](file:///Users/parzival/workspace/foundation-scratch/su2_pattern_sep_v2_3/run_v23_confirmatory.py)
  - [generate_report.py](file:///Users/parzival/workspace/foundation-scratch/su2_pattern_sep_v2_3/generate_report.py)
  - [PREREG_LOCK_orig_184034Z.json](file:///Users/parzival/workspace/foundation-scratch/su2_pattern_sep_v2_3/PREREG_LOCK_orig_184034Z.json) & [fresh_run_orig_184034Z.log](file:///Users/parzival/workspace/foundation-scratch/su2_pattern_sep_v2_3/fresh_run_orig_184034Z.log) (original pre-touch pre-registration & Run 1 log)
  - [PREREG_LOCK.json](file:///Users/parzival/workspace/foundation-scratch/su2_pattern_sep_v2_3/PREREG_LOCK.json) & [fresh_run.log](file:///Users/parzival/workspace/foundation-scratch/su2_pattern_sep_v2_3/fresh_run.log) (post-visibility rerun lock & Run 2 log)
  - [results.json](file:///Users/parzival/workspace/foundation-scratch/su2_pattern_sep_v2_3/results.json)
  - [REPORT.md](file:///Users/parzival/workspace/foundation-scratch/su2_pattern_sep_v2_3/REPORT.md)
