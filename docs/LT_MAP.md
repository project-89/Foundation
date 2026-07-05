# LT MAP — condensed index of every theorem-registry entry (LT-01..221)

*Auto-extracted from `research_registry/theorem_registry.yaml` (189 entries) 2026-06-20.*
*`Summary` = the registry's own title + first key-claim/note (faithful, not re-summarized).*
*`claim_label` is the REGISTRY's label — several overclaim vs honest status (see `docs/LT_1_20_REVIEW.md`).*

**189 entries** · migrated to `foundation/`: **15** (✓ full / ◐ partial) · refuted: **1**.
*(Status column refreshed 2026-07-05 against the 81-node registry — adds the free-energy/EP theorem layer
(FiniteTempEP · KKT · ChannelCapacity · GroundedLaplacian) + the Edge-Law statics (BandEdge) + the EP-vehicle
and edge-memory VERDICTS. Prior refresh 2026-06-24: R₀-value / ascent-law / Kuramoto-Flow + LT-18/15/57.)*

Migration legend: **✓** Lean-proven in foundation/ · **◐** partially migrated · **✗** refuted/recorded · **—** not yet migrated.

## Migrated / recorded so far

| LT | | Foundation status |
|---|---|---|
| **LT-01** | ◐ | capital ALGEBRA proven (Capital.lean); the ascent law itself now genuinely proven for the gradient-flow regime (see LT-02) — canon Thm 7.1 found CIRCULAR, replaced |
| **LT-02** | ◐ | pure-math core proven, UNCONDITIONAL: gradient-flow descent (Ascent.lean) + LaSalle attractor (LaSalle.lean) + Kuramoto energy/gradient (Kuramoto.lean) + global Flow → `kuramoto_converges_to_PLMs` (KuramotoFlow*.lean); driven/amplitude-conditional dynamics carried. **+2026-07-05: E1 STATE-half (GroundedLaplacian.lean) — clamped Kuramoto Hessian = grounded weighted Laplacian, PD under coherent weights (`grounded_quadform_posDef`, `kuramoto_coherent_critical_strict`); τ*-coherence IS the O(E) PD certificate. Trajectory half (REACHING a coherent min) OPEN by name [KERNEL / open].** |
| **LT-15** | ◐ | fingerprint kernel proven (ModeMap.lean): Thm 3.3 Lipschitz + Cor 8.2/8.3 invariances; Thm 3.2 = named WEYL GAP (mathlib lacks Weyl/Courant–Fischer); M_m parts ride LT-14 |
| **LT-18** | ◐ | finite-ensemble Gibbs core proven (GibbsEntropy.lean): fluctuation identity d⟨u⟩/dβ=Var, Var≥0, dS_G/dβ=−β·Var≤0; continuum T^N + §6 + §7 KL carried |
| **LT-21** | ◐ | CLR bulk gradient-flow proven (CLR.lean); score-identity form not. **+2026-07-05: FiniteTempEP.lean — "gradient descent via entropy and free energy" is a KERNEL theorem (`∂_K⟨L⟩_free = −∂_λ\|₀⟨∂_K u⟩_nudged`; covariance face = LT-21 score identity with task cost) [KERNEL]** |
| **LT-57** | ◐ | dictionary core proven (EntropySpectrum.lean): m=−log C (Thm 3.1), C=e^{−m}, χ=1−C²−C/β, ZPE=∫₀^β(1−C), I₁>0; Iₙ recursion / full bijection / Third-Law limits carried |
| **LT-60** | ✓ | von Mises R₀=I₁/I₀ + d/dK log I₀=R₀ proven (Bessel.lean) + kernel VALUE bound R₀(2/π)∈(0.3031,0.3033) (R0Interval.lean) |
| **LT-64** | ◐ | **2026-07-05: information-face core proven (ChannelCapacity.lean) — `C = −log I₀+βR₀ = log2π−S_vM = zpe−β(1−R₀)`; `dC/dβ = βχ>0` [KERNEL] (kernel-REFUTES LT-78 Cor 9.2); at the CLR fixed point V/η = capacity − cost. Registry LT-64 also carries a 7/7-drift + wrong-asymptote erratum (2026-06-24 Shannon survey)** |
| **LT-80** | ✓ | Clifford {σx,σy}=0 g=2 root proven (Dirac.lean) |
| **LT-82** | ◐ | diamond simplex geometry proven (Diamond.lean) + z≥4 floor & tetrahedron-spans (BravaisBound.lean); dynamical emergence NOT (keystone) |
| **LT-85** | ◐ | z≥d+1 Bravais floor + tightness (BravaisBound.lean) + codim-2 point/line/surface ladder (CodimTwo.lean) + simplex equiangularity (Simplex.lean); dynamical d-selection not |
| **LT-89** | ✓ | chiral grading {Γ,H}=0 proven (Dirac.lean) |
| **LT-106** | ◐ | α skeleton 1/R₀⁴∈(118.1,118.6) kernel bound (R0Interval.lean `inv_R0_pow4_skeleton`) |
| **LT-174** | ◐ | Fiedler Σ S=0 budget-neutrality proven (Fiedler.lean) |
| **LT-187** | ◐ | α read-out 137.032 numeric cert (certs/alpha_readout, wired into ci/check.sh); the measured 137.036 needs the open VP coefficient |
| **LT-214** | ✗ | REFUTED (single-λ self-tuning); downgraded in registry + certs. **+2026-07-05: the pinning STATICS re-derived kernel-side as the EDGE LAW (BandEdge.lean `band_edge_is_KBKT`/`band_edge_D_high` — hot edge R₀(K/D)=τ* ⟺ β=2/π [KERNEL]; KKT.lean `kkt_stationarity_1d`/`gibbs_kkt_stationarity` [KERNEL]; repel cert +0.1192≠0 [CERT] ⇒ BOUNDARY optimum μ=+0.1192η>0). CONDITIONAL/DERIVED statics (dynamics half T-PD open); 2/π stays IMPORTED; carries [H-STIFF]. Docs: EDGE_LAW_PINNING_2026-07-04.md** |

## Week of 2026-07-04/05 — kernel nodes + VERDICTS (not LT-indexed; one-line honest tiers)

