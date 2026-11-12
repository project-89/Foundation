# Alpha and the electron vortex: what holds, what failed, what to do next

Synthesis for Michael, 2026-11-12.

This document draws on eight researcher reports in this folder (`alpha_chain.md`, `alpha_audits.md`, `alpha_steelman.md`,
`alpha_lookelsewhere.md`, `vortex_map.md`, `vortex_math.md`, `vortex_test.md`, `vortex_literature.md`) and on the
2026-11-11 quick pass (`/Users/parzival/workspace/foundation-runs/workers_2026-11-11/corpus_vortex_vacuum.md`). Where two
reports disagreed, or where a claim carries weight, I opened the corpus file, the Lean file or the data myself, and I cite
those by line. My own numerics are in `alpha_vortex_synthesis/synth_checks.py`, with output in `synth_checks.out`
(numpy only, under one second). Every repository was treated as read-only, and no organism was run.

**Labels.**
- **PROVED**: Lean, named, with file and line.
- **MEASURED**: a data file is present and I or a researcher traced it. "Read here" means I opened it myself.
- **REPRODUCED**: recomputed by a script. The parentheses name who ran it; "here" means `synth_checks`.
- **DERIVED**: informal mathematics.
- **ASSERTED**: stated in the corpus without backing.
- **WRONG**: the reason is given.
- **NOT FOUND**.

**Paths.**
- `CL` = `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice`.
- `FD` = `/Users/parzival/workspace/foundation-lean-integrate2`.
- `PAPER` = `CL/papers/publication/coherence_lattice_alpha/paper.tex` (last commit 3db25eb25, 2026-07-05).
- `B_PHYS` = `FD/docs/reviews/external_review_2026-09-22/foundations/B_physics.md`.
- `DL` = branch `claude/driven-lattice` of the `CL/foundation` repository, directory `experiments/lm_core/theory/driven_lattice/`.

---

## 0. The short answer

**Alpha: close as a number, not close as a derivation.**

The arithmetic is right and the number is real. The fixed point of x = R₀(2/π)⁴ · (π/4)^(e^(−1/2) + x/2π), with
R₀ = I₁/I₀, is 1/137.0320512. That is 28.8 ppm below 1/α.

The derived part is smaller:
- Only the skeleton is derived: 1/R₀(2/π)⁴ = 118.32. Lean proves it, and it is 13.7% from 1/α.
- Every factor that moves 118 to 137 was chosen while the target was in view.
- The one step labelled PROVEN, "base = π/z", contains a factor-2 error. Done consistently, the base is π/2 and the formula
  gives 1/α = 89.9.

The ppb layer has no standing:
- Its last weight was solved backwards from the truncated value 137.035999.
- It was judged against an experimental uncertainty misread by a factor of 1,000.
- It does not survive the two-loop vacuum polarisation the paper leaves out, which adds +0.25 ppm.

How likely the 29 ppm hit is by chance depends on which family of formulas you compare it with:
- About 1 in 7, for the family that mirrors how the formula was actually found.
- 1 in 35 to 1 in 200, only if the menus the corpus wrote down were the whole search. The dated record says they were not.
- Ordinary, for any grammar of the same size.

As a derivation it is three missing lemmas away: what α *is* inside the model, a dressing computed inside the model, and a
matching scheme. The one check the model allows today points the wrong way.

**The electron as a vortex.** In two dimensions the picture is exact physics. A phase vortex is a charge of a dual U(1)
field, with a logarithmic Coulomb law and the phase wave as its photon. The corpus never wrote that duality down correctly,
but it is true. In three dimensions the picture fails:
- A U(1) phase has no point defects.
- Vortex rings interact as dipoles and have no preferred size, so no rest mass.
- Spin, statistics and g = 2 come from other objects in the corpus, not from the vortex.

**The coupling rule and the knot.** No run shows the coupling rule (the CLR) holding a vortex better than a frozen hole of
the same shape would. The mechanism is now understood exactly:
1. A bond keeps a positive coupling only while its alignment is above 4/r, in the Lean convention. So the rule cuts the
   bonds at a vortex core and digs a hole.
2. A hole that stays frozen pins the vortex behind a barrier of about five bulk couplings.
3. The live rule keeps cutting. It carries the hole along with the vortex, lays a string of dead bonds between a vortex
   and an antivortex, and lets the pair slide together and annihilate.

Several corpus claims do not survive checking:
- The corpus's one direct test, EXP-LT-195 E2 (2026-03-03), lost its vortex by sweep 2,800. Its journal says the vortex
  "survives 20,000 sweeps". With fixed uniform couplings the same vortex does survive.
- The "dead core" and "disconnected graph" of LT-105 and LT-174 are seams left by the way the phase fields were written,
  not properties of the vortex.
- None of the "Skyrmion" numbers is a topological charge.
- No code anywhere computes a knot invariant.

**What remains possible, and it is real.** Couplings can hold a winding in two ways:
- **By cutting.** Real couplings K ≥ 0, which is all the CLR has, can hold a winding only by cutting a hole. The winding
  round the hole is then protected the way flux is in a superconducting ring.
  - The Lean toy `SelfWritingRing` proves that couplings written by the ring's own phases keep a winding as a strict
    second-order maximum of the capital when the ring is long enough (8|q| < n). There is no trajectory theorem yet. This
    is the formal core of your chiral circulating loop.
- **By twisting.** Complex couplings (a phase twist A on each bond, already in Lean as `SpineGauge`) can store the winding
  smoothly, as a quantised circulation.
  - The one run that did this (the EP lattice, 2026-09-29, one seed) still held the vortex after teaching stopped.
  - Lean already shows the price. A stored 2π flux is invisible to the energy, so the held vortex is a memory with the
    stability of an ordered state, not a new topological charge.

In 3D the same two routes could hold linked or knotted vortex loops, round a carved tube or as stored twist. Nobody has
tried either. That is where "the CLR holding the vortex as a knot" can be made precise and tested. Section 5 says how.

---

## 1. What is solid

