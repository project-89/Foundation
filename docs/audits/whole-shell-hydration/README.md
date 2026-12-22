---
doc_id: foundation-whole-shell-hydration-results-001
version: 1.0.1
last_updated: 2026-12-22
status: sealed
author: Antigravity
contributors: []
parent_docs:
  - doc_id: foundation-whole-shell-hydration-protocol-001
    relationship: implements
  - doc_id: foundation-amino-chemistry-results-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [whole-shell, hydration, dispersion, Generalized-Born, Kirkwood-Frohlich, Clausius-Mossotti, amino-acids, protein-folding, stageA2]
last_sync: 2026-12-22
sync_notes: Sealed Stage A.2 results after post-run scientific audit revisions (exact residual ranges, cubic-sensitivity correction, full protein-control caveats, and plain-English simplification).
---

# Rung 31 Stage A.2 — Zero-Parameter Whole-Shell Coherence Hydration Results

## Plain-English Conceptual Story

### 1. What was the hypothesis we were testing?
In Stage A, our physics-based chemistry model struggled on amino-acid water affinity and folded proteins for two clear reasons. First, it accidentally counted ordinary pairwise molecular stickiness as extra water-network reinforcement, which made the cost of opening a pocket in water roughly twice as high as real liquid water. Second, it compared the full energy of opening that whole pocket against only a single water molecule instead of the entire surrounding layer of water.

In Stage A.2, we tested whether fixing both imbalances strictly from analytical geometry and physics — with no tuned knobs, no machine learning, and no lookup tables in the new hydration calculation — would recover the bulk behavior of body-temperature water, put the amino acids in the right water-loving versus oil-loving order, and fix the misfolded protein errors from Stage A.

### 2. Did it pass, fail, or come back mixed?
**Mixed — with clear progress on bulk water and amino-acid ordering, alongside real gaps in absolute energy levels and protein-level specificity.**

Four of the five formal checks passed (bulk water properties, mathematical exactness and symmetry, the repeat protein transfer gate, and formal proofs plus reproducibility). The amino-acid gate missed by a narrow margin on one charged side chain, even though the overall ranking of neutral amino acids improved substantially over Stage A. On the protein transfer test, the misfolded decoys that had beaten the native structure in Stage A all disappeared, but our control tests showed that simply lowering the overly large water surface tension was enough to achieve that — the new amino-acid weights have not yet shown an advantage of their own over the old weights or over random shuffles.

### 3. Mechanically, *why* did it behave that way?
- **Bulk water:** Removing the double-counted attraction lowered the modeled water surface tension close to real liquid water, and letting water's electron clouds respond electrically inside an idealized four-neighbor water network brought the modeled optical bending of light and electric shielding close to body-temperature water without fitting any continuous dials.
- **Amino-acid ordering versus absolute offset:** Integrating attraction and electric shielding across the entire surrounding water layer sorted oily, ring-shaped, alcohol, and amide side chains into nearly the same order measured in the lab, and placed every charged side chain far below every neutral one. However, every neutral side chain's computed hydration energy sat systematically too high compared with laboratory measurements. That upward shift left the largest positively charged side chain (arginine) just barely short of the strict pre-set charged-ion cutoff, and it also left water-loving neutral side chains above zero instead of negative. Two plausible candidate explanations for this offset are that our idealized four-neighbor water model is less densely packed than real liquid water, and that a smooth surrounding water layer omits direct, aimed hydrogen bonds on polar groups; our measurements motivate testing both mechanisms, though they do not yet separate how much each contributes.
- **Protein controls:** Every control arm that lowered the inflated surface tension — including the old Stage A weights at the new tension, the bare-tension ablation, the unchanged baseline, and all two hundred randomly shuffled weight tables — achieved zero decoys below the native structure. At the same lower tension, the new weights tied the old weights on decoy recognition and did not reach statistical significance against the shuffled controls, while the higher bare-tension ablation scored slightly better than the primary arm. One testable hypothesis is that the upward energy shift blurred the contrast between oily and polar side chains, weakening the primary arm's signal on proteins.

