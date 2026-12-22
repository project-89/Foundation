---
doc_id: foundation-hydration-zero-point-results-001
version: 1.0.0
last_updated: 2026-12-22
status: draft
author: Antigravity
contributors: []
parent_docs:
  - doc_id: foundation-hydration-zero-point-protocol-001
    relationship: implements
  - doc_id: foundation-whole-shell-hydration-results-001
    relationship: follows
  - doc_id: foundation-amino-chemistry-results-001
    relationship: extends
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [RSPT, morphometric-thermodynamics, Minkowski-functionals, Tang-Toennies, Pauli-repulsion, Grycuk-R6, Generalized-Born, CliffordCLR, amino-acids, protein-folding, stageA3]
last_sync: 2026-12-22
sync_notes: Initial Stage A.3 results report following clean locked dual replay and standalone verification (pending post-run audit before local seal).
---

# Rung 31 Stage A.3 — First-Principles Hydration Zero-Point Results

## Plain-English Conceptual Story

### 1. What was the hypothesis we were testing?
In Stage A.2, our zero-tuning water model sorted the amino acids into nearly the right order from oily to water-loving, yet every single neutral amino acid's water affinity sat far too high. That upward shift left water-loving neutral side chains on the wrong side of zero and left the largest positively charged side chain (arginine) just barely short of our charged-ion cutoff.

In Stage A.3, we tested whether fixing three missing geometric and physical pieces — accounting for the tight curvature of molecule-sized pockets in water, adding the short-range pushback that keeps water atoms from overlapping the solute, and tightening how water shields electric charges near an irregular molecular surface — strictly from pure math, geometry, and our already-sealed atomic constants (no tuned knobs, no machine learning, no lookup tables in the new hydration bridge, and no protein fitting) would erase the systematic upward offset on amino-acid hydration and sharpen protein-folding recognition on our locked three-protein test panel.

### 2. Did it pass, fail, or come back mixed?
**Mixed — a genuine breakthrough on molecular water affinity paired with a clean, diagnostic failure on the protein transfer test.**

Four of the five pre-registered gates passed cleanly: bulk water behavior and atomic force balance, exact surface geometry and symmetry, the strict amino-acid zero-point hydration benchmark, and formal mathematical proofs plus bit-exact reproducibility. On the neutral amino acids, the systematic upward shift collapsed right down to zero: every oily hydrocarbon side chain landed on the water-repelling side of zero, every strongly water-loving polar side chain landed cleanly on the water-attracting side of zero, the overall rank ordering improved further beyond Stage A.2, and all four charged side chains plunged deeply into the strongly water-loving region.

On the locked three-protein transfer test, however, the new scale failed the pass bar. It recognized fewer near-native decoys than both the untouched baseline and both earlier scales at the same surface tension, and it performed no better than randomly shuffled amino-acid weights.

