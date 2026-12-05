# Claude Fable 5.2 Round-2 Adversarial Cross-Analysis — `4-Diamond` ($A_4 = SU(5)$) & Post-Audit Wave (2026-12-04)

- **Model:** `claude-fable-5-2` (`--effort high`)
- **Input Dossier:** `foundation/docs/CROSS_ANALYSIS_DOSSIER_R2_2026-12-04.md`
- **Date:** 2026-12-04

---

# Round-2 adversarial cross-analysis

**Status.** This is based on the dossier text alone. I had no file or shell access this session, so none of the EXP-LP or Module numbers are independently verified, and nothing was written or changed (no plan file either). Tags: **[T]** = short derivation you can check by hand or in Lean; **[L]** = literature from memory, verify before citing; **[C]** = conjecture or prediction.

**Verdicts.**
1. 4-Diamond's S₅ protection is real for matter and the photon, but it does not protect the graviton. Only diffeomorphism invariance does, and your own numbers show that is broken at O(1).
2. The representation-split hatch is a 3-parameter fit of 3 numbers, and your own c_F table rules out the shared-N₅ version.
3. The publishable items are the cosmology paper, the formalization, and a lattice-symmetry paper. The sharpest open risk is the spin-2 Ward identity.

## 1. 4-Diamond Route D′

**The 4.1% shear does not radiate into dim-4 through loops. The splitting is allowed at tree level unless diffeomorphism invariance holds. [T]**

- **Matter and photon are safe.** V (the 4-dim rep of S₅) is irreducible, so rank-2 invariants are ∝ δ. Λ²V is the irreducible 6-dim rep, so Sym²(Λ²V) has one invariant, F². Together with exact lattice U(1), Collins-type percolation of cutoff-scale violation into dim-4 is blocked.
- **The graviton is safe only if gauge-invariant.** The only linearized-gauge-invariant two-derivative Lorentz-violating operator is the s̄^{μν} type (traceless symmetric) [L: Kostelecký–Mewes]. Sym²V = 1⊕4⊕5 has no singlet in the traceless part, so with diffeomorphism invariance c₊ = c× = c_γ exactly.
- **Without it, S₅ allows O(1) splitting.** S₅ alone admits 11 independent two-derivative quadratic forms in h_μν, against 4 for O(4) and 1 for Einstein–Hilbert. One of the extras is k²|h₄|² ≠ k²|h₅|², which is exactly a +/× splitting at order k².
- **At zero derivatives the crystal has 3 elastic constants.** Sym²(Sym²V) has 3 invariants (the 1, 4 and 5 blocks), against GR's single √g term. That means two shear moduli that must vanish, in addition to the cosmological-constant tuning.
- **Your data already shows the symptom.** c_R(HK)/c_R(TT) is 1.88 on 4-Diamond, 1.77 for standard domain-wall, and 0.80 for Symanzik. In a diffeomorphism-respecting regulator this is one number; here the ratio even flips with the regulator.
- **Consequence:** Λ/M̄_Pl = 0.852 versus 0.622 is a failed Ward identity, not two estimates of one quantity.
- **Decisive test:** resolve the h–h polarization tensor by S₅ irrep and compare the k² coefficients of the 4-block and 5-block as k→0. They must agree to the same ~1e-16 as your U(1) Ward identity. GW170817 allows about 1e-15 [L].

**Osterwalder–Schrader positivity: three structural obstructions on the 20-root operator. [T]**

- **Only 10 mirror planes exist.** Every reflection in Aut(A₄) = S₅×Z₂ is a root reflection. (A reflection has trace 2 on V; χ_V(σ) = fix(σ)−1 forces transpositions, and −σ would need fix = −1.)
- **Time hops reach two layers.** Slicing ⊥ a root α, the 20 roots have heights {±2: 1 each, ±1: 6 each, 0: 6}.
- **No link-reflection planes.** Mirror planes sit only on integer layers, which contain sites.
- **The Wilson projectors do not commute.** The 7 forward hops carry (r − γ·α̂ᵢ) for 7 different directions, so no single P± halves the propagating components. The standard r=1 proof therefore does not transfer.

Prediction for EXP-LP-042 [C]: positivity at best for T² or a two-layer transfer matrix, with extra cutoff-scale poles (complex pairs or negative residues) in det D(k_t = iE, p). The Symanzik variants certainly have them [L: Lüscher–Weisz]. In lattice QCD these decouple as a→0. Here a = ℓ_Pl is physical, so they are Planck-mass ghosts and the "UV completion" claim fails even though the infrared is unaffected.

**Possible operator mismatch. [T, conditional on your definitions]**

- The bipartite nearest-neighbour operator Σₐ Γ(eₐ)e^{ik·eₐ} with Γ = γ·eₐ is singular wherever W·W = (5/4)Σpₐ² − (1/4)(Σpₐ)² = 0, with pₐ = e^{ik·eₐ}.
- That holds at Γ and at the 24 points where p is a permutation of the fifth roots of unity. There |W|² = 25/4 ≠ 0 and dF has real rank 2, so these are 2-dimensional nodal surfaces, not Dirac points. Scalar hopping Σpₐ = 0 has the same problem.
- So the girth-6 hexagon theorem (bipartite nearest-neighbour hopping) and the Dirac cone (20-root Wilson) may live on different operators. Audit that κ_LIV ≡ 0, the κ⁶ result, c_F/c_R and the positivity test all use one operator [L: Creutz; Bedaque–Buchoff–Tiburzi–Walker-Loud 2008 hit this wall].

