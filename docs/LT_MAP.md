# LT MAP — condensed index of every theorem-registry entry (LT-01..221)

*Auto-extracted from `research_registry/theorem_registry.yaml` (189 entries) 2026-06-20; **REFRESHED 2026-07-08**
(six-segment adversarial re-audit LT-01..189 against the kernel + honest re-tiers; sector rows LT-190..221 carried from register labels + known-demotion ledger).*
*`Summary` = the registry's own title (faithful, not re-summarized).*
*`claim_label` is the REGISTRY's label — many overclaim vs honest status (see `docs/LT_1_20_REVIEW.md`, `docs/REGISTER_TRIAGE_2026-07-08.md`).*

**189 entries** · migrated to `foundation/`: **~25** (✓ full / ◐ partial / ✗ refutation-recorded) · kernel at **122 nodes** (STATE.md 2026-07-08; the `generated/registry.yaml` view currently reads **124** — 2 added post-snapshot).

**2026-07-08 refresh delta (migration-map corrections — LT_MAP previously showed `—`):**
**LT-03 ◐** (band-edge `D_high=πK/2`, `β_edge=2/π`; BandEdge.lean) · **LT-04 ◐** (NPD structural nodes; NestedDepth.lean) ·
**LT-61 ◐** (the Turán inequality `I₁²>I₀I₂` = LT-61 Thm 3; BesselTuran/ProjectedAscent, R0_div_id_strictAntiOn) ·
**LT-67 ◐** (CLR potential `V=η[−logI₀+K²/r]` = Thm 3.2 conditional; ChannelCapacity.lean) · **LT-68 ◐** (Rényi-2 = Cor 4.2b; ChannelCapacity.lean) ·
**LT-77 ◐** (d=2 codim-2 Dirac points; CodimTwo.lean) · **LT-81 ◐** (Z₂ frame loops, cited in codim_two_dirac_points) · **LT-186 ◐(cert)** (K_cross=8/π²; certs/bessel_ratios).
**LT-78** now carries a MIGRATED REFUTATION (Cor 9.2 killed by ChannelCapacity.lean).

Migration legend: **✓** Lean-proven in foundation/ · **◐** partially migrated (clean kernel lands, remainder carried) · **✗** refuted/recorded (never migrated as positive) · **—** not yet migrated.
Triage legend (full-index col; one bucket each): **MIG** migrated · **KN** kernelizable-now (cheap, deps satisfied) · **DN** derivation-needed (hard/new math before Lean) · **SI** sector-import (untouched physics sector — see companion) · **ST** stale/demoted (refuted/artifact/mislabel/decalibrated) · **HYP** named-open hypothesis.

## Migrated / recorded so far (the kernel-present set — verified against Lean source + generated/registry.yaml + certs, 2026-07-08)