### 3. Mechanically, *why* did it behave that way?
- **Why molecular water affinity snapped onto laboratory measurements:** Our pre-registered three-step breakdown isolated what each physical piece contributed. Replacing the flat-wall pocket cost with a curved, molecule-sized pocket removed nearly the entire upward energy shift on its own, because carving a small, tightly curved pocket does not force surrounding water molecules to sacrifice as much hydrogen-bond cohesion per unit surface as facing a flat wall does. Adding short-range overlap pushback modestly lifted the average energy while nudging the amino-acid rank order even closer to laboratory measurements. Finally, replacing the overly generous electric-shielding approximation with a sharper surface-distance shielding law pulled polar and charged side chains right down onto their measured affinities, shrinking the remaining average error and centering the overall bias near zero. We note transparently that these fourteen neutral compounds are the same laboratory set already inspected in Stages A and A.2 (so this is a repeat-panel test rather than a blind out-of-sample check), and our water model runs at body temperature while the reference table was measured at room temperature.
- **Why the protein transfer test failed — and what it revealed:** This failure confirmed a subtle thermodynamic-cycle warning we wrote down before running the experiment. Stage A.3 accurately measured the energy of transferring an amino acid from **empty vacuum into liquid water**. In real laboratory measurements of vapor-to-water transfer, aromatic ring and sulfur-containing side chains (phenylalanine, methionine, cysteine, tryptophan, and tyrosine) actually sit slightly on the water-attracting side of zero — because even a greasy ring prefers liquid water over an empty vacuum! Since our protein-burial recipe simply zeroed out every side chain below zero, fixing the vapor-to-water zero point accidentally turned off all aromatic and sulfur core residues, leaving only the four simple alkane side chains (plus a tiny contribution from proline) carrying the entire hydrophobic burial force. Without aromatic and sulfur core packing, the primary protein arm lost decoy-recognition accuracy and could not separate from random shuffles. Real protein folding does not move side chains from vacuum into water; it moves them from the **oily hydrocarbon core of a folded protein into water**, where aromatic and sulfur groups strongly prefer the oily core over water.
- **Living versus frozen controls:** At the bulk curved-water level, letting the water network actively adjust its coupling around curved pockets lowered the interfacial cost below a frozen-bulk water network across every tested pocket radius. Inside the molecular and protein transfer stages, however, the curved-pocket law uses an analytical formula anchored to bulk water properties and sealed atomic shapes whose living and frozen versions differ only by numerical dust, so the frozen protein arm stayed an expected null control and no living-versus-frozen protein-transfer advantage is claimed.

### 4. What does this tell us to try next?
**Stage A.4 — Close the physical oil-to-water transfer cycle without fitting any new parameters.** Now that the zero-parameter vapor-to-water physics is landing close to laboratory accuracy, the exact next test is to run this same curved-pocket, force-balanced dispersion/pushback, and electric-shielding engine twice: once in liquid water and once in a liquid hydrocarbon (oil) medium derived strictly from our already-sealed carbon and hydrogen atomic constants, and take the difference (vapor-to-water minus vapor-to-oil = oil-to-water). That directly tests whether switching from the vapor-to-water cycle to the true oil-to-water cycle restores aromatic and sulfur core burial, matches classic laboratory cyclohexane-to-water transfer measurements, and yields a genuine scale-specific improvement on both the locked repeat protein panel and fresh unseen protein structures.

---

## Technical Details & Receipts

### Provenance, Custody & Formal Verification
- **Worktree / Branch:** `exp/rung31-multiscale-protein-folding`
- **Pre-run locked source commit:** `3d4652cef68309268f15196225ec6f88c2921fd5` (`git.dirty = false`)
- **Pre-run bundle SHA-256:** `9858b779e63fb0ef1457e3cebdb416a0e92c44e2503708b554715a140cc96179`
- **Lean 4 formal verification:** `lake env lean -DwarningAsError=true Tools/HydrationZeroPoint.lean` exited `0`, printing all **22/22** theorems in `axioms.txt` with `[propext, Classical.choice, Quot.sound]` only (`0 sorryAx`), certifying `e2Tail` derivative/antitonicity, Tang–Toennies pair force balance `U'(R_c) = 0` & contact negativity, Ashbaugh–Pratt RSPT `C¹` splice & positivity, unconditional multi-interval ray-ensemble `R ≤ B_R6 ≤ B_CFA` via cubic superadditivity + Jensen, conformal discriminant `A² − B² = 4/D²`, variational scaling, and `LP095` conjunction.
- **Off-panel unit tests:** `python3 -B Tools/test_hydration_zero_point.py` passed **6/6** (including 2-unequal-sphere analytic `A`/`H`, 4-sphere independent 3D seam-circle test, 3-ball tunnel `χ = 0`, hollow octahedron void `χ = 2`, 4-ball reflection conditioning `< 1e-12`, coincident equal balls, `e2Tail` FD + pair force balance, `R_vdW ≤ B_R6 ≤ B_CFA` + `E(3)`, RSPT `C¹` splice + living-vs-frozen curved CLR, and Block 3 tie-safety).
- **Independent standalone verification:** `python3 -B Tools/check_hydration_zero_point.py docs/audits/hydration-zero-point` returned `CHECK PASS`:
  - `n_files_verified = 5`, `n_upstream_pins_verified = 9`, `n_shuffled_perms_regenerated = 200`
  - `max_b1_err = 0.0`, `max_b2_err = 1.421e-14`, `max_b3_err = 1.907e-12` (all `< 1e-11`)