| item | tier | one-line status |
|---|---|---|
| **BandEdge.lean** | KERNEL | hot-edge identity `R₀(K/D)=τ* ⟺ K/D=2/π` + `D_high=πK/2` via R₀ injectivity; `tau_star_coherent_pos` gives cos>0 (the PD-sign for GroundedLaplacian). #print axioms = blessed three. |
| **KKT.lean** | KERNEL | 1-D inequality-KKT w/ complementary slackness (`kkt_stationarity_1d`) + Gibbs instantiation (`gibbs_kkt_stationarity`, score-identity form). Inequality-KKT verified ABSENT from mathlib → upstream item. |
| **FiniteTempEP.lean** | KERNEL | Gap-2 CLOSED: `∂_K⟨L⟩_free = −∂_λ\|₀⟨∂_K u⟩_nudged` — "gradient descent via entropy and free energy" is a kernel theorem; covariance face = LT-21 score identity + task cost. |
| **ChannelCapacity.lean** | KERNEL | information face `C=−log I₀+βR₀`; `dC/dβ=βχ>0` (refutes LT-78 Cor 9.2); V/η = capacity − cost at the CLR fixed point. |
| **GroundedLaplacian.lean** | KERNEL / open | E1 STATE-half: clamped Kuramoto Hessian PD under coherent weights (`grounded_quadform_posDef`); τ*-coherence = O(E) PD cert. Trajectory half OPEN. |
| **Edge Law statics** | DERIVED (conditional) | composition of the three above → operating point is a BOUNDARY optimum on the BKT line, μ>0; `paper.tex:763` is the same law. Dynamics half (T-PD convergence) FRONTIER. `EDGE_LAW_PINNING_2026-07-04.md`. |
| **EP-vehicle verdict** | EMPIRICAL (prereg NEGATIVE) | BRANCH 4: EP UNDERPERFORMS on the recurrent vehicle (held-out 0.637 < BPTT-oracle 0.720 ≫ zo 0.205); equilibrium theorem CONFIRMED (cos(ĝ_EP,implicit)=1.0), deficit CARRY-LOCALIZED to backprop-through-time. `EP_VEHICLE_VERDICT_2026-07-04.md`. |
| **Stochastic-estimator cert** | PROVEN-PAPER + cert | LSI→mixing→certified thermal-average estimator (9/9 PASS); FINDING: LT-18 §7.3 LSI constant FALSE globally (repaired local Bakry-Émery). `STOCHASTIC_ESTIMATOR_CERT_2026-07-04.md`, `certs/langevin_estimator`. |
| **Harmonic-sector nulls** | EMPIRICAL (NULL) | ω-restored vehicle NULL-by-CHAOS on generic/spin-glass coupling; basin-credit-T NULL; harmonic memory does NOT form on generic coupling. Critical-regime limit cycles OPEN. `HARMONIC_SECTOR_FRONTIER_2026-07-04.md`. |
| **Bridge test** | EMPIRICAL (REFUTED-w-redirect) | cross-block gradient IS the adjoint = BACKPROP (cos=1.0); no-backprop conjecture refuted; real carry memory = discrete basin flip (π₀), not smooth π₁ holonomy. `BRIDGE_TEST_2026-07-04.md` / `TOPOLOGICAL_ELIGIBILITY_TRACE_2026-07-04.md`. |
| **Edge-memory Column A** | EMPIRICAL (CONFIRMED, v2) | v2 pre-registered: algebraic memory in a marginal critical (QLRO) phase on the 2D-XY reference; instrument bidirectionally calibrated; v1 NULL was instrument artifact; the durable-vs-differentiable tension is NOT a law. `EDGE_MEMORY_V2_VERDICT_2026-07-05.md`. |
| **Edge-memory Column B** | frozen JUMP-ELSEWHERE + SUGGESTED | β=2/π is disordered BULK (bare-wall un-vindicated); per-L crossings β*(L)→1.08–1.21 onto β_c≈1.12 with β·Υ̃(1.12)≈2/π ⇒ universal jump at the true edge SUGGESTED; v3 helicity pending. |
| **[H-STIFF]** | HYPOTHESIS (link L1) | frozen-PLM local K_eff = vortex-free-energy stiffness up to O(x); plausibly ~1% cold, fails O(1) hot/frozen-J. `L1_STIFFNESS_SCOPING_2026-07-05.md`, `ALPHA_2PI_ROLE_AUDIT_2026-07-05.md`. |

## Full index (all 189, sorted by number)

