# Adjudication: the electron (2026-11-13)

Scope: the electron and its coupling to light in the coherence-lattice program, February to April 2026, as recorded in the
theorem registry, the alpha paper and its scripts. Inputs: the three registry ledgers, the paper reproduction report, the
July audits, today's alpha adjudication (d1257), yesterday's vortex scorecard (d1250), and the Lean sources. Every ledger line
that carries weight below was checked against its primary file, or is labelled READER.

Paths: `CL` = `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice`;
`PAPER` = `CL/papers/publication/coherence_lattice_alpha/paper.tex`; `FD` = `/Users/parzival/workspace/foundation-lean-integrate2`;
`REG` = `CL/research_registry/theorem_registry.yaml`; `RUNS` = `/Users/parzival/workspace/foundation-runs/research_2026-11-13/registry/paper_scripts_copy`
(the reproducer's run outputs); `SCR` = `/Users/parzival/workspace/foundation-runs/research_2026-11-13/registry/electron_scratch`
(my own computations: `e1_checks.py` with output `e1_checks.out`, `e2_symzero.py` with `e2_symzero.out`).

Labels: **PROVED** (named proof or Lean theorem), **MEASURED** (result file opened by me), **REPRODUCED** (my own computation
or run), **DERIVED** (my informal mathematics), **READER** (ledger or reproducer line I did not re-check), **ASSERTED** (stated in
the corpus without backing), **WRONG** (with the reason).

---

## Answer to Michael

You asked whether the electron work was further along and more developed than the skyrmion work. As a body of work, yes. As a
derivation of the electron, no. Here is the plain version.

**What the electron work achieved.**

1. **A correct, carefully checked piece of band theory.** On the diamond lattice, a particle hopping between the two
   sublattices has its zero-energy states on a *line* in momentum space. Near that line it obeys a two-component Dirac
   equation in the plane perpendicular to the line. Squaring that equation in a magnetic field gives the standard g = 2 for
   the sublattice "pseudospin". This is known condensed-matter physics (a nodal-line semimetal). The program rediscovered it
   and checked it carefully, and parts of it are proved in Lean. [PROVED, REPRODUCED]
2. **Several exact algebraic results that are right.** Among them:
   - the cosine coupling between the phase and the frame has no term linear in the phase difference;
   - with the natural frame coupling, spin-1/2 modes cannot hop (a centre-symmetry obstruction);
   - the Peierls velocity exclusion;
   - the sum-of-squares no-go on the Dirac velocity;
   - the diamond-lattice Cartan-matrix identity.

   [DERIVED; two are PROVED in Lean]
3. **An unusually honest run of negative results in February.** The program recorded, with stored output files:
   - no Dirac cone at vortex cores on the square lattice;
   - no (3+1)-dimensional Clifford algebra from spin–orbit coupling;
   - a one-loop correction with the wrong sign;
   - the discovery that the propagator used in about 26 g − 2 scripts was not a valid Dirac propagator;
   - after that fix, a photon-loop anomalous moment of exactly zero;
   - the wrong sign again on the coupling-rule (CLR) profile;
   - a falsified lattice test of the Koide relation.

   This is real research hygiene, and it is better than the record on the skyrmion side. [MEASURED]
4. **In two dimensions, the old vortex-as-charge picture is correct.** Integer winding, logarithmic attraction and a
   phase-wave photon are standard physics, and the program reproduces them. [DERIVED, READER]

**What it did not achieve.**

1. **No single object in the model carries the electron's properties together.** Three different objects carry them, and the
   program never puts them together:
   - charge comes from a phase winding;
   - spin and mass come from a separate rotating "frame" at each site;
   - the Dirac equation and g = 2 come from a band particle hopping on the lattice.

   The composite "vortex + frame = electron" is labelled HYPOTHESIS in its own document: "the composite bound-state
   calculation has not been performed" (`CL/papers/current/lattice_theory/vortex_topology_dynamical_charge.md:642-650`).
   [MEASURED] In the paper's 3D lattice a winding is a line or a ring, not a point charge. [DERIVED]
2. **Spin 1/2 and statistics are chosen, not derived.**
   - Spin 1/2 is chosen by making the frame an SU(2) variable and picking a coupling that lets spin-1/2 modes move. The
     program's own documents say no principle selects either choice.
   - The paper's proof that the vortex carries spin 1/2 (PAPER:1430-1432) contains two mathematical errors.
   - Fermi statistics is assumed, by citing a theorem whose hypotheses the model does not meet.

   [MEASURED, DERIVED]
3. **The model's own coupling forbids the electron–photon vertex.** The paper says so itself: the trilinear vertex is
   "structurally impossible at all orders" (PAPER:574). Every calculation that has an electron coupling to light added the
   coupling by hand, as Peierls phases. [MEASURED]
4. **No lattice computation reproduces the anomalous moment.** The 12-digit g in the abstract is the standard QED series
   evaluated at the *measured* α. With the lattice α it gives g = 2.002 319 371, so a_e is 29 ppm off, about 2.6×10⁵
   experimental standard deviations. The lattice's own g − 2 calculations ended in self-refutation, or in quantities set to
   2 by their normalisation. [MEASURED]
5. **The "v_D² = 1/3 threshold" is a choice of length unit.** The squared gradient at the nodal line is the same at every
   point on it. It equals 1, 4 or 16/9 depending on whether the bond vectors are scaled to the cubic edge, to unit roots, or
   to the paper's stated |δ| = 1/√3. [REPRODUCED]
6. **Masses and the lepton ratios.**
   - The electron mass is an input; it sets the lattice spacing.
   - The muon and tau ratios come from a formula assembled in one day, with each discrete choice made against the measured
     ratios.
   - The lattice test of the generations gave three equal masses.

   [MEASURED, REPRODUCED, READER]

**Worth carrying into Lean.** The exact pieces, stated precisely:
- the nodal-gradient identity |∇f|² = 4Σ|w|² at every zero, in integer bond units;
- that one direction of the Dirac cone has zero velocity, so the lattice realises two kinetic Clifford directions, not three;
- the corrected squaring identity behind g = 2;
- spectral evenness in B, which is why a₁,frozen = 0;
- the no-linear-term parity lemma;
- the centre obstruction.

The lepton formula, the proton number and the QED g evaluation belong as certificates with their inputs named. The g − 2
chain, the falsified Koide test and the Casimir tower go on record as negatives. The composite electron, the vertex formula,
spin-1/2 propagation and statistics should be named as open hypotheses. Section 5 gives the statements.

---

## 1. Property by property

Each property gives:
- (a) the program's strongest statement;
- (b) what is established;
- (c) whether the property comes out of the model or goes into it;
- (d) what happened to it later;
- (e) its standing in one line.

### 1.1 Electric charge and its quantization

- **(a) Strongest statement.**
  - The paper:
    - PAPER:523, "Quantized charge, q = ne, π₁(S¹) winding, Exact; 8/8 seeds";
    - WvdM rows 4–6 (PAPER:555-557), "Electric charge e = winding number n … STD";
    - PAPER:1204.
  - The registry:
    - LT-72 Thm 6.1, "charge = winding number", with charge quantization as Cor 6.2;
    - LT-34 Thm 3.4, ∮A·dl = −2πn.
- **(b) What is established.**
  - The integer winding and its conservation (it changes only by pair creation) are standard topology. [DERIVED]
  - In 2D the winding is the charge of a dual U(1) field with a logarithmic interaction. This is the
    José–Kadanoff–Kirkpatrick–Nelson duality; d1250 §4.1 writes it out correctly. [DERIVED]
  - LT-73 measures a log slope of 12.599 against 12.566 on L = 8–128. [READER, ledger 1]
  - The unit of charge is a matching condition that shrinks with system size: "e ~ 2π λ₁ h/(3N) [d=1 specific, matching
    condition]" (`vortex_topology_dynamical_charge.md:555`). [MEASURED]
  - On the paper's 3D lattice the vortex is "a line defect" (PAPER:451). A U(1) phase has no point defects in 3D
    (π₂(S¹) = 0), so there is no point charge. [DERIVED]
  - No script or stored file holds the "8/8 seeds". [READER, reproducer row 37] [ASSERTED]
- **(c) Out or in?** Quantization comes out of topology. The reading "winding = electric charge" is an identification; the
  paper labels it STD and the LT-72 document labels it HYPOTHESIS in Thm 7.4. The size of e goes in.
- **(d) Later.** LT-73 (2026-02-20) promoted the 2D log-confinement statements to DERIVED. Nothing was retracted.
- **(e) Standing.** Integer winding behaves as charge in 2D (standard). In the paper's 3D lattice it lives on lines, and the
  unit of charge is not derived.

### 1.2 The Dirac equation (dispersion and spinor structure)