- **Sequential dual replay (Run 1 vs Run 2):** Executed sequentially from clean locked commit `3d4652cef` into separate scratch directories (`stagea3_run1`, `stagea3_run2`), with `diff -qr` exiting `0` across all 10 JSON and `.sha256` files (attested in the run log; the single-directory sealed copy is verified independently by `check_hydration_zero_point.py`).

### Gate Scorecard (C1–C5)

| Gate | Verdict | Key Measured Values vs. Pre-Registered Thresholds |
|---|---|---|
| **C1 — Water, RSPT, Curved CLR & Force Balance** | **PASS** | `γ_CP = 0.09635 kcal/(mol·Å²) = 66.94 mN/m` (`∈ [0.085, 0.116]`, vs. 310 K water `70.1 mN/m`, −4.5%); `ε_∞ = 1.8772` (`n = 1.3701`); `ε_w = 72.44` (`∈ [50, 100]`, vs. 310 K `74.2`, −2.4%); `y_w = (4π/3)ρ_tet R_w³ = 0.3779` (`∈ [0.30, 0.45]`); `c₀ = 0.2924 kcal/mol > 0`, `c₁ = 0.05773 kcal/(mol·Å) > 0`, `c₂ = γ_CP > 0`; living curved `CliffordCLR` strictly below frozen-bulk at all 5 test radii (`3.5..10.0 Å`, crossover `R_crit = 2.5 R_OO = 7.4707 Å`); all 12 `element–{O,H}` pairs satisfy `\|U'(R_c)\| ≤ 2.22e-16 < 1e-12`, `A_iw > 0`, `x_c ≥ 8.407 > 8.0`, `U(R_c) ≤ -0.0709 < 0`. |
| **C2 — Minkowski, R6 & Full `E(3)` Exactness** | **PASS** | Across all 22 species: Weighted Alpha-Complex `χ == 1`, `A_vdW > 0`, `H_vdW > 0`, `W_cav^RSPT > 0`, `ΔG_vdW^TT-shell < 0`; full `E(3)` (`SO(3)` rot + `O(3)` refl) max relative errors: `A_vdW = 1.14e-15`, `H_vdW = 2.05e-15`, `W_cav = 1.07e-15`, `ΔG_vdW = 1.87e-15`, `ΔG_R6-GB = 9.38e-15` (overall `9.38e-15`, all `< 1e-11`); `min(B_R6 − R_vdW) = +0.0825 Å`, `min(B_CFA − B_R6) = +0.0192 Å`; quadrature `max \|ΔG^A3(2048) − ΔG^A3(4096)\| = 0.00964 kcal/mol < 0.05`; `γ_eff^A3 = 0.05191 kcal/(mol·Å²) = 36.06 mN/m` (`0 < γ_eff^A3 < γ_CP`). |
| **C3 — Zero-Point Amino-Acid Hydration** *(post-diagnosis repeat panel, 310 K vs 298 K ref)* | **PASS** | **14 neutral Wolfenden 1981 Table I:** **`ρ_s = 0.9604`, `p = 5.08 × 10⁻⁸`** (`≥ 0.85`, `< 1e-3`, beating `\|ρ(SASA_tot)\| = 0.1121`, Stage A `0.6176`, and Stage A.2 `0.9473`); **`MAE = 1.018 kcal/mol`** (`< 3.5`); **`mean(Pred − Exp) = -0.064 kcal/mol`** (`\|mean\| < 2.5`; residual range `-2.73` on `PHE` to `+1.77` on `THR`). **Exact sign separation:** all 4 alkanes (`ALA +1.05`, `VAL +1.59`, `ILE +1.87`, `LEU +1.99`) strictly `> 0`; all 7 polar H-bonders (`THR -3.11`, `SER -3.76`, `TYR -6.89`, `TRP -7.53`, `GLN -8.86`, `HIS -9.24`, `ASN -10.25`) strictly `< 0` (`h_A3 == 0.0`). **4 physiological ions:** `ARG⁺ = -54.53`, `LYS⁺ = -63.86`, `GLU⁻ = -79.56`, `ASP⁻ = -82.51 kcal/mol` (`HIP⁺ = -58.69`), all strictly `< -40.0 kcal/mol` (`max_ion = -54.53`, `h_A3 == 0.0`). |
| **C4 — Locked Repeat Protein Transfer** | **FAIL** *(vapor→water cycle zeroed out PHE/MET/CYS/TRP/TYR)* | Primary `replace_burial_living`: **`54/72 (75.0%) < 58/72`** (`cmp = 30/36, ext = 24/36`); `0/48` decoys below native (`1CRN: 0, 1PGB: 0, 1VII: 0`); `ΔP_R(ext) = +0.327 < +0.5` (`-1.813 → -1.485`, `P_R(ext) = -1.485 > P_R(cmp) = -2.757`); exact integer check vs 200-seed `shuffled_h_null` (`200 × 54 = 10,800 > 10,770`, mean `53.85/72`, one-sided empirical permutation `p = 0.5970`, `119/200` perms `≥ 54`). Trailed BOTH equal-tension isolation controls (`stageA2_h_at_gamma_eff_A3 = 58/72`, `stageA_h_at_gamma_eff_A3 = 59/72`). |
| **C5 — Formal, Test, Checker & Replay** | **PASS** | `22/22` Lean theorems (`-DwarningAsError=true`), `6/6` off-panel tests, standalone `CHECK PASS` (`max_err = 1.91e-12 < 1e-11`), attested bit-exact sequential Run 1 vs Run 2 (`diff -qr` exit `0`). |

