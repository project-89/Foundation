---
doc_id: foundation-whole-shell-hydration-protocol-001
version: 1.0.0
last_updated: 2026-12-22
status: preregistered
author: Antigravity
contributors: []
parent_docs:
  - doc_id: foundation-amino-chemistry-results-001
    relationship: follows
child_docs: []
related_docs:
  - doc_id: foundation-amino-chemistry-protocol-001
    relationship: extends
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordMotherPrimitive, CliffordCLR, whole-shell, hydration, dispersion, Generalized-Born, Kirkwood-Frohlich, divergence-theorem, stageA2]
last_sync: 2026-12-22
sync_notes: Initial preregistered Stage A.2 protocol resolving Stage A's cavity-vs-single-water imbalance via zero-parameter whole-shell dispersion and continuum electrostatics.
---

# Rung 31 Stage A.2 — Zero-Parameter Whole-Shell Coherence Hydration Protocol (v1.0)

## 1. Objective & Physical Diagnosis From Stage A

Sealed Stage A (`docs/audits/amino-chemistry/`, commit `6b8178d35d8090cf9fd997650dc208781f0e00a9`)
passed Gates A1–A3 cleanly and verified all 22 standing-wave amino-acid geometries, charges,
dipoles, covalent `CliffordCLR` bonds, and water probes, while exposing two coupled physical
imbalances that caused Gates A4 and A5 to miss:
1. **Fake dispersion "cooperativity" in $\gamma_{\text{chem}}$:** Stage A evaluated water's
   cooperativity $u_4 - u_2$ on `dE_tot = dE_CP + dE_disp`. Because pairwise Slater–Kirkwood
   dispersion is strictly additive (zero many-body cooperativity), dividing 6 water–water pairs
   in cyclic `(H₂O)₄` by 4 H-bonds inflated $\gamma_{\text{chem}}$ to `0.2011 kcal/(mol·Å²)` —
   nearly double real liquid water (`0.1008 kcal/(mol·Å²)` at 310 K).
2. **Whole-cavity cost vs. single-water attraction:** Adding the full-shell cavity penalty
   ($+21\text{ to }+64\text{ kcal/mol}$) to a single probe water molecule ($-1\text{ to }-11\text{ kcal/mol}$)
   omitted both whole-shell solute–water dispersion and whole-shell dielectric screening across
   the exposed polar/charged surface.

**Stage A.2 hypothesis:** Balancing living-water electronic cavity tension against exact
whole-shell continuum dispersion and whole-shell Generalized Born electrostatics — derived with
**zero continuous fitted parameters, zero lookup tables in the new hydration bridge, zero neural
networks, and zero protein tuning** strictly from our sealed Stage A standing-wave library (with
discrete geometric choices — polished $R_{\text{OO}}$ and tetrahedral vs. simple-cubic density —
explicitly declared and bracketed) — resolves both the neutral/ionic amino-acid hydration scale
and the locked repeat protein transfer onto `1VII`, `1CRN`, and `1PGB`.

> **Explicit Scope & Pre-Registered Null Disclosures:**
> 1. **Zero-table scope:** Zero lookup tables and zero continuous empirical fitting apply strictly
>    to the newly derived Stage A.2 hydration bridge ($\gamma_{\text{CP}}$, $\varepsilon_w$,
>    $\Delta G_{\text{hyd}}^{\text{shell}}$, $\gamma_{\text{eff}}^{\text{oil-water}}$,
>    $h_{\text{shell}}$). The locked Phase 5 protein background (`bend_model.py`,
>    `hydration_model.cpp`) retains its pre-existing frozen terms untouched.
> 2. **Living-vs-frozen degeneracy:** Sealed Stage A's `living` and `frozen` atomic clouds differ
>    only at $\sim 10^{-12}$ on H/C/N/O (and $\Lambda_w^{\text{CP}}$ is calibrated from
>    $\Delta F_{\text{surf}}^{\text{CP}}$). Therefore `replace_burial_frozen` is a pre-registered
>    expected null control, and **no living-vs-frozen advantage claim** will be drawn from Stage A.2.
> 3. **Repeat transfer panel & factorial isolation:** Because Stage A already ran on `1VII`,
>    `1CRN`, and `1PGB`, Block 3 is a **locked repeat transfer panel** (not a first unseen-protein
>    test). To separate the new whole-shell scale $h_{\text{shell}}$ from the lower tension
>    $\gamma_{\text{eff}}^{\text{oil-water}}$, Block 3 explicitly includes the 2×2 control arm
>    `stageA_h_at_gamma_eff` (old Stage A $h_{\text{chem}}$ evaluated at the new
>    $\gamma_{\text{eff}}^{\text{oil-water}}$): a whole-shell-scale-specific claim requires
>    `replace_burial_living` to strictly beat `stageA_h_at_gamma_eff` on near-vs-far wins
>    (`wins(replace_burial_living) > wins(stageA_h_at_gamma_eff)` while maintaining `0/48` decoys
>    below native; ties mean no scale-specific claim) as well as the 200-seed shuffled null.