| # | Statement | Label and evidence |
|---|---|---|
| 1 | R₀(2/π) = 0.30320246167; 1/R₀(2/π)⁴ = 118.3229825 | PROVED as intervals (0.3031, 0.3033) and (118.1, 118.6): `FD/Foundation/Rung0_Substrate/R0Interval.lean:253, :332` (file added 2026-06-22). REPRODUCED (here; all four alpha reports) |
| 2 | Fixed point 1/α_BKT = 137.0320512366, −28.81 ppm against every modern reference (they agree to under 2 ppb) | REPRODUCED (here; alpha_chain, alpha_audits, alpha_steelman, alpha_lookelsewhere). Existence and uniqueness PROVED only on the unmerged branch `agent/alpha-readout` (`AlphaReadout.lean:193`, 93bf40208, 2026-08-25) |
| 3 | The published final value 137.0359989935 is correct arithmetic for the published recipe | REPRODUCED (here; alpha_chain) |
| 4 | On a star graph (a tree) the vertex ⟨∏ e^{i(θ_μ−θ₀)}⟩ = R₀^z | PROVED (elementary; `PAPER:1284-1286`) |
| 5 | The Gaussian nearest-neighbour *difference* variance is 2/(zK), so the K-free ratio the paper uses is 2π/z, not π/z | DERIVED (equipartition) and REPRODUCED: here 0.49999 (exact) and 0.49975 ± 0.00022 (sampled) against 2/(zK) = 0.5 on a 256² square lattice; on diamond by alpha_chain, alpha_audits and alpha_steelman. The paper's step (`PAPER:718-722`; `CL/papers/current/lattice_theory/da1_kbulk_bkt_theorem.md:152-166`, "PROVEN") is **WRONG** |
| 6 | 2/π is the *renormalised* 2D stiffness at the BKT point, not a bare coupling. The bare critical coupling is 1.1199 on the square lattice and about 0.77 on diamond | Literature (vortex_literature refs 55, 56) and REPRODUCED: vortex_math (K_R crosses 2/π between bare K = 1.05 and 1.12); alpha_steelman (diamond Binder crossing 0.770 ± 0.01) |
| 7 | The corpus's own Monte Carlo found the diamond XY lattice disordered at K = 2/π, with ⟨cos Δθ⟩ = 0.322 against R₀ = 0.303 | MEASURED (`CL/experiments/lattice_theory/out/plaquette_correction_alpha_results.json`, 2026-03-12, read here). REPRODUCED (alpha_audits 0.3233; alpha_steelman 0.3225) |
| 8 | Nothing specific to the CLR enters the α number | MEASURED (code, `alpha_137_verification.py:33-63`, per alpha_audits §0) |
| 9 | The final LCE weight was solved from the target, and the target was the nine-digit truncation 137.035999 | MEASURED (read here): `two_vertex_lce.py:49` (`INV_ALPHA_CODATA = 137.035999`), `:975-984` (k_eff solved), journal `2026-03-13-two-vertex-lce-gap-closure.md:72-78` |
| 10 | The paper misreads the Morel 2020 uncertainty by ×1,000 ("±0.000011 (±81 ppb)" at `PAPER:1157`; "±80 ppb" at `PAPER:639`). The true value is 81 ppt, so the final value is −19σ from Morel | **WRONG** in PAPER. First flagged in `B_PHYS:157-162` (2026-09-22, read here). Never repaired. REPRODUCED (here) |
| 11 | The omitted two-loop vacuum polarisation is +254 to +259 ppb, which is 160 times the claimed residual | DERIVED (Källén–Sabry low-q² coefficient 41/162) and REPRODUCED (here +254; alpha_steelman +258; alpha_chain +259) |
| 12 | The "11.4 matching digits of g" restate α; they are not a second test | REPRODUCED (alpha_lookelsewhere: α = 1/137.035999 gives the same 11.44) |
| 13 | Measured with the paper's own definition on the diamond lattice at K = 2/π, the vertex is 1.13 ± 0.01 × R₀⁴ (L = 8) and 1.12 ± 0.01 (L = 10). The lattice raises it, the opposite direction to the formula's dressing factor 0.8635 | REPRODUCED (alpha_steelman `s7`, `s7b`). Equilibrium XY only, not the CLR-living lattice |
| 14 | In 2D a phase vortex is an exact charge of a dual U(1) field: E = K ẑ×∇θ, q = 2πK n, logarithmic attraction | DERIVED (standard duality; vortex_math §4.1). REPRODUCED (fitted slope 6.07 against 2πK = 6.28) |
| 15 | In 3D a U(1) phase has no point defects (π₂(S¹) = 0). Rings interact as dipoles (fitted exponent −2.86 against −3), and a ring's energy grows as perimeter × log size | DERIVED and REPRODUCED (vortex_math `s5`) |
| 16 | CLR survival line: a bond has a positive equilibrium iff its mean alignment c > 4/r, for K̇ = η[c R₀(K) − 2K/r] | Existence and uniqueness PROVED in the library (`BesselTuran.lean:349`). The "only if" half (`clr_no_positive_equilibrium`, `:114`) and the iff (`clr_bond_survives_iff`, `:138`) are in `/Users/parzival/workspace/foundation-lean-check/Foundation/Rung0_Substrate/CLRBondCollapse.lean`, an **untracked** file (git status `??`, dated 2026-10-19). It has no `sorry` by grep; I did not build it |
| 17 | EXP-LT-195 E2, the only test with free phases, adapting couplings, no pin and no drive, lost its vortex. The journal and the registry say it survived | MEASURED (read here): `CL/out/coupled_vortex_skyrmion_E2_L12_s42.json` has verdict `VORTEX_DISSIPATED`, winding 1 until sweep 1,100, then flickering, then 0 from sweep 2,800 to 20,000, with dead bonds 384 → 0. The journal (`journal/theory/2026-03-03-lt195-coupled-vortex-skyrmion-negative-result.md:49-53`) and `research_registry/experiment_registry.yaml:3613` are **WRONG**. With fixed uniform K the same vortex survives (L = 12, 2 of 2 seeds): REPRODUCED (vortex_map) |
| 18 | Where frozen uniform couplings let a 2D vortex–antivortex pair annihilate, the live CLR never holds it. vortex_test: 0 of 69 simulations. vortex_map: every CLR arm with η ≥ 0.01 lost the pair; at η = 0.001 the rule is effectively frozen and holds, just as frozen cuts do | REPRODUCED (two independent implementations) |
| 19 | A frozen dead core holds the pair: 16 of 16 (vortex_test, "FD" arm); 3 of 3 (vortex_map, "fixed + holes") | REPRODUCED |
| 20 | With couplings frozen at the CLR fixed point, the pinning well at the core is 4.6 to 6 bulk couplings deep | REPRODUCED (vortex_math `s3`, Villain energy) |
| 21 | LT-174's 108 dead bonds and λ₂ ≈ 0, and most of LT-105's dead fraction, come from seams in the phase fields as written. A seamless field has 8 dead bonds, all at the cores, and stays connected | REPRODUCED (vortex_test, vortex_map, 2026-11-11 quick pass) |
| 22 | The D9 "M_sky" density is not a topological charge: orientation signs are missing, a true degree-one hedgehog scores about 0, and random frames score 5× the reported "Skyrmion" | REPRODUCED (vortex_math `s1`, `s1b`) |
| 23 | No code in the corpus computes a Hopf invariant, a linking number or a knotted vortex line | NOT FOUND (vortex_map, vortex_math) |
| 24 | A lattice with EP-taught complex couplings held a single vortex after teaching stopped: fidelity 0.928 at the end of teaching, 0.939 after 200 more episodes. A CLR-only lattice started *at* a perfect vortex lost it (0.993 → 0.027) | MEASURED (read here): `DL/ep_lattice_strong.log`, `DL/ep_lattice.log`, 2026-09-29. One seed, unregistered, not on main |
| 25 | A 2π twist flux is invisible to the energy; a pure-gauge twist equals the untwisted energy of a rotated state; a twist is removable iff it is flat | PROVED: `FD/Foundation/Rung0_Substrate/SpineGauge.lean:828` (`realLift_criterion_strict`), `:198` (`twistedEnergy_pureGauge`), `:794` (`removable_iff_flat`), file added 2026-10-15 |
| 26 | On a one-way ring with Hebbian self-written couplings, a winding-q flowing state is a strict second-order maximum of the capital iff cos 2ψ > 0. This holds when 8\|q\| < n | PROVED (toy): `FD/Foundation/Rung0_Substrate/SelfWritingRing.lean:345`. There is no trajectory-level theorem, and the rule is Hebbian, not the R₀ CLR |
| 27 | `vD_sq_ge_third`: with the four diamond hoppings normalised to mean 1, v_D² ≥ 1/3 | PROVED (`FD/Foundation/Rung2_Matter_3D/DiracVelocity.lean:74`). It rules out only static, mean-preserving anisotropy |

