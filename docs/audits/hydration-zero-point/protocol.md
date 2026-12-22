---
doc_id: foundation-hydration-zero-point-protocol-001
version: 1.0.0
last_updated: 2026-12-22
status: preregistered
author: Antigravity
contributors: []
parent_docs:
  - doc_id: foundation-whole-shell-hydration-results-001
    relationship: follows
  - doc_id: foundation-amino-chemistry-results-001
    relationship: extends
child_docs: []
related_docs:
  - doc_id: foundation-whole-shell-hydration-protocol-001
    relationship: extends
domain: intelligence
sub_domain: coherence_lattice
keywords: [RSPT, morphometric-thermodynamics, Minkowski-functionals, Tang-Toennies, Pauli-repulsion, Grycuk-R6, Generalized-Born, CliffordCLR, stageA3]
last_sync: 2026-12-22
sync_notes: Initial preregistered Stage A.3 protocol resolving Stage A.2's +10.98 kcal/mol hydration zero-point offset via exact morphometric RSPT cavity curvature, force-balanced Tang-Toennies Pauli repulsion, and Grycuk R6 Poisson Born radii.
---

# Rung 31 Stage A.3 — First-Principles Hydration Zero-Point Protocol (v1.0)

## 1. Objective & Physical Diagnosis From Stage A.2

Sealed Stage A.2 (`docs/audits/whole-shell-hydration/`, commit `ce3ac73485eeace7a3ae6ccab336465b9c249368`)
passed Gates B1, B2, B4, and B5 and jumped the zero-parameter 14-neutral Wolfenden rank correlation
from `0.6176` to **`0.9473` (`p = 2.77 × 10⁻⁷`)**, while exposing three coupled physical omissions
that produced a systematic **`+7.45` to `+13.78 kcal/mol` (mean `+10.98 kcal/mol`)** upward shift
in raw hydration free energies (causing `ARG⁺ = -39.05` to miss Gate B3's `-40.0 kcal/mol` cutoff
by `0.95 kcal/mol` and leaving neutral polar side chains positive instead of negative):

