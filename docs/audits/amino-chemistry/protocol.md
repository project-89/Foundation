---
doc_id: foundation-amino-chemistry-protocol-001
version: 1.2.0
last_updated: 2026-12-20
status: preregistered
author: Antigravity
contributors: []
parent_docs:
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
keywords: [CliffordMotherPrimitive, CliffordCLR, LP095, LP096, water, peptide, amino-acids, dispersion, hydration, bottom-up]
last_sync: 2026-12-20
sync_notes: R2-revised preregistered Stage A protocol incorporating exact analytical E(3)-invariant SASA, exact Tools/tip_coarse.py CB geometry, and Fable R2 wording clarifications before clean lock.
---

# Rung 31 Stage A — Bottom-Up Coherence Chemistry Bridge Protocol (v1.2)

## 1. Objective & Honest Physical Scope

This preregistered study closes the atom-to-residue derivation gap documented in
`docs/audits/folding-derivation/README.md` and `docs/audits/atomic-residue-transfer/README.md`.
We construct a deterministic, zero-NN, zero-native-coordinate **Coherence Chemistry Library**
for liquid water, the repeating peptide backbone, and all 20 canonical amino acids directly
from our locked `LP094 → LP095 → LP096` atomic electron clouds and untouched `LP096` C99
electronic-structure + `CliffordCLR` engine, and test its zero-fitting transfer onto the
sealed Rung 31 Phase 5 protein benchmark (`docs/audits/hydration-shell/`).

**Honest Physical & Methodological Scope:**
- **Microscopic foundation:** Atomic electron densities $\rho_{3D}(r)$ (`H, C, N, O, P, S`),
  covalent geometries, Boys–Bernardi counterpoise (CP) interaction energies, quantum ESP &
  Löwdin partial charges, `E(3)`-invariant COM dipoles, and covalent `CliffordCLR` bond
  alignments come directly from the untouched `LP096` C99 engine and pinned `LP095/LP096`
  10-element radial form-factor export.
- **Zero-parameter atomic-cloud dispersion:** Bare RHF omits correlated London dispersion.
  We derive atomic dipole polarizabilities $\alpha_Z = \frac{4}{9Z}\langle r^2\rangle_Z^2$
  (Kirkwood), pairwise $C_{6,AB}$ (Slater–Kirkwood), exact real-space electron-cloud overlap
  $S_{\rho,AB}(R) = \int \rho_A(\mathbf{r})\rho_B(\mathbf{r}-\mathbf{R})\,d^3r$, and the
  Born–Mayer Tang–Toennies damping exponent $b_{AB} = -\frac{d\ln S_{\rho,AB}}{dR}\big|_{R_{\text{contact}}}$
  **purely from the `LP095/LP096` radial densities** (zero fitted parameters). Because free-atom
  Kirkwood polarizabilities exceed bonded molecular polarizabilities by ~20–25%, we report both
  bare CP RHF and CP + free-atom dispersion transparently throughout.
- **Honest status of living dynamics in Stage A:**
  - In `LP095`, nuclear-scale vacuum dielectric softening on isolated light atoms ($Z \le 16$)
    is $O(10^{-14}\text{–}10^{-9})$. Comparing `living` vs `frozen` `LP096` form factors is
    therefore a **frozen-atom vacuum-dielectric sensitivity control**, not a macroscopic
    biological separation.
  - On microscopic non-covalent hydrogen bonds (`H···O` in `(H₂O)₂`), we measure `LP096`'s
    covalent `CliffordCLR` readout ($c_{\text{AB}}, K^*_{\text{cov}}$) directly to test
    whether intermolecular hydrogen bonds remain subcritical ($c_{\text{AB}} < 2/3, K^*_{\text{cov}} = 0$)
    rather than collapsing into covalent bonds (consistent with our exploratory scratch check
    yielding $c_{\text{AB}} \approx 0.29$).
  - In Block 2, the cavity surface tension $\gamma_{\text{chem}} = \Delta F_{\text{surf}} / R_{\text{OO}}^2$
    comes directly from level-matched `LP096` water cooperativity $\tfrac{1}{2}(u_4 - u_2) + k_B T\ln(4/3)$
    and then **parameterizes** the living mesoscopic water-network `CliffordCLR` scale $\Lambda_w$
    (whose ODE Lyapunov descent $\dot{K}_w = \eta_w[c_w R(K_w) - 2K_w/6]$ is verified numerically
    for Stage B dynamics). Stage A itself is therefore a **static-equilibrium chemistry derivation
    with living `CliffordCLR` readouts and ODE calibration**, serving as the bottom-up foundation
    for Stage B's living-water co-translational dynamics ($dK_w/dt \neq 0$).
