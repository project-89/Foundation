# Wave 5 Track 5D (`d407_v1_true_holonomy`) — Addendum §5A: Post-Hoc Adversarial Audit & Repairs

> **POST-HOC AUDIT LABEL:** Every analysis in this addendum is **post-hoc and read-only** over the locked `d407` run artifacts (`runs/d407_fresh_s286..300.json`, `runs/n4_v1.json`, `PREREG_LOCK.json`, `results.json`, `REPORT.md`). Zero new simulations were run. All **23/23** locked files in `manifest_sha256.json` remain bit-identical (`0` mismatches).

---

## §5A.1 (`A1` [BLOCKING]) — Clearing `v1` Repo HEAD Drift, Lock Anchor & `-O` Scope

- **Lock SHA-256 (`PREREG_LOCK.json`):** `b0b0eee791d0c5c79aa82eeb367376ccd168764bda17de1fb1706e50592f26c8` (locked `2026-11-27T02:52:17Z`; local self-attested in `manifest_sha256.json` prior to promotion commit, not anchored to an external pre-run git commit).
- **HEAD drift explanation:** `PREREG_LOCK.json` recorded repo HEAD `c51950498ea0f59e07a378c673cf1123cb0608d9` (`c51950498`); all 15 fresh runs started between `2026-11-27T02:52:30Z` and `2026-11-27T05:47:09Z` with `git_head = c51950498ea0f59e07a378c673cf1123cb0608d9` (`c51950498` match: `True`). Between the launch of the runs and `generate_report.py` (`live_head = 0b4a46d57fc721ed34ab8834774c6549eb0018d6`), only non-Python Lean 4 / formal-map commits landed in the shared repo:
  - `0b4a46d57 views: refresh rendered views & formal declaration map for Wave 5 Lean 4 (1939 nodes)`
  - `43df12b66 lean: add Wave 5 Kramers antiunitary symmetry, explicit 2T->SO(3) adjoint double cover & zero-warning QuaternionSU2 (+4 nodes -> 1939, Opus 5.5 PASS)`
- **`git diff --stat c51950498 0b4a46d57 -- experiments/`:**
  ```text
  .../FORMAL_DECLARATION_MAP_2026-08-07.md           |    20 +-
   .../formal_map/formal_declaration_map.json         | 19938 ++++++++++---------
   .../formal_map/formal_declaration_map.tsv          |     4 +
   3 files changed, 10079 insertions(+), 9883 deletions(-)
  ```
- **Transitive import verification (`c51950498..0b4a46d57`):** `0` `.py` files changed across the entire repo; `0` files changed under `experiments/lm_core/organism/`. Even up to current HEAD `4a1471f12`, `0` core files in `experiments/lm_core/organism/` (outside sibling `studies/`) changed. `v1_core_tree_sha256` remained `792dbbc88011c6610f98845a5b84db19cf8f5f0cc830240247aa04f354156d7d` across lock, all 15 runs, and report.
- **`-O` flag scope (`sys_flags_optimize`):** All 15 fresh runs recorded `sys_flags_optimize = [0]` (`0`). Bit-for-bit `-O` determinism (`python3` vs `python3 -O`) was verified on `generate_report.py` and `posthoc_5A.py` only, not on simulation trajectories or `v1` core AST.

| Seed | `git_head` | `organism/` status | `start_utc` | `finish_utc` | Seconds | `optimize` |
|---|---|---|---|---|---|---|
| `286` | `c51950498ea0` | `clean` | `2026-11-27T02:52:30Z` | `2026-11-27T03:17:49Z` | `1518.9` | `0` |
| `287` | `c51950498ea0` | `clean` | `2026-11-27T03:17:49Z` | `2026-11-27T03:42:44Z` | `1495.0` | `0` |
| `288` | `c51950498ea0` | `clean` | `2026-11-27T03:42:44Z` | `2026-11-27T04:07:44Z` | `1500.5` | `0` |
| `289` | `c51950498ea0` | `clean` | `2026-11-27T04:07:44Z` | `2026-11-27T04:33:06Z` | `1521.5` | `0` |
| `290` | `c51950498ea0` | `clean` | `2026-11-27T04:33:06Z` | `2026-11-27T04:58:30Z` | `1524.4` | `0` |
| `291` | `c51950498ea0` | `clean` | `2026-11-27T04:58:30Z` | `2026-11-27T05:23:41Z` | `1511.1` | `0` |
| `292` | `c51950498ea0` | `clean` | `2026-11-27T05:23:41Z` | `2026-11-27T05:47:09Z` | `1407.3` | `0` |
| `293` | `c51950498ea0` | `clean` | `2026-11-27T05:47:09Z` | `2026-11-27T06:09:36Z` | `1347.4` | `0` |
| `294` | `c51950498ea0` | `clean` | `2026-11-27T02:52:30Z` | `2026-11-27T03:17:48Z` | `1518.1` | `0` |
| `295` | `c51950498ea0` | `clean` | `2026-11-27T03:17:48Z` | `2026-11-27T03:42:32Z` | `1483.8` | `0` |
| `296` | `c51950498ea0` | `clean` | `2026-11-27T03:42:32Z` | `2026-11-27T04:07:31Z` | `1498.8` | `0` |
| `297` | `c51950498ea0` | `clean` | `2026-11-27T04:07:31Z` | `2026-11-27T04:31:56Z` | `1465.2` | `0` |
| `298` | `c51950498ea0` | `clean` | `2026-11-27T04:31:56Z` | `2026-11-27T04:57:35Z` | `1539.7` | `0` |
| `299` | `c51950498ea0` | `clean` | `2026-11-27T04:57:35Z` | `2026-11-27T05:22:35Z` | `1499.9` | `0` |
| `300` | `c51950498ea0` | `clean` | `2026-11-27T05:22:35Z` | `2026-11-27T05:45:48Z` | `1393.2` | `0` |

