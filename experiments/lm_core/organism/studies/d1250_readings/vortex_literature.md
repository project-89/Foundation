# Vortex electrons, alpha formulas, adaptive couplings and nested synchrony: what the published literature says

Literature review for the 2026-11-12 deeper-research round (vortex / alpha / NPD).
Written 2026-11-12. Read-only on every repository. Scratch scripts and outputs: `/Users/parzival/workspace/foundation-runs/research_2026-11-12/vortex_literature/`.

## How to read this report

Two marks are used on every statement:

- **[S]**: the statement comes from a cited published source (reference numbers in brackets, list at the end).
- **[I]**: the statement is my own inference or calculation.

Evidence labels follow the program's scheme. For outside sources, PROVED means a published theorem or exact result, MEASURED means a published measurement, and ASSERTED means the source claims it without a proof or measurement I could check. For the corpus, the labels mean what they always mean. REPRODUCED marks numbers produced by my own scripts in the scratch folder.

Limits: web search was used only with generic physics queries. Many sources were read only through abstracts, arXiv listings or reliable secondary summaries; the reference list says which. A few standard textbook facts are cited from memory and are flagged "(not re-checked online)".

## Summary of findings

1. **No published electron model built from a vortex, knot or soliton reproduces the electron.** Kelvin's vortex atoms (1867 to about 1898), Williamson and van der Mark's toroidal photon (1997), Faddeev–Niemi knots (1997), Skyrme-type solitons and Hestenes' zitterbewegung picture each get part of the picture: topological stability, spin 1/2 by Finkelstein–Rubinstein quantisation, g = 2. None gets the charge value, the mass, the anomalous moment series, or pointlike scattering to 2.8 × 10⁻¹⁹ m together [S]. One fact matters most for the program: in a U(1) phase field, a 3D vortex is a line, and a closed vortex loop has a dipolar far field, not a Coulomb 1/r² charge [I, standard]. The corpus's own negative result fits this: the lattice is scalar QED, with no Dirac structure at vortex cores (LT-76).
2. **I found no published study of Hebbian or plastic couplings acting on vortices in an XY or Kuramoto lattice** (NOT FOUND). The neighbouring results are clear, though. Vacancies attract and pin XY vortices and lower their energy, and doubly charged vortices are stable only on a vacancy [S, 29, 30]. Mobile (annealed) disorder gathers in vortex cores [S, 31]. My own analysis of the corpus CLR follows [I, DERIVED + REPRODUCED]. A bond survives only if cos Δθ > 2/r. Bonds round a square-lattice vortex core therefore die, and the CLR digs its own vacancy. That pins the vortex and turns its winding into circulation around a hole, like flux trapped in a ring. It is π₁ protection of a hole, not a knot.
3. **K = 2/π is the universal value of the renormalised stiffness at the BKT point, not the bare coupling** [S, 55]. Bare critical couplings depend on the lattice: about 1.1199 on the square lattice and about 1.74 on the honeycomb [S, 56, 57]. In 3D there is no BKT transition at all [S, 58, 59]. Two corpus statements are therefore wrong: that the bare condition K = 2/π holds with only a "slight" RG shift (bkt_clr_interplay_theorem.md:713), and that a diamond lattice has K_BKT = 2/π (da1_kbulk_bkt_theorem.md:588-589). WRONG. I found no published relation between 2/π or 16/π² and α (NOT FOUND). Where α does meet BKT-type physics in print, the vacuum sits far from critical: Z₀/R_Q = 8α ≈ 0.058, against a Josephson-chain transition at Z ~ R_Q [S, 60; I].
4. **On the published scale of numerology, the alpha formula's closeness is ordinary** [S + REPRODUCED]. The corpus BKT formula is off by 28.8 ppm. Rosen's 1976 group-order formula is off by 26 ppm. The corpus value with its vacuum-polarisation closure is off by 6.0 ppb, and Gilson's 29/π formula by 4.4 ppb. The closed value is 39σ from CODATA 2022 and 56σ from the electron-g-2 value of α. The corpus statement "within CODATA's ±80 ppb" (da1:524) is WRONG: CODATA 2022 gives 0.15 ppb. The "g-factor digits" score is α's accuracy re-expressed, not an independent test [I, REPRODUCED].
5. **The bipartite CLR does not settle at K_BKT** [I, REPRODUCED]. K̇ = η(R₀(K)² cos Δθ − K/r) with r = r* = 6.92 has K_BKT = 2/π as its *unstable* fixed point. Bonds above it grow to K ≈ 5.70, and bonds below it die. This contradicts emergent_clr.md:119.
6. **The literature already has the "nested depth" construction.** NPD_spec counts tiers of the weighted Laplacian spectrum separated by gaps (npd_spectral_theorem.md:86-96). That is the construction of Arenas, Díaz-Guilera and Pérez-Vicente (2006) [S, 63]. It rests on Simon–Ando near-decomposability [S, 64] and on spectral coarse-graining [S, 65]. Markov stability [S, 66] and the Laplacian renormalisation group [S, 71] give threshold-free versions. NPD should cite these and borrow their controls.

---

## Question 1. The electron as a vortex, knot or soliton

### 1.1 The models