---

## 2. Where the researchers disagree, and how I decided

| # | Question | Positions | What I checked | Verdict |
|---|---|---|---|---|
| D1 | Had anyone caught the ×1,000 Morel misreading before? | alpha_chain: "no audit in the corpus caught this". alpha_audits: B_PHYS caught it | I read `B_PHYS:157-162`. It quotes `PAPER:1157` and gives 81 ppt and about 18σ | **alpha_audits is right.** alpha_chain searched only the parent corpus. The catch is in the Foundation's 2026-09-22 review. PAPER is still unrepaired |
| D2 | Did the corpus see the factor 2 in "base = π/z" and keep 137 anyway? | alpha_audits: yes, citing `kbulk_derivation.py:472` ("WAIT: that gives 2π/z") and journal 2026-03-07:95-109 | `kbulk_derivation.py:466-482`: the "WAIT" concerns a different slip, dividing by η instead of 2η. The author then fixed that to π/z; the numerator error was never caught. Journal `2026-03-07-exponent-derivation-dw-intensity.md:88-109`: it tabulates the correct number, labelled "Villain 1/(2K) = π/4", next to the "lattice" π/8, and picks the exponent by which Debye–Waller factor lands at 137 (139.3, 137.03, 130.5) | **Partly right.** The supported statement is that the correct variance was on the page under another name and the choice was made by fit. "Noticed the factor 2 and kept the convention" is too strong. The error itself is undisputed (four reproductions, including mine) |
| D3 | How much does the lattice dress the vertex: 1.13× or 1.90×? | alpha_steelman: 1.13 ± 0.01. alpha_chain, alpha_audits: the corpus MC's V_MC = 0.01606 = 1.90 R₀⁴ | The paper defines V = ⟨∏ e^{iθ_μ}⟩ with θ₀ = 0 (`PAPER:1284-1286`). The corpus MC measured ⟨∏ cos(θ₀ − θ_μ)⟩ (`plaquette_correction_alpha.py:19, 308-313`). The two coincide on a tree and differ on a lattice | **1.13 is the right comparison**, because the steelman measured the paper's own observable. 1.90 belongs to a different observable. Both say the lattice raises the vertex, opposite to the formula's 0.8635 |
| D4 | How likely is the 29 ppm hit by chance? | Reported values range from 0.5% to 96% (§3.3) | I compared the families against the dated history in alpha_lookelsewhere §3 and alpha_chain §5 | These are the same question asked of different families. §3.3 gives the adjudication: about 1 in 7 for the family that mirrors the documented steps |
| D5 | Which ppb figure: "+6.0 ppb, 39σ" or "−1.34 ppb, −8.7σ"? | vortex_literature vs the alpha reports | vortex_literature used the c = 3 rung as printed, 137.036000 (`da1:576-583`); computed exactly it is 137.0359999208, which is +5.43 ppb. The published final value is 137.0359989935 | Both are true of their own rung. The paper claims the final rung: −1.34 ppb against CODATA 2022 (−8.7σ) |
| D6 | Is the survival line 4/r or 2/r? | vortex_map, vortex_test, vortex_math: 4/r. vortex_literature: 2/r | `FD/.../CLR.lean:37` uses K̇ = η[c R₀ − 2K/r]. `CL/papers/current/lattice_theory/emergent_clr.md:18` uses K̇ = η(R₀ cos − K/r). Same physics, with r halved. Here, at a given bulk K* the line is identical (K* = 2/π: cos > 0.9525, \|Δθ\| < 17.7°; K* = 2.1725: cos > 0.667, \|Δθ\| < 48.2°) | **Both are right in their own convention.** The corpus uses at least three CLR forms (the two above, plus the bistable R₀² form at `emergent_clr.md:44`). Its r values (4.18, 5.893, 6.92) belong to different forms and cannot be carried between documents. The CLRBondCollapse header quotes r* = 6.92, which is the R₀²-form value, beside the 4/r line: a small convention mix to fix |
| D7 | Does CLRBondCollapse exist? | vortex_test, alpha_audits and the atlas: NOT FOUND. Quick pass: untracked file | I listed the file. It is present in `foundation-lean-check` and untracked, with `clr_no_positive_equilibrium` (`:114`) and `clr_bond_survives_iff` (`:138`), and no `sorry` | **Both are right in scope.** It is in no repository or history, but it is on disk. Your memory index entry for 2026-10-19 refers to this untracked file. Land it (plan item 3) |
| D8 | Does the CLR hold a vortex by vacancy pinning? | vortex_literature: plausible; the cut becomes permanent under the bistable rule, giving π₁ protection of a hole. vortex_map, vortex_test: no hold under live dynamics | The two dynamic reports, built independently, agree. A permanent-pruning arm (cut bonds stay dead) still annihilated at 800 steps against 2,400 for fixed K (vortex_map, T = 0, seed 1) | **The literature argument is right for frozen or permanent holes**, which the FD and "fixed + holes" arms confirm. **It is wrong for the live R₀ rule**, which is the rule the corpus runs: the rule keeps cutting along the vortex's path, so the hole moves and pairs slide together on a dead string. The bistable R₀² rule is untested, and permanence alone does not appear to be enough. Open in 3D |
| D9 | Does "the Fiedler channel save the vortex" (`PAPER:208`)? | The alpha paper: yes. vortex_map, vortex_test: it revives core bonds | In seamless 2D fields the graph never disconnects (λ₂ ≥ 0.034). The term holds core bonds at 0.2–0.3 and delays annihilation by at most 1.55× relative to the CLR without it, and never beyond frozen K | **WRONG as a statement about the vortex.** It saves connectivity on frozen phases. On free phases it heals the very holes that pin |
| D10 | Are the LT-105, LT-174 and LT-177 outputs missing? | Quick pass: missing. vortex_map: present in the archive | I listed `CL/out/lt105_vortex_clr_equilibrium.json` (2026-02-23), `lt174_shannon_clr_dynamics.json` (02-25) and `lt177_breathing_vortex.json` (02-26) | **Present.** `CL/out` is a symlink to the archive volume. The quick pass was wrong on this point only |
| D11 | Is D9's skyrmion persistence measured? | Quick pass: MEASURED. vortex_map, vortex_math: the quantity that persists is not a charge | vortex_math `s1b`: with orientation signs restored, the saved D9 state scores 0.07, against about 1 for a hedgehog | The persistence of a positive number is MEASURED. That it is a skyrmion is **not established** |
| D12 | Where is diamond's bare critical coupling: 0.7075 or 0.770? | alpha_chain (Bethe tree) vs alpha_steelman (Binder crossing) | — | **Not a conflict.** The tree is an approximation; the lattice value is higher. Both lie above 2/π = 0.6366, so at 2/π the lattice is disordered |
| D13 | Was alpha "very close"? | lookelsewhere: no evidential weight. steelman: "right about the arithmetic, wrong about the derivation". literature: as close as Rosen 1976 (26 ppm) | — | The three agree on the facts. **The steelman's wording is the accurate one.** In the faithful family the hit keeps 2–3 bits, not zero, but that is too little to carry belief, and the route to a derivation is broken at three named places |

---

## 3. How close the alpha chain is

### 3.1 Residuals (REPRODUCED here; `synth_checks.out`)

Reference values are quoted from memory, as in the sibling reports. The Rb value and its 81 ppt match the paper's own
bibliography.