- **(a) Strongest statement.**
  - The paper:
    - PAPER:387, "a massless Dirac equation at every point on the nodal line, without any additional input";
    - PAPER:416-418, Cliff(4,0) with Γ₀ = I⊗σ_z, Γ₁ = τ_z⊗σ_x, Γ₂ = I⊗σ_y, Γ₃ = τ_x⊗σ_x, and "the lattice achieves exact
      (3+1)D Clifford structure";
    - the proof-status table (PAPER:1106-1107), "Dirac equation emergence PROVEN" and "Cliff(4,0) valley algebra PROVEN".
  - The registry: LT-77 PROVED (honeycomb), LT-89 EMPIRICALLY_SUPPORTED, LT-100/101 EMPIRICALLY_SUPPORTED. The documents for
    LT-89, LT-100 and LT-101 say HYPOTHESIS.
- **(b) What is established.**
  - PROVED in Lean:
    - `Foundation.Rung2.chiral_anticomm` ({Γ, H} = 0 for H = [[0, f], [f̄, 0]]);
    - `codim_two_nodal_line` (a surjective ℝ-linear map ℝ³ → ℂ has a 1-dimensional kernel);
    - `diamond_dot_offdiag` and `diamond_normSq`.
  - REPRODUCED (SCR/e1_checks.out §2), at a generic nodal point in cubic units:
    - the 4×4 valley-paired Bloch Hamiltonian has a velocity metric with eigenvalues (0, 0.087, 0.913). One direction has zero
      velocity and the cone in the normal plane is strongly anisotropic.
    - Of the four Γ's, only Γ₁ and Γ₂ appear in the velocity matrices. Γ₀ (a mass term) and Γ₃ (inter-valley) have zero
      overlap.
    - The hand-built matrices do close Cliff(4,0), with error 0. That closure is a property of the chosen matrices, not of
      the Hamiltonian.
  - LT-101's own text agrees with this: "only 2 of 3 spatial directions carry velocity from the band structure. The third
    (inter-valley, Γ₃) has zero velocity without the vortex"
    (`CL/papers/current/lattice_theory/valley_clifford_generic_nodal_theorem.md:199`). [MEASURED]
  - LT-98 tried spin–orbit coupling and found no Cliff(3,1). [READER, ledger 1: stored JSON 8/8, velocity matrices with
    diagonal deviations ~3.0]
  - The Hamiltonian is single-orbital nearest-neighbour hopping with t = 1. LT-89's document calls it "an approximation to the
    full SE(3) CLR dynamics", status HYPOTHESIS. [READER]
- **(c) Out or in?** The Dirac cone comes out of the chosen bipartite hopping model, with no further input. The 4-component,
  (3+1)D structure goes in, through valley pairing plus hand-chosen matrices. The spinor index is sublattice pseudospin, not
  the frame spin.
- **(d) Later.**
  - 2026-02-20: negative on the square lattice (LT-74 Thm 5.1, LT-76).
  - 2026-02-20: positive on the honeycomb (LT-77).
  - 2026-02-22: the d-diamond (LT-89) and the spin–orbit failure (LT-98).
  - 2026-02-25: the X point and the valley (LT-100/101: "v₃ needs vortex").
  - No later computation supplies v₃.
- **(e) Standing.** A correct two-component Dirac cone around a nodal line of a tight-binding model. It is not a (3+1)D Dirac
  equation, and it is not shown to describe the vortex.

### 1.3 Spin 1/2

- **(a) Strongest statement.**
  - The paper:
    - PAPER:524, "Bound state transforms as spinor; SU(2) Casimir j(j+1) = 3/4";
    - WvdM row 8, "Peter-Weyl on SO(3) … DER" (PAPER:559);
    - Prop. spin-half with its proof sketch (PAPER:1421-1436).
  - The registry: LT-43/45 (frame spectrum, SU(2) cover; READER), LT-44, and LT-116 (DERIVED).
- **(b) What is established.**
  - No script constructs a spinor on a vortex. [READER, reproducer rows 38 and 112]
  - The paper's proof is WRONG on two counts:
    - PAPER:1432 says L²(SO(3)) "decomposes by Peter-Weyl into representations labeled by j = 0, 1/2, 1, 3/2, …". Peter–Weyl
      on SO(3) gives integer j only; half-integer j live on SU(2).
    - PAPER:1430 has the frame "accumulat[e] a sign flip R → −R, i.e., a 2π rotation in SO(3)". −R has determinant −1 in
      three dimensions, so it is not in SO(3). A 2π rotation is the identity in SO(3).
  - The same line takes Δθ = π on a bond at the core. A unit vortex around a six-ring has Δθ ≈ π/3 per bond, and the CLR sets
    K ≈ 0 on core bonds (PAPER:453), so the coupling the argument relies on is absent there. [DERIVED]
  - Spin 1/2 enters by two choices:
    - the SU(2) cover: "No principle within the current framework selects SU(2) over SO(3)"
      (`os_reconstruction_theorem.md:403`, Postulate 7.5) [MEASURED];
    - the frame action: "The choice between adjoint and fundamental character … is not determined by the existing axioms"
      (`108_fermionic_excitation_spectrum_3diamond.md:176`) [MEASURED].
  - With the adjoint (SO(3)-natural) action, half-integer modes do not hop at all (LT-116 Thm 2.1, line 111). The argument is
    complete and correct: χ₁(−g) = χ₁(g), χ_j(−g) = (−1)^{2j}χ_j(g), and Haar invariance. [DERIVED]
  - The frame's j is an internal (target-space) label. Locking it to spatial rotations is never shown. [DERIVED; ledger 1
    makes the same point]
- **(c) Out or in?** In. The SU(2) choice and the fundamental-character choice put it in.
- **(d) Later.** Postulate 7.5 dates from 2026-02-13. The centre obstruction is from 2026-02-25. The paper (April 2026)
  promotes spin 1/2 to "DER" with the flawed proof.
- **(e) Standing.** Spin 1/2 is supplied by modelling choices, and the paper's proof that the vortex carries it is invalid.

### 1.4 Statistics

- **(a) Strongest statement.** LT-44 Thm 8.2, "Spin-statistics for half-integer spin, DERIVED given Postulate 7.5"
  (`os_reconstruction_theorem.md:342`), with Pauli exclusion and CPT. The registry label is EMPIRICALLY_SUPPORTED; the
  document's front matter says HYPOTHESIS. The paper does not claim statistics: a grep of PAPER for
  fermion/statistic/Pauli/anticommut finds only the chiral-Hamiltonian and Clifford lines. [MEASURED]
- **(b) What is established.**
  - Reflection positivity for single-site and transfer matrices. [READER, ledger 1]
  - Fermi statistics is reached by citing the Wightman spin–statistics theorem.
  - Osterwalder–Schrader reconstruction from a commuting classical measure gives commuting local fields. Anticommuting
    half-integer fields would need nonlocal operators or a topological term, and neither is constructed. [DERIVED, standard;
    d1250 §4.6 says the same]
  - No exchange phase is computed anywhere.
- **(c) Out or in?** In, through Postulate 7.5 and the citation.
- **(d) Later.** Nothing.
- **(e) Standing.** Not derived. Fermi statistics is assumed.

### 1.5 g = 2

- **(a) Strongest statement.**
  - The paper:
    - abstract (PAPER:43), "Dirac-like bound states with tree-level g = 2";
    - PAPER:431, "The tree-level g-factor is exactly 2";
    - table PAPER:1108, "v_D² = 1/3 (tree-level g = 2) PROVEN (|∇f|² = 1; Prop. vD)";
    - PAPER:1204.
  - The registry: LT-80 (doc HYPOTHESIS) and LT-89.
- **(b) What is established.**
  - The Lean node `pauli_anticomm_xy` proves {σ_x, σ_y} = 0. [PROVED] That is a property of the Pauli matrices and contains
    no lattice.
  - For a 2D massive Dirac Hamiltonian H = v(τ·D) + mτ_z, squaring gives a Zeeman term with g = 2 for the pseudospin. This is
    standard.
  - LT-80's displayed derivation has a factor-2 error. `CL/papers/current/lattice_theory/g_factor_prediction.md:64-70` uses
    [τ_x, τ_y][D_x, D_y] where ½[τ_x, τ_y][D_x, D_y] is correct, giving −2ev²τ_zB instead of −ev²τ_zB. Line 56 also keeps a
    cross term 2mτ_z(τ·D) that vanishes by anticommutation. Line 125 then uses a zero-point term 2eB instead of eB, and the two
    errors cancel. The conclusion E₀ = m (g = 2) is right. [MEASURED lines, DERIVED algebra; ledger 1 found the same]
  - The Hofstadter–Bloch check (q = 360, E₁ ratio 0.9975, staggered mass imposed) agrees. [READER]
  - For the vortex bound state itself, the only fixed-K measurement is a₁,frozen = 0 (PAPER:503; stored −5.7×10⁻¹³ READER).
    That is the absence of a linear Zeeman response, not g = 2 (§1.6 and §4).
  - The paper's route via "v_D² = 1/3 ⇒ F₂ = 0 ⇒ g = 2" does not hold. Tree-level g = 2 comes from the Dirac structure; F₂
    is a one-loop quantity. The value 1/3 is also unit-dependent (§4, §6).
  - Two "g" observables are equal to 2 by their definition:
    - LT-179/180 define g = 2χ/χ_uniform. Stored values are g_frozen = 2.0491 and g_living = 1.9622, with χ_uniform = 30467 and
      χ_frozen = 31215 (`CL/out/lt179_vortex_gfactor.json`). [MEASURED]
    - The D9 frame script sets g = 2 + 2a_e with a_e = |da₁|/(2·BW²). Stored values: K-only a₁ = 0, so g = 2.0 exactly;
      K + gauge, g = 2.000605 (`.../data/d9_frame_gfactor_L8.json`). [MEASURED]