### Block 1 — Bulk Water RSPT Constants & Living-vs-Frozen Curved `CliffordCLR` (`block1_water_rspt.json`)

- **Bulk water & RSPT morphometric coefficients (living arm, `T = 310 K`, zero continuous fitted parameters):**
  - `R_OO = 2.9883 Å`, `R_w = R_vdW(O) = 1.5476 Å`, `ρ_tet = 0.02434 Å⁻³`, `y_w = (4π/3)ρ_tet R_w³ = 0.37790`
  - `γ_CP = 0.09635 kcal/(mol·Å²) = 66.94 mN/m`, `ε_∞ = 1.8772` (`n = 1.3701`), `ε_w = 72.44`
  - `c₀ = -k_B T ln(1 − y_w) = 0.29241 kcal/mol`, `c₁ = 3 y_w k_B T / (4π(1 − y_w) R_w) = 0.05773 kcal/(mol·Å)`, `c₂ = γ_CP = 0.09635 kcal/(mol·Å²)`
- **Living vs. frozen-bulk curved-cavity `CliffordCLR` test (`R_crit = 2.5 R_OO = 7.4707 Å`):**

| Cavity Radius `R_SAS` (Å) | `f_block` | `c_local` | `K_eq` (Living) | `ΔF_living` (kcal/mol) | `ΔF_frozen_bulk` (kcal/mol) | `ΔF_living < ΔF_frozen` |
|---:|---:|---:|---:|---:|---:|---|
| `3.50` | `0.2866` | `0.7139` | `0.7621` | `0.7901` | `1.2206` | `true` |
| `4.50` | `0.3340` | `0.6942` | `0.5785` | `0.8365` | `1.4226` | `true` |
| `6.00` | `0.3755` | `0.6769` | `0.3510` | `0.8571` | `1.5994` | `true` |
| `7.47` | `0.4000` | `0.6667` | `0.0067` | `0.8604` | `1.7037` | `true` |
| `10.00` | `0.4253` | `0.6561` | `0.0000` | `0.8604` | `1.8115` | `true` |

- **Pair force balance across all 12 `element–{O,H}` pairs:** `max \|U'(R_c)\| = 2.22e-16`, `min x_c = 8.407` (`H–H`), `max x_c = 12.475` (`N–O`), `U(R_c) ∈ [-0.3003 (S–O), -0.0709 (H–H)] kcal/mol`.

