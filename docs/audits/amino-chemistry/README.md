---
doc_id: foundation-amino-chemistry-results-001
version: 1.0.0
last_updated: 2026-12-22
status: sealed
author: Antigravity
contributors: [Astra, Fable]
parent_docs:
  - doc_id: foundation-amino-chemistry-protocol-001
    relationship: fulfills
  - doc_id: foundation-folding-derivation-audit-001
    relationship: follows
  - doc_id: foundation-atomic-residue-transfer-001
    relationship: follows
child_docs: []
related_docs:
  - doc_id: foundation-exp-lp096-results
    relationship: references
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, LP095, LP096, water, peptide, amino-acids, dispersion, hydration, bottom-up, stageA]
last_sync: 2026-12-22
sync_notes: Sealed Stage A Run 1 results, independent checker receipts, honest mixed-gate mechanical diagnosis, and Stage A.2 whole-shell roadmap.
---

# Rung 31 Stage A — Bottom-Up Coherence Chemistry Bridge Results

## Plain-English Conceptual Story

### 1. What hypothesis were we testing?
We wanted to see whether our locked first-principles atomic-cloud and coherence-lattice physics can build the entire chemical foundation of proteins from the ground up — **with no neural networks, no empirical chemistry lookup tables, and no native protein coordinates** — moving step by step from the six biological elements (hydrogen, carbon, nitrogen, oxygen, phosphorus, and sulfur), to liquid water, to the repeating peptide backbone, to all twenty canonical amino acids, and finally testing those freshly derived numbers straight onto our sealed three-protein folding benchmark with zero parameter tuning.

### 2. Did it pass, fail, or come back mixed?
**Mixed — and remarkably clear.**
- **Atoms, Water, and the Peptide Backbone all passed cleanly.** Every single physical check on atomic sizes, polarizabilities, water cluster cooperativity, hydrogen-bond directionality, amide bond stiffness, water-versus-peptide bond competition, and mirror-image amino-acid handedness succeeded on the first locked run.
- **Amino Acids and Protein Transfer came back mixed:** almost every individual chemistry and protein check passed cleanly, while two specific preregistered summary gates missed — and both misses trace back to the exact same simple physical imbalance.
- **Verification & Reproducibility:** All formal Lean proofs, all off-panel physics tests, and the completely independent standalone verifier passed cleanly. On the sequential replay check, the first three blocks matched byte-for-byte between Run 1 and Run 2 before Run 2 was stopped during Block 4 by user cancellation; by user choice we sealed the verified Run 1 dataset honestly and documented the partial replay rather than delaying the next scientific step.

### 3. Mechanically, *why* did it behave that way?
- **The underlying first-principles chemistry worked strikingly well.** Every single one of the twenty-two standalone amino-acid building blocks relaxed to a clean equilibrium geometry, conserved electric charge accurately, obeyed exact rotation invariance for both dipoles and exposed surface areas, snapped every covalent bond sharply open above our living coherence threshold while keeping intermolecular hydrogen bonds below it, and separated all four charged side chains cleanly from all fourteen neutral ones. (Half of the twenty-two side-chain-plus-water complex relaxations stopped at our fixed step cap and are flagged transparently in the tables below.) Even better, the direct water-binding energy of a single probe water molecule against each side chain ranked all fourteen neutral reference amino acids in strong agreement with classic experimental hydration measurements — purely from first principles, with zero lookup tables.
- **Why the combined hydration gate missed:** Our preregistered first-pass hydration formula added the full energetic cost of carving an **entire** water cavity around a molecule to the attraction of just **one** probe water molecule. Just as our pre-run chemistry review warned could happen, the full-shell cavity penalty is several times larger than a single water bond. As a result, large residues that also carry polar or aromatic groups — like tryptophan, tyrosine, and even charged lysine — got penalized for their full surface area without receiving credit for the rest of their water shell, dragging the combined ranking below both our correlation and significance targets and leaving charged side chains slightly positive on the hydrophobicity scale.
- **Why the protein transfer test almost swept every check:** Even using that unbalanced first-pass scale, replacing the inherited protein burial term with our zero-table chemistry scale **improved** near-versus-far decoy pair recognition over both the baseline and shuffled-chemistry controls, flipped extended protein chains from drifting outward to pulling strongly inward (twice as strongly on extended chains as on compact ones), and kept zero decoys below the native structure on both larger proteins. The sole miss was three over-compacted near-decoys sneaking below the native state on the smallest protein. Independent decomposition of those three cases confirms that the heavy overall surface penalty itself — rather than charged residues alone — is what overturns their otherwise favorable non-surface score gaps.
- **Honest living-versus-frozen accounting:** As expected from our earlier atomic physics, vacuum dielectric softening on isolated light atoms is tiny, so the isolated-atom living and frozen sensitivity arms match closely. The real living-lattice physics appears in the sharp covalent bond snap-open thresholds and the continuous self-adjusting water-network dynamics calibrated here for Stage B.

