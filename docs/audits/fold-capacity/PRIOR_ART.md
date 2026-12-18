---
doc_id: foundation-fold-capacity-prior-art-001
version: 1.0.0
last_updated: 2026-12-17
status: locked
author: Gemini 4 Neon & Astra
contributors: []
parent_docs:
  - doc_id: foundation-water-response-001
    relationship: follows
  - doc_id: foundation-prospective-capacity-001
    relationship: follows
child_docs: []
related_docs: []
domain: intelligence
sub_domain: coherence_lattice
keywords: [CliffordCLR, protein folding, local coordination, burial, balanced panel, prior art]
last_sync: 2026-12-17
sync_notes: Local Rung 31 prior-art map. No registry changes.
---

# Prior Art & Theoretical Context

This study applies the universal bulk CliffordCLR capacity thresholds proven in
`Tools/ProspectiveCapacity.lean` directly to the real three-dimensional protein-folding
solver of Rung 31 (`1VII`, `1CRN`, `1PGB`), resolving two structural limitations identified
in the preceding local audits.

## 1. Local Foundation & Rung 31 Lineage

- **Living CliffordCLR & Rung 0–3 substrate:**
  - `Foundation/Rung0_Substrate/CliffordMotherPrimitive.lean` and `CLR.lean` establish the
    alignment-coupled bond drift `K̇ = η [c · R₀(K) − 2K/r]` and its Lyapunov free energy
    `V(K, c, r) = K²/r − c log I₀(K)`, with supercritical threshold `c · r > 4`.
  - `Tools/ProspectiveCapacity.lean` (commit `4fc6f9447`) proved the universal coordination
    laws: active growth beats idle decay iff `r > 8`, and `M` competing branches within unit
    budget admit simultaneous self-sustaining equilibria iff `r > 4M`.
  - `Tools/RotorBondStep.lean` and `Tools/HydrationExchange.lean` proved fixed-geometry
    discrete descent and nonnegative lag specifically for hardcoded coordination `r = 6`.
  - `Tools/WaterResponse.lean` proved the exact Fréchet chain rule for a moving implicit
    water shell `F(x) = E(x, S(x))` and its finite-step descent condition.
- **Empirical protein-folding audits on `1VII`, `1CRN`, `1PGB`:**
  - `docs/audits/collective-return/README.md` introduced steric-matched near/far pairs
    (`1.5–3.5 Å` vs `4.5–8.0 Å`) and anchored block-crankshaft vs single-torsion moves.
  - `docs/audits/water-response/README.md` refreshed implicit water (`B`, hydrophobic burial,
    saturating shielding) during relaxation. The primary full-exchange test failed: under
    single-angle motion the chain tended to open up to water, lowering the polar deficit
    `1.60 (B − min(B, I))` by exposing unpaired groups. Omitting that deficit improved 58/72
    near starts, but **70/72 near starts began too extended** (`R_g > R_0`), leaving open
    whether the physics can restore over-compact structures without a generic compaction bias.
- **Bottleneck uncovered in pre-study inspection:**
  - Across all four archived `water-response` shards, only `1 / 16,176` neutral sites and
    `103 / 776,448` (`0.013%`) fresh living full-exchange opportunities exceeded `c = 2/3`.
    Because `B = S / (6 + S) ≤ 0.660` on native `1VII`, `1CRN`, and `1PGB`, hardcoding `r = 6`
    trapped almost every polar site permanently below its death line (`c · r ≤ 4`), causing
    living couplings `K` to decay exponentially toward zero and setting `V_min(c, 6) = 0`.
  - Meanwhile, recognition scores inherited frozen input coarse `hb` and `directional` terms
    (`-24` to `-43` model units), whose pair gaps dominated heavy-atom polar exchange margins.

## 2. Biophysical & Mathematical Context

- **Environment-dependent hydrogen-bond cooperativity:** In classical protein biophysics
  (e.g., Fernández & Scheraga 2003, *PNAS* 100:113–118; Bolen & Rose 2008, *Annu. Rev. Biochem.*
  77:339–362), backbone hydrogen bonds shielded by high local 3D packing density (low local
  dielectric / wrapping) exhibit stronger net stabilization than solvent-exposed hydrogen
  bonds competing with bulk water, while unsatisfied buried polar groups remain strongly
  penalized. Here that behavior arises with zero fitted parameters directly from the
  CliffordCLR coordination law `r_eff(g) = n_local(i) + S_g`. For interior single-phase
  sites (`n_local = 4`), saturated supercritical stability requires `S > 2√6 ≈ 4.90`
  (`r_eff > 8.90`); phase-averaged TIP sites are evaluated directly on `c · r_eff > 4`.
  Exposed sites and unpaired buried sites alike earn zero cooperative binding reward.
- **Bidirectional refinement & radius-of-gyration controls:** Prior structure-refinement
  assessments (such as CASP refinement evaluations, e.g. Heo & Feig 2018) primarily track
  conventional Cα RMSD and GDT-HA. Building directly on the `70/72` over-extended confound
  identified in `docs/audits/water-response/README.md`, this study introduces a
  radius-sign-balanced (over-compact and over-extended) benchmark paired with strict
  radius-matched recognition pairs and the exact size-normalized shape decomposition
  `D² = (R − R₀)² + (R/R₀) D_s²`.
- **Scope boundary:** This study uses strictly physical, reference-free geometric laws during
  inference (no neural networks, no evolutionary alignments, no native contacts or native
  coordinates passed to the worker). Perturbed starting structures are reference-derived on
  previously examined small proteins (`1VII`, `1CRN`, `1PGB`); this tests bidirectional local
  restoration and matched-comfort recognition, not *de novo* sequence-to-structure folding.