**Wick rotation is not a separate problem; it is the positivity problem.** One check is needed: confirm that −1 (inversion, which swaps sublattices) is exact in the full operator. If it is broken, the S₅-invariant cubic tensor Σeₐeₐeₐ permits dim-5 fermion operators suppressed by only one power of M_Pl.

**A₄ is not the isotropy optimum. [T]** W(F₄) has invariant degrees 2, 6, 8, 12, so there is no quartic invariant: the O(k⁴) spread is 0%, against your 40.85%. Sym²₀V is an irreducible 9 under W(F₄), so there is no 4⊕5 split and only 2 elastic constants. F₄ also has single-layer time hops. [L: Celmaster 1982; Neuberger et al. F₄ Higgs work.] "A₄ = SU(5)" is a Dynkin-diagram coincidence: the spacetime point group does not act on gauge indices.

## 2. Representation-split hatch

**It is not predictive. [T]** Your w is just the inverse of the per-generation Dynkin matrix:
- 1/α₃ = w_Q + w_ud
- 1/α₂ = (3/2)w_Q + (1/2)w_L
- 1/α₁ = (1/10)w_Q + w_ud + (9/10)w_L

I reproduce (30.09, 22.87, 8.12) exactly. Positivity is an open cone (for example a₂ > (5/3)(a₃ − a₁), i.e. 49.2 > 33.0), so it is no test. The grouping (Q | u+d | L+e) was chosen to make the system square: honest counting is 5 stacks per generation, and it cuts across both SU(5) multiplets, so the 3/8 and the hypercharge normalization lose their explanation.

**The shared-N₅ version is ruled out by your own data. [T]** c_F(M₅) spans 0.82–0.95 (standard) and 1.26–1.67 (Symanzik), a maximum spread of 1.16× and 1.33×. The hatch needs 3.71×. This assumes w_r = c_F(M₅,r)·N₅.

**Rep-dependent widths fail differently.**
- **With 4D-localized, s-independent gauge fields:** gauge invariance is fine, because the fifth dimension is just flavour space. But the Chern–Simons term vanishes identically, each stack is vector-like, and every mirror remains. The construction does not know the Standard Model is chiral.
- **With any inflow-based chirality mechanism** [L: Grabowska–Kaplan; Kaplan 2023]: the slab where the lepton stacks have ended carries uncancelled Chern–Simons terms per generation, SU(2)²U(1) = +1/2 and U(1)³ = −3/4. It also has 3 SU(2) doublets, which is odd, so Witten's anomaly applies. [T] The lepton mirror wall is then anomalous on its own and cannot be symmetrically gapped locally.

**Mass ordering is backwards. [T/C]** Wall-to-mirror tunnelling gives a mass of about Λ·e^{−γN}. Leptons have the thinnest stack but need the smallest mass: m_e/M̄_Pl = 2×10⁻²² requires γN_L > 50. At your lock M₅* = 0.535 the free-field γ = −ln(1−M₅) = 0.77, so N_L > 65. Gauge-field roughness adds a non-exponential residual on top.

## 3. Publishable now versus the open risk

| Rank | Item | Venue and condition |
|---|---|---|
| 1 | F(K)R cosmology + E=12, N=0 birefringence + LiteBIRD ratio 0.61–0.63 | Phenomenology paper. Headline the conservative-dust 2.9–3.9σ. Disclose that E=12 was chosen after E=16 died. State whether the sign of β is predicted. |
| 2 | Lean foundation | Formal-methods venue. State each theorem in plain mathematics; most are textbook facts (Schur, centralizers), so the contribution is the formalization. |
| 3 | Lattice symmetry versus Lorentz violation | hep-lat paper: the O_h×Z₂ O(1) violation (EXP-LP-037), the S₅ protection, and the graviton counting above. Must include the F₄ comparison and prior art. |
| 4 | Zero-Kleinman metamaterial | Only once the design is checked by someone who can build it; it is independent of everything else. |
| Not yet | Route D′ "EM + gravity unification" | α is an input (N₅* = 57.27 is not an integer; M₅ is tuned). Λ ~ g·M_Pl is dimensional analysis with a scheme-dependent coefficient. |
| Not yet | Rep-split hatch, horizon echoes, 3D Regge–Sakharov | The hatch is dead as a prediction. A 1.4% reflectivity is below echo-search reach [C]. 3D gravity has no propagating graviton, so it does not test the hard part. |

**Single sharpest risk: the spin-2 Ward identity on a rigid lattice.** A fixed crystal gives phonons with 3 elastic constants and 11 kinetic structures, where GR needs 1. S₅ protection needs a rigid lattice; diffeomorphism invariance needs a dynamical one (Regge-type sums), which destroys S₅. Your two best structural results sit on opposite sides of that fork. Run the transversality test on Π^{μν,ρσ} before anything else in the gravity sector.