- No neural networks, no MSAs, no native protein coordinates, and no protein-fitted parameters
  enter Blocks 1–4.

## 2. Locked Upstream Inputs & Provenance Pins

Every run verifies SHA-256 digests of ALL immutable upstream files and the `LP096` C99 kernel
source before execution:
1. `experiments/lattice_physics/exp_lp096_living_covalent_bonding_and_cgc.py` (file SHA-256 + `c99_source_sha256()` pinned).
2. `experiments/lattice_physics/results/exp_lp096_r3d_10elem_form_factors.json` (`070adb72b410e7263fd62a9b30aa28003ca1f4481d3859a3066191fffc24c8eb`).
3. `experiments/lattice_physics/data/bse_pople_bio_v1.json` (`2ca943393cefaba1fc21f3f7fc86932803439448539f6ae7876340a6c41408f4`; immutable extension of untouched `bse_pople_basis_v1.json` adding official Basis Set Exchange `Z=15` P and `Z=16` S).
4. Read-only Block 5 transfer inputs (never accessed in Blocks 1–4):
   `docs/audits/hydration-shell/{inputs,labels,graded,native_trajectories}.json.gz` (all four SHA-256 pinned).

## 3. Five Computational Blocks

### Block 1 — Living vs Frozen Atomic Cloud Invariants (`H, C, N, O, P, S`)
For each $Z \in \{1, 6, 7, 8, 15, 16\}$ and both `arm ∈ {"living", "frozen"}`:
- Exact 360-node Gauss–Legendre moments $Z_{\text{int}}$, $\langle r^2\rangle_Z$, $\langle r^4\rangle_Z$,
  Cauchy–Schwarz ratio $\langle r^2\rangle_Z^2 / (Z_{\text{int}}\langle r^4\rangle_Z) \in (0, 1)$.
- Bader molecular electron-density exclusion radius $R_{\text{vdW}}(Z)$ at $\rho_{3D}(R_{\text{vdW}}) = 0.002\text{ e/bohr}^3$
  (plus free-atom `0.001` recorded as sensitivity).
- Zero-parameter Kirkwood dipole polarizability $\alpha_Z = \frac{4}{9Z}\langle r^2\rangle_Z^2$ (a.u.)
  and Slater–Kirkwood pairwise dispersion $C_{6,AB} = \frac{3}{2}\frac{\alpha_A\alpha_B}{\sqrt{\alpha_A/N_{\text{val},A}}+\sqrt{\alpha_B/N_{\text{val},B}}}$.
- **Exact real-space electron-cloud overlap** on a uniform $0.01\text{ bohr}$ radial grid (`0..25 bohr`)
  interpolated log-linearly from the 360-node `LP096` radial densities:
  $$S_{\rho,AB}(R) = \frac{2\pi}{R}\int_0^\infty r_1 \rho_A(r_1) \left[\int_{|R-r_1|}^{R+r_1} r_2 \rho_B(r_2)\,dr_2\right] dr_1 > 0.$$
- **Born–Mayer Tang–Toennies damping exponent** derived directly from $S_{\rho,AB}$ at contact
  $R_0 = R_{\text{vdW},A} + R_{\text{vdW},B}$ ($h = 0.05\text{ bohr}$):
  $$b_{AB} = -\frac{\ln S_{\rho,AB}(R_0 + h) - \ln S_{\rho,AB}(R_0 - h)}{2h}, \quad
    E_{\text{disp}}(R) = -f_6(b_{AB} R)\frac{C_{6,AB}}{R^6}.$$

