---
doc_id: foundation-backbone-binding-001
version: 1.0.0
last_updated: 2026-12-18
status: recorded
author: Gemini 4 Neon & Astra
contributors: []
parent_docs:
  - doc_id: foundation-backbone-binding-protocol-001
    relationship: follows
  - doc_id: foundation-fold-capacity-001
    relationship: follows
child_docs: []
related_docs:
  - doc_id: foundation-backbone-binding-prior-art-001
    relationship: complements
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, protein folding, backbone hydrogen bonds, bounded coordination, balanced panel]
last_sync: 2026-12-18
sync_notes: Local sealed study, dual byte-exact replay, and post-run Astra audit. No registry changes.
---

# Responsive Backbone Binding & Bounded 3D Coordination — Rung 31 Sealed Study Report

## What We Tested & What Happened (Plain-English Summary)

### 1. What was the hypothesis?
In our previous protein-folding study, letting polar sites sense their true three-dimensional neighborhood crowding kept the living lattice strongly active, yet distorted proteins still tended to open outward—even when they were already too stretched—and unusually crowded decoys often fooled the scoring rule. That diagnosis motivated two specific hypotheses: that holding backbone hydrogen bonds frozen during motion had removed a key stabilizing pull, and that leaving local crowding uncapped had allowed overly packed decoy outliers to skew shape comparisons.

In this follow-up study, we tested both physical remedies together on a brand-new, cleanly balanced panel of distorted protein shapes starting from both squished and stretched geometries, with zero neural networks, zero evolutionary hints, and zero access to the true target shapes during inference:
- **Let backbone hydrogen bonds actively respond and adapt** as the protein chain moves, comparing living bond strengths against frozen-strength, instant-response, and held-constant controls.
- **Cap local neighbor crowding smoothly with a physically motivated sphere-packing modeling ceiling**, so tightly packed decoy outliers have less room to dominate shape comparisons.

### 2. Did it pass, fail, or come back mixed?
**The experimental integrity passed completely, and the scientific outcome came back mixed—showing a pooled descriptive improvement against our previous model rerun on the fresh panel, yet falling short of every preregistered shared six-of-six recovery, recognition, and adaptation gate.**

First, our redesigned feasibility-first pair matcher cleanly passed every single balance requirement across all three test proteins, giving full confirmatory eligibility across every stratum without needing any fallback exclusions. Two independent end-to-end runs matched byte for byte, and the independent checker verified the principal metrics, choices, and gates.

Second, **no shared six-of-six gate passed across every protein and starting direction.** Allowing backbone bonds to respond cut outward expansion on stretched chains and produced a pooled descriptive recovery improvement over the previous study's primary model (passing on the pooled and extended sets, though failing on squished starts and passing only one individual target-stratum cell). Under the shared endpoint scorer, recognition also rose above the static starting baseline on every protein. However, single-hinge moves still expanded already-stretched chains on average, the smallest stretched protein slipped just below the site-activation floor under crowding saturation, the scoring improvement from crowding saturation depended on which endpoint set was judged, and once crowding was capped, site-level living adaptation became too quiet to separate clearly from its frozen, instant-response, and fixed-neighbor controls.

### 3. Mechanically, *why* did the system behave that way?
Four evidence-supported interpretations stand out from the sealed diagnostics:

- **Responsive backbone hydrogen bonds pulled back against outward drift—mainly by adjusting weights on existing and weakly aligned contacts.** Unfreezing living backbone bonds altered most trajectories and noticeably reduced outward drift on stretched chains. Adaptive backbone bonds improved average shape recovery relative to frozen-strength bonds by changing the weights assigned to evolving contacts: the frozen model retained its initial weights even as contacts strengthened or weakened, whereas the large residual penalty on untouched bonds cancels identically during geometry comparisons. Still, the paired adaptation gate failed, and over this short motion schedule, not a single completely absent backbone bond became newly active under the primary living model (while the frozen-bond control recruited one). Almost all of the backbone hydrogen-bond equilibrium reward also overlapped backbone donor-acceptor pairs that were already active in the heavy-atom polar interaction, motivating a closer look at double-counting without yet proving the additive terms are redundant.
- **Why single-hinge moves still expanded stretched chains:** Even with responsive backbone bonds active, rotating a single backbone hinge acts like a long lever arm. Slight outward opening simultaneously relieves initial local steric bumps, lets buried unsatisfied backbone polar atoms escape toward water for a large energy drop, and can even tighten existing local hydrogen bonds. The remaining compacting forces—hydrophobic burial, nonpolar shielding, and capped site binding—are an order of magnitude smaller than that combined outward pull.
- **Concerted local crankshaft motion reduced outward expansion and slightly improved mean shape recovery:** When the chain moved by local internal segment rotations rather than single-hinge lever arms, outward radius drift dropped sharply and average shape error moved slightly closer to the measured target on both squished and stretched starts—even though most accepted moves still increased radius slightly rather than actively contracting stretched chains.
- **Capping local crowding shrank the crowded-decoy site bias, with an endpoint-dependent recognition trade-off and a quieter site signal:** Smooth saturation substantially shrank the adverse crowding bias in the site binding term and edged unbounded coordination at the evolved primary endpoints, even though static pre-motion scoring actually favored unbounded coordination and both evolved dynamic arms tied under the common scorer. At the same time, raising the crowding threshold dropped the smallest stretched protein just beneath the five-percent activation bar and made site-level energy changes so small relative to steric clash, polar desolvation, and backbone hydrogen bonding that the site-level living, frozen, instant-response, and blind-compaction controls landed on nearly identical shapes.

### 4. What does this tell us to try next?
The diagnostics point straight at two focused directions for the next Rung 31 iteration:

1. **Tackle outward expansion directly (local concerted motion + solvent balance):** Build on local concerted crankshaft moves (keeping the distinction between improved shape recovery and actual radius contraction explicit), test longer schedules after gentle local clash relief, and re-examine the physical balance between hydrophobic core attraction and the strong outward pull of polar burial shedding.
2. **Investigate backbone/heavy-atom double-counting and de novo bond recruitment:** Test separating backbone donor-acceptor accounting so heavy-atom desolvation and cooperative backbone hydrogen bonding do not repeatedly reward the same contact, and test whether a faster coupling adaptation rate or local cooperative coordination on the backbone hydrogen-bond lattice allows completely absent long-range bonds to recruit from scratch rather than only strengthening pre-existing ones.

---

## Technical Details & Receipts

### 1. Provenance, Lock, & Determinism Receipts

- **Branch:** `exp/rung31-multiscale-protein-folding`
- **Locked pre-run source commit (`source.json` `head`):** `18dea4a9d0b31ebcaf322d4eb28dffa4a8899a44`
- **Pre-run source bundle SHA-256 (`99` hashed files):** `cb4831d2a03ae22ed30c5abb8e1bdd06d017f1ace183f2b49899ae90538c43ff`
- **Disjoint blind compaction calibration (`Tools/backbone_calibrate.py`):** `BLIND_ALPHA_SAT = 0.41138713015862033` (calibrated once on `docs/audits/water-response/inputs.json.gz`, SHA-256 `ccb754e53eca4e8ef5701d1ea871c54b945309172d9ef9a04909dfa2fef283cf`, 24 geometries / 2,007 single-angle probes; unbounded parity check reproduced `0.5439779091715874` bit-exact).
- **Fresh disjoint panel seeds:** `SEED_BASE = 89510000`, `SHUFFLE_SEED = 89519999` (`BUDGET`: `near = 512/512`, `far = 2048 compact / 1024 extended`, uniform across all 3 targets).
- **Formal Lean companion (`Tools/BackboneBinding.lean`):** 32 named theorems compiled cleanly under `lake env lean -DwarningAsError=true`; axiom receipt `docs/audits/backbone-binding/axioms.txt` (`bd9903deeaa147135a51b42e531807372be25fcf61f2f3fa5669e0654257f17f`), strictly `[propext, Classical.choice, Quot.sound]`.
- **Dual deterministic replay:** Two independent clean runs (`run1`, `run2` in `.lake/verification/backbone-binding/`) under Python `3.11.2`, NumPy `2.3.5`, SciPy `1.17.0`, Apple Clang `17.0.0` (`-ffp-contract=off`), `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1` passed `diff -qr run1 run2` with exit code `0`.
- **Grading verifier (`Tools/backbone_verify.py` / `Tools/backbone_grade.py`):** Independently replayed all 14 arms × 3 starts × 144 cases (`6,048` trials) in SciPy with shell + HB rebuilds; max ledger/HB replay discrepancy was `2.52e-11` (`step_hb_lag`; all other terms `<= 1.98e-11`).
- **Standalone independent checker (`Tools/backbone_study.py check docs/audits/backbone-binding` / `Tools/check_backbone.py`):** `CHECK PASS` (`ok = true`, `144` cases, `14` arms; max independent SVD RMSD/shape discrepancy `6.66e-16`; exact `0.0` discrepancy on all move counts, neutral score reconstructions, recognition ranks, split aggregates, and gate verdicts).