## 2. Immutable Pinned Upstream Inputs (Read-Only)

Every run verifies exact SHA-256 digests before computing anything:
- Stage A sealed chemistry library (`docs/audits/amino-chemistry/`):
  - `block1_atoms.json` (`7e77e6165660ba1600f8510f43f29b8e934f3f8d2b06680e23d10e4941daa9e6`)
  - `block2_water.json` (`ca36e5cab71157f61d5d9cf2a99e5a86fc4ccd47bb6d0de3c889c8476241c74f`)
  - `block4_amino_acids.json` (`c7624da22fd827a7a47f52dafa3145eea4027ea8995fc66332fe17e82a22c223`)
  - `source.json` (`f195e7b3cbb6be573a77e5dca25acf17baebddcbc214a540726882dbfafdaef9`)
- Sealed Phase 5 benchmark (strictly read-only, accessed ONLY in Block 3):
  - `docs/audits/hydration-shell/{inputs,labels,graded,native_trajectories}.json.gz` (all 4 SHA-256 pinned).

## 3. Three Computational Blocks

### Block 1 — Electronic Water Cooperativity, Living Water-Network `CliffordCLR`, and Bulk Dielectric
For both `arm ∈ {"living", "frozen"}` from sealed Stage A `block1_atoms.json` & `block2_water.json`:
1. **Electronic water cooperativity proxy & vacuum cavity tension (`T = 310 K`):**
   Using Stage A's level-matched `6-31G → 6-31+G(d,p)` counterpoise-corrected electronic interaction
   energies $u_{2,\text{CP}} = |\Delta E_{\text{CP}}((\text{H}_2\text{O})_2)|$ and
   $u_{4,\text{CP}} = |\Delta E_{\text{per-HB,CP}}((\text{H}_2\text{O})_4)|$ (an electronic
   cooperativity proxy capturing the cyclic-tetramer excess over dimer without additive dispersion
   double-counting) together with the polished dimer spacing $a_w = R_{\text{OO}}^2$:
   $$\Delta F_{\text{surf}}^{\text{CP}} = \frac{1}{2}\max(0, u_{4,\text{CP}} - u_{2,\text{CP}}) + k_B T \ln\!\left(\frac{4}{3}\right), \qquad
     \gamma_{\text{CP}} = \frac{\Delta F_{\text{surf}}^{\text{CP}}}{a_w}.$$
2. **Living water-network `CliffordCLR` calibration & continuous RK4 Lyapunov descent:**
   Sets $\Lambda_w^{\text{CP}} = \Delta F_{\text{surf}}^{\text{CP}} / (-V_{\text{eq}}(6, 5/6))$ for
   $c_{\text{bulk}} = 5/6 \to c_{\text{surf}} = 5/8$ ($K_{\text{bulk}} > 0$, $K_{\text{surf}} = 0$).
   Verifies continuous-time RK4 Lyapunov descent ($dF/dt \le 0$) and equilibrium convergence in
   both directions: (a) desorption `bulk -> wall` starting from $K_{\text{bulk}}$ and reaching
   $K_{\text{des,end}} < 0.05 K_{\text{bulk}}$; (b) healing `wall -> bulk` initialized directly from
   the finite-time desorption endpoint $K_{\text{des,end}} > 0$ and recovering $|K_{\text{end}} - K_{\text{bulk}}| < 10^{-6}$;
   plus (c) the exact zero-coupling stationary control $K(0) = 0 \to K(T) = 0$.