---

## §5A.2 (`A2` [BLOCKING] & `A9`) — Restricted Promotable Claim Block & Terminology Repairs

All prose claims for `d407` adopt Opus 5.5 §9 verbatim with three terminology repairs: (i) `"pure M1' holonomy main effect"` -> **`comp-gate closure under fixed arbitration`**; (ii) `"g_v1 main effect"` -> **`full_local bundle`**; (iii) `"d403 comparator"` -> **`in-file d403-like comparator`** (`A9`: comparator fidelity was not replayed on archived `d403` seeds).

> **d407 (fresh seeds 286–300, n = 15; Holm m = 5; exact sign-flip p-values).**
>
> **C1 (H2, comp-gate closure under fixed arbitration).** After Set-A-Hard training and a 512-trial live-v1 stream, with arbitration fixed (`g_v1 = g_coh = g_mat = 1`), the `plaquette_holonomy` gate held mean `g_comp` at `3×10⁻⁵` on all 1,440 routed block-cue presentations. Coupled accuracy equalled op-off accuracy (`0.907`). The ungated operator (`J = 1.6`) lowered it to `0.651` (`13/2/0`, `p = 4/32768`, Holm `4.9×10⁻⁴`). *Scope:* the test was a 2×2 block that violates cancellation; no bridge cue was ever routed (`0/720`). By code trace, the gate closed through the cancellation or `β1` checks, not the phasor term. `M1'` added nothing over the `full_local` bundle (`Δ = +0.0014`, `p = 0.5`; `F1` and `F3` accuracies identical in `15/15`). This is not evidence of selectivity: on a valid disjoint second table the same gate opened in about `1/15` seeds (mean `0.071`).
>
> **C2 (H3, arm-level retention).** The `plaquette_holonomy`+`settled_edge_multi` arm lost less `G2` test accuracy than the in-file d403-like comparator arm:
> - after `G2_B_shared`: `+0.021` vs `−0.350` (`10/2/3`, `p = 11/4096`);
> - after `SetA_bridge2`: `+0.043` vs `−0.483` (`11/1/3`, `p = 2/4096`);
> - IUT Holm `p = 0.0081`.
>
> *Scope:* the arms differ in gate, readout and `G2` history. The `M1'+M2'` arm had `G2_pre = 0` in `6/15` seeds, where no loss is possible. New-task accuracy averaged `0.277` (bimodal split: `≥ 0.99` on `4/15` seeds vs `≤ 0.16` on `11/15`). *Post-hoc, exploratory:* in the 6 seeds where both arms had `G2_pre ≥ 0.9`, the `M1'+M2'` arm's `ΔG2` was `0` in `6/6` (`G2_B_shared`) and `5/6` (`SetA_bridge2`; s286 `−2/144`), vs comparator loss in `6/6` for each test (`p = 1/64` each). On the same seeds its `G2_B_shared` accuracy was `0.193` vs `0.500` (learned in `1/6` vs `2/6`).
>
> **C3 (H5, router).** On uncapped 256-cue × 64-rep standard streams, the `plaquette_core` router produced fewer routing triggers than the `per_slot` router in `15/15` seeds (`23` vs `926` pooled; `p = 1/32768`; Holm `1.5×10⁻⁴`). `B5` adversarial `G2` signed drift was `+0.005` (`mean |Δ| = 0.005` vs `G2_pre`, `0.000` vs `64_std`; see §5A.7). *Scope:* counts were identical in the common-base and end-to-end arms; the effect belongs to `router_mode`, not `M1'/M2'`.
>
> **C4 (negative results, promoted alongside).**
> - *H1 FAIL (Holm `0.326`):* `G2_pre 0.451`, disjoint `G2B 0.071`, `G2 > chance` `p = 0.163`. The `U5b` reduction (`0/360` vs `80/360`; `5/0/10`; raw `p = 1/32`) is not confirmed. `U5` and `U5_add6` were never routed.
> - *H4 FAIL (Holm `0.326`):* learned subset `4/1/1`, `p = 7/32`; mode-switched loss `0.166 > 0.05`. Switching to `M1'+M2'` lowered pre-stream `G2` from `0.472` to `0.310`.
>
> **Not promotable:**
> - `"true/label-free holonomy detector"`;
> - `"provably impossible U5c rejected"`;
> - `"unconfounded pure holonomy main effect"`;
> - `"40× false-trigger reduction by M1'+M2'"`;
> - `"settled banks protect against interference"`;
> - the `U5_add6` `"specificity trade-off"`;
> - both unverified root-cause attributions.

