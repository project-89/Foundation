# Prior Art & Lineage — Rung 31 Responsive Backbone Binding & Bounded 3D Coordination

## Internal Repository Lineage

This study is a direct, prospective follow-up to `docs/audits/fold-capacity/` (locked at `cbc7313198d8d1532abcc3c3dc70b23637958a0a`, sealed at `659cdddaf8f8e45cb5bf5bb03da4a8bfdebbc67f`) on branch `exp/rung31-multiscale-protein-folding`.

1. **Substrate & Formal Capacity Laws:**
   - `Foundation/Rung2_CondensedMatter/UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds.lean`: exact alignment-coupled CliffordCLR threshold `c · r > 4` and unique positive equilibrium `K*(c, r)`.
   - `Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean`: exact fixed-coordination (`r = 6`) free energy `V(K, c, r) = K^2 / r - c log I_0(K)` and discrete Lyapunov descent.
   - `Tools/PeptideWater.lean` (`sat_bounds`, `sat_loss`, `sat_strictMono`, `sat_diminishing`): rational saturation function `sat H S = H S / (H + S)` previously used for nonpolar hydrophobic site capacity.
   - `Tools/FoldCapacity.lean`: generalized coordination (`r >= 2`) discrete Lyapunov descent, absorbing-zero boundary (`K = 0`), and interior unbounded threshold `S > sqrt(24)`.
   - `Tools/BackboneBinding.lean` (this study): 32 standalone Lean 4 theorems proving kissing-number-capped rational saturation `r_sat(n, S) = n + (12 - n) S / ((12 - n) + S) < 12`, exact interior thresholds `S > (3 + sqrt(105)) / 2` and `S > 24`, uniform free-energy floor `-3 < V_min(c, r_sat) <= 0` (`-4.8` weighted), invariant coupling boxes `K_site in [0, 6]` and `K_hb in (0, 3]`, simultaneous joint site + backbone H-bond discrete Lyapunov descent, and exact quadratic-penalty cancellation across fixed-coupling backbone proposals.

2. **Empirical Findings Motivating This Study (`docs/audits/fold-capacity/README.md`):**
   - Geometry-derived 3D local coordination (`r_eff = n_local + S`) activated the living CLR lattice cleanly (`Gate A: 6/6`, 10x–15x higher persistent coupling than `r = 6`), confirming the `c · r > 4` threshold on real 3D protein coordinates.
   - However, two distinct mechanical failure modes prevented bidirectional shape restoration (`Gate B: 0/6`) and degraded closer-shape recognition (`Gate D: 0/6`):
     1. **Frozen backbone H-bonds during backbone motion:** The coarse backbone hydrogen-bond term `hb` (`w = 22.0` per cooperative NH-O edge in `Tools/elastic_environment.hpp` and `Tools/elastic_contacts.hpp`) was held frozen at its starting value `t["terms"]["hb"]` during all backbone moves, leaving steric clash relief + polar desolvation drop to drive outward expansion (`~7x` stronger than opposing compacting terms) on both over-compact and over-extended starts.
     2. **Unbounded high-density tail in `V_min(c, r_eff)`:** Unbounded `r_eff = n_local + S` allowed ultra-crowded sites (`c · r > 8`) to contribute ~75% of the average adverse far-vs-near binding bias (`mean(V_far - V_near) = -1.757`), causing 10 of 11 correct-to-incorrect ranking reversals on fixed endpoints.
   - **Panel matching diagnosis:** `1PGB` missed recognition eligibility by narrow margins (`extended local SMD = -0.1327` vs `0.10`, `pooled backbone KS = 5/24` vs `4/24`) because the legacy matcher minimized a weighted sum that let a secondary cross-stratum diagnostic outweigh mandatory eligibility penalties.

## Relevant Scientific Literature (No AI / Pure Physics & Geometry)

- **Cooperative backbone hydrogen bonding in protein folding:** Rose, Fleming, Banavar, & Maritan (2006), *A backbone-based theory of protein folding*, PNAS 103(45):16623–16633; Morozov & Kortemme (2005), *Potential functions for hydrogen bonds in protein structure prediction and design*, Adv. Protein Chem. 72:1–38.
- **Sphere-packing kissing number & finite local coordination:** Conway & Sloane (1999), *Sphere Packings, Lattices and Groups* (3D congruent-sphere kissing number = 12). Here `12` is adopted as a parameter-free physical modeling ceiling on rational saturation (`r_sat < 12`), while acknowledging explicitly that distance-weighted C-alpha shell sums over heterogeneous polar sites do not geometrically force a hard kissing-number bound nor uniquely select a rational saturation form (`tanh12` is recorded as an endpoint sensitivity readout).
- **Exact Kabsch proper-rotation superposition & size-independent shape separation:** Kabsch (1976, 1978); inherited scale identity `RMSD^2 = (R_g - R_0)^2 + (R_g / R_0) D_s^2`.
- **Zero-neural-network / zero-MSA constraint:** Consistent with the entire Rung 31 program, no neural networks, evolutionary profiles, native coordinates, or native contact tables enter inference, calibration, or scoring.
