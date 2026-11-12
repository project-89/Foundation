# The electron as a phase vortex: what the mathematics supports

Researcher report, 2026-11-12. Task: vortex mathematics (charge, interaction, gauge field, mass, spin, statistics, g-factor, alpha, and "the CLR holding the vortex as a topological knot").
Corpus: `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice` (written CL below). Lean: `/Users/parzival/workspace/foundation-lean-integrate2/Foundation`.
Scripts and outputs: `/Users/parzival/workspace/foundation-runs/research_2026-11-12/vortex_math/` (numpy only, each run under 3 minutes, single thread). No repository was modified. No organism run was made.

Evidence labels: PROVED (Lean, named), MEASURED (corpus data file traced), REPRODUCED (my script), DERIVED (my or textbook mathematics, shown here), ASSERTED (stated in the corpus without a working derivation), WRONG (with the reason), NOT FOUND.

---

## 0. The answer in brief

1. In two dimensions the core of the idea is right, and it is standard physics. A vortex of a phase field in 2D behaves exactly like an electric charge in a 2+1-dimensional world: the winding is an integer, it is conserved except by pair creation, opposite windings attract with a logarithmic potential (the 2D Coulomb law), and the phase wave plays the photon. This is an exact duality, known since the 1970s. DERIVED, REPRODUCED (section 4.1 and 4.2).
2. It does not carry over to the 3+1-dimensional electron. In 3D a U(1) phase cannot have point defects at all (π₂(S¹) = 0). Its vortices are lines and rings. Two small rings interact as dipoles, falling off as 1/d³. They do not attract as 1/r. A ring's energy grows with its size (about πK × perimeter × log size), so it has no fixed size and no rest mass. DERIVED, REPRODUCED (section 4.2, 4.4).
3. Spin one half, Fermi statistics and g = 2 do not come from the vortex anywhere in the corpus. Spin 1/2 is put in by choosing double-valued wavefunctions for a separate frame rotor. The fermion statistics argument applies a theorem outside its scope. The "g = 2" result belongs to a graphene-like band fermion, not to the vortex. The vortex "g-factor" of LT-179 is equal to 2 by definition. The 9-digit g-factor is the QED series with a supplied alpha (section 4.5 to 4.7).
4. The Lean no-go `vD_sq_ge_third` is a correct four-line sum-of-squares fact. It rules out one thing: static, direction-dependent, mean-preserving reweighting of the four diamond hoppings cannot make the carried vertex factor 1 − 3v_D² positive. It leaves open overall-scale changes (which is how the earlier "paramagnetic BKT window" arose), spatially varying hoppings, fluctuation corrections, and the vertex formula itself, which is not in Lean. PROVED for the algebra; the physics links are carried (section 4.7).
5. The CLR does not hold the vortex as a knot. Its per-bond rule (K = 0 when cos Δθ ≤ 4/r) digs a dead hole at the vortex core. With the couplings frozen, that hole pins the vortex behind a barrier of about 4.6 to 6 times the bulk coupling. That is ordinary pinning, not topology. The same rule also has fixed points where the whole winding sits on a strip of dead bonds and the phase field is flat. On a 26 × 26 lattice these states score lower on the CLR's own potential than the pinned vortex. So the CLR can absorb the vortex into the coupling field rather than hold it. REPRODUCED (section 5.3).
6. None of the corpus's "Skyrmion" or "knot" results measures a topological charge. The D9 density sums to about zero for a genuine degree-one hedgehog: it cancels at leading order because orientation signs are missing. Haar-random frames score five times higher than the reported "Skyrmion". The LT-195 "M_sky = 330" is a coherence-capital deficit with no topology in it. The LT-193 "emergent Skyrme term" has the wrong sign to stop collapse. REPRODUCED and DERIVED (section 5.2).

"We were very close" holds for the 2D picture, which is real and exact. It does not hold for the electron, where every property beyond charge quantisation is either missing or supplied from elsewhere.

---

## 1. What was read

| File (under CL unless noted) | Id | Git date (first) | Role |
|---|---|---|---|
| papers/opus_45/coherence_energy_matter.md §15 | — | 2025-12-06 | first "electron = toroidal PLM" hypothesis |
| papers/opus_45/coherence_origin_of_spacetime.md §4.2, §12.2 | — | 2025-12-03 | "mass as coherence knot"; "fermions are defects" |
| papers/current/lattice_theory/em_bridge_theorem.md | LT-34 | 2026-02-12 | A = −∇θ as "gauge potential" |
| …/action_scale_theorem.md | LT-41 | 2026-02-12 | L = nħ from π₁ |
| …/frame_quantization_theorem.md, universal_cover_selection_theorem.md, os_reconstruction_theorem.md | LT-43/45/44 | 2026-02-12/13 | spin 1/2 and statistics from the SO(3) frame |
| …/electron_photon_coupling_theorem.md | LT-70 | 2026-02-20 | electron = j = 1/2 frame excitation; mass formula |
| …/vortex_topology_dynamical_charge.md | LT-72 | 2026-02-20 | charge = winding; WvdM bridge |
| …/2d_vortex_physics_bkt_theorem.md | LT-73 | 2026-02-20 | 2D log energy, pair potential, BKT, "vector photon" |
| …/emergent_dirac_vortex_core.md | LT-76 | 2026-02-20 | no Dirac cone at vortex cores (negative) |
| …/coulomb_gas_schwinger_correspondence.md | LT-78 | 2026-02-20 | "R₀ = I₁/I₀ is the vortex fugacity" |
| …/3d_loop_gas_polyakov_dasgupta_halperin.md | LT-79 | 2026-02-20 | 3D loops, "XY ↔ compact QED₃" |
| …/g_factor_prediction.md | LT-80 | 2026-02-20 | g = 2 on honeycomb |
| …/vector_photon_promotion_theorem.md | LT-95 | 2026-02-22 | Coulomb/Peierls vertex split |
| …/vortex_clr_equilibrium_theorem.md | LT-105 | 2026-02-25 | per-bond CLR at a vortex; "BKT window" |
| …/shannon_sensitive_clr_theorem.md | LT-174 | 2026-02-25 | Fiedler term revives dead core bonds |
| …/living_lattice_g2_theorem.md, self_consistent_ward_g2_theorem.md | LT-117/114 | 2026-02-25 | lattice g − 2 attempts |
| …/vortex_gfactor_orbital_current_theorem.md | LT-179/180 | 2026-03-01 | "vortex g-factor" |
| …/thermal_clr_derivation.md §8 | LT-193 | 2026-03-06 | "CLR-generated Skyrme term" |
| …/spontaneous_skyrmion_genesis.md | LT-196–198 | 2026-03-06 | D9 "matter from nothing" |
| …/alpha_complete_derivation.md, k_cross_sublattice_derivation.md | — | 2026-03-06 | vortex role in the alpha formula |
| journal/theory/2026-02-26 (LT-177), 02-28 (LT-183), 03-03 (LT-195), 03-04 (D3, WZW), 03-05 (D9), 03-08 (g-factor), 03-10 (D9 frame g), 03-11 (v_D no-go), 03-12 (electron mass) | — | header dates | experiments and the no-go |
| experiments/lattice_theory/scripts/d9_vortex_mc_gauge.py, gauge_skyrmion.py; out/d9_*.json, out/d9_state_L8_s42.npz | — | 2026-03 | the "Skyrmion" measures, traced |
| Foundation/Rung2_Matter_3D/DiracVelocity.lean; Rung0_Substrate/VortexMarginality.lean; Rung1_EM_2D/Critical.lean | — | 2026-07 to 10 | Lean |