| Model | Source | What it achieves | Where it fails or stops |
|---|---|---|---|
| Kelvin's vortex atom | W. Thomson, "On vortex atoms", Proc. R. Soc. Edinburgh 6 (1867); history in Kragh 2002 [1, 2] | Atoms as knotted vortex rings in a perfect-fluid aether; stability from Helmholtz's circulation theorems; prompted Tait's knot tables [S] | Abandoned by about 1890–1898. It could not explain inertia or gravitation, and Helmholtz rings proved not ultimately stable [S, 2]. Its lasting legacy was knot theory and, through Skyrme, topological solitons [S, 1, 2] |
| Toroidal self-confined photon | Williamson & van der Mark, Ann. Fond. L. de Broglie 22, 133 (1997) [3] | A photon of one Compton wavelength confined on a doubly looped torus; spin 1/2 from the 720° return; replaces Poincaré stresses by self-confinement [S, via secondary summaries] | The confinement mechanism is postulated, not derived. The estimated charge comes out near 0.91 e, so the charge, and hence α, is not fixed [S, secondary; the original was not retrieved]. No anomaly series. Not accepted in the literature [ASSERTED → no peer-reviewed follow-up found] |
| Faddeev–Niemi knots / Hopf solitons | Faddeev & Niemi, Nature 387, 58 (1997) [4]; Battye & Sutcliffe, PRL 81, 4798 (1998) [5] | Stable finite-energy knotted solitons of an S² field in 3D, classified by the Hopf charge π₃(S²) = Z. Battye–Sutcliffe found toroidal, linked and knotted minima for charges 1–8 [S, PROVED numerically] | Proposed for glueballs and condensed-matter textures, not for the electron. Battye–Sutcliffe corrected several of Faddeev–Niemi's structural claims [S, 5]. Stability needs a quartic (Skyrme-like) term [S, 5, 19] |
| Fermionic Hopf solitons | Krusch & Speight, CMP 264 (2006) [6]; Auckly & Speight [7] | Hopf solitons can be quantised as fermions when the Hopf charge is odd. Fermionic quantisation of Hopfions is always possible; for Skyrmions it needs an SU or Sp factor in the target [S, PROVED] | Says nothing about charge, mass or α |
| Skyrmions | Skyrme 1961; Finkelstein–Rubinstein 1968 [8]; Witten 1983 [9] | A topological soliton of an SU(2) field (π₃ = Z) is a fermion under the Finkelstein–Rubinstein constraint, or the Wess–Zumino term with odd N_c [S, PROVED] | A model of baryons, not leptons. Nucleon properties come out at roughly the 30% level (Adkins–Nappi–Witten 1983, not re-checked online) |
| Spin from isospin | Jackiw & Rebbi, PRL 36, 1116; Hasenfratz & 't Hooft, PRL 36, 1119 (1976) [10] | A boson bound to a monopole with half-integer isospin has half-integer total angular momentum, so fermions arise in a purely bosonic gauge theory [S, PROVED] | Needs a non-Abelian gauge group and a monopole. Shows that spin 1/2 can be emergent; not an electron model |
| Zitterbewegung (Hestenes) | Found. Phys. 20, 1213 (1990); Found. Phys. 40, 1 (2009/10) [11] | Reads Dirac theory geometrically: spin and magnetic moment come from a lightlike circular "zitterbewegung" of charge; proposes an "electron clock" test by channelling [S] | It is an interpretation of the Dirac equation, so it inherits Dirac's predictions rather than deriving them. It does not produce α or the anomaly. The clock test is unconfirmed (no confirmation found) |
| Kerr–Newman "electron" | Carter 1968 (via the review [12]) | The Kerr–Newman solution has g = 2 for every J/M [S, PROVED] | Overspun for electron parameters (a ≫ M), so a naked singularity; carries a quadrupole that Dirac theory lacks [S, 12] |

### 1.2 The known obstacles, one by one

**Spin 1/2.** [S] A classical rotating extended body gives integer spin unless the configuration space allows double-valued wavefunctions. Finkelstein and Rubinstein showed that a rotating kink can carry half-odd spin when that is allowed [8]. Witten's Wess–Zumino term fixes it for Skyrmions with odd N_c [9]. Krusch–Speight and Auckly–Speight extend it to Hopf solitons [6, 7]. Jackiw–Rebbi and Hasenfratz–'t Hooft get it from isospin bound to a monopole [10]. [I] The program's lattice field is the issue. A *U(1) phase* has π₃(S¹) = 0, so it supports no Skyrmion or Hopfion textures, and a phase vortex alone has no route to half-integer spin. A field valued in SO(3)/SU(2), such as the corpus "frame" sector, does have π₃ = Z textures. By [7], those can be quantised as fermions. That is the literature-backed route to spin 1/2 if the program wants one.

**g close to 2.** [S] Dirac gives g = 2. Carter's Kerr–Newman solution also has g = 2 [12]. Ferrara, Porrati and Telegdi showed that g = 2 is the *natural* tree-level value for elementary particles of any spin, because unitarity of Compton scattering requires it [13]. [I] So reaching g ≈ 2 does not single out any model. The test is the anomaly a_e = α/2π − 0.328…(α/π)² + …, which QED computes to five loops and which is measured to 0.13 ppt [S, 50]. The corpus reached the same structural conclusion. emergent_dirac_vortex_core.md (LT-76, git 2026-02-20), lines 13-20, finds the lattice is scalar QED, with no Dirac cone at vortex cores, so g = 2 cannot be derived. DERIVED in the corpus, and consistent with the literature.

**Pointlike scattering.** [S, MEASURED] A combined LEP2 Bhabha analysis bounds the electron's size below 2.8 × 10⁻¹⁹ m at 95% CL, with contact scales of 4.2–16.2 TeV [14]. ATLAS dilepton searches push two-lepton–two-quark contact scales to 35.8 TeV [15]. Brodsky and Drell showed that a composite fermion's anomalous moment tends to zero as the constituent scale grows, and that measured g-factors strongly limit electron substructure in some models [16]. Dehmelt's often-quoted < 10⁻²² m depends on a three-constituent extrapolation through the Brodsky–Drell relation [S, via secondary sources, 17]. [I] Any vortex electron with a core of Compton size (3.9 × 10⁻¹³ m) has to explain why scattering sees nothing at 10⁻¹⁹ m. Williamson–van der Mark and Hestenes both put structure at the Compton scale.

**Charge quantisation.** [S] Topology can quantise the *number* of charges but not the size of the charge unit. Rañada and Trueba's topological electromagnetism makes electric charge a linking or degree number times q₀. Their q₀ = √(ħc) is about 3.3 e, and the paper says outright that every attempt to predict the fundamental charge, or α, has failed [18]. In quantum Hall ferromagnets, skyrmions really do carry quantised charge tied to their topological charge. The unit there is inherited from the electron [S, 20, abstract-level]. Emergent QED in lattice models [21, 22] produces photon-like and charge-like excitations, but α is then a *material parameter*. For quantum spin ice it is more than ten times 1/137 and tunable by the microscopic Hamiltonian [S, 22, MEASURED numerically]. [I] Every published case where charge emerges from topology leaves the charge unit, and so α, either free or set by microscopic details.

**Coulomb field from a phase vortex.** [I, standard] In 3D, a U(1) phase vortex is a line. A finite closed loop has a far field like a current loop, which is dipolar. A Coulomb 1/r² field needs either a point defect of an S² order parameter (π₂, a hedgehog or monopole) or a gauge field. In 2+1 dimensions there is an exact published dictionary: by particle–vortex duality, XY vortices *are* the charges of a dual U(1) gauge field whose "photon" is the Goldstone mode [S, 23]. This is the strongest legitimate sense in which "a phase vortex is a charged particle". It is a 2D statement, and its coupling is fixed by the stiffness (Q4 below).

**Stability: Derrick's theorem and how it is evaded.** [S, PROVED] Derrick (J. Math. Phys. 5, 1252, 1964) used a scaling argument. In D ≥ 2 space dimensions, a scalar field theory with only a two-derivative term and a potential has no stable static finite-energy solitons, because rescaling lowers the energy [19]. Under a rescaling x → λx, the two-derivative energy scales as λ^{D−2} and a four-derivative (Skyrme or Faddeev) term as λ^{D−4}. In D = 3 the two terms balance, so solitons exist [S, 19]. In D = 2 the two-derivative term is scale-invariant. A baby-Skyrme soliton needs both the quartic term and a potential [S, 19]. Gauge fields give another way out (Abrikosov–Nielsen–Olesen vortices, 't Hooft–Polyakov monopoles; not re-checked online). [I] For the program: the 2D XY vortex is *not* a finite-energy soliton. Its energy grows as πK ln(L/a) [corpus bkt_clr_interplay_theorem.md:43 agrees]. It is protected by its winding, not by an energy minimum. On a lattice the cutoff sets a core, and a Peierls–Nabarro barrier of about 0.2 E_J pins it to plaquettes [S, 32].