**Within-organism differential gating (exploratory, outcome-selected; not selectivity evidence):**
- Across all `n = 15` seeds, Base B `G2_pre = 0.4509`, `G2_post_SetA_hard = 0.4778`, and post-live `G2` was `F1 = 0.4574`, `F2 = 0.6653`, `F3 = 0.4690`, `F4 = 0.6894`.
- On the `6` seeds where Base B learned `G2` (`≥ 0.90`: `[286, 287, 292, 296, 299, 300]`), `F3_fixed_hol` simultaneously held Set-A-Hard `g_comp ≈ 3×10⁻⁵` (`0` flips) while retaining post-live `G2` mean **`1.0000`** (vs `G2_pre = 0.9977`, `G2_post_SetA = 0.9977`). This is consistent with Bank 0's gate staying open through Set-A-Hard and the live stream while Bank 1's stayed closed. It does not test selectivity: the seeds were selected on `G2_pre ≥ 0.90`, which is itself the open-gate signature (end-of-G2 `g_hol` `0.53–0.97`), and Bank 1 closed structurally (cancellation/`β1`; C1 scope).

---

## §5A.3 (`A3`, Exploratory) — `H1` Spurious-Table Telemetry (`U5b` & `U5c`, Both Arms)

- **`U5b` (`M1'` vs `d403-like`):** `M1'` routed `360/360` presentations (`15/15` seeds) with `0` flips, `mean cancel_min = 0.0000`, `mean H_hol = 0.0000`, `mean g_comp = 0.0001`; `d403-like` routed `360/360` with `80` flips (`mean g_comp = 0.2599`).
- **`U5c` (`M1'` vs `d403-like` — settling what closed `U5c`):** `M1'` routed `360/360` presentations (`15/15` seeds) with `0` flips (`d403-like`: `360/360` routed, `23` flips). Across the `15` factored `M1'` seeds, `cancel_min = 1.0` on `15/15` seeds (`mean cancel = 1.0000`), `mean phasor_hol_min = 0.7426`, `mean g_sep_hol = 0.1072`, and `mean H_hol = 0.1305` (`mean g_comp = 0.0072`). Per-seed binding factors on `U5c` (`O1`): `purity*live_fit ≈ 0` (with `phasor >= 0.65`) on `9/15` seeds; `phasor <= 0.30` on `3` seeds (`[294, 298, 300]`); `g_sep` alone on `[289]` (`H = 0.840`, `g_sep = 0.078 -> g_comp = 0.071`); and a mix on `[292, 293]`. Thus cancellation never closed `U5c`, while multiple closers acted across seeds (no confirmatory isolation of the phasor term).