- **(c) Out or in?** g = 2 comes out of an assumed 2D Dirac Hamiltonian, for the pseudospin. It does not come out of the
  vortex or the frame spin. In the vortex observables it goes in by normalisation.
- **(d) Later.**
  - LT-74 (2026-02-20): an obstruction on the square lattice.
  - LT-80 (same day): honeycomb.
  - LT-89 (2026-02-22): d-diamond.
  - 2026-06-24: Lean kernel. The registry note says "algebraic kernel only, not the full magnetic-moment computation" (REG,
    LT-80 note). [MEASURED]
- **(e) Standing.** The standard g = 2 of a 2D Dirac pseudospin band, correctly obtained. Nothing shows that the vortex or the
  frame spin has g = 2.

### 1.6 The anomalous moment

- **(a) Strongest statement.**
  - The paper:
    - PAPER:431, "g − 2 arises entirely from the CLR's K-field response";
    - PAPER:531, "g-factor window 1.96–2.05";
    - PAPER:1159, "g = 2.002 319 304 355 matches the experimental value to 11.4 significant digits";
    - PAPER:1204, "an anomalous magnetic moment".
  - The registry:
    - LT-107, "HOLY GRAIL";
    - LT-122, "CAPSTONE: one-loop g-2 reproduces Schwinger alpha/(2pi) from first principles" and "Zero fitted parameters"
      (REG:2664, 2667) [MEASURED];
    - LT-186, "Schwinger formula from K-cloud".
- **(b) What is established.**
  - **The 12 digits.** `RUNS/run_g_factor_from_lattice.py.txt:85-87` gives:
    - g(lattice α) = 2.002319371075040;
    - g(CODATA α) = 2.002319304355023;
    - g(measured) = 2.002319304361180.

    The paper's number is the CODATA-α value to every printed digit. The script types the hadronic and electroweak terms
    (`g_factor_from_lattice.py:91-92`) and the CODATA α (:133-134). From the lattice α, a_e is 28.8 ppm high, which is
    ≈ 2.6×10⁵ σ. [MEASURED]
  - **LT-107.** The stored file has 5/8 tests passing and `all_pass` false. Its g − 2 is 1.0897×10⁻⁵ (0.94% of Schwinger), and
    in test 6 the UV "convergence" changes sign across grids (F₂ = 8.1, 1.9, 4.2, −11.9 ×10⁻⁶). The document says 7.03×10⁻⁵,
    6.05% and 8/8. The document's mtime is Feb 23 and the JSON's is Feb 25 (`CL/out/lt107_quantitative_g2_vortex_vertex.json`).
    [MEASURED]
  - **LT-113 to LT-122.**
    - The measured α is typed into both the coupling and the target. The fermion mass m = 0.5 is arbitrary; the ratio varies
      ×10 over m ∈ [0.1, 2]. [READER, ledger 2]
    - The propagator used G = (−iωσ_z + A)/(ω² + E²) with a mass term m·I₂: "This is NOT a valid Green's function … 26 files
      affected … The 82% Schwinger ceiling is invalidated" (`CL/journal/theory/2026-02-25-lt172b-propagator-convention-discovery.md:10-11, 16-27, 105-118`).
      [MEASURED]
    - After the fix, the photon-channel F₂ vanishes and "the F2/Schwinger ~ 5.7 values in 170G were ARTIFACTS"
      (`2026-02-25-lt170h-corrected-propagator-f2-vanishes.md:61, 107`). [MEASURED]
    - The primary document of LT-122 and LT-147–151 is 1 byte long (`schwinger_gap_closure_clr_kmode_theorem.md`, dated
      Feb 25). [MEASURED]
  - **LT-175.** F₂/Schwinger = −5.44, the wrong sign. [READER]
  - **LT-179/180.** g is normalised to 2. At L = 16, 24, 32 the stored δg_total is +0.038, −0.009, −0.036; at L = 16 the sign
    depends on B_max; the extrapolated −0.108 is anti-QED. [MEASURED for L = 16, 24 in `lt180_size_scaling_mode_anatomy.json`;
    READER for L = 32 and the fit]
  - **LT-186.** Agreement to 95% at one r_clr, compared with α_D = R₀(K_eq)⁴ ≈ 1/40, not the physical α. [READER, ledger 3]
  - **The D9 frame run.** The Schwinger reference uses α_D = R₀(2/π)·(2/π)⁴ = 0.0498
    (`d9_frame_gfactor.py:1194`; stored `alpha_D` 0.0498). That is a third, different "lattice α". [MEASURED]
- **(c) Out or in?** The magnitude enters through standard QED with a supplied α. The lattice computations use a typed α,
  chosen masses and chosen normalisations.
- **(d) Later.**
  - 2026-02-25: the LT-107 → LT-122 "closure".
  - 2026-02-24/25: the LT-147–169 negatives.
  - 2026-02-25: the convention discovery and the vanishing photon F₂.
  - 2026-03-01 to 03-06: the K-cloud observables.
  - The registry labels of LT-115–122 were never revised (REG:2638ff still EMPIRICALLY_SUPPORTED, "CAPSTONE"). [MEASURED]
- **(e) Standing.** No lattice computation reproduces the anomalous moment. The paper's digits are standard QED at the measured
  α.

### 1.7 The mass

- **(a) Strongest statement.**
  - PAPER:1129-1139, "The lattice spacing derives from the mass formula for the j = 1/2 Casimir channel … one experimental
    input (m_e) sets all scales".
  - PAPER:574, m_e c² = ħ√(3K_R/(4I_R)).
  - WvdM rows 7 and 11 are marked COND.
  - LT-70 Thm 8.1 is labelled [DERIVED].
- **(b) What is established.**
  - The formula is inverted to give h = (√3/2)λ_C = 334.4 fm from the measured m_e. The script itself prints "(circular
    check)". [READER, reproducer; formula MEASURED at PAPER:1135]
  - LT-70's own expressions for m_e disagree with each other: the abstract has ħ√(3/(8I_R))/c
    (`electron_photon_coupling_theorem.md:31`), while Thm 8.1 has ħ√(3I_R/(4K_R))/h² (:971). [MEASURED]
  - The Casimir tower m_j ∝ √(j(j+1)) predicts frame states at 835 keV (j = 1) and 1142 keV (j = 3/2). Neither exists. [DERIVED
    arithmetic]
  - A10 (PAPER:1434) asserts m_{3/2}/m_{1/2} = √5. The companion Koide work puts j = 3/2 at the muon, 206.7 m_e. The paper's
    §6.2 puts the muon in "hexagonal plaquette modes" (PAPER:1143). These are three incompatible statements about the j = 3/2
    level. [MEASURED]
  - The vortex's own energy diverges logarithmically in 2D; a 3D ring has no fixed size. [READER, d1250 §4.4]
- **(c) Out or in?** In. The measured m_e sets the scale, and the identification "electron = j = 1/2 rotor level" sets the
  formula.
- **(d) Later.** The journal of 2026-03-12 is labelled "INPUT (overall scale)". Nothing was retracted.
- **(e) Standing.** The electron mass is an input that fixes the lattice spacing. No mass is derived.

### 1.8 Lepton generations and the Koide relation

- **(a) Strongest statement.**
  - PAPER:1143, "This derivation, which reproduces the observed lepton mass ratios m_μ/m_e = 206.77 and m_τ/m_e = 3477, is
    presented in a companion paper".
  - LT-216 DERIVED, with "Zero free parameters" (`koide_verification.py` docstring). [MEASURED]
  - LT-218 DERIVED (the proton).