1. **Flat macroscopic surface tension on curved molecular cavities:** Stage A.2 charged the
   planar wall tension $\gamma_{\text{CP}}$ per unit solvent-accessible surface area $A_{\text{SAS}}$
   (at inflated radius $R_{\text{vdW}} + R_w$). Using the **Ashbaugh–Pratt Revised Scaled Particle
   Theory (RSPT) & Morphometric Thermodynamics** parameter-free microscopic-to-macroscopic
   interpolation (Reiss–Frisch–Lebowitz 1959; König–Roth–Mecke *PRL* 2004; Ashbaugh–Pratt *RMP*
   2006), matching the small-cavity insertion work $-k_B T \ln(1 - y)$ and contact slope at
   $R_{\text{SAS}} = R_w$ together with macroscopic living-water tension $\gamma_{\text{CP}}$ as
   $R \to \infty$ gives the parameter-free morphometric cavity interpolation on the solute van der
   Waals body $K_{\text{vdW}}$:
   $$W_{\text{cav}}^{\text{RSPT}}(M) = -k_B T \ln(1 - y)\,\chi(M)
     + \frac{3 y k_B T}{4\pi (1 - y) R_w}\, H_{\text{vdW}}(M)
     + \gamma_{\text{CP}}\, A_{\text{vdW}}(M),$$
   where $y = \frac{4\pi}{3}\rho_{\text{tet}} R_w^3 \approx 0.3779$ is the water hard-sphere
   packing fraction from sealed Stage A/A.2 (`R_w = R_vdW(O)`, `ρ_tet`; note $2 R_w = 3.095\;\text{Å}$
   slightly exceeds $R_{\text{OO}} = 2.988\;\text{Å}$, making the small-cavity splice an
   interpolation), and $(A_{\text{vdW}}, H_{\text{vdW}}, \chi)$ are the analytical Minkowski
   functionals (surface area, integrated mean curvature including concave seam creases, and
   true 3D ball-union Euler characteristic via Edelsbrunner's Weighted Alpha Complex) of
   $K_{\text{vdW}} = \bigcup_i B(\mathbf{r}_i, R_{\text{vdW},i})$.
2. **Omitted solute–water Pauli exchange repulsion in the Tang–Toennies shell:** Stage A.2
   integrated only the attractive Tang–Toennies dispersion $-C_6 f_6(b r)/r^6$ outside $R_{\text{SAS}}$.
   Enforcing pair equilibrium force balance $U'_{iw}(R_{c,iw}) = 0$ at Stage A's already-sealed
   contact radius $R_{c,iw} = R_{\text{vdW},i} + R_{\text{vdW},w}$ uniquely fixes the Born–Mayer
   Pauli repulsion prefactor $A_{iw} > 0$ with zero continuous free parameters, with closed-form
   radial antiderivative $e_2(b, r) = b^{-3} e^{-b r}((b r)^2 + 2 b r + 2)$ (united-site water
   approximation: both O and 2H continuum shells start at the water-oxygen SAS boundary $R_{\text{SAS},i}$).
3. **Coulomb-Field-Approximation ($1/r^4$) overestimation of off-center Born radii:** Using
   **Grycuk's (2003, *J. Chem. Phys.* 119:4817) R6-GB approximation** — exact for an off-center
   charge inside a spherical conductor and a parameter-free approximation for irregular molecular
   boundaries at finite $\varepsilon_w$ — replaces $1/r^4$ with the $r^{-6}$ (**R6**) ray integral
   $B_i^{\text{R6}} = \big(\frac{3}{4\pi}\int_{\text{ext}} r^{-6} d^3 r\big)^{-1/3} \le B_i^{\text{CFA}}$
   (analytically integrated along radial intervals with finite angular quadrature).

**Stage A.3 hypothesis:** Combining exact Morphometric RSPT cavity curvature, force-balanced
Tang–Toennies whole-shell Pauli repulsion + dispersion, and Grycuk R6 Poisson Generalized Born
electrostatics — derived with **zero continuous fitted parameters, zero lookup tables in the new
hydration bridge, zero neural networks, and zero protein tuning** strictly from our sealed Stage A
library — removes the systematic upward hydration offset (driving neutral alkanes positive, polar
H-bonders negative, and all four physiological ions well below `-40 kcal/mol`) and tests whether
restoring sharp hydrophobic-vs-polar zero-point contrast improves recognition on the locked repeat
protein panel (`1VII`, `1CRN`, `1PGB`) relative to BOTH Stage A and Stage A.2 scales at equal tension.

> **Explicit Scope & Pre-Registered Null Disclosures:**
> 1. **Zero-table scope:** Zero lookup tables and zero continuous empirical fitting apply strictly
>    to the newly derived Stage A.3 hydration bridge ($W_{\text{cav}}^{\text{RSPT}}$,
>    $\Delta G_{\text{vdW}}^{\text{TT-shell}}$, $\Delta G_{\text{elec}}^{\text{R6-GB}}$,
>    $\gamma_{\text{eff}}^{\text{A3}}$, $h_{\text{A3}}$). The locked Phase 5 protein background
>    (`bend_model.py`, `hydration_model.cpp`) retains its pre-existing frozen terms untouched.
> 2. **Living-vs-frozen disclosures:**
>    - In Block 1, we explicitly compare a **living** `CliffordCLR` curved-interface water network
>      ($K$ relaxing dynamically to $K_{\text{eq}}(c(R_{\text{SAS}}))$) against a **frozen-bulk**
>      `CliffordCLR` control ($K \equiv K_{\text{bulk}}$), demonstrating strict variational energy
>      lowering and the Lum–Chandler–Weeks critical crossover at $R_{\text{crit}} = \frac{5}{2} R_{\text{OO}}$.
>    - However, Block 2's molecular hydration free energy uses the analytical Ashbaugh–Pratt
>      Morphometric RSPT cavity law (anchored to Block 1's $\gamma_{\text{CP}}$ and $y$), and
>      sealed Stage A's `living` vs `frozen` atomic clouds differ by only `~1e-9`. Therefore
>      `replace_burial_frozen` in Block 3 remains a pre-registered expected null control, and **no
>      living-vs-frozen protein-transfer advantage claim** will be drawn from Stage A.3.
> 3. **Repeat-panel scope (BOTH Block 2 & Block 3), thermodynamic cycle & temperature:**
>    - **Block 2 (Gate C3)** is a **post-diagnosis repeat-panel evaluation** on the same 14 Wolfenden
>      Table I compounds already inspected in Stages A and A.2 (not an out-of-sample test); note also
>      that Stage A.3 computes bulk water at physiological `T = 310 K` while the Wolfenden reference
>      table is tabulated at `298 K` (disclosed transparently when interpreting absolute errors, along
>      with any rank change relative to Stage A.2's `0.9473`).
>    - **Block 3 (Gate C4)** is a **locked repeat transfer panel** (`1VII`, `1CRN`, `1PGB`). Note that
>      `58/72` with `0/0/0` below native equals the untouched baseline score (non-inferiority plus
>      beating the 200-seed shuffled mean; the one-sided empirical permutation `p`-value is reported
>      transparently alongside the integer mean test, with `p ≤ 0.05` required for any statistical
>      significance claim). Furthermore, `h_A3` is built from vapor→water hydration energy (assigning
>      zero weight to negative-hydration aromatic/polar side chains) whereas protein core burial is
>      driven by oil→water transfer, and `γ_eff^A3` retains the flat-SAS cavity term plus TT repulsion
>      (so RSPT and R6 enter Block 3 solely via `h_A3`). To isolate whether `h_A3` outperforms prior
>      scales at equal tension, Block 3 includes BOTH `stageA_h_at_gamma_eff_A3` and
>      `stageA2_h_at_gamma_eff_A3`: a descriptive Stage A.3 scale-specific advantage requires
>      `wins(primary) > max(wins(stageA_at_gA3), wins(stageA2_at_gA3))` with `0/48` decoys below
>      native (ties mean no scale-specific claim).

## 2. Immutable Pinned Upstream Inputs (Read-Only)

Every run verifies exact SHA-256 digests on disk before computing anything:
- Stage A sealed chemistry library (`docs/audits/amino-chemistry/`):
  - `block1_atoms.json` (`7e77e6165660ba1600f8510f43f29b8e934f3f8d2b06680e23d10e4941daa9e6`)
  - `block2_water.json` (`ca36e5cab71157f61d5d9cf2a99e5a86fc4ccd47bb6d0de3c889c8476241c74f`)
  - `block4_amino_acids.json` (`c7624da22fd827a7a47f52dafa3145eea4027ea8995fc66332fe17e82a22c223`)
  - `source.json` (`f195e7b3cbb6be573a77e5dca25acf17baebddcbc214a540726882dbfafdaef9`)
- Stage A.2 sealed whole-shell library (`docs/audits/whole-shell-hydration/`):
  - `block2_whole_shell_aa.json` (`b3748321f2c09e9ef43fde4f85f1630256cb8c511e41df2d887391014da91103`)
- Sealed Phase 5 benchmark (strictly read-only, accessed ONLY in Block 3):
  - `docs/audits/hydration-shell/{inputs,labels,graded,native_trajectories}.json.gz` (all 4 SHA-256 pinned).

## 3. Three Computational Blocks

### Block 1 — Bulk Water, Exact Packing Fraction, Living-vs-Frozen Curved `CliffordCLR`, and Pair Force Balance
1. **Bulk water & dielectric (identical to Stage A.2 Block 1):** Recomputes $\gamma_{\text{CP}}$,
   $\rho_{\text{tet}} < \rho_{\text{sc}}$, Clausius–Mossotti $\varepsilon_\infty$, complete
   Kirkwood–Fröhlich $\varepsilon_w$ (for `living` and `frozen`), and living water `CliffordCLR`
   RK4 trajectories (`bulk -> wall` desorption, `wall -> bulk` healing from `k_des_end`, and
   exact-zero stationary control).
2. **Exact Ashbaugh–Pratt RSPT morphometric coefficients (zero continuous fitted parameters):**
   With $R_w = R_{\text{vdW}}(\text{O})$ and $y = \frac{4\pi}{3}\rho_{\text{tet}} R_w^3 \in (0, 1)$,
   $$c_0 = -k_B T \ln(1 - y) > 0, \qquad
     c_1 = \frac{3 y k_B T}{4\pi (1 - y) R_w} > 0, \qquad
     c_2 = \gamma_{\text{CP}} > 0.$$
3. **Living vs. frozen-bulk `CliffordCLR` curved-cavity test:** Across idealized spherical radii
   $R_{\text{SAS}} \in \{3.5, 4.5, 6.0, 7.47, 10.0\}\;\text{Å}$ with geometric solid-angle
   blockage $f_{\text{block}}(R) = \frac{1}{2}(1 - R_{\text{OO}}/(2 R))$ and selected coordination
   law $c(R) = c_{\text{bulk}}(1 - \frac{1}{2}f_{\text{block}}(R))$ (predicting the `CliffordCLR`
   crossover at $R_{\text{crit}} = \frac{5}{2} R_{\text{OO}} = 7.4707\;\text{Å}$), verifies numerically
   that living equilibrium relaxation lowers free energy strictly below frozen-bulk coupling
   ($\Delta F_{\text{living}}(R) < \Delta F_{\text{frozen-bulk}}(R)$) at all five radii.
4. **Exact Tang–Toennies pair force balance:** For every sealed `element–O` and `element–H` pair
   in `block1_atoms.json` (`H, C, N, O, P, S × {O, H}`), solves $U'_{iw}(R_{c,iw}) = 0$ analytically:
   $$A_{iw} = \frac{C_{6,iw} e^{b_{iw} R_c}}{b_{iw} R_c^7}\left(6 f_6(b_{iw} R_c) - \frac{(b_{iw} R_c)^7 e^{-b_{iw} R_c}}{720}\right) > 0,$$
   verifying $|U'_{iw}(R_c)| < 10^{-12}$, $x_c = b_{iw} R_c > 8.0$, and $U_{iw}(R_c) < 0$.

### Block 2 — Exact Morphometric RSPT + Force-Balanced TT-vdW + Grycuk R6-GB Across All 22 Species
For every sealed Stage A species $M$ (`block4_amino_acids.json`):
1. **Analytical Minkowski functionals $(A_{\text{vdW}}, H_{\text{vdW}}, \chi)$ of $K_{\text{vdW}} = \bigcup_i B(\mathbf{r}_i, R_{\text{vdW},i})$:**
   Using stereographic Green's theorem and the conformal arc-length formula
   $L_{ij}(t_1, t_2) = R_i \sin\alpha_j \cdot \big(F(t_2 - \phi_0) - F(t_1 - \phi_0)\big)$
   (discriminant step $A^2 - B^2 = 4/D^2$ proved in `Tools/HydrationZeroPoint.lean`; full integral
   and branch unwrapping verified numerically against an independent 3D intersection-circle test),
   computes $A_{\text{vdW}} = \sum_i R_i^2 \Omega_i$, integrated mean curvature
   $H_{\text{vdW}} = \sum_i R_i \Omega_i - \frac{1}{2}\sum_{\text{seams}} \beta_{ij} L_{ij}$,
   and exact 3D ball-union Euler characteristic $\chi(M)$ via Edelsbrunner's Weighted Alpha Complex,
   giving $W_{\text{cav}}^{\text{RSPT}}(M) = c_0 \chi(M) + c_1 H_{\text{vdW}}(M) + \gamma_{\text{CP}} A_{\text{vdW}}(M)$.
2. **Exact full-$E(3)$-invariant ray-interval Tang–Toennies Pauli repulsion + dispersion (`N_rays = 2048` + `4096` convergence audit):**
   On $K_{\text{SAS}}$ ($R_{\text{SAS},k} = R_{\text{vdW},k} + R_w$) using mirror-symmetric Fibonacci
   rays (axisymmetric Gauss–Legendre for collinear `GLY = H₂`):
   $$\Delta G_{\text{vdW}}^{\text{TT-shell}}(M) = \rho_{\text{tet}}\sum_{i \in M}\frac{4\pi}{N_{\text{rays}}}
     \sum_{\hat{\mathbf{d}}}\sum_{[a,b]\subset [R_{\text{SAS},i},\infty)} \sum_{w \in \{\text{O}, 2\text{H}\}}
     \Big[A_{iw}\big(e_2(b_{iw}, a) - e_2(b_{iw}, b)\big) - C_{6,iw}\big(w_6(b_{iw}, a) - w_6(b_{iw}, b)\big)\Big].$$
3. **Exact Grycuk R6 Poisson Generalized Born electrostatics (`ΔG_elec^R6-GB`):**
   On $K_{\text{vdW}}$ ($R_{\text{vdW},k}$), computes exact $R6$ Born radii
   $(B_i^{\text{R6}})^{-3} = N_{\text{rays}}^{-1} \sum_{\hat{\mathbf{d}}} \sum_{[a,b] \subset [R_{\text{vdW},i},\infty)} (a^{-3} - b^{-3})$
   (alongside CFA $B_i^{\text{CFA}}$ to certify $R_{\text{vdW},i} \le B_i^{\text{R6}} \le B_i^{\text{CFA}}$),
   feeding Still's GB equation with Stage A ESP charges $q_i$ and $\varepsilon_w$.
4. **Composite Stage A.3 hydration free energy, 3-way ablation decomposition, and transfer constants:**
   $$\Delta G_{\text{hyd}}^{\text{A3}}(M) = W_{\text{cav}}^{\text{RSPT}}(M) + \Delta G_{\text{vdW}}^{\text{TT-shell}}(M) + \Delta G_{\text{elec}}^{\text{R6-GB}}(M).$$
   Records the explicit 3-step causal ablation (`Stage A.2` → `+RSPT cavity` → `+TT repulsion` → `+R6-GB = Stage A.3`),
   macroscopic alkane oil–water tension
   $$\gamma_{\text{eff}}^{\text{A3}} = \frac{1}{4}\sum_{a \in \{\text{ALA,VAL,LEU,ILE}\}}
     \frac{\gamma_{\text{CP}} A_{\text{SAS}}(a) + \Delta G_{\text{vdW}}^{\text{TT-shell}}(a)}{A_{\text{SAS}}(a)},$$
   and normalized hydrophobic weights $h_{\text{A3}}(\text{Xaa}) = 0$ for `GLY`, else
   $\max(0, \Delta G_{\text{hyd}}^{\text{A3}}(\text{Xaa})) / \max_{u \in \text{N14}} \Delta G_{\text{hyd}}^{\text{A3}}(u)$
   (extensive whole-molecule normalization inherited from Stages A & A.2; disclosed transparently;
   Spearman $p$-values use SciPy two-sided $t$-approximation on $n = 14$ untied ranks).

### Block 3 — Read-Only Zero-Fitting Repeat Transfer Onto Locked Phase 5 Panel (`1VII`, `1CRN`, `1PGB`)
Exact locked `hydration_model.cpp` breathing engine, pinned `native_trajectories.json.gz` native
backbones, exact `Tools/tip_coarse.py:45–55` virtual `CB`, exact analytical side-chain `SASA_shell`
(retaining 20-element per-AA area vectors for all conformations), evaluated across 7 named arms +
200-seed shuffled null (`seeds 3201..3400`):
- `baseline`
- `replace_burial_living` (**Primary:** `h_A3`, `γ_eff^A3`)
- `replace_burial_frozen` (expected-null control)
- `stageA2_h_at_gamma_eff_A3` (**Isolation control #1:** Stage A.2 `h_shell` at `γ_eff^A3`)
- `stageA_h_at_gamma_eff_A3` (**Isolation control #2:** Stage A `h_chem` at `γ_eff^A3`)
- `replace_burial_gamma_cp_ablation` (`h_A3` at bare `γ_CP`)
- `stageA_unbalanced_reference` (exact Stage A regression anchor: `60/72`, `3` below on `1VII`, `P_R(ext) = +5.028`)
- `shuffled_h_null` (`200` permutations of `h_A3`, exact integer superiority + one-sided empirical permutation $p$).

## 4. Pre-Registered Acceptance Gates (Strict Code = Protocol Parity)

| Gate | Pass Condition |
|---|---|
| **C1** | All Stage A.2 B1 water/dielectric/CLR checks pass (`0.085 ≤ γ_CP ≤ 0.116`, `1.0 < ε_∞ < 3.0`, `50 ≤ ε_w ≤ 100`, `0 < ρ_tet < ρ_sc`, RK4 `max_step_dF ≤ 1e-12` + convergence + exact-zero control); `0.30 ≤ y_w ≤ 0.45` with `c_0, c_1, c_2 > 0`; living curved `CliffordCLR` strictly below frozen-bulk at all 5 test radii; all 12 `element–{O,H}` pairs satisfy `|U'(R_c)| < 1e-12`, `A_iw > 0`, `x_c > 8.0`, and `U(R_c) < 0`. |
| **C2** | Across all 22 species: exact Weighted Alpha-Complex `χ == 1`, `A_vdW > 0`, `H_vdW > 0`, `W_cav^RSPT > 0`, `ΔG_vdW^TT-shell < 0`; full `E(3)` (`SO(3)` rot + `O(3)` refl) relative error `\|Δ\| / max(1, \|val\|) < 1e-10` on `A_vdW`, `H_vdW`, `W_cav^RSPT` AND `< 1e-11` on `ΔG_vdW^TT-shell` and `ΔG_elec^R6-GB`; every atom satisfies `R_vdW,i - 1e-12 ≤ B_i^R6 ≤ B_i^CFA + 1e-12`; quadrature `max \|ΔG^A3(2048) - ΔG^A3(4096)\| < 0.05 kcal/mol`; `0 < γ_eff^A3 < γ_CP`. |
| **C3** | On the 14 neutral Wolfenden 1981 Table I compounds: `ρ_s ≥ 0.85` AND `p < 1e-3`, beating `\|ρ(SASA_tot)\|` and Stage A's `0.6176`; **zero-point accuracy:** `MAE < 3.5 kcal/mol` AND `\|mean(Pred - Exp)\| < 2.5 kcal/mol`; **exact sign separation:** all 4 alkanes (`ALA, VAL, LEU, ILE`) strictly `> 0`, all 7 strongly polar H-bonders (`SER, THR, TYR, TRP, ASN, GLN, HIS`) strictly `< 0` (`h_A3 == 0.0`); AND all 4 physiological ions (`ASP⁻, GLU⁻, LYS⁺, ARG⁺`) strictly `< -40.0 kcal/mol` (below all 14 neutrals, giving `h_A3(ion) == 0.0`). |
| **C4** | On primary `replace_burial_living`: near-vs-far recognition `≥ 58/72 (80.6%)` AND exact integer superiority `200 * wins_primary > sum(wins_shuffled)`; **`0/48` decoys below native on all 3 targets (`1CRN, 1PGB, 1VII`)**; extended-chain `ΔP_R(ext) > +0.5` vs baseline with `P_R(ext) > P_R(cmp)`. *(Scale-specific superiority claim additionally requires `wins(primary) > max(wins(stageA_h_at_gamma_eff_A3), wins(stageA2_h_at_gamma_eff_A3))` with `0/0/0` below native; ties mean no scale-specific claim.)* |
| **C5** | `Tools/HydrationZeroPoint.lean` compiles with `-DwarningAsError=true` (22 theorems proved with `[propext, Classical.choice, Quot.sound]` only, `0 sorryAx` — certifying `e2Tail` derivative/antitonicity, pair force balance `U'(R_c)=0` & contact negativity, RSPT `C^1` splice & positivity, unconditional multi-interval ray-ensemble `R <= B_R6 <= B_CFA` via cubic superadditivity + Jensen, conformal discriminant `A^2 - B^2 = 4/D^2`, variational scaling, and LP095 conjunction); off-panel `test_hydration_zero_point.py` `6/6` PASS (including independent 3D seam-circle, tunnel `χ=0`, void `χ=2`, and reflection-conditioning regression tests); standalone `check_hydration_zero_point.py` independently verifies all 9 upstream pins, manifested code files on disk, Stage A & Stage A.2 regression anchors, Blocks 1–3, and Gates C1–C4 at `< 1e-11`; sequential Run 1 vs Run 2 bit-exact (`diff -qr` exit `0`). |