### Block 2 — Water, Many-Body Cooperativity & Conditional Living Water-Network Parameterization
1. **`H₂O` monomer** (`6-31+G(d,p)` optimization): $r_{\text{OH}}$, $\theta_{\text{HOH}}$, ESP & Löwdin
   charges ($|\sum q_i| < 10^{-12}$), COM dipole, traceless quadrupole, covalent `O–H` `CliffordCLR`.
2. **Level-matched `(H₂O)₂`, `(H₂O)₃`, `(H₂O)₄` cooperativity ladder:**
   - All three clusters optimized at the **exact same `6-31G` level** (`gmax < 6e-5`, convergence enforced!),
     then evaluated at the **exact same `6-31+G(d,p)` $N$-body CP + living dispersion level** (plus
     a `6-31+G(d,p)`-optimized dimer sensitivity check).
   - Rigid `(H₂O)₂` radial scan ($R_{\text{OO}} \in \{2.5, 2.7, 2.85, 3.0, 3.2, 3.6, 4.5, 6.0\}\text{ Å}$)
     and **fixed-$R_{\text{OO}}$ ($2.95\text{ Å}$) angular bend scan** rotating donor water about `O1` by
     tilt $\phi \in \{0^\circ, 20^\circ, 40^\circ, 60^\circ, 90^\circ\}$ (keeping $R_{\text{OO}} \equiv 2.9500\text{ Å}$
     constant so bending is never confounded with steric compression; Gate A2 compares **signed**
     energies $\Delta E_{\text{tot}}(0^\circ) < \Delta E_{\text{tot}}(90^\circ)$!).
3. **Conditional living `CliffordCLR` water-cavity parameterization at $T = 310\text{ K}$:**
   - Cooperativity `u_2 = |\Delta E_{\text{tot}}((H_2O)_2)|` and `u_4 = |\Delta E_{\text{per-HB}}((H_2O)_4)|`
     are evaluated on the level-matched `6-31G`-optimized cluster geometries at `6-31+G(d,p)`.
     The monomer area footprint $a_w = R_{\text{OO}}^2$ and the Gate A2 dimer binding windows use
     the `6-31+G(d,p)`-polished `(H₂O)₂` equilibrium geometry:
     $$\Delta F_{\text{surf}} = \frac{1}{2}\max(0, u_4 - u_2) + k_B T \ln\!\left(\frac{4}{3}\right), \quad
       \gamma_{\text{chem}} = \frac{\Delta F_{\text{surf}}}{a_w}.$$
   - Fixes the mesoscopic living water-network `CliffordCLR` scale $\Lambda_w = \Delta F_{\text{surf}} / (-V_{\text{eq}}(6, 5/6))$
     for $c_{\text{bulk}} = 5/6 \to c_{\text{surf}} = 5/8$, verifying continuous-time RK4 Lyapunov
     descent ($dF/dt \le 0$) in both directions for Stage B.

### Block 3 — Repeating Peptide Backbone & Water-to-Backbone H-Bond Exchange
1. **`trans` & `cis` `N`-methylacetamide (`NMA`):** `6-31G → 6-31G(d,p)` optimization, ESP/Löwdin charges,
   COM dipoles, covalent `CliffordCLR`, and rigid amide twist scan $\delta \in \{0^\circ, 15^\circ, \dots, 90^\circ\}$
   at `6-31G(d,p)` fitted to $V_{\text{amide}}(\delta) = c_1 \sin^2(\delta/2) + c_2 \sin^2(\delta)$
   (explicitly certifying $c_1 \ge 0, c_2 \ge 0$ to satisfy `AminoAcidChemistry.amideBarrier2H_properties`!).
