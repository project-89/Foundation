# Ledger D1: lattice theory notes (37 files)

CL = /Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice
Paths below are relative to CL. All in `papers/current/lattice_theory/` unless shown. Reader: D1. Read-only; no runs.

Note on duplicates: `canon/v3_2026-02-11/` and `canon/v4_2026-02-14/` copies of 17, 21, 22, 27, 32, 43 are byte-identical (cmp), and v3/40_uniform_borel == v4/56_uniform_borel. They are covered once.

---

## 1. bkt_derivation_1_sqrt_e.md  (2026-03-01)
- threads: 1, 2
- kind: derivation attempt (self-labelled WORK IN PROGRESS)
- claims: tries to derive the exponent 1/sqrt(e) in `alpha = R0 (2/pi)^4 (pi/4)^(1/sqrt e)` (L11 "We have empirically found that"; formula value 1/136.994 stated in the display at L13).
- what was done: no proof. Section 4 lists four "approaches" (RG integral, vortex density, marginal operator, free energy), each only a sketch. Section 5.1-5.3: set exp(-A/sqrt(K_cross-K_BKT)) = exp(-1/2) with K_cross-K_BKT = 0.1740 (sqrt 0.4172), back-solve A = 0.2086 (L122), note 2/pi^2 = 0.2026 is "very close (3% error)" (L130), then "Conjecture" A = 2/pi^2 (L132). Result: n_exact = 2/(pi sqrt(8-2pi)) = 0.486 vs 1/sqrt e = 0.6065 (the file says "Error: 1.4%" for exp(-0.486)=0.615 vs 0.6065). Section 9 (L190) admits "The 1/sqrt e exponent is **not** exactly 1/sqrt e". L182 lists "Derive A = 2/pi^2 from first principles" as still open; L184 "Check if the 1.4% error is systematic".
- proved / assumed / chosen: nothing proved. K_BKT = 2/pi and K_cross = 8/pi^2 (L54) are taken as given. The constant A is back-solved from the target then matched to 2/pi^2 by eye. The BKT RG equations in Sec 2 are quoted, not used in any derivation.
- numbers: K_BKT=0.6366, K_cross=0.8106, ratio pi/4, (pi/4)^(1/sqrt e)=0.8637 (L54, L60).
- status label: WORK IN PROGRESS. Later status: RESTRUCTURED_FOUNDATIONS_v3 L323 records the exponent as n = e^(-sigma^2) = 1/sqrt e (Debye-Waller form) and the shell scale as "PROVEN not derivable", so this attempt was superseded by a different route.
- evidence pointers: appendix code only (inline, not a file). Not run by me.
- flags: (a) no. (b) yes: shows the exponent 1/sqrt e (a factor of 0.8637 on alpha) was found empirically, and the only derivation attempt is a back-solve.

## 2. RESTRUCTURED_FOUNDATIONS_v3.md  (undated; cites corrections dated 2026-06-20)
- threads: 1, 2, 3, 4
- kind: audit / summary of the axiom set
- claims: tags every claim ESTABLISHED / EMPIRICAL / ASPIRATIONAL. Headline: no theorem derives the graph (d, z); diamond is hard-coded (`lattice_engine/src/bin/genesis.rs`, L=48) (L21-L30, L98-L102).
- alpha chain as stated here (L153, L322-L324, L399-L401): alpha_bare = R0(K_BKT)^4 = 1/118.3 "(97% of ln(1/alpha), integer-rigid)"; closed to 1/137.032 "(29 ppm, zero free parameters)" by a "PLM-freezing Debye-Waller endpoint" with n = e^(-sigma^2) = 1/sqrt e; "static gives wrong 143"; "the Wilsonian shell scale l=1 is PROVEN not derivable" (L323). 1/137.035999 (1.5 ppb) is "within-scheme only"; c is "an EFT matching coefficient, proven not scheme-independent". File says "Never lead with 1.5 ppb"; scheme-free headline is 29 ppm; ladder 28,800 ppm -> 6.7 ppb (tree c = z-1 = 3 + textbook QED VP) -> 1.5 ppb.
- K_BKT status (L318): "IMPORTED Kosterlitz marginality value (CLR self-tuning to it is REFUTED - LT-214 downgraded PROVED -> HYPOTHESIS, 2026-06-20)". "single-lambda autonomous self-tuning to 2/pi is refuted proof-grade (bulk gradient flow repels; vortex free energy has the BKT essential singularity -> zero pinning curvature; seeded-vortex 2D sim -> flat K-profile)". Survives: vortex necessary (one-sided wall below 2/pi); K_bulk ~ 16/pi^2 "EMPIRICAL-conditional constrained operating point (~1.5% low, converged:false)". Note the file's own Part 4.2 row (L381) still says "self-organized BKT (LT-214) ... newly output", contradicting L318 inside the same file.
- R0 erratum (L319, L397): R0(2/pi) = 0.30320, not 0.2975; engine hardcodes a9.rs:325 / parallel.rs:5301 = 0.297485 "tracked separately". (I confirmed R0 = 0.303202 and R0^4 = 0.0084514 = 1/118.32 by direct Bessel evaluation.)
- CLR derivation (L208-L245): Route A gradient flow on von Mises potential, Shannon channel derived; Fiedler channel monotonicity "only confirmed numerically"; rho "engineered". Route B score identity (LT-21).
- vortex statements: L286-L289 "2D point vortices annihilate by diffusion in ~1000 CLR steps (paper.tex Filter 5); 3D vortex lines persist LT-79/101" tagged EMPIRICAL "not a strict no-go". L55-L69 and L261: Skyrmion/proton genesis "EMPIRICAL" (LT-195/197/218/220); LT-220 clean-lattice genesis on hard-coded diamond.
- proved / assumed: Part 3 table is a map of statuses; no new derivation. The Debye-Waller form and 1/sqrt e are labelled ESTABLISHED "form", the shell scale ASPIRATIONAL.
- status: audit document; its own internal inconsistency (L318 vs L381) noted above. Records the downgrade of LT-214 on 2026-06-20.
- evidence pointers named: paper.tex, LT-106/186/199 (alpha), LT-214, LT-219, LT-196/197/220, a9.rs:325. None opened (outside slice).
- flags: (a) unclear: states persistence is EMPIRICAL for 3D lines and that 2D vortices annihilate; gives no run details. (b) yes: best single statement of what is and is not derived in the alpha chain.