### Block 2 — Three-Step Causal Ablation Ladder & All 22 Species (`block2_hydration_zero_point.json`, Living Arm)

#### 3-Step Causal Ablation on the 14 Wolfenden 1981 Table I Neutrals
| Step | Spearman `ρ_s` | Two-sided `p` | `MAE` (kcal/mol) | `mean(Pred − Exp)` (kcal/mol) | Residual Range `[min, max]` (kcal/mol) |
|---|---:|---:|---:|---:|---|
| `Stage A.2 baseline` (flat SAS + TT disp + CFA-GB) | `0.9473` | `2.77 × 10⁻⁷` | `10.977` | `+10.977` | `[+7.45, +13.78]` |
| `Step 1` (+ Morphometric RSPT cavity curvature only) | `0.9429` | `4.44 × 10⁻⁷` | `1.364` | `-0.289` | `[-3.47, +1.83]` |
| `Step 2` (+ Force-balanced TT Pauli repulsion) | `0.9604` | `5.08 × 10⁻⁸` | `1.370` | `+0.794` | `[-2.05, +2.87]` |
| **`Step 3` (+ Grycuk R6-GB = Full Stage A.3)** | **`0.9604`** | **`5.08 × 10⁻⁸`** | **`1.018`** | **`-0.064`** | **`[-2.73, +1.77]`** |