2. **Exact H-bond exchange cycle (`6-31G` opt → matched `6-31G(d,p)` CP + living dispersion):**
   - `NMA(N-H)···OH₂`, `NMA(C=O)···H₂O`, `NMA(N-H)···O=C(NMA)`, and `(H₂O)₂` on the exact Block 2
     `6-31G`-optimized dimer geometry → $\Delta E_{\text{exch}} = \Delta E_{\text{PP}} + \Delta E_{\text{WW}} - \Delta E_{\text{PW,don}} - \Delta E_{\text{PW,acc}}$
     and $\rho_{\text{desolv}} = (|\Delta E_{\text{PW,don}}| + |\Delta E_{\text{PW,acc}}|) / |\Delta E_{\text{PP}}|$.
   - Plus `6-31+G(d,p)` cross-molecule diffuse sensitivity (`NMA–H₂O` + `Formamide` dimer, explicitly labeled as cross-molecule sensitivity).
3. **Chiral vs achiral dipeptide Ramachandran conformers (`Ac-Gly-NHMe`, `L-Ac-Ala-NHMe`):**
   - Canonical conformations ($\alpha_R(-60,-45)$, $\beta(-135,+135)$, $C_7^{\text{eq}}(-82,+75)$,
     $C_5(-155,+155)$, $\alpha_L(+60,+45)$) evaluated at `6-31G(d,p)` on exact analytical canonical
     coordinates (verifying Gly achiral $|E(\alpha_L)-E(\alpha_R)| < 10^{-4}\text{ kcal/mol}$ and
     L-Ala chiral $E(\alpha_L) > E(\alpha_R)$).

### Block 4 — All 20 Canonical Amino Acids (Uniform `R–H` Wolfenden Capping) + Reference Pairs
All **22 molecular species** built strictly from `H, C, N, O, S` with **uniform `R–H` side-chain
capping** (replacing $C_\alpha$ with H, matching Wolfenden 1981 Table I identities exactly; `PRO`
modeled as tertiary `N`-methylpyrrolidine with NO spurious N–H donor; `LEU` = isobutane and
`ILE` = n-butane as strictly distinct isomers):
- **14 neutral Wolfenden Table I benchmark side chains:**
  `ALA` (methane, `+1.94`), `VAL` (propane, `+1.99`), `LEU` (isobutane, `+2.28`),
  `ILE` (n-butane, `+2.15`), `PHE` (toluene, `-0.76`), `TYR` (p-cresol, `-6.11`),
  `TRP` (3-methylindole, `-5.88`), `CYS` (methanethiol, `-1.24`), `MET` (ethyl methyl sulfide, `-1.48`),
  `SER` (methanol, `-5.06`), `THR` (ethanol, `-4.88`), `ASN` (acetamide, `-9.68`),
  `GLN` (propanamide, `-9.38`), `HIS` (4-methylimidazole, `-10.27`).
- **4 physiological pH 7.4 ionizable side chains (evaluated separately from neutral Wolfenden):**
  `ASP` (acetate⁻, `q=-1`, primary `6-31+G(d,p)`), `GLU` (propionate⁻, `q=-1`, primary `6-31+G(d,p)`),
  `LYS` (n-butylammonium⁺, `q=+1`), `ARG` (n-propylguanidinium⁺, `q=+1`).
- **4 additional biological species:** `GLY` (`H₂` cap ref), `PRO` (`N`-methylpyrrolidine, tertiary N),
  `HIP` (4-methylimidazolium⁺, `q=+1`), `CSS` (dimethyl disulfide `CH₃SSCH₃`).

For every species:
- `6-31G` geometry optimization → `6-31G(d,p)` wavefunction & analytic gradient (`6-31+G(d,p)` primary
  on anions `ASP⁻, GLU⁻`, plus diffuse monomer+complex cross-check on `SER, PHE, VAL, CYS`),
- Exact ESP & Löwdin charges (both strictly conserving net charge `< 1e-12`), `E(3)`-invariant
  `comDipole3` (`< 1e-11`), traceless quadrupole, covalent `CliffordCLR` bond atlas, **exact
  analytical $E(3)$-invariant 3D `SASA`** via stereographic projection + Green's theorem
  (ARVO/Stokes; `< 1e-6 Å²` rotational invariance across all 22 species) & vdW volume.