### 1.3 What this means for the program [I]

- The literature has repeatedly achieved *pieces* of an electron from topology: stability, spin 1/2, g = 2. It has never achieved *the electron*: charge unit, mass, a_e, and pointlike form factors at once. A claim that the CLR lattice "holds the electron" needs to state which pieces it targets and how it gets past each obstacle above. The corpus already has an honest negative result on g = 2 (LT-76). That result should stay prominent.
- If the program wants spin 1/2, the published route is a π₃ texture of an SU(2)/SO(3) field with Finkelstein–Rubinstein quantisation [6–9], stabilised against Derrick by a quartic term or a gauge field. A U(1) phase vortex cannot do it alone.
- If the program wants "vortex = charge", the published route is 2+1D particle–vortex duality [23]. In that frame the coupling is set by the stiffness and is of order one at BKT (Q4). It does not come out as 1/137.

---

## Question 2. Vortices in XY and Kuramoto lattices with adaptive couplings

### 2.1 What exists

| Topic | Key sources | Finding |
|---|---|---|
| Adaptive Kuramoto networks | Seliger, Young & Tsimring (arXiv 2001; PRE 2002) [24]; Aoki & Aoyagi, PRL 102, 034101 (2009) [25]; review by Berner, Gross, Kuehn, Kurths & Yanchuk, Phys. Rep. 1031 (2023) [26] | Slow Hebbian-type couplings store phase relations in synchronised clusters [S, 24]. Co-evolving phases and weights give two-cluster, coherent and chaotic states [S, 25]. The review covers multicluster states and the general methods [S, 26]. All-to-all or network settings; no spatial vortices |
| Slow couplings in equilibrium ("partial annealing") | Penney, Coolen & Sherrington, J. Phys. A 26, 3681 (1993) [27]; Dotsenko, Franz & Mézard, J. Phys. A 27, 2351 (1994) [28] | When couplings move slowly at their own temperature, equilibrium is a replica theory with a finite replica number n = ratio of the two temperatures [S, PROVED]. Positive n biases couplings to suit the spin state; negative n gives "overfrustration" [S, 28] |
| Vortex pinning by vacancies and missing bonds | Wysin, PRB 71, 094423 (2005) [29]; Kapikranian & Holovatch, PRB 81, 134437 (2010) [30] | At low T, most thermal vortices form centred on vacancies, where they cost less energy. Vacancies lower T_c. Doubly charged vortices are stable *only* when centred on a vacancy [S, 29, MEASURED by MC]. The exact Villain-lattice Hamiltonian gives an attractive vortex–vacancy interaction [S, 30, PROVED] |
| Annealed disorder flows into vortex cores | Popov, Popova & Prudnikov, EPL 128, 26002 (2019) [31] | In non-equilibrium relaxation of a 2D XY model, mobile structural defects coarsen into clusters inside vortex cores and shift the vortex friction constant [S, MEASURED by simulation] |
| Lattice (Peierls) pinning | Lobb, Abraham & Tinkham, PRB 27, 150 (1983), as cited in [32] | Square-lattice vortex barrier of about 0.199 E_J; later work suggests this is an overestimate [S, 32] |
| Defect cores in phase-only lattices | Shima & Kuramoto, PRE 69, 036213 (2004) [33]; Martens, Laing & Strogatz, PRL 104, 044101 (2010) [34]; Liu & Uchida, arXiv:2511.21058 (2025) [35] | Phase oscillators cannot drop amplitude at a core. With nonlocal coupling, the core becomes a phase-randomised, incoherent disc: a spiral-wave chimera [S, 33, 34]. The core radius and the winding-number statistics are measurable [S, 35] |
| Winding conservation on lattices | arXiv:1303.1548 [41] | On a 2D lattice the winding n round a closed curve changes only when a core leaves the lattice or meets an opposite core [S] |
| Knotted vortex *lines* (3D) | Kleckner, Kauffman & Irvine, Nat. Phys. 12, 650 (2016) [36]; Sutcliffe & Winfree, PRE 68, 016218 (2003) [37]; Binysh, Whitfield & Alexander, PRE 99, 012211 (2019) [38]; Lau & Davidsen, PRE 94, 010204 (2016) [39] | Superfluid (Gross–Pitaevskii) vortex knots untie fully by reconnection within a predictable time; helicity is partly kept as coiling [S, 36]. FitzHugh–Nagumo knots keep their topology for thousands of periods but are metastable [S, 37]. Some knots (unknot, trefoil, figure-eight, Whitehead link, 6₂) are stable [S, 38]. In nonlocally coupled oscillators, trefoils and Hopf links of chimera filaments are stable for intermediate coupling range, held apart by effective repulsion [S, 39] |
| Circulation trapped round a hole | Vinen, Proc. R. Soc. A 260, 218 (1961), via [40] | A quantum of circulation trapped on a wire in He II is stable and measurable [S, MEASURED] |

**NOT FOUND:** I found no published study that puts Hebbian or plastic coupling dynamics on a 2D or 3D XY or Kuramoto *lattice* and follows vortex pinning, stabilisation or destruction. Several targeted searches returned only the separate pieces above. The closest is a 2025 study of Hebbian couplings in memristive FitzHugh–Nagumo neurons, which affect spiral emergence and drift; those neurons are not phase oscillators.

### 2.2 What the CLR does to a vortex: a derivation from the corpus equation [I]

The standard CLR is K̇ = η(R₀(K) cos Δθ − K/r), with R₀ = I₁/I₀ (emergent_clr.md:18, git 2026-03-06). R₀ is increasing and concave, R₀′(0) = 1/2, and R₀(K) < K/2 for K > 0. So a non-zero fixed point exists if and only if r cos Δθ / 2 > 1, that is **cos Δθ > 2/r**. Otherwise the bond decays to K = 0. DERIVED; numbers REPRODUCED in `clr_bond_threshold.out`:

| Bulk equilibrium K* (cos = 1) | r = K*/R₀(K*) | Bond survives only if \|Δθ\| < | Radius inside which a unit vortex's bonds die |
|---|---|---|---|
| 2/π | 2.100 | 17.7° | about 3.2 lattice units |
| 8/π² | 2.160 | 22.2° | about 2.6 |
| 16/π² | 2.595 | 39.6° | about 1.4 |
| 2.0 | 2.866 | 45.8° | about 1.25 |
| 4.0 | 4.632 | 64.4° | about 0.9 |

A square-plaquette vortex core carries Δθ of about 90° on each core bond (cos = 0), so those bonds always die. A hexagonal ring, as on a honeycomb or diamond lattice, carries about 60°. Whether those bonds survive depends on r. Once one bond on a ring weakens, it also takes more of the 2π twist, because current conservation round the ring gives K_i sin Δθ_i equal on every bond. So I expect a runaway that concentrates the twist on one bond and cuts it. That runaway is my expectation, not a computed result.