- **(b) What is established.**
  - My recomputation (SCR/e1_checks.out §4), with R₀(2/π) = 0.3032025, ε = R₀², exponent zR₀⁴ = 0.033806 and
    j = (1/2, 3/2, 5) with the τ shared-bond factor:
    - μ/e = 206.7210 (−229 ppm);
    - τ/e = 3477.772 (+156 ppm);
    - Q = 0.666697 (measured masses give 0.666661).

    [REPRODUCED]
  - Each choice sits next to what the target requires:
    - the exponent the muon needs is 0.033948, against 0.033806 used;
    - the j(j+1) the τ needs is 29.7183, against 30(1 − ε/10) = 29.7242 used;
    - without the exponent, μ/e = 195.77; with the continuum η = 1/4, 292.75;
    - without the shared-bond factor, j = 5 gives τ/e = 3503.2 (+0.75%);
    - j = 9/2 gives 2988.6 and j = 11/2 gives 4000.1.

    [REPRODUCED]
  - Reader 3's account of the journals: ε was first fitted (0.0921) and then identified with R₀²; the exponent was added to
    close a 5.3% muon gap; j_τ went 11/2 → a mixture → 5. [READER]
  - Q is a function of the two ratios, so it is not an independent confirmation. [DERIVED]
  - No lattice measurement of M(j) exists (D9: NO_NUCLEATION). [READER]
  - The lattice test of the generations failed: Q = 0.33334, 0.33337, 0.33334 against 2/3, with mass ratios 1 : 1.0 : 1.0
    (`RUNS/run_koide_d9_protocol.py.txt:45-119`). LT-215 is FALSIFIED. [MEASURED]
  - The simple Casimir tower fails too: "The simple Casimir formula does NOT give the muon mass"
    (`RUNS/run_casimir_mass_spectrum.py.txt:72-83`; section heading at `casimir_mass_spectrum.py:193`). [MEASURED]
  - The proton: 1836.1616 (+4.86 ppm). The (1 + K_BKT ε) term was added after a −140 ppm residual. [REPRODUCED; history READER]
- **(c) Out or in?** In. A formula selected against two measured ratios, with K_BKT imported and z selected.
- **(d) Later.** Both papers came in one burst: LT-215 negative and LT-216 on 2026-04-04, LT-218 on 2026-04-05. LT-214 was
  downgraded on 2026-06-20. The registry still says DERIVED (REG:4291, 4363). [MEASURED]
- **(e) Standing.** A short formula, assembled in one day against the two measured ratios, reproduces them to 0.02%. It is not
  derived from the lattice, and the lattice test of the idea failed.

### 1.9 The photon

- **(a) Strongest statement.**
  - The paper:
    - WvdM row 1, "Free photon → phase wave (ID)";
    - §3.4, "Phase sector (electromagnetism)";
    - PAPER:1206, "reproduces the complete electromagnetic coupling — its value, its RG running …";
    - PAPER:1165, Prediction 2.
  - The registry: LT-34 PROVED, LT-69 PROVED, LT-73.
- **(b) What is established.**
  - A = −∇θ is pure gauge away from cores, and the corpus says so. In d = 3 a single phase field gives one propagating degree
    of freedom, "not the full vector photon" (LT-69 Thm 4.4). [READER, ledger 1; d1250 §4.3 agrees]
  - In 2D the dual field E = Kẑ×∇θ is a correct one-polarisation photon. [DERIVED]
  - The running claim conflicts with experiment. The script gives a flat 1/α(M_Z) = 137.0321 against ~128.9 measured
    (`RUNS/run_running_alpha_curve.py.txt:92-94`; PAPER:1038 "flat, no Landau pole"). [MEASURED]
- **(c) Out or in?** The photon is an identification.
- **(d) Later.** Nothing.
- **(e) Standing.** A Goldstone phase wave. It is a photon only in 2D, by duality; in 3D it has one polarisation, and the claimed
  running disagrees with LEP.

### 1.10 The electron–photon vertex

- **(a) Strongest statement.**
  - The paper's PAPER:574 is itself a negative: the trilinear j_μA^μ vertex is "structurally impossible at all orders … Furry
    obstruction".
  - The paper also uses Peierls phases in the downfold (PAPER:495) and in every g computation.
  - The registry: LT-70 Prop 4.2 (proved in the document), LT-71 PROVED (Furry), LT-72 (Z₂ broken inside winding sectors,
    d = 1), LT-77 Thm 6.2 (cos replaced by e^{iΔθ}).
- **(b) What is established.**
  - The parity lemma is correct: cos(Δθ)·(1 + 2cos y)/3 is even in Δθ, so it has no linear term. [DERIVED; LT-70 stored
    coefficient check 0.16665 against 1/6, READER]
  - The consequence is that, in the model's own coupling, the frame "electron" is neutral under the phase U(1).
  - QED's Furry theorem forbids odd-photon closed loops, not the eeγ vertex. So the corpus's "Furry obstruction" is really the
    statement that the matter field carries no U(1) charge. [DERIVED]
  - The coupling used in the Dirac and g computations is a Peierls substitution added by hand: Hofstadter phases (LT-80), and
    the Wilson coupling substituted for the cosine (LT-77 Thm 6.2). [READER, ledger 1]
- **(c) Out or in?** In. The vertex is inserted, not derived.
- **(d) Later.**
  - LT-70 Prop 5.3 (loop-level trilinear) was refuted by LT-71 (2026-02-20).
  - LT-72 reopened the vertex inside winding sectors, but in d = 1 only.
  - The paper (April) keeps both the obstruction and the inserted coupling.
- **(e) Standing.** The model's own coupling forbids the electron–photon vertex. Every calculation that has one put it in.

### 1.11 Alpha as the coupling

- **(a) Strongest statement.**
  - The paper: abstract (PAPER:43-49); PAPER:508-510, "α is not a property of the bound state … It is a property of the
    self-optimizing vacuum"; PAPER:1204-1206.
  - The registry: LT-106, LT-199, LT-186.
- **(b) What is established.**
  - The α formula is a numerical evaluation whose choices are itemised in d1257 §1; 137.032051 is reproduced. [READER;
    reproducer REPRODUCED]
  - The program's own February statements say α and e are not derived:
    - "The fine structure constant value is therefore a matching condition, not a prediction"
      (`electron_photon_coupling_theorem.md:661`) [MEASURED];
    - the charge "is NOT derived from the lattice axioms" (:647) [MEASURED].
  - No document computes α as the strength of the electron–photon vertex in the model. The g − 2 chain types the measured α
    in. Three different "lattice α" values are used as Schwinger references (1/40, 0.0498, and 1/137.03). [MEASURED for the D9
    value; READER for 1/40]
  - The natural coupling of the 2D vortex gas at BKT is of order one. [READER, d1250 §4.8]
- **(c) Out or in?** In, in every electron computation. The formula's output is never connected to the vertex.
- **(d) Later.**
  - 2026-02-20: α is a matching condition.
  - 2026-02-25: R₀⁴ (LT-106).
  - 2026-03-13: VP crossover (LT-199).
  - 2026-06-20: the audit caveat in the abstract (PAPER:49).
- **(e) Standing.** In the electron work α is either a typed input or the output of a separate formula that is never
  identified with the model's charge coupling.

### Summary scorecard

| Property | Comes out of the model? | Carried by which object | Standing |
|---|---|---|---|
| Charge quantization | yes (topology) | phase winding (E1) | standard in 2D; lines in 3D; unit e matched |
| Dirac equation | yes, 2-component, in the chosen hopping model | band particle (E3) | correct nodal-line Dirac cone; (3+1)D structure not realised |
| Spin 1/2 | no (two choices) | frame rotor (E2) | chosen; paper's proof WRONG |
| Statistics | no | E2 | assumed |
| g = 2 | yes, for the pseudospin of E3 | E3 | standard; not for the vortex or frame |
| Anomalous moment | no | none | standard QED at the supplied α; lattice attempts failed |
| Mass | no | E2 (identification) | input |
| Generations / Koide | no | formula | fitted against targets; lattice test failed |
| Photon | identification | phase wave | 2D only; 1 polarisation in 3D |
| Electron–photon vertex | forbidden by the model's coupling | — | inserted by hand |
| α as the coupling | no | — | input or separate formula |

The three objects E1, E2 and E3 are d1250's naming. I confirmed each against its primary text:
- LT-72 Prop 7.2 is HYPOTHESIS, "composite bound-state calculation has not been performed" (vortex_topology:642-650);
- LT-70 Remark 3.4 says the electron field is "a scalar field in the j=1/2 spin sector, not a 4-component Dirac spinor"
  (electron_photon_coupling:420);
- LT-80 says its g = 2 is for the sublattice pseudospin.

[MEASURED]

---

## 2. The progression (February to April 2026)

**12–13 February: the electron as a frame rotor.** The axioms give each site a phase θ ∈ S¹ and a frame R ∈ SO(3).
- LT-43/45 lift the frame to SU(2) and take the j = 1/2 level as the electron (READER).
- LT-44 adds OS reconstruction and statistics "given Postulate 7.5".
- *Added:* spin and mass labels.
- *Assumed:* SU(2) and fermion statistics.