papers/chat_insights and papers/current/physics contain no vortex-electron mathematics: the skyrmion chat is about storage hardware, and the physics folder is about Navier–Stokes. NOT FOUND.

---

## 2. Three different "electrons"

The corpus uses three objects under the one name. They are never shown to be the same thing.

| | Object | Where | What it supplies |
|---|---|---|---|
| E1 | a winding of the phase θ (point vortex in 2D, ring in 3D) | opus_45 §15; LT-72; LT-179 ("vortex electron"); D9 ("the electron as midwife") | charge as winding |
| E2 | the j = 1/2 level of an SO(3)/SU(2) frame rotor at each site | LT-43/45/70 (LT-70 line 17: "the electron is the j=1/2 fermionic excitation of the SU(2) frame sector"); electron-mass journal 03-12 | spin, statistics, mass |
| E3 | a tight-binding Dirac band fermion on honeycomb or diamond, with the vortex only reweighting its hopping | LT-80, LT-95, LT-101, LT-103/105, LT-114/117 | g = 2 and g − 2 |

LT-72 Prop 7.2 (lines 642–650) names the composite "vortex + frame excitation = electron" and labels it HYPOTHESIS: "the composite bound-state calculation has not been performed". I found no later file that performs it. NOT FOUND. So no single object in the corpus carries charge, spin, mass and magnetic moment together.

---

## 3. The fields, their topology, and the lattices

Order-parameter spaces actually used:

| Field | Target | π₁ | π₂ | π₃ | Defects it can carry |
|---|---|---|---|---|---|
| phase θ_i | S¹ | ℤ | 0 | 0 | 2D: point vortices. 3D: vortex lines and rings (also knotted or linked loops, as geometry) |
| frame R_i | SO(3) ≅ ℝP³ | ℤ₂ | 0 | ℤ | 2D: ℤ₂ point vortices, no 2D skyrmions. 3D: ℤ₂ vortex lines; π₃ textures (Skyrmions) |
| (θ, R) together, coupled by cos Δθ · tr(RᵢᵀRⱼ)/3 (LT-19) | S¹ × SO(3), a product: θ is not locked to R | ℤ × ℤ₂ | 0 | ℤ | the union of the above; no Mermin–Ho tie between phase circulation and frame texture |
| frame director n = R e₃ (never used as a field in the corpus) | S² | 0 | ℤ | ℤ (Hopf) | 2D: baby skyrmions. 3D: Hopfions (knot solitons); in 2+1D a Hopf term sets statistics |
| bond couplings K_b ≥ 0 | half-line, non-compact | — | — | — | no homotopy defects. K = 0 bonds cut the graph, which changes which loops exist |
| gauge links V_b ∈ SO(3) (D9, LT-195; added by hand) | gauge field | — | — | — | monopoles only with an adjoint Higgs field (π₂(SO(3)/U(1)) = ℤ); none built |

All homotopy groups above are standard. DERIVED.

Lattices used: a 1D ring (LT-72), the 2D square lattice (LT-73, LT-105, LT-174), 2D honeycomb (LT-80, LT-177, LT-179), the 3D cubic lattice (LT-79), and the 3D diamond lattice (LT-101, LT-183, LT-192 to 197, D9). The lattice does not change the target topology. It changes two things:
- **Integer charges.** A winding on a plaquette (the sum of wrapped differences divided by 2π) is an exact integer on any lattice. π₂ and π₃ charges need a geometric construction (Berg–Lüscher solid angles, or a simplicial degree) to be integers, and even then only under an admissibility bound on neighbour differences. DERIVED.
- **Protection.** On a lattice no defect is topologically protected. A vortex hops by phase slips, and a texture shrinks through the lattice spacing and unwinds. "Protection" means an energy barrier of order the coupling. DERIVED (standard).

The CLR does the opposite of an admissibility condition. Admissibility forbids large neighbour differences. The CLR makes large differences free, because it drives those bonds to K = 0 (section 5.3).

---

## 4. Property by property

### 4.1 Charge as winding number

**Claim.** opus_45 Def 15.1 (coherence_energy_matter.md:962–973): q = (e/2π)∮dθ. LT-72 Thm 2.1 and Thm 6.1 (vortex_topology_dynamical_charge.md:114–134, 530–560): winding n ∈ ℤ from π₁(S¹) = ℤ; "flux quantization ∮A·dl = −2πn with A = −∇θ, hence q = n". LT-73 Thm 7.1/7.3 (2d_vortex_physics_bkt_theorem.md:530–579): F₁₂ = 2πn δ at the core; Q = Σq = 0 on the torus.

**Check.**
- The integer winding and its conservation (it changes only by vortex–antivortex creation or annihilation) are correct and standard. DERIVED.
- In the corpus's own dictionary the vortex is a **flux** quantum of A = −∇θ (the superfluid velocity), not an electric charge. The electric-charge reading is right, but only after the 2D particle–vortex duality, which the corpus never writes down. The working version follows. Let E_i = K ε_ij ∂_jθ, which is ∇θ rotated by 90°. Then:
  - away from cores E is divergence-free and the energy is (K/2)|∇θ|² = |E|²/(2K);
  - at the cores ∇·E = K(∂₁∂₂ − ∂₂∂₁)θ = 2πK Σ n_a δ²(x − x_a). That is Gauss's law with charge q_a = 2πK n_a;
  - two charges interact as −2πK n₁n₂ ln r, the 2D Coulomb law.

  So in 2D the vortex *is* a charge of a dual U(1) field whose photon is the phase wave. This is exact for the Villain model (José–Kadanoff–Kirkpatrick–Nelson 1977; in 2+1D, Peskin 1978 and Dasgupta–Halperin 1981). DERIVED.