The bipartite form K̇ = η(R₀(K)² cos Δθ − K/r) (emergent_clr.md:44) is bistable: near K = 0 the drive is about K²/4, so K = 0 is always locally stable. A bond that falls below the unstable branch dies and stays dead. With r = r* = 6.92, the value chosen to put the equilibrium at K_BKT (emergent_clr.md:55-61), **K_BKT = 0.637 is the unstable branch**. The stable state is K ≈ 5.70, and at Δθ ≥ 60° no non-zero state exists (REPRODUCED). emergent_clr.md:119 states the rule "automatically equilibrates at K = K_BKT": WRONG as a stability statement. The corpus's own emergent_clr_derivation.md:146-148 lists the stable equilibrium at r* as K = 6.35, which agrees in kind (stable state far above K_BKT) but not in value with my 5.70. The variant behind 6.35 was not traced.

Put the CLR together with the published vacancy-pinning results [29, 30] and the persistent-circulation picture [40], and what I expect the CLR to do is this:

1. It cuts the bonds at a vortex core. That makes a vacancy-like hole: a self-made pinning centre. The hole lowers the core energy, as a real vacancy does [29, 30].
2. The lattice is then no longer simply connected. The winding becomes circulation round a hole, which can change only by a phase slip across a surviving bond. This is π₁ protection of the same kind as a persistent current in a ring, or Vinen's circulation on a wire.
3. With the bistable rule, the cut is permanent even after the phase pattern changes, so the lattice keeps a "scar" where the vortex was.
4. The log-divergent far-field energy πK* ln(L/a) is untouched, because far bonds sit at K*. The CLR changes the core, not the long-range cost. In 2D thermal equilibrium, vortex–antivortex binding below the transition therefore still holds.

**This is not a knot.** A knot is a closed curve embedded in 3D. In 2D the right invariant is the winding number. In 3D, however, there *is* a route to genuine knot protection, and it is testable:

- If the CLR carves a K = 0 *tube* along a vortex line, then a knotted vortex loop becomes a knotted hole, a knot complement.
- The knot type could then change only by reconnection. The tube walls would block reconnection unless bonds regrow, which the bistable rule forbids.
- The literature says knots in plain superfluids untie by reconnection [36] and knots in excitable media are at best metastable or selectively stable [37, 38]. A CLR-carved tube would be a new stabilising mechanism. I found no published analogue.

### 2.3 What this means for the program [I]

- The owner's belief that the CLR was "holding the vortex" is plausible on published physics, through the vacancy-pinning mechanism [29, 30]. The literature supports the claim that self-generated weak bonds pin defects. It does not support calling this a topological knot in 2D.
- Four tests would settle it, all small and all needing no organism run:
  1. Run CLR plus phase dynamics on a 2D lattice with one vortex. Record the K map at the core. Then push the vortex with a weak applied twist, or with noise, and compare its depinning threshold with and without the CLR.
  2. Repeat on honeycomb and square lattices to see the ring-size dependence predicted above.
  3. Repeat with the R₀ and R₀² forms to see the scar.
  4. In 3D, seed a vortex ring and a trefoil and check whether a K = 0 tube forms and blocks reconnection, against the published untying times [36].
- A spiral-wave-chimera core [33–35] is the phase-only alternative to a cut core. The two should be told apart by measuring local order inside the core: incoherent oscillators with K > 0 (a chimera) versus K ≈ 0 (a cut).

---

## Question 3. Derivations of the fine-structure constant

### 3.1 History

| Attempt | Value of 1/α | Status in the literature |
|---|---|---|
| Eddington 1929, then later | 136, later 137 exactly | First to treat 1/α as a whole number. Abandoned once measurements excluded both [S, 42, 43] |
| Wyler 1969, C. R. Acad. Sci. Paris 269, 743 | (9/8π⁴)⁻¹(π⁵/2⁴5!)^{−1/4} = 137.036082 (608 ppb from CODATA 2022, REPRODUCED) | Volumes of bounded symmetric domains. Pease: wrong Poisson-kernel coefficient. Robertson: an extra scaling factor destroys the agreement [S, 43]. Physics Today letters (1971) note equally good alternative formulas [S, via search summaries] |
| Rosen 1976 | 4π/[N(N−1)], N = 42: 137.0324 (26 ppm, REPRODUCED) | The group order is not fixed by physics; S₆ or S₈ give very different values [S, 43] |
| β-function zero (Adler and others) | — | Disagrees with the known perturbative coefficients; QED has no low-energy fixed point [S, 43] |
| Gilson (about 1996–2001) | 29 cos(π/137) tan(π/(137·29))/π: 137.0359998 (4.4 ppb, REPRODUCED) | Integers 137 and 29 chosen; the author concedes it may be "pure numerology" [S, 45] |
| Dattoli 2010 | Matches to the last digit | Built deliberately from π and 137 to show how easy such matches are; "no physical basis" [S, 46] |
| Atiyah 2018 | Claimed via a "Todd function" | Not accepted. Critics noted α is measured and scale-dependent, and that the function was not well defined [S, 48, weak sources] |
| Rañada & Trueba 1998 | Topological q₀ = √(ħc) ≈ 3.3 e | Quantises charge topologically but does not give α; says all attempts to predict α have failed [S, 18] |

### 3.2 Why physicists reject numerical formulas

1. **The look-elsewhere effect.** [S] Formulas are cheap: Dattoli builds one that matches to the last digit [46], and equally good alternatives to Wyler's formula were exhibited in reply. Good (1990) treats numerology in Bayesian terms. A formula's prior probability depends on its complexity, so related numbers must not get independent complexity credit [S, 47, read in part].
2. **α is not one number.** [S, MEASURED] α runs with scale. Low-energy (Thomson-limit) α⁻¹ = 137.035999177(21) [49]. At the Z mass, α⁻¹(M_Z²) = 128.947 ± 0.012 [53]. The leptonic part of Δα is 314.98 × 10⁻⁴ and the hadronic part (five flavours) is about 0.0276, taken from e⁺e⁻ data because perturbative QCD fails there [53]. L3 measured the running directly at LEP in Bhabha scattering, C = 1.05 ± 0.07 ± 0.14 against the QED value C = 1; constant α is excluded [S, 52]. So the number 1/137.036 is the coupling after screening by every lighter charged particle. It already contains m_e, m_μ, m_τ and hadron physics.
3. **Rigidity against new data.** [S] Algebraic formulas leave "almost no room for an adjustment" when measurements improve. A fundamental constant would be expected to come from the dynamics of the field theory, not from a classical invariant [43].
4. **Precision.** [S, MEASURED] CODATA 2022 gives a relative uncertainty of 1.5 × 10⁻¹⁰ [49]. α from the 0.13-ppt electron g-2 measurement is 137.035999166(15) [50]. The Rb and Cs atom-recoil values, 137.035999206(11) and 137.035999046(27), disagree by more than 5σ [S, 51]. A formula has to be judged at that level.
5. **Constancy.** [S, MEASURED] Optical clocks bound α̇/α at 1.0(1.1) × 10⁻¹⁸ per year [54]. A derivation must either fix α to that stability or predict a variation.