### 4. What does this tell us to try next?
Before making further protein-folding claims, the next stage should directly test the two candidate causes of the systematic upward hydration offset without introducing fitted protein parameters: (a) evaluating how water packing density between an open four-neighbor cage and real liquid density shifts hydration energies when separated from the dielectric constant, and (b) combining explicit first-shell water hydrogen bonds (already computed in Stage A) on polar and charged groups with the smooth outer shell beyond the first layer.

---

## Technical Details & Receipts

### Provenance, Custody & Formal Verification
- **Worktree / Branch:** `exp/rung31-multiscale-protein-folding`
- **Pre-run locked source commit:** `f045f2f9b5143709c92b30cdb1d38af38537dd2a` (`git.dirty = false`)
- **Pre-run bundle SHA-256:** `040f783711f9f8f4e83669a536493d5a4a33ec93f9776d7822f9c56f75533817`
- **Lean 4 formal verification:** `lake env lean -DwarningAsError=true Tools/WholeShellHydration.lean` exited `0`, printing all **19/19** theorems in `axioms.txt` with `[propext, Classical.choice, Quot.sound]` only (`0 sorryAx`).
- **Off-panel unit tests:** `python3 -B Tools/test_whole_shell_hydration.py` passed **5/5**.
- **Independent standalone verification:** `python3 -B Tools/check_whole_shell_hydration.py docs/audits/whole-shell-hydration` returned `CHECK PASS` (independently reproduced during post-run audit):
  - `n_files_verified = 5`, `n_upstream_pins_verified = 8`, `n_shuffled_perms_regenerated = 200`
  - `max_b1_err = 0.0`, `max_b2_err = 7.11e-15`, `max_b3_err = 1.91e-12` (all `< 1e-11`)
- **Sequential dual replay (Run 1 vs Run 2):** Executed sequentially by the study driver into separate scratch directories (`stagea2_run1`, `stagea2_run2`), with `diff -qr` exiting `0` across all 10 JSON and `.sha256` files (attested in the run log; the single-directory sealed copy is verified independently by `check_whole_shell_hydration.py`).

### Gate Scorecard (B1–B5)