**18–20 February: the phase sector becomes electromagnetism, and the electron becomes a composite.**
- LT-34 and LT-69 read A = −∇θ as the photon (1 degree of freedom in 3D, stated).
- LT-70 finds that the phase–frame coupling has *no* trilinear vertex: only a seagull, a scalar Klein–Gordon electron, a
  Casimir mass, with e and m_e "not derived".
- LT-72 (on a 1D ring) takes charge from the winding and proposes "vortex + frame = electron" as a HYPOTHESIS.
- LT-73 (the 2D square lattice) gives the log-confined vortex gas and BKT.
- LT-74 argues by "structural uniqueness" that the composite is forced, and proves that this square-lattice theory cannot give
  g = 2 (scalar QED).
- LT-76 finds no Dirac cone at a vortex core.
- *Picture:* electron = vortex (charge) + frame (spin), in d = 1–2.
- *Dropped:* any hope of the Dirac equation on the square lattice.

**20 February: honeycomb.**
- LT-77 notices that spin-independent hopping on a bipartite honeycomb gives graphene Dirac cones, and substitutes a Wilson
  coupling to get a vertex.
- LT-80 squares the Dirac Hamiltonian to get g = 2 for the sublattice pseudospin.
- *Picture change:* the Dirac and g = 2 content now belongs to a band particle (E3). The vortex only dresses its hopping.

**22 February: the d-diamond.**
- LT-82/85/87 select the diamond and identify the bond differences with A_d roots (a correct algebraic identity).
- LT-89 gives the d-dimensional bipartite Dirac cone. In d = 3 the zeros form a nodal *line*, with a 2-component cone in the
  normal plane.
- LT-95/97 find that the one-loop vertex correction makes g < 2 and that the velocity flows the wrong way.
- LT-98 tries spin–orbit coupling to get a 4-component Dirac equation and fails (no Cliff(3,1), g_eff = 0.31).
- *Added:* 3D geometry.
- *Dropped:* (3+1)D Dirac via spin–orbit.

**22–25 February: valleys, vortex dressing and the Schwinger campaign.**
- LT-100/101 pair the valleys into a 4×4 form whose matrices close Cliff(4,0) as matrices. The documents say only two
  directions carry velocity and "v₃ needs vortex".
- LT-103/105 let the vortex-dressed CLR lower v_D².
- LT-106 introduces α = R₀(K_eff)⁴.
- LT-107 → LT-122 compute one-loop g − 2 for a *2D* fermion with the measured α typed in, ending in a "CAPSTONE" closure at
  1.000–1.035.
- LT-147–169 then knock out every input: T_eff, lattice size, the K propagator, the velocity regime.
- On the 25th, LT-172B finds the propagator invalid in about 26 files, LT-170H finds F₂(photon) = 0, and LT-175 finds the wrong
  sign.
- *Dropped:* the photon-loop route to g − 2. The registry labels of the dropped chain were not changed.

**1–6 March: the vortex returns as the magnetic object.**
- LT-179/180 measure a ratio of orbital susceptibilities normalised to g = 2.
- LT-183/186 study a vortex ring and define a_e = |da₁|/(2·BW²), compared with a lattice α_D.
- The paper's "g − 2 arises entirely from the K-field response" comes from here.
- *Picture:* the electron is again the vortex (E1). Its moment is a CLR response, with a₁,frozen = 0.

**12–13 March: mass and scale.**
- The Casimir formula is inverted to h = (√3/2)λ_C with m_e as input.
- LT-199 adds one-loop vacuum polarization from Q_match ∝ m_e to bring α to ppb.

**4–5 April: generations and the proton.**
- LT-215 (Koide from three cross-sections) is FALSIFIED.
- The same day, LT-216 builds the BKT-type mass formula M(j) with j = 1/2, 3/2, 5 assigned to path classes.
- LT-218 applies it to a "hedgehog" for the proton.
- *Picture:* the leptons are path classes on the diamond. This is a fourth object, not the Casimir tower (which the same paper
  still states at A10).

**The paper (April 2026)** lists the properties of all four pictures together as properties of "a phase vortex"
(PAPER:1204). It does not say that they belong to different objects, that the composite was never computed, or that the
g − 2 campaign was refuted.

---

## 3. The strongest case that the electron work was "further along and developed", and my judgment

**The case, as its best advocate would write it (record-supported only).**

The electron line is the most worked-out part of the program. In ten weeks it went from a 1D ring to the 3D diamond lattice
and touched every property an electron has:
- charge (topology);
- the Dirac equation (the bipartite nodal line);
- spin (the SU(2) frame);
- statistics (OS reconstruction);
- g = 2 (Clifford squaring, checked on a Hofstadter spectrum at q = 360);
- g − 2 (dozens of one-loop calculations with Ward-identity checks);
- mass (the Casimir gap fixing the lattice spacing);
- generations (two ratios to 0.02%);
- the photon (the phase wave);
- the vertex (the seagull and the Furry obstruction).

Most of these entries have a stored result file that matches its document. The work is mathematically literate:
- the centre-symmetry obstruction, the Cartan-matrix identity, the nodal-line codimension count and the Peierls velocity
  exclusion are correct;
- three of them are now kernel-checked in Lean.

Above all, the program corrected itself. It reported, with artifacts:
- that the square lattice has no Dirac cone at vortex cores;
- that spin–orbit coupling does not give a 4-component Dirac equation;
- that one loop gives the wrong sign;
- that its own g − 2 code had an invalid propagator in 26 files;
- that its Koide cross-section idea was false.

A program that falsifies its own favourite results within days is further along than one that does not. On this record the
electron work is broader, more computed and more self-critical than the skyrmion "knot". It is also more candid about its
inputs than the skyrmion work: the paper states that m_e is its one input (PAPER:1139) and that K_BKT is imported (PAPER:49).

**My judgment.**

- *"Further along" as a body of work:* **yes.** The case above is accurate.
- *"Developed" in the sense of being close to an electron:* **no.** The paper's sentence "A phase vortex … carries quantized
  charge, spin-1/2, chirality, Dirac dispersion, logarithmic confinement, conserved current, tree-level g = 2, and an anomalous
  magnetic moment" (PAPER:1204) is not supported. No single object in the model has these properties together:
  - charge comes from a winding, which is a line in 3D;
  - spin and mass come from a rotor whose spin-1/2 sector is chosen;
  - Dirac and g = 2 come from a band particle with a hand-inserted coupling;
  - the composite was never computed.
- The most developed sub-campaign, g − 2, ended in its own refutation. The paper's replacement for it (F₂ = 0 at v_D² = 1/3)
  is a units artifact.
- Every precise electron number in the paper is an input (m_e), standard QED at the measured α (the 12-digit g), or a formula
  fitted to two targets (the lepton ratios).

**What is real achievement, stated at its true size.**

1. A clean, correct statement of the diamond lattice's band topology:
   - chiral symmetry;
   - a codimension-2 nodal line;
   - |∇f|² constant on the whole nodal set;
   - an anisotropic 2-component Dirac cone in the normal plane;
   - g = 2 for its pseudospin.

   These are standard physics, correctly rederived; parts are in Lean.
2. Correct exact algebra about the model's couplings:
   - no linear term (parity);
   - spin-1/2 frame modes cannot hop under the natural coupling (centre obstruction);
   - the Peierls velocity exclusion;
   - the sum-of-squares no-go.

   Two of these are negative results about the model, which makes them more valuable, not less.
3. A body of honest negatives with stored artifacts that close off several routes:
   - LT-74/76 (square lattice);
   - LT-98 (spin–orbit);
   - LT-95/97 (one-loop sign);
   - LT-149/151/169 (the K-mode closure fails at large L and with a proper propagator);
   - LT-172B/170H (the propagator error, and a photon F₂ of zero);
   - LT-215 (Koide cross-section).
4. The 2D vortex-as-charge picture, which is correct and standard.

---

## 4. The paper against its own scripts

The reproducer coded 111 claim rows:
- 25 reproduced, 1 stored-agrees;
- 21 differ;
- 33 have no script;
- 2 were not checked;
- 29 were settled by arithmetic alone (22 correct, 7 wrong).

Below are the electron rows, with my checks where they carry weight.

**Reproduce:**
- a₁,frozen = 0. Stored −5.7×10⁻¹³ and printed 0. [READER] I reproduced it as a symmetry: for a random 30-site K field with
  random Peierls fluxes, the spectrum satisfies max|E_n(B) − E_n(−B)| = 0 without SU(2) links and 6×10⁻¹⁵ with them
  (SCR/e1_checks.out §3). [REPRODUCED] It therefore holds for any frozen K, vortex or not, as PAPER:1259 itself attributes to
  time reversal.