- LT-72's derivations are on a 1D ring, where the "vortex" θ_i = 2πni/N is a global twist of the whole ring. It is not a localised object, and its energy 2π²K n²/N goes to zero for a large ring (LT-72 Prop 2.2, lines 138–194). Calling it a charged particle is a relabelling. WRONG as a particle model; correct as a persistent-current state.
- LT-72 Thm 6.1 sets the unit charge to e ≈ 2πλ₁h/(3N) (line 555). That shrinks with system size, so it is not an intensive elementary charge. WRONG as a charge.
- In 3D a U(1) phase has no point defects (π₂(S¹) = 0). A closed vortex ring carries zero net flux through any closed surface. So "charge = winding" gives no point charge in 3D. DERIVED. opus_45/coherence_origin_of_spacetime.md:231 ("Monopole (3D): θ winds around a sphere") is WRONG: a circle-valued field cannot wrap a sphere. opus_45 Thm 15.1 (line 986: "loop shrinking requires infinite energy density") is WRONG in 3D. A ring's energy goes to zero as it shrinks (section 4.4), so a toroidal "charge" can simply collapse and vanish.

### 4.2 The interaction: logarithmic in 2D, dipolar in 3D

**Claim.** LT-73 Thm 4.1 and Thm 5.1 (lines 285–396): E_vortex = πKn² ln(L/a) + E_core, and V(r) = 2πK n² ln(r/a). LT-79 (3d_loop_gas_…:17–19): in 3D, vortices become loops. grand_synthesis_physics_engine.md:54 lists "Coulomb law (1/r²) | Green's function of lattice Laplacian | PROVED".