3. **Exact tetrahedral diamond-lattice water density, Clausius–Mossotti $\varepsilon_\infty$, and complete Kirkwood–Fröhlich dielectric constant:**
   Consistent with water's tetrahedral coordination behind $k_B T \ln(4/3)$ and Bernal–Fowler /
   Kirkwood correlation factor $g_K = 1 + 4/3 = 7/3$:
   $$\rho_{\text{tet}} = \frac{3\sqrt{3}}{8 R_{\text{OO}}^3} \quad\text{(primary)}, \qquad
     \rho_{\text{sc}} = \frac{1}{R_{\text{OO}}^3} \quad\text{(simple-cubic sensitivity control)}.$$
   Coupling Stage A's `LP095` atomic Kirkwood dipole polarizabilities $\alpha_w = (\alpha_{\text{O}} + 2\alpha_{\text{H}}) a_0^3$
   directly via Clausius–Mossotti yields the high-frequency optical dielectric $\varepsilon_\infty$:
   $$\phi_{\text{CM}} = \frac{4\pi}{3}\rho_{\text{tet}}\alpha_w, \qquad
     \varepsilon_\infty = \frac{1 + 2\phi_{\text{CM}}}{1 - \phi_{\text{CM}}} > 1, \qquad n = \sqrt{\varepsilon_\infty}.$$
   With Stage A's ESP monomer dipole $\mu_w$, the complete Kirkwood–Fröhlich equation
   (Fröhlich 1949) $\frac{(\varepsilon_w - \varepsilon_\infty)(2\varepsilon_w + \varepsilon_\infty)}{\varepsilon_w(\varepsilon_\infty + 2)^2} = y_{\text{KF}} \equiv \frac{4\pi}{9}\frac{\rho_{\text{tet}} g_K \mu_w^2}{k_B T}$
   determines $\varepsilon_w$ uniquely via $F = y_{\text{KF}}(\varepsilon_\infty + 2)^2$:
   $$\varepsilon_w = \frac{(\varepsilon_\infty + F) + \sqrt{(\varepsilon_\infty + F)^2 + 8\varepsilon_\infty^2}}{4} > \varepsilon_\infty > 1.$$
   (The bare rigid-dipole $\varepsilon_\infty = 1$ limit and simple-cubic $\rho_{\text{sc}}$ are recorded as sensitivity diagnostics.)

### Block 2 — Exact Zero-Parameter Whole-Shell Hydration Across All 22 Amino Acids
For every sealed Stage A species $M$ (`block4_amino_acids.json`, exact relaxed coordinates $\mathbf{r}_i$,
ESP partial charges $q_i$, Stage A Bader `0.002` radii $R_{\text{vdW},i}$, Slater–Kirkwood $C_{6,a\text{O}}, C_{6,a\text{H}}$,
and Born–Mayer $b_{\text{ov},a\text{O}}, b_{\text{ov},a\text{H}}$):
1. **Living-water cavity cost:**
   $\Delta G_{\text{cav}}(M) = \gamma_{\text{CP}} \cdot \text{SASA}_{\text{tot}}(M)$ using Stage A's
   exact analytical stereographic Green's-theorem $\text{SASA}_{\text{tot}}(M)$.
2. **Exact intrinsic-frame ray-interval integration (`N_rays = 2048`, strictly full $E(3)$-invariant `< 1e-11` under both proper $SO(3)$ rotations and improper $O(3)$ reflections):**
   - For every polyatomic molecule ($n \ge 3$), each atom $i$ builds a deterministic right-handed
     intrinsic molecular frame $Q_i \in SO(3)$ from its ordered inter-atomic vectors and uses a
     mirror-symmetric (`y -> -y`) Fibonacci ray set (`1024` northern-hemisphere rays + their exact
     reflections across `e2 = 0`), guaranteeing exact set invariance under all $R \in O(3)$ and
     translations $\mathbf{t} \in \mathbb{R}^3$. For collinear 2-atom `GLY = H₂`, rays use an
     axisymmetric Gauss–Legendre polar × azimuthal grid aligned to the bond axis.
   - Along every ray $\mathbf{x}(r) = \mathbf{r}_i + r \hat{\mathbf{d}}$, each neighbor sphere
     $k \ne i$ cuts out at most one exact analytical chord $[r_{k,-}, r_{k,+}]$. Merging chords on
     $[R_i, \infty)$ yields exact disjoint exposed-water intervals $\{[a_m, b_m]\}$.
3. **Whole-shell Tang–Toennies solute–water dispersion ($\Delta G_{\text{disp}}^{\text{shell}} < 0$):**
   Using the exact closed-form elementary radial antiderivative (proved in `Tools/WholeShellHydration.lean`):
   $$r^2 W_6(b, r) = \int_r^\infty \frac{f_6(b t)}{t^4}\, dt
     = \frac{f_6(b r)}{3 r^3} + \frac{b^3 e^{-b r}\big((b r)^3 + 3(b r)^2 + 6(b r) + 6\big)}{2160},$$
   summed exactly over all exposed SAS-exterior ray intervals ($R_{\text{SAS},k} = R_{\text{vdW},k} + R_{\text{vdW,O}}$)
   separately for water oxygen ($C_{6,i\text{O}}, b_{i\text{O}}$) and two hydrogens ($2 C_{6,i\text{H}}, b_{i\text{H}}$):
   $$\Delta G_{\text{disp}}^{\text{shell}}(M) = -\rho_{\text{tet}} \sum_{i \in M} \frac{4\pi}{N_{\text{rays}}}
     \sum_{\hat{\mathbf{d}}} \sum_{[a,b] \subset [R_{\text{SAS},i},\infty)}
     \Big[ C_{6,i\text{O}}\big(a^2 W_6(b_{i\text{O}}, a) - b^2 W_6(b_{i\text{O}}, b)\big)
         + 2 C_{6,i\text{H}}\big(a^2 W_6(b_{i\text{H}}, a) - b^2 W_6(b_{i\text{H}}, b)\big) \Big].$$