- |∇f|² = 1 and "v_D² = 1/3" in cubic units (a = 1, |δ|² = 3/16), at 12 random nodal points to 10⁻¹². [REPRODUCED]
- The Clifford closure and the contraction −2 of the hand-built Γ's. These are algebra:
  Σ_α Γ_αΓ_μΓ_α = −(n−2)Γ_μ for any n anticommuting involutions. [REPRODUCED, DERIVED]
- h = (√3/2)λ_C = 334.4 fm. This is circular. [READER]
- The Casimir ratio √5. [READER]

**Differ:**
- **g.** The number 2.002319304355 is g(CODATA α); the lattice α gives 2.002319371075 (PAPER:49, 602, 1159, 1557). [MEASURED]
- **Spontaneous vortex.** The script initialises θ and ω from a circulation profile ("Initialize theta from circulation profile
  (pre-established vortex)", `da1_spontaneous_vortex.py:188-193`). At seed 42 no vortex forms (L = 6: 0 dead bonds; L = 8: 1).
  [MEASURED code; run READER]
- **F₂ conventions.** `vertex_rg_flow.py` uses 1 − 2v_D² with v_D² = 2 and finds F₂ < 0 at every scale (lines 22, 446).
  `vD_eff_measurement.py` uses 1 − 3v_D² with v_D² = 1/3 (lines 10-12) and prints both "PARAMAGNETIC (g > 2)" and
  "DIAMAGNETIC: g < 2" (`RUNS/run_vD_eff_measurement.py.txt:95, 155`). [MEASURED] In consistent cubic units the symmetric-zero
  components are |v_R|² = |v_I|² = 1/2, so 1 − 2v² = 0 there too (SCR/e2_symzero.out). The −3 of vertex_rg_flow comes from
  feeding the Cartan-unit value 2 into the formula. [REPRODUCED]
- **"g-factor window 1.96–2.05"** (PAPER:531, 561). This is not in the paper's folder. It is the LT-179 single run in `CL/out`
  (2.0491 / 1.9622), with g normalised to 2. [MEASURED]
- **Lepton ratios** (PAPER:1143). The paper's own scripts give 1 : 1.0 : 1.0 (koide_d9) and "does NOT give the muon"
  (casimir). [MEASURED]
- **Running α** (PAPER:1165, 1206). Flat 137.03 at M_Z against 128.9. [MEASURED]

**No script:**
- quantized charge "8/8 seeds";
- spin-1/2 of the bound state;
- chirality of the bound state;
- stability in the BKT window;
- V(r) = 2πKn² log(r/a) on this lattice;
- the dead-fraction table (PAPER:460-463);
- the BKT-window v_D² table (PAPER:484-486);
- "v_D = √2 verified to 0.01%".

[READER, reproducer] For the last item, I find √2 holds exactly per component in Cartan units (|v_R|² = |v_I|² = 2.000000),
not to 0.01% (SCR/e2_symzero.out). [REPRODUCED]

**Statements to correct (line, then the smallest honest rewording):**

| Line | Now | Smallest honest rewording |
|---|---|---|
| 43 | "These vortices carry quantized charge, sublattice chirality, and Dirac-like bound states with tree-level g = 2." | "These vortices carry integer winding. The bipartite band structure has Dirac nodal lines whose pseudospin has the standard g = 2; the magnetic moment of a vortex bound state has not been computed." |
| 49, 602, 1159, 1557 | "yields g = 2.002 319 304 355 (11.4 matching digits via standard QED)" | "The QED series at 1/α = 137.032 051 gives g = 2.002 319 371 (a_e 29 ppm high); 2.002 319 304 355 is the same series at the measured α." |
| 387 | "a massless Dirac equation at every point on the nodal line, without any additional input" | "For nearest-neighbour hopping, a two-component Dirac cone in the plane normal to the nodal line (sublattice pseudospin)." |
| 407 | "v_D = √2 (verified numerically to 0.01%)" | "|v_R|² = |v_I|² = 2 at symmetric zeros, exactly, in units with |δ|² = 3/4." |
| 418 | "the lattice achieves exact (3+1)D Clifford structure" | "The four chosen matrices close Cliff(4,0); the band Hamiltonian uses two of them as velocity terms, and the direction along the nodal line has zero velocity." |
| 420-431 | v_D² = 1/3 threshold; "tree-level g-factor is exactly 2" as its consequence | "In cubic units |∇f|² = 1 at every nodal point. The vertex rule F₂ = F₂^Coul(1 − 3v_D²) is assumed, and its zero depends on the unit relating the fermion and photon speeds. Tree-level g = 2 follows from the Dirac form, not from F₂." |
| 470 | "Vortices are not hand-seeded … random phases" | "In the provided script, phases and frequencies start from a circulation profile (da1_spontaneous_vortex.py:188-193)." |
| 499, 503, 1257-1259, 1115 ("Topological Protection") | a₁,frozen = 0 as topological protection | "a₁,frozen = 0 follows from time reversal for any frozen K field: at fixed K the bound state has no linear Zeeman response." |
| 523 | "Exact; 8/8 seeds" | "integer by construction (no seed study supplied)" |
| 524, 559, 1421-1436 | spin-1/2 "DER"; "L²(SO(3)) … j = 0, 1/2, …"; "R → −R" | "HYPOTHESIS: half-integer j requires the SU(2) cover and the fundamental-character coupling, both chosen." Delete the A10 proof (WRONG as written). |
| 531, 561 | "g-factor window 1.96–2.05" | "g := 2χ/χ_uniform (equal to 2 for uniform K); single run L = 16: 1.962–2.049; at L = 16–32, δg from +0.038 to −0.036." |
| 539 | "no other lattice excitation combines charge, spin-1/2, chirality, confinement, and anomalous magnetic moment" | Delete, or: "No single excitation with all of these has been constructed." |
| 560 | row 9 "Electron = confined photon … DER" | "HYPOTHESIS (composite not computed; LT-72 Prop 7.2)" |
| 570 | "Score: 12/14 resolved (3 ID + 5 STD + 2 DER + 2 COND + 1 OPEN)" | "3 ID + 6 STD + 2 COND + 1 OPEN + 2 HYPOTHESIS" (the table has six STD rows: 4, 5, 6, 12, 13, 14) |
| 1106-1108 | "Dirac equation emergence PROVEN", "Cliff(4,0) PROVEN", "v_D² = 1/3 (tree-level g = 2) PROVEN" | "Nodal-line Dirac cone PROVEN (tight-binding)"; "Cliff(4,0) matrix identity"; "|∇f|² = 1 (cubic units) PROVEN; threshold reading HYPOTHESIS" |
| 1143 | "reproduces the observed lepton mass ratios" | "A formula whose discrete choices were made against the measured ratios reproduces them to 0.02%; the lattice cross-section test gave equal masses." |
| 1396 | "|∇⊥f|² = 1 in units where |δ_μ| = 1/√d" | "… in cubic units a = 1 (|δ| = √3/4); with |δ| = 1/√3, |∇f|² = 16/9" (WRONG as written: REPRODUCED 1.777…) |
| 1400 | "enhanced to v_D = √((d+1)/2) by the extra discrete symmetry … (verified numerically to 0.01%)" | Delete. |∇f|² is identical at every nodal point; the difference is units and the definition of v_D. |
| 1434 | "m_{3/2}/m_{1/2} = √5 … ground state well-separated" | Add: "This predicts a j = 3/2 state at 1.14 MeV; the companion Koide work instead assigns j = 3/2 to the muon." |
| 1204 | the property list for "a phase vortex" | "In this model the phase vortex carries integer winding and (in 2D) logarithmic binding; spin 1/2, Dirac dispersion and g = 2 belong to separate sectors not yet combined into one bound state." |
| 1206 | "its value, its RG running, and its role in the QED series" | Drop "its RG running" (the flat 137.03 at M_Z conflicts with 128.9). Keep "the QED series" only as "evaluated with the lattice α". |
| 1210 | "All numerical results are reproducible from the provided scripts" | "Except: the r* = 5.8927 run set, the Fiedler two-clique scan, the K_bulk table, the g window and the lepton ratios, for which no script is provided." |

---

## 5. What should go into Lean, and as what

### 5.1 What Lean already holds (all registered in `FD/generated/registry.yaml` and imported in `FD/Foundation.lean:205-208`) [MEASURED]

| Lean theorem | File | Content | Electron reading |
|---|---|---|---|
| `chiral_anticomm` | `Foundation/Rung2_Matter_3D/Dirac.lean:30` | {Γ, [[0,f],[f̄,0]]} = 0 | chiral grading of any bipartite Bloch H |
| `pauli_anticomm_xy`, `pauli_sq_x` | Dirac.lean:42, 47 | {σx, σy} = 0, σx² = 1 | a Pauli identity; labelled "g = 2 root" |
| `peierls_exclusion` | DiracVelocity.lean:51 | σxMσx + σyMσy = 2a·I − 2e·σz | LT-97 Thm 3.1, exact |
| `vD_sq_ge_third`, `contraction_nonpos`, `contraction_zero_iff_uniform` | DiracVelocity.lean:74, 81, 88 | Σw = 4 ⇒ Σw²/12 ≥ 1/3, with equality iff uniform | LT-101 no-go *on a carried identity* |
| `codim_two_kernel`, `_dirac_points`, `_nodal_line`, `_nodal_surface` | CodimTwo.lean:39-60 | surjective ℝ-linear ℝ^d → ℂ has (d−2)-dim kernel | point / line / surface |
| `diamond_dot_offdiag`, `diamond_normSq`, `diamond_sum_zero` | Diamond.lean:28-37 | integer bond vectors: δ_i·δ_j = −1, \|δ\|² = 3, Σδ = 0 | geometry |
| `vortex_marginality` and 10 others | Rung0_Substrate/VortexMarginality.lean | sign analysis of (πK − 2)log(R/a), etc. | 2D vortex free energy; K_BKT imported |
| `K_BKT`, `pi_mul_K_BKT` | Rung1_EM_2D/Critical.lean | 2/π as an import | — |

Two small corrections inside Lean:
- The DiracVelocity header (line 21) gives "δ_j·δ_k = (3δ_jk − 1)/16". With Diamond.lean's integer vectors (|δ|² = 3,
  off-diagonal −1), the cubic-unit product is (4δ_jk − 1)/16. The proof is unaffected, since the identity is carried.
  [DERIVED]