### 2. Panel Balance & Confirmatory Eligibility (`6/6` Strata Eligible)

All three targets passed every mandatory within-stratum (`count, calipers, smd, ks, rg_sign`) and pooled (`count, smd, ks`) balance gate on the first lexicographic pass (`second_pass = False` on all three):

| Target | Residues | Compact Gates | Extended Gates | Pooled Gates | Recognition Eligible |
|---|---:|---|---|---|---|
| `1VII` | 36 | 5/5 PASS | 5/5 PASS | 3/3 PASS | **Yes (2/2 strata)** |
| `1CRN` | 46 | 5/5 PASS | 5/5 PASS | 3/3 PASS | **Yes (2/2 strata)** |
| `1PGB` | 56 | 5/5 PASS | 5/5 PASS | 3/3 PASS | **Yes (2/2 strata)** |

Initial panel means across the 144 matched structures:
- Compact `near` (`n=36`): mean clash `6.81`, mean RMSD `2.48 Å`, mean `ΔR_g = -0.242 Å`; compact `far` (`n=36`): mean clash `6.74`, mean RMSD `5.09 Å`, mean `ΔR_g = -0.242 Å`.
- Extended `near` (`n=36`): mean clash `5.59`, mean RMSD `2.54 Å`, mean `ΔR_g = +0.254 Å`; extended `far` (`n=36`): mean clash `5.59`, mean RMSD `5.15 Å`, mean `ΔR_g = +0.254 Å`.
- Radius-only baselines: `prefer_compact = 36/72 (50.0%)`, `prefer_extended = 36/72 (50.0%)`.

### 3. Preregistered Gate Summary (Primary Arm 6: `single_hb_live_sat_clr_live_warm`)

| Gate | Shared (6/6) | Pass Count | Per-Cell Breakdown (`1VII c/e`, `1CRN c/e`, `1PGB c/e`) |
|---|---:|---:|---|
| Gate A — Physical site activation | FAIL | **5/6** | `1/0, 1/1, 1/1` (`1VII extended` = `4.07%` vs `5.0%` floor) |
| Gate B — Bidirectional restoration (directional) | FAIL | **2/6** | `1/0, 0/0, 1/0` (`1VII compact`, `1PGB compact`) |
| Gate B — Bidirectional restoration (strict) | FAIL | **0/6** | `0/0, 0/0, 0/0` |
| Gate C — Wrong-way reduction (vs Arm 4 & Arm 11) | FAIL | **0/6** | `0/0, 0/0, 0/0` |
| Gate D — Recognition (common score) | FAIL | **0/6** | `0/0, 0/0, 0/0` (`47/72 = 65.3%` overall; tied with Arms 4 & 11) |
| Gate D — Recognition (own-law score) | FAIL | **0/6** | `0/0, 0/0, 0/0` (`47/72 = 65.3%` overall; tied with Arms 4 & 11) |
| Gate E-HB — Living HB advantage (ref / rec) | FAIL | **0/6 / 0/6** | `0/0, 0/0, 0/0` |
| Gate E-Site — Living site advantage (ref / rec) | FAIL | **0/6 / 0/6** | `0/0, 0/0, 0/0` |

### 4. All 14 Arms — Pooled Outcomes (`72` Eligible Pairs / `72` Near Starts)