| Gate | Verdict | Key Measured Values vs. Pre-Registered Thresholds |
|---|---|---|
| **B1 — Water & Dielectric** | **PASS** | `γ_CP = 0.09635 kcal/(mol·Å²) = 66.94 mN/m` (`∈ [0.085, 0.116]`, vs. 310 K water `70.1 mN/m`, −4.5%); `ε_∞ = 1.8772` (`n = 1.370` vs. IAPWS `n_D ≈ 1.331` at 589 nm, 310 K / `1.333` at 293 K); `ε_w = 72.44` (`∈ [50, 100]`, vs. 310 K water `74.2`, −2.4%); `ρ_tet = 0.02434 < ρ_sc = 0.03747 Å⁻³`; living water CLR RK4 `max_step_dF = -5.12e-7` (desorption, `k_end = 0.01050 < 0.05 K_bulk`) and `+1.18e-14` (healing from desorption endpoint, `\|k_end - K_bulk\| = 2.22e-8 < 1e-6`), stationary zero control `k_end = 0.0`. |
| **B2 — Whole-Shell Exactness** | **PASS** | Full `E(3)` (SO(3) rotation + O(3) reflection) across all 22 species: `max_e3_disp = 2.13e-14`, `max_e3_gb = 7.48e-14 kcal/mol` (`< 1e-11`); `min(B_i - R_vdW,i) = +0.1017 Å` (`≥ -1e-12`); quadrature `max \|ΔG(2048) - ΔG(4096)\| = 0.01115 kcal/mol` (`< 0.05`); `γ_eff^oil-water = 0.04802 kcal/(mol·Å²) = 33.36 mN/m` (`0 < γ_eff < γ_CP`). |
| **B3 — Amino-Acid Hydration** | **FAIL** *(ion floor miss by 0.954 kcal/mol)* | **14 neutral Wolfenden 1981 Table I:** **`ρ_s = 0.9473`, `p = 2.77 × 10⁻⁷`** (`≥ 0.80`, `< 1e-3`, beating `\|ρ(SASA_tot)\| = 0.1121` and Stage A's `0.6176`). Predicted minus experimental residuals span **`+7.45 kcal/mol` (`ALA`) to `+13.78 kcal/mol` (`HIS`), mean `+10.98 kcal/mol`** (`8/14` exceed `+11 kcal/mol`). **4 physiological ions:** `ASP⁻ = -67.57`, `GLU⁻ = -63.57`, `LYS⁺ = -48.85`, **`ARG⁺ = -39.05 kcal/mol`** (`HIP⁺ = -44.38`). All 4 ions sit `> 40.73 kcal/mol` below the lowest neutral (`ASN = +1.69`) and get `h_shell_norm == 0.0`, **but `max_ion = -39.046` missed `< -40.0 kcal/mol` by `0.954 kcal/mol`.** |
| **B4 — Locked Repeat Protein Transfer** | **PASS** *(no scale-specific superiority claim; see caveats)* | Primary `replace_burial_living`: `58/72 (80.6%) ≥ 58/72`; exact integer superiority vs 200-seed `shuffled_h_null` (`200 × 58 = 11,600 > 10,973`, mean `54.87/72`, one-sided permutation `p = 0.1443`); **`0/48` decoys below native on all 3 targets (`1VII: 0, 1CRN: 0, 1PGB: 0`)**; `ΔP_R(ext) = +1.103 > +0.5` (`-1.813 → -0.710`) with `P_R(ext) = -0.710 > P_R(cmp) = -2.141`. **Control caveats:** `stageA_h_at_gamma_eff` tied at `58/72` (`0/0/0`), `replace_burial_gamma_cp_ablation` outscored primary at `60/72` (`0/0/0`), and **all `200/200` shuffled permutations** plus baseline achieved `0/0/0` below native. |
| **B5 — Formal, Test, Checker & Replay** | **PASS** | `19/19` Lean theorems (`-DwarningAsError=true`), `5/5` off-panel tests, standalone `CHECK PASS` (`max_err = 1.91e-12 < 1e-11`), attested bit-exact sequential Run 1 vs Run 2 (`diff -qr` exit `0`). |

### Block 1 — Bulk Water Constants (`block1_water_dielectric.json`)

| Quantity | Stage A.2 Derived (Zero Continuous Fit) | Experiment (310 K Liquid Water) | Control / Comparison |
|---|---:|---:|---|
| Electronic cavity tension `γ_CP` | `0.09635 kcal/(mol·Å²)` (`66.94 mN/m`) | `0.1008 kcal/(mol·Å²)` (`70.1 mN/m`) | Stage A unbalanced `0.2011 kcal/(mol·Å²)` |
| Optical dielectric `ε_∞` / refractive index `n` | `1.8772` / `n = 1.3701` | `n_D ≈ 1.331` (589 nm, 310 K; `1.333` at 293 K, IAPWS) | Simple cubic `ε_∞,sc = 2.6035` (`n = 1.614`) |
| Static dielectric `ε_w` (Kirkwood–Fröhlich) | `72.44` (`1 - 1/ε_w = 0.9862`) | `74.2` (`1 - 1/ε_w = 0.9865`) | Bare rigid dipole (`ε_∞=1`): `43.31`; simple cubic: `156.46` |
| Tetrahedral number density `ρ_tet` | `0.02434 Å⁻³` | `0.0332 Å⁻³` (liquid) | Simple cubic `ρ_sc = 0.03747 Å⁻³` |

### Block 2 — Whole-Shell Hydration Across All 22 Species (`block2_whole_shell_aa.json`, Living Arm)

| Species | `q` | `SASA_tot` (Å²) | `ΔG_cav` | `ΔG_disp^shell` | `ΔG_elec^GB` | `ΔG_hyd^shell` (kcal/mol) | Wolfenden N14 (kcal/mol) | Residual (`Pred − Exp`) | `h_shell_norm` | `\|Δ(2048−4096)\|` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **ILE** | `0` | `278.75` | `+26.86` | `-14.54` | `-0.16` | **`+12.16`** | `+2.15` | `+10.01` | `1.000` | `0.0017` |
| **LEU** | `0` | `272.01` | `+26.21` | `-14.31` | `-0.11` | **`+11.79`** | `+2.28` | `+9.51` | `0.970` | `0.0025` |
| **VAL** | `0` | `244.97` | `+23.60` | `-12.09` | `-0.08` | **`+11.43`** | `+1.99` | `+9.44` | `0.939` | `0.0016` |
| **PRO** | `0` | `304.10` | `+29.30` | `-17.31` | `-1.06` | **`+10.93`** | — | — | `0.899` | `0.0034` |
| **MET** | `0` | `284.22` | `+27.39` | `-14.62` | `-1.91` | **`+10.86`** | `-1.48` | `+12.34` | `0.892` | `0.0022` |
| **CSS** | `0` | `286.54` | `+27.61` | `-14.52` | `-2.31` | **`+10.78`** | — | — | — | `0.0013` |
| **ALA** | `0` | `168.81` | `+16.27` | `-6.62` | `-0.26` | **`+9.39`** | `+1.94` | `+7.45` | `0.772` | `0.0011` |
| **CYS** | `0` | `213.34` | `+20.56` | `-9.41` | `-2.05` | **`+9.09`** | `-1.24` | `+10.33` | `0.747` | `0.0044` |
| **GLY** | `0` | `118.13` | `+11.38` | `-2.50` | `-0.00` | **`+8.88`** | — | — | `0.000` | `0.0001` |
| **PHE** | `0` | `307.05` | `+29.59` | `-18.91` | `-2.26` | **`+8.42`** | `-0.76` | `+9.18` | `0.692` | `0.0030` |
| **THR** | `0` | `227.96` | `+21.96` | `-10.76` | `-3.63` | **`+7.58`** | `-4.88` | `+12.46` | `0.623` | `0.0013` |
| **TYR** | `0` | `321.33` | `+30.96` | `-20.03` | `-4.85` | **`+6.09`** | `-6.11` | `+12.20` | `0.501` | `0.0014` |
| **SER** | `0` | `189.17` | `+18.23` | `-8.03` | `-4.24` | **`+5.95`** | `-5.06` | `+11.01` | `0.489` | `0.0004` |
| **TRP** | `0` | `354.87` | `+34.19` | `-23.44` | `-4.98` | **`+5.77`** | `-5.88` | `+11.65` | `0.474` | `0.0042` |
| **GLN** | `0` | `269.34` | `+25.95` | `-14.26` | `-8.11` | **`+3.57`** | `-9.38` | `+12.95` | `0.294` | `0.0088` |
| **HIS** | `0` | `277.29` | `+26.72` | `-16.04` | `-7.17` | **`+3.51`** | `-10.27` | `+13.78` | `0.288` | `0.0098` |
| **ASN** | `0` | `235.56` | `+22.70` | `-11.92` | `-9.09` | **`+1.69`** | `-9.68` | `+11.37` | `0.139` | `0.0047` |
| **ARG⁺** | `+1` | `340.82` | `+32.84` | `-19.71` | `-52.17` | **`-39.05`** | — | — | `0.000` | `0.0093` |
| **HIP⁺** | `+1` | `283.26` | `+27.29` | `-16.35` | `-55.33` | **`-44.38`** | — | — | — | `0.0087` |
| **LYS⁺** | `+1` | `308.95` | `+29.77` | `-16.59` | `-62.03` | **`-48.85`** | — | — | `0.000` | `0.0054` |
| **GLU⁻** | `-1` | `253.78` | `+24.45` | `-13.14` | `-74.88` | **`-63.57`** | — | — | `0.000` | `0.0076` |
| **ASP⁻** | `-1` | `220.19` | `+21.22` | `-10.69` | `-78.10` | **`-67.57`** | — | — | `0.000` | `0.0112` |

*Sensitivity arms & residual summary:*
- On the 14 Wolfenden neutrals, `ΔG_hyd^shell − ΔG_exp` ranges from `+7.446 kcal/mol` (`ALA`) to `+13.779 kcal/mol` (`HIS`), with mean `+10.977 kcal/mol` (`8/14` above `+11 kcal/mol`).
- `frozen` agrees with `living` to reported precision (`γ_eff = 0.048016`, `ρ_s = 0.9473`, `p = 2.77e-7`, `max_ion = -39.05`; max per-species hydration difference `~1.79e-9 kcal/mol`), confirming the pre-registered degeneracy.
- `cubic_density_sensitivity` (`ρ_sc = 0.03747 Å⁻³`, exceeding experimental liquid water density, and jointly shifting `ε_w` to `156.46`) gives `γ_eff = 0.021933`, `ρ_s = 0.8637` (`p = 6.85e-5`), `max_ion = -50.07`, and `min_n14 = -6.92`, moving `ASN` (`-4.81`) and `GLN` (`-4.19`) negative while leaving `SER` (`+1.58`) and `THR` (`+1.74`) positive. Thus it demonstrates sensitivity to the joint density/dielectric shift, not that realistic liquid packing alone removes the offset across all polar residues.

### Block 3 — Locked Repeat Protein Transfer (`block3_transfer.json`)

| Arm | `γ` (kcal/mol/Å²) | Wins `/72` (`cmp / ext`) | Mean Gap | Below Native (`1CRN / 1PGB / 1VII`) | `P_R(nat)` | `P_R(cmp)` | `P_R(ext)` |
|---|---:|---:|---:|---|---:|---:|---:|
| `baseline` | `0.00000` | `58 / 72` (`30 / 28`) | `+7.804` | `0 / 0 / 0` | `-0.227` | `-3.050` | `-1.813` |
| **`replace_burial_living` (Primary)** | **`0.04802`** | **`58 / 72` (`30 / 28`)** | **`+9.111`** | **`0 / 0 / 0`** | **`+0.620`** | **`-2.141`** | **`-0.710`** |
| `replace_burial_frozen` *(expected null)* | `0.04802` | `58 / 72` (`30 / 28`) | `+9.111` | `0 / 0 / 0` | `+0.620` | `-2.141` | `-0.710` |
| `stageA_h_at_gamma_eff` *(isolation ctrl)* | `0.04802` | `58 / 72` (`31 / 27`) | `+9.700` | `0 / 0 / 0` | `+0.822` | `-1.975` | `-0.482` |
| `replace_burial_gamma_cp_ablation` | `0.09635` | `60 / 72` (`32 / 28`) | `+11.904` | `0 / 0 / 0` | `+1.838` | `-0.889` | `+0.801` |
| `stageA_unbalanced_reference` *(anchor)* | `0.20113` | `60 / 72` (`33 / 27`) | `+20.428` | `0 / 0 / 3` | `+5.323` | `+2.519` | `+5.028` |
| `shuffled_h_null` (`200` seeds, `3201..3400`) | `0.04802` | `54.87 / 72` (`sum=10973`, `p=0.1443`) | — | `0 / 0 / 0` on all `200/200` perms | — | `-2.158` | `-0.776` |

*Anchor & control verification:*
- `stageA_unbalanced_reference` reproduced sealed Stage A's `block5_transfer.json` anchor (`60/72` wins, `3` below native on `1VII`, `P_R(ext) = +5.028`).
- `replace_burial_frozen` agreed with `replace_burial_living` to reported precision, as pre-registered (no living-vs-frozen claim).
- `replace_burial_living` tied `stageA_h_at_gamma_eff` (`58/72` vs `58/72`, with `stageA_h_at_gamma_eff` showing slightly larger `mean_gap = +9.700` vs `+9.111` and `P_R(ext) = -0.482` vs `-0.710`), scored below `replace_burial_gamma_cp_ablation` (`60/72` with `0/0/0`), and had non-significant permutation `p = 0.1443`. Furthermore, **all `200/200` shuffled permutations** (plus `baseline` and `stageA_h_at_gamma_eff`) achieved `0/0/0` decoys below native. Consequently, eliminating Stage A's `3` `1VII` decoys provides no evidence of amino-acid-weight specificity on this locked repeat panel — it is explained by removing Stage A's doubled surface tension (`0.2011 → 0.0964 / 0.0480`).

### Artifact SHA-256 Receipts (`docs/audits/whole-shell-hydration/`)
```text
5858329fecb1ce8fa47865613d544b14b73c555a86ebe912f3a02307336329d0  source.json
0163b81e1243b44adf7c3f89867cac4d57a7313fa0e6c4c4810a7eb540a78e9d  block1_water_dielectric.json
b3748321f2c09e9ef43fde4f85f1630256cb8c511e41df2d887391014da91103  block2_whole_shell_aa.json
eb074a7f92f34e2c4a9635d4be50920408afadd48635e542a35b251cc4d9e863  block3_transfer.json
bfbcc053ee780807a9102adba106f4feb52e2fc69004136eef6f40d99bc68cfc  summary.json
```