### 4. What does this tell us to try next?
We do **not** need to re-run the expensive multi-atom wave relaxations — Stage A has already sealed all twenty-two relaxed amino-acid structures, their electron-cloud multipoles, exact surface areas, pairwise dispersion laws, and water-binding strengths. A natural **hypothesis** for the next follow-up (**Stage A.2 — Whole-Shell Hydration Balance**) is that matching the full-shell cavity cost with a true **whole-shell** water attraction derived strictly from these sealed Stage A quantities could resolve both misses:
1. Subtract the smooth nonpolar solute–water dispersion shell across the exposed surface, reducing the bare vacuum cavity cost toward the physical oil–water interfacial tension so over-compacted decoys on the smallest protein are not artificially favored.
2. Credit every exposed polar/charged surface site (via our derived electrostatic potential and water-probe coupling) rather than just a single probe water molecule, testing whether balanced whole-shell attraction recovers both the neutral hydration ranking and strong hydrophilicity for charged side chains.

---

## Technical Details & Sealed Receipts

### Provenance & Verification Summary
- **Locked clean Git commit:** `8882c4316fb33f998553ef53799304c24fc2800c` on local branch `exp/rung31-multiscale-protein-folding` (`dirty: false`).
- **Pre-run source bundle SHA-256 (13 files):** `8e57cff084fc0463d8522af03ed651a1e4fc4ce4af6e28464af026ac44ad0aa7`.
- **Pinned `LP096` C99 kernel SHA-256:** `efe7cba95bc70d6ef77d1b8989750fcb6140a18e65ac8b53536bee196198b8dc`.
- **Lean 4 formal bridge:** `Tools/AminoAcidChemistry.lean` compiled with `lake env lean -DwarningAsError=true` — **27/27** public theorems verified with `[propext, Classical.choice, Quot.sound]` only and zero `sorryAx` (`docs/audits/amino-chemistry/axioms.txt`).
- **Off-panel physics/geometry test suite:** `Tools/test_amino_chemistry.py` — **7/7 PASS** (`30s`), including exact analytical SASA rotational invariance (`< 2.5e-11 Å²` across all 22 species, `< 8.5e-11 Å²` on native proteins) and exact `Tools/tip_coarse.py:45-55` CB match (`1.78e-15 Å`).
- **Standalone independent verifier:** `python3 -B Tools/check_amino_chemistry.py docs/audits/amino-chemistry` → **`CHECK PASS`** across all 7 sealed JSON artifacts:
  - `max_b1_err = 8.53e-14`, `max_b2_err = 4.00e-15`, `max_b3_err = 0.0`, `max_b4_err = 0.0`, `max_b5_err = 6.95e-15`.