| Rung | 1/α | vs CODATA-2022 (σ = 0.15 ppb) | vs Rb 2020 (σ = 0.08 ppb) | vs Cs 2018 (σ = 0.20 ppb) |
|---|---|---|---|---|
| Skeleton 1/R₀⁴ (derived) | 118.3229825 | −13.7% | — | — |
| × (π/4)^(1/√e) | 136.9936104 | −309 ppm | — | — |
| + α/2π in the exponent (the "29 ppm formula") | 137.0320512 | −28.81 ppm | −28.81 ppm | −28.81 ppm |
| + one-loop VP from Q_lat/e | 137.0358083 | −1.39 ppm | — | — |
| c = 3 | 137.0359999208 | +5.43 ppb | +5.22 ppb | +6.38 ppb |
| c = c₁ | 137.0359982668 | −6.64 ppb | −6.85 ppb | −5.69 ppb |
| **published, c = 2.985826** | **137.0359989935** | **−1.34 ppb (−8.7σ)** | **−1.55 ppb (−19.3σ)** | **−0.38 ppb (−1.9σ)** |
| published + two-loop VP | ≈ 137.0360338 | ≈ +253 ppb | — | — |

Against CODATA-2018 the published value is −0.66 ppb (−4.3σ), and against α from the electron g−2 (Fan 2023) it is
−1.26 ppb (−11.5σ).

The paper's table (`PAPER:632-640`) mixes two anchors (the truncated 137.035999 and Rb) and two sign conventions. In one
consistent convention the ladder reads +5.2 → −6.9 → −1.55 ppb against Rb, so it is not monotone. **WRONG** as printed
(alpha_chain, alpha_audits, alpha_steelman, alpha_lookelsewhere; table read here).

### 3.2 Inputs that are not derived

There are 13 independent non-derived inputs in the final number. The first six are enough for the 29 ppm value. Rows
marked † were fixed with the target in view, according to the corpus's own dated journals (alpha_chain §2 and §6, verified
in part here).

| # | Input | How it was fixed | Moves 1/α by |
|---|---|---|---|
| 1 | z = 4 (diamond) | selected; Lean `CoherenceSelection` needs the premise z < 6 | z = 5 gives 517 |
| 2 | K = 2/π used as a *bare* bond coupling on a 3D lattice | imported (the 2D renormalised value); [H-STIFF] is a named, open hypothesis (`PAPER:773`) | 0.1% in K → 3,600 ppm |
| 3† | α ≡ the tree vertex R₀(K)^z | chosen as the closest of 6 candidates (`effective_coupling_constant_theorem.md:21-32`, read here) | the alternatives are 12–34× off |
| 4 | base π/4 | first a single-seed measurement (K_cross ≈ 0.806 at L = 8) matched to 8/π²; later "proved" with a factor-2 error | 0.1% → 607 ppm; consistent base π/2 → 89.9 |
| 5† | exponent e^(−1/2), at one e-fold (l = 1), evaluated at the endpoint | picked from {1/2, 1/√e, 2/π, 1/φ}, later from 15 and then 30 or more candidates; l = 1 shown not derivable (`CLR_SHARP_SCALE_FRONTIER.md:45-78`) | 1 ppm in n → 146 ppb |
| 6† | + α/2π inside the exponent | fitted (needed shift 0.00128, a 10% match to α/2π) | +281 ppm |
| 7† | α_BKT as a coupling at an intermediate scale, run down with QED | introduced after the other corrections "went the wrong way" | — |
| 8 | Q_lat = (2/√3) m_e | the lattice spacing is calibrated to the electron | 0.1% → 56 ppb; Q_lat = m_e gives −7 ppm |
| 9† | Q_match = Q_lat e^{−l}, l = 1 − cV | form chosen after the residual was known | — |
| 10† | c₁ = (1 − (1 − V)³)/V | chosen model, after c_exact had been computed | — |
| 11 | dumbbell rules (exponent z − 1, etc.) | chosen | up to 10 ppb |
| 12† | weight R₀²/(z(z − 1)) | back-solved from 137.035999, then named | 5.3 ppb |
| 13 | one-loop, electron-only VP | chosen truncation | two-loop adds +254 ppb |

### 3.3 The coincidence estimate

| Family of formulas | Size | P(at least one hit within 28.8 ppm of a random target) | Source |
|---|---|---|---|
| The recorded path only | 8 | 0.005 | alpha_steelman M1 |
| Base π/4, the tabulated exponents, QED term on or off | 60 | 0.020 | alpha_steelman M2 |
| Every option the corpus itself named | 1,512 | 0.010 (log-uniform targets) to 0.028 (uniform) | alpha_lookelsewhere A-C |
| Skeleton granted; dressing from a narrow grammar | 4,800 | 0.09 | alpha_lookelsewhere A-NK |
| **Base = any simple constant in the measured window; tabulated exponents; 7 QED placements** | **630** | **0.14** | **alpha_steelman M3** |
| The 2026-09-22 hostile review's family | 107,520 | 0.65 | B_PHYS:152-156 (MEASURED by that reviewer; not rerun) |
| Same template and complexity as the formula | 1.12 M | 0.82 | alpha_lookelsewhere A-N |
| A modest grammar of simple constants | 31,416 | 0.96 | alpha_steelman M4 |

**Adjudication.** The right family is the one that reproduces the steps actually taken. Those steps were:
- recognise the measured base (0.79 ± 0.01) as a simple constant;
- pick the exponent from the catalogues that were written down;
- pick where the QED term goes.

That is M3, about **1 in 7**, and M3 grants the skeleton for free. Counting the skeleton's own selection (6 candidate
definitions, the nearest kept) would make chance more likely, not less.

The smaller numbers (0.5–3%) hold only if the written menus were the whole search. The dated record says otherwise
(alpha_lookelsewhere §3; MEASURED from dated files):
- at least 70 expressions were evaluated against the target in 18 days;
- two different "zero free parameter" formulas were announced six days apart (+137 ppm on 02-23, −28.8 ppm on 03-01);
- 1/√e was chosen from four options and rationalised twice afterwards;
- α/2π was matched to a residual at the 10% level.

The large numbers (65–96%) use grammars wider than anything the corpus actually tried.

So the 29 ppm agreement is worth **at most 2–3 bits** of evidence. The ppb layer is worth none: one coefficient tuned to
0.1%, landing 0.048 ppb from a rounding of the measurement and 0.4–1.6 ppb from every real measurement.

A second yardstick (alpha_steelman §5.2) is the method's own error budget. The derivation leaves out:
- loops beyond the star graph: −11 to −13%, with the wrong sign;
- the Gaussian approximations at a strongly non-Gaussian point: O(1) errors in n, worth about 1.5% in 1/α;
- the scheme of the matching: about 1,300 ppm;
- two-loop VP: 0.25 ppm.

Read honestly, a derivation of this kind could reach 0.1% to 10%. An agreement 30 to 3,000 times tighter than its own
error budget is the signature of selection, unless an exact identity is hiding underneath. No such identity has been found,
and the one model check available (row 13 of §1) points the other way.

### 3.4 The strongest restatement I can defend