| # | Arm | `ΔRMSD` Compact / Extended / All (Å) | `ΔD_s` All (Å) | `ΔR_g` Compact / Extended (Å) | Moves In / Out / Acc | Common `/72` | Own `/72` | No-HB `/72` | Unb `/72` | Tanh12 `/72` |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | `single_hb_held_r6_lag_live_high` | `-0.0198 / +0.0186 / -0.0006` | `-0.0148` | `+0.0981 / +0.0801` | `151 / 137 / 288` | `43` (59.7%) | `45` (62.5%) | `47` | `43` | `43` |
| 2 | `single_hb_held_unb_clr_live_warm` | `-0.0156 / +0.0273 / +0.0058` | `-0.0070` | `+0.0850 / +0.0703` | `141 / 147 / 288` | `45` (62.5%) | `45` (62.5%) | `50` | `44` | `45` |
| 3 | `single_hb_held_sat_clr_live_warm` | `-0.0162 / +0.0197 / +0.0017` | `-0.0129` | `+0.0978 / +0.0825` | `144 / 144 / 288` | `45` (62.5%) | `45` (62.5%) | `48` | `44` | `45` |
| 4 | `single_hb_live_r6_lag_live_high` | `-0.0151 / +0.0032 / -0.0060` | `-0.0159` | `+0.0743 / +0.0571` | `153 / 135 / 288` | `47` (65.3%) | `47` (65.3%) | `48` | `46` | `47` |
| 5 | `single_hb_live_unb_clr_live_warm` | `-0.0109 / +0.0035 / -0.0037` | `-0.0127` | `+0.0628 / +0.0507` | `150 / 138 / 288` | `47` (65.3%) | `46` (63.9%) | `46` | `46` | `47` |
| **6** | **`single_hb_live_sat_clr_live_warm`** | **`-0.0144 / +0.0071 / -0.0036`** | **`-0.0144`** | **`+0.0752 / +0.0595`** | **`146 / 142 / 288`** | **`47` (65.3%)** | **`47` (65.3%)** | **`48`** | **`45`** | **`47`** |
| 7 | `single_hb_eq_sat_clr_live_warm` | `-0.0120 / +0.0099 / -0.0011` | `-0.0122` | `+0.0690 / +0.0651` | `141 / 147 / 288` | `49` (68.1%) | `49` (68.1%) | `49` | `47` | `49` |
| 8 | `single_hb_fixed_sat_clr_live_warm` | `-0.0103 / +0.0163 / +0.0030` | `-0.0074` | `+0.0717 / +0.0572` | `140 / 148 / 288` | `47` (65.3%) | `47` (65.3%) | `49` | `46` | `46` |
| 9 | `single_hb_live_sat_clr_fixed_warm` | `-0.0156 / +0.0069 / -0.0043` | `-0.0153` | `+0.0756 / +0.0600` | `147 / 141 / 288` | `48` (66.7%) | `48` (66.7%) | `49` | `46` | `48` |
| 10 | `single_hb_live_sat_clr_eq` | `-0.0128 / +0.0061 / -0.0033` | `-0.0143` | `+0.0765 / +0.0607` | `145 / 143 / 288` | `47` (65.3%) | `47` (65.3%) | `48` | `45` | `47` |
| 11 | `single_hb_live_sat_blind_live_warm` | `-0.0146 / +0.0063 / -0.0042` | `-0.0149` | `+0.0754 / +0.0589` | `149 / 139 / 288` | `47` (65.3%) | `47` (65.3%) | `50` | `45` | `47` |
| 12 | `block_hb_held_sat_clr_live_warm` | `-0.0125 / -0.0028 / -0.0076` | `-0.0113` | `+0.0264 / +0.0245` | `165 / 123 / 288` | `41` (56.9%) | `48` (66.7%) | `45` | `42` | `41` |
| 13 | `block_hb_live_unb_clr_live_warm` | `-0.0072 / -0.0004 / -0.0038` | `-0.0060` | `+0.0126 / +0.0143` | `151 / 136 / 287` | `45` (62.5%) | `45` (62.5%) | `42` | `45` | `44` |
| 14 | `block_hb_live_sat_clr_live_warm` | `-0.0108 / -0.0029 / -0.0069` | `-0.0094` | `+0.0140 / +0.0170` | `160 / 127 / 287` | `46` (63.9%) | `46` (63.9%) | `42` | `46` | `45` |