- **Side-Chain···`H₂O` hydration probes** (`6-31G` optimization with `MET`/`PRO`/`CSS` out-of-plane
  lone-pair poses, `ASN`/`GLN` carbonyl acceptor poses, and `HIS` N–H donor pose; optimization
  convergence flags recorded and reported transparently for all complexes & pairs → `6-31G(d,p)`
  CP + living dispersion, `6-31+G(d,p)` primary on anions `ASP⁻, GLU⁻`), reporting **zero-table
  chemistry observables** (NO hand-written `N_POL_SITES` multiplier!):
  1. Direct quantum water binding $\Delta E_{\text{tot}}(\text{Xaa}\cdots\text{H}_2\text{O})$,
  2. Pure zero-multiplier composite $\Delta G_{\text{hyd}}^{\text{chem}}(\text{Xaa}) = \gamma_{\text{chem}}\cdot\mathrm{SASA}_{\text{np}}(\text{Xaa}) + \Delta E_{\text{tot}}(\text{Xaa}\cdots\text{H}_2\text{O})$,
  3. Null baseline `SASA_np` alone,
  benchmarked blindly on the **14 exact neutral Wolfenden Table I molecules** (requiring the quantum
  chemistry composite to achieve $\rho_s \ge 0.80, p < 10^{-3}$ AND strictly beat the `SASA_np`-only
  null baseline!), plus verifying that all 4 physiological ions bind water strictly more strongly than
  all 14 neutral molecules!
- Plus 5 representative $\chi$-torsion scans (`VAL` C–C, `SER` C–O, `CYS` C–S, `PHE` C–Ph, `ASN` C–CONH₂)
  and 4 reference pairs (`CH₄···CH₄`, `Benzene···Benzene` T-dimer, `Acetate⁻···Methylammonium⁺` salt
  bridge, and `2 CH₃SH → CH₃SSCH₃ + H₂` disulfide redox).

### Block 5 — Zero-Fitting Transfer Verification on Sealed Phase 5 Benchmark (Read-Only)
Strictly read-only transfer onto `docs/audits/hydration-shell/` (`1VII`, `1CRN`, `1PGB`, `72` pairs,
`144` decoys, and `75` collective-breathing structures using exact `hydration_model.cpp` / `fit_hinges.hpp`
`Trial`/`FreshWater` warm-packed evaluation with `3n-2+i` φ and `4n-2+i` ψ torsions, explicitly
verifying $\Delta R_g^{\text{open}} > 0$ and $\Delta R_g^{\text{close}} < 0$):
- **Side-chain-only exact analytical 3D `SASA_chem`** (stereographic Green's theorem, strictly
  $E(3)$-invariant `< 1e-8 Å²`, using strictly Block 1 Bader `0.002` radii for backbone `N, CA, C, O`
  + water probe $r_w = R_{\text{vdW,O}}$, Stage A equivalent side-chain sphere radii
  $(3 V_{\text{vdW}}/4\pi)^{1/3}$ placed at the **exact locked `Tools/tip_coarse.py:45–55` virtual
  `CB` coordinates**, and side-chain-only nonpolar weights $h_{\text{chem}}(\text{Xaa}) =
  \max(0, \Delta G_{\text{hyd}}^{\text{chem}}(\text{Xaa})) / \max_{\text{neutral}}\Delta G_{\text{hyd}}^{\text{chem}}$
  with $h_{\text{chem}}(\text{GLY}) = 0$, NO undeclared `CA` weight!).