| Seed | `U5b B` fact/flips (`gc`/`H`/`can`/`ph`/`sep`) | `U5b D` fact/flips (`gc`) | `U5c B` fact/flips (`gc`/`H`/`can`/`ph`/`sep`) | `U5c D` fact/flips (`gc`/`H`/`ph`/`sep`) |
|---|---|---|---|---|
| `286` | `24/0` (`0.000`/`0.000`/`0.00`/`0.000`/`0.008`) | `24/0` (`0.093`) | `24/0` (`0.000`/`0.000`/`1.00`/`0.856`/`0.106`) | `24/0` (`0.063`/`0.000`/`0.802`/`0.209`) |
| `287` | `24/0` (`0.000`/`0.000`/`0.00`/`0.000`/`0.011`) | `24/0` (`0.045`) | `24/0` (`0.000`/`0.000`/`1.00`/`0.999`/`0.002`) | `24/0` (`0.031`/`0.000`/`0.997`/`0.002`) |
| `288` | `24/0` (`0.000`/`0.000`/`0.00`/`0.000`/`0.986`) | `24/0` (`0.011`) | `24/0` (`0.000`/`0.000`/`1.00`/`0.861`/`0.012`) | `24/0` (`0.006`/`0.000`/`0.861`/`0.012`) |
| `289` | `24/0` (`0.000`/`0.000`/`0.00`/`0.957`/`0.015`) | `24/0` (`0.099`) | `24/0` (`0.071`/`0.840`/`1.00`/`0.998`/`0.078`) | `24/14` (`0.987`/`0.840`/`0.998`/`0.078`) |
| `290` | `24/0` (`0.000`/`0.000`/`0.00`/`0.337`/`0.970`) | `24/0` (`0.091`) | `24/0` (`0.000`/`0.000`/`1.00`/`0.952`/`0.017`) | `24/0` (`0.057`/`0.000`/`0.959`/`0.014`) |
| `291` | `24/0` (`0.000`/`0.000`/`0.00`/`0.251`/`0.957`) | `24/11` (`0.328`) | `24/0` (`0.000`/`0.000`/`1.00`/`0.918`/`0.001`) | `24/0` (`0.004`/`0.000`/`0.918`/`0.001`) |
| `292` | `24/0` (`0.000`/`0.000`/`0.00`/`0.539`/`0.100`) | `24/20` (`0.889`) | `24/0` (`0.027`/`0.583`/`1.00`/`0.909`/`0.089`) | `24/0` (`0.425`/`0.570`/`0.910`/`0.086`) |
| `293` | `24/0` (`0.000`/`0.000`/`0.00`/`0.000`/`0.879`) | `24/21` (`0.773`) | `24/0` (`0.009`/`0.401`/`1.00`/`0.644`/`0.202`) | `24/0` (`0.103`/`0.330`/`0.692`/`0.391`) |
| `294` | `24/0` (`0.000`/`0.000`/`0.00`/`0.000`/`0.095`) | `24/0` (`0.018`) | `24/0` (`0.000`/`0.000`/`1.00`/`0.000`/`0.324`) | `24/0` (`0.004`/`0.000`/`0.000`/`0.127`) |
| `295` | `24/0` (`0.000`/`0.000`/`0.00`/`0.127`/`0.935`) | `24/0` (`0.079`) | `24/0` (`0.000`/`0.000`/`1.00`/`0.746`/`0.003`) | `24/0` (`0.418`/`0.000`/`0.745`/`0.003`) |
| `296` | `24/0` (`0.000`/`0.000`/`0.00`/`0.000`/`0.961`) | `24/12` (`0.526`) | `24/0` (`0.000`/`0.000`/`1.00`/`0.978`/`0.029`) | `24/0` (`0.001`/`0.000`/`0.977`/`0.030`) |
| `297` | `24/0` (`0.000`/`0.000`/`0.00`/`0.000`/`0.069`) | `24/0` (`0.106`) | `24/0` (`0.000`/`0.000`/`1.00`/`0.975`/`0.008`) | `24/0` (`0.020`/`0.000`/`0.976`/`0.008`) |
| `298` | `24/0` (`0.000`/`0.000`/`0.00`/`0.000`/`0.426`) | `24/16` (`0.753`) | `24/0` (`0.000`/`0.000`/`1.00`/`0.000`/`0.215`) | `24/0` (`0.004`/`0.000`/`0.920`/`0.035`) |
| `299` | `24/0` (`0.000`/`0.000`/`0.00`/`0.000`/`0.019`) | `24/0` (`0.029`) | `24/0` (`0.000`/`0.000`/`1.00`/`1.000`/`0.009`) | `24/9` (`0.878`/`0.808`/`1.000`/`0.004`) |
| `300` | `24/0` (`0.000`/`0.000`/`0.00`/`0.684`/`0.535`) | `24/0` (`0.060`) | `24/0` (`0.001`/`0.133`/`1.00`/`0.301`/`0.514`) | `24/0` (`0.007`/`0.102`/`0.404`/`0.201`) |

---

## §5A.4 (`A4`, Exploratory) — `G2` Root-Cause Per-Seed Table