- **Static neutral prepack baselines (`/72`):** `score_common = 42/72 (58.3%, mean gap +3.233)`, `score_common_no_hb = 42/72 (+1.035)`, `score_common_r6 = 42/72 (+3.258)`, `score_common_blind = 42/72 (+3.230)`, `score_common_tanh12 = 44/72 (61.1%, +3.209)`, `score_common_unb = 45/72 (62.5%, +3.103)`, `score_inherited = 42/72 (+3.255)`.
- **Per-target common recognition on Primary Arm 6 (`/24`):** `1VII = 15/24 (62.5%; compact 6/12, extended 9/12)`, `1CRN = 14/24 (58.3%; 7/12, 7/12)`, `1PGB = 18/24 (75.0%; 9/12, 9/12)`.
- **Restart selection agreement (`starts_common == starts_own`):** `144/144` on Arms 6, 7, 8, 9, 10 (`142/144` on Arm 11, `141/144` on Arm 4, `132/144` on Arm 3, `123/144` on Arm 2).
- **Endpoint-dependent crowding-bias effect:** At Arm 6 selected endpoints, `r_sat` reduced the adverse site mean gap **6.2×** (`mean(V_far - V_near) = -0.516` unbounded vs `-0.083` saturated) and scored `47/72` vs `45/72` (`unb`), whereas static neutral scoring favored `unb` (`45/72`) over `sat` (`42/72`), and evolved Arm 5 (`unb`) and Arm 6 (`sat`) both scored `47/72` under common scoring.
- **Block crankshaft radius vs RMSD direction (Arm 14):** Of `287` accepted moves, `160` improved RMSD (`127` worsened), while `185` increased `R_g` (`102` decreased); extended mean `ΔRMSD = -0.0029 Å` while extended mean `ΔR_g = +0.0170 Å`.

### 5. Prespecified Factorial & Adaptation Contrasts (Pooled `n = 72` and Extended `n = 36`)

| Contrast | Scope | Selected `ΔRMSD` (Å) | Selected `ΔD_s` (Å) | 3-Start Avg `ΔRMSD` (Å) | 3-Start Avg `ΔD_s` (Å) | Distinct Endpoints | Directional Pass |
|---|---|---:|---:|---:|---:|---:|---:|
| `hb_under_sat` (`6 - 3`) | All (`72`) | `-0.0054` (36/72) | `-0.0015` (35/72) | `-0.0100` (37/72) | `-0.0066` (38/72) | `61/72` | No |
| `hb_under_sat` (`6 - 3`) | Extended (`36`) | `-0.0126` (18/36) | `-0.0065` (18/36) | `-0.0181` (19/36) | `-0.0123` (20/36) | `32/36` | No |
| `sat_under_hb` (`6 - 5`) | All (`72`) | `+0.0001` (20/72) | `-0.0018` (18/72) | `-0.0028` (29/72) | `-0.0039` (28/72) | `36/72` | No |
| `hb_x_sat_interaction` | All (`72`) | `+0.0042` | `+0.0042` | — | — | — | — |
| `vs_hb_eq` (`6 - 7`) | All (`72`) | `-0.0026` (15/72) | `-0.0022` (14/72) | `-0.0009` (26/72) | `-0.0000` (24/72) | `29/72` | No |
| `vs_hb_fixed` (`6 - 8`) | All (`72`) | `-0.0066` (23/72) | `-0.0070` (24/72) | `-0.0023` (29/72) | `-0.0025` (30/72) | `39/72` | No |
| `vs_hb_fixed` (`6 - 8`) | Extended (`36`) | `-0.0092` (10/36) | `-0.0096` (11/36) | `-0.0045` (13/36) | `-0.0047` (14/36) | `18/36` | No |
| `vs_site_fixed` (`6 - 9`) | All (`72`) | `+0.0007` (1/72) | `+0.0008` (1/72) | `-0.0003` (7/72) | `-0.0004` (7/72) | **`4/72`** | No |
| `vs_site_eq` (`6 - 10`) | All (`72`) | `-0.0003` (5/72) | `-0.0002` (5/72) | `+0.0011` (11/72) | `+0.0012` (10/72) | **`8/72`** | No |
| `vs_blind` (`6 - 11`) | All (`72`) | `+0.0005` (5/72) | `+0.0004` (5/72) | `+0.0010` (11/72) | `+0.0009` (9/72) | **`9/72`** | No |
| `vs_old_primary` (`6 - 2`) | All (`72`) | **`-0.0095` (40/72)** | **`-0.0075` (39/72)** | **`-0.0136` (42/72)** | **`-0.0118` (43/72)** | `67/72` | **Yes** *(pooled; 1/6 cells)* |
| `vs_old_primary` (`6 - 2`) | Extended (`36`) | **`-0.0202` (20/36)** | **`-0.0170` (19/36)** | **`-0.0203` (22/36)** | **`-0.0168` (22/36)** | `32/36` | **Yes** *(pooled ext)* |
| `vs_historical` (`6 - 1`) | Extended (`36`) | **`-0.0115` (19/36)** | **`-0.0062` (19/36)** | **`-0.0159` (20/36)** | **`-0.0105` (20/36)** | `33/36` | **Yes** *(pooled ext)* |
| `block_hb_under_sat` (`14 - 12`) | All (`72`) | `+0.0008` (34/72) | `+0.0019` (34/72) | `-0.0001` (35/72) | `+0.0008` (35/72) | `64/72` | No |
| `block_sat_under_hb` (`14 - 13`) | All (`72`) | `-0.0030` (20/72) | `-0.0034` (20/72) | `-0.0024` (29/72) | `-0.0027` (30/72) | `24/72` | No |