### 3.3 What a credible derivation would have to predict besides the number

Synthesised from [43, 49–54]; the list is my inference [I]:

- **The running.** Either derive α(Q²) at every scale (equivalently the β-function, which depends on the charged spectrum), or explain why the Thomson-limit value is the one a lattice should produce. That is the value that already contains the electron, muon, tau and hadron loops.
- **The electroweak relations.** In the Standard Model, e = g sin θ_W, so α is not independent of the SU(2) coupling and the mixing angle (textbook; not re-checked online). A derivation of α alone, without sin²θ_W, raises the question of why only that combination comes out.
- **The anomaly coefficients**, not just the α/2π term. QED predicts a_e as a series in α/π with known coefficients. Writing α/2π into an exponent (alpha_minimal_derivation.md:111-121) is not the same as predicting a_e.
- **A second, independent number** fixed before seeing the data: a mass ratio, α_s, sin²θ_W, or a lattice observable at a different scale.
- **Uniqueness.** The construction should leave no choices of function, power or scale that were picked by comparison with 137.036.

### 3.4 The corpus formula on this scale

All REPRODUCED in `alpha_context_checks.out` and `historical_formulas.out`.

| Item | Value | Comment |
|---|---|---|
| R₀(2/π)⁴ | 8.4514 × 10⁻³ = 1/118.32 | I₀(2/π) = 1.103917 and I₁(2/π) = 0.334710. alpha_minimal_derivation.md:84-85 prints 1.10787 and 0.33604, which are slightly wrong, though their ratio 0.30320 is right (minor) |
| Self-consistent BKT formula (alpha_one_page_summary.md:15-27, git 2026-03-13) | 137.032051 | −28.8 ppm. Same order as Rosen 1976 (26 ppm) |
| Exponent needed for CODATA | 0.6078114, against 1/√e + α/2π = 0.6076921 | The fit freedom is a single real exponent; a gap of 1.2 × 10⁻⁴ in the exponent is the whole 28.8 ppm |
| Toy look-elsewhere | 95 simple constants tried as the exponent c | Only 1/√e lands within 30 ppm; the next best (6/π²) is at 310 ppm. With c in [0.3, 1.2], 1/α spans 127–158. This one slot alone gives roughly a few-percent chance of a 30-ppm hit, before counting the other choices: the power z = 4, the ratio π/4, the α/2π term, K = 2/π, and the function R₀ |
| Selection by fit inside the corpus | da1_kbulk_bkt_theorem.md:518 | "15 candidate functions f(η) tested. Only exp(−2η) gives 1/α within 0.01%." This is look-elsewhere by construction (ASSERTED as derivation, actually a fit) |
| VP-crossover value (da1:576-583, git 2026-03-13) | 137.036000 | +6.0 ppb: **39σ** from CODATA 2022 and 56σ from the g-2 value; same order as Gilson's 4.4 ppb |
| "within CODATA's ±80 ppb uncertainty" (da1:524) | — | **WRONG.** CODATA 2022 relative uncertainty is 0.15 ppb [49]; CODATA 2018 is about the same |
| "10.9 g-factor digits" (da1:580-583) | 6.0 ppb in α gives 7.0 × 10⁻¹² in g/2, about 11.2 digits | Not an independent test. The leading 1.00 of g/2 adds about 3 digits to α's accuracy, so CODATA α itself scores 12.8 "digits" |
| Q_match = (Q_lat/e)·exp(3R₀⁴) = 0.436 m_e (da1:560-562) | — | A second continuous choice (the crossover scale) set within the corpus; the literature has no such scale below m_e, where running is suppressed [I] |

### 3.5 What this means for the program [I]

- "Very close" is true in the numerological sense, and the literature shows that closeness at the ppm to ppb level is routinely reached by formulas with no physics in them (Wyler, Rosen, Gilson, Dattoli). On published standards, closeness alone is not evidence.
- The corpus construction has at least two places where a choice was made by comparison with 137.036: the 15-function test (da1:518) and the crossover scale (da1:560-562). By Good's criterion, and by the community's, those choices must be counted.
- What would change minds is the list in 3.3. The cheapest real test is a *second* prediction made before any comparison: for example, the same construction's sin²θ_W or the running between two scales.

---

## Question 4. Does K = 2/π or 16/π² appear in any published relation to α?

### 4.1 What 2/π is in the literature