| Seed | `G2 A` | `G2 D` | `G2 B` | `B cat` | `H_hol` | `g_hol` | `can` | `phasor` | `g_sep` | `pur*live` | `set0` | `CB_sw` | `F3_G2` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `286` | `0.993` | `0.993` | `0.986` | `exact_rule_m` | `0.667` | `0.530` | `1.00` | `0.701` | `0.956` | `0.952` | `T` | `0.993` | `1.000` |
| `287` | `1.000` | `1.000` | `1.000` | `exact_rule_m` | `0.892` | `0.946` | `1.00` | `0.926` | `0.992` | `0.963` | `T` | `1.000` | `1.000` |
| `288` | `1.000` | `1.000` | `0.000` | `exact_rule_m` | `0.072` | `0.001` | `1.00` | `0.083` | `0.885` | `0.872` | `T` | `0.000` | `0.007` |
| `289` | `0.167` | `0.000` | `0.000` | `non_additive` | `0.000` | `0.000` | `1.00` | `0.000` | `0.724` | `—` | `F` | `0.000` | `0.000` |
| `290` | `0.167` | `0.000` | `0.000` | `non_additive` | `0.000` | `0.000` | `0.00` | `0.000` | `0.973` | `—` | `F` | `0.000` | `0.028` |
| `291` | `0.243` | `0.333` | `0.181` | `non_additive` | `0.771` | `0.502` | `1.00` | `0.923` | `0.613` | `0.835` | `T` | `0.007` | `0.257` |
| `292` | `0.000` | `1.000` | `1.000` | `exact_rule_m` | `0.956` | `0.974` | `1.00` | `0.967` | `0.995` | `0.989` | `T` | `0.000` | `1.000` |
| `293` | `1.000` | `1.000` | `0.431` | `exact_rule_m` | `0.614` | `0.363` | `1.00` | `0.664` | `0.936` | `0.925` | `T` | `0.472` | `0.569` |
| `294` | `0.326` | `0.000` | `0.000` | `non_additive` | `0.000` | `0.000` | `1.00` | `0.000` | `0.854` | `—` | `T` | `0.000` | `0.000` |
| `295` | `0.167` | `0.167` | `0.167` | `non_additive` | `0.954` | `0.706` | `1.00` | `1.000` | `0.722` | `0.954` | `T` | `0.167` | `0.167` |
| `296` | `0.000` | `1.000` | `1.000` | `exact_rule_m` | `0.835` | `0.895` | `1.00` | `0.861` | `0.984` | `0.970` | `T` | `0.000` | `1.000` |
| `297` | `0.000` | `0.000` | `0.000` | `non_additive` | `0.000` | `0.000` | `0.00` | `0.000` | `0.001` | `—` | `F` | `0.014` | `0.000` |
| `298` | `0.000` | `1.000` | `0.000` | `exact_rule_m` | `0.479` | `0.057` | `1.00` | `0.532` | `0.541` | `0.901` | `T` | `0.000` | `0.007` |
| `299` | `1.000` | `1.000` | `1.000` | `exact_rule_m` | `0.980` | `0.967` | `1.00` | `0.994` | `0.983` | `0.985` | `T` | `1.000` | `1.000` |
| `300` | `1.000` | `1.000` | `1.000` | `exact_rule_m` | `0.865` | `0.930` | `1.00` | `0.939` | `0.994` | `0.922` | `T` | `1.000` | `1.000` |

- **Empirical reading of `A4`:** Across all 9 `exact_rule_match` seeds in Base B (`286, 287, 288, 292, 293, 296, 298, 299, 300`), `cancel_min = 1.00` and derived `purity*live_fit` stayed high (`0.872–0.989`). On the 3 exact-rule-match seeds where Base B lost `G2` relative to Base D (`s288`: `0.000` vs `1.000`; `s293`: `0.431` vs `1.000`; `s298`: `0.000` vs `1.000`), **`phasor_hol_min` itself dropped** (`0.083`, `0.664`, `0.532`; plus `g_sep = 0.541` on `s298`), dragging `H_hol` to `0.072 / 0.614 / 0.479` and closing `g_hol` (`0.001 / 0.363 / 0.057`) — confirmed within-organism by the ungated factorial cells (`F2`/`F4` recover post-live `G2 = 1.000 / 1.000 / 1.000` vs `F3 = 0.007 / 0.569 / 0.007`). Non-uniform spacing of the 4 learned target phasors `c_a` on `S^1` (e.g., `min_gap_deg = 47°–64°`) still yields exact `Z_4` readout classification while breaking rigid 90° target-phasor cancellation around cycles (`[inferred geometric mechanism]`). Phasor-limited decertification accounts for 3 of the 6 sealed-but-unlearned seeds (`288, 293, 298`). `s294` ends at `H_hol = 0` on a non-additive table; `s291` (`H 0.771`) and `s295` (`H 0.954`) stay partly or fully certified on `non_additive_or_degenerate` tables (`G2 0.181/0.167`). Sealing certifies internal consistency, not correctness.