#### All 22 Sealed Species (Living Arm, Sorted Descending by `ΔG_hyd^A3`)
| Species | `q` | `A_vdW` (Å²) | `H_vdW` (Å) | `W_cav^RSPT` | `ΔG_disp` | `ΔG_rep` | `ΔG_elec^R6` | `ΔG_hyd^A2` | `ΔG_hyd^A3` (kcal/mol) | Wolfenden N14 | Residual (`Pred − Exp`) | `h_A3` | `\|Δ(2048−4096)\|` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **GLY** | `0` | `28.76` | `19.21` | `+4.17` | `-2.50` | `+0.34` | `-0.00` | `+8.88` | **`+2.02`** | — | — | `0.000` | `0.0001` |
| **LEU** | `0` | `126.90` | `48.46` | `+15.32` | `-14.31` | `+1.06` | `-0.08` | `+11.79` | **`+1.99`** | `+2.28` | `-0.29` | `1.000` | `0.0027` |
| **ILE** | `0` | `128.06` | `49.74` | `+15.50` | `-14.54` | `+1.08` | `-0.17` | `+12.16` | **`+1.87`** | `+2.15` | `-0.28` | `0.942` | `0.0005` |
| **VAL** | `0` | `104.21` | `43.03` | `+12.82` | `-12.09` | `+0.95` | `-0.08` | `+11.43` | **`+1.59`** | `+1.99` | `-0.40` | `0.801` | `0.0009` |
| **ALA** | `0` | `54.76` | `27.77` | `+7.17` | `-6.62` | `+0.66` | `-0.16` | `+9.39` | **`+1.05`** | `+1.94` | `-0.89` | `0.528` | `0.0007` |
| **PRO** | `0` | `148.25` | `54.34` | `+17.71` | `-17.31` | `+1.21` | `-1.45` | `+10.93` | **`+0.16`** | — | — | `0.079` | `0.0027` |
| **MET** | `0` | `130.00` | `50.20` | `+15.72` | `-14.62` | `+1.15` | `-2.25` | `+10.86` | **`-0.004`** | `-1.48` | `+1.48` | `0.000` | `0.0020` |
| **CSS** | `0` | `132.83` | `50.35` | `+16.00` | `-14.52` | `+1.21` | `-2.74` | `+10.78` | **`-0.05`** | — | — | — | `0.0010` |
| **CYS** | `0` | `81.55` | `35.34` | `+10.19` | `-9.41` | `+0.86` | `-2.30` | `+9.09` | **`-0.66`** | `-1.24` | `+0.58` | `0.000` | `0.0043` |
| **THR** | `0` | `91.09` | `39.37` | `+11.34` | `-10.76` | `+0.87` | `-4.56` | `+7.58` | **`-3.11`** | `-4.88` | `+1.77` | `0.000` | `0.0012` |
| **PHE** | `0` | `142.52` | `50.47` | `+16.94` | `-18.91` | `+1.41` | `-2.93` | `+8.42` | **`-3.49`** | `-0.76` | `-2.73` | `0.000` | `0.0015` |
| **SER** | `0` | `66.60` | `31.68` | `+8.54` | `-8.03` | `+0.72` | `-4.99` | `+5.95` | **`-3.76`** | `-5.06` | `+1.30` | `0.000` | `0.0006` |
| **TYR** | `0` | `152.87` | `53.27` | `+18.10` | `-20.03` | `+1.47` | `-6.44` | `+6.09` | **`-6.89`** | `-6.11` | `-0.78` | `0.000` | `0.0013` |
| **TRP** | `0` | `177.28` | `60.21` | `+20.85` | `-23.44` | `+1.68` | `-6.62` | `+5.77` | **`-7.53`** | `-5.88` | `-1.65` | `0.000` | `0.0032` |
| **GLN** | `0` | `120.00` | `47.42` | `+14.59` | `-14.26` | `+1.07` | `-10.26` | `+3.57` | **`-8.86`** | `-9.38` | `+0.52` | `0.000` | `0.0059` |
| **HIS** | `0` | `120.56` | `46.37` | `+14.59` | `-16.04` | `+1.23` | `-9.01` | `+3.51` | **`-9.24`** | `-10.27` | `+1.03` | `0.000` | `0.0079` |
| **ASN** | `0` | `95.56` | `39.70` | `+11.79` | `-11.92` | `+0.96` | `-11.08` | `+1.69` | **`-10.25`** | `-9.68` | `-0.57` | `0.000` | `0.0049` |
| **ARG⁺** | `+1` | `168.23` | `58.98` | `+19.91` | `-19.71` | `+1.41` | `-56.14` | `-39.05` | **`-54.53`** | — | — | `0.000` | `0.0073` |
| **HIP⁺** | `+1` | `125.39` | `48.08` | `+15.15` | `-16.35` | `+1.23` | `-58.73` | `-44.38` | **`-58.69`** | — | — | — | `0.0061` |
| **LYS⁺** | `+1` | `150.10` | `56.07` | `+17.99` | `-16.59` | `+1.17` | `-66.43` | `-48.85` | **`-63.86`** | — | — | `0.000` | `0.0002` |
| **GLU⁻** | `-1` | `109.09` | `43.76` | `+13.33` | `-13.14` | `+1.00` | `-80.75` | `-63.57` | **`-79.56`** | — | — | `0.000` | `0.0067` |
| **ASP⁻** | `-1` | `85.62` | `37.14` | `+10.69` | `-10.69` | `+0.88` | `-83.39` | `-67.57` | **`-82.51`** | — | — | `0.000` | `0.0096` |

*Notes on Block 2:*
- Exact Weighted Alpha-Complex Euler characteristic `χ_vdW == 1` on all `22/22` species.
- `MET` evaluates to `-0.00449 kcal/mol` (strictly negative), so only 5 of 20 protein residues carry nonzero `h_A3`: `LEU (1.000)`, `ILE (0.942)`, `VAL (0.801)`, `ALA (0.528)`, and `PRO (0.079)`.
- `frozen` agrees with `living` to reported precision (`γ_eff^A3 = 0.051907`, `ρ_s = 0.9604`, `MAE = 1.018`, `max |ΔG_living − ΔG_frozen| = 1.64e-9 kcal/mol`), confirming the pre-registered degeneracy.
- `Stage A.2` baseline values inside the ablation ladder match sealed `docs/audits/whole-shell-hydration/block2_whole_shell_aa.json` (`MAE = 10.9766`, `ρ_s = 0.9473`).

### Block 3 — Locked Repeat Protein Transfer (`block3_transfer.json`)