| LT | mig | registry label | Summary (title — registry detail) |
|---|---|---|---|
| LT-01 | ◐ | PROVED | **Coherence Capital Product Theorem (master chain)** |
| LT-02 | ◐ | PROVED | **Coherence-Energy-Matter Pure Math Foundation** |
| LT-03 | — | PROVED | **Spectral Constants Derivation** |
| LT-04 | — | PROVED | **NPD Spectral Theorem** |
| LT-05 | — | PROVED | **NPD Growth Rate Bounds** |
| LT-06 | — | PROVED | **Deep NPD Theorem** |
| LT-07 | — | PROVED | **A9 Formal Closure** |
| LT-08 | — | PROVED | **A9 Internal Degree Generation** |
| LT-09 | — | EMPIRICALLY_SUPPORTED | **Type 1 Closures** — Working closure packet with mixed rigor levels; contains proved components plus explicit proof sketches. |
| LT-10 | — | EMPIRICALLY_SUPPORTED | **Winding Law Empirical Closure** |
| LT-11 | — | EMPIRICALLY_SUPPORTED | **Winding Law Formal** — Packet remains conditional with theorem-level statements backed by proof sketches and empirical closure tests. |
| LT-12 | — | PROVED | **Bloom/Doom Bridge** |
| LT-13 | — | PROVED | **Tightening Supplement** |
| LT-14 | — | PROVED | **Universal PLM Manifold** |
| LT-15 | ◐ | PROVED | **Mode Extraction Theorem** |
| LT-16 | — | PROVED | **Continuum Limit Theorem** |
| LT-17 | — | PROVED | **Navier-Stokes Bridge Theorem** |
| LT-18 | ◐ | PROVED | **Entropy Bridge Theorem** |
| LT-19 | — | EMPIRICALLY_SUPPORTED | **SE3 Coherence Field Theory** |
| LT-20 | — | PROVED | **Platonic Canon Rigorous Supplement** |
| LT-21 | ◐ | PROVED | **Coherent Learning Rule (CLR Formal Derivation)** — Canon Paper 21. Subsumes clr_two_timescale_formalization.md — all 5 proof obligations completed. |
| LT-22 | — | EMPIRICALLY_SUPPORTED | **WordMind Plan-Question Thermodynamic Equivalence** — Formalizes question pressure fields and plan operators as two phases of one thermodynamic object. |
| LT-23 | — | EMPIRICALLY_SUPPORTED | **WordMind Runtime Contract Invariance** — Proves alignment/age/transient contracts preserve retrieval and planning correctness. |
| LT-24 | — | EMPIRICALLY_SUPPORTED | **Switching Thermodynamics Stability (Montage Prevention)** — Formal stability conditions for plan switching with margin/cooldown/stability gates. |
| LT-25 | — | EMPIRICALLY_SUPPORTED | **Global-Local Legality Composition for L0/L1 Control** — Composes I_global policy gates with local legality constraints. |
| LT-26 | — | EMPIRICALLY_SUPPORTED | **L1-Guided CLR Joint Training Formalization** — Language-stack specialization of LT-21 with alpha_learn ownership in joint training. |
| LT-27 | — | EMPIRICALLY_SUPPORTED | **PLM-to-Token Actuation Bridge** — Formal bridge from signature/trajectory targets to token emission under constrained decoding. |
| LT-28 | — | EMPIRICALLY_SUPPORTED | **Continuous Mode-Policy Improvement in WordMind** — Policy-improvement guarantees for continuous alpha mode control. |
| LT-29 | — | EMPIRICALLY_SUPPORTED | **Steering-Index Correctness for Teacher-Forcing vs Generation** — Formalizes T-2/T-1 alignment semantics for controllable actuation. |
| LT-30 | — | EMPIRICALLY_SUPPORTED | **Coherence-Native Tokenizer Objective Soundness** — Formal objective/guarantees for coherence-guided merge operations. |
| LT-31 | — | EMPIRICALLY_SUPPORTED | **Minimal-L0 Sufficiency for L1-First Systems** — Lower-bound style sufficiency conditions on L0 fidelity for L1-driven planning. |
| LT-32 | — | EMPIRICALLY_SUPPORTED | **Predictive-Energy-Constrained CLR Consistency** — Constrained optimization statement for teacher-forced CLR acceptance. |
| LT-33 | — | EMPIRICALLY_SUPPORTED | **Flash Composite-Retrieval Identifiability** — Identifiability/collision bounds for fingerprint+pos+tilt retrieval. |
| LT-34 | — | PROVED | **Electromagnetic Bridge Theorem: Gauge Structure from the Coherence Lattice Continuum Limit** — Derives U(1) gauge structure and Maxwell-type field equations from phase-gradient dynamics in the continuum limit. |
| LT-35 | — | PROVED | **Inertial Kuramoto Extension: Second-Order Dynamics, Energy Dissipation, and Wave Limit** — Extends axiom system from first-order to second-order (inertial) Kuramoto dynamics. |
| LT-36 | — | PROVED | **Non-Abelian Gauge Bridge Theorem: Yang-Mills Structure from SE(3) D-Matrix Coupling** — Derives SO(3) Yang-Mills gauge structure from the SE(3) coherence lattice field theory. |
| LT-37 | — | EMPIRICALLY_SUPPORTED | **Hydrodynamic Bridge Theorem: Euler and Navier-Stokes from the SE(3) Coherence Lattice** — Derives Euler and Navier-Stokes from SE(3) lattice (Axiom 9). Canon paper 22. |
| LT-38 | — | EMPIRICALLY_SUPPORTED | **Gravity Bridge Theorem: General Relativity from the SE(3) Coherence Lattice** — Derives gravitational dynamics from K-field coupling (Axiom 12). Canon paper 23. |
| LT-39 | — | EMPIRICALLY_SUPPORTED | **Lorentz Covariance Bridge: Minkowski Spacetime from the Coherence Lattice** — Derives Lorentz covariance from inertial lattice wave equation. Canon paper 24. |
| LT-40 | — | EMPIRICALLY_SUPPORTED | **Quantum Coherence Lattice Field Theory: Canonical Quantization of the SE(3) Lattice** — Derives quantum field theory from canonical quantization of lattice normal modes. Canon paper 25. |
| LT-41 | — | EMPIRICALLY_SUPPORTED | **Action Scale from the SE(3) Coherence Lattice: Euclidean Path Integral, Topological Quantization, and the Planck Constant** — Constructs Euclidean path integral for lattice and identifies action scale from self-consistency. Canon paper 27 (when promoted; Paper 26 is I_H continuum limit). |
| LT-42 | — | EMPIRICALLY_SUPPORTED | **Multi-Scale CLR Convergence for Hierarchical Assembly** — Derives multi-scale co-translational assembly protocol from CLR + SE(3) + gravity bridge theorems. |
| LT-43 | — | EMPIRICALLY_SUPPORTED | **Frame Quantization on the SE(3) Coherence Lattice: Hilbert Space, Path Integral, and Homotopy Decomposition** — Quantizes frame DOFs R_i ∈ SO(3) via geometric quantization and Euclidean path integral. Canon paper 28. |
| LT-44 | — | EMPIRICALLY_SUPPORTED | **Osterwalder-Schrader Reconstruction: Spin-Statistics and CPT from the SE(3) Coherence Lattice** — Verifies OS axioms (OS0-OS4) for both phase and frame sectors, applies OS reconstruction theorem to obtain Wightman QFT. Canon paper 29. |
| LT-45 | — | EMPIRICALLY_SUPPORTED | **Universal Cover Selection from Lattice Path Integral Completeness** — Three convergent arguments that SU(2) (the universal cover of SO(3)) is selected by the lattice axioms. Canon paper 30. |
| LT-46 | — | EMPIRICALLY_SUPPORTED | **Interaction Vertices and Perturbative Scattering from the SE(3) Coherence Lattice** — Derives interaction vertices, Feynman rules, and tree-level scattering amplitudes from the nonlinear terms in the SE(3) coherence lattice action. Canon paper 31. |
| LT-47 | — | EMPIRICALLY_SUPPORTED | **One-Loop Renormalization of the SE(3) Coherence Lattice phi-4 Theory** — One-loop renormalization closing LT-46 Section 8 conjectures and Section 9 items 1-2. Canon paper 32. |
| LT-48 | — | EMPIRICALLY_SUPPORTED | **Deriving Canonical Commutation Relations from Lattice OS Reconstruction** — CCR derivation from OS reconstruction — three convergent routes. Canon paper 33. |
| LT-49 | — | EMPIRICALLY_SUPPORTED | **Interacting CCR Persistence from Perturbative OS Stability** — Interacting CCR persistence — extends LT-48 zero-postulate result from free to perturbatively interacting theory. Canon paper 34. |
| LT-50 | — | PROVED | **Non-Perturbative CCR via Borel Summability on the Finite Lattice** — Non-perturbative CCR on the finite lattice via Borel summability. Canon paper 35. Upgrades zero-postulate scope from perturbatively interacting to non-perturbatively inte… |
| LT-51 | — | PROVED | **Frame Sector Borel Summability on the Finite Lattice** — Frame sector Borel summability on the finite lattice. Canon paper 36. Extends LT-50 from scalar (S^1) to frame (SO(3)/SU(2)) sector, upgrading zero-postulate scope from s… |
| LT-52 | — | PROVED | **Gauge Sector Borel Summability on the Finite Lattice** — Gauge sector Borel summability on the finite lattice. Canon paper 37. Extends LT-50/LT-51 from matter (scalar + frame) to gauge (Wilson plaquette) sector, upgrading zero-… |
| LT-53 | — | EMPIRICALLY_SUPPORTED | **Necessity of Quantization on the Finite Lattice** — Necessity of quantization on the finite lattice. Canon paper 38. Shows the Gibbs measure on compact T^N FORCES quantization — discrete spectrum, Hilbert space, unique vac… |
| LT-54 | — | PROVED | **Cross-Sector Borel Summability on the Finite Lattice** — Cross-sector Borel summability on the finite lattice. Canon paper 39. Shows the complete coupled SE(3) theory with cross-sector interactions is non-perturbatively Borel s… |
| LT-55 | — | PROVED | **Uniform Borel Summability in the Continuum Limit (d=1)** — Uniform Borel summability in the continuum limit for d=1 (D=2 spacetime). Canon paper 40. Resolves LT-50 §7 item 1. |
| LT-56 | — | EMPIRICALLY_SUPPORTED | **Dynamical Origin of Quantum Structure** — Dynamical origin of quantum structure — synthesis of noise necessity, ergodic convergence, and forced quantization. Canon paper 41. |
| LT-57 | ◐ | PROVED | **Entropy-Spectrum Correspondence on the Coherence Lattice** — Entropy-spectrum correspondence: bijection between entropy-coherence function f(C) and quantum spectrum {lambda_n}. Canon paper 42. |
| LT-58 | — | PROVED | **Frame Sector Entropy-Spectrum Correspondence on the Coherence Lattice** — Frame sector entropy-spectrum correspondence: extends LT-57 to SO(3). Canon paper 43. |
| LT-59 | — | PROVED | **Spectral Heat Equation and CLR Thermostat on the Coherence Lattice** — Spectral heat equation: coupling K as spectral time. Canon paper 44. |
| LT-60 | ✓ | PROVED | **CLR-Spectral Observable Bridge on the Coherence Lattice** — CLR-spectral observable bridge: connects spectrum to physical observables. Canon paper 45. |
| LT-61 | — | PROVED | **Abelian vs Non-Abelian CLR Phase Structure** — Abelian vs non-abelian CLR phase structure: subcritical bifurcation is non-abelian phenomenon. Canon paper 46. |
| LT-62 | — | PROVED | **Weyl Denominator Origin of Subcritical Bifurcation** — Weyl denominator origin of subcritical bifurcation: structural explanation for LT-60/61. Canon paper 47. |
| LT-63 | — | PROVED | **Gauge Sector CLR Phase Diagram** — Gauge sector CLR phase diagram: Wilson action on SO(3) link variables. Canon paper 48. |
| LT-64 | — | PROVED | **Information-Theoretic Bridge Theorem** — Information-theoretic bridge: von Mises channel capacity = E₀ + βC. Major cross-field result. |
| LT-65 | — | PROVED | **Compactness-Coding Correspondence Theorem** — Proves LT-64 identity is a CONSEQUENCE of compactness, not an independent phenomenon. |
| LT-66 | — | PROVED | **Compact-Noncompact Interface Theorem** — Six interface laws governing compact oscillators ↔ non-compact substrate interaction. |
| LT-67 | — | PROVED | **CLR Potential Theory and Information-Theoretic Barriers** — Exact CLR potential in Bessel terms: S¹ V = η[-log I₀ + K²/r], SO(3) V = η[-log a₀ + K²/r]. |
| LT-68 | — | PROVED | **Entanglement Entropy and Spectral Entropy from the Coherence Lattice** — Bessel spectral distribution p_n = I_n(K)/e^K with Shannon entropy H_spec = K - e^{-K} Σ I_n log I_n. |
| LT-69 | — | PROVED | **Quantum Electromagnetic Bridge Theorem** — Quantized photon bridge from the coherence lattice with massless dispersion and Ward-identity structure. |
| LT-70 | — | EMPIRICALLY_SUPPORTED | **Electron-Photon Coupling Theorem from SE(3) Cross-Sector Interaction** — Establishes quartic seagull coupling structure and cross-sector interaction constraints. |
| LT-71 | — | PROVED | **Furry Theorem and Trilinear Vertex Obstruction** — Proves Z2 charge-conjugation obstruction for odd-photon correlators in the bulk cos-coupled theory. |
| LT-72 | — | EMPIRICALLY_SUPPORTED | **Vortex Topology and Dynamical Origin of Charge** — Introduces winding-sector mechanism for effective charge and trilinear activation at topological defects. |
| LT-73 | — | EMPIRICALLY_SUPPORTED | **2D Vortex Physics, BKT Transition, and Vector-Photon Boundary** — Promotes key LT-72 vortex-confinement claims with 2D BKT-focused derivations and numerical support. |
| LT-74 | — | PROVED | **WvdM Bridge Closure and Scalar-QED Boundary** — Consolidates bridge-table closure and formal scalar-QED boundary statements for the square-lattice branch. |
| LT-75 | — | EMPIRICALLY_SUPPORTED | **BKT-CLR Interplay Theorem** — Characterizes CLR phase structure relative to BKT thresholds with empirical phase-diagram support. |
| LT-76 | — | PROVED | **Emergent Dirac Structure at Vortex Cores (Negative Result)** — Negative-result theorem: square-lattice vortex-core branch does not produce Dirac cones. |
| LT-77 | — | PROVED | **Honeycomb Dirac Propagator Theorem** — Shows emergent Dirac propagator on honeycomb geometry with symmetry constraints preserved. |
| LT-78 | — | EMPIRICALLY_SUPPORTED | **Coulomb Gas Duality, Bessel String Tension, and Schwinger Model Correspondence** — Jacobi-Anger dual partition function: Z = Sum_{div n = 0} Prod I_{n_b}(K) — exact transformation. |
| LT-79 | — | EMPIRICALLY_SUPPORTED | **3D Vortex Loop Gas, Polyakov Confinement, and Dasgupta-Halperin Duality** — 3D Jacobi-Anger dual: Z = Sum_{div n=0} Prod I_{n_b}(K) on L^3 cubic lattice with 3L^3 bonds. |
| LT-80 | ✓ | EMPIRICALLY_SUPPORTED | **g = 2 Prediction from Honeycomb Coherence Lattice QED** — g = 2 from Clifford algebra of sublattice pseudospin (Thm 3.1) |
| LT-81 | — | EMPIRICALLY_SUPPORTED | **3D SO(3) Frame Sector, Z₂ Vortex Loop Gas, and Wegner Duality** — 3D SO(3) frame sector promotion: pi_1(SO(3))=Z_2 gives Z_2 vortex loops (not Z-valued). Canon paper 81. |
| LT-82 | ◐ | PROVED | **3D Geometry Selection — Why the Diamond Emerges** — 3D extension of LT-81 geometry selection. Canon paper 82. |
| LT-83 | — | EMPIRICALLY_SUPPORTED | **Cross-Sector 3D Analysis: Coupled Phase-Frame (S^1 x SO(3)) Lattice** — Cross-sector 3D unification of S^1 phase and SO(3) frame sectors. Canon paper 83. |
| LT-84 | — | EMPIRICALLY_SUPPORTED | **4D S¹ Vortex Surface Gas on the 4-Torus** — 4D phase sector: hypercubic lattice, 8 neighbors, vortex loops → 2D closed surfaces. Canon paper 84. |
| LT-85 | ◐ | PROVED | **d-Dimensional Geometry Selection — The Simplex Diamond Hierarchy** — Generalizes LT-81 (2D honeycomb) and LT-82 (3D diamond) to arbitrary dimension d. Canon paper 85. |
| LT-86 | — | EMPIRICALLY_SUPPORTED | **4D SO(3) Frame Sector, Z_2 Vortex Surfaces, and Self-Dual Wegner Duality** — Promotes SO(3) frame sector from 3D (LT-81) to 4D. Canon paper 86. |
| LT-87 | — | PROVED | **Weyl-Diamond Bridge — Geometry Selection Implies Gauge Group Selection** — Connects d-diamond geometry selection (LT-85) to Weyl denominator bifurcation (LT-62). Canon paper 87. |
| LT-88 | — | EMPIRICALLY_SUPPORTED | **Dimensional Reduction Tower — d-Diamond to (d-1)-Diamond Under Compactification** — PLANNED. The (d+1)-diamond projected/compactified onto d dimensions should yield the d-diamond. |
| LT-89 | ✓ | EMPIRICALLY_SUPPORTED | **d-Dimensional Dirac Equation on the d-Diamond** — COMPLETE. 8/8 PASS. Generalizes LT-77 (honeycomb Dirac) and LT-80 (g=2) to arbitrary d. |
| LT-90 | — | EMPIRICALLY_SUPPORTED | **Information-Theoretic Complexity Selection Formalization** — PLANNED. Uses LT-64 (information-theoretic bridge) to formalize why complexity selects min-z. |
| LT-91 | — | EMPIRICALLY_SUPPORTED | **Renormalization on the d-Diamond** — PLANNED. Extends LT-47 (one-loop renormalization) to the d-diamond lattice. |
| LT-92 | — | EMPIRICALLY_SUPPORTED | **d-Diamond Winding Number and Topological Invariants** — PLANNED. Connects LT-85 winding number ±1 on nodal manifold to LT-10/LT-11 winding law. |
| LT-93 | — | EMPIRICALLY_SUPPORTED | **4D Cross-Sector Coupled Phase-Frame Lattice on the 4-Torus** — Promotes cross-sector coupling from 3D (LT-83) to 4D. Canon paper 87. |
| LT-94 | — | EMPIRICALLY_SUPPORTED | **Critical Coupling Near-Degeneracy — Finite-Size Scaling of K_c^phi vs K_c^F at d=4** — Finite-size scaling comparison of K_c^phi (4D XY) vs K_c^F (4D SO(3)). Canon paper 88. |
| LT-95 | — | EMPIRICALLY_SUPPORTED | **Vertex Structure and Geometric Origin of g<2 on the d-Diamond** — Original hypothesis REFUTED: vector photon promotion does NOT flip F_2 sign. |
| LT-96 | — | EMPIRICALLY_SUPPORTED | **CLR to Reynolds-Stress Closure for Channel Flow** — Derives channel Reynolds-stress diagonal closure directly from NS-CLR state variables (K-field and fluctuation gradients), avoiding profile-fit coefficients. |
| LT-97 | — | EMPIRICALLY_SUPPORTED | **Dirac Velocity Renormalization on the d-Diamond** — One-loop self-energy Σ(p) renormalizes Dirac velocity v_D on the d-diamond. |
| LT-98 | — | EMPIRICALLY_SUPPORTED | **Spin-Orbit Coupling and 4-Component Dirac Equation on the 3-Diamond** — Bond-direction SO coupling D^{1/2}_j(alpha) = cos(alpha/2)I + i sin(alpha/2)(delta_hat_j . sigma) on the 3-diamond. |
| LT-99 | — | EMPIRICALLY_SUPPORTED | **Mixed-Phase Regime and Cooperative Ordering in the Coupled S^1 x SO(3) Lattice at d=4** — Maps (K, lambda) phase diagram of the coupled S^1 x SO(3) lattice at d=4 along symmetric line K_phi = K_F = K. |
| LT-100 | — | EMPIRICALLY_SUPPORTED | **X-Point Valley Structure and Semi-Dirac Crossing on the 3-Diamond** — At X=2pi(1,0,0), f(X+q) = -q_x - (i/4)q_yq_z: semi-Dirac point, exponents (1,2,2). |
| LT-101 | — | EMPIRICALLY_SUPPORTED | **Valley Clifford Algebra at Generic Nodal Line Points on the 3-Diamond** — At generic nodal line point k0 = 2pi(1,0,0) + (0,0,pi/4), valley construction (k0, -k0) in sublattice x valley space. |
| LT-102 | — | EMPIRICALLY_SUPPORTED | **Coupled CLR Dynamics, Coherence Ordering Hierarchy, and the Mixed-Phase Learning Regime** — Ordering hierarchy K_c^{S^1} < K_c^{SO(3)} from Weyl denominator mechanism: Bessel ratios I_1/I_0 vs (I_1-I_2)/(I_0-I_1) have different fixed-point structures. |
| LT-103 | — | EMPIRICALLY_SUPPORTED | **CLR Velocity Redistribution on the Vortex-Dressed 3-Diamond** — Resolves the static-K assumption that forced g < 2 in LT-80 through LT-102. |
| LT-105 | — | EMPIRICALLY_SUPPORTED | **Vortex CLR Equilibrium from BKT Thermodynamics** — BRANCH 2 of post-LT-103 g-factor program. |
| LT-106 | ◐ | EMPIRICALLY_SUPPORTED | **Effective Coupling Constant and Vortex Propagator** — BRANCH 4 of post-LT-103 g-factor program. |
| LT-107 | — | EMPIRICALLY_SUPPORTED | **Quantitative Anomalous Magnetic Moment from Vortex-Modified Vertex** — BRANCH 1 of post-LT-103 g-factor program — THE HOLY GRAIL. |
| LT-108 | — | PLANNED | **X-Point Vortex on the Living Lattice** — BRANCH 3 of post-LT-103 g-factor program. |
| LT-109 | — | EMPIRICALLY_SUPPORTED | **Excitation Spectrum and S₄ Symmetry Classification on the 3-Diamond** — Phase-frame decoupling EXACT at quadratic order: cross-coupling λ only renormalizes stiffnesses. |
| LT-110 | — | EMPIRICALLY_SUPPORTED | **Frequency-Dependent Vortex Screening and the Physical Vertex Propagator** — Replaces static Debye mass with frequency-dependent self-energy Pi(Omega) = m_D^2 * Omega_c^2 / (Omega^2 + Omega_c^2). |
| LT-111 | — | EMPIRICALLY_SUPPORTED | **Running Velocity Vertex Integral** — Running v_D(q) = v_IR^2 + (v_UV^2-v_IR^2)*q^2/(q^2+q_c^2) between bare 1.5 and dressed values. |
| LT-112 | — | EMPIRICALLY_SUPPORTED | **Split-Velocity Vertex Integral** — Splits vertex coupling (gamma_mu=v_D_ext*sigma, FIXED) from fermion propagator (running v_D(q)). |
| LT-113 | — | EMPIRICALLY_SUPPORTED | **Ward Identity Vertex Determination** — Ward identity uniquely determines v_D_ext from self-energy/vertex ratio. |
| LT-114 | — | EMPIRICALLY_SUPPORTED | **Self-Consistent Ward Identity g-2** — Self-consistent Ward g-2: at each q_c, use Ward v_D_ext, compute g-2. |
| LT-115 | — | EMPIRICALLY_SUPPORTED | **Asymptotic One-Loop Photon Ceiling** — One-loop photon ceiling (quenched-K): R_inf = 0.818 ± 0.001. |
| LT-116 | — | DERIVED | **Fermionic Excitation Spectrum on the 3-Diamond: Center Symmetry, Fundamental Character, and Double Group Classification** — Center symmetry obstruction: adjoint weight gives b_j = 0 for half-integer j. |
| LT-117 | — | EMPIRICALLY_SUPPORTED | **Living Lattice g-2: K-Field Fluctuations and the Schwinger Gap** — FIRST LIVING LATTICE g-2: K-field fluctuations via CLR Boltzmann averaging. |
| LT-118 | — | DERIVED | **Cubic Interaction Vertices and Yang-Mills Structure on the 3-Diamond** |
| LT-119 | — | EMPIRICALLY_SUPPORTED | **Multi-Channel Living Lattice g-2: Debye Screening and Velocity Running** — MULTI-CHANNEL living lattice g-2: Channels A+B+C (photon stiffness + Debye screening + velocity running). |
| LT-120 | — | EMPIRICALLY_SUPPORTED | **Reduced QED Vertex Correction on the 3-Diamond** — LT-120 Reduced QED (RQED) Vertex Correction on the 3-Diamond. |
| LT-121 | — | DERIVED | **Gauge Emergence Threshold and Confinement from the Frame Ordering Transition** — LT-121 Gauge Emergence Threshold and Confinement from the Frame Ordering Transition. |
| LT-122 | — | EMPIRICALLY_SUPPORTED | **Schwinger Gap Closure via CLR-Predicted Dynamical K-Mode** — LT-122 Schwinger Gap Closure via CLR-Predicted Dynamical K-Mode. |
| LT-147 | — | EMPIRICALLY_SUPPORTED | **T_eff from CLR Noise Amplitude (Schwinger Supplemental)** — LT-147 T_eff from CLR Noise Amplitude. |
| LT-148 | — | EMPIRICALLY_SUPPORTED | **Ward Identity Under CLR T_eff (Schwinger Supplemental)** — LT-148 Ward Identity Under CLR T_eff. |
| LT-149 | — | EMPIRICALLY_SUPPORTED | **First-Principles sigma_SGD from CLR Stochastic Dynamics (Schwinger Supplemental)** — LT-149 First-Principles sigma_SGD from CLR Stochastic Dynamics. |
| LT-150 | — | EMPIRICALLY_SUPPORTED | **Ward-Improved Counterterm and Coulomb Re-extraction (Schwinger Supplemental)** — LT-150 Ward-Improved Counterterm and Coulomb Re-extraction. |
| LT-151 | — | EMPIRICALLY_SUPPORTED | **Full K-Propagator Insertion in One-Loop Kernel (Schwinger Supplemental)** — LT-151 Full K-Propagator Insertion in One-Loop Kernel. |
| LT-152 | — | EMPIRICALLY_SUPPORTED | **Data-Driven K-Dependent Velocity in One-Loop g-2 (Schwinger Supplemental)** — LT-152 Data-Driven K-Dependent Velocity in One-Loop g-2. |
| LT-153 | — | EMPIRICALLY_SUPPORTED | **Vortex-Core Transport Velocity on CLR-Dressed 3-Diamond (Schwinger Supplemental)** — LT-153 Vortex-Core Transport Velocity on CLR-Dressed 3-Diamond. |
| LT-154 | — | EMPIRICALLY_SUPPORTED | **Annealed Spectral Quasiparticle Velocity (Schwinger Supplemental)** — LT-154 Annealed Spectral Quasiparticle Velocity on CLR-Dressed 3-Diamond. |
| LT-156 | — | EMPIRICALLY_SUPPORTED | **Self-Consistent Velocity Renormalization Fixed Point (Schwinger Supplemental)** — LT-156 Self-Consistent Velocity Renormalization Fixed Point. |
| LT-158 | — | EMPIRICALLY_SUPPORTED | **Vacuum Polarization Screening on Diamond Lattice (Schwinger Supplemental)** — LT-158 Vacuum Polarization Screening on Diamond Lattice. |
| LT-159 | — | ARTIFACT_RISK | **Non-Local CLR with Spectral Pressure (K-Halo Mechanism)** — LT-159 Non-Local CLR with Spectral Pressure. |
| LT-160 | — | ARTIFACT_RISK | **Variational K-Electron Transport Closure (Dirac Sea Back-Reaction)** — LT-160 Variational K-Electron Transport Closure. |
| LT-161 | — | EMPIRICALLY_SUPPORTED | **Non-Equilibrium Transport Closure via Dynamic-to-g2 Bridge (Schwinger Supplemental)** — LT-161 Non-Equilibrium Transport Closure via Dynamic-to-g2 Bridge. |
| LT-162 | — | EMPIRICALLY_SUPPORTED | **Non-Equilibrium Transport Closure via Moving Vortex Dynamics (Schwinger Supplemental)** — LT-162 Non-Equilibrium Transport Closure via Moving Vortex Dynamics. |
| LT-163 | — | EMPIRICALLY_SUPPORTED | **Pauli-Blocking Electron Back-Reaction on K-Field (Schwinger Supplemental)** — LT-163 Pauli-Blocking Electron Back-Reaction on K-Field. |
| LT-164 | — | EMPIRICALLY_SUPPORTED | **Nodal Line Tangent Direction as K-Coupling Degree of Freedom (Schwinger Supplemental)** — LT-164 Nodal Line Tangent Direction as K-Coupling DOF. |
| LT-165 | — | EMPIRICALLY_SUPPORTED | **Cross-Sector CLR with Electron Coherence Capital (Schwinger Supplemental)** — LT-165 Cross-Sector CLR with Electron Coherence Capital. |
| LT-166 | — | EMPIRICALLY_SUPPORTED | **Schwinger Vertex Velocity Decomposition (Diagnostic)** — DIAGNOSTIC: Identifies observable-choice mismatch, does NOT close g-2 question. |
| LT-167 | — | EMPIRICALLY_SUPPORTED | **Ward-Kernel Velocity Attribution on LT-162 Geometry (Schwinger Supplemental)** — Apples-to-apples closure of LT-166 requirement: same LT-162 geometry, canonical LT-114 Ward kernel. |
| LT-169 | — | EMPIRICALLY_SUPPORTED | **Velocity Consistency Audit for the Schwinger Chain (Regime-Locked)** — Regime-locked audit: single-vortex geometry, one velocity definition, one Ward pipeline; no imported fixed v_IR constants. |
| LT-170 | — | HYPOTHESIS | **Valley-Protected g=2: Algebraic Identity on 3-Diamond** — ALGEBRAIC IDENTITY: Within-block F2 = 0 exactly on CLEAN 3-diamond (\|grad_f\|^2 = 1). |
| LT-172 | — | EMPIRICALLY_SUPPORTED | **K-Field Propagator Vertex Correction (2×2 Anisotropic)** — K-exchange vertex correction on 3-diamond. Overdamped K propagator D_K=1/(iw+gamma_K+d_K*q^2). |
| LT-174 | ◐ | EMPIRICALLY_SUPPORTED | **Shannon-Sensitive CLR Dynamics (Parameter-Free Vortex Protection)** — LT-174 Shannon-Sensitive CLR. VERIFIED (19/20 pass 6/6 gates). |
| LT-175 | — | EMPIRICALLY_SUPPORTED | **Schwinger Vertex Correction on Shannon-CLR K-Profile** — LT-175 Schwinger on Shannon-CLR. VERDICT: PERTURBATIVE_VALID_SCHWINGER_MISS (6/6 gates PASS). |
| LT-177 | — | EMPIRICALLY_SUPPORTED | **Breathing Vortex: K-Field Propagator from Living Lattice Dynamics** — LT-177 Breathing Vortex K-Field Dynamics. VERDICT: PROPAGATING_MODES_FOUND. |
| LT-178 | — | EMPIRICALLY_SUPPORTED | **K-Field Normal Mode Spectrum on Breathing Vortex Lattice** — LT-178 K-Field Normal Mode Spectrum. VERDICT: EXTENDED_PROPAGATING. |
| LT-179 | — | EMPIRICALLY_SUPPORTED | **Vortex g-factor from Lattice-Native Orbital Currents** — LT-179 Vortex g-factor from Orbital Currents. VERDICT: ANOMALOUS_MOMENT_DETECTED (5/5 gates PASS). |
| LT-180 | — | EMPIRICALLY_SUPPORTED | **Size Scaling & Mode Anatomy of the Anomalous Moment** — LT-180 Size Scaling & Mode Anatomy. VERDICT: FINITE_SIZE_EFFECT_CONFIRMED (924s, L=16/24/32). |
| LT-183 | — | HYPOTHESIS | **Vortex-Ring g-2 Event on the 3-Diamond (Ward-Gated, Mode-Attributed)** — LT-183 Vortex-Ring g-2 Event. STATUS: TIER_B_IN_PROGRESS. Non-classical g-2 event detected. |
| LT-184 | — | HYPOTHESIS | **Running Fine Structure Constant from Vortex-Ring Susceptibility** — G_ring measured at multiple r_clr values (hence multiple K_eq) should reveal alpha_D = R0(K_eq)^4 as a dynamical observable. |
| LT-185 | — | HYPOTHESIS | **Finite-Size Scaling from Coherence Capital** — All finite-size corrections derive from finite-size corrections to coherence capital C. |
| LT-186 | — | EMPIRICALLY_SUPPORTED | **Schwinger Formula from K-Cloud Dynamics** — MAJOR FINDING: The Schwinger formula a = α/(2π) emerges from K-cloud dynamics. |
| LT-187 | ◐ | EMPIRICALLY_SUPPORTED | **Self-Consistent Formula for the Fine Structure Constant** — MAJOR FINDING: α = 1/137.032 from three axioms with 0.003% accuracy. |
| LT-188 | — | HYPOTHESIS | **Bipartite CLR and Emergent r*** — On a bipartite lattice, coherence capital is R₀(K)² (product of sublattices). |
| LT-189 | — | HYPOTHESIS | **K_cross = 2K_BKT² from Sublattice Doubling** — EMPIRICALLY SUPPORTED: K_cross/K_BKT² = 2.0 observed in simulation (0.56% accuracy). |
| LT-190 | — | HYPOTHESIS | **1/√e Exponent from BKT Essential Singularity** — EMPIRICALLY SUPPORTED: 1/√e = 0.6065 gives α = 1/137.032 (0.003% accuracy). |
| LT-191 | — | HYPOTHESIS | **N_sub Universality: K_cross = N_sub × K_BKT²** — TESTABLE PREDICTION: K_cross = N_sub × K_BKT² is universal. |
| LT-192 | — | EMPIRICALLY_SUPPORTED | **Thermal CLR: Coherence Learning at Finite Temperature** — PROBLEM: Standard CLR uses T=0 R_0(K) but MC runs at finite beta. CLR interprets thermal noise as topological signal. |
| LT-193 | — | EMPIRICALLY_SUPPORTED | **Adiabatic CLR and Emergent Skyrme Term from Nonlinear K*(cos)** — ADIABATIC LIMIT: K_F = K*(cos_frame) instantly at every MC step. Effective potential E_eff(cos) = -K*(cos)*cos. |
| LT-194 | — | REFUTED_BY_EXPERIMENT | **Coupled Topological Stabilization: Vortex-Skyrmion Binding via Cross-Sector CLR** — Seagull vertex -lambda*cos(dtheta)*cos_frame DESTABILIZES Skyrmion at all lambda>0. |
| LT-195 | — | EMPIRICALLY_SUPPORTED | **Gauge Confinement Stabilization of Topological Solitons via Wilson Plaquette Action on 3-Diamond** — EMPIRICALLY_SUPPORTED: SU(2) gauge links with Wilson plaquette action stabilize Skyrmion beyond 20k sweeps (M_sky=330, zero drift), where sigma model baseline dissipates … |
| LT-196 | — | EMPIRICALLY_SUPPORTED | **Kuramoto Vortex Bootstrap: Circulation Frequency Profile Spontaneously Nucleates pi_1 Vortex** — Circulation frequency profile omega ~ atan2(y,x)/(2*pi) applied to Kuramoto dynamics on 3-diamond. |
| LT-197 | — | EMPIRICALLY_SUPPORTED | **Spontaneous Skyrmion Genesis via Vortex-Gauge Coupling** — Vortex K=0 zone + gauge CLR nucleates pi_3 topology without hedgehog seed. |
| LT-198 | — | EMPIRICALLY_SUPPORTED | **Gauge Topology Reservoir and Confinement Transfer** — M_dressed ~ 4x M_bare at nucleation: gauge links carry hidden topology not visible in frame sector alone. |
| LT-199 | — | EMPIRICALLY_SUPPORTED | **Vacuum Polarization Crossover Scale and α = 1/137.036** — BKT formula gives α at intermediate scale Q_match, not at Q=0 (Thomson limit). |
| LT-200 | — | EMPIRICALLY_SUPPORTED | **G_eff Hierarchy Formula: α_G = (4/π)(1+zα) × α^(z²+z+1)** — Three-component formula: exponent (walk counting) + angular prefactor (1/base) + vertex correction (1+zα). |
| LT-201 | — | HYPOTHESIS | **Universal Isomorphism: Cross-Domain Coherence on the Shared Manifold** — Text-molecule isomorphism: diagonal cosine ≥ 0.91 after CRT alignment (EMPIRICAL, N=999) |
| LT-202 | — | HYPOTHESIS | **Coherence-Guided Structured Pruning on Frozen Transformer Coupling Fields** — A frozen transformer can be treated as phase propagation on a fixed coupling field during inference. |
| LT-203 | — | PROVED | **Fluid Gauge Transport Theorem on the Diamond Lattice** — THEOREM: The SO(3) gauge link evolution V_dot = V[A + S + D] with advection A, stretching S, and curvature-Laplacian diffusion D produces the vorticity transport equation… |
| LT-203 | — | EMPIRICALLY_SUPPORTED | **Coherence-Loss Bridge Conjecture (CLR Gradient as Architecture Optimizer)** — sgn(dC/dK_h) = -sgn(dL/dK_h) for living heads. |
| LT-204 | — | PROVED | **Velocity Reconstruction Theorem on the Diamond Coherence Lattice** — THEOREM: Vorticity is the K-weighted curvature of the SO(3) gauge connection on hexagonal plaquettes: omega_k = (1/2) eps_{kmn} R0_bar F_{mn}. |
| LT-205 | — | PROVED | **NS Near-Beltrami Regularity via Spectral Depletion** — CLAIMED PROOF (AWAITING REVIEW): Global regularity for 3D NS with near-Beltrami initial data on T^3. |
| LT-206 | — | PROVED | **Beltrami-Coherence Equivalence Theorem** — THEOREM: max I_dressed with fixed topology = Beltrami eigenstate (omega = lambda u) in continuum limit. |
| LT-207 | — | HYPOTHESIS | **Shannon-CLR EEG Lattice Dynamics** — CLR on electrode array with eligibility traces produces living K(t) that differentiates cognitive states. |
| LT-208 | — | HYPOTHESIS | **Gauge-Dressed Neural Coherence Capital** — I_dressed on electrode lattice correlates POSITIVELY with decoding accuracy. |
| LT-209 | — | HYPOTHESIS | **Neural Mode Death from BKT Criticality** — Electrode-band pairs obey universal death threshold tau = 0.96/sqrt(d_eff). |
| LT-210 | — | HYPOTHESIS | **Cross-Modal CLR Coupling for Neural-Linguistic Basin Convergence** — Two living lattices (EEG + language) coupled through cross-modal CLR converge to shared PLM basins. |
| LT-211 | — | HYPOTHESIS | **Neural Gauge Curvature from Scalp Electrodes** — Plaquette curvature F_P on electrode triangulation captures cortical phase vortices. |
| LT-212 | — | HYPOTHESIS | **Beltrami-Neural Equivalence** — Optimal brain states (flow, deep comprehension) have LOW Beltrami deviation delta_B. |
| LT-213 | — | HYPOTHESIS | **Tangent-Space Neural Dynamics and PLM Torus Decoding** — Semantic information in EEG lives in TANGENT SPACE of S^(d-1), not radial alignment. |
| LT-214 | ✗ | HYPOTHESIS | **Self-Organized BKT Criticality via the Coherence Learning Rule** — The CLR with structural feedback self-tunes bulk coupling to the BKT critical point K_eff = K_BKT = 2/pi on any lattice supporting BKT-class vortex excitations. |
| LT-215 | — | FALSIFIED | **Koide Cross-Section Hypothesis: Informative Negative** — The 3 tetrahedral cross-section planes cannot generate lepton mass hierarchy from K_eff differences. |
| LT-216 | — | DERIVED | **Koide Formula from Diamond Lattice Frame Dressing** — Lepton mass ratios from BKT-amplified frame dressing on diamond lattice with zero free parameters. |
| LT-217 | — | EMPIRICALLY_SUPPORTED | **D9 Protocol: Gauge-Dressed Vortex-Skyrmion Dynamics on Diamond Lattice** — D9 protocol: Kuramoto bootstrap → gauge-dressed growth → independence test on diamond lattice. |
| LT-218 | — | DERIVED | **Proton Mass from Skyrmion Hedgehog on Diamond Lattice** — Proton mass from vertex-dressed Skyrmion hedgehog — muon path (j=3/2) replicated along z=4 tetrahedral directions with vertex dressing at central site. |
| LT-219 | — | DERIVED | **Derived BKT Noise Formula: Zero Free Parameters** — Noise formula D(t) = π × K_eff(t) × max(0, (I_phase - R₀)/(1 - R₀)). Zero free parameters. |
| LT-220 | — | EMPIRICALLY_SUPPORTED | **Genesis: Spontaneous Matter from Clean Lattice via BKT Noise** — EMPIRICAL: Clean lattice (all phases=0, frames=identity, gauge=identity) + BKT noise + CLR → spontaneous topological matter. |
| LT-221 | — | HYPOTHESIS | **Diamond Chemistry: Tetrahedral Bonding, Shell Structure, and Nucleosynthesis** — z=4 tetrahedral coordination = sp³ carbon bonding geometry. Diamond lattice vacuum IS the ground state of matter. |