| LT | | Foundation status |
|---|---|---|
| **LT-01** | ◐ | capital ALGEBRA proven (Capital.lean); the ascent law itself now genuinely proven for the gradient-flow regime (via LT-02) — canon Thm 7.1 found CIRCULAR (cites A10.2), replaced |
| **LT-02** | ◐ | pure-math core proven, UNCONDITIONAL: gradient-flow descent (Ascent.lean) + LaSalle (LaSalle.lean) + Kuramoto energy/gradient + global Flow → `kuramoto_converges_to_PLMs` (KuramotoFlow*.lean); driven/amplitude-conditional dynamics carried. +E1 STATE-half (GroundedLaplacian.lean, PD under coherent weights); trajectory half OPEN. |
| **LT-03** | ◐ | **NEW (refresh):** band-edge `D_high=πK/2`, `β_edge=2/π` exact (BandEdge.lean `band_edge_D_high`, cert `lt03_decalibration`). **`R_crit` DISSOLVED (detector artifact); `τ_PLM` decalibrated 0.7→R₀=0.30320246 — NOT back-annotated into the register entry** (still reads PROVED, no honest-status note). See `LT03_DECALIBRATION_2026-06-24.md`, `NPD_COMPLETE_2026-07-07.md §3`. |
| **LT-04** | ◐ | **NEW (refresh):** NPD structural characterization proven (NestedDepth.lean: `npd_eq_zero_iff`/`splits_mono`/`splits_of_cut`/`npd_le`/`not_splits_of_coherent`) — matches the real instrument; spectral growth-law / eigen-tiering OPEN. |
| **LT-15** | ◐ | fingerprint kernel proven (ModeMap.lean): Thm 3.3 Lipschitz + Cor 8.2/8.3 invariances; Thm 3.2 = named WEYL GAP (mathlib lacks Courant–Fischer); M_m parts ride LT-14 (frontier) |
| **LT-18** | ◐ | finite-ensemble Gibbs core proven (GibbsEntropy.lean + gibbsMean/Var/entropy nodes): d⟨u⟩/dβ=Var, Var≥0, dS_G/dβ=−β·Var≤0; continuum T^N + §6 + §7 KL carried. **§7.3 LSI constant FALSE globally (repaired local Bakry-Émery).** |
| **LT-21** | ◐ | CLR bulk gradient-flow proven (CLR.lean) + FiniteTempEP.lean (`∂_K⟨L⟩_free = −∂_λ|₀⟨∂_K u⟩_nudged`) + KKT.lean; score-identity form carried |
| **LT-57** | ◐ | dictionary core proven (EntropySpectrum.lean + Bessel nodes): m=−log C, C=e^{−m}, χ=1−C²−C/β, ZPE=∫₀^β(1−C), spectral-ratio recursion; full bijection / Third-Law limits carried |
| **LT-60** | ✓ | von Mises R₀=I₁/I₀ + d/dK log I₀=R₀ (Bessel.lean) + kernel VALUE bound R₀(2/π)∈(0.3031,0.3033) (R0Interval.lean) |
| **LT-61** | ◐ | **NEW (refresh):** the modified-Bessel TURÁN inequality I₀·I₂<I₁² (= LT-61 Thm 3) proven (BesselTuran.lean `turan`, ProjectedAscent.lean, `R0_div_id_strictAntiOn`); subcritical-bifurcation phase-structure remainder carried |
| **LT-64** | ◐ | information-face core proven (ChannelCapacity.lean): `C=−logI₀+βR₀=log2π−S_vM`; `dC/dβ=βχ>0` (kernel-REFUTES LT-78 Cor 9.2). **Registry "7/7 tests" is DRIFT — stored artifact 4/7; Cor 2.2 β→∞=log2π is WRONG** (survey ERROR 1) |
| **LT-67** | ◐ | **NEW (refresh):** at CLR fixed point `V/η = C − K²/r` (= LT-67 Thm 3.2 conditional; ChannelCapacity.lean `clrPotential_eq_capacity_sub`) — the ONLY correct capacity↔CLR link (accounting identity, not optimization) |
| **LT-68** | ◐ | **NEW (refresh):** Rényi-2 `S₂=C(2K)+2K(1−R₀(2K))` (= LT-68 Cor 4.2b; ChannelCapacity.lean `renyi2_eq_capacity_add`); Parseval `Σ Iₙ²=I₀(2K)` carried |
| **LT-77** | ◐ | **NEW (refresh):** d=2 Dirac POINTS as codim-2 zeros (CodimTwo.lean `codim_two_dirac_points`, cites LT-77/81); honeycomb propagator remainder carried |
| **LT-78** | ✗ | **REFUTATION migrated:** Cor 9.2 ("CLR maximizes η·C−λK²") is FALSE — argmax≠CLR fixed point; killed by ChannelCapacity.lean `channelCapacity_hasDerivAt` (dC/dK=Kχ, not R₀). Positive content NOT migrated |
| **LT-80** | ✓ | Clifford {σx,σy}=0 g=2 root proven (Dirac.lean `pauli_anticomm_xy`) |
| **LT-81** | ◐ | **NEW (refresh):** Z₂ frame vortex loops, referenced in the d=2 codim-2 node (CodimTwo.lean LT-77/81); dynamical remainder carried |
| **LT-82** | ◐ | diamond simplex geometry proven (Diamond.lean) + z≥4 floor & tetrahedron-spans (BravaisBound.lean); dynamical emergence NOT (keystone); energy does NOT select diamond (NEGATIVE, honest) |
| **LT-85** | ◐ | z≥d+1 Bravais floor + tightness (BravaisBound.lean) + codim-2 point/line/surface ladder (CodimTwo.lean) + simplex equiangularity (Simplex.lean); dynamical d-selection OPEN (register flags this LESS clearly than LT-82) |
| **LT-89** | ✓ | chiral grading {Γ,H}=0 proven (Dirac.lean `chiral_anticomm`) |
| **LT-106** | ◐ | α skeleton 1/R₀⁴∈(118.1,118.6) kernel bound (R0Interval.lean `inv_R0_pow4_skeleton`, cites LT-106/187) |
| **LT-174** | ◐ | Fiedler Σ S=0 budget-neutrality proven (Fiedler.lean `fiedler_sum_zero` + ChannelCapacity.lean) |
| **LT-186** | ◐ | **NEW (refresh):** K_cross=8/π², K_cross/K_BKT=4/π, R₀-ratio (certs/bessel_ratios); **D1 "K_cross=4/π" & D2 "α(K_cross)=1/63" flagged WRONG by the same cert** |
| **LT-187** | ◐ | α read-out 137.032 numeric cert (certs/alpha_readout, wired into ci/check.sh); "no fitted params" but NOT zero inputs (2/π IMPORTED + z=4 SELECTED); measured 137.036 needs the open VP coefficient |
| **LT-214** | ✗ | REFUTED (single-λ self-tuning to K_BKT); certs/clr_repulsion (drift +0.1192≠0). The pinning STATICS survive kernel-side as the EDGE LAW (BandEdge/KKT/edge_law_pinned); 2/π stays IMPORTED |

## Week of 2026-07-04..08 — kernel nodes + VERDICTS (not LT-indexed; the honest tiers live in CANON_LOCK)

See `docs/CANON_LOCK_2026-07-05.md` for the full Edge-Law / free-energy-EP / edge-memory ledger (every claim at its legitimate tier), and `STATE.md ★ LATEST` for the BKT-close families (McBryanSpencer · NestedDepth/NPD · NelsonKosterlitz · GreenLog · vortex-*) that carried the kernel 81→122. Those are substrate-Rung-0/2 nodes; where they discharge an LT they are folded into the table above (LT-03/04/57/61/64/67/68/82/85).