Note on `vs_old_primary` (`Arm 6 - Arm 2`): passed pooled (`all`) and pooled `extended` directional contrasts, failed pooled `compact`, and passed `1/6` individual target-stratum cells (`1CRN extended`). Note on `Arm 6` vs `Arm 8` (`hb_fixed`): `untouched_lag = 2073.557` cancels identically across geometry moves (`BackboneBinding.hb_geometry_diff_identity`); extended mean `ΔR_g` was `+0.0595 Å` (Arm 6) vs `+0.0572 Å` (Arm 8), while independent first-divergence replay across 216 matched restarts found 115 diverging trajectories with changed evolving-contact coupling weights favoring Arm 6's chosen move in 112.

### 6. Site Activation & Backbone HB Diagnostics (Arm 6)

#### Site Activation (Arm 6 `r_sat` vs Arm 4 `r=6` and Arm 5 `r_unb`)

| Cell | `r_sat` Slot-3 Supercrit | `r_unb` Slot-3 Supercrit | Fast (`c·r>8`) `sat / unb` | Persistent (Dips) | Recruited (Pre-contact) | Mean `K_end` (`sat` vs `r=6`) | Gate A |
|---|---:|---:|---:|---:|---:|---:|---:|
| `1VII compact` | `99/1056 (9.38%)` | `24.05%` | `0 / 11` | `85 (3)` | `15 (10)` | `0.841 vs 0.205` (4.1×) | PASS |
| `1VII extended` | **`43/1056 (4.07%)`** | `16.48%` | `0 / 2` | `35 (4)` | `9 (5)` | `0.740 vs 0.168` (4.4×) | **FAIL** |
| `1CRN compact` | `218/1236 (17.64%)` | `32.69%` | `0 / 74` | `208 (5)` | `11 (8)` | `1.143 vs 0.280` (4.1×) | PASS |
| `1CRN extended` | `167/1236 (13.51%)` | `29.29%` | `0 / 30` | `158 (4)` | `9 (7)` | `0.972 vs 0.230` (4.2×) | PASS |
| `1PGB compact` | `313/1752 (17.87%)` | `30.31%` | `0 / 96` | `276 (11)` | `37 (12)` | `1.118 vs 0.268` (4.2×) | PASS |
| `1PGB extended` | `195/1752 (11.13%)` | `25.46%` | `0 / 37` | `167 (6)` | `31 (12)` | `0.931 vs 0.215` (4.3×) | PASS |

#### Backbone H-Bond Lattice Diagnostics (Pooled 72 Near Cases, `132,264` Total Edges)

| Arm | `sup0 → sup3` | Persistent (`K_0 → K_end`, `K*`) | Lost | Recruited (`c_0 = 0`) | Recruited (`0 < c_0 ≤ 2/3`) | Untouched Lag | Shared Donor/Acc Edges | Heavy-Atom Equil. Overlap (`sat / pair`) |
|---|---:|---|---:|---:|---|---:|---:|---:|
| Arm 3 (`hb_held`) | `887 → 898` | `878` (`1.783 → 1.792`) | `9` | `0` | `20` (`K* = 1.059`) | `0.000` | `26 (2/24)` | `94.9% / 97.0%` |
| **Arm 6 (`hb_live`)** | **`887 → 928`** | **`884` (`1.790 → 1.826`, `K* = 1.821`)** | **`3`** | **`0`** | **`44` (`K: 0.678 → 0.700`, `K* = 1.202`, lag `0.416`)** | **`0.000`** | **`28 (2/26)`** | **`95.2% / 97.2%`** |
| Arm 7 (`hb_eq`) | `887 → 921` | `882` (`1.779 → 1.819`) | `5` | `0` | `39` (`K* = 1.331`) | `0.000` | `28 (2/26)` | `95.5% / 97.5%` |
| Arm 8 (`hb_fixed`) | `887 → 939` | `885` (`1.790 → 1.790`, `K* = 1.821`) | `2` | `1` | `53` (`K = 0.729`, `K* = 1.181`, lag `0.595`) | `2073.557` | `28 (2/26)` | `95.2% / 97.2%` |