| Arm | `γ` (kcal/mol/Å²) | Wins `/72` (`cmp / ext`) | Mean Gap | Below Native (`1CRN / 1PGB / 1VII`) | `P_R(nat)` | `P_R(cmp)` | `P_R(ext)` |
|---|---:|---:|---:|---|---:|---:|---:|
| `baseline` | `0.00000` | `58 / 72` (`30 / 28`) | `+7.804` | `0 / 0 / 0` | `-0.227` | `-3.050` | `-1.813` |
| **`replace_burial_living` (Primary)** | **`0.05191`** | **`54 / 72` (`30 / 24`)** | **`+7.473`** | **`0 / 0 / 0`** | **`-0.028`** | **`-2.757`** | **`-1.485`** |
| `replace_burial_frozen` *(expected null)* | `0.05191` | `54 / 72` (`30 / 24`) | `+7.473` | `0 / 0 / 0` | `-0.028` | `-2.757` | `-1.485` |
| `stageA2_h_at_gamma_eff_A3` *(isolation ctrl #1)* | `0.05191` | `58 / 72` (`30 / 28`) | `+9.335` | `0 / 0 / 0` | `+0.718` | `-2.040` | `-0.588` |
| `stageA_h_at_gamma_eff_A3` *(isolation ctrl #2)* | `0.05191` | `59 / 72` (`31 / 28`) | `+9.973` | `0 / 0 / 0` | `+0.936` | `-1.860` | `-0.342` |
| `replace_burial_gamma_cp_ablation` | `0.09635` | `52 / 72` (`28 / 24`) | `+8.447` | `0 / 0 / 0` | `+0.453` | `-2.220` | `-0.865` |
| `stageA_unbalanced_reference` *(anchor)* | `0.20113` | `60 / 72` (`33 / 27`) | `+20.428` | `0 / 0 / 3` | `+5.323` | `+2.519` | `+5.028` |
| `shuffled_h_null` (`200` seeds, `3201..3400`) | `0.05191` | `53.85 / 72` (`sum=10770`, `p=0.5970`) | — | `0 / 0 / 0` on all `200/200` perms | — | `-2.914` | `-1.665` |

*Anchor & control verification:*
- `stageA_unbalanced_reference` reproduced sealed Stage A's `block5_transfer.json` anchor (`60/72`, `3` below on `1VII`, `P_R(ext) = +5.028481`).
- `replace_burial_frozen` agreed with `replace_burial_living` to reported precision (`54/72`, `0/0/0`, `P_R(ext) = -1.485`), confirming the pre-registered null (no living-vs-frozen protein-transfer claim).
- `replace_burial_living` (`54/72`, `ΔP_R(ext) = +0.327`) failed Gate C4, trailing both equal-tension isolation controls (`stageA2_h_at_gamma_eff_A3 = 58/72`, `stageA_h_at_gamma_eff_A3 = 59/72`) and showing no separation from `shuffled_h_null` (`mean = 53.85/72`, `119/200` perms `≥ 54`, `p = 0.5970`). Every arm at `γ ≤ 0.09635` — including all `200/200` shuffled permutations and `baseline` — achieved `0/0/0` decoys below native. This directly supports the thermodynamic-cycle diagnosis: vapor→water clipping zeroed out `PHE`, `MET`, `CYS`, `TRP`, and `TYR`, motivating Stage A.4's oil→water transfer cycle (`ΔG_oil→water = ΔG_vapor→water − ΔG_vapor→oil`).

### Artifact SHA-256 Receipts (`docs/audits/hydration-zero-point/`)
```text
c5a87a1bcf360f964539666366cb1a644b24fe119d2e10ac43743a38f605ee6b  source.json
283d7cbed7415f4517caec446c7dc148b8dfab12f93065c374810614a6681c92  block1_water_rspt.json
fc4bc7ff733501cdabdf3e9811987f94c90ccdf9c1c84bd22efe91d53b24f89e  block2_hydration_zero_point.json
d69822ef318cd689653bac76b997e0ad75c3f6df8fb82facce1445216d4fbbf3  block3_transfer.json
378ab43298fd113ecda80819ba365928dce3f24272852d18fc1cde4c228a30c3  summary.json
```