## 3. coherence_capital_product_theorem.md  (updated 2026-02-09 in header; body is a running ledger to item ~930 with LT-169)
- threads: 1, 2, 3, 4
- kind: derivation ledger / summary (4109 lines; numbered "Items", mostly one-line statements with Status and Source)
- Alpha items (read in full, L2988-L3093, items 681-702; source LT-106 "§2, §3, §10 Addendum"):
  - item 681 (L2988): six candidate definitions of alpha at K_BKT=2/pi: A=K/(2pi)=0.101, B=sigma/(2pi)=0.190, C=R0^2=0.092, D=R0^4=0.00845, E=C*R0^4, F=1/(2 pi K)=0.250. "Route D is closest to 1/137 (ratio 1.158)". Label DERIVED. So the choice of the fourth power was made by comparing candidates against the target.
  - item 682: "alpha = R0(K)^4 = exp(-E_core) is the vortex-antivortex pair creation probability; E_core = -4 log R0 is the four-bond core energy cost" - an interpretation, DERIVED label.
  - items 683-684 (L2998-3003): K_match with R0^4 = 1/137.036 is 0.61145, 96% of K_BKT; r_match = 4.184 vs r_BKT = 4.18. Back-solved from the target.
  - item 694 (L3053): at r_BKT alpha_D = 0.00700, 4.1% below 1/137 (inconsistent with item 681's ratio 1.158 = 15.8% above; item 696 explains: r_BKT corrected 4.18 -> 4.1993).
  - item 695 (L3058) HYPOTHESIS: "1/137 is determined by I1(K)/I0(K) at K_BKT ... not a free parameter".
  - items 698-702 (L3073-3093): the 16% gap is attributed to "vortex vacuum polarization": K_eff^-1 = K_BKT^-1 + A alpha, alpha = R0(K_eff)^4. "A_exact = 8.860 matches pi^2-1 = 8.870 to 0.11%"; "Zero-parameter derivation of 1/137: ... A = pi^2 - 1". I solved this equation (small Python, no corpus script): with A = 8.8696 (pi^2-1) alpha = 1/137.055; with A = 8.860 alpha = 1/137.036 exactly; the A needed for 1/137.036 is 8.8600. So "A_exact" is the value back-solved from the measured alpha, then identified with pi^2-1 (0.11% off, giving 1/137.055, 138 ppm from 137.036). Labels: item 698 HYPOTHESIS, 699 EMP_SUPP, 702 HYPOTHESIS. Item 700: A = 8 pi/3 gives alpha = 0.00735 (136.09) "within 0.69%".
  - item 701: d ln alpha/d ln r = 42 at the physical point.
  - item 697: "K_BKT(diamond) = K_BKT(square) = 2/pi" by spin stiffness projection (2/3 projection factor), DERIVED.
  - item 666-667: per-bond CLR equilibrium K* = (r/2) cos(dtheta) R0(K*); non-trivial only if cos(dtheta) > 4/r; r_c = 4.
  - items 345-353, 379, 386-387 (L1478-L1520, LT-88/89): r_BKT^{S1} = 2 K_BKT/R0(K_BKT) = 4.199 DERIVED; "y_BKT = R0(2/pi) ~ 0.304"; vortex density rho_v ~ C R0^4 "EMP_SUPP"; K_BKT = 2/pi taken from standard BKT (item 325, "Promotes LT-72 Prop 8.1 from HYPOTHESIS to DERIVED" on a free-energy argument F = (pi K - 2T) log(L/a), verified by MC on a 2D torus).
  - item 274 (L1373) HYPOTHESIS "alpha_lattice = nu/(24 hbar c)"; item 283, 290 (L1391, L1405) HYPOTHESIS: charge is "a free parameter"/"lambda_1 not determined by SE(3) axioms". Earlier (Feb) statement that alpha is free, later (LT-106) statement that it is derived.
  - Statement of closure (L3688): "CAPSTONE: ... reproduces the Schwinger result g-2 = alpha/(2pi) ... zero fitted parameters" (that is g-2, not alpha).
- Vortex/CLR items (thread 3/4): LT-103 (items ~650-680, L2838-L2945). Vortex-antivortex pair on a 3D diamond torus, phase field "theta_i from arctan2 in (e1,e2) normal plane" (item L2843) - imposed, not evolved. Per-bond CLR K*(cos dtheta) solved at equilibrium. Core bonds: 70% below threshold at r_BKT=4.18, 48.2% of all bonds dead (L2928); core K*(r<0.5)=0.179 vs far 0.255 (L2933); self-consistent profile core 1.72 vs far 3.02 (L2883) "CLR cannot fully heal the topological core - phase winding is irreducible" (HYPOTHESIS, L2908). Item 893 (L3838): per-bond Langevin dK/dt = eta[cos(dtheta) R0(K) - 2K/r] + sqrt(2 D_K) xi, K>=0, "Frozen vortex phase field (topological, does not relax)". LT-160 (L3978): "POLARON COLLAPSE - the variational minimum ... concentrates K onto ~22% of bonds (alive_frac 0.536 -> 0.220)". LT-153 (L3833): "The lattice does not percolate at the physical CLR equilibrium. LT-103's 0.275 is specific to uniform K=1". LT-169 (L4008): v_D^2 = 0.2846 (K=1), 0.1072 (K_eff), 0.01255 (CLR per-bond). Item 352 (L1485): LT-88 "CLR-driven vortex annihilation: rho_v(t) drops as K(t) crosses K_BKT; K from 0.1, r=10, K -> 4.38, vortex density 0.307 -> 0, Pearson corr(K,rho_v) = -0.83" - i.e. plastic K with free phases removes vortices. Item 351 "Learning = confinement" DERIVED.
- electron items (L1373-1520, L2988): "Electron = vortex(n=1) + frame(j=1/2): structural uniqueness" (item 337, DERIVED, a selection argument, not a simulation); item 289 electron mass from j(j+1)=3/4 Casimir "DERIVED"; item 294 lattice electrons carry no U(1) charge in the cos theory (Furry, PROVED).
- proved / assumed / chosen for alpha: proved: R0 = I1/I0 values; K_BKT = 2/pi (imported BKT result); chosen: the fourth power (Route D, picked as the closest of six candidates); fitted: A_exact = 8.860 (back-solved), then rounded to pi^2-1.
- status labels: mixed (DERIVED / EMP_SUPP / HYPOTHESIS per item). Later changes: RESTRUCTURED_FOUNDATIONS_v3 treats alpha_bare = R0^4 as ESTABLISHED and the Debye-Waller step as the closure; the pi^2-1 screening route is not mentioned there (it is not in the audit's alpha chain).
- evidence pointers named: LT-103 EXP-LT-115, LT-106, LT-88 EXP-LT-88, LT-89, LT-153/154/159/159B/160/167/169; `winding_law_formal.md`, `experiments/lattice_theory/deep_npd_experiment.py` (not on thread). I did not open result files (these are item-level citations only).
- flags: (a) no for LT-103-LT-169: vortex is imposed and phases are frozen while K adapts; the file itself says the core bonds die (70% below threshold) at r_BKT and K collapses to 22% of bonds under electron back-reaction; item 352 shows vortex annihilation when phases are free. (b) yes: contains the full LT-106 chain.

---

## 4. canon/v4_2026-02-14/00_CANON_INDEX.md  (header created 2026-02-14; rows run to LT-169, so edited later, undated)
- threads: 1, 2, 3, 4 (index only; no derivations)
- kind: summary / index (957 lines)
- what it claims: one-paragraph abstracts per paper and per verification script with PASS counts. It repeats the claim labels given in each paper.
- rows that matter:
  - L114 (LT-73): 2D torus vortices, E = pi K n^2 log(L/a) + E_core, T_BKT = pi K/2 "DERIVED+EMP_SUPP", label EMPIRICALLY_SUPPORTED.
  - L116 (LT-75, bkt_clr_interplay): "K*(r) crosses K_BKT at r_BKT^S1 = 4.20, r_BKT^SO3 = 1.58 ... CLR-driven vortex annihilation EMP_SUPP (Cor 7.2)". 8/8 PASS. This is a plastic-K run in which the vortices vanish.
  - L117 (LT-76): "Emergent Dirac Structure at Vortex Cores: A NEGATIVE RESULT ... vortex breaks spin degeneracy ... does NOT generate Dirac cone". Label DERIVED (negative).
  - L120 (LT-79): 3D vortex loop gas, "True OLRO at K_c ~ 0.4542 (3D XY universality nu = 0.672)".
  - L131 (LT-103): v_D^2_phys = 0.275, 1 - 3 v_D^2 = +0.175 "PARAMAGNETIC, g > 2". "Self-consistent CLR: core K suppressed (1.72 vs far 3.02) ... Topological irreducibility". Label HYPOTHESIS.
  - L133 (LT-105, paper 99): per-bond K* = (r/2) cos(dtheta) R0(K*); "At r_BKT ~ 4.18, only bonds within ~17 degrees sustain coupling - vortex core is dead." Label HYPOTHESIS.
  - L246 (script `110c_alpha_gap_closure.py`, "vortex screening gap closure, A ~ pi^2 - 1", "4/4 parts") and L245 `110b_alpha_gap_investigation.py`, L244 `110_effective_coupling_constant_verification.py` (EXP-LT-117, 8/8). L248 `112_frequency_dependent_screening_vertex_verification.py` "6/8 PASS". L280 `153_lt160_variational_k_electron_polaron_verification.py` "4/9 PASS - ARTIFACT_RISK". L282 `161_lt169...` "6/6 PASS - GAP_REMAINS_WITH_CONSISTENT_INPUTS". L276 `149_lt157_moving_vortex_kcloud_transport_verification.py` "pending".
  - L138 (LT-122): "CAPSTONE: one-loop g-2 reproduces Schwinger alpha/(2 pi) ... Zero fitted parameters" (g-2, not alpha).
- status labels: per row as above.
- evidence pointers: the scripts named above. Not opened (not in my slice except as pointers). Verification scripts live outside canon/v4's md set: I did not locate them. Status: NOT CHECKED.
- flags: (a) no (index). (b) pointer only; it lists LT-106 and its three scripts but the alpha_* files are not in canon v4.

## 5. canon/v4_2026-02-14/21_coherent_learning_rule.md  (= canon/v3 copy, identical)
- threads: 4 (CLR derivation only; "alpha" in this file is a learning rate or log-Sobolev constant, never the fine structure constant)
- kind: derivation
- claims: CLR is stochastic gradient ascent on coherence capital J[K]; two-timescale convergence to Crit(J) (Theorem CLR-1, L612-L697) and an ascent-fraction lower bound (Theorem CLR-2, L724) "under assumptions CLR-A1..A10" (L10). Empirical grounding: EXP 100 canon CLR sweep, 94% ascent fraction with spectral noise control vs 62% without (L16-L18).
- proved / assumed: Theorem 3.3 (score-identity gradient) "proved under CLR-A1..A4, using Paper 18 Gibbs measure" (L445); Theorem 4.3 eligibility error (L565-L603) proved; CLR-1 "Theorem - proved" (L697); convergence to Crit(J) "Corollary - standard LaSalle" (L722). Assumptions: A1 timescale separation (L192), A3 mixing (L202), A5 martingale noise (L219), A7 eligibility consistency (L238), A9 SGD budget (L260), A10 projection feasibility (L272). Nothing about vortices, BKT or K_BKT.
- status: PROVED under stated assumptions. Later: RESTRUCTURED_FOUNDATIONS_v3 L208-L245 says the Fiedler channel monotonicity and the exact objective rho are not covered by this proof.
- flags: (a) no. (b) no.

## 6. canon/v4_2026-02-14/17_ns_bridge_theorem.md  (= v3 copy)
- threads: none of the four in the sense of the brief (fluid "vortex tubes" and vorticity direction, not phase vortices). Keyword hit "alpha" is a cluster index.
- kind: derivation. Maps lattice observables I_H, PAS, PLM to NS vorticity-direction observables (table L277-L284, L436-L437). No phase vortex, no BKT, no alpha.
- flags: (a) no. (b) no.

## 7. canon/v4_2026-02-14/22_hydrodynamic_bridge_theorem.md  (= v3 copy)
- threads: none (fluid vortices). 2157 lines; "vortex" = Rankine / Taylor-Green / anti-parallel fluid vortices (tests L1988-L1998, all "PASS"); L1946 outcome 2 lists "persistent lattice-scale structures (vortex pairs, density waves)" as a possible outcome, not found. Status lines: Prop 6.1 frame angular velocity as vorticity "DERIVED" conditional on (C3) (L970); 2D sub-case "Theorem 8.8, PROVED" and 3D "ESSENTIALLY RESOLVED ... modulo assembly" (L2096); 3D: Leray-Hopf subsequence limit, uniqueness open (L1845-L1851).
- flags: (a) no. (b) no.

## 8. canon/v4_2026-02-14/27_action_scale_theorem.md  (= v3 copy)
- threads: 3 (winding quantization only, no vortex simulation)
- kind: derivation. Theorem 6.1/6.2 (L318-L330): single-valuedness on S^1 gives l = n hbar; "Action per winding = h ... DERIVED (Bohr-Sommerfeld)". The file itself says "The topology gives the INTEGERS but not the SCALE" (L323) and the hbar_eff = D/omega_max identification is a CONJECTURE (index L555). No alpha.
- flags: (a) no. (b) no.

## 9. canon/v4_2026-02-14/32_one_loop_renormalization_theorem.md; 43_frame_entropy_spectrum_correspondence_theorem.md; 56_uniform_borel_continuum_theorem.md  (v3 copies identical; v3 name for 56 is 40_)
- threads: 32 mentions kink/winding configurations "invisible to perturbation theory ... Status: NOT DERIVED" (L660-L662); 43 and 56 have no thread content. Header status "canonical".
- flags: (a) no. (b) no.

## 10. canon/v3_2026-02-11/26_coherence_capital_continuum_limit.md  (Date: 2026-02-12 in header; "Status: ANALYSIS (draft)") and canon/v4_2026-02-14/26_... (same header, 1608 lines)
- threads: none on the four (fluid vortex stretching; enstrophy). Thread 4 only in the sense of CLR vs stretching. Key statement: "Remark 5.4c (Status of Conjecture 5.1). The corrected data does not support the claim that CLR ascent rate dominates vortex stretching" (v3 L392, v4 L392). v4 adds Prop 5.9 (A ~ M^{3/2}), Remark 5.9c "observed A ~ M^1.72 with 95% CI [0.39, 2.89]; base prediction 1.5 is within this CI" (v4 L814), Prop 5.11 CLR-modified enstrophy inequality (L895).
- flags: (a) no. (b) no. (The v4 keyword "alpha" is an exponent/constant name, not the fine structure constant.)

## 11. canon/v4_2026-02-14/98_excitation_spectrum_symmetry_classification.md (LT-109, EXP-LT-116, claim EMPIRICALLY_SUPPORTED)
- threads: 3 (classification only). Table L507-L509 lists "Phase vortex (n in Z)" and "Frame vortex (w in Z2)" as sources of the acoustic branches; Prop 8.4 (L630) vortex loops on the self-dual diamond; L641 "raises the BKT-like deconfinement temperature". No simulation of a vortex here. Composite vortex (n,1) binding by seagull vertex at leading order (L616) stated, not computed.
- flags: (a) no. (b) no.

## 12. canon/v4_2026-02-14/108_fermionic_excitation_spectrum_3diamond.md (LT-116, EXP-LT-125, claim DERIVED)
- threads: 3 (Conjecture 12.1 only)
- Conjecture 12.1 (L695-L711): "Z2 Vortex Activation ... b_{1/2}^{vortex} != 0", "fermions are vortex-bound excitations in the adjoint theory". Status HYPOTHESIS "because: (a) the vortex hopping amplitude has not been computed explicitly ... (c) the thermodynamic stability of vortex configurations has not been" computed (L711).
- flags: (a) no: stability explicitly not computed. (b) no.

---

## 13. clr_velocity_redistribution_theorem.md  (LT-103, EXP-LT-114 script 107; undated; "Status: HYPOTHESIS (8/8 tests PASS)", L3)
- threads: 3, 4 (also feeds the electron g>2 claim)
- kind: experiment write-up / derivation sketch (175 lines)
- claims: a vortex on a lattice with non-uniform K ("living lattice") pushes the Dirac velocity v_D^2 below 1/3 and so gives g > 2. L175 "The living lattice achieves g > 2". L89 (Result 4.4) "The CLR cannot fully heal the topological core - the phase winding is irreducible".
- what was actually done: 3-diamond with L = 6, 8, 10, 12 (N = 432, 1024, 2000, 3456; table L96-L101; "2L^3 sites, z=4, bipartite" L173). A single vortex winding +1 is IMPOSED as a fixed phase field theta(r) (L172 "Vortex winding +1 confirmed", EMP_SUPP). The phases are not evolved. Electron: real-space eigenstates of a sparse Hamiltonian H_ij = K_ij exp(i Phi_ij), the physical quantity is v_D^2_phys = sum |psi_i|^2 v_D^2_local(i) = 0.275 (Result 3.3, L58). No dynamical update rule is run: K is set by the closed-form "analytical CLR formula K_ij = K_0 (1 + gamma cos(Delta theta_ij))" (Result 4.1, L70) scanned over gamma = 0 ... 0.9, plus one "Self-consistent" row. So K is adapted per bond by formula, phases fixed.
- numbers: gamma=0 virtual crystal |grad f_eff|^2 = 0.292, v_D^2 = 0.097 (Result 2.2, L26-L30); but the CLR sweep table row "Uniform (gamma=0)" gives |grad f|^2 = 0.201, v_D^2 = 0.067 (L74) - two different numbers for the same control inside one file (probably different L; not stated). Local profile table (Result 3.2) (0.209 ... 0.253, all > 0 contraction). Crossover gamma ~ 0.70 (Result 4.2, L80). Core K = 1.72 (r<0.5) vs far 3.02 (Result 4.4, L89). FSS table (Result 5.1, L93): physical v_D^2 = 0.254, 0.272, 0.291, 0.288. Self-consistent row: mean K 3.04, |grad f|^2 8.437, v_D^2 2.812, "DIA" (L78).
- controls: gamma = 0 (uniform K, vortex present) = L26-L30 (Result 2.2) and L74. No control without vortex run here.
- proved / assumed / chosen: the sign argument (Sec 7, L125-L140 approx.) is an argument; the physical gamma is NOT determined here ("CLR equilibrium gamma ... requires coupling to the BKT thermodynamics", Open Problem 2, L151). L152 claims a physical equilibrium "in the moderate-gamma regime" by citing LT-75, not shown here. Open Problem 4 (L155): "At L=8 the wavefunction is NOT strongly localized at the vortex core (enhancement 0.3x)" so the physical v_D^2 is close to the global average.
- status: HYPOTHESIS. Later changes in the product-theorem ledger (coherence_capital_product_theorem.md L3833, L4008): LT-153 "The lattice does not percolate at the physical CLR equilibrium. The LT-103 value of 0.275 is specific to uniform K=1, which is not the physical" case; LT-169 v_D^2 = 0.2846 (K=1), 0.1072 (K_eff), 0.01255 (CLR per-bond). So the 0.275 was later shown to depend on the uniform-K choice.
- evidence pointers: script 107, EXP-LT-114. Result files not named in this file. NOT CHECKED.
- flags: (a) no: phase field imposed and frozen; K by formula. It does show core bonds suppressed (1.72 vs 3.02). (b) no.

## 14. finite_size_scaling_from_coherence.md  (LT-185, "Status: DRAFT")
- threads: 3 (vortex ring g-2 finite size), mentions 1
- kind: derivation sketch + empirical placeholder table (about 230 lines)
- claims: all 1/L finite-size corrections derive from C(L) = C_inf + c1/L (Sec 2). Assumed, not derived: the expansion itself ("origin of the 1/L term" is a heuristic paragraph L37-L47), and m = -log C (cited to LT-57). "The extrapolation has theoretical backing" (Sec 9.2) and "Finite-Size Universality Conjecture" (L241) - conjecture.
- numbers: only two rows measured (LT-183 Tier B, seed 42): L=8 m_eff 0.418, BW 26.7, G_ring -18386; L=12 m_eff 0.492, BW 29.7, G_ring -14507; C_eq column "TBD" for all rows, L=16 row "TBD" (Sec 7). Everything needed to test the claim is listed under "Measurements needed" (L173-L178) and "Experimental Protocol" (L254).
- thread 1 link (Sec 9.3, L229): "alpha = R0(K_BKT)^4 is evaluated at a specific K value. On a finite lattice K_eq(L) != K_BKT so alpha(L) = R0(K_eq(L))^4" - states alpha as already derived at this point, shows no number.
- This is not a BKT finite-size study (no K_BKT scaling, no Monte Carlo).
- status: DRAFT. flags: (a) no: a vortex ring appears only as the source of core K depletion. (b) no.

## 15. 3d_geometry_selection_theorem.md (LT-82, EXP-LT-93, script 86; "DERIVED (Pillar A), EMPIRICALLY_SUPPORTED (Pillar B), HYPOTHESIS (Pillar C)")
- threads: 3 (vortex loops as matter, only by cost formula), 1 (indirect: z = 4)
- kind: derivation + small checks
- claims: z >= 4 for a 3D bipartite spanning lattice, diamond selected by complexity not energy (L240-L246 "Diamond is selected by complexity, not energy"). The vortex loop energy per length E_loop/length = -z log R0(K*) is quoted from LT-79 (L205) and "verified" at K* = 1.474 (Test 4): diamond 2.113, SC 3.169, BCC 4.225, FCC 6.338 (table L209-L216). These are just z x 0.528: the table evaluates the formula, it is not a simulated loop energy. Winding +/-1 (Thm 5.1, L160) is a momentum-space winding of f(k) around nodal lines, not a real-space vortex.
- Pillar C (graph rewriting converges to diamond) = HYPOTHESIS (Sec 9).
- flags: (a) no. (b) indirectly: z = 4 enters alpha as the exponent, and this note says z >= 4 is derived from three assumptions (2 sites per cell, bipartite, spanning in 3D; L91-L114) - Pillar A DERIVED.

## 16. d_dim_geometry_selection_theorem.md (LT-85, EXP-LT-96, script 90; same status split)
- threads: 3 (formula only)
- Same structure. E_vortex = -z log R0(K*) at K* = 1.474: d=2 honeycomb 1.584, d=3 diamond 2.113, d=4 2.641 (Sec 7.1); "verified" by evaluating the formula (EXP-LT-96 Test 6). Winding +/-1 (Thm 5.1, L143) is k-space. 
- flags: (a) no. (b) no.

## 17. d_dim_dirac_equation_theorem.md (LT-89, EXP-LT-100, script 93; "Status: HYPOTHESIS (tight-binding model is approximation to full SE(3) CLR dynamics)")
- threads: none (keyword "alpha" = velocity exponent: "d = 3: alpha = 1.000, tangent variation 9.2e-11", L87-L89; Berry phase = pi from k-space winding L168-L170). No alpha constant, no vortex. 
- flags: (a) no. (b) no.

## 18. compact_noncompact_interface_theorem.md (LT-66, EXP-LT-80, script 72; "Status: DERIVED")
- threads: 3, 4 (statements only). Corollary 2.2 (L55); Theorem 2.7 (L85): "The winding number of oscillator configurations is a topological invariant preserved by non-compact dynamics" - proof by periodicity of (1 - cos dtheta) (L50); and the coupling is effectively confined K in [0, K_eff,max ~ 4.38] (cited by RESTRUCTURED L135, L375). L165-L175 compares compact backbone vs NS vortex stretching. No simulation.
- flags: (a) unclear: states winding is invariant under K dynamics at the level of an energy symmetry; says nothing about whether a vortex (a localized defect) survives phase relaxation or core bonds dying. (b) no.

---

## 19. 4d_s1_vortex_surface_gas.md  (LT-84, EXP-LT-95, script 88; updated 2026-02-21; label EMPIRICALLY_SUPPORTED, L9)
- threads: 2 (K_c in 4D, comparison to K_BKT), 3 (vortex surfaces, equilibrium MC), 4 (CLR threshold r_c in 4D)
- kind: derivation + small MC verification (968 lines)
- claims: 4D XY on T^4 has Z-valued vortex surfaces, cQED_4 dual, mean-field exponents with log corrections; CLR dK/dt = eta R0(K) - 2 lambda K "remain dimension-independent" (L23, L53). Claim label split (L29): DERIVED for dual/topology/CLR convergence; EMPIRICALLY_SUPPORTED for the transition parameters.
- what was done (Sec 11, L914-L923): Metropolis MC on L = 4 (256 sites) only: K scan 0.2-0.7 for vortex surface density (0.296 -> 0.0005, "ratio 586x"), Test 5 "K_c ~ 0.371" from energy inflection / m^2 / Binder cumulant on L=4 over K in [0.30, 0.50]; CLR ODE integrated from K(0)=0.01 gives K* = 4.382, m^2 = 0.967. L = 2 exact dual check, 500 configs at K = 0.5 for plaquette integrality and Bianchi (0 violations).
- numbers and a conflict: the prose says K_c(4D) "in the range 0.44-0.46", "Binder cumulants for L = 4, 6, 8, 12 place K_c in [0.44, 0.46]" (L369, L482-L484) and uses K_c ~ 0.45 for r_c^{4D} = 2 K_c/R0(K_c) = 4.14 (Prop 7.3, L739-L750; r_c^{3D} ~ 4.15 at K_c = 0.4542, R0 = 0.2188); the verification table reports K_c ~ 0.371 from L = 4 only, and K* = 4.382 "> K_c = 0.37" (L922). Two different K_c within one file. L864 admits "K_c(4D) ~ 0.45 is a working estimate from Monte Carlo studies of modest system sizes". The 3D value is quoted as "K_c(3D) = 0.45420(2) (from conformal bootstrap and precision MC)" (L864), i.e. a literature value.
- status: EMPIRICALLY_SUPPORTED for the transition. Later: LT-104 (coupled_clr_ordering_hierarchy.md L488-L497, item 637 L584) gives K_c^{S1}(d=4) = 0.2821 +/- 0.005 from LT-94 (a third value).
- evidence pointers: script `experiments/lattice_theory/canon/v4_2026-02-14/88_4d_s1_vortex_surface_gas_verification.py`. NOT CHECKED (not opened).
- flags: (a) no (4D equilibrium Gibbs sampling, no K dynamics). (b) no.

## 20. 4d_so3_z2_vortex_surface_gas.md  (LT-86, EXP-LT-97, script 89; updated 2026-02-21; EMPIRICALLY_SUPPORTED)
- threads: 3, 4 (frame sector Z2 vortex surfaces; CLR on frame; Hedgehogs in 3D mentioned as LT-81)
- Same structure. Verification (Sec 12, L918 onward): MC on L = 3 only (81 sites); K_c^{frame,4D} ~ 0.371 (Test 5, "PASS"); Z2 vortex density 0.381 -> 0.000 over K = 0.2-0.7; CLR with r = 5 from K(0) = 0.1 gives K* = 14.48, m^2 = 0.990 (Test 7). Self-dual Z2 gauge point beta_sd ~ 0.4407 (L655) from tanh(beta) = exp(-2 beta); the SO(3) transition "occurs when beta_tilde(K_c) = beta_sd", giving R0^frame(K_c) ~ exp(-2 x 0.4407) ~ 0.414 (L693-L702); K_c "expected to be lower than the 3D value because 8 neighbours" (L383) - this is an expectation. Weakly first-order claim "evidence is indirect" (L379).
- flags: (a) no. (b) no.

## 21. 4d_cross_sector_coupled_lattice.md  (LT-93, EXP-LT-104, script 97; updated 2026-02-22; EMPIRICALLY_SUPPORTED)
- threads: 2, 3, 4
- claims: phase diagram of S^1 x SO(3) on T^4 with four quadrants separated at K_c^phi ~ 0.37 and K_c^F ~ 0.371 (L102-L103, L409-L426): "The near-coincidence ... is a striking feature". Both boundary lines move inward at lambda > 0 (L441-L462).
- what was done (L837-L848): "8/8 PASS, runtime ~141s, L=3 (81 sites)". Test 4: K_c^phi = 0.35 and K_c^F = 0.35 measured, "known ~0.37, 5% off" / "~0.371, 6% off" - the "known" value 0.37 is LT-84's L=4 estimate, not an independent literature value. Test 5: K_c shifts 0.35 -> 0.25 at lambda = 0.3. Test 7 coupled CLR: K_phi -> 4.43, K_F -> 14.49.
- conflict: the K_c^phi ~ 0.37 here is the same as LT-84's verification value, not LT-84's text value 0.45; LT-104 later uses 0.2821.
- flags: (a) no. (b) no.

## 22. cross_sector_3d_coupled_phase_frame.md  (LT-83, EXP-LT-94, script 87; updated 2026-02-20; EMPIRICALLY_SUPPORTED)
- threads: 3, 4 (3D mixed vortex loops (n, w) in Z x Z2; hedgehog from LT-81 mentioned)
- Verification table L774-L785: MC on small lattice (size not stated in the lines I read); Test 3: lambda=0 |corr(rho_v, rho_w)| = 0.148 < 3 sigma (0.175); lambda=0.3 corr = 0.287 > 2 sigma (0.111); Test 4: K_c^phi = 0.41, K_c^F = 0.41 measured vs "known" 0.4542 and ~0.50 ("qualitative match"); Test 5: K_c 0.50 -> 0.33 at lambda=0.2; Test 7: lambda=0 K_phi = 2.547 vs K* = 2.545. Theorem 3.2 (cross-coupling binding energy of a composite vortex) is DERIVED as an inequality from sign arguments (L294-L322), not computed as a number.
- flags: (a) no. (b) no.

## 23. coupled_clr_ordering_hierarchy.md  (LT-104, EXP number not seen; updated 2026-02-23; EMPIRICALLY_SUPPORTED)
- threads: 2, 4
- claims and table (Prop 8.1, L488-L497): d = 2: "K_BKT ~ 1.12" vs SO(3) K_c ~ 0.5, source LT-75; d = 3: 0.4542 < 0.50; d = 4: 0.2821 +/- 0.005 < 0.3109 +/- 0.0003 (6 sigma, LT-94). L497 says "The BKT transition occurs at K_BKT ~ 1.12 which is HIGHER than K_c^{SO(3)}". This file therefore records K_BKT = 1.12 for the 2D XY model (bare coupling with action K cos) while the alpha chain elsewhere uses K_BKT = 2/pi = 0.6366 as the argument of R0(K) = I1/I0; the file does not reconcile the two (the 2/pi criterion is the universal-jump value of the stiffness; the 1.12 value is the bare coupling at the transition. This sentence is my own reading, not the file's).
- other numbers: r_c^{S1} = 4.0, r_c^{SO(3)} = 1.528 (item 637, L584); mixed-phase CLR equilibrium K_phi* = 2.1725 > K_c^phi, K_F* ~ 0 (item 638, L585); K_cross in this file (L225) is a different object: the K at which R0^phi(K) and R0^F(K) cross, not the K_cross = 8/pi^2 of bkt_derivation_1_sqrt_e.md.
- flags: (a) no. (b) indirectly: the 2D "K_BKT ~ 1.12" number sits in the corpus next to the 2/pi value used for alpha.

## 24. a9_double_prime_topological_noise_unification.md  (LT-A9''; drafted 2026-04-24, v2 validated 2026-05-08, per L9 and L295-L296)
- threads: 2, 3, 4 (BKT noise; vortex nucleation; Fiedler perturbation; K_BKT as operating point)
- kind: derivation + production-run write-up (359 lines). Status line L3: "v1 DERIVED (Sections 1-5); v1 FALSIFIED on multi-cluster organism (apr34, see Sec 7); v2 DERIVED with cluster-local gating; v2 EMPIRICALLY VALIDATED 2026-05-08".
- claims: noise D = D_A9' + D_topology, D_topology = pi K Phi(I_phi), Phi = max(0, (I_phi - R0)/(1 - R0)), R0 = R0(K_BKT) ~ 0.30 (Abstract L9-L15, Definition 2.1 L60). Source of the formula (L41): "This formula was discovered empirically through the genesis program: it is the noise scale that successfully nucleated vortex/antivortex pairs on a clean L=48 3D diamond lattice without hand-placed seeds, ultimately producing electron- and proton-like topological structures." So D_topology = pi K Phi is an empirical choice from LT-220, justified afterwards by "BKT vortex creation energy E_vortex ~ pi K (Kosterlitz 1974)" (L78). Unification as an additive sum is justified by independence of two noise sources (Sec 2.2, L72-L84), an assumption.
- numbers: D_topology ~ 0.22 at I_phi ~ 0.4, K ~ 0.5 (L39); D_A9' ~ 1e-3 vs D_topology ~ 1e-1 on Living Mind L1 ("100x", Sec 1.3 L43-L54). apr34 (v1): K_slow 0.516 -> 0.550, K_fast +0.254 -> +0.131, PLMs 16 -> 9, R = K_intra/K_inter 1.007 -> 0.980, I_phi,L1 0.095-0.122 below R0 = 0.297 so Phi = 0 and topological noise OFF (Sec 7.1-7.2, L190-L206): "v1 FALSIFIED". v2 uses per-node local PAS R_i (Def 7.1 L221, Rust code in 7.7). 2026-05-08 decisive run (Sec 8.2, L316-L328): "SOLE intervention being --topological-noise"; 5K steps cold-init; best learn loss 4.256 vs controls 4.251-4.259; NPD held = 9 (log2 500 ~ 8.97); wall time 1514 s; 6 prior runs without the flag diverged (PPL 182 -> 569,000).
- caveat inside the file (L351): "The r0_bkt = 0.55 threshold in parallel.rs:5036 is more conservative than canonical (R0(K_BKT) ~ 0.297); the validation run used 0.55" - so the validation did not use R0(K_BKT); and it is one run vs six baselines with "same RNG seed for L0 head init". The BKT-pinning claim in Sec 8.3 item 4 (L335-L345) ("K_BKT = 2/pi is operative. R0 ~ 0.30 is the substrate's actual self-regulation point") is not tested by a K measurement in this file.
- what persisted: no vortex-persistence measurement. The file's own prediction (L297, quoting section 6) is that without noise "vortex pairs form transiently but do not persist as line defects"; observed evidence is the NPD_spec flicker and the training loss, not a count of vortices.
- status label: v2 EMPIRICALLY VALIDATED. Later changes: none in my slice.
- evidence pointers: `scripts/launch_canonical_coevolution_a9pp.sh` EXISTS (CL/scripts/); `lattice_engine/out/canonical_coevolution_a9pp/training.log` NOT FOUND under CL/lattice_engine/out (checked ls; `out/` has JSON files only); `lattice_engine/docs/canon/LM-23_a9pp_topological_noise.md` EXISTS (status VALIDATED, names `lattice_engine/src/a9.rs:289-329`, `parallel.rs:5034-5042`); `journal/2026-05-08-a9pp-resolution-physics-load-bearing.md` not checked.
- flags: (a) unclear: it is an adaptive-K and free-phase organism with noise that nucleates vortices; the file gives no vortex-lifetime measurement. (b) no.

## 25. canonical_hebbian_reconsolidation_theorem.md  (LT-181; script launch_apr31_canonical_celig.sh dated Apr 23; "Status: PREDICTED ... apr31 falsified one half", L3)
- threads: 2 (BKT as target of K), 4 (Shannon/Fiedler channel as bridge protection)
- claims: K_slow reconsolidation gated by eligibility trace c_elig > tau_PLM = 0.3; canonical Hebbian spawn initial condition K_slow = 0 (Sec 6.8, L209-L232). Proof of the intra vs bridge split (L112-L118) is a plausibility argument ("by definition ... generically").
- numbers (L186-L197): apr31 90K steps: K_slow_mean 1.014 -> 0.817; K_total_mean 0.997 -> 0.345, "below K_BKT = 2/pi ~ 0.637 ... in the disordered phase"; R = K_intra/K_inter 0.99 -> 1.24, never near R_crit ~ 2.5; 337,622 reconsolidation firings. L195: "dive events ... consistent with brief BKT phase-transition attempts" (interpretation). L214: tau_PLM = R0(K_BKT) with K_BKT = 2/pi "also canonical".
- status: PREDICTED; live validation of the corrected rule pending as of its date.
- flags: (a) no. (b) no.

## 26. beltrami_coherence_equivalence_theorem.md  (LT-206, date 2026-03-21, "Status: DERIVED")
- threads: 2, 3 weakly. L229 hypothesis H1: "r > r_c ~ 1.528 (above the BKT transition, LT-60)" and L339 "at r = r_c all bonds die (BKT transition)". r_c = 1.528 is the SO(3) value (LT-104 item 637) whereas for S^1 the file set elsewhere r_c = 4 (item 667); here "BKT transition" is used for the CLR bond-death threshold, a different thing from the vortex unbinding at K = 2/pi. L475: "The theorem structure is parallel to the BKT theorem." L391-L393 vortex cores are where the weak-field approximation fails (L454). Derivation uses weak-field expansion |dtheta| << 1 (L101).
- flags: (a) no. (b) no.

## 27. coherence_lattice_deepfake_detection.md  (updated 2026-02-19, "draft", EMPIRICALLY_SUPPORTED)
- threads: 3 (vortex counting on STFT phase fields; applied use only)
- claims: uses plaquette winding of STFT phase as features; BKT diagnostic T_eff/T_BKT = 2<(dtheta)^2>/pi (L112). Results: vortex topology 66 features AUC 0.929, EER 11.8% (L167); inertial + ssllat + SSL + vortex AUC 0.980, EER 5.99% (L182). No simulation of a lattice, no alpha.
- flags: (a) no. (b) no.

### Addendum to entry 3 (coherence_capital_product_theorem.md): pointer check and further items
- Script check (read only, 110c_alpha_gap_closure.py, 611 lines, `experiments/lattice_theory/canon/v4_2026-02-14/`): EXISTS. L38 `ALPHA_PHYS = 1.0 / 137.036`; L224-L228 `R0_target = ALPHA_PHYS ** 0.25 ... K_match = brentq(...)`; L342-L349 `sc_residual(A)`: `K_eff = 1.0/(K_BKT_inv + A*ALPHA_PHYS); return R0_s1(K_eff)**4 - ALPHA_PHYS` and `A_exact = brentq(sc_residual, 0.01, 100.0, xtol=1e-14)`; L363-L368 then prints A_exact against 4 pi, 8 pi/3 and pi^2-1 ("What is A physically?"). CONFIRMED: A_exact is solved for from the measured alpha, and pi^2-1 is a post-hoc match (my own recomputation: 8.8600 needed; pi^2-1 = 8.8696 gives 1/137.055). The same for K_match (item 683). Also exist: `110_effective_coupling_constant_verification.py`, `110b_alpha_gap_investigation.py`, `107_clr_velocity_redistribution_verification.py`, `108_vortex_clr_equilibrium_verification.py`, `80_bkt_clr_interplay_verification.py`, `88_4d_s1_vortex_surface_gas_verification.py`, `153_lt160_variational_k_electron_polaron_verification.py` (not opened). Result files for EXP-LT-114/115/117 NOT FOUND by name under `experiments/lattice_theory/out/` (I listed only entries matching 110/alpha/117/115/114; found alpha_*.png, plaquette_correction_alpha_results.json, running_alpha_*.png, lce_alpha_visualization.html; not opened).
- The ledger in this file stops at item 929 (LT-169, L4008-L4020); it has no LT-183, LT-214, LT-219, LT-220 items, i.e. nothing about the Debye-Waller closure to 137.032, the BKT noise derivation or the skyrmion genesis.
- Hedgehog items: item 424 (L1701) "Z2 hedgehog charge q_C ... conservation (pi_2(SO(3)) = 0)" DERIVED LT-81; item 502 (L2093) "No hedgehog defects in any d: pi_2(SO(3)) = 0" DERIVED LT-86. (RESTRUCTURED_FOUNDATIONS_v3 L261 and L331 call the proton an "SO(3) hedgehog Skyrmion" EMPIRICAL (LT-218): the homotopy statements here concern pi_2(SO(3)), not the Skyrmion's pi_3, so they are not in direct contradiction, but the two files use the word "hedgehog" differently.)
- Item 399 (L1576): "CLR drives 3D phase transition: K*(r) > K_c for r > r_c^{3D} ~ 4.15 (S^1) ... EMPIRICALLY_SUPPORTED, LT-79 Thm 8.2".
- Item 1923 (L1923): "Phase transition at K_c ~ 0.37 in 4D" (same value as LT-84 verification).

---

# CLOSING SECTIONS

Count: 37 files on the slice list read (22 distinct documents, because six canon v3/v4 pairs plus v3-40/v4-56 are byte-identical). All covered; none unreadable.

## 1. Chronology (dates from headers; many files are undated)

- 2026-02-09 header on coherence_capital_product_theorem.md, but its body is a running ledger of items 1-929 reaching LT-169; the alpha items (681-702, from LT-106) are in the middle of it. Earlier items (LT-84/LT-85, Feb) say charge is "a free parameter" (items 283, 290) and alpha_lattice is a HYPOTHESIS (item 274).
- 2026-02-11 canon v3 folder; 2026-02-12 canon paper 26 (ANALYSIS draft); 2026-02-14 canon v4 folder and index.
- 2026-02-19 deepfake note (applied use of vortex counting). 2026-02-20 LT-83 (3D S^1 x SO(3)); 2026-02-21 LT-84 and LT-86 (4D); 2026-02-22 LT-93; 2026-02-23 LT-104. In these, K_c(4D) is 0.371 (verification, L=3-4), 0.45 (text) and 0.2821 (LT-94 as quoted by LT-104).
- Undated in my slice but referenced by the product ledger: LT-103 (clr_velocity_redistribution) gives v_D^2 = 0.275; LT-105 gives per-bond K* threshold and core death; LT-106 gives alpha = R0(K_BKT)^4 with the six routes, then the screening addendum (A = pi^2 - 1 matched to A_exact = 8.860); LT-153/159/160/167/169 later find the 0.275 specific to uniform K, spectral-pressure and Dirac-sea attempts failed (ARTIFACT_RISK, polaron collapse).
- 2026-03-01 bkt_derivation_1_sqrt_e.md: attempt to derive exponent 1/sqrt e; fails (1.4% off by its own count, A back-solved).
- 2026-03-21 beltrami_coherence_equivalence_theorem (LT-206).
- 2026-04-23/24 canonical_hebbian (apr31 90K-step run, K_total mean 0.345 below K_BKT) and a9_double_prime drafted (v1 falsified by apr34, v2 local-PAS gating).
- 2026-05-08 a9'' v2 "validated" on one 5K-step Living Mind run using threshold 0.55, not R0(K_BKT).
- 2026-06-20 (as recorded in RESTRUCTURED_FOUNDATIONS_v3.md L318-L319): LT-214 downgraded PROVED -> HYPOTHESIS; "CLR self-tuning to 2/pi is REFUTED"; K_BKT = 2/pi reclassified IMPORTED; R0 erratum 0.2975 -> 0.30320. The v3 foundations document is the latest in my slice and gives the status of alpha as: skeleton R0^4 = 1/118.3 ESTABLISHED, endpoint 1/137.032 (29 ppm) via a Debye-Waller form with n = 1/sqrt e "ESTABLISHED form", shell scale ASPIRATIONAL, 1.5 ppb within-scheme only.

## 2. Strongest positive evidence in my slice

(i) alpha chain is a derivation and not a fit:
- RESTRUCTURED_FOUNDATIONS_v3.md L322: R0(K_BKT)^4 = 1/118.3 is "exact given R0, z"; I confirmed R0(2/pi) = 0.303202 and 1/R0^4 = 118.32 by direct Bessel evaluation. L325: "feeder identities cos_eff = 2/3, G_diff = 1/z, base = pi/z, sigma^2 = 1/2" tagged ESTABLISHED (proofs not in my slice).
- 3d_geometry_selection_theorem.md Pillar A (L91-L114): z >= 4 for bipartite spanning 3D lattices with 2 sites per cell is DERIVED, so the exponent 4 is not free once those three structural assumptions are granted.
- coherence_capital_product_theorem.md item 697 (L3068): K_BKT(diamond) = K_BKT(square) = 2/pi by stiffness projection (DERIVED).
- coherence_capital_product_theorem.md items 681-682 (L2988-L2993): six candidate definitions compared at K_BKT; the choice of R0^4 was made on a stated comparison, not hidden.
(No step in my slice derives the 1/sqrt e exponent or the shell scale; see 3.)

(ii) coupling rule holding or stabilising a vortex:
- coherence_capital_product_theorem.md L2883 and clr_velocity_redistribution_theorem.md L89: with K set by the CLR formula, core K is suppressed (1.72 vs 3.02) yet nonzero; "phase winding is irreducible" (a statement, HYPOTHESIS, L2908).
- a9_double_prime_topological_noise_unification.md L316-L328: with the topological noise term switched on, a Living Mind 5K-step run did not diverge while six runs without it did; NPD held at 9. This is a statement about the organism, not a vortex lifetime.
- coherence_capital_product_theorem.md item 352 / 00_CANON_INDEX L116: when K and phases both evolve, K -> 4.38 and vortex density 0.307 -> 0 (the vortices are removed, not held). I list this under negative below.

## 3. Strongest negative evidence in my slice

(i) alpha chain:
- bkt_derivation_1_sqrt_e.md L11, L122-L132, L182, L190: exponent 1/sqrt e "empirically found"; derivation attempt back-solves A = 0.2086 and matches 2/pi^2 by eye; admits "not exactly 1/sqrt e"; still open.
- coherence_capital_product_theorem.md L2988-L2993 (Route D picked as "closest" of six to the target), L2998-L3003 (K_match back-solved), L3078 and the script `experiments/lattice_theory/canon/v4_2026-02-14/110c_alpha_gap_closure.py` L342-L349 (A_exact solved from alpha = 1/137.036 by brentq, then compared to pi^2 - 1 post hoc; pi^2-1 gives 1/137.055, not 137.036). Item 698/702 labels: HYPOTHESIS.
- RESTRUCTURED_FOUNDATIONS_v3.md L323: shell scale "PROVEN not derivable"; L324 "c is an EFT matching coefficient, proven not scheme-independent"; the scheme-free value is 29 ppm, "static gives wrong 143"; L318: K_BKT = 2/pi IMPORTED; L399-L401 "Never lead with 1.5 ppb".
- coupled_clr_ordering_hierarchy.md L493-L497: 2D "K_BKT ~ 1.12" recorded next to the 2/pi used in alpha, unreconciled.
- coherence_capital_product_theorem.md items 283/290: charge/alpha "a free parameter", HYPOTHESIS (earlier statement).

(ii) coupling rule stabilising a vortex:
- coherence_capital_product_theorem.md L2928, L3978: 48.2% of all bonds and 70% of core bonds dead at r_BKT; electron back-reaction collapses K onto ~22% of bonds ("POLARON COLLAPSE"), zero bonds revived (0/950); L3833 "The lattice does not percolate at the physical CLR equilibrium"; L4008 v_D^2 depends 22.7x on K choice.
- coherence_capital_product_theorem.md item 352 (L1485): CLR with free phases annihilates vortices.
- RESTRUCTURED_FOUNDATIONS_v3.md L318 and L286-L289: "seeded-vortex 2D sim -> flat K-profile"; 2D point vortices annihilate in ~1000 CLR steps.
- 108_fermionic ... L711: vortex "thermodynamic stability ... has not been" computed. 

## 4. Claims in my slice with no supporting run, proof or file found

- "Electron = vortex + frame structural uniqueness DERIVED" (product ledger item 337): a verbal 5-step selection argument; no electron simulation.
- "Learning = confinement" DERIVED (item 351, LT-75 Thm 7.1): the supporting dynamic run is item 352, which shows vortices removed.
- a9'' "K_BKT = 2/pi is operative ... the substrate's actual self-regulation point" (L335-L345): no K measurement shown; run used 0.55 (L351).
- a9'' training log `lattice_engine/out/canonical_coevolution_a9pp/training.log`: NOT FOUND under CL/lattice_engine/out (possibly on the archive volume).
- finite_size_scaling_from_coherence.md: all C_eq entries "TBD"; the claimed scaling not tested.
- 4d_s1: "Binder cumulants for L = 4, 6, 8, 12 place K_c in [0.44, 0.46]" (L482-L484) vs the verification table which only used L = 4 and found 0.371.
- LT-93 "known ~0.37" for K_c^phi (L844): the only source of 0.37 is LT-84's own L=4 run, so "known" is circular.
- canonical_hebbian: "Proof" of intra/bridge split is a "by definition ... generically" argument; live validation "pending".
- E_loop/length = -z log R0 and E_vortex = -z log R0 (3d_geometry L205, d_dim_geometry Sec 7.1): quoted from LT-79 / LT-78 and then "verified" by evaluating the same formula; no loop simulated.
- 22_hydrodynamic ... Outcome 2 (persistent vortex pairs) is a listed possibility; no run shows it.

## 5. Later files contradicting earlier ones (pair by pair)

1. RESTRUCTURED_FOUNDATIONS_v3.md L318 (self-tuning to 2/pi REFUTED, K_BKT IMPORTED) vs its own L381 (Part 4.2 row "self-organized BKT (LT-214) ... newly output") vs 00_CANON_INDEX / product ledger claims that learning/CLR derives confinement at K_BKT (items 351, 695).
2. coherence_capital_product_theorem.md items 283/290 (alpha/charge is a free parameter; Feb) vs items 695/702 (alpha is "not a free parameter"; LT-106) vs RESTRUCTURED_v3 L153 (alpha derived: skeleton ESTABLISHED + endpoint).
3. LT-103 (v_D^2 = 0.275 -> g > 2; clr_velocity_redistribution_theorem.md L58-L65) vs LT-153 (0.275 is "specific to uniform K=1") and LT-169 (0.01255 at CLR per-bond), both recorded in coherence_capital_product_theorem.md L3833, L4008. Inside LT-103 itself the gamma=0 control appears as |grad f|^2 = 0.292 (L30) and 0.201 (L74).
4. LT-84 text (K_c(4D) ~ 0.45, L369) vs LT-84 verification (0.371, L922) vs LT-104 (0.2821, L494, from LT-94). LT-93/86 inherit 0.37 as "known".
5. LT-75 (K_BKT = 2/pi, r_BKT = 4.20) vs LT-104 (K_BKT ~ 1.12 in 2D).
6. coherence_capital_product_theorem.md item 681 (Route D alpha ratio 1.158 above 1/137 at K_BKT) vs item 694 (4.1% below at r_BKT): resolved by item 696 (r_BKT 4.18 -> 4.1993).
7. r_c "BKT" value: beltrami L229/L339 uses r_c = 1.528 (the SO(3) value) as "above the BKT transition"; LT-105 and product ledger use r_c = 4 / r_BKT = 4.2 for S^1.
8. R0(K_BKT): 0.2975 (old) vs 0.30320 (corrected 2026-06-20); a9'' file quotes both "0.30" and "0.297" (L110, L351) and the engine hardcodes 0.297485 (a9.rs:325, parallel.rs:5301, per RESTRUCTURED L319) while running with 0.55 (L351).

## 6. Files not read fully / cut short

- coherence_capital_product_theorem.md (343 KB, 4109 lines) was read by grep for thread words and by direct reading of items 345-353, 379-387, 651-703 (L2838-L3100), 893, 927 and the header and tail. Not read: the roughly 500 other items (frame quantization, Furry, NPD, honeycomb Dirac, Schwinger gap g-2 chain L3100-L3830 except hits). Schwinger-chain items matching "alpha" are about g-2 and use alpha = 1/137 as input (e.g. L3418 "uses the physical coupling alpha = 1/137"), not derive it.
- 22_hydrodynamic_bridge_theorem.md (2157 lines) and 17_ns_bridge: thread words only; fluid vorticity, no thread content seen.
- 26_coherence_capital_continuum_limit (v4, 1608 lines): thread words and the status remark; Prop 5.9-5.11 not read in full.
- 4d_* and cross_sector_* files: read header, claim, thread-word hits and the verification table; theorem proofs not read.
- beltrami (508 lines) and coupled_clr (666 lines): hits only.
- No file was unreadable.

## 7. Pointers out of my slice (check against other readers' lists)

- alpha chain: `papers/current/lattice_theory/alpha_137_derivation_master.md`, `alpha_complete_derivation.md`, `alpha_first_principles_summary.md`, `alpha_minimal_derivation.md`, `alpha_one_page_summary.md` (exist; ls only); `papers/core/paper.tex` (cited for the alpha paper); LT-106, LT-186, LT-199 (Debye-Waller closure, 137.032); LT-214 (self-tuning, downgraded 2026-06-20); LT-219 (BKT noise derived); LT-220 (genesis spontaneous Skyrmion; clean L=48 diamond; `lattice_engine/src/bin/genesis.rs`); LT-196/197 (nucleation); LT-218 (proton hedgehog).
- scripts: `experiments/lattice_theory/canon/v4_2026-02-14/110_effective_coupling_constant_verification.py`, `110b_alpha_gap_investigation.py`, `110c_alpha_gap_closure.py` (opened in part), `107_clr_velocity_redistribution_verification.py`, `108_vortex_clr_equilibrium_verification.py`, `80_bkt_clr_interplay_verification.py` (the "CLR-driven vortex annihilation" run), `153_lt160_variational_k_electron_polaron_verification.py`, `161_lt169...`.
- results: `experiments/lattice_theory/out/plaquette_correction_alpha_results.json`, `running_alpha_*.png`, `alpha_vacuum_polarization.png`; EXP-LT-114/115/117 result files not located.
- papers named: `vortex_clr_equilibrium_theorem.md` (LT-105), `bkt_clr_interplay_theorem.md` (LT-75), `2d_vortex_physics_bkt_theorem.md` (LT-73), `emergent_dirac_vortex_core.md` (LT-76, negative result), `3d_loop_gas_polyakov_dasgupta_halperin.md` (LT-79), `effective_coupling_constant` paper (LT-106), LT-94 (K_c(4D) = 0.2821), LT-153/159/159B/160/167/169 (supplementals), LT-183 (vortex ring g-2), `winding_law_formal.md`.
- Living Mind side: `lattice_engine/docs/canon/LM-23_a9pp_topological_noise.md` (exists, VALIDATED), `lattice_engine/src/a9.rs:289-329`, `parallel.rs:5034-5042` and :5036 (r0_bkt = 0.55), `scripts/launch_canonical_coevolution_a9pp.sh` (exists), `journal/2026-05-08-a9pp-resolution-physics-load-bearing.md` (not checked), `scripts/launch_apr31_canonical_celig.sh` (exists).
- LT-214 and K_bulk ~ 16/pi^2: RESTRUCTURED_v3 L318 refers to "foundation §3, §8" for the refutation; these were not in my slice.