4. **Whole-shell Coulomb-Field-Approximation Generalized Born electrostatics ($\Delta G_{\text{elec}}^{\text{GB}} \le 0$):**
   On the solute vdW dielectric boundary ($R_{\text{vdW},k}$), the exact exposed-interval integral yields
   strictly monotonic Born radii $B_i \ge R_{\text{vdW},i}$:
   $$\frac{1}{B_i} = \frac{1}{N_{\text{rays}}} \sum_{\hat{\mathbf{d}}}
     \sum_{[a,b] \subset [R_{\text{vdW},i},\infty)} \left(\frac{1}{a} - \frac{1}{b}\right),$$
   feeding Still's Generalized Born formula with Stage A ESP charges $q_i$ and $\varepsilon_w$:
   $$\Delta G_{\text{elec}}^{\text{GB}}(M) = -\frac{1}{2}\left(1 - \frac{1}{\varepsilon_w}\right)
     \frac{e^2}{4\pi\varepsilon_0} \sum_{i,j \in M}
     \frac{q_i q_j}{\sqrt{r_{ij}^2 + B_i B_j \exp\!\left(-r_{ij}^2 / (4 B_i B_j)\right)}}.$$
5. **Composite whole-shell hydration free energy & zero-fitting protein transfer constants:**
   $$\Delta G_{\text{hyd}}^{\text{shell}}(M) = \Delta G_{\text{cav}}(M) + \Delta G_{\text{disp}}^{\text{shell}}(M) + \Delta G_{\text{elec}}^{\text{GB}}(M),$$
   $$\gamma_{\text{eff}}^{\text{oil-water}} = \frac{1}{4}\sum_{a \in \{\text{ALA,VAL,LEU,ILE}\}}
     \frac{\Delta G_{\text{cav}}(a) + \Delta G_{\text{disp}}^{\text{shell}}(a)}{\text{SASA}_{\text{tot}}(a)}, \qquad
     h_{\text{shell}}(\text{Xaa}) = \begin{cases} 0 & \text{Xaa} = \text{GLY}, \\ \dfrac{\max(0, \Delta G_{\text{hyd}}^{\text{shell}}(\text{Xaa}))}{\max_{u \in \text{N14}} \Delta G_{\text{hyd}}^{\text{shell}}(u)} & \text{otherwise.} \end{cases}$$
   (Note: inherited from Stage A, $h_{\text{shell}}(\text{Xaa})$ is an extensive whole-molecule ratio
   normalized by the maximum positive neutral free energy and multiplied by the per-area alkane
   tension $\gamma_{\text{eff}}^{\text{oil-water}}$; Spearman $p$-values use SciPy's standard
   two-sided $t$-approximation on $n = 14$ untied ranks.)
   Sensitivity diagnostics also record `N_rays = 4096` quadrature convergence (`max |Δ| < 0.05 kcal/mol`),
   cubic-lattice density $\rho_{\text{sc}}$, and Stage A's unbalanced scale.

### Block 3 — Read-Only Zero-Fitting Repeat Transfer Onto Locked Phase 5 Panel (`1VII`, `1CRN`, `1PGB`)
Strictly read-only transfer using the exact locked `hydration_model.cpp` breathing engine, exact
pinned native backbones from `native_trajectories.json.gz`, exact locked `Tools/tip_coarse.py:45–55`
virtual `CB` placement, and exact analytical stereographic Green's-theorem side-chain `SASA_shell`
(retaining full per-AA 20-element side-chain area vectors for all conformations):
- **Primary (`replace_burial_living`):** Replaces Phase 5 `E_burial` consistently in static and
  breathing energies with $\gamma_{\text{eff}}^{\text{oil-water}} \cdot \text{SASA}_{\text{shell}}$
  (leaving remaining Phase 5 terms including `shielded`/`np_live` intact).