> R₀(2/π)⁴ = 1/118.32298, with the interval checked in Lean. Here R₀ = I₁/I₀, and 2/π is the universal 2D renormalised
> stiffness at the BKT point, imported.
>
> The unique fixed point of x = R₀(2/π)⁴ · (π/4)^(e^(−1/2) + x/2π) is 1/137.0320512, which is 28.8 ppm below 1/α. Three
> things in it were chosen by comparison with α, and none has a derivation in one consistent convention:
> - the factor π/4 (its published derivation has a factor-2 error, and consistent conventions give π/2);
> - the exponent e^(−1/2);
> - the term x/2π.
>
> On the 3D diamond lattice, the vertex the formula starts from measures 13% above its tree value. That is the opposite
> direction to the formula's dressing, and 2/π is not a critical coupling of that lattice.
>
> One-loop vacuum polarisation from a chosen scale near m_e has the right sign and size to absorb the 28.8 ppm. Agreement
> below 1 ppm does not survive the omitted two-loop term (+0.25 ppm), nor O(1) changes in the definition of the cutoff
> (ppm-sized).
>
> This is a numerical observation, roughly a 1-in-7 coincidence for the family of formulas that matches how it was found.
> It is not a derivation.

### 3.5 What would change this verdict

All three of these were proposed independently by alpha_steelman, alpha_audits and alpha_lookelsewhere.

1. **An operator-level α inside the model, evaluated once without the formula.** Examples are the vertex at the CLR's own
   operating point, or the strength of the vortex–vortex interaction in units of ħc. 1/α_lat within 1% of 137 would be
   strong evidence. Within 0.1% it would be a discovery.
2. **A second dimensionless number from the same ingredients, registered before comparison.** One hit at 30 ppm from a
   family of 10 or fewer has P ≈ 10⁻³.
3. **A next-layer correction with its sign and size fixed in advance.** For example, one that takes a side in the 5σ
   disagreement between Rb and Cs.

---

## 4. The coupling rule and the vortex

### 4.1 Every run where phases move freely and couplings adapt per bond

Runs with frozen phases (about 30 scripts, including LT-105, LT-174, LT-177 to LT-180 and the g−2 family) cannot test
holding at all. Neither can runs with uniform phase coupling, which includes the D9 lineage and every Rust "matter" binary
(`proton_mass.rs:8-11`: "No CLR operates on the phase coupling K"). Both lists come from vortex_map §2a and §2b, MEASURED
from code. What remains:

| Run (date) | Setup | Result | Better than a frozen control? | Label |
|---|---|---|---|---|
| E2, EXP-LT-195 (2026-03-03) | 3D diamond, L = 12, a single vortex line, adiabatic CLR, nothing pinned, no drive | lost by sweep 2,800; lattice fully ordered | **No.** Fixed uniform K keeps it (2 of 2) | MEASURED (read here) + REPRODUCED (vortex_map) |
| LT-214 cert arms (2026-07-06) | 2D, L = 16, random phases, noise, η = 0.005 | K_init = 0.01: 2 vortices remain with 24% of bonds dead, not converged. K_init ≥ 0.05: 0 vortices | no control; consistent with scars pinning | MEASURED (vortex_map) |
| LT-214 convergence (2026-04-04) | 2D, random start | vortices 80 → 0–6; K → 2.15, not 2/π | no | MEASURED |
| Diamond CLR convergence (2026-04-04) | 3D, random phases | 71–94% of bonds dead; no vortex ever measured, although the docstring says "vortex lines persist" | not measured | MEASURED |
| da1 "spontaneous vortex", cited by the paper (2026-03-09/13) | 3D; **seeded with atan2 and driven** by ω = atan2/2π (`da1_spontaneous_vortex.py:186-193`, read here) | L = 6: vortex lost. L = 10: 71% of bonds dead | no | MEASURED. `PAPER:470-475` ("not hand-seeded… random phases") is **WRONG** |
| LT-198 S4 anneal, LT-199 D3 (2026-03-04/06) | 3D, random start | frozen tangles with 75% of bonds dead; seeded and unseeded runs indistinguishable | no single defect to follow | MEASURED |
| Foundation driven lattice (`DL/driven_lattice.log`, 2026-09-29) | 2D, L = 24; a phase current, then the drive switched off | CLR arm keeps 5.3 vortices with 4.3% of bonds pruned; fixed arm keeps 0. Two-temperature CLR keeps 44 with 25.5% pruned | **Yes, against uniform K**. There is no "same cuts, frozen" control, and the vortex count rises with the pruned fraction | MEASURED (read here; one seed). Its own README calls the CLR "drive-avoidant" |
| Foundation EP lattice, `clr_only` arm (2026-09-29) | 2D, L = 16, starting **at** a perfect vortex, T = 0.05 | vortex dies (fidelity 0.993 → 0.027) | no | MEASURED (read here) |
| vortex_map 2D pair (2026-11-12) | L = 32, seamless pair, T = 0.1, 3 seeds | η = 1: 700–800 steps (fixed K: 1,050–1,300). η = 0.1: about 3,500. η = 0.01: about 26,000. η = 0.001: held, being effectively frozen. **Fixed K with the same cuts: held 3/3** | only by acting like frozen holes; lifetime ∝ 1/η | REPRODUCED |
| vortex_test 2D pair (2026-11-12) | L = 48, d₀ = 16, 207 simulations, arms frozen / Hebbian / Shannon CLR / full CLR, plus pre-dug variants | 0 of 69 held where frozen K annihilates. η = 1 speeds annihilation (0.3–0.8×); η = 0.02 slows it 1.6–6.2× at T = 0.05 and does nothing at T = 0.2. Frozen dug core: 16/16 held. Live dug core: released. Hebbian ≈ CLR in every cell. At r = 4.5 and T = 0.2 every bond dies and about 780 thermal vortices appear | no | REPRODUCED |

**Answer.** No run shows the live coupling rule holding a defect beyond what frozen cuts of the same shape hold. Every
hold on record is one of two things:
- **Static pinning by cut bonds that stay cut:** the driven lattice, the LT-214 scar case, and the frozen arms.
- **A learned twist:** the EP lattice, which is not the CLR.

### 4.2 The mechanism, in one paragraph

1. **The cut.** With K̇ = η[c R₀(K) − 2K/r], a bond has a positive equilibrium only if c > 4/r. The "if" half is PROVED in
   the library; the "only if" half is PROVED in an untracked file (§1, row 16). Bonds round a plaquette-centred vortex core
   carry about 90°, so they die at every r.
2. **The pin.** K = 0 is an exact fixed point, because R₀(0) = 0. A dead bond acts like a vacancy, and vacancies pin
   vortices; that is published physics (Wysin 2005; Kapikranian–Holovatch 2010). While K is frozen the pin is about
   5 K_bulk deep.
3. **The live rule keeps cutting.** As the vortex moves, the bonds ahead of it twist past the line and die. Each core
   becomes a "π-slit", two opposite dead bonds carrying about ±π (vortex_test: 76–95% of records). A vortex and an
   antivortex get joined by a dead string and slide together along it for free (vortex_math `s3` and vortex_test §5.4
   agree, independently).
4. **The slit state.** The rule also has fixed points where the whole winding sits on a strip of dead bonds and the live
   network is flat. These states score lower on the CLR's own potential than a pinned vortex on a 26 × 26 patch
   (vortex_math `s3c`). The rule has then *written the winding into the couplings* as a pattern of cuts, and erased it
   from the phase.
5. **The Fiedler term** revives exactly those dead bonds, so it heals the pin.
6. **Hebbian learning** with the same bulk fixed point does the same thing in every cell tested.

All of this is REPRODUCED or DERIVED, with sources as cited. The CLR digs a trench, not a moat.

### 4.3 What "held as a topological knot" could mean in this model