### 7. Accepted Move Energy Budgets (Symmetric Arm 3 vs Arm 6, Radius AND RMSD Directions)

Summed energy changes over accepted backbone moves on the 36 compact and 36 extended near starts (`144` opportunities per stratum):

| Stratum & Arm | Bucket (`n`) | `Δclash` | `Δpolar` (`bb / sc`) | `1.6·ΔB` / `1.6·Δc` | `ΔV_eq` | `Δlag` | `Δburial` | `Δshield` | `Δint` | `ΔHB_tot` (`eq / lag`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Compact** Arm 3 (`hb_held`) | `ΔR_g > 0` (`117`) | `-133.61` | `-54.97` (`-57.86 / +2.89`) | `-68.86 / -13.89` | `+6.88` | `+0.93` | `+10.98` | `+2.48` | `-0.30` | `0.00` |
| **Compact** Arm 3 (`hb_held`) | `ΔR_g < 0` (`27`) | `-2.71` | `-14.01` (`-14.49 / +0.48`) | `+3.69 / +17.69` | `-1.00` | `+0.52` | `-0.67` | `-0.10` | `-0.05` | `0.00` |
| **Compact** Arm 3 (`hb_held`) | RMSD in (`75`) | `-88.60` | `-36.43` (`-39.87 / +3.45`) | `-40.92 / -4.49` | `+4.72` | `+0.17` | `+6.59` | `+2.12` | `-0.15` | `0.00` |
| **Compact** Arm 3 (`hb_held`) | RMSD out (`69`) | `-47.72` | `-32.55` (`-32.47 / -0.08`) | `-24.25 / +8.30` | `+1.17` | `+1.28` | `+3.72` | `+0.26` | `-0.20` | `0.00` |
| **Compact** Arm 6 (`hb_live`) | `ΔR_g > 0` (`111`) | `-112.59` | `-56.13` (`-60.52 / +4.39`) | `-56.16 / -0.02` | `+5.92` | `+1.05` | `+10.62` | `+2.07` | `-0.38` | `-33.91` (`-48.09 / +14.19`) |
| **Compact** Arm 6 (`hb_live`) | `ΔR_g < 0` (`33`) | `-5.60` | `-17.41` (`-21.04 / +3.63`) | `+6.35 / +23.76` | `-1.55` | `+0.91` | `-1.44` | `-0.20` | `-0.14` | `-8.82` (`-24.48 / +15.66`) |
| **Compact** Arm 6 (`hb_live`) | RMSD in (`74`) | `-76.83` | `-41.50` (`-45.99 / +4.49`) | `-31.08 / +10.42` | `+3.90` | `+0.52` | `+5.46` | `+1.95` | `-0.38` | `-27.02` (`-41.10 / +14.08`) |
| **Compact** Arm 6 (`hb_live`) | RMSD out (`70`) | `-41.36` | `-32.04` (`-35.57 / +3.53`) | `-18.72 / +13.32` | `+0.46` | `+1.43` | `+3.72` | `-0.08` | `-0.15` | `-15.71` (`-31.48 / +15.76`) |
| **Extended** Arm 3 (`hb_held`) | `ΔR_g > 0` (`114`) | `-86.58` | `-58.72` (`-49.53 / -9.19`) | `-52.40 / +6.32` | `+1.87` | `+1.09` | `+9.09` | `+1.85` | `-0.41` | `0.00` |
| **Extended** Arm 3 (`hb_held`) | `ΔR_g < 0` (`30`) | `-10.50` | `-13.09` (`-9.62 / -3.47`) | `+2.28 / +15.37` | `-0.61` | `+0.73` | `-0.64` | `-0.34` | `-0.14` | `0.00` |
| **Extended** Arm 3 (`hb_held`) | RMSD in (`69`) | `-50.97` | `-29.51` (`-25.15 / -4.36`) | `-18.60 / +10.91` | `+1.18` | `+1.09` | `+3.59` | `+0.49` | `-0.24` | `0.00` |
| **Extended** Arm 3 (`hb_held`) | RMSD out (`75`) | `-46.12` | `-42.30` (`-34.00 / -8.30`) | `-31.52 / +10.78` | `+0.08` | `+0.73` | `+4.86` | `+1.02` | `-0.31` | `0.00` |
| **Extended** Arm 6 (`hb_live`) | `ΔR_g > 0` (`107`) | `-73.06` | `-47.17` (`-47.47 / +0.30`) | `-38.85 / +8.33` | `+1.22` | `+0.89` | `+7.72` | `+1.66` | `-0.52` | `-31.03` (`-48.30 / +17.26`) |
| **Extended** Arm 6 (`hb_live`) | `ΔR_g < 0` (`37`) | `-10.43` | `-11.75` (`-11.36 / -0.39`) | `+6.14 / +17.90` | `-0.16` | `+0.31` | `-1.96` | `-0.46` | `-0.30` | `-19.28` (`-29.33 / +10.06`) |
| **Extended** Arm 6 (`hb_live`) | RMSD in (`72`) | `-42.96` | `-29.65` (`-29.80 / +0.15`) | `-11.60 / +18.05` | `+0.63` | `+0.73` | `+2.18` | `+0.27` | `-0.40` | `-33.51` (`-52.65 / +19.13`) |
| **Extended** Arm 6 (`hb_live`) | RMSD out (`72`) | `-40.53` | `-29.28` (`-29.03 / -0.25`) | `-21.11 / +8.17` | `+0.43` | `+0.47` | `+3.58` | `+0.92` | `-0.42` | `-16.80` (`-24.98 / +8.19`) |

### 8. Complete Artifact SHA-256 Manifest

| File | SHA-256 |
|---|---|
| `docs/audits/backbone-binding/axioms.txt` | `bd9903deeaa147135a51b42e531807372be25fcf61f2f3fa5669e0654257f17f` |
| `docs/audits/backbone-binding/source.json` | `553e92494a62670925b23c2e7a8aa0ca9e674357c5feac946779a19ba554d8b8` |
| `docs/audits/backbone-binding/1vii.json.gz` | `4f46b0784ec165d4539e6f591efd8511fffd1147c8a5a14fbb6deca10d70c9a7` |
| `docs/audits/backbone-binding/1crn.json.gz` | `bfa74b08400e6ae5705321294ecf422fe44dfe057df653bca0154a25f722d608` |
| `docs/audits/backbone-binding/1pgb.json.gz` | `a93bd39d05f5133b7f7388001ce35ef20912759152c9c53e3105d8db7ced208b` |
| `docs/audits/backbone-binding/inputs.json.gz` | `0354dd062dc2fcbea1fdbd3f36a62283856b86fd918d7c731c107d70b7fa2c59` |
| `docs/audits/backbone-binding/labels.json.gz` | `3bc9210be719c83c8f16b5066ed2f8105546a6cba60cbae33172e606501a5fe2` |
| `docs/audits/backbone-binding/choices.json.gz` | `3f2240ad444642594633fcb41e41e02f4099fc9033a120f446433159093dc517` |
| `docs/audits/backbone-binding/graded.json.gz` | `614cafd74e6d0127de454d2f737844057b322b122b04633df74acc91b9ccc634` |
| `docs/audits/backbone-binding/results.json` | `7c8c2d53308a721645e7f3908885b991277341adf287454cdf1ee358446dce7d` |
| `docs/audits/backbone-binding/verification.json` | `82c7edc2ddaeff4950cf82cff39af0e769e9d9d0695d4da3b3df2e1865c3aebc` |
| `docs/audits/backbone-binding/trajectories-0.json.gz` | `96ee25d958540e01d1e96a4ae8078c0b8c761ecd626e259abc6fc9a61ce329da` |
| `docs/audits/backbone-binding/trajectories-1.json.gz` | `8d18cb1b77b8d2e605e701c888428c2305c48bc074f3bab3be51bcf78f6cddb6` |
| `docs/audits/backbone-binding/trajectories-2.json.gz` | `a7e486795f3abf171dd7647ea6863b18f3aa134907726ab5d1175aff7d761a96` |
| `docs/audits/backbone-binding/trajectories-3.json.gz` | `a5be19f9e954fc2d6eb979cee4a4a9176bffa13cc92e7c5811255449e0f80327` |