## Full index (all 189, sorted by number) — mig · triage · register-label · title

| LT | mig | tri | registry label | Summary (title) |
|---|---|---|---|---|
| LT-01 | ◐ | MIG | PROVED | **Coherence Capital Product Theorem (master chain)** — product retired as capital of record 2026-11-11; Thm 7.1 ascent circular |
| LT-02 | ◐ | MIG | PROVED | **Coherence-Energy-Matter Pure Math Foundation** |
| LT-03 | ◐ | MIG | PROVED | **Spectral Constants Derivation** — band-edge migrated; R_crit DISSOLVED, τ_PLM decalibrated (not back-annotated) |
| LT-04 | ◐ | MIG | PROVED | **NPD Spectral Theorem** — NPD structural nodes migrated; growth-law open |
| LT-05 | — | DN | PROVED | **NPD Growth Rate Bounds** — conditional on A9′ clustering; PROVED overclaims |
| LT-06 | — | ST | EMPIRICALLY_SUPPORTED↓ | **Deep NPD Theorem** — DOWNGRADED 2026-06-24 (numerical sweep, 100× EM-noise-bug history; transient clusters) |
| LT-07 | — | KN | PROVED | **A9 Formal Closure** — band non-empty (sparse)/collapse (expanders); self-labels CLOSED(conditional) |
| LT-08 | — | DN | PROVED | **A9 Internal Degree Generation** — deterministic recruitment NEGATIVE; only Langevin noise makes PLMs |
| LT-09 | — | DN | EMPIRICALLY_SUPPORTED | **Type 1 Closures** — mixed-rigor packet |
| LT-10 | — | KN | EMPIRICALLY_SUPPORTED | **Winding Law Empirical Closure** — cleanest empirical-cert target (p=0.000, 12 seeds) |
| LT-11 | — | DN | EMPIRICALLY_SUPPORTED | **Winding Law Formal** — conditional; Thm 6.1 proof-sketch only |
| LT-12 | — | KN | PROVED | **Bloom/Doom Bridge** — p_doom~exp(−NΓ), Kramers 1D; duty-cycle assumed (A10) |
| LT-13 | — | KN | PROVED | **Tightening Supplement** — rides LT-03; "100% closure" overstates (R_amp≤0 conditional) |
| LT-14 | — | DN | PROVED | **Universal PLM Manifold** — Fenichel; only mesoscale proved, substrate-independence open |
| LT-15 | ◐ | MIG | PROVED | **Mode Extraction Theorem** |
| LT-16 | — | DN | PROVED | **Continuum Limit Theorem** — O(h²) rigorous; SPDE extension conditional; has cert candidate |
| LT-17 | — | SI | PROVED | **Navier-Stokes Bridge Theorem** — [NS/CFD] near-Beltrami closure conditional |
| LT-18 | ◐ | MIG | PROVED | **Entropy Bridge Theorem** |
| LT-19 | — | DN | EMPIRICALLY_SUPPORTED | **SE3 Coherence Field Theory** — the SE(3) substrate under the bridge tower |
| LT-20 | — | ST | PROVED | **Platonic Canon Rigorous Supplement** — a STATUS-MAP mislabeled as a theorem |
| LT-21 | ◐ | MIG | PROVED | **Coherent Learning Rule (CLR Formal Derivation)** |
| LT-22 | — | SI | EMPIRICALLY_SUPPORTED | **WordMind Plan-Question Thermodynamic Equivalence** — [mind-drive] |
| LT-23 | — | SI | EMPIRICALLY_SUPPORTED | **WordMind Runtime Contract Invariance** — [mind-drive] |
| LT-24 | — | SI | EMPIRICALLY_SUPPORTED | **Switching Thermodynamics Stability (Montage Prevention)** — [mind-drive] |
| LT-25 | — | SI | EMPIRICALLY_SUPPORTED | **Global-Local Legality Composition for L0/L1 Control** — [mind-drive] |
| LT-26 | — | SI | EMPIRICALLY_SUPPORTED | **L1-Guided CLR Joint Training Formalization** — [mind-drive] |
| LT-27 | — | SI | EMPIRICALLY_SUPPORTED | **PLM-to-Token Actuation Bridge** — [mind-drive] |
| LT-28 | — | SI | EMPIRICALLY_SUPPORTED | **Continuous Mode-Policy Improvement in WordMind** — [mind-drive] |
| LT-29 | — | SI | EMPIRICALLY_SUPPORTED | **Steering-Index Correctness for Teacher-Forcing vs Generation** — [mind-drive] |
| LT-30 | — | SI | EMPIRICALLY_SUPPORTED | **Coherence-Native Tokenizer Objective Soundness** — [mind-drive] |
| LT-31 | — | SI | EMPIRICALLY_SUPPORTED | **Minimal-L0 Sufficiency for L1-First Systems** — [mind-drive] |
| LT-32 | — | SI | EMPIRICALLY_SUPPORTED | **Predictive-Energy-Constrained CLR Consistency** — [mind-drive] |
| LT-33 | — | SI | EMPIRICALLY_SUPPORTED | **Flash Composite-Retrieval Identifiability** — [mind-drive] (routing frontier) |
| LT-34 | — | DN | PROVED | **Electromagnetic Bridge Theorem (U(1)/Maxwell from continuum limit)** — deep-QFT tower |
| LT-35 | — | DN | PROVED | **Inertial Kuramoto Extension (2nd-order/wave limit)** |
| LT-36 | — | DN | PROVED | **Non-Abelian Gauge Bridge (Yang-Mills from SE(3) D-matrix)** |
| LT-37 | — | SI | EMPIRICALLY_SUPPORTED | **Hydrodynamic Bridge (Euler/NS from SE(3))** — [NS/CFD] |
| LT-38 | — | SI | EMPIRICALLY_SUPPORTED | **Gravity Bridge (GR from SE(3) K-field coupling, Axiom 12)** — [GRAVITY] flagship (emergent GR) |
| LT-39 | — | DN | EMPIRICALLY_SUPPORTED | **Lorentz Covariance Bridge (Minkowski)** — Lorentz spin-off (BKT ξ→∞ saves bounds) |
| LT-40 | — | DN | EMPIRICALLY_SUPPORTED | **Quantum CLFT (canonical quantization of normal modes)** |
| LT-41 | — | DN | EMPIRICALLY_SUPPORTED | **Action Scale / Euclidean Path Integral / Planck Constant** — clean kernels lean-able |
| LT-42 | — | DN | EMPIRICALLY_SUPPORTED | **Multi-Scale CLR Convergence (hierarchical assembly)** — protein-folding downstream (archived) |
| LT-43 | — | DN | EMPIRICALLY_SUPPORTED | **Frame Quantization (Hilbert/path-integral/homotopy)** |
| LT-44 | — | DN | EMPIRICALLY_SUPPORTED | **Osterwalder-Schrader Reconstruction (spin-statistics/CPT)** — import OS as external theorem |
| LT-45 | — | HYP | EMPIRICALLY_SUPPORTED | **Universal Cover Selection (SU(2))** — cover conjecture (3 convergent args) |
| LT-46 | — | DN | EMPIRICALLY_SUPPORTED | **Interaction Vertices & Perturbative Scattering** |
| LT-47 | — | DN | EMPIRICALLY_SUPPORTED | **One-Loop Renormalization φ⁴** — clean kernel Σcsc²=(N²−1)/3 lean-able |
| LT-48 | — | DN | EMPIRICALLY_SUPPORTED | **CCR from Lattice OS Reconstruction** |
| LT-49 | — | DN | EMPIRICALLY_SUPPORTED | **Interacting CCR Persistence** |
| LT-50 | — | DN | PROVED | **Non-Perturbative CCR via Borel Summability** — import Nevanlinna-Sokal |
| LT-51 | — | DN | PROVED | **Frame Sector Borel Summability** |
| LT-52 | — | DN | PROVED | **Gauge Sector Borel Summability** |
| LT-53 | — | DN | EMPIRICALLY_SUPPORTED | **Necessity of Quantization on the Finite Lattice** — Gibbs forces quantization; cited as context in BesselFamily/EntropySpectrum |
| LT-54 | — | DN | PROVED | **Cross-Sector Borel Summability** |
| LT-55 | — | DN | PROVED | **Uniform Borel Summability in the Continuum Limit (d=1)** |
| LT-56 | — | DN | EMPIRICALLY_SUPPORTED | **Dynamical Origin of Quantum Structure** (synthesis) |
| LT-57 | ◐ | MIG | PROVED | **Entropy-Spectrum Correspondence** |
| LT-58 | — | SI | PROVED | **Frame Sector Entropy-Spectrum (SO(3))** — [mass-QED] a_l(K) formula used in bessel_ratios cert |
| LT-59 | — | DN | PROVED | **Spectral Heat Equation & CLR Thermostat** — K as spectral time |
| LT-60 | ✓ | MIG | PROVED | **CLR-Spectral Observable Bridge** |
| LT-61 | ◐ | MIG | PROVED | **Abelian vs Non-Abelian CLR Phase Structure** — Turán inequality (Thm 3) migrated |
| LT-62 | — | KN | PROVED | **Weyl Denominator Origin of Subcritical Bifurcation** — rides Bessel-ratio (turan in) |
| LT-63 | — | DN | PROVED | **Gauge Sector CLR Phase Diagram (Wilson SO(3))** |
| LT-64 | ◐ | MIG | PROVED | **Information-Theoretic Bridge Theorem** — "7/7"=DRIFT (4/7); Cor 2.2 β→∞ WRONG |
| LT-65 | — | KN | PROVED | **Compactness-Coding Correspondence** — LT-64 identity is a consequence of compactness; rides ChannelCapacity |
| LT-66 | — | KN | PROVED | **Compact-Noncompact Interface Theorem** — 6 laws; Bessel-ratio cert candidate |
| LT-67 | ◐ | MIG | PROVED | **CLR Potential Theory & Information Barriers** — Thm 3.2 migrated (conditional) |
| LT-68 | ◐ | MIG | PROVED | **Entanglement/Spectral Entropy** — Rényi-2 Cor 4.2b migrated |
| LT-69 | — | SI | PROVED | **Quantum Electromagnetic Bridge** — [mass-QED] photon/Ward |
| LT-70 | — | SI | EMPIRICALLY_SUPPORTED | **Electron-Photon Coupling (quartic seagull)** — [mass-QED] |
| LT-71 | — | KN | PROVED | **Furry Theorem & Trilinear Vertex Obstruction** — Z₂ charge-conj (finite-group action) |
| LT-72 | — | SI | EMPIRICALLY_SUPPORTED | **Vortex Topology & Dynamical Origin of Charge** — [mass-QED] |
| LT-73 | — | SI | EMPIRICALLY_SUPPORTED | **2D Vortex Physics, BKT, Vector-Photon Boundary** — [mass-QED] |
| LT-74 | — | SI | PROVED | **WvdM Bridge Closure & Scalar-QED Boundary** — [mass-QED] |
| LT-75 | — | SI | EMPIRICALLY_SUPPORTED | **BKT-CLR Interplay Theorem** — [mass-QED] |
| LT-76 | — | SI | PROVED | **Emergent Dirac at Vortex Cores (Negative Result)** — [mass-QED] square lattice: no Dirac cones (valid negative) |
| LT-77 | ◐ | MIG | PROVED | **Honeycomb Dirac Propagator Theorem** — d=2 codim-2 case migrated |
| LT-78 | ✗ | MIG | EMPIRICALLY_SUPPORTED | **Coulomb Gas / Bessel String / Schwinger Correspondence** — Cor 9.2 kernel-REFUTED (self-annotated) |
| LT-79 | — | DN | EMPIRICALLY_SUPPORTED | **3D Vortex Loop Gas, Polyakov, Dasgupta-Halperin** |
| LT-80 | ✓ | MIG | EMPIRICALLY_SUPPORTED | **g = 2 from Honeycomb Coherence-Lattice QED** |
| LT-81 | ◐ | MIG | EMPIRICALLY_SUPPORTED | **3D SO(3) Frame Sector, Z₂ Vortex Loops, Wegner Duality** |
| LT-82 | ◐ | MIG | PROVED | **3D Geometry Selection — Why the Diamond Emerges** — dynamical selection OPEN (keystone) |
| LT-83 | — | DN | EMPIRICALLY_SUPPORTED | **Cross-Sector 3D Coupled Phase-Frame (S¹×SO(3))** |
| LT-84 | — | DN | EMPIRICALLY_SUPPORTED | **4D S¹ Vortex Surface Gas on the 4-Torus** |
| LT-85 | ◐ | MIG | PROVED | **d-Dim Geometry Selection — Simplex-Diamond Hierarchy** — dynamical d-selection OPEN |
| LT-86 | — | DN | EMPIRICALLY_SUPPORTED | **4D SO(3) Frame Sector, Z₂ Surfaces, Self-Dual Wegner** |
| LT-87 | — | KN | PROVED | **Weyl-Diamond Bridge (geometry → gauge-group selection)** — A_d Cartan, rep-theory |
| LT-88 | — | HYP | EMPIRICALLY_SUPPORTED | **Dimensional Reduction Tower** — PLANNED (registry overclaim) |
| LT-89 | ✓ | MIG | EMPIRICALLY_SUPPORTED | **d-Dim Dirac Equation on the d-Diamond** |
| LT-90 | — | HYP | EMPIRICALLY_SUPPORTED | **Information-Theoretic Complexity Selection** — PLANNED (overclaim) |
| LT-91 | — | HYP | EMPIRICALLY_SUPPORTED | **Renormalization on the d-Diamond** — PLANNED (overclaim) |
| LT-92 | — | HYP | EMPIRICALLY_SUPPORTED | **d-Diamond Winding Number & Topological Invariants** — PLANNED (overclaim) |
| LT-93 | — | DN | EMPIRICALLY_SUPPORTED | **4D Cross-Sector Coupled Phase-Frame** |
| LT-94 | — | SI | EMPIRICALLY_SUPPORTED | **Critical Coupling Near-Degeneracy FSS at d=4** — [mass-QED] |
| LT-95 | — | SI | EMPIRICALLY_SUPPORTED | **Geometric Origin of g<2** — [mass-QED] original hypothesis REFUTED (vector photon doesn't flip F₂) |
| LT-96 | — | SI | EMPIRICALLY_SUPPORTED | **CLR → Reynolds-Stress Closure for Channel Flow** — [NS/CFD] |
| LT-97 | — | KN | EMPIRICALLY_SUPPORTED | **Dirac Velocity Renormalization** — v_D²=1/3 exact algebra (no-go), rides Dirac.lean |
| LT-98 | — | SI | EMPIRICALLY_SUPPORTED | **Spin-Orbit Coupling & 4-Component Dirac on 3-Diamond** — [mass-QED] |
| LT-99 | — | SI | EMPIRICALLY_SUPPORTED | **Mixed-Phase Regime, Coupled Lattice d=4** — [mass-QED] |
| LT-100 | — | KN | EMPIRICALLY_SUPPORTED | **X-Point Valley & Semi-Dirac Crossing** — exact algebra (exponents 1,2,2) |
| LT-101 | — | KN | EMPIRICALLY_SUPPORTED | **Valley Clifford Algebra at Nodal-Line Points** — exact algebra, rides Dirac |
| LT-102 | — | SI | EMPIRICALLY_SUPPORTED | **Coupled CLR Ordering Hierarchy, Mixed-Phase Learning** — [mass-QED] (LT-104 was its stale dup) |
| LT-103 | — | SI | EMPIRICALLY_SUPPORTED | **CLR Velocity Redistribution on Vortex-Dressed 3-Diamond** — [mass-QED] first g>2; g-2 saga root |
| LT-105 | — | SI | EMPIRICALLY_SUPPORTED | **Vortex CLR Equilibrium from BKT** — [mass-QED] BRANCH 2 |
| LT-106 | ◐ | MIG | EMPIRICALLY_SUPPORTED | **Effective Coupling Constant & Vortex Propagator** — α skeleton cert |
| LT-107 | — | SI | EMPIRICALLY_SUPPORTED | **Quantitative Anomalous Magnetic Moment** — [mass-QED] "HOLY GRAIL" (the g-2 target) |
| LT-108 | — | HYP | PLANNED | **X-Point Vortex on the Living Lattice** — PLANNED/unexecuted |
| LT-109 | — | KN | EMPIRICALLY_SUPPORTED | **Excitation Spectrum & S₄ Symmetry Classification** — rep-theory; quadratic decoupling exact |
| LT-110 | — | SI | EMPIRICALLY_SUPPORTED | **Frequency-Dependent Vortex Screening** — [mass-QED] g-2 saga |
| LT-111 | — | SI | EMPIRICALLY_SUPPORTED | **Running Velocity Vertex Integral** — [mass-QED] |
| LT-112 | — | SI | EMPIRICALLY_SUPPORTED | **Split-Velocity Vertex Integral** — [mass-QED] |
| LT-113 | — | SI | EMPIRICALLY_SUPPORTED | **Ward Identity Vertex Determination** — [mass-QED] |
| LT-114 | — | SI | EMPIRICALLY_SUPPORTED | **Self-Consistent Ward Identity g-2** — [mass-QED] |
| LT-115 | — | SI | EMPIRICALLY_SUPPORTED | **Asymptotic One-Loop Photon Ceiling** — [mass-QED] R_inf=0.818 |
| LT-116 | — | KN | DERIVED | **Fermionic Spectrum, Center Symmetry, 2O Double-Group Classification** — rep-theory (Peter-Weyl) |
| LT-117 | — | SI | EMPIRICALLY_SUPPORTED | **Living Lattice g-2: K-Field Fluctuations & the Schwinger Gap** — [mass-QED] FIRST living g-2 |
| LT-118 | — | KN | DERIVED | **Cubic Interaction Vertices & Yang-Mills Structure** — su(2) f^{abc}=ε^{abc} (exact algebra) |
| LT-119 | — | SI | EMPIRICALLY_SUPPORTED | **Multi-Channel Living Lattice g-2 (Debye + velocity)** — [mass-QED] |
| LT-120 | — | SI | EMPIRICALLY_SUPPORTED | **Reduced QED Vertex Correction** — [mass-QED] |
| LT-121 | — | KN | DERIVED | **Gauge Emergence Threshold & Confinement from Frame Ordering** — rep-theory (partial) |
| LT-122 | — | SI | EMPIRICALLY_SUPPORTED | **Schwinger Gap Closure via CLR-Predicted Dynamical K-Mode** — [mass-QED] CAPSTONE claims closure; CONTRADICTED by its own downstream supplemental saga |
| LT-147 | — | SI | EMPIRICALLY_SUPPORTED | **T_eff from CLR Noise Amplitude** — [mass-QED] Schwinger Suppl (thermal 439× short) |
| LT-148 | — | SI | EMPIRICALLY_SUPPORTED | **Ward Identity Under CLR T_eff** — [mass-QED] Schwinger Suppl |
| LT-149 | — | SI | EMPIRICALLY_SUPPORTED | **First-Principles σ_SGD from CLR Stochastic Dynamics** — [mass-QED] |
| LT-150 | — | SI | EMPIRICALLY_SUPPORTED | **Ward-Improved Counterterm & Coulomb Re-extraction** — [mass-QED] |
| LT-151 | — | SI | EMPIRICALLY_SUPPORTED | **Full K-Propagator Insertion in One-Loop Kernel** — [mass-QED] |
| LT-152 | — | SI | EMPIRICALLY_SUPPORTED | **Data-Driven K-Dependent Velocity in One-Loop g-2** — [mass-QED] |
| LT-153 | — | SI | EMPIRICALLY_SUPPORTED | **Vortex-Core Transport Velocity** — [mass-QED] |
| LT-154 | — | SI | EMPIRICALLY_SUPPORTED | **Annealed Spectral Quasiparticle Velocity** — [mass-QED] |
| LT-156 | — | SI | EMPIRICALLY_SUPPORTED | **Self-Consistent Velocity Renormalization Fixed Point** — [mass-QED] (1.03-1.05× short) |
| LT-158 | — | SI | EMPIRICALLY_SUPPORTED | **Vacuum Polarization Screening on Diamond Lattice** — [mass-QED] |
| LT-159 | — | ST | ARTIFACT_RISK | **Non-Local CLR with Spectral Pressure (K-Halo)** — polaron collapse artifact |
| LT-160 | — | ST | ARTIFACT_RISK | **Variational K-Electron Transport (Dirac Sea Back-Reaction)** — artifact |
| LT-161 | — | SI | EMPIRICALLY_SUPPORTED | **Non-Eq Transport via Dynamic-to-g2 Bridge** — [mass-QED] |
| LT-162 | — | SI | EMPIRICALLY_SUPPORTED | **Non-Eq Transport via Moving Vortex Dynamics** — [mass-QED] |
| LT-163 | — | SI | EMPIRICALLY_SUPPORTED | **Pauli-Blocking Electron Back-Reaction on K-Field** — [mass-QED] |
| LT-164 | — | SI | EMPIRICALLY_SUPPORTED | **Nodal Line Tangent Direction as K-Coupling DOF** — [mass-QED] |
| LT-165 | — | SI | EMPIRICALLY_SUPPORTED | **Cross-Sector CLR with Electron Coherence Capital** — [mass-QED] |
| LT-166 | — | SI | EMPIRICALLY_SUPPORTED | **Schwinger Vertex Velocity Decomposition** — [mass-QED] DIAGNOSTIC: does NOT close g-2 |
| LT-167 | — | SI | EMPIRICALLY_SUPPORTED | **Ward-Kernel Velocity Attribution on LT-162 Geometry** — [mass-QED] |
| LT-169 | — | SI | EMPIRICALLY_SUPPORTED | **Velocity Consistency Audit (Regime-Locked)** — [mass-QED] |
| LT-170 | — | HYP | HYPOTHESIS | **Valley-Protected g=2: Algebraic Identity** — within-block F₂=0 on clean 3-diamond (KN-adjacent) |
| LT-172 | — | SI | EMPIRICALLY_SUPPORTED | **K-Field Propagator Vertex Correction (2×2 Anisotropic)** — [mass-QED] LT-172B convention invalidated the 82% ceiling |
| LT-174 | ◐ | MIG | EMPIRICALLY_SUPPORTED | **Shannon-Sensitive CLR Dynamics (Parameter-Free Vortex Protection)** — Fiedler budget-neutrality migrated |
| LT-175 | — | SI | EMPIRICALLY_SUPPORTED | **Schwinger Vertex Correction on Shannon-CLR K-Profile** — [mass-QED] PERTURBATIVE_VALID_SCHWINGER_MISS |
| LT-177 | — | SI | EMPIRICALLY_SUPPORTED | **Breathing Vortex: K-Field Propagator** — [mass-QED] |
| LT-178 | — | SI | EMPIRICALLY_SUPPORTED | **K-Field Normal Mode Spectrum** — [mass-QED] |
| LT-179 | — | SI | EMPIRICALLY_SUPPORTED | **Vortex g-factor from Lattice-Native Orbital Currents** — [mass-QED] ANOMALOUS_MOMENT_DETECTED |
| LT-180 | — | SI | EMPIRICALLY_SUPPORTED | **Size Scaling & Mode Anatomy of the Anomalous Moment** — [mass-QED] FINITE_SIZE_EFFECT |
| LT-183 | — | HYP | HYPOTHESIS | **Vortex-Ring g-2 Event on the 3-Diamond** — TIER_B_IN_PROGRESS |
| LT-184 | — | HYP | HYPOTHESIS(draft) | **Running Fine Structure Constant from Vortex-Ring Susceptibility** |
| LT-185 | — | HYP | HYPOTHESIS(draft) | **Finite-Size Scaling from Coherence Capital** |
| LT-186 | ◐ | MIG | EMPIRICALLY_SUPPORTED | **Schwinger Formula from K-Cloud Dynamics** — K_cross=8/π² cert; D1/D2 sub-claims WRONG |
| LT-187 | ◐ | MIG | EMPIRICALLY_SUPPORTED | **Self-Consistent Formula for the Fine Structure Constant** — α=1/137.032 cert |
| LT-188 | — | ST | HYPOTHESIS | **Bipartite CLR and Emergent r*** — REFUTED (K_BKT is repelling) |
| LT-189 | — | HYP | HYPOTHESIS | **K_cross = 2K_BKT² from Sublattice Doubling** — α-chain (0.56%) |
| LT-190 | — | HYP | HYPOTHESIS | **1/√e Exponent from BKT Essential Singularity** — α-chain |
| LT-191 | — | HYP | HYPOTHESIS | **N_sub Universality: K_cross = N_sub × K_BKT²** — testable prediction |
| LT-192 | — | SI | EMPIRICALLY_SUPPORTED | **Thermal CLR: Coherence Learning at Finite Temperature** — [mass-QED] |
| LT-193 | — | SI | EMPIRICALLY_SUPPORTED | **Adiabatic CLR & Emergent Skyrme Term** — [nucleogenesis/mass] |
| LT-194 | — | ST | REFUTED_BY_EXPERIMENT | **Coupled Topological Stabilization (Vortex-Skyrmion Binding)** — seagull DESTABILIZES |
| LT-195 | — | SI | EMPIRICALLY_SUPPORTED | **Gauge Confinement Stabilization of Solitons (Wilson plaquette)** — [nucleogenesis] |
| LT-196 | — | SI | EMPIRICALLY_SUPPORTED | **Kuramoto Vortex Bootstrap (π₁ nucleation)** — [nucleogenesis] |
| LT-197 | — | SI | EMPIRICALLY_SUPPORTED | **Spontaneous Skyrmion Genesis via Vortex-Gauge Coupling (π₃)** — [nucleogenesis] |
| LT-198 | — | SI | EMPIRICALLY_SUPPORTED | **Gauge Topology Reservoir & Confinement Transfer** — [nucleogenesis] |
| LT-199 | — | SI | EMPIRICALLY_SUPPORTED | **Vacuum Polarization Crossover Scale & α = 1/137.036** — [mass-QED] running-α cert candidate |
| LT-200 | — | SI | EMPIRICALLY_SUPPORTED | **G_eff Hierarchy Formula α_G=(4/π)(1+zα)α^(z²+z+1)** — [GRAVITY] G to 6.7 ppm; cert candidate (3 open gaps) |
| LT-201 | — | HYP | HYPOTHESIS | **Universal Isomorphism: Cross-Domain Coherence** — [mind-drive] text-molecule (diag cos≥0.91, N=999) |
| LT-202 | — | SI | HYPOTHESIS | **Coherence-Guided Structured Pruning on Frozen Transformer Coupling** — [mind-drive] compression |
| LT-203 | — | SI | PROVED | **Fluid Gauge Transport Theorem** — [NS/CFD] ⚠ DUPLICATE id (see below) |
| LT-203 | — | SI | EMPIRICALLY_SUPPORTED | **Coherence-Loss Bridge Conjecture (CLR Gradient as Architecture Optimizer)** — [mind-drive] ⚠ DUPLICATE id LT-203 |
| LT-204 | — | SI | PROVED | **Velocity Reconstruction Theorem on the Diamond Lattice** — [NS/CFD] |
| LT-205 | — | SI | PROVED | **NS Near-Beltrami Regularity via Spectral Depletion** — [NS/CFD] "CLAIMED PROOF (AWAITING REVIEW)" |
| LT-206 | — | SI | PROVED | **Beltrami-Coherence Equivalence Theorem** — [NS/CFD] |
| LT-207 | — | HYP | HYPOTHESIS | **Shannon-CLR EEG Lattice Dynamics** — [mind-drive/BCI] speculative |
| LT-208 | — | HYP | HYPOTHESIS | **Gauge-Dressed Neural Coherence Capital** — [mind-drive/BCI] |
| LT-209 | — | HYP | HYPOTHESIS | **Neural Mode Death from BKT Criticality** — [mind-drive/BCI] |
| LT-210 | — | HYP | HYPOTHESIS | **Cross-Modal CLR Coupling (Neural-Linguistic Basin Convergence)** — [mind-drive/BCI] |
| LT-211 | — | HYP | HYPOTHESIS | **Neural Gauge Curvature from Scalp Electrodes** — [mind-drive/BCI] |
| LT-212 | — | HYP | HYPOTHESIS | **Beltrami-Neural Equivalence** — [mind-drive/BCI] |
| LT-213 | — | HYP | HYPOTHESIS | **Tangent-Space Neural Dynamics & PLM Torus Decoding** — [mind-drive/BCI] |
| LT-214 | ✗ | MIG | HYPOTHESIS↓REFUTED | **Self-Organized BKT Criticality via CLR** — REFUTED; statics survive as Edge Law |
| LT-215 | — | ST | FALSIFIED | **Koide Cross-Section Hypothesis** — informative negative |
| LT-216 | — | SI | DERIVED | **Koide Formula from Diamond Frame Dressing** — [mass-QED] Q 46 ppm; deps on refuted LT-214/215; cert candidate |
| LT-217 | — | SI | EMPIRICALLY_SUPPORTED | **D9 Protocol: Gauge-Dressed Vortex-Skyrmion Dynamics** — [nucleogenesis] |
| LT-218 | — | SI | DERIVED | **Proton Mass from Skyrmion Hedgehog** — [mass-QED] m_p/m_e=1836.16 (4.9 ppm); cert candidate |
| LT-219 | — | SI | DERIVED | **Derived BKT Noise Formula** — [nucleogenesis] "zero free parameters" CONTESTED (presupposes K_BKT self-org, refuted by LT-214); cert candidate |
| LT-220 | — | SI | EMPIRICALLY_SUPPORTED | **Genesis: Spontaneous Matter from Clean Lattice + BKT Noise** — [nucleogenesis] flagship |
| LT-221 | — | HYP | HYPOTHESIS | **Diamond Chemistry: Tetrahedral Bonding, Nucleosynthesis** — [nucleogenesis] speculative (sp³, z=4) |

*Structural notes:* **LT-104** is REMOVED from the register (a stale duplicate of LT-102; comment at `theorem_registry.yaml:2155`). **LT-203 is a DUPLICATE id** — two distinct entries (Fluid Gauge Transport / Coherence-Loss Bridge) share it; this is a register error to fix. **LT-123-146, LT-155, LT-157, LT-168, LT-171, LT-173, LT-176, LT-181, LT-182 do not exist** as standalone entries (absorbed as `EXP-LT-nnn` sub-labels, chiefly under LT-122). Numbering runs 01→221 but only 189 entries exist.
</content>