| Reading | Precise object | Invariant | Fields that can carry it | Made or measured anywhere? | What the CLR does to it |
|---|---|---|---|---|---|
| (a) an ordinary vortex | a winding of θ round a plaquette | π₁(S¹) = ℤ; an exact lattice integer | θ | yes, many runs | nothing topological; a pair still annihilates (net winding 0) |
| (b) **a winding round a hole in the live coupling graph** (a "fluxoid") | a cycle of live bonds (K > 0) encircling a dead cluster, carrying winding n ≠ 0 | H₁ of the live graph; n changes only by a phase slip across a live bond, or if the hole heals | θ together with K's support | **never measured over time.** Every dynamic census counts plaquettes, which ignores whether a bond is alive; vortex_math checked live-graph topology on static fixed points only | **creates the hole**. Frozen, the winding is held; live, the hole drifts and can open into a string. *This is the precise form of your intuition for the CLR as it is defined* |
| (c) a winding written into the couplings | a slit (a strip of K = 0 carrying the 2π) or a twist (a quantised circulation of bond phase lags A) | the integer lift of the stored pattern | K (as cuts) or A (as twist) | the slit: REPRODUCED as a static fixed point (vortex_math). The twist: MEASURED once (EP lattice) | the slit is a CLR fixed point; the twist is not in the CLR at all |
| (d) knotted or linked vortex loops in 3D | closed vortex lines of θ forming a trefoil or a Hopf link | linking and self-linking numbers; conserved only while lines do not reconnect | θ (as geometry) | **NOT FOUND** | untested. A dead *tube* carved along the loop, or a stored twist, could block reconnection |
| (e) a Skyrmion | a degree-1 map from the frame field R to SO(3) | π₃(SO(3)) = ℤ | the frame field R; a quartic Skyrme term or a gauge field is needed to escape Derrick's theorem | claimed (LT-192 to LT-197, D9); **never measured as a charge** | the corpus "Skyrme term" has the destabilising sign (vortex_math §5.2) |
| (f) a Hopfion, a true knot soliton | the Hopf invariant of a map to S² | π₃(S²) = ℤ | the director n = R e₃, available but never used as a field | **NOT FOUND** | — |

Two things matter most in this table:
- The only reading in which the CLR as written is doing the holding is (b).
- The only reading where "knot" is meant literally is (d), (e) or (f). None of these has ever been computed, and (d) is the
  one the CLR could plausibly affect.

All homotopy facts in the table are standard (DERIVED).

### 4.4 Which fields can carry what

| Field | Target space | Defects it can carry | Can it carry a Coulomb point charge in 3D? |
|---|---|---|---|
| phase θ | S¹ | 2D: points. 3D: lines and rings; loops can be knotted as geometry | no (π₂ = 0) |
| frame R | SO(3) | ℤ₂ vortex lines; π₃ textures | no |
| director n = R e₃ (unused) | S² | 2D baby skyrmions; 3D Hopfions | no (needs a gauge field) |
| couplings K ≥ 0 | half-line, non-compact | **no target-space defects**; it changes the *domain* by cutting bonds | — |
| bond twist A (U(1) per bond; `SpineGauge.lean`) | a U(1) connection | quantised flux; with θ it forms the lattice Abelian-Higgs model, whose flux tubes are finite-energy vortices in 2D and strings in 3D | only with monopoles, which need more structure |
| gauge links V (SU(2); D9) | added by hand | monopoles only with an adjoint Higgs field, which nobody built | not as built |

### 4.5 The two ways couplings can hold a winding

**By cutting (what the CLR does).** Real couplings cannot circulate. All they can do is remove bonds. Once a hole exists,
the winding round it is protected the way flux is in a superconducting ring. The protection lasts as long as the hole lasts
and no phase slip crosses the live annulus (DERIVED; vortex_math §5.4).

The proved Lean statement closest to this is `SelfWritingRing`. On a ring, which is a graph that has a hole by
construction, couplings written by the ring's own phases keep a winding-q flowing state as a strict second-order maximum
of the capital when 8|q| < n: nine units hold one winding and five shed it. This is PROVED, `SelfWritingRing.lean:345-367`.
It is also, almost word for word, your picture of the self as a chiral circulating loop. Its limits:
- the rule is Hebbian, not the R₀ CLR;
- the hole is given, not dug;
- there is no theorem about trajectories.

For the R₀ CLR, the twisted state on an n-ring exists only if cos(2πq/n) > 4/r. That needs n ≥ 8 per unit winding at
r = 6 and n ≥ 21 at r = 4.2 (DERIVED here from the survival line; stability is not yet proved).

**By twisting (what the CLR cannot do).** With complex couplings K e^{iA}, a vortex can be stored smoothly, as A copying
the phase differences round the core. The EP lattice did this and held the vortex after teaching stopped (one seed; §1,
row 24). Its README reports a gauge-invariant check: the learned offsets carry a circulation of 1.015 × 2π in a single
plaquette, one cell from the target centre. That check is from the README, not re-run here.

Lean says what kind of hold this is. A 2π twist is invisible to the energy (`realLift_criterion_strict`), and a flat twist
equals the untwisted energy of a rotated state (`twistedEnergy_pureGauge`, `removable_iff_flat`). All PROVED on the complete
graph; the lattice version follows the same way (DERIVED). So the taught vortex is the ordered ground state seen through a
site-by-site rotation:
- It is held with exactly the stability of the ordered state, which is strong. If θ's vortex is moved away from the stored
  flux, it binds back to the flux with a logarithmic potential, as in a frustrated Josephson array (DERIVED, standard).
- It is a memory. The twist can store any pattern this way. The integer lives in the stored pattern, which the dynamics
  cannot sense ("the real lift's winding is not a spine quantity", `SpineGauge.lean` header).
- When the twist is allowed to forget, the vortex dissolves (the `ep_forget` arm, fidelity 0.97 → 0.022).

The Foundation reached this hypothesis itself on 2026-09-29: "Candidate for the vortex, knot and skyrmion question: learned
gauge flux fed by a world-coupled channel" (DL README §3).

**In 3D both routes generalise to knots, and neither has been tried.**
- A carved dead tube along a knotted vortex loop would make the live graph the complement of a knot, which could block
  reconnection.
- A stored twist would hold any linked or knotted configuration as a ground state.

### 4.6 The electron, property by property (vortex_math §6; DERIVED and REPRODUCED)