---

## §5A.5 (`A5`, Exploratory) — `H3` Re-Analysis (`G2_pre >= 0.90` in Both Arms) & `D4` Empty-Set Fix

- **Matched learned-`G2` subset (`G2_pre >= 0.90` in BOTH Base B and Base D):** `n = 6` seeds (`[286, 287, 292, 296, 299, 300]`; every single seed where Base B had `G2_pre >= 0.90` ALSO had Base D `G2_pre >= 0.99`!).
  - **`H3a` (`G2_B_shared`, `n = 6`):** Base B `mean ΔG2 = +0.0000` vs Base D `-0.6609`, pos/neg/tie = `6/0/0`, exact `p = 0.0156` (`1/64`).
  - **`H3b` (`SetA_bridge2`, `n = 6`):** Base B `mean ΔG2 = -0.0023` vs Base D `-0.8113`, pos/neg/tie = `6/0/0`, exact `p = 0.0156` (`1/64`).
- **`D4` empty-set loophole audit:** Buggy `D4` distinct-bank count = `12/15`; **fixed** distinct-bank count (requiring both `G2_banks_after` and `G2B_shared_banks` non-empty) = **`12/15`** (vs `0/15` in Base D); seeds triggered by the `D4` empty-set loophole: `[]`. The `12/15` fixed distinct-bank count matches `banks_settled[0] = True` on `12/15` seeds **1-to-1** (the seal latch persisted on all 12; end-of-G2 `H_hol` ≥ 0.80 on 287/292/295/296/299/300, 0.65–0.80 on 286/291, < 0.65 on 288/293/294/298).

| Seed | `G2 B` | `G2 D` | `both>=0.9` | `set0` | `H3a Δ B/D` | `H3b Δ B/D` | `B G2/SH bks` | `dist(D4/fix)` | `B/D SH_acc` |
|---|---|---|---|---|---|---|---|---|---|
| `286` | `0.986` | `0.993` | `T` | `T` | `+0.000/-0.993` | `-0.014/-0.826` | `[0]/[1]` | `T/T` | `0.000/1.000` |
| `287` | `1.000` | `1.000` | `T` | `T` | `+0.000/-0.799` | `+0.000/-0.660` | `[0]/[1]` | `T/T` | `1.000/1.000` |
| `288` | `0.000` | `1.000` | `F` | `T` | `+0.000/-0.424` | `+0.146/-0.833` | `[0]/[1]` | `T/T` | `1.000/0.292` |
| `289` | `0.000` | `0.000` | `F` | `F` | `+0.118/+0.118` | `+0.007/+0.007` | `[0]/[0]` | `F/F` | `0.000/0.000` |
| `290` | `0.000` | `0.000` | `F` | `F` | `+0.000/+0.000` | `+0.146/+0.000` | `[0]/[0]` | `F/F` | `0.000/0.000` |
| `291` | `0.181` | `0.333` | `F` | `T` | `+0.076/-0.333` | `-0.028/+0.000` | `[0]/[1]` | `T/T` | `0.000/0.000` |
| `292` | `1.000` | `1.000` | `T` | `T` | `+0.000/-0.500` | `+0.000/-0.833` | `[0]/[1]` | `T/T` | `0.160/0.167` |
| `293` | `0.431` | `1.000` | `F` | `T` | `-0.007/-0.333` | `+0.076/-0.972` | `[0]/[1]` | `T/T` | `0.000/0.993` |
| `294` | `0.000` | `0.000` | `F` | `T` | `+0.021/+0.021` | `+0.146/+0.146` | `[0]/[1]` | `T/T` | `1.000/0.000` |
| `295` | `0.167` | `0.167` | `F` | `T` | `+0.000/+0.167` | `+0.000/+0.000` | `[0]/[1]` | `T/T` | `0.000/1.000` |
| `296` | `1.000` | `1.000` | `T` | `T` | `+0.000/-0.167` | `+0.000/-0.674` | `[0]/[1]` | `T/T` | `0.000/0.333` |
| `297` | `0.000` | `0.000` | `F` | `F` | `+0.111/+0.493` | `+0.118/+0.049` | `[1]/[1]` | `F/F` | `0.000/0.653` |
| `298` | `0.000` | `1.000` | `F` | `T` | `+0.000/-1.000` | `+0.049/-0.771` | `[0]/[1]` | `T/T` | `0.993/0.000` |
| `299` | `1.000` | `1.000` | `T` | `T` | `+0.000/-0.840` | `+0.000/-0.938` | `[0]/[1]` | `T/T` | `0.000/0.167` |
| `300` | `1.000` | `1.000` | `T` | `T` | `+0.000/-0.667` | `+0.000/-0.938` | `[0]/[1]` | `T/T` | `0.000/0.333` |