- The node title for `pauli_anticomm_xy` ("the tree-level g = 2 root") should say "Pauli relation; the g = 2 of a 2D Dirac
  pseudospin follows from it". LT_MAP's "✓ (full)" for LT-80 and LT-89 should be "◐".

### 5.2 Exact results ready to state and prove now, in order

1. **Nodal-gradient identity (discharges DiracVelocity's carried input (i)).**
   - *Statement.* For δ : Fin 4 → ℤ³ as in Diamond.lean, weights w : Fin 4 → ℂ, f(k) = Σ_μ w_μ e^{i k·δ_μ} and
     ∇f(k) = i Σ_μ w_μ δ_μ e^{i k·δ_μ}:

         ‖∇f(k)‖² = 4 Σ_μ |w_μ|² − |f(k)|²

     so at any zero of f, ‖∇f‖² = 4Σ|w_μ|².
   - *General simplex form.* ‖∇f‖² = s(1 + 1/d)Σ|w|² − (s/d)|f|² for δ_μ·δ_ν = s[(1 + 1/d)δ_μν − 1/d].
   - *Corollaries to record:* |∇f|² is the same at every nodal point (no point is "enhanced"); in cubic units (δ/4) it is 1 for
     uniform weights, and in A_d units (δ/2) it is 4.
   - *Proof.* Expand the double sum and use `diamond_dot_offdiag` and `diamond_normSq`.
   - *Status.* REPRODUCED numerically (SCR §1).
   - *Cost.* About a day.
2. **Rank-2 velocity of the valley-paired Hamiltonian.**
   - *Statement.* For real weights f(−k) = conj f(k). If f(k₀) = 0 and df_{k₀} is surjective, there is a unit vector t with
     D_t f(k₀) = 0 = D_t f(−k₀). Hence ∂_t H₄(k₀) = 0 for H₄ = diag(h(k₀ + q), h(−k₀ + q)).
   - *Corollary to record:* the span of the velocity matrices has dimension ≤ 2. The four-matrix Cliff(4,0) closure is a
     separate matrix identity, `Γ` ↦ `decide`.
   - *Rides:* `codim_two_nodal_line`.
   - *Cost.* 1–2 days.
3. **Contraction lemma.** For n pairwise-anticommuting involutions Γ_α in any ring, Σ_α Γ_α Γ_μ Γ_α = −(n−2)Γ_μ. This makes the
   paper's "universal −2" visibly algebraic. *Cost.* Hours.
4. **Corrected squaring identity (the actual g = 2 algebra).**
   - *Statement.* In a ring containing τ_x, τ_y, τ_z with τ_x² = τ_y² = 1, τ_xτ_y = iτ_z = −τ_yτ_x, and elements a, b commuting
     with the τ's:

         (τ_x a + τ_y b)² = a² + b² + iτ_z(ab − ba)

     If ab − ba = ieB, this equals a² + b² − eBτ_z. Adding mτ_z: H² = v²(a² + b² − eBτ_z) + m².
   - This replaces the use of the Pauli relation alone as the "g = 2 root". It also fixes LT-80's factor-2 slip.
   - *Cost.* Hours to a day.
5. **Spectral evenness (the honest content of a₁,frozen = 0).**
   - *Statement.* If H(B) is Hermitian and H(−B) = U·conj(H(B))·U* for a unitary U, then H(B) and H(−B) have the same
     characteristic polynomial. Therefore every symmetric-B polynomial fit of the sorted spectrum has zero odd coefficients.
   - Record it as a symmetry identity, not as topological protection.
   - *Cost.* About a day.
6. **No linear term (LT-70 Prop 4.2 / LT-71, queue #7).**
   - *Statement.* For F(x, y) = cos x · (1 + 2cos y)/3, F(−x, y) = F(x, y). Hence every odd x-derivative of F at x = 0
     vanishes, for every y.
   - Record as: "in the cosine-coupled model the frame field carries no U(1) charge at any order".
   - *Cost.* Hours.
7. **Centre obstruction (LT-116 Thm 2.1, queue #11).**
   - *Statement.* Let G be a group with a central element c, μ a measure invariant under g ↦ cg, w integrable with w(cg) = w(g),
     and χ with χ(cg) = −χ(g). Then ∫ w·χ dμ = 0.
   - Instantiate later for SU(2), c = −I. It needs no SU(2) character theory to state abstractly.
   - *Cost.* About a day.
8. **X-point expansion (LT-100, queue #5).** f(X + q) = −q_x − (i/4)q_y q_z + O(|q|³) in cubic units. The coefficients are
   READER; the prover should check them. *Cost.* About a day.

### 5.3 Numeric certificates (recomputed numbers with their inputs named)

| Cert | Inputs | Output | Caveat to carry |
|---|---|---|---|
| QED g at a given α | α (lattice 137.032051 *or* measured), C₁…C₅, a_had, a_ew (measured/SM) | g(lattice α) = 2.002319371075; g(CODATA) = 2.002319304355 | the 12-digit paper value is the CODATA branch |
| Lepton formula (LT-216) | K_BKT = 2/π (IMPORTED), z = 4 (SELECTED), ε = R₀², exponent zR₀⁴, j = (1/2, 3/2, 5), τ shared-bond rule (SELECTED against targets) | 206.7210 (−229 ppm), 3477.772 (+156 ppm), Q = 0.666697; needed: exponent 0.033948, j(j+1) 29.7183 | print the "needed" values beside the used ones |
| Proton (LT-218) | as above + hedgehog 15 + zV(1 + K_BKT ε) (added after the −140 ppm residual) | 1836.1616 (+4.86 ppm) | one-number fit |
| Lattice spacing | m_e (MEASURED), ħ, c | h = 334.4 fm | a definition, not a prediction |
| LT-179/180 susceptibility ratios | stored χ values | g := 2χ/χ_u: 2.049/1.962 (L = 16); δg trend | normalised to 2 by definition |

### 5.4 Record as refuted or negative

1. LT-74 Thm 5.1 / LT-76: no g = 2 and no Dirac cone at vortex cores on the square lattice (valid negatives).
2. LT-98: spin–orbit gives no Cliff(3,1).
3. LT-95/97: one-loop g < 2 for the d-diamond 2D model.
4. LT-107: stored 5/8 and 0.94%, not 8/8 and 6.05%.
5. LT-113–122 and LT-147–151: the invalid propagator (LT-172B). LT-122's closure should be relabelled ARTIFACT/REFUTED, with its
   1-byte primary document noted.
6. LT-175: wrong sign.
7. LT-180: anti-QED trend.
8. LT-186: not a Schwinger result (α_D ≠ α, one r_clr).
9. LT-215: FALSIFIED (already recorded).
10. The Casimir tower for the muon and tau (the script's own conclusion).
11. Paper A10 (spin) and A-vD (normalisation): WRONG as written.
12. LT-160: ARTIFACT_RISK, already labelled.

### 5.5 Open hypotheses to name (each a `HYPOTHESIS` node with its statement)

- **H-COMPOSITE.** A bound state of a unit vortex with a j = 1/2 frame excitation exists, is gapped, and carries both
  (LT-72 Prop 7.2).
- **H-SU2-FUND.** The frame variable is SU(2)-valued and the action uses the fundamental character (LT-44 Postulate 7.5;
  LT-116 l.176).
- **H-STAT.** The j = 1/2 frame quanta obey Fermi statistics (needs a nonlocal operator or a topological term).
- **H-VERTEX.** F₂ = F₂^Coul(1 − 3v_D²), with v_D in units of the photon speed. This is DiracVelocity's carried input (ii),
  together with the unit relation that makes 1/3 meaningful.
- **H-KCLOUD.** a_e := |da₁|/(2·BW²) is the anomalous moment.
- **H-GEN.** Lepton path classes n = 1, 3, 10 with j_max = n/2, and the mass law M(j).
- **H-ALPHA-VERTEX.** The α of the alpha formula is the model's electron–photon coupling.
- **[H-STIFF].** Already named.

### 5.6 Check against the July queue and current Lean

From the July queue (REGISTER_TRIAGE §1):
- #3 (LT-97) is done: `peierls_exclusion`.
- #6 (LT-101) is half done: `vD_sq_ge_third` sits on a carried identity, which item 1 above discharges.
- #5 (LT-100), #7 (LT-71) and #11 (LT-116) are open; they are items 8, 6 and 7 above.
- #9 (LT-87, Cartan) is open and electron-adjacent.

LT_MAP (2026-07-08) still shows LT-97 and LT-101 as "—" although DiracVelocity.lean holds their cores. The triage's
instruction that the g − 2 magnitude is "a no-go, record the negatives" is right, and §5.4 implements it.

---

## 6. Disagreements, and who is right by the primary file

1. **LT-107: document or stored file?**
   - Ledger 1 found the stored file at 5/8 (0.94%) and could not order it against the document. Registry and triage repeat
     the document's 6.05% ("HOLY GRAIL").
   - Primary: the JSON reads `n_pass` 5, `all_pass` false, g − 2 = 1.0897×10⁻⁵, and its UV test changes sign across grids.
     The JSON's mtime is Feb 25 and the document's is Feb 23.
   - **The stored file is the later record.** The 6.05% should not be quoted. [MEASURED]
2. **Where "1.96–2.05" comes from.**
   - The reproducer: "in no script/stored file". Reader 3: the LT-179 endpoints.
   - Primary: `CL/out/lt179_vortex_gfactor.json`, g_frozen 2.0491 and g_living 1.9622.
   - **Reader 3 is right.** The reproducer searched only the paper folder. Both agree that no paper script produces it.
     [MEASURED]
3. **LT-80's derivation.**
   - Ledger 1: a factor-2 slip. d1250: "correct and standard".
   - **Both are right.** The displayed algebra is wrong in two compensating places (g_factor_prediction.md:56, 64-70, 125);
     the result is standard. [MEASURED, DERIVED]
4. **LT-80 and LT-89 as "✓ full" in LT_MAP.**
   - Against it: Dirac.lean's own header ("does NOT derive … the full g=2 magnetic-moment computation") and the registry
     note ("algebraic kernel only").
   - **Dirac.lean is right**; the entries should be ◐. [MEASURED]
5. **Which value LT-97 is about.**
   - REGISTER_TRIAGE #3 calls LT-97 "v_D² = 1/3". DiracVelocity.lean says LT-97's critical value is 1/2 (v_D = 1/√2) and
     that 1/3 is LT-101.
   - **The Lean file is right about attribution.** Both thresholds are the same nodal identity in different contraction
     conventions: in cubic units the symmetric-zero components are 1/2 each, and the 3-direction average is 1/3 (SCR §1,
     e2). [MEASURED, REPRODUCED]
6. **The paper's normalisation in A-vD.**
   - The reproducer called it "unproven". d1250 called the scale "open".
   - **It is WRONG as stated.** With |δ| = 1/√3, |∇f|² = 16/9. The value 1 holds with |δ|² = 3/16 (cubic edge 1).
     "Enhanced at high-symmetry points" is also WRONG: |∇f|² is constant on the nodal set.
   - LT-101's own Result 7.3 calls the threshold "coordinate-independent because it is a ratio", while its line 205 lists
     v_D² ≈ 2.0 in another embedding. The line 205 statement is the correct one. [REPRODUCED, MEASURED]
7. **The LT-122 closure.**
   - The registry still says EMPIRICALLY_SUPPORTED, "CAPSTONE … zero fitted parameters" (REG:2664-2667).
   - Ledger 2, REGISTER_TRIAGE and d1250 call it contradicted.
   - Primary: the 1-byte document; LT-172B's journal (an invalid propagator in about 26 files; "the 82% ceiling is
     invalidated").
   - **The audits are right and the registry is stale.** Ledger 2's open question about the factor of 2 in comparing 2F₂ with
     α/2π is moot, because the kernel itself is invalid. [MEASURED]
8. **Ledger 2's reading of the 82%.** Ledger 2 inferred that the 82% "was later read as a small-grid artefact of
   extrapolation". The primary record gives a more basic reason: the m·I₂ propagator (LT-172B). [MEASURED]
9. **LT-73's slope label.** Ledger 1 repeats the document's "12.599 vs 2πK = 12.566 at K = 1". 2πK at K = 1 is 6.283;
   12.566 = 4π. d1250 flagged the factor of 2 as an unresolved convention. **The label is wrong as written.** Which energy
   convention was meant is not settled. [DERIVED]
10. **"g − 2 sector" in this brief.**
    - The brief names `FD/docs/G2_SECTOR_G_2026-07-05.md` "the g − 2 sector". It contains no mention of g − 2, anomalous,
      Schwinger, magnetic or electron (grep count 0). It concerns the constraint function g of the K split. [MEASURED]
    - Its relevance here is its finding that no coupling wall produces K_bulk = 16/π²: the bulk sits near 2.16, which matches
      the reproducer's 2.05–2.10.
11. **The a₁,frozen meaning.**
    - The paper calls it topological protection (PAPER:499); A3 attributes it to time reversal. The reproducer and d1250 say
      it holds for any K.
    - **They are right.** I reproduced the evenness with and without SU(2) links.
    - One further point none of them made: with SU(2) links, levels can be Kramers pairs. A sorted-eigenvalue fit then
      returns a₁ = 0 even if the pair splits linearly. The stored frame run's a2_frozen = −1.17×10⁶ at B ≤ 10⁻³
      (`d9_frame_gfactor_L8.json`) is the size such a hidden |B| term would show. That is not established. It is a check
      worth making (§7).
12. **d1257's "base = π/z drops a factor 2."** By equipartition the Gaussian nearest-neighbour variance is 2G_diff/K = 2/(zK).
    **d1257 is right.** This touches the electron only through α in the QED evaluation of g. [DERIVED]

---

## 7. What would most change the picture (in order of value for effort)

1. **Errata pass on the paper and registry.** This means the §4 table, and relabelling LT-115–122, LT-147–151, LT-163/164,
   LT-216 and LT-218. It settles what the published record claims. *Cost:* hours.
2. **The Lean items of §5.2, steps 1–7.** These turn the program's correct exact algebra into kernel facts. They make the unit
   dependence of "1/3" and the two-direction Clifford structure explicit, and they record the no-vertex and centre obstructions
   as theorems. *Cost:* about a week in all.
3. **A degeneracy-aware Zeeman test of the frozen bound state.** Track the lowest Kramers pair, not the sorted lowest level,
   in the existing downfolded Hamiltonian at fixed K, and fit the splitting linear in B. This settles whether the bound state
   has a magnetic moment at all at fixed K, and if so its g in units of the bound state's own e/2m_eff. It also explains the
   stored a2_frozen. *Cost:* about a day with existing code.
4. **A pre-registered second number from the lepton formula.** Use the next path class, or a quark or neutrino ratio, with
   no new choices; hash it before comparison. This settles whether M(j) has predictive content beyond the two ratios it was
   built on. *Cost:* hours.
5. **The composite calculation (H-COMPOSITE).** Build the vortex + frame Hamiltonian with the paper's own coupling, and check
   whether any gapped bound state carries both winding and a half-integer frame representation, using the fundamental
   coupling. This settles whether the paper's "electron" exists in the model at all. *Cost:* weeks.

---

## Files

- This report: `/Users/parzival/workspace/foundation-runs/research_2026-11-13/registry/ELECTRON_ADJUDICATION.md`
- My computations:
  - `/Users/parzival/workspace/foundation-runs/research_2026-11-13/registry/electron_scratch/e1_checks.py` and `e1_checks.out`:
    the nodal identity in three units, the valley velocity matrices, spectral evenness, and the lepton/proton formula with
    "needed" values;
  - `/Users/parzival/workspace/foundation-runs/research_2026-11-13/registry/electron_scratch/e2_symzero.py` and
    `e2_symzero.out`: symmetric-zero velocities in Cartan and cubic units.
- No repository was written to. No git command was run. No lattice dynamics were run.