| Property | Reproduced by the vortex? |
|---|---|
| quantised charge; antiparticle = antivortex; Coulomb law of the matching dimension | **yes in 2D**, through the exact duality, with the photon E = K ẑ×∇θ (not A = −∇θ, which is pure gauge; the corpus's "transverse photon" built from A is identically zero) |
| point charge and 1/r law in 3D | no: rings are dipoles |
| finite rest mass, relativistic dispersion | no: the energy is log-divergent in 2D and grows with size in 3D |
| spin ½, Fermi statistics | no. Spin ½ comes from choosing an SU(2) frame rotor. The "selection" and spin–statistics arguments are WRONG |
| g = 2, g − 2 | g = 2 belongs to the separate graphene-like band fermion. The vortex "g" of LT-179 equals 2 by definition. The 9 digits are QED with α supplied |
| α ≈ 1/137 as the vortex coupling | no. The vortex Coulomb-gas coupling at BKT is q²/T = 4. R₀⁴ is a current-loop or star weight, not a vortex weight |

---

## 5. Research plan, in order of value for effort

Every numerical item is a small physics simulation, not an organism run. Each needs a frozen plan with fresh seeds before
any claim. Costs assume single-thread, niced jobs, at most 8 concurrent.

| # | Item | Kind | A positive result means | A negative result means | Cost | Builds on |
|---|---|---|---|---|---|---|
| 1 | **Repair the record** (§6 list) | edit | — | — | hours | PAPER, the explorable site, `CURRENT_STATE.md`, the LT-195 journal and registry, the LT-105 and LT-174 docs |
| 2 | **Fluxoid census**: for each saved state, compute the winding of θ on every independent cycle of the *live* graph (K > threshold) round each dead cluster, which is H₁ of the live graph. Report it next to the plaquette counts | readout code, no new dynamics | some saved state carries a winding round a CLR-cut hole that plaquette counting missed. That is the first measurement of reading (b) | the existing data contain no held winding in any sense | hours | `vortex_test/snap_*.npz`, `vortex_map/*.json`, the E2 history, `DL/driven_lattice.py` (rerun it to save the field) |
| 3 | **Integer topological charge for frames**: a simplicial degree for SO(3)/SU(2) on a tetrahedral subdivision of diamond, and Berg–Lüscher for S². Calibrate on a hedgehog (±1) and Haar-random frames (mean 0); then evaluate the saved D9 state and regenerated LT-192 to LT-197 states | readout code | some corpus texture is a real Skyrmion. That would be the first "knot-like" object | closes every skyrmion and knot claim in the corpus | an afternoon | `d9_vortex_mc_gauge.py:452-467`; vortex_math `s1`, `s1b`; `CL/out/d9_state_L8_s42.npz` |
| 4 | **Lean: land `CLRBondCollapse`, then prove the CLR ring theorem.** On an n-ring the twisted q-state with K = K*(cos 2πq/n) exists iff cos(2πq/n) > 4/r; then state and prove its second-order stability under the R₀ CLR, as the analogue of `self_written_stable_of_small_winding` | Lean | a theorem that the CLR holds a winding round a hole of n units, with the exact minimum n(q, r). This is the honest formal version of "the CLR holds the vortex" | if the R₀ CLR's second-order form is indefinite where the Hebbian one is definite, the Bessel threshold destabilises self-held windings. That would also be worth knowing | 1–3 days | `foundation-lean-check/.../CLRBondCollapse.lean`, `SelfWritingRing.lean`, `ChiralRing.lean`, `BesselTuran.lean` |
| 5 | **Preregistered 3D hold test** (vortex_test §8, System B; vortex_map §8). A seam-free vortex ring and antiparallel lines on a periodic cubic L = 32 lattice. ODE CLR, not adiabatic. Arms: frozen (F), frozen with the CLR's cuts (FD), Hebbian (H), Shannon CLR (S), full CLR (C), plus a **bistable R₀² arm**. η swept from 0.003 to 1. Readouts: plaquette windings, loop length, and the fluxoid census of item 2. Lines L1–L6 as drafted | prereg experiment | (L1 ∧ L3) a hold the frozen cuts cannot explain: the first evidence for the CLR beyond pinning. With L2, specific to the CLR | (L4 in every cell) "the CLR does not hold a vortex" is closed in 3D as well as 2D | about a day of compute | `vortex_test/vsim.py`, `common.seamless_pair`; `vortex_map/vm_e2_diamond.py` |
| 6 | **Alpha, the cheap check**: measure the paper's own vertex ⟨e^{iΣ(θ_μ − θ₀)}⟩ on the *CLR-living* diamond lattice at its operating point (K_bulk ≈ 1.6, with noise), not on equilibrium XY. Preregister the expectation that the dressing is ≥ 1, as in equilibrium | prereg measurement | a dressing below 1, near 0.86, would give the (π/4)^n factor its first physical reading | the formula's dressing has no counterpart in the model, which confirms §3.4 | hours | alpha_steelman `s7_vertex_mc.py`; `plaquette_correction_alpha.py`; EXP-LT-218 FSS code (branch `intake/fable-kbulk-fss-20260903`) |
| 7 | **The twist channel** (the strongest positive route for "couplings hold a knot"). Lean first: (i) the lattice-support version of `removable_iff_flat`, that a twist with zero U(1) holonomy on every cycle of the support makes the rotated pattern a global minimiser; (ii) a capital-ascent "CLR for A" with a forgetting cost, with its ascent identity, as `SpineGauge` lists as NOT COVERED. Then a preregistered run: replicate the EP lattice with 8 fresh seeds in 2D, then teach a **Hopf link of two vortex loops** in 3D and release. Readouts: gauge-invariant vorticity, the integer flux of the lifted twist, and the linking number of the vortex loops, against a forgetting rate γ | Lean + prereg | the coupling field keeps a linked or knotted winding as its own resting state with no drive. That is a precise, demonstrated "knot held in the couplings" | the hold is only parameters that were never allowed to decay; with any forgetting, the knot unties | days | `DL/ep_lattice.py`; `SpineGauge.lean`; `GaugeCycleExactness.lean` |
| 8 | **Alpha, the decisive check**: write down one operator-level α_lat for the model before computing anything (candidates: the vertex at the CLR operating point; the Q → 0 residue of the vortex-current correlator), then evaluate it once | prereg derivation + MC | 1/α_lat within 1% of 137 with no formula input: strong evidence. Within 0.1%: a discovery | the formula stays a numerical observation; stop investing in its digits | about a week | items 6 and 9; `VORTEX_VP_SCOPING.md` |
| 9 | **Test [H-STIFF] in one regime**: noisy CLR on diamond at stationarity. Measure the helicity modulus Υ and the per-bond ⟨cos Δθ⟩ on vertex bonds; test ⟨cos⟩ = R₀(Υ) and Υ = 2/π | prereg measurement | R₀(2/π) becomes an observable of the model | 2/π stays a tree-level import (objections O2 and O3 in alpha_audits) | a day | EXP-LT-218 code; alpha_audits `a3_xy_bond_mc.py` |
| 10 | **A second number**: register, with hash and date, one more dimensionless constant built from the same ingredients with no new choices, then compare | prereg | together with the 29 ppm, chance becomes untenable | expected; it costs little | hours | alpha_lookelsewhere §9 |
| 11 | **Write down the 2D duality properly**: E = K ẑ×∇θ, discrete Gauss law on the dual lattice, q = 2πK n. In Lean: the plaquette winding equals the discrete divergence of the rotated gradient (a finite identity) | calc + small Lean | the one exact "vortex = charge" statement becomes part of the program | — | half a day; Lean a day or two | vortex_math §4.1; `VortexMarginality.lean` |
| 12 | **Base derivation, closed out**: state the Gaussian difference variance 2(G_ii − G_ij)/K and G_ii − G_ij = (1/z)(1 − 1/N) on vertex-transitive graphs (Lean-feasible). Then re-derive K_bulk = zK_BKT² and the z ≥ ⌈π⌉ floor, which become 8/π² and z ≥ 7 with the corrected base | calc + Lean | — (no outcome rescues 137) | the PROVEN label comes off for good, along with the two Foundation results built on it (`Z4_SELECTION_DERIVATION_2026-07-07.md:26-29`) | hours; Lean days | `PAPER:1229-1237`; alpha_audits §4.1 |

**Deferred, low value for effort now:**
- Spin ½ via a Hopf term or Finkelstein–Rubinstein quantisation in the frame sector (vortex_math §7, item 3).
- g − 2 from lattice fluctuations: every attempt has the wrong sign, and the vertex RG runs "anti-Schwinger".
- The electron mass from the j-tower, which predicts 835 and 1,142 keV leptons that do not exist.
- Any 3D point charge built from θ alone, which is impossible by π₂(S¹) = 0.

### What the plan buys, in one line each

- Items 2 and 3 tell you, within a day, whether any held winding or knot already sits in the data.
- Items 4 and 5 settle whether the CLR as defined can hold a winding: as a theorem on a ring, and as an experiment in 3D.
- Item 7 is the most likely route to something that deserves the word "knot": a stored, linked winding the lattice keeps on
  its own.
- Items 6, 8 and 9 are the only path by which the α formula could become physics. Item 6 is cheap and should come first;
  the odds are against it.

---

## 6. Claims to correct in the record

These are still at HEAD unless marked otherwise. Each was verified here or by the cited report.

| Where | Claim | Correction |
|---|---|---|
| `PAPER:639, 1157`; `da1_kbulk_bkt_theorem.md:3, 23, 274, 524, 730-732`; explorable `15-lce.html` | "within CODATA ±80 ppb" | Morel's uncertainty is 81 ppt. The final value is −19σ from Rb and −8.7σ from CODATA 2022 |
| `PAPER:632-640` | the convergence table | Use one anchor and one sign: +5.2 → −6.9 → −1.55 ppb against Rb. Not monotone |
| `PAPER:718-722, 1097, 1321`; `da1:152-166` | "base = π/z, PROVEN, K cancels" | The consistent ratio is 2π/z. Mark base π/4 as a chosen input |
| `PAPER:1076-1080` | "MC confirm[s] V = R₀⁴ to high precision" | The panel shows 0.016 against 0.00845. The lattice raises the vertex |
| `PAPER:978` | "alternatives 5–2500× off" | Nearby weights (/9, /8) land in the same band (alpha_chain row 15) |
| `PAPER:49`; `paper_v2_discovery.tex:484` | "11.4 digits of g" as a prediction | It restates α |
| `PAPER:1102` | "CLR selects BKT: PROVEN" | LT-214 was refuted 2026-05-30 and is labelled HYPOTHESIS in the registry |
| `PAPER:470-475` | "vortices are not hand-seeded… random phases" | The cited script seeds with atan2 and drives with ω = atan2/2π |
| `PAPER:208` | "the Fiedler channel saves the vortex" | It saves connectivity on frozen phases. On free phases it heals the pinning cuts |
| journal `2026-03-03-lt195…:49-53`; `experiment_registry.yaml:3613` | "E2: VORTEX_STABLE, survives 20k sweeps" | The stored file says VORTEX_DISSIPATED, with winding 0 from sweep 2,800 |
| `experiment_registry.yaml:3673-3679` | "G2: Skyrmion survives all 20,000 sweeps" | The file's own verdict is SKYRMION_DISSIPATED. "M_sky" there is a capital deficit, not a charge |
| `shannon_sensitive_clr_theorem.md:16, 47`; `vortex_clr_equilibrium_theorem.md:81-97` | core bonds are "the sole bridges"; a 31% "irreducible topological fraction" | These are seams in the field construction. A seamless field has 8 dead bonds at the cores |
| `spontaneous_skyrmion_genesis.md:11, 119, 170` | "topology is an attractor"; M_sky scaling "consistent with topological charge" | The verdict is NO_NUCLEATION, 3 of 7 gates. The measure is extensive and not a charge |
| `bkt_clr_interplay_theorem.md:713`; `da1:588-589` | 2/π is a bare critical coupling, also on diamond | It is the renormalised 2D value. Bare: 1.12 (square), about 0.77 (diamond). 3D has no BKT transition |
| `emergent_clr.md:119` | the bipartite CLR "automatically equilibrates at K = K_BKT" | K_BKT is its **unstable** fixed point: the drift slope is +0.117 there, and the stable branch is near K = 5.70 (REPRODUCED here) |
| `CURRENT_STATE.md:55, 71`; LT-187 and LT-199 notes; `UNIFIED_COHERENCE_PARADIGM.md:401`; explorable `11-bkt-wall.html`, `17-coda.html` | "zero free parameters", "[PROVED] 1.5 ppb" | Use the §3.4 restatement |
| `CLRBondCollapse.lean` header (untracked) | "At r* = 6.92 the line is 4/r* ≈ 0.578" | r* = 6.92 belongs to the R₀² form. Quote r in the 2K/r form, or quote the line through K* |
| `FD/docs/COHERENCE_FIRST_FOUNDATION.md:461-466` | the r* coincidence is "GENUINE PARTIAL SUPPORT" | EXP-LT-218 showed it is geometry plus a chosen r |

One pattern deserves a single audit. The same factor-2 seam between the code convention (weight e^{2K cos}, so
K_runtime = 2K_Lean) and the paper convention appears in at least four places:
- the base π/z;
- the D9 operating point written as I₁(2K)/I₀(2K) ≈ 0.303, which is actually 0.535 (quick pass §2.4);
- the 1/√e near-identity in the landscape paper (corrected 2026-11-10);
- the EngineRuntimeBridge note in `SpineGauge.lean`.

A one-day convention sweep would probably find more.

---

## 7. Files

- This report: `/Users/parzival/workspace/foundation-runs/research_2026-11-12/alpha_vortex_synthesis.md`.
- Scratch, all in `/Users/parzival/workspace/foundation-runs/research_2026-11-12/alpha_vortex_synthesis/`:
  - `synth_checks.py` and `synth_checks.out`;
  - R₀, the skeleton, the fixed point and the final master-equation value;
  - residuals and σ against five references;
  - the factor 2 (exact and sampled, square 256²);
  - the two-loop size;
  - the instability of the bipartite CLR at K_BKT;
  - the survival line in both conventions.
- Files I opened to adjudicate (read-only):
  - `B_PHYS:150-165`;
  - `PAPER:632-640, 714-724, 860-868, 1150-1160, 1277-1292`;
  - `CL/experiments/lattice_theory/scripts/kbulk_derivation.py:462-492`;
  - `CL/journal/theory/2026-03-07-exponent-derivation-dw-intensity.md:88-109`;
  - `CL/papers/current/lattice_theory/da1_kbulk_bkt_theorem.md:152-168`;
  - `CL/papers/current/lattice_theory/effective_coupling_constant_theorem.md:17-33`;
  - `two_vertex_lce.py:970-986`;
  - journal `2026-03-13-two-vertex-lce-gap-closure.md:72-79`;
  - `plaquette_correction_alpha.py` (lines 19, 296-313) and its JSON;
  - `CL/out/coupled_vortex_skyrmion_E2_L12_s42.json`, the LT-195 journal (`:45-56`) and `experiment_registry.yaml:3608-3616`;
  - `emergent_clr.md:16-20, 42-46, 117-120`;
  - `FD/.../CLR.lean:30-44`;
  - `da1_spontaneous_vortex.py:10-15, 160-195`;
  - `PAPER:466-476`;
  - `DL/README.md` and the `.log` files `driven_lattice`, `ep_lattice`, `ep_lattice_strong` and `driven_flux` (git show; the flux variant diverged numerically);
  - `foundation-lean-check/.../CLRBondCollapse.lean:1-55` and its git status;
  - `FD/.../SelfWritingRing.lean:1-80` and theorem lines;
  - `FD/.../SpineGauge.lean:1-75, 190-200, 785-835`.
- I did not open, list or touch `foundation-runs/d1235` or `d1244`. No organism run, no process signals, no git writes.