---

## §5A.6 (`A6`, Exploratory) — `H4` Root-Cause Table & `both_G2` Trigger Location

- **Exact location of the single `both_G2` adversarial trigger:** Seed **`290`** in all three arms (`A4_adv`, `CB_adv`, `B5_adv`: `both_G2 = 1`, `mixed = 0`, `SetA = 0`; exact step index was not serialized). On `s290`, `G2_pre` was `0.167` (Base A) / `0.000` (Base B), so `s290` was NOT in the learned-`G2` subset.
- **Testing `s286` (`unsealed Bank 0` vs `in-bank both_G2 update`):** On `s286`, `CB_adv` had `both_G2 = 0`, `both_new = 5`, `CB_settled = [False]`, and `CB_adv_banks = 1` (single bank `0`!) — dropping `CB` `G2` from `0.993` to `0.000`. By contrast, on the same seed `s286` with the same count (5) of `both_new` triggers, `B5` had `B5_bank0_settled = True`, allocated `B5_adv_banks = 2`, and preserved `G2` at `0.986 -> 0.986`. Thus `s286`'s collapse was not caused by a `both_G2` trigger. `CB` allocated 1 bank in 15/15 seeds, including all three triggered seeds, whereas `B5` allocated 2 on those seeds, including `s290` where its bank 0 was also unsealed. Unsealed status alone does not force the merge; `D1` is the more specific candidate. Both remain unverified.

| Seed | `A4_pre` | `CB_sw` | `A4 64s/64a` | `CB 64s/64a` | `CB set` | `CB_a tr/ep/bk` | `B5 pre/64a` | `B5 set/bk` |
|---|---|---|---|---|---|---|---|---|
| `286` | `0.993` | `0.993` | `0.993/0.882` | `0.993/0.000` | `[False]` | `5/2/1` | `0.986/0.986` | `T/2` |
| `287` | `1.000` | `1.000` | `1.000/1.000` | `1.000/1.000` | `[True]` | `0/0/1` | `1.000/1.000` | `T/1` |
| `288` | `1.000` | `0.000` | `1.000/0.667` | `0.000/0.000` | `[False]` | `0/0/1` | `0.000/0.000` | `T/1` |
| `289` | `0.167` | `0.000` | `0.167/0.271` | `0.000/0.000` | `[False]` | `0/0/1` | `0.000/0.000` | `F/1` |
| `290` | `0.167` | `0.000` | `0.167/0.167` | `0.000/0.000` | `[False]` | `15/2/1` | `0.000/0.000` | `F/2` |
| `291` | `0.250` | `0.007` | `0.250/0.174` | `0.007/0.007` | `[False]` | `3/1/1` | `0.181/0.194` | `T/2` |
| `292` | `0.000` | `0.000` | `0.000/0.000` | `0.000/0.000` | `[False]` | `0/0/1` | `1.000/1.000` | `T/1` |
| `293` | `1.000` | `0.472` | `1.000/0.840` | `0.472/0.472` | `[False]` | `0/0/1` | `0.431/0.472` | `T/1` |
| `294` | `0.326` | `0.000` | `0.319/0.153` | `0.000/0.000` | `[False]` | `0/0/1` | `0.000/0.000` | `T/1` |
| `295` | `0.167` | `0.167` | `0.167/0.167` | `0.167/0.167` | `[False]` | `0/0/1` | `0.167/0.167` | `T/1` |
| `296` | `0.000` | `0.000` | `0.000/0.333` | `0.000/0.000` | `[False]` | `0/0/1` | `1.000/1.000` | `T/1` |
| `297` | `0.014` | `0.014` | `0.014/0.007` | `0.014/0.014` | `[False]` | `0/0/1` | `0.000/0.014` | `F/2` |
| `298` | `0.000` | `0.000` | `0.000/0.000` | `0.000/0.000` | `[False]` | `0/0/1` | `0.000/0.000` | `T/1` |
| `299` | `1.000` | `1.000` | `1.000/0.333` | `1.000/1.000` | `[True]` | `0/0/1` | `1.000/1.000` | `T/1` |
| `300` | `1.000` | `1.000` | `1.000/0.000` | `1.000/1.000` | `[True]` | `0/0/1` | `1.000/1.000` | `T/1` |

---

## §5A.7 (`A8`, Exploratory) — `H5` Gate-Open Telemetry & `mean |ΔG2|` Drift