- **Pre-run multi-model adversarial reviews (unanimous `APPROVE TO LOCK`, 0 P0 / 0 P1):**
  - Fable R2 (`claude-fable-5-2`, `high`): `APPROVE TO LOCK` (0 P0 / 0 P1).
  - Astra R3 (`gpt-6.3-astra`, `high`): `APPROVE TO LOCK` (0 P0 / 0 P1).
  - Post-lock numerical convergence updates prior to Run 1: diffuse `6-31+G(d,p)` SCF tolerance matched to `5e-10` (above the `2.65e6`-conditioned float64 commutator floor on `PHE+H2O` and `2×` tighter than Gate A4's `1e-9` cutoff), Superposition of Fragment Densities (`SOF`) warm-starts on complexes, and adaptive trust-region BFGS (`max_steps=160`) so `PRO` and `TYR` monomers converge cleanly `< 5e-5`.
- **Dual replay status (Gate A6 honest accounting):** `source.json`, `block1_atoms.json`, `block2_water.json`, and `block3_peptide.json` matched **byte-for-byte** (`cmp -s` exit `0`) between sequential Run 1 and Run 2. Run 2 was stopped during Block 4 by user cancellation (`2026-12-22T04:11:53Z`); per user choice, verified Run 1 is sealed directly and Gate A6 is recorded as **PARTIAL** (Lean + off-panel + standalone check + Blocks 1–3 bit-exact replay passed; Blocks 4–5 replay omitted).

### Pre-Registered Acceptance Gate Scorecard

| Gate | Status | Key Sealed Measurements |
|---|---|---|
| **A1 — Atoms** | **PASS** | `max \|Z_int - Z\| = 1.56e-13` (living) / `1.71e-13` (both arms); all `CS ∈ (0.21, 0.40)`; exact `P > S > C > N > O > H` ordering for `R_vdW` & `alpha_kw`; all 21 pairs `S_rho > 0`, `b_ov > 0`, `C6 ≤ sqrt(C6_AA C6_BB)`. |
| **A2 — Water** | **PASS** | `H2O`, `(H2O)2`, `(H2O)3`, `(H2O)4` all converged; polished dimer `dE_CP = -4.440`, `dE_tot = -7.291 kcal/mol`; fixed-`R_OO` (`2.95 Å`) angular scan `-7.523 → +1.237 kcal/mol` (`0° → 90°`); cooperativity `u4/u2 = 1.410` (`7.902 → 11.140 kcal/mol/HB`); `gamma_chem = 0.2011 kcal/(mol·Å²)`; ODE Lyapunov `max_step_dF ≤ 1.47e-14`. |
| **A3 — Peptide** | **PASS** | `trans/cis NMA` both converged (`E_cis - E_trans = +3.389 kcal/mol`); 2-harmonic amide fit `c1 = +2.880 ≥ 0`, `c2 = +26.760 ≥ 0`, `max_err = 0.187 kcal/mol`; matched `6-31G(d,p)` H-bond exchange `dE_exch = +0.669 kcal/mol`, `rho_desolv = 1.747 > 1.0`; `GLY` achiral `8.56e-10 kcal/mol`, `L-ALA` chiral `E(αL) - E(αR) = +1.729 kcal/mol`. |
| **A4 — Amino Acids** | **FAIL** *(composite ρ & p)* | All 22/22 monomers converged (`gmax ≤ 4.9e-5 < 1e-4`, `SCF err < 1e-9`, finite grad; 11/22 water-probe complexes converged within 30 steps); ESP & Löwdin `q` error `< 1e-12`; all covalent bonds supercritical (`min c_AB = 0.845 > 2/3`); `comDipole3` `E(3)` error `< 1e-11`; 4 ions strictly stronger than 14 neutrals (`-19.47` vs `-11.28 kcal/mol`); direct single-water `dE_H2O` Spearman **`ρ = 0.9033 (p = 9.56e-6)`**, whereas unbalanced `gamma_chem * SASA_np + 1 * dE_H2O` gives **`ρ = 0.6176 < 0.80` AND `p = 0.0186 > 0.001`** (still beats `SASA_np`-only null `0.4330`). |
| **A5 — Transfer** | **FAIL** *(1VII below=3 only)* | Primary `replace_burial_living`: near-vs-far decoy recognition **`60/72 (83.3%)`** (`≥ 58/72` PASS), beating baseline (`58/72`) and `shuffled_h_null` (`54.0/72` PASS); extended radial pull `P_R(ext) = +5.028` (`ΔP_R = +6.841` vs baseline `-1.813` PASS), `P_R(ext) > P_R(cmp) = +2.519` (PASS); decoys below native: `1CRN = 0/48` (PASS), `1PGB = 0/48` (PASS), **`1VII = 3/48` (FAIL; 3 compact near-decoys with pre-surface gaps `+26.38, +13.83, +19.99` overturned by surface contributions `-40.09, -27.08, -22.21`, of which charged residues account for `+2.91, -4.33, -2.80`)**. |
| **A6 — Verification** | **PARTIAL** | Lean `27/27` (`-DwarningAsError=true`, `0 sorryAx`), off-panel `7/7` PASS, standalone `check_amino_chemistry.py` `CHECK PASS (< 8.53e-14)`, Blocks 1–3 bit-exact Run 1 vs Run 2 (`cmp -s` exit `0`); Run 2 Blocks 4–5 halted by user cancellation. |

---

### Block 1 — Living vs Frozen Atomic Cloud Invariants (`H, C, N, O, P, S`)

| Z | Sym | `\|Z_int - Z\|` | `⟨r²⟩ (bohr²)` | CS Ratio | `R_vdW (0.002, Å)` | `R (0.001, Å)` | `α_KW (a.u.)` | `C6_AA (a.u.)` | `b_ov,AA (bohr⁻¹)` | `f6(2R_vdW)` | `\|ΔR_vdW\| (liv−frz, Å)` |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | H | `2.22e-16` | 2.9999 | 0.4000 | **1.3414** | 1.5248 | 3.9996 | 6.00 | 1.6582 | 0.7338 | `3.00e-14` |
| 6 | C | `1.42e-14` | 13.7507 | 0.3159 | **1.7317** | 1.9095 | 14.0060 | 78.62 | 1.7516 | 0.9386 | `1.47e-12` |
| 7 | N | `3.20e-14` | 12.0708 | 0.3267 | **1.6203** | 1.7745 | 9.2511 | 47.19 | 2.0400 | 0.9653 | `8.26e-13` |
| 8 | O | `4.09e-14` | 11.2051 | 0.3185 | **1.5476** | 1.6927 | 6.9752 | 33.84 | 2.1254 | 0.9641 | `2.84e-12` |
| 15 | P | `1.40e-13` | 30.2097 | 0.2102 | **2.0320** | 2.2347 | 27.0408 | 235.82 | 1.5837 | 0.9581 | `3.38e-10` |
| 16 | S | `1.56e-13` | 29.1104 | 0.2254 | **1.9615** | 2.1487 | 23.5393 | 209.81 | 1.6885 | 0.9658 | `6.45e-10` |

Key cross-element real-space overlaps at contact: `O-O` $S_\rho = 6.72\times 10^{-4}\text{ Å}^{-3}$, `H-O` $b_{\text{ov}} = 1.8718\text{ bohr}^{-1}$ ($f_6 = 0.8831$), `C-O` $b_{\text{ov}} = 1.8878\text{ bohr}^{-1}$ ($f_6 = 0.9459$), `N-O` $b_{\text{ov}} = 2.0838\text{ bohr}^{-1}$ ($f_6 = 0.9649$).

---

### Block 2 — Water, Cooperativity & Living Water-Network `CliffordCLR` Parameterization
- **`H₂O` monomer (`6-31+G(d,p)`, converged in 6 steps):** `E = -76.031231 Ha`, `r_OH = 0.9431 Å`, `∠HOH = 107.12°`, ESP `q_O = -0.8420`, `q_H = +0.4213 / +0.4207`, `μ = 2.266 D`, covalent `O–H` supercritical (`c_AB = 0.9509`, `K* = 1.9821`).
- **Polished `(H₂O)₂` (`6-31+G(d,p)`, converged in 27 steps):** `R_OO = 2.9883 Å`, `dE_CP = -4.440 kcal/mol`, `dE_disp = -2.851 kcal/mol`, **`dE_tot = -7.291 kcal/mol`**; intermolecular H-bond `H···O` remains strictly subcritical (`BW = 0.1260`, `c_AB = 0.2878 < 2/3`, `K*_cov = 0.0`).
- **Level-matched cooperativity ladder (`6-31G` opt → `6-31+G(d,p)` CP + living dispersion):**
  - `(H₂O)₂`: `dE_CP = -4.130`, `dE_tot = -7.902 kcal/mol/HB` (`u2 = 7.902`).
  - `(H₂O)₃` (converged in 59 steps): `dE_CP = -12.738` (`-4.246/HB`), `dE_tot = -8.900 kcal/mol/HB`.
  - `(H₂O)₄` (converged in 29 steps): `dE_CP = -21.987` (`-5.497/HB`), `dE_tot = -11.140 kcal/mol/HB` (`u4/u2 = 1.410`).
- **Fixed-`R_OO = 2.9500 Å` angular bend scan (`0° → 90°`):**
  - `0°`: `-4.320` CP / `-7.523` tot (`∠OHO = 180.0°`)
  - `20°`: `-3.988` CP / `-6.768` tot (`∠OHO = 150.9°`)
  - `40°`: `-2.360` CP / `-4.471` tot (`∠OHO = 124.5°`)
  - `60°`: `-0.304` CP / `-1.906` tot (`∠OHO = 101.5°`)
  - `90°`: `+2.476` CP / `+1.237` tot (`∠OHO = 72.0°`)
- **Living water-network `CliffordCLR` calibration (`T = 310 K`, `r_bulk = 6`, `c_bulk = 5/6 → c_surf = 5/8`):**
  - `ΔF_surf = 1.7961 kcal/mol`, `a_w = R_OO² = 8.9298 Å²`, **`γ_chem = 0.20113 kcal/(mol·Å²)`**, `K_bulk = 1.4743`, `K_surf = 0.0`, `Λ_w = 44.132 kcal/mol`; continuous RK4 Lyapunov descent verified in both directions (`max_step_dF = -1.07e-6` desorption, `+1.47e-14` healing).

---

### Block 3 — Repeating Peptide Backbone & Chirality
- **`trans` vs `cis` NMA (`6-31G(d,p)`, both converged in 18 & 23 steps):** `E_cis - E_trans = +3.3891 kcal/mol`, `trans` `μ = 3.976 D`, `cis` `μ = 4.261 D`, `r_CN = 1.3497 Å`, `r_CO = 1.2014 Å`, `r_NH = 0.9907 Å`.
- **2-harmonic amide twist fit (`0°..90°`):** `c1 = +2.880 kcal/mol ≥ 0`, `c2 = +26.760 kcal/mol ≥ 0`, `max_abs_err = 0.187 kcal/mol`.
- **Matched `6-31G(d,p)` H-bond exchange cycle:**
  - `NMA–NMA` (`opt_conv=True, 35 st`): `dE_CP = -6.116`, `dE_tot = -11.905 kcal/mol`
  - `NMA(C=O)···H₂O` (`opt_conv=False, 45 st`): `dE_CP = -6.393`, `dE_tot = -11.770 kcal/mol`
  - `NMA(N-H)···H₂O` (`opt_conv=False, 45 st`): `dE_CP = -4.514`, `dE_tot = -9.027 kcal/mol`
  - `(H₂O)₂` (`6-31G` geom at `6-31G(d,p)`): `dE_CP = -4.452`, `dE_tot = -8.223 kcal/mol`
  - **Cycle result:** `ΔE_exch = +0.669 kcal/mol` (near-thermoneutral), **`ρ_desolv = 1.747 > 1.0`** (cross-molecule `6-31+G(d,p)` Formamide sensitivity: `ΔE_exch = +2.822 kcal/mol`, `ρ_desolv = 2.087`).
- **Dipeptide Ramachandran chirality (`6-31G(d,p)`):**
  - `Ac-Gly-NHMe`: `E(αL) - E(αR) = 8.56e-10 kcal/mol` (`C7_eq 0.00 < C5 0.54 < β 1.83 < αR = αL = 7.07`).
  - `L-Ac-Ala-NHMe`: **`E(αL) - E(αR) = +1.729 kcal/mol`** (`C7_eq 0.00 < C5 0.60 < β 1.52 < αR 7.29 < αL 9.02`).

---

### Block 4 — All 22 Amino-Acid Species, Torsions & Reference Pairs

| AA | Uniform `R–H` Analog | `q` | Opt st (`gmax`) | `μ_ESP (D)` | `min c_AB` | `SASA_tot (Å²)` | `SASA_np (Å²)` | Water Opt | `dE_CP (kcal)` | `dE_tot (kcal)` | `dG_chem (kcal)` | Wolfenden Exp | `h_norm` |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|
| ALA | methane | 0 | 3 (`1.8e-5`) | 0.00 | 0.961 | 168.81 | 168.81 | True | -0.21 | -1.05 | +32.90 | +1.94 | 0.589 |
| ARG | n-propylguanidinium⁺ | +1 | 37 (`4.5e-5`) | 5.51 | 0.873 | 340.82 | 183.80 | False | -15.95 | -22.87 | +14.10 | — *(ion)* | 0.252 |
| ASN | acetamide | 0 | 19 (`4.1e-5`) | 4.26 | 0.894 | 235.56 | 106.25 | False | -5.76 | -9.98 | +11.39 | -9.68 | 0.204 |
| ASP | acetate⁻ *(6-31+G(d,p))* | -1 | 16 (`3.7e-5`) | 4.13 | 0.868 | 220.19 | 113.02 | True | -14.24 | -19.64 | +3.09 | — *(ion)* | 0.055 |
| CSS | dimethyl disulfide | 0 | 29 (`2.6e-5`) | 2.42 | 0.940 | 286.54 | 286.54 | False | -1.27 | -3.02 | — | — | — |
| CYS | methanethiol | 0 | 14 (`2.6e-5`) | 1.84 | 0.945 | 213.34 | 213.34 | True | -1.34 | -4.01 | +38.90 | -1.24 | 0.696 |
| GLN | propionamide | 0 | 25 (`4.9e-5`) | 4.06 | 0.882 | 269.34 | 151.22 | False | -5.40 | -11.17 | +19.24 | -9.38 | 0.344 |
| GLU | propionate⁻ *(6-31+G(d,p))* | -1 | 20 (`3.5e-5`) | 5.78 | 0.855 | 253.78 | 157.67 | True | -13.80 | -19.47 | +12.25 | — *(ion)* | 0.219 |
| GLY | H₂ (cap ref) | 0 | 4 (`2.9e-6`) | 0.00 | 0.997 | 118.13 | 118.13 | True | -0.30 | -0.95 | +22.82 | — | 0.000 |
| HIP | 4-methylimidazolium⁺ | +1 | 54 (`4.4e-5`) | 2.81 | 0.867 | 283.26 | 203.15 | True | -15.62 | -21.87 | — | — *(ion)* | — |
| HIS | 4-methylimidazole | 0 | 43 (`3.8e-5`) | 3.45 | 0.877 | 277.29 | 206.92 | True | -5.33 | -9.63 | +31.99 | -10.27 | 0.572 |
| ILE | n-butane | 0 | 17 (`1.5e-5`) | 0.01 | 0.913 | 278.75 | 278.75 | False | -0.13 | -1.29 | +54.77 | +2.15 | 0.980 |
| LEU | isobutane | 0 | 16 (`3.0e-5`) | 0.07 | 0.907 | 272.01 | 272.01 | True | -0.12 | -1.21 | +53.51 | +2.28 | 0.957 |
| LYS | n-butylammonium⁺ | +1 | 26 (`4.8e-5`) | 8.96 | 0.887 | 308.95 | 220.60 | False | -17.39 | -23.81 | +20.56 | — *(ion)* | 0.368 |
| MET | ethyl methyl sulfide | 0 | 26 (`2.7e-5`) | 1.82 | 0.928 | 284.22 | 284.22 | False | -2.12 | -4.56 | +52.60 | -1.48 | 0.941 |
| PHE | toluene | 0 | 22 (`3.4e-5`) | 0.29 | 0.880 | 307.05 | 307.05 | False | -1.68 | -5.86 | +55.89 | -0.76 | 1.000 |
| PRO | N-methylpyrrolidine | 0 | 119 (`4.4e-5`) | 0.64 | 0.891 | 304.10 | 299.53 | False | -4.87 | -13.43 | +46.82 | — | 0.838 |
| SER | methanol | 0 | 12 (`1.6e-5`) | 1.81 | 0.932 | 189.17 | 115.51 | True | -4.29 | -8.47 | +14.77 | -5.06 | 0.264 |
| THR | ethanol | 0 | 17 (`2.0e-5`) | 1.68 | 0.916 | 227.96 | 163.52 | True | -4.18 | -8.41 | +24.47 | -4.88 | 0.438 |
| TRP | 3-methylindole | 0 | 63 (`4.7e-5`) | 1.86 | 0.845 | 354.87 | 315.72 | False | -4.66 | -9.03 | +54.47 | -5.88 | 0.975 |
| TYR | p-cresol | 0 | 93 (`4.6e-5`) | 1.44 | 0.878 | 321.33 | 259.14 | False | -5.75 | -11.28 | +40.84 | -6.11 | 0.731 |
| VAL | propane | 0 | 16 (`4.4e-5`) | 0.02 | 0.925 | 244.97 | 244.97 | True | -0.13 | -1.08 | +48.19 | +1.99 | 0.862 |

- **14-neutral Wolfenden 1981 Table I Spearman benchmark:**
  - Direct quantum water binding `dE_tot(Xaa···H₂O)`: **`ρ = 0.9033`, `p = 9.56e-6`**.
  - Unbalanced composite `γ_chem·SASA_np + dE_tot`: **`ρ = 0.6176`, `p = 0.0186`** (strictly beats `SASA_np`-only null `ρ = 0.4330, p = 0.1220`; misses `0.80` gate due to whole-cavity vs single-water imbalance).
  - 4-ion vs 14-neutral separation: `max(ion dE) = -19.47 < min(neutral dE) = -11.28 kcal/mol` (**PASS**).
- **Diffuse `6-31+G(d,p)` sensitivity checks (`SER, PHE, VAL, CYS`):** shifts in `dE_tot` are small (`SER: -8.47 → -7.86`, `PHE: -5.86 → -5.73`, `VAL: -1.08 → -1.08`, `CYS: -4.01 → -3.86 kcal/mol`).
- **5 representative `χ`-torsion barriers (`6-31G(d,p)`):** `C–C (VAL) = 3.503`, `C–O (SER) = 2.179`, `C–S (CYS) = 1.463`, `C–CONH₂ (ASN) = 0.805`, `C–Ph (PHE) = 0.086 kcal/mol`.
- **4 biological reference pairs:**
  - `CH₄···CH₄`: `dE_CP = +0.597`, `disp = -1.781`, `tot = -1.184 kcal/mol` (`contact = 3.900 Å`).
  - `Benzene···Benzene` (T-dimer): `dE_CP = +0.890`, `disp = -7.659`, `tot = -6.769 kcal/mol` (`contact = 2.880 Å`).
  - `SaltBridge` (`AcO⁻···MeNH₃⁺`, `opt_conv=False, 30 st`): `dE_CP = -140.917`, `disp = -16.081`, `tot = -156.998 kcal/mol` (`contact = 1.407 Å`; unconverged at 30 steps, tentatively suggesting gas-phase partial proton transfer toward the neutral pair).
  - `Disulfide_redox` (`2 CH₃SH → CH₃SSCH₃ + H₂`): `ΔE_rxn = +22.285 kcal/mol`, `r_SS = 2.2114 Å`, supercritical living `S–S` bond (`c_SS = 0.9627`, `K* = 2.0285`).

---

### Block 5 — Read-Only Zero-Fitting Transfer Onto Sealed Phase 5 Benchmark (`1VII`, `1CRN`, `1PGB`)

| Arm | Static Wins (`cmp + ext`) | Accuracy | Mean Gap | Decoys < Native (`1CRN / 1PGB / 1VII`) | Breathing `P_R` (`nat / cmp / ext`) |
|---|---:|---:|---:|---:|---:|
| Phase 5 Baseline | `58/72` (`30 + 28`) | 80.6% | `+7.804` | `0 / 0 / 0` | `-0.227 / -3.050 / -1.813` |
| **Primary: `replace_burial_living`** | **`60/72`** (`33 + 27`) | **83.3%** | **`+20.428`** | **`0 / 0 / 3`** | **`+5.323 / +2.519 / +5.028`** |
| Sensitivity: `replace_burial_frozen` | `60/72` (`33 + 27`) | 83.3% | `+20.428` | `0 / 0 / 3` | `+5.323 / +2.519 / +5.028` |
| Diagnostic: `additive_living` | `61/72` (`33 + 28`) | 84.7% | `+21.896` | `0 / 0 / 4` | `+5.686 / +2.853 / +5.426` |
| Causal Null: `shuffled_h_null` (5 perms) | `54.0/72` | 75.0% | — | — | `ext P_R = +4.82` |

*Per-seed `shuffled_h_null` wins (ext `P_R`):* seed `3101`: `60` (`+4.42`), `3102`: `51` (`+4.59`), `3103`: `52` (`+4.97`), `3104`: `56` (`+5.27`), `3105`: `51` (`+4.88`).

### Sealed Artifact SHA-256 Receipts (`docs/audits/amino-chemistry/`)
- `source.json`: `f195e7b3cbb6be573a77e5dca25acf17baebddcbc214a540726882dbfafdaef9`
- `block1_atoms.json`: `7e77e6165660ba1600f8510f43f29b8e934f3f8d2b06680e23d10e4941daa9e6`
- `block2_water.json`: `ca36e5cab71157f61d5d9cf2a99e5a86fc4ccd47bb6d0de3c889c8476241c74f`
- `block3_peptide.json`: `c24ff9d58d83c14390170ceacc4e50d9d49572afa56dd8f4c1918f3b057ca70e`
- `block4_amino_acids.json`: `c7624da22fd827a7a47f52dafa3145eea4027ea8995fc66332fe17e82a22c223`
- `block5_transfer.json`: `1105e837eb238bd75364e3aa7c0bc49bda45c6e6bbf5069a0f642c189d6f56b2`
- `summary.json`: `cb34e42beedea30b8db8cda1387d7a5ae63d79619f9ac4a674404390decda21a`