- **Four explicit comparison arms** (storing every per-case score and breathing row so the standalone
  checker recomputes every aggregate independently!):
  1. **Primary (`replace_burial`, living atoms):** Subtracts inherited Phase 5 `E_burial` consistently
     from BOTH static `score_common` (`neutral.burial` / `initial.terms.burial`) AND displaced
     breathing energies (`out[5] = d_bur`), replacing `E_burial` with `gamma_chem * SASA_chem`
     while leaving the remaining Phase 5 terms (including `shielded`/`np_live`) intact.
  2. **Frozen-atom sensitivity (`replace_burial`, frozen atoms):** Identical pipeline using Block 1
     frozen-vacuum atomic clouds.
  3. **Secondary diagnostic (`additive`, living atoms):** `Base + gamma_chem * SASA_chem` (for direct
     comparison with the pre-Stage-A scratch probe).
  4. **Causal null control (`shuffled_h`, 5 deterministic permutations of `h_chem` across the 19 non-Gly residues):**
     Tests whether true chemistry-derived hydrophobicity beats random residue-weight permutations on
     both static recognition and extended-vs-compact radial selectivity.
  5. **Phase 5 Baseline:** Unmodified sealed Phase 5 scores & baseline breathing forces.

## 4. Pre-Registered Acceptance Gates (Strict Code = Protocol Parity)

| Gate | Pass Condition |
|---|---|
| **A1** | `max |Z_int - Z| < 1e-12`; `0 < <r²>²/(Z<r⁴>) < 1`; exact ordering `P > S > C > N > O > H` for $R_{\text{vdW}}$ and $\alpha_Z$; all 21 pairs have `S_rho > 0`, `b_ov > 0`, `C6 > 0`, `C6 ≤ sqrt(C6_AA C6_BB)`. |
| **A2** | Converged `H₂O`, `(H₂O)₂`, `(H₂O)₃`, `(H₂O)₄`; `3.0 ≤ -dE_CP((H₂O)₂) ≤ 7.5` AND `4.0 ≤ -dE_tot((H₂O)₂) ≤ 8.5 kcal/mol`; fixed-$R_{\text{OO}}$ signed bend `dE_tot(0°) < dE_tot(90°)` and `dE_tot(0°) < 0`; cooperativity `u4 > u2`; $\gamma_{\text{chem}} > 0$; ODE Lyapunov `max_step_dF ≤ 1e-12` in both directions. |
| **A3** | Converged `trans/cis NMA` (`E_trans < E_cis`); 2-harmonic amide barrier `c1 ≥ 0`, `c2 ≥ 0`, max err `< 0.5 kcal/mol`; all 3 matched `6-31G(d,p)` H-bonds strictly negative (`dE < 0`); $\rho_{\text{desolv}} > 1.0$; Gly achiral `|E(αL)-E(αR)| < 1e-4` and L-Ala chiral `E(αL) > E(αR)`. |
| **A4** | All 22 species converged (`SCF err < 1e-9`, `6-31G` `gmax < 1e-4`, finite grad); BOTH ESP and Löwdin net charge error `< 1e-12`; all covalent bonds supercritical (`c_AB > 2/3, K* > 0`); `comDipole3` `E(3)` error `< 1e-11`; on the 14 exact neutral Wolfenden Table I molecules, zero-table $\Delta G_{\text{hyd}}^{\text{chem}}$ achieves $\rho_s \ge 0.80, p < 10^{-3}$ AND strictly beats the `SASA_np`-only null baseline; AND all 4 physiological ions (`ASP⁻, GLU⁻, LYS⁺, ARG⁺`) bind water strictly more strongly than all 14 neutral analogs. |
| **A5** | On the **primary `replace_burial` arm**: static recognition `≥ 58/72 (80.6%)`, `0/48` decoys below native on all 3 targets (`1VII`, `1CRN`, `1PGB`), extended-chain `P_R` shifts strictly inward vs baseline (`ΔP_R(ext) > +0.5`) with `P_R(ext) > P_R(cmp)`, AND recognition accuracy beats the mean of the 5 `shuffled_h` null permutations. |
| **A6** | `Tools/AminoAcidChemistry.lean` compiles with `-DwarningAsError=true` (`[propext, Classical.choice, Quot.sound]` only, zero `sorryAx`); off-panel `test_amino_chemistry.py` (including Block 5 C++ compile & smoke test) 100% PASS; standalone `check_amino_chemistry.py` recomputes all 5 blocks and gates independently with max discrepancy `< 1e-11`; dual sequential replay bit-exact (`diff -qr` exit 0). |