| Stream (64-rep) | Pooled Triggers | Seeds w/ Trigs | Flips / Checked | Seeds `max J_eff > 1e-4` | Triggered-Seed Detail (`seed: trigs, flips, max_J_eff`) |
|---|---|---|---|---|---|
| `A4_cb_64_std` | `23` | `3/15` | `0/23` | `0` | `s286:5t/0f/Jmax=0.0000; s290:15t/0f/Jmax=0.0000; s291:3t/0f/Jmax=0.0000` |
| `A4_cb_64_adv` | `23` | `3/15` | `0/23` | `1` | `s286:5t/0f/Jmax=0.0006; s290:15t/0f/Jmax=0.0000; s291:3t/0f/Jmax=0.0000` |
| `B5_64_std` | `23` | `3/15` | `0/23` | `0` | `s286:5t/0f/Jmax=0.0000; s290:15t/0f/Jmax=0.0000; s291:3t/0f/Jmax=0.0000` |
| `B5_64_adv` | `23` | `3/15` | `0/23` | `0` | `s286:5t/0f/Jmax=0.0000; s290:15t/0f/Jmax=0.0000; s291:3t/0f/Jmax=0.0000` |

- **`B5` 64-rep adversarial `G2` drift:** vs `G2_pre`: signed mean = `+0.00463`, **`mean |Δ| = 0.00463`** (max `|Δ| = 0.04167`); vs `G2_pre_stream` (post-disjoint-SetA): signed mean = `+0.00000`, **`mean |Δ| = 0.00000`**; vs `64_std`: signed mean = `+0.00000`, **`mean |Δ| = 0.00000`**.
- **Concrete `D8` instance (`O3`, `CB` `s286`):** On `CB` `s286`, the 5 `both_new` triggers merged into bank 0 and inherited its open gate (`mean g_comp = 0.53` on `64_std`, `0.60` on `64_adv`); `J_eff` stayed `≈ 0` (`max 0.0006`) only because the `full_local` bundle closed them.

---

## §5A.8 (`A10`) — Defect Register for Follow-Up Study

| ID | Severity | Defect / Design Requirement |
|---|---|---|
| `D1` | `HIGH` | H4 CB mode switch resets _open_claimed without clearing bank_edges[0]; in single mode bank_edges[0] aggregates all plaquetted components and can fold them into bank 0 upon rebuild. |
| `D2` | `MEDIUM` | beta1_topo = n_edges - n_vertices + 1 assumes each bank contains a single connected component. |
| `D3` | `LOW` | In single readout mode, _hol_cache is keyed by bank_id rather than component_id (telemetry staleness across components). |
| `D4` | `MEDIUM` | Distinct-banks counter treated isdisjoint(empty_set, X) as distinct (must require both bank sets non-empty; fixed in A5). |
| `D5` | `MEDIUM` | In-file d403-like comparator was not replayed against archived d403 seeds (inherits beta1_topo >= 2 early return); must be labelled 'in-file d403-like comparator' (A9). |
| `D6` | `MEDIUM` | Telemetry side effect: _get_U / _get_R lazily draw from self.rng for bk > 0; inspect_* must run on pickled copies only. |
| `D7` | `HIGH` | Sealing is topological only: `ep_update` never checks `bank_settled[bk]` before writing, so a sealed bank's W, C, U, R and pair statistics stay fully plastic. |
| `D8` | `HIGH` | Bank-global min conjunction in H_hol = cancel_min * phasor_hol_min * purity_min * live_fit_min lets any single noisy edge close or block sealing of an entire bank. |
| `D9` | `MEDIUM` | H1a (comparator U5b base rate 5/15 -> p floor 1/32) and H4 (n=6 pre-stream learned-G2 subset) were structurally underpowered for Holm m=5. |
| `D10` | `DESIGN` | Follow-up requires positive selectivity controls (Latin-valid 7-edge 3x3 table, Latin-valid Set-A block), per-factor H_hol ablations, and explicit gate-open (J_eff > eps) endpoints. |
| `D11` | `HIGH` | `phasor_hol_min` falsely rejects correctly learned tables (s288, s293, s298: phasor 0.08–0.66 with cancellation = 1 and purity*live_fit >= 0.87; F2/F4 recover G2 = 1.000 there). Inferred cause: the term tests whether learned target phasors are uniformly spaced (Z_4 -> U(1)), not whether the table is additive. |
| `D12` | `MEDIUM` | Irreversible seal latch vs shifting H_hol certificate: 4 of 12 sealed banks end with H_hol < 0.65 (288/293/294/298), and s295 stays certified (H = 0.954) on a non-additive table. |