- **[S, PROVED/MEASURED]** Nelson and Kosterlitz (PRL 39, 1201, 1977) showed that at the 2D BKT transition, the *renormalised* superfluid stiffness jumps to the universal value ρ_s/T = 2m²k_B/(πħ²), that is K_R = 2/π [55]. Bishop and Reppy confirmed it in helium films (1978) [S, via 55's secondary sources].
- **[S, MEASURED]** The *bare* coupling at the transition is not universal:
  - square lattice: β_KT = 1.1199(1) [56];
  - honeycomb: T_BKT = 0.575(8), so K ≈ 1.74 [57];
  - 3D has no BKT transition. The simple-cubic XY model has an ordinary continuous transition at K_c = 0.4541655(10) [58]. There the helicity modulus vanishes continuously, with Josephson scaling [S, 59], and has no universal jump.
- **[I, REPRODUCED]** At the real square-lattice bare coupling, R₀(1.1199)⁴ = 1/17.7; on the honeycomb it is 1/5.6. The "bare α" of 1/118 appears only when the renormalised 2/π is inserted as a bare single-bond coupling.
- **Corpus statements this bears on:**
  - bkt_clr_interplay_theorem.md:15 places BKT at K = 2/π on the 2D torus.
  - :713 says "We use only the bare BKT condition K_BKT = 2/pi ... The RG corrections shift K_BKT slightly from the bare value."
  - For the standard square-lattice XY model, the bare critical coupling is 1.12, 76% above 2/π, so the shift is not slight. **WRONG.**
  - The claim at :561 that Monte Carlo shows the sharpest drop in vortex density near K ≈ 0.637 would need checking against [56]. I did not trace that data.
  - da1_kbulk_bkt_theorem.md:588-589 applies K_BKT = 2/π to the 3D diamond lattice. **WRONG** on published statistical mechanics [58, 59], unless a 2D sublattice or layered argument is given; I found none.
  - coherence_landscape_manifold.md:9 (corrected 2026-11-10) already says the single-bond geometry shows "nothing special at K_BKT": consistent.

### 4.2 Search result

**NOT FOUND.** Several generic searches found no peer-reviewed relation between 2/π (the BKT jump) and the fine-structure constant, and none between 16/π² and α. The constant 16π² is common in 4D field theory, but as the one-loop factor 1/(16π²) [I, textbook], which is a different object.

### 4.3 Published places where α-like couplings meet BKT-type or lattice transitions

| Setting | Relation | Where the physical α sits |
|---|---|---|
| Vacuum impedance | α = Z₀/(2R_K) exactly (R_K = h/e²) | [I, standard identity, REPRODUCED: 1/137.035999] |
| Josephson junction chains and the superconductor–insulator transition | Kuzmin et al. (Nat. Phys. 2019) call Z/R_Q an "effective fine-structure constant" and reach values above 1 [S, 60]. The dissipative (Schmid) transition sits at environment impedance about R_Q = h/4e² [S, 61]; its observability is disputed [S, 61] | Free space has Z₀/R_Q = 8α ≈ 0.058 [I, REPRODUCED]: more than an order of magnitude from critical |
| 2D XY vortex Coulomb gas / 2+1D duality | Vortex pair energy 2πK ln r; at the BKT point 2πK_R = 4 (plasma parameter 4). The dual charge² = (2π)²K, so e²/4π = πK ≈ 2 at K_R = 2/π, up to convention factors of 2 [I, from the standard duality [23]] | Order one, not 1/137 |
| 4D compact U(1) lattice gauge theory | First-order confinement–Coulomb transition at β_c = 1.0111 [S, 62]; with β = 1/e², bare α_c = 1/(4πβ_c) ≈ 1/12.7 [I] | Physical QED is deep in the Coulomb phase, far from the transition |
| Emergent QED in quantum spin ice | α_QSI more than 10 × 1/137 and tunable [S, 22] | Emergent α is a material parameter |

### 4.4 What this means for the program [I]

The literature gives 2/π one firm meaning: the renormalised stiffness at a 2D BKT point. It gives α no relation to it. Every published setting where a vortex or lattice transition meets an α-like coupling either puts that coupling at order one at criticality, or puts physical α far from the critical point. Any program claim linking K_BKT = 2/π to α has to supply its own bridge. It also has to say why a 2D universal number applies on a 3D lattice.

---

## Question 5. Nested and hierarchical synchronisation measures

### 5.1 The literature

| Source | What it gives |
|---|---|
| Ando & Simon, Econometrica 29, 111 (1961); Simon, Proc. Am. Phil. Soc. 106, 467 (1962) [64] | Nearly decomposable systems: block-diagonal-dominant matrices relax fast within blocks and slowly between them, so the variables can be aggregated level by level. The original "hierarchy = time-scale separation" theorem [S, PROVED] |
| Arenas, Díaz-Guilera & Pérez-Vicente, PRL 96, 114102 (2006) [63] | Kuramoto synchronisation on networks with nested communities proceeds in stages. The stages match hierarchical gaps in the Laplacian spectrum, so topological scales appear as dynamical time scales [S] |
| Gfeller & De Los Rios, PRL 99, 038701 (2007); PRL 100, 174104 (2008) [65] | Spectral coarse-graining keeps the slow Laplacian or random-walk modes while shrinking the network; extended to oscillator synchronisation [S] |
| Delvenne, Yaliraki & Barahona, PNAS 107, 12755 (2010) [66] | Markov stability: Markov time is a resolution parameter that sweeps a hierarchy of ever coarser partitions without a fixed gap threshold. Modularity is the one-step limit and Fiedler spectral clustering the long-time limit [S] |
| Villegas, Gili, Caldarelli & Gabrielli, Nat. Phys. 19, 445 (2023) [71] | Laplacian renormalisation group with Kadanoff "supernodes": a principled multi-scale coarse-graining [S] |
| Pecora et al., Nat. Commun. 5, 4079 (2014) [67] | Cluster synchronisation predicted from network symmetries, plus "isolated desynchronisation", where one cluster loses sync while the others hold [S] |
| Shanahan, Chaos 20, 013108 (2010) [68] | Metastability index: the variance over time of each community's synchrony, averaged over communities; plus a chimera index [S] |
| Tononi, Sporns & Edelman, PNAS 91, 5033 (1994) [69] | Neural complexity C_N, built from mutual information across subset sizes. It is high when small subsets are independent (segregated) and large subsets are integrated: a multiscale "complexity" in the sense of the original law [S] |
| Villegas, Moretti & Muñoz, Sci. Rep. 4, 5990 (2014); Moretti & Muñoz, Nat. Commun. 4, 2521 (2013) [70] | On hierarchical-modular networks (the connectome), synchronisation is frustrated, giving an extended intermediate phase (a Griffiths-like phase), analysed with spectral graph theory [S] |
| Lachaux et al., Hum. Brain Mapp. 8, 194 (1999) [72] | Phase-locking statistics between signals, with surrogate-based significance: the standard pairwise building block for clustering phase locking hierarchically [S] |

### 5.2 How the corpus NPD maps onto it [I]

- **npd_spectral_theorem.md:86-96 (git 2026-02-10)** defines NPD_spec as the number of gap-separated tiers of the weighted Laplacian L_K. That is the Arenas et al. construction [63] applied to a plastic K. The recursive coarse-graining in deep_npd_theorem.md (the coarsened coupling K_eff summed over the bonds between clusters, lines 34-50) is spectral coarse-graining [65] or a single Laplacian-RG step [71]. The justification (slow inter-cluster modes, fast intra-cluster modes) is Simon–Ando [64].
- **The definition depends on a threshold γ_gap.** The baseline-relative version (npd_spectral_theorem.md:98-122) is a sensible guard against stochastic-block-model artefacts. The literature offers threshold-free alternatives: Markov-stability scans [66], spectral-gap profiles of log λ_i as in [63], and Laplacian-RG flows [71].
- **The literature has no single "depth" number.** It reports hierarchies as dendrograms or as stability-over-time curves. Depth is then the number of persistent plateaus, and it carries an uncertainty.

### 5.3 What this means for the program [I]

- NPD is not a new measure in form. It is a dynamics-driven, plasticity-specific use of a known spectral construction. Citing [63–66, 71] would place it correctly. Its novelty claim should rest on *what the plasticity does* to the hierarchy, not on the measure.
- Measurement recommendations, taken from the literature's practice:
  - report NPD as a function of the gap threshold, or use Markov-stability plateaus;
  - compare against degree-preserving and block-model null graphs;
  - check the spectral tiers against a direct dynamical measure: staged sync times as in [63], or per-level phase-locking with surrogates as in [72];
  - report C_N [69] alongside it if the aim is the original law's "complexity" factor.
- Literature warning [S, 70]: hierarchical-modular structure with heterogeneous frequencies gives frustrated, intermediate synchronisation rather than clean nested locking. A depth measure should be tested on such networks before it is trusted.

---

## Bearing on the owner's three beliefs [I]

| Belief | What the literature supports | What it does not support |
|---|---|---|
| "The alpha work was very close." | The numbers are as close as the corpus says (28.8 ppm; 6 ppb after the crossover step) | That closeness means anything. Historical formulas reach the same closeness with no physics. The closed value is 39σ off current data. Two steps were chosen by comparison with the target. The BKT input is used as a bare coupling, and on a 3D lattice |
| "CLR was holding the vortex." | Self-made weak bonds pinning a vortex: the vacancy-pinning literature makes this very plausible, and the corpus CLR equation implies cutting the core bonds | — |
| "…as a topological knot." | In 3D, a CLR-carved tube could make a knotted vortex genuinely knot-protected; untested, no published analogue | Calling a 2D vortex a knot: in 2D it is winding (π₁) protection round a hole |
| NPD as "complexity" | A spectral hierarchy measure with good published roots | A unique, threshold-free number; use the published threshold-free variants and nulls |

---

## Scratch files

| File | Content |
|---|---|
| `vortex_literature/alpha_context_checks.py` / `.out` | Corpus formula reproduction; exponent fit; precision against CODATA 2022 and the g-2 value of α; "g digits"; R₀ at the published bare couplings; Villain mapping; Z₀/R_Q = 8α; Coulomb-gas coupling at BKT; toy look-elsewhere count |
| `vortex_literature/historical_formulas.py` / `.out` | Wyler, Rosen, Gilson, Eddington values against CODATA 2022 |
| `vortex_literature/clr_bond_threshold.py` / `.out` | CLR bond-survival threshold for the R₀ and R₀² forms; the instability of K_BKT in the bipartite form |

All scripts are pure Python. The first imports numpy but does not use it. Each runs in under a second.

---

## References

Each entry gives where it was read: abstract (abs), full text (full), or secondary summary (sec).

1. H. Kragh, "The vortex atom: a Victorian theory of everything", Centaurus 44, 32–114 (2002). https://scrambledmessages.ac.uk/documents/80/Kragh_H_Vortex_Atom_Centaurus_2002.pdf (sec)
2. "Vortex theory of the atom", Wikipedia (Kelvin 1867; abandonment; Tait; Skyrme), citing Kragh 2002 and Silliman 1963. https://en.wikipedia.org/wiki/Vortex_theory_of_the_atom (sec)
3. J. G. Williamson, M. B. van der Mark, Ann. Fond. Louis de Broglie 22, 133–160 (1997). (sec; original not retrieved)
4. L. Faddeev, A. J. Niemi, Nature 387, 58–61 (1997). https://www.nature.com/articles/387058a0 (abs)
5. R. A. Battye, P. M. Sutcliffe, PRL 81, 4798 (1998), arXiv:hep-th/9808129. (abs)
6. S. Krusch, J. M. Speight, Commun. Math. Phys. 264 (2006), arXiv:hep-th/0503067. (abs)
7. D. Auckly, J. M. Speight, arXiv:hep-th/0411010. (abs)
8. D. Finkelstein, J. Rubinstein, J. Math. Phys. 9, 1762–1779 (1968). (abs/sec)
9. E. Witten 1983 (Wess–Zumino term; Skyrmion a fermion for odd N_c), via nLab "Skyrmion". https://ncatlab.org/nlab/show/Skyrmion (sec)
10. R. Jackiw, C. Rebbi, PRL 36, 1116 (1976); P. Hasenfratz, G. 't Hooft, PRL 36, 1119 (1976). (abs)
11. D. Hestenes, Found. Phys. 20, 1213 (1990); Found. Phys. 40, 1–54 (2009/2010); arXiv:0802.2728, 0802.3227. (abs/sec)
12. T. Adamo, E. T. Newman, "The Kerr–Newman metric: a review", arXiv:1410.6626 (Carter 1968 g = 2). (abs/sec)
13. S. Ferrara, M. Porrati, V. L. Telegdi, PRD 46, 3529 (1992); B. Holstein, arXiv:hep-ph/0607187. (abs/sec)
14. D. Bourilkov, LEP2 Bhabha contact-interaction analysis, arXiv:hep-ph/0002172 (electron size < 2.8 × 10⁻¹⁹ m, 95% CL). (abs)
15. ATLAS Collaboration, JHEP 11 (2020) 005 (non-resonant dilepton; Λ > 35.8 TeV). (abs)
16. S. J. Brodsky, S. D. Drell, PRD 22, 2236 (1980). (abs)
17. H. Dehmelt, Physica Scripta T22 (1988), via secondary discussions (e.g. arXiv:1207.1743). (sec)
18. A. F. Rañada, J. L. Trueba, Phys. Lett. B 422, 196 (1998), arXiv:hep-th/9802166. (abs)
19. G. H. Derrick, J. Math. Phys. 5, 1252 (1964), via arXiv:hep-th/0607216 and arXiv:hep-th/9811238 (baby Skyrme). (sec)
20. S. L. Sondhi, A. Karlhede, S. A. Kivelson, E. H. Rezayi, PRB 47, 16419 (1993). (abs/sec)
21. M. Levin, X.-G. Wen, Rev. Mod. Phys. 77, 871 (2005), arXiv:cond-mat/0407140. (abs)
22. S. D. Pace, S. C. Morampudi, R. Moessner, C. R. Laumann, PRL 127, 117205 (2021), arXiv:2009.04499. (abs)
23. Particle–vortex duality (Peskin 1978; Dasgupta & Halperin 1981; Fisher & Lee 1989), via D. Tong, lecture slides. https://www.damtp.cam.ac.uk/user/tong/talks/pv.pdf (sec)
24. P. Seliger, S. C. Young, L. S. Tsimring, "Plasticity and learning in a network of coupled phase oscillators", arXiv:nlin/0110044 (PRE 65, 041906 (2002); journal reference not re-checked online). (abs)
25. T. Aoki, T. Aoyagi, PRL 102, 034101 (2009). (abs/sec)
26. R. Berner, T. Gross, C. Kuehn, J. Kurths, S. Yanchuk, Phys. Rep. 1031, 1–59 (2023), arXiv:2304.05652. (abs)
27. R. W. Penney, A. C. C. Coolen, D. Sherrington, J. Phys. A 26, 3681 (1993). (abs)
28. V. Dotsenko, S. Franz, M. Mézard, J. Phys. A 27, 2351 (1994). (abs)
29. G. M. Wysin, PRB 71, 094423 (2005), arXiv:cond-mat/0411205. (abs)
30. O. Kapikranian, Yu. Holovatch, PRB 81, 134437 (2010), arXiv:1003.2534. (abs)
31. I. S. Popov, A. P. Popova, P. V. Prudnikov, EPL 128, 26002 (2019), arXiv:1808.06344. (abs)
32. C. J. Lobb, D. W. Abraham, M. Tinkham, PRB 27, 150 (1983), as cited in arXiv:cond-mat/0503361. (sec)
33. S. Shima, Y. Kuramoto, PRE 69, 036213 (2004), arXiv:nlin/0309052. (abs)
34. E. A. Martens, C. R. Laing, S. H. Strogatz, PRL 104, 044101 (2010), arXiv:0910.5389. (abs)
35. L. Liu, N. Uchida, "Topological defects in spiral wave chimera states", arXiv:2511.21058 (2025). (abs)
36. D. Kleckner, L. H. Kauffman, W. T. M. Irvine, Nat. Phys. 12, 650 (2016), arXiv:1507.07579. (abs)
37. P. M. Sutcliffe, A. T. Winfree, PRE 68, 016218 (2003), arXiv:nlin/0305025. (abs)
38. J. Binysh, C. A. Whitfield, G. P. Alexander, PRE 99, 012211 (2019), arXiv:1809.04567. (abs)
39. H. W. Lau, J. Davidsen, PRE 94, 010204 (2016), arXiv:1509.02774. (abs)
40. W. F. Vinen, Proc. R. Soc. A 260, 218 (1961), via "Sixty years of quantized circulation", arXiv:2306.15528. (sec)
41. "Frequency precision of two-dimensional lattices of coupled oscillators with spiral patterns", arXiv:1303.1548. (sec)
42. H. Kragh, "Magic number: a partial history of the fine-structure constant", Arch. Hist. Exact Sci. 57, 395–431 (2003). (sec)
43. U. D. Jentschura, I. Nándori, Eur. Phys. J. H 39, 591–613 (2014), arXiv:1411.4673. (full, ar5iv)
44. A. Wyler, C. R. Acad. Sci. Paris 269, 743 (1969), via [43] and Physics Today 1971 coverage. (sec)
45. J. G. Gilson, arXiv:quant-ph/0112043, quant-ph/0112033. (abs/sec)
46. G. Dattoli, "The fine structure constant and numerical alchemy", arXiv:1009.1711 (2010). (abs)
47. I. J. Good, "A quantal hypothesis for hadrons and the judging of physical numerology", in G. R. Grimmett, D. J. A. Welsh (eds.), *Disorder in Physical Systems* (Oxford, 1990). https://www.statslab.cam.ac.uk/~grg1000//books/hammfest/9-jg.pdf (full, pp. 1–3 only)
48. Atiyah 2018 coverage: Science news; J. D. Cook blog. (sec; weak)
49. CODATA 2022 (NIST): α⁻¹ = 137.035 999 177(21). https://physics.nist.gov/cuu/pdf/wall_2022.pdf ; J. Phys. Chem. Ref. Data 54, 033105 (2025). (table)
50. X. Fan, T. G. Myers, B. A. D. Sukra, G. Gabrielse, PRL 130, 071801 (2023), arXiv:2209.13084. (abs)
51. L. Morel et al., Nature 588, 61 (2020); R. H. Parker et al., Science 360, 191 (2018). (abs)
52. L3 Collaboration, Phys. Lett. B 623, 26 (2005), arXiv:hep-ex/0507078. (abs)
53. A. Keshavarzi, D. Nomura, T. Teubner, arXiv:1706.09436 and arXiv:1908.00921 (α⁻¹(M_Z²) = 128.947(12)). (abs/sec)
54. R. Lange et al., PRL 126, 011102 (2021). (abs)
55. D. R. Nelson, J. M. Kosterlitz, PRL 39, 1201 (1977). (abs/sec)
56. M. Hasenbusch, J. Phys. A 38, 5869 (2005), arXiv:cond-mat/0502556 (β_KT = 1.1199(1)). (abs)
57. F. E. F. de Andrade, L. N. Jorge, C. J. DaSilva, arXiv:2406.12076 (honeycomb T_BKT = 0.575(8)). (abs)
58. M. Hasenbusch, arXiv:cond-mat/0504173 (3D XY K_c = 0.4541655(10)). (sec)
59. M. E. Fisher, M. N. Barber, D. Jasnow, PRA 8, 1111 (1973). (abs)
60. R. Kuzmin et al., Nat. Phys. (2019), arXiv:1805.07379 (effective fine-structure constant Z/R_Q > 1). (abs/sec)
61. Schmid transition: arXiv:2304.05806 (observation); arXiv:1905.01161, 2307.04835, 2312.14754 (disputed). (abs)
62. Compact U(1): Arnold, Lippert, Neuhaus, Schilling, arXiv:hep-lat/0011058; Vettorazzo, de Forcrand, arXiv:hep-lat/0409135 (β_c = 1.0111331(15)). (abs)
63. A. Arenas, A. Díaz-Guilera, C. J. Pérez-Vicente, PRL 96, 114102 (2006), arXiv:cond-mat/0511730. (abs)
64. A. Ando, H. A. Simon, Econometrica 29, 111–138 (1961); H. A. Simon, Proc. Am. Philos. Soc. 106, 467–482 (1962). (abs/sec)
65. D. Gfeller, P. De Los Rios, PRL 99, 038701 (2007), arXiv:0706.0812; PRL 100, 174104 (2008), arXiv:0708.2055. (abs)
66. J.-C. Delvenne, S. N. Yaliraki, M. Barahona, PNAS 107, 12755 (2010), arXiv:0812.1811. (abs)
67. L. M. Pecora et al., Nat. Commun. 5, 4079 (2014), arXiv:1309.6605. (abs)
68. M. Shanahan, Chaos 20, 013108 (2010), arXiv:0908.3881. (abs)
69. G. Tononi, O. Sporns, G. M. Edelman, PNAS 91, 5033–5037 (1994). (abs)
70. P. Villegas, P. Moretti, M. A. Muñoz, Sci. Rep. 4, 5990 (2014); P. Moretti, M. A. Muñoz, Nat. Commun. 4, 2521 (2013). (abs)
71. P. Villegas, T. Gili, G. Caldarelli, A. Gabrielli, Nat. Phys. 19, 445–450 (2023). (abs)
72. J.-P. Lachaux, E. Rodriguez, J. Martinerie, F. J. Varela, Hum. Brain Mapp. 8, 194–208 (1999). (abs)

**Cited from memory, not re-checked online:** Kosterlitz & Thouless, J. Phys. C 6, 1181 (1973); Skyrme, Proc. R. Soc. A 260, 127 (1961); Adkins, Nappi & Witten, Nucl. Phys. B 228, 552 (1983); Nielsen & Olesen, Nucl. Phys. B 61, 45 (1973); e = g sin θ_W (textbook electroweak theory).

### Corpus files cited (read-only)

All under `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/papers/current/lattice_theory/`:

- `alpha_one_page_summary.md`: lines 3, 15-27; git 986aad3c5, 2026-03-13.
- `alpha_minimal_derivation.md`: lines 84-85, 111-121, 218-226; git 2026-03-13.
- `da1_kbulk_bkt_theorem.md`: lines 518, 524, 528-539, 560-562, 576-583, 588-589; git 986aad3c5, 2026-03-13.
- `bkt_clr_interplay_theorem.md`: lines 15, 43, 561, 713; git afd095c87, 2026-02-20.
- `emergent_clr.md`: lines 18, 44, 55-61, 119; git 2026-03-06.
- `emergent_clr_derivation.md`: lines 146-148; git 2026-03-06.
- `emergent_dirac_vortex_core.md`: lines 1-20; git 2026-02-20.
- `npd_spectral_theorem.md`: lines 86-122; git 2026-02-10.
- `deep_npd_theorem.md`: lines 34-50; git 2026-02-10.
- `coherence_landscape_manifold.md`: line 9; git 2026-11-10.