**Check.**
- The 2D formulas are correct, standard XY results. DERIVED. They are MEASURED in the corpus (EXP-LT-87 tests 1–2, 2d_vortex_physics_bkt_theorem.md:781–782: slopes 12.60 and 11.86 against the paper's expected 12.57 at K = 1. The paper labels 12.57 as "2πK", but at K = 1 it is 4π. I did not trace whether the factor of 2 is an energy convention). They are also REPRODUCED by my FFT computation (`s5_3d_vortex_rings.py`): two antiparallel straight lines threading a 64³ box give an energy per unit length with slope 6.07 in ln d, against 2πK = 6.28.
- In 3D (my s5, harmonic energy of integer vortex loops on a 64³ periodic cubic lattice, K = 1, REPRODUCED):

| Quantity | Result | Standard expectation |
|---|---|---|
| square loop of side s: energy per unit length vs ln s (s = 3–12) | slope 3.02, intercept 2.99 | πK = 3.14 (a line's log tension) |
| self-energy, s = 4 → 16 | 114.7 → 726.3 | grows ∝ perimeter × ln(size): no preferred size |
| two coaxial s = 4 loops, interaction vs axial distance d | co-oriented +2.58, +1.40, +0.83, +0.36, +0.18 at d = 8, 10, 12, 16, 20; counter-oriented equal and opposite | dipole law 2πK A²/d³ = 3.14, 1.61, 0.93, 0.39, 0.20 |
| fitted exponent (d = 8–16) | −2.86 | −3 (the shortfall is from periodic images and finite d/s) |

  Two vortex rings therefore interact like two small current loops (magnetic dipoles), falling as 1/d³. Like-oriented rings repel and opposite ones attract. Nothing in the U(1) sector produces a 1/r point interaction in 3D. DERIVED, REPRODUCED.
- The grand_synthesis "Coulomb law 1/r² PROVED" row refers to the Green's function of the Laplacian. That is the field of a point *source* of θ (a point where ∇²θ ≠ 0, which means current is being injected), not of a vortex. Such sources are not topological and break the conserved U(1) current. As a statement about vortices: WRONG.
- LT-79 Thm 7.1 ("3D XY ↔ compact QED₃ duality", line 568 onward) is WRONG. Pure compact QED₃ confines at every coupling and has no phase transition (Polyakov 1977; Göpfert–Mack 1982), while the 3D XY model has one at K_c ≈ 0.454. Two theories with different phase structures cannot be dual. The correct Dasgupta–Halperin statement is that 3D XY is dual to a lattice superconductor: vortex loops coupled to a non-compact gauge field. LT-79 Remark 6.1 (line 504) itself notes that the "monopole charge" div m is identically zero for an XY field on the torus. DERIVED from standard results.

### 4.3 What plays the role of the gauge field

The corpus offers three different candidates.

| Candidate | Where | Check | Label |
|---|---|---|---|
| A = −∇θ (Goldstone gradient) | LT-34 (em_bridge_theorem.md:54, 152–187); LT-69; LT-73 §7–8 | Pure gauge: F = 0 except at vortex cores. LT-34 Prop 3.2 itself notes the energy (ν/2)\|A\|² is *not* invariant under A → A + ∂α. Remark 3.3's "passage from global to local gauge symmetry via the continuum limit" does not happen: making a symmetry local needs an independent connection field, as the remark's own Ginzburg–Landau example ("when coupled to a gauge field") shows. | WRONG as a gauge field; correct as the superfluid velocity |
| "transverse photon" from θ in 2D | LT-73 Prop 8.2 (lines 627–635) | Since A(k) ∝ k θ(k), the transverse projector kills it: P^T_ij k_j = 0, so the propagator they write is identically zero. The real transverse field is E = Kẑ × ∇θ, with ⟨E_iE_j⟩ ∝ (δ_ij − k_ik_j/k²). The conclusion (one photon polarisation in 2D, LT-73 Thm 8.3) is right; the construction is wrong. | WRONG (construction); DERIVED (fix) |
| K-field fluctuations as "virtual photons" | LT-172–177 (journal 02-26 "K-field fluctuations as virtual photons") | K_b is real, non-negative and gauge-invariant. It has no gauge transformation and cannot be a U(1) connection. Coupled to a hopping fermion it acts like a bond phonon (an SSH-type scalar coupling), not minimal coupling. | WRONG as a photon |
| explicit link variables V_b with a Wilson action | D9, LT-195, LT-197 | A genuine gauge field, but added by hand ("Introduce gauge link variables", journal 03-03 §9). Not derived from the CLR. | ASSERTED (added) |

In 3D a single scalar phase gives one degree of freedom, not two. The corpus states this itself (LT-73 Thm 8.3; CURRENT_STATE line 249). The exact dual of a 3+1D Goldstone mode is a two-form (Kalb–Ramond) field, under which vortex *lines* are charged. DERIVED.

### 4.4 Mass as core energy

| Corpus statement | Where | Check | Label |
|---|---|---|---|
| m = ħω₀/c², "defined so that E = mc² holds" | opus_45 Postulate M (lines 399–409) | A definition, stated as one | ASSERTED (honestly) |
| isolated 2D vortex energy πK ln(L/a) + E_core | LT-73 Thm 4.1 | Diverges with system size. An isolated vortex has infinite energy, as charges do in 2+1D electrodynamics (log confinement). There is no finite rest mass for a free charge. | DERIVED |
| E_core = −4 ln R₀(K), "vortex weight R₀⁴" | LT-78 §3.4 (coulomb_gas_…:318–345) | R₀⁴ is the weight of a unit *current* loop around one plaquette (the first high-temperature graph), not of a vortex. JKKN: the heights of the current representation are not vortex charges; vortices are their Poisson duals. Numerically, R₀(K)⁴ *rises* with K while the vortex density *falls*: 0.0085 → 0.106 against 0.147 → 0.00096 for K = 0.637 → 1.4 (s4/s4c). At K = 2, R₀⁴ = 0.237, against the corpus's own measured density 1.2 × 10⁻⁵ (EXP-LT-87 test 3). | WRONG; REPRODUCED |
| vortex energy ~ ħc/R (WvdM confined photon) | LT-72 Prop 7.1 (lines 612–638) | A ring's classical energy rises with R (∝ R ln R, s5), but ħc/R falls with R. With the corpus's relativistic inertial dynamics (LT-35/39) a ring is a global-string loop. It has no Magnus force (there is no background density), it collapses at about light speed, and it radiates phase waves. With Kuramoto gradient flow it shrinks diffusively. In neither case is it a stable object with E² = p²c² + m²c⁴. In a Galilean superfluid a ring's dispersion is E ∝ √P ln P (Feynman; Roberts–Grant), which is also not relativistic. | WRONG as an electron mass mechanism; DERIVED |
| m_e c² = ħc√(3/4)/h, so h = (√3/2)λ̄_C = 334 fm; tower m_j ∝ √(j(j+1)) | LT-70 Thm 8.1 (line 920); journal 03-12 | This is the frame rotor (E2), not the vortex. The scale is an input (m_e gives h). The tower predicts a j = 1 state at 835 keV and a j = 3/2 state at 1142 keV. No such charged leptons exist. It also puts the electron at the lattice cutoff (λ̄_C ≈ 1.15h), where continuum Lorentz invariance, used in the corpus's spin–statistics argument, does not hold. | WRONG (contradicted by the observed spectrum) |

### 4.5 Spin

| Corpus statement | Where | Check | Label |
|---|---|---|---|
| poloidal winding m = 1/2 gives spin 1/2 | opus_45 Prop 15.1 (lines 994–1023) | e^{iθ} with θ = nφ + ζ/2 is double-valued, so it is not a configuration of a U(1) field. The text itself computes i instead of −1 (line 1013) and then defers to SU(2). | WRONG |
| vortex angular momentum L = nħ, "quantum number equal to the winding" | LT-72 Prop 8.3 (lines 727–753); LT-41 Thm 6.1–6.2 | The Bohr–Sommerfeld integer of the zero mode θ_i(t) = 2πni/N + ωt is the quantised U(1) *charge* N·I·ω, which is independent of the spatial winding n. A superconducting ring has a fluxoid number and a particle number, and they are separate. Setting one equal to the other is a relabelling. In the static relativistic XY vortex the Noether density Iθ̇ is zero, so the angular momentum is zero. | WRONG; DERIVED |
| spin 1/2 from the SU(2) cover of the frame | LT-43 Thm 6.3; LT-45 universal_cover_selection_theorem.md:21–23, 186–221 | L²(SO(3)) holds only integer j. Half-integer j means taking the frame variable to be a unit quaternion (configuration space SU(2)), or equivalently allowing double-valued wavefunctions on SO(3). That is a modelling choice. The "thermodynamic selection" (F_SU(2) < F_SO(3) because SU(2) has more states) compares free energies on *different* Hilbert spaces. Its extra ln 2 per site is just the decoupled sign of q, since tr(RᵀR′) cannot see it. That is not a selection principle. Also, by Peter–Weyl, L²(SU(2)) = ⊕_j V_j ⊗ V_j*, so each j = 1/2 rotor level is 4-fold degenerate: spin times a body-fixed doublet, as for the Skyrme-model nucleon. The electron has no such partner. | ASSERTED (by choice); the selection argument is WRONG |
| vortex + frame = electron with spin 1/2 | LT-72 Prop 7.2 | Never computed. | NOT FOUND |

Known mechanisms that give spin 1/2 from bosonic fields are listed below. None is carried out in the corpus.
- A Hopf term at θ = π for an S² field in 2+1D (Wilczek–Zee 1983).
- The WZW term with odd N_c, or Finkelstein–Rubinstein quantisation, for SU(2) Skyrmions.
- "Spin from isospin" charge–monopole composites (Jackiw–Rebbi, Hasenfratz–'t Hooft, Goldhaber 1976).

The WZW journal (2026-03-04, lines 172–228) tries to induce a Chern–Simons level by "integrating out" the j = 1/2 modes. That presupposes the fermions it set out to derive. It also treats rotor levels as Dirac fermions for the parity anomaly. Its own result is semions at k = 2 (lines 336–346), not fermions. Circular; NOT FOUND as a derivation.

### 4.6 Statistics

- 2D vortices with no Chern–Simons or Hopf term are bosons: the dual theory is ordinary scalar electrodynamics. DERIVED. opus_45/coherence_origin_of_spacetime.md:774–776 ("Fermions: topological defects… Pauli exclusion is topological") is WRONG.
- LT-44 Thm 8.2 (os_reconstruction_theorem.md:342–349) applies the Wightman spin–statistics theorem to the frame sector. Osterwalder–Schrader reconstruction of a positive measure on commuting real variables gives *local fields that commute*. Anticommuting local fields need a Grassmann-valued Euclidean theory. Half-integer states of a bosonic lattice can be fermions only through nonlocal (soliton or string) operators and a topological term. Remark 6.1 (line 267) waves this away. WRONG as a derivation; whether the frame quanta are fermions is NOT FOUND.

### 4.7 The g-factor, and the no-go `vD_sq_ge_third`

**What the corpus computed.**

| Result | Object | Check | Label |
|---|---|---|---|
| LT-80: g = 2 on honeycomb (g_factor_prediction.md Thm 3.1, Test 7 g = 2.000000) | E3: sublattice pseudospin τ of a graphene-like band (§10: "This is not frame spin σ") | Correct and standard: squaring H = v τ·D + mτ_z gives the Pauli term from {τ_i, τ_j} = 2δ_ij (the zero-energy Landau level of graphene). The vortex plays no part. | DERIVED (standard); MEASURED (EXP-LT-91) |
| LT-76: no Dirac cone at vortex cores | E1 | Negative result; I agree with its three reasons (2π flux, not π; localised; no sublattice). | DERIVED (negative) |
| LT-103/105: vortex-dressed diamond gives v_D² < 1/3, "paramagnetic BKT window r ∈ [4.18, 5.38]" | E3 dressed by E1 | v_D² here is not mean-normalised. The table v_D² = 0.024 → 0.333 → 0.543 as r = 4.19 → 5.38 → 6 tracks the overall size of K*. s2 shows a uniform rescaling s of all four weights gives 1 − 3v_D² = 1 − s² (0.96 at s = 0.2). The "window" is the place where the mean hopping crosses the reference velocity, so it is a units effect. The 03-11 no-go journal (§5, lines 68–80) calls the real-space paramagnetic reading an artifact. | WRONG as a physical g > 2 |
| LT-179/180 "vortex g-factor" g = 2χ/χ_uniform; δg(L→∞) = −0.108 | E1, with B applied as a Peierls phase on θ itself | "Uniform K … defines g = 2" (vortex_gfactor_orbital_current_theorem.md:65, 69). This is a ratio of diamagnetic susceptibilities, scaled so that it equals 2 by definition. A g-factor is magnetic moment / ((q/2m) × angular momentum), and neither q, m nor the angular momentum of the vortex enters. Applying B to θ also treats θ as the phase of a charged condensate, which makes the vortex a *flux* tube, contradicting "winding = charge". | WRONG as a g-factor |
| D9 frame g: g = 2.000605, 0.038 of Schwinger (journal 03-10) | E2 with gauge links | A single seed, partly unresolved state tracking (overlap 0.82–0.97), hard-pruned bonds; the authors list four contamination sources. | MEASURED (single run), not interpretable |
| "g to 9 digits" (journal 03-08) | none | The QED series in α with α = 1/137.032 supplied by the alpha formula. a_e is then right to 29 ppm because α is. No vortex or lattice vertex enters. | MEASURED arithmetic; nothing about the vortex |
| LT-114/117 lattice g − 2 at 35–82% (or 136%) of Schwinger | E3 | Puts in e_eff = √(4πα v_D) using physical α (self_consistent_ward_g2_theorem.md, Method step 4), with v_IR² = 0.275 from the unnormalised LT-103 profile. | depends on α and on the normalisation issue above |

**The Lean no-go.** `Foundation/Rung2_Matter_3D/DiracVelocity.lean:74–77`:
```
theorem vD_sq_ge_third (w : Fin 4 → ℝ) (hnorm : ∑ j, w j = 4) :
    (1 : ℝ)/3 ≤ (∑ j, (w j)^2) / 12
```
with `contraction_nonpos` (81–83: 1 − 3·(Σw²/12) ≤ 0) and `contraction_zero_iff_uniform` (88–104: equality iff every w_j = 1). Kernel-checked, no sorry (file header lines 30–31). PROVED. The content is exactly the inequality between quadratic and arithmetic means for four reals with mean 1: Σw² = 4 + Σ(w_j − 1)².

What it rules out, given the two **carried** inputs (journal 2026-03-11 §2–3, lines 21–51; Lean header lines 16–24):
- (i) at a zero of f(k) = Σ_j w_j e^{ik·δ_j} on the diamond lattice, |∇f|² = Σw²/4, so v_D² = Σw²/12;
- (ii) the one-loop vertex gives F₂ ∝ (1 − 3v_D²).

Under these, a static, translation-invariant, direction-dependent reweighting of the four diamond hoppings that keeps their mean at 1 can never give F₂ > 0 (g > 2). It gives g < 2 unless the weights are exactly isotropic.

I checked input (i) numerically for 8 random real and 4 random complex weight sets (with Peierls phases). It holds to machine precision, with |w|² in the complex case (s2, `s2_vD_identity.py`). REPRODUCED. A minor correction: with Σw = 4, 1 − 3v_D² = −Σ(w_j−1)²/4, which is −Var(w) for the population variance. The journal's "−Var(w)/4" (line 44) is off by a factor of 4 under that reading. The Lean docstring (line 86) is correct.

What it leaves open:
1. **Overall scale.** Weights whose mean is not 1 relative to whatever velocity the vertex compares v_D with. This is exactly the LT-105 effect: uniform weights at s = 0.5 give 1 − 3v_D² = +0.75. Whether the fermion hopping and the photon speed are tied together (both come from K, with c = a√(K/I) and hopping ∝ K) is never settled.
2. **Position dependence.** Hoppings that vary in space, such as a vortex-dressed lattice. The identity is a Bloch statement.
3. **Fluctuations.** Self-energy and fluctuation corrections, which the journal itself names as the route (§6–8). Its §9 then finds the vertex RG flowing the wrong way as well.
4. **The vertex formula.** Input (ii) is not formalised, so the reading "g < 2" is carried, not proved.
5. **Other cases.** Other lattices and dimensions (the two-component d = 2 factor is 1 − 2v_D², LT-95).
6. **The vortex.** The no-go says nothing about the vortex itself. Its fermion is the E3 band fermion.

### 4.8 Alpha as a coupling

- **The vortex sector's natural coupling is of order one.** With charges q = 2πKn (4.1), the dimensionless Coulomb-gas coupling at the BKT point is q²/T = 2πK_R = 4, the Kosterlitz–Thouless value. In 2+1D the charge squared also has dimensions. No 1/137 arises from the vortex gas itself. DERIVED.
- **The alpha formula reads the vortex in at two places, and both readings fail.**
  - (a) Its leading factor R₀(2/π)⁴ is, in LT-78's language, "the vortex Boltzmann weight". As shown in 4.4 it is a current-loop weight. WRONG, REPRODUCED.
  - (b) alpha_complete_derivation.md:66–77 and k_cross_sublattice_derivation.md:150–152, 246–251: "the magnetic moment of a vortex ring scales as K²". The heuristic contradicts itself: a core size ∝ 1/K gives an area ∝ K⁻², not K. Windings are integers, so "∮dθ₁·∮dθ₂ ~ K²" has no meaning. A superfluid ring's impulse is ∝ K·R. WRONG.
- **2/π is a renormalised value, not a bare one.** LT-73 places the BKT transition at bare K = 2/π and says MC shows "the vortex density drops sharply around K_BKT ~ 0.637" (line 489). Its test 3 only checks that the density decreases monotonically (line 783). My checkerboard Metropolis (s4, L = 16 and 24) gives the following.

| bare K | 0.5 | 0.637 | 0.8 | 0.95 | 1.05 | 1.12 | 1.2 | 1.4 |
|---|---|---|---|---|---|---|---|---|
| K_R = Υ/T, L = 24 | 0.00 | −0.01 | 0.03 | 0.26 | 0.61 | 0.70 | 0.84 | 1.08 |
| vortices per plaquette, L = 24 | 0.198 | 0.147 | 0.090 | 0.033 | 0.014 | 0.0089 | 0.0045 | 0.0010 |

  At bare K = 2/π the system is a dense vortex plasma with no stiffness. K_R crosses 2/π between bare K = 1.05 and 1.12, which matches the literature value K_c ≈ 1.12. REPRODUCED. 2/π is the universal value of the *renormalised* stiffness at the transition. The Foundation already says so: VortexMarginality.lean header lines 18–21 ("[H-STIFF] … FAILS: bare β_c ≈ 1.12 vs the renormalized jump 2/π"), and Critical.lean lines 1–12 label 2/π IMPORTED. The 2D statements that "for K > 2/π vortices are bound" (LT-73 §6, LT-75, LT-105's "r_BKT = 4.18 is the BKT threshold") are therefore WRONG for the bare coupling.
- **Side finding for the alpha reports.** alpha_complete_derivation.md:44–52 calls ⟨cos Δθ⟩ = I₁/I₀ for the 2D XY model "rigorous … no approximations". That holds only on a tree. At K = 2/π on the square lattice, MC gives ⟨cos⟩ = 0.367 ± 0.002, against R₀ = 0.303. The plaquette series t + 2t³ = 0.359 accounts for most of the gap (s4b). WRONG, REPRODUCED.

---

## 5. "The CLR was holding the vortex as a topological knot"

### 5.1 What a knot would be, field by field

| Candidate "knot" | Invariant | Needs | Can the corpus fields carry it? | Did the corpus make or measure it? |
|---|---|---|---|---|
| point vortex (2D: square, honeycomb) | π₁(S¹) = ℤ, exact lattice integer | θ | yes | yes (LT-73, LT-105, LT-174, LT-177/179) |
| vortex ring or line (3D: cubic, diamond) | π₁ around the line | θ | yes | yes (LT-182 line, LT-183 "chiral ring", D9 vortex line) |
| knotted vortex loop (trefoil), linked rings | linking and self-linking; conserved only without reconnection | θ in 3D | possible as geometry, not protected | NOT FOUND |
| ℤ₂ frame vortex | π₁(SO(3)) = ℤ₂ | R | yes | yes (3d_so3_z2_vortex_loop_gas.md) |
| baby skyrmion (2D) | π₂(S²) | an S² field | only via the director n = Re₃, never used | NOT FOUND |
| Skyrmion (3D) | π₃(SO(3)) = ℤ | R, plus a positive quartic term or other stabiliser (Derrick) | yes | claimed (LT-192 to 197, D9); not measured as a charge (5.2) |
| Hopfion (3D knot soliton) | π₃(S²) = ℤ (Hopf invariant) | an S² field, plus a Faddeev term | only via the director | NOT FOUND (no Hopf invariant anywhere in the corpus) |
| Hopf term (fermionic statistics, 2+1D) | π₃(S²) on spacetime | S² field and θ = π | via the director | NOT FOUND |
| Anderson–Toulouse coreless vortex (phase circulation locked to frame texture by Mermin–Ho) | ℤ₂ only | θ must be the rotation angle about n | **no**: θ and R are independent in the product S¹ × SO(3) | NOT FOUND |
| 't Hooft–Polyakov monopole (a genuine 1/r point object in 3D) | π₂(SO(3)/U(1)) = ℤ | gauge links plus an adjoint Higgs field | links exist in D9; no Higgs term | NOT FOUND |

The last two rows are the only places in this field content where "phase vortex" and "knot" could become one object, or where a Coulombic point object could exist in 3D. Neither appears in the corpus. DERIVED.

### 5.2 What the corpus's "Skyrmion" numbers measure

1. **The D9 / D8 density** (`d9_vortex_mc_gauge.py:452–467`, also `d8_proper_gauge_clr.py:500–516`) is Q_i = (1/32π²) Σ over the four cyclic triples (0,1,2), (1,2,3), (2,3,0), (3,0,1) of tr(M_a[M_b, M_c]), with M_a = R_iᵀR_{j_a}. The reported quantity is M_sky = Σ_i|Q_i| (unsigned; lines 518–519, 533, 1359).
   - To leading order in gradients, tr(M_a[M_b, M_c]) = T(a,b,c), a totally antisymmetric trilinear in the bond generators X_a. On the diamond lattice X₃ = −(X₀ + X₁ + X₂).
   - Then T₀₁₂ + T₁₂₃ + T₂₃₀ + T₃₀₁ = T − T + T − T = 0. The degree density cancels identically at every site, and what remains is higher order in gradients, with no topological meaning. The orientation signs (+, −, +, −) are missing. DERIVED.
   - REPRODUCED (s1, s1b) on the corpus's own L = 8 diamond lattice and with its own function copied verbatim:

| Configuration | corpus formula, signed Σ Q_i | corpus formula, unsigned M_sky | same formula with signs (+,−,+,−) |
|---|---|---|---|
| smooth degree +1 hedgehog, radius 2 / 3 / 4 | −0.034 / −0.0020 / −0.00005 | 0.078 / 0.118 / 0.115 | +0.016 / +0.71 / +1.18 |
| Haar-random frames (5 draws) | −0.65 to +0.11 | 6.28 to 6.61 | total 0.16 (one draw) |
| saved D9 state (out/d9_state_L8_s42.npz; reported M_sky_final 1.316) | +0.034 | 1.316 (matches the report) | +0.071 |

   A real degree-one texture scores about zero on the corpus measure, and random noise scores five times the "Skyrmion". With the orientation signs restored, the hedgehog registers about 1 and the D9 state registers 0.07. The D9 state carries no Skyrmion charge. The corpus's "M_sky scales with volume: 1.0 → 3.3 → 6.2 … consistent with topological charge density filling the lattice" (spontaneous_skyrmion_genesis.md:119) describes an extensive roughness measure. A topological charge does not scale with volume. WRONG. The D3 journal (2026-03-04, lines 120–128) calls M_sky ≈ 2.7 "the random noise floor". D9 then reports 3.11 / 3.12 at L = 8 as an "attractor" (spontaneous_skyrmion_genesis.md:170), which is on that floor.
2. **LT-192 to 195 "M_sky = 284 to 330, zero drift"** (`gauge_skyrmion.py:318–355`, `coupled_vortex_skyrmion.py:449`) is M_skyrmion = M_vacuum − M_total, a deficit of per-bond coherence capital relative to the mean of the top half of the live couplings. `gauge_skyrmion.py` contains no topological charge at all (a grep for degree, winding, baryon or topolog finds only a lattice-degree check, line 161). "Gauge confinement stabilises the Skyrmion through 20k sweeps" means that a capital deficit persisted. WRONG as a topology statement. The D3 journal (line 128) compares these capital-deficit values with the charge-density noise floor as if they were the same quantity.
3. **LT-193 "emergent Skyrme term"** (thermal_clr_derivation.md:242–266). E_eff(x) = −8.46 + 17.51x − 9.05x², with x = 1 − cos ≈ ε²/2. The quartic coefficient in the gradient ε is negative. A term that *lowers* the energy of concentrated twist favours collapse, which is the opposite of a Skyrme term. The x² coefficient is called "negative (confining)", while line 293 says the term "costs extra energy to concentrate misalignment". These two statements are incompatible. With the force-consistent potential U(c) = −∫K*(c)dc (the potential whose gradient the phase dynamics actually feels when K is slaved), the stiffness is K*(1), not doubled, and the quartic term is −K*/24 − K₁/8 < 0. Either way the sign is the destabilising one. A single-bond function is also not the Skyrme commutator term. WRONG, DERIVED.
4. **"π₃(T³) = 0, so Skyrmions on the torus are not protected"** (thermal_clr_derivation.md:289–293; registry CURRENT_STATE line 47). The relevant invariant is the degree of the map T³ → SO(3), which is a homotopy invariant in the continuum. π₃ of the *domain* is irrelevant. The real reason for decay is that lattice textures fall through the lattice spacing. WRONG reasoning, right conclusion (metastable at best).

### 5.3 What the CLR does to a single vortex (my calculations)

Setup (`s3_clr_pinning.py`, `s3b_pinning_diagnostics.py`, `s3c_slit_fixed_points.py`): a 26 × 26-site square patch with open edges and one vortex in the central plaquette. I used the exact Villain energy, solved through the dual-lattice Laplacian with conductance 1/K_b, so a dead bond becomes a short circuit and a dead cluster becomes a hole. The couplings are iterated to the per-bond CLR fixed point of LT-105, K_b = (r/2) cos φ_b R₀(K_b). This is the bare CLR, without the Shannon/Fiedler term.

The threshold "K* > 0 iff cos φ > 4/r" follows from R₀(K) < K/2 for K > 0 together with R₀′(0) = 1/2. DERIVED. It is not in the Lean library: the atlas, line 1132, says CLRBondCollapse is absent.

**(a) A compact dead hole, and pinning while K is frozen.** For r ≥ 5 the fixed point kills a compact core: 16, 8, 8 and 4 bonds at r = 5, 6, 8, 12, all within 3.5 spacings. With K frozen at that profile, the energy of the vortex as a function of position is:

| r | K_bulk | dead bonds | hole saving vs uniform K | barrier to leave the hole | barrier / K_bulk |
|---|---|---|---|---|---|
| 5 | 1.474 | 16 | −13.05 | 6.80 | 4.6 |
| 6 | 2.172 | 8 | −15.56 | 12.96 | 6.0 |
| 8 | 3.326 | 8 | −23.17 | 19.69 | 5.9 |
| 12 | 5.413 | 4 | −30.37 | 26.24 | 4.8 |

With uniform K the centre is an energy *maximum*, because the vortex is pulled toward the open edge by its image (−0.02 to −0.09 one spacing out, at r = 5 to 12). With the CLR hole the centre becomes a well about 5 K_bulk deep. In the corpus's units (weight e^{K cos}, so K is measured in units of T) this is 7 to 26 kT, so the vortex is strongly pinned as long as K does not move. This is the textbook pinning of a vortex by a cavity (superconductor columnar defects; Mkrtchyan–Shmidt). It is energetic, not topological. If the CLR is fast compared with the vortex, the hole moves with the vortex: the vortex becomes dressed (a polaron-like effective mass and drag), not fixed in place. REPRODUCED for the frozen case; the moving case is DERIVED, qualitatively only.

**(b) A slit, where the vortex is absorbed into the couplings.** At r = 4.2 (LT-105's "physical" BKT point, K_bulk = 0.638), iteration from uniform K produces 52 dead bonds that join the core to the open edge. All live bonds are untwisted (largest |φ| among them is 2 × 10⁻⁷), and the vortex's phase energy is zero (s3b: core cut to the outer face = true). For a vortex–antivortex pair at r ≤ 5, and at r = 6 with separation 2, the fixed point joins the two cores by a string of dead bonds, and the live network is flat. Moving a vortex along the string toward its partner costs |ΔE| < 10⁻⁶. Moving it off the string costs 4.7 to 11. The pair is neither attracted nor held: it can slide together and annihilate for free.

s3c starts from a two-bond-wide slit from the core to the edge. Every loop must cross the slit at least twice, because a single dead bond carrying 2π has cos = 1 and revives. The result:

| r | state | dead bonds | phase energy (Villain) | CLR potential U = Σ[−cos φ ln I₀(K) + K²/r] |
|---|---|---|---|---|
| 4.2 | from uniform (already slit-like) | 52 | 1.4 × 10⁻⁸ | −2.956 |
| 4.2 | slit | 27 | 2.7 × 10⁻¹¹ | −3.015 |
| 6 | compact hole | 8 | 13.49 | −200.83 |
| 6 | slit | 27 | 8.1 × 10⁻¹² | −203.76 |
| 12 | compact hole | 4 | 42.02 | −1569.87 |
| 12 | slit | 27 | 3.2 × 10⁻¹² | −1570.63 |

The slit is a self-consistent fixed point at every r tested (27 of 27 slit bonds stay dead). It has zero phase energy, and on this lattice it has a *lower* value of the CLR's own potential than the pinned vortex. The slit's cost grows with its length (∝ L), while the hole state's twist cost grows as ln L, so on large lattices the compact hole wins on U. The phase energy always prefers the slit.

In slit states the winding still exists, but only as a pattern of K = 0 bonds. No loop of *live* bonds encircles the core, so the coupled network carries no vortex. This is the precise content of LT-183's remark that "the anti-correlation pattern IS topological information (encoded in the dead-bond geometry)". The CLR has written the winding into the couplings, as a memory, and erased it from the phase. REPRODUCED.

**(c) Limits of my calculation.**
- Villain (harmonic) energy, not cos, with the CLR fed cos φ of the Villain angle.
- Static fixed points only: no noise and no MC.
- One open-edge geometry and one size.
- Pair states at r ≥ 6 with separation ≥ 4 left the valid branch (live bonds with |φ| > π, and no wrapped vortices left), and I do not interpret them.
- The Shannon/Fiedler term of LT-174 is not included. By design it revives exactly these dead bonds (shannon_sensitive_clr_theorem.md:16, 202), so it removes both the pinning hole and the slit.

### 5.4 How close was it

What is real:
- In 2D the vortex is an exact image of a charge, with the logarithmic Coulomb law, pair creation, confinement below the BKT point, and the phase wave as the photon. DERIVED / REPRODUCED.
- The bare CLR does make a pinning well at the core, about 5 K_bulk deep while K is frozen. REPRODUCED.
- On a carved, multiply connected live graph, the winding around a hole is protected up to phase slips across the live annulus. This is fluxoid quantisation in a ring, and it is the one rigorous sense in which "the CLR holds the winding". DERIVED.

What is not:
- No knot invariant beyond the ordinary π₁ winding appears anywhere.
- The CLR does not add a topological invariant. It adds a pinning potential, and it also has states that absorb the vortex into a zero-tension cut.
- The Skyrmion and knot experiments report quantities that are not charges.
- The 3D electron properties (point charge, 1/r, spin 1/2, Fermi statistics, g = 2, mass, α) are absent or supplied from elsewhere.

---

## 6. Scorecard: the electron properties against the vortex

**Reproduced as mathematics by a phase vortex in this model**

| Property | Status |
|---|---|
| quantised charge (integer winding) | yes in 2D; in 3D only as flux of a line or ring |
| charge conservation up to pair creation; antiparticle = antivortex | yes, 2D |
| Coulomb law of the matching dimension (logarithmic in 2D) | yes, 2D (exact duality) |
| a photon with the right polarisation count | yes in 2D, through E = Kẑ × ∇θ (not through A = −∇θ) |
| confinement and deconfinement of charges (BKT) | yes, 2D, at renormalised K_R = 2/π (bare K ≈ 1.12) |
| flux quantisation | yes, but it describes the vortex as a *flux* tube |

**Not reproduced**

| Property | Why |
|---|---|
| point charge in 3D | π₂(S¹) = 0: vortices are lines and rings |
| 1/r Coulomb law in 3D | rings interact as dipoles, ∝ 1/d³ (s5) |
| finite rest mass | 2D: log-divergent; 3D: E ∝ size × log size, no fixed size; ħc/R has the wrong scaling |
| relativistic dispersion E² = p²c² + m²c⁴ | ring dispersion ∝ √P ln P (Galilean), or collapse (relativistic) |
| spin 1/2 | a U(1) vortex has integer or zero angular momentum; m = 1/2 winding is not single-valued; frame spin 1/2 is chosen, not derived |
| Fermi statistics | 2D vortices are bosons with no Chern–Simons term; the OS argument does not apply |
| g = 2 | only for the separate graphene-like band fermion; the "vortex g" equals 2 by definition |
| g − 2 = α/2π | the QED series with α supplied; lattice attempts disagree in sign and size |
| α ≈ 1/137 as the vortex coupling | the vortex Coulomb-gas coupling at BKT is q²/T = 4; R₀⁴ is not a vortex weight |
| topological knot held by the CLR | the CLR gives pinning (finite barrier) or absorbs the winding into dead bonds; no knot invariant |

---

## 7. The calculations that would sharpen the picture most

1. **An integer topological charge on every corpus "Skyrmion" state, with controls.**
   - Implement a geometric lattice charge: for SU(2)/SO(3) in 3D, a simplicial degree on a tetrahedral subdivision of the diamond lattice, with the quaternion lift fixed by a ℤ₂ gauge choice; for the director in 2D, Berg–Lüscher solid angles.
   - Calibrate it on smooth hedgehogs, which must give ±1, and on Haar-random frames, which must average 0.
   - Then evaluate it on the saved D9 state and on any LT-192 to 197 states that can be regenerated.

   This settles in an afternoon whether any knot was ever made. s1b already shows the corpus density with signs restored gives 0.07 for the D9 state against about 1 for a hedgehog.
2. **Vortex pinning against the CLR rate and the temperature.** Take s3 into real dynamics: cos energy, Langevin noise at the corpus's T = 1, and the CLR at rate η.
   - Measure the escape rate of a single vortex from its self-dug hole, and how far a vortex–antivortex pair travels before annihilating, as functions of η/(vortex mobility) and r.
   - Include the slit states and the Shannon term as separate arms.

   The prediction from s3 is a crossover from pinned (slow K, barrier ≈ 5 K_bulk) to dressed and mobile (fast K), with slit absorption near r ≈ 4. This is the honest test of "the CLR holds the vortex". (The separate small-test researcher's runs in `research_2026-11-12/vortex_map/` appear to address part of this; I did not use them.)
3. **Spin in the frame sector: what does a lattice rotation do to R?**
   - Write down how the lattice point group, and the emergent rotations, act on the frame variables: as R → gR (spin), or not at all (isospin).
   - Compute the j = 1/2 level's degeneracy (4, from Peter–Weyl) and its transformation under that action.
   - If one wants spin 1/2 from bosons, build the smallest honest model: the director n = Re₃ on a 2D lattice with a lattice Hopf term at θ = π, and check the exchange phase of two baby skyrmions numerically.

   This decides whether the corpus's "spin" is spin, and gives the one known route by which a knot (π₃(S²)) does make a fermion.

---

## 8. Scripts and outputs (all in `/Users/parzival/workspace/foundation-runs/research_2026-11-12/vortex_math/`)

| Script | What it does | Output |
|---|---|---|
| s1_d9_signed_charge.py | corpus D9 density (verbatim) on the saved D9 frames, identity, Haar-random, smooth hedgehogs; signed and unsigned | s1_out.json |
| s1b_oriented_density.py | the same density with orientation signs (+,−,+,−) | s1b_out.json |
| s2_vD_identity.py | checks \|∇f\|² = Σ\|w\|²/4 at zeros of the diamond structure factor (real and complex weights); scale effect on 1 − 3v_D² | s2_out.json |
| s3_clr_pinning.py | exact Villain vortex energetics with the per-bond CLR fixed point; frozen-K landscape, barrier, pair steps | s3_out_L26.json, s3_stdout_L26.txt |
| s3b_pinning_diagnostics.py | Villain-branch check, wrapped vortices, live-graph topology (cut to edge, dead strings) | s3b_out_L26.json, s3b_stdout_L26.txt |
| s3c_slit_fixed_points.py | slit against hole fixed points; phase energy and CLR potential | s3c_out.json, s3c_stdout.txt |
| s4_xy_bkt_mc.py | 2D XY Metropolis, L = 16, 24: renormalised stiffness and vortex density against bare K | s4_out.json, s4_stdout.txt |
| s4b_nn_cos.py | ⟨cos Δθ⟩ against R₀(K) at K = 2/π and 1 | s4b_out.json |
| s4c_fugacity_vs_density.py | R₀(K)⁴ ("vortex weight") against the measured vortex density | s4c_out.json |
| s5_3d_vortex_rings.py | 3D harmonic vortex-loop energetics on a 64³ lattice: self-energy, coaxial-loop interaction, 2D line control | s5_out.json, s5_stdout.txt |

Every number in sections 4 to 6 marked REPRODUCED comes from these files. The corpus numbers marked MEASURED come from the cited corpus files (EXP-LT-87 in 2d_vortex_physics_bkt_theorem.md §11; out/d9_*.json and out/d9_state_L8_s42.npz).