- **Controls (2×2 factorial + nulls):**
  - `replace_burial_frozen` (expected-null frozen-atom control),
  - `replace_burial_gamma_cp_ablation` (`new h_shell`, bare $\gamma_{\text{CP}}$ without dispersion
    subtraction — testing the causal role of shell-dispersion subtraction on `1VII`),
  - `stageA_h_at_gamma_eff` (`old Stage A h_chem`, new $\gamma_{\text{eff}}^{\text{oil-water}}$ —
    isolating whether the new whole-shell scale outperforms the old scale at equal tension),
  - `stageA_unbalanced_reference` (`old Stage A h_chem`, old Stage A $\gamma_{\text{chem}}$ —
    exact regression anchor reproducing Stage A's `60/72`, `3` below on `1VII`, `P_R(ext) = +5.028`),
  - `shuffled_h_null` (`200` deterministic permutations of $h_{\text{shell}}$ across the 19 non-Gly
    residues, seeds `3201..3400`, with exact integer superiority test `200 * wins_primary > sum(wins_shuffled)`
    and non-gating one-sided empirical permutation $p$-value),
  - unmodified `baseline`.

## 4. Pre-Registered Acceptance Gates (Strict Code = Protocol Parity)

| Gate | Pass Condition |
|---|---|
| **B1** | `0.085 ≤ γ_CP ≤ 0.116 kcal/(mol·Å²)` (within 15% of 310 K liquid water `0.1008`); `1.0 < ε_∞ < 3.0`; `50 ≤ ε_w ≤ 100`; `0 < ρ_tet < ρ_sc`; living water-network `CliffordCLR` RK4 Lyapunov `max_step_dF ≤ 1e-12` in both directions WITH demonstrated convergence (`k_des_end < 0.05 K_bulk`, `|k_heal_end - K_bulk| < 1e-6`, and exact-zero stationary control `k_zero_end == 0`). |
| **B2** | Across all 22 species: full `E(3)` (proper `SO(3)` rotation AND improper `O(3)` reflection) `max err < 1e-11 kcal/mol` on both `ΔG_disp^shell` and `ΔG_elec^GB`; all atoms satisfy `B_i ≥ R_vdW,i - 1e-12`; quadrature convergence `max |ΔG(2048) - ΔG(4096)| < 0.05 kcal/mol`; `0 < γ_eff^oil-water < γ_CP`. |
| **B3** | On the 14 neutral Wolfenden 1981 Table I compounds: zero-parameter `ΔG_hyd^shell` achieves **`ρ_s ≥ 0.80` AND `p < 1e-3`** (SciPy two-sided Spearman on `n=14`), strictly beats both `|ρ(SASA_tot)|` and Stage A's `0.6176`; AND all 4 physiological ions (`ASP⁻, GLU⁻, LYS⁺, ARG⁺`) satisfy `ΔG_hyd^shell < -40 kcal/mol` (strictly below all 14 neutrals, giving `h_shell(ion) == 0.0`). |
| **B4** | On primary `replace_burial_living`: near-vs-far decoy recognition `≥ 58/72 (80.6%)` AND strictly beats the 200-seed `shuffled_h_null` via exact integer comparison `200 * wins_primary > sum(wins_shuffled)`; **`0/48` decoys below native on ALL 3 targets (`1CRN`, `1PGB`, `1VII`)**; extended-chain `P_R` shifts strictly inward vs baseline (`ΔP_R(ext) > +0.5`) with `P_R(ext) > P_R(cmp)`. *(Whole-shell-scale-specific interpretation additionally requires strictly more near-vs-far wins than `stageA_h_at_gamma_eff` — ties mean no scale-specific claim — reported transparently alongside the 200-seed permutation `p`-value.)* |
| **B5** | `Tools/WholeShellHydration.lean` compiles with `-DwarningAsError=true` (all 19 declared theorems proved with `[propext, Classical.choice, Quot.sound]` only, `0 sorryAx` — certifying exact radial derivative/antitonicity of `w6Tail`, conditional Born bounds, Clausius–Mossotti/Kirkwood–Fröhlich exact roots, tetrahedral density, oil–water tension reduction, and LP095+cavity conjunction); off-panel `test_whole_shell_hydration.py` 100% PASS (`5/5`); standalone `check_whole_shell_hydration.py` independently recomputes ALL decision-bearing quantities across Blocks 1–3 & Gates B1–B4 (including RK4 trajectories, `E(3)` + `4096` checks, all 3 native + 144 decoy + 75 `t=0` per-AA SASAs, and all 200 regenerated shuffles) at `< 1e-11`; sequential Run 1 vs Run 2 dual replay 100% bit-exact (`diff -qr` exit `0`). |
