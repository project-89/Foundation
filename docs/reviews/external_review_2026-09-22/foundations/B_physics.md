# Referee report B — the physics and first principles of the Coherence-First Foundation

**Referee stance:** hostile expert in statistical physics, condensed matter, and lattice field theory.
**Object:** `/Users/parzival/workspace/foundation-main` at `d6ce82b5` (read-only), plus the parent corpus at
`/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/` (called PARENT below)
and the unmerged intake branch `intake/fable-kbulk-fss-20260903` (called FSS-BRANCH below).
**My own numerics:** these scripts are in this directory: `alpha_check.py`, `lookelsewhere.py`, `dyn_checks.py`, `xy_mc.py`,
`misc_checks.py`, `flat_check.py`. Every number labelled "mine" was produced by one of them.

Severity scale: **FATAL** means the claim as stated is false, or its evidential support does not exist.
**MAJOR** means a load-bearing gap or error. **MINOR** means a local error. **CREDIT** means the result holds.

---

## 0. Executive verdict

The repository is unusually self-critical. The spine already downgrades α to "one imported value + selected
skeleton" (`docs/COHERENCE_FIRST_FOUNDATION.md:178-190`), and `Critical.lean` marks `K_BKT` as the one
`assumed` node. The review still finds that the physics sectors do not survive first-principles scrutiny, for six reasons:

1. The "gauge fields" of Rung 1 and Rung 3 are pure gauge by construction, so F ≡ 0 away from defects.
2. The α chain evaluates a one-dimensional bond function at a two-dimensional renormalised universal value. Its sub-leading structure was
   selected against the target, in the paper's own words.
3. Theorem L as cited is circular. The Lean theorem that replaced it covers only the identical-frequency, noiseless, fixed-K gradient flow.
4. The K_bulk → 16/π² corroboration was tested (EXP-LT-218). It turned out to be geometry plus a hand-chosen r, and the celebrated 0.2 % r*
   coincidence is a selection among six crossings.
5. The z = 4 keystone experiment was run. It FAILED as posed, and the fallback "corridor" depends on a tuned noise window.
6. The spine, which agents are told to load first, still says "PROVEN" and "never run" for items that are respectively
   circular and failed.

---

## 1. Primitives and axioms (spine §1–3)

### 1.1 Is {A_H, A_φ, A_K, A_bound} a coherent dynamical system?

- **CREDIT (the bulk-CLR gradient identity is correct).** With V(K) = η[−log I₀(K) + K²/r], dV/dK = −η[R₀(K) − 2K/r]
  (`COHERENCE_FIRST_FOUNDATION.md:103-105`). It is kernel-proved for general c = cos Δφ in
  `Foundation/Rung0_Substrate/CLR.lean:33-54`. Mine (`alpha_check.py`): mpmath derivative and closed form agree to 12
  digits at K = 0.3, 2/π, 1.6 (e.g. −0.0909958708805 at 2/π, r = 6). The identity is simply d/dK log I₀ = I₁/I₀. It is the standard von
  Mises score (Mardia & Jupp, *Directional Statistics*, 2000, §10.3), and I found no citation of Mardia–Jupp in the α or CLR-SOC bibliographies (grep of
  `PARENT/papers/publication/coherence_lattice_alpha/references.bib`).
- **CREDIT (stronger than the program claims), with a MINOR mis-statement.** The spine says only the *bulk channel*, with cos Δφ frozen, is a
  gradient flow (`:102-105`), and `CLR.lean:10-11` calls it "the one channel with a proven Lyapunov/gradient structure." In fact the
  **joint** (φ, K) system at a ≡ 1, ω = 0, d = 0, ξ = 0 *is* a gradient flow in a non-Euclidean metric. Take
  F(φ,K) = −Σ K_ij cos Δφ_ij + Σ h(K_ij) with h′(K) = 2K/(r R₀(K)) and K-metric g(K) = 1/(η R₀(K)). Then φ̇ = −∂_φF
  (Kuramoto), and K̇ = −g⁻¹∂_K F = η[R₀ cos Δφ − 2K/r], which is exactly A_K. Mine (`dyn_checks.py` (A)): F is monotone along a 12-node
  co-evolving trajectory (25.08 → −14.20, never increasing). This is the same structure as adaptive Kuramoto models with a
  joint Lyapunov function (Seliger, Young & Tsimring, PRE 65, 041906 (2002); Aoki & Aoyagi, PRL 102, 034101 (2009); Ha, Noh
  & Park, SIADS 15 (2016); Berner, Gross, Kuehn, Kurths & Yanchuk, Phys. Rep. 1031 (2023)). **None of these are cited:** my grep for
  Aoki, Berner, Seliger, and Tass returns zero hits in foundation `docs/` and `Foundation/`, and in the α/CLR-SOC bibliographies.
- **MAJOR (A_φ plus heterogeneous ω plus noise is not a gradient system).** Once ω_i are heterogeneous, the potential −Σω_iφ_i is
  multivalued on the torus. The program itself admits this for the engine drive (`AGENT.md:320-323`, "unbounded-below and
  multivalued on the torus"). With ξ ≠ 0 there are no fixed points at all, only a stationary measure.
- **MAJOR (A_a is dead).** Per `COHERENCE_FIRST_FOUNDATION.md:89-95`, A_a "provably collapses" (dā/dt = γā(⟨r⟩−1)) and
  amplitude is "behaviorally decorative." The formal substrate is scoped to a ≡ 1. The spine still lists A_a as a live axiom
  in the ledger (`:354`). A_bound (Σa² ≤ E_max) is then vacuous, because a ≡ 1 saturates it trivially at E_max = N.
- **MAJOR (the axioms are not formal objects).** `AXIOM_ALLOWLIST.txt:10-17` lists `A_H … A_K, A_bound, G` only as **comments**
  ("Added when their nodes land"). No Lean declaration encodes the coupled axiom system. The only Lean dynamics are the Kuramoto
  energy with fixed K (`Kuramoto.lean:36`) and the per-bond CLR drift (`CLR.lean:37-41`). The coupled system is never stated.

### 1.2 Is Axiom G a mathematical statement?

- **FATAL (as mathematics).** "A single oscillator, through self-interference O∗O, gives rise to a multiplicity of coupled
  oscillators Θ. The number, and the pattern of coupling … are not specified" (`COHERENCE_FIRST_FOUNDATION.md:63-66`).
  The operation ∗ is undefined on a single oscillator (φ, a). No map from one state space to a state space of variable dimension is given.
  The axiom asserts nothing that could be checked or falsified. `grep` for "self-interference" in `Foundation/` returns nothing, and
  `AXIOM_ALLOWLIST.txt:17` is a comment. It is a narrative placeholder labelled as an axiom. Every "emergent dimension"
  claim that rests on it (spine §0 table, `:23-30`) has no formal antecedent. The spine concedes the graph is hand-fed in 100 % of
  experiments (`:369-370`, `genesis.rs:90`).

---

## 2. Theorem L ("coherence ascent, PROVEN")

- **FATAL (the cited proof is circular).** The spine cites "PROVEN (2024 Thm 4.1/4.2)" (`COHERENCE_FIRST_FOUNDATION.md:204`). In
  `PARENT/papers/opus_45/coherence_energy_matter.md:256-263`, legality condition **L3 is "dH/dt ≤ 0"**, and Thm 4.1 (`:273-289`)
  is: I_H = −H/H_max, therefore dI_H/dt = −(1/H_max) dH/dt ≥ 0 "by L3." The conclusion is the hypothesis. Also, the 2024
  theorem is about I_H, not C = I_φ·ρ. The repo's own `Ascent.lean:4-8` records that canon Thm 7.1 is circular (A10.2 assumes
  dC/dt ≥ δ₊), and `Capital.lean:20-26` says the capital form is NOT proved. **The spine was never updated.** Its last edit
  was 2026-07-03 (`git log -- docs/COHERENCE_FIRST_FOUNDATION.md`), and it still says "PROVEN … rigorous from day one"
  (`:204-206`, `:353`).
- **CREDIT (what is actually proved).** `KuramotoFlowGlobal.lean:338-340` (`kuramoto_converges_to_PLMs`) proves that every ω-limit point of
  φ̇ = −∇H, with H = −ΣK_ij cos(φ_i−φ_j) (`Kuramoto.lean:36`), satisfies ∇H = 0. The proof uses an in-tree LaSalle principle and a global flow
  with the blessed three axioms. That is correct and a real formalization effort, but it is a textbook fact: a real-analytic gradient
  flow on a compact torus converges to the critical set. The hypotheses are a ≡ 1, **ω ≡ 0 (identical frequencies)**, **no
  noise**, **fixed K**, and no A_a or A_K. "PLM" here means *any* critical point, including unstable twisted and antiphase states.
- **FATAL (the claim as stated is false for heterogeneous ω).** "Legal trajectories converge to phase-locked modes" is false for Kuramoto
  with a frequency spread below locking (Kuramoto 1975/1984; Strogatz, Physica D 143, 1 (2000); Dörfler & Bullo,
  Automatica 50 (2014)). Mine (`dyn_checks.py` (B)): N = 50 all-to-all, Gaussian ω, K = 0.5 K_c. The late-time deviation of phase
  velocities from the mean stays in [1.89, 2.47], so there is no locked state. At 3 K_c it is 0.005. The 2024 "legality" only
  rescues the theorem by *defining* non-convergent trajectories as illegal (L2 is a drift ceiling, L3 is energy descent).
- **MAJOR (LaSalle is misapplied under noise and pumping).** The 2024 Thm 4.2 applies "LaSalle's invariance principle for gradient
  systems" (`coherence_energy_matter.md:308`) to trajectories with drive d_i and noise ξ. LaSalle requires an autonomous ODE. With
  noise the right object is an invariant measure (Gibbs, if the noise is white and the drift gradient), and trajectories do not converge.
  A_a can pump energy, and the spine itself flags this as "the real content" (`:204-205`). It is not addressed anywhere.
- **MAJOR (in-repo counterexample under the program's own axioms).** In the z = 4 verdict grid, leg 3 runs free CLR (η_K = 0.01,
  K_init = 0.5, noise at the frozen operating point D* = 3.196) (`certs/z4_capital/z4_verdict_grid.py:366-377`). **Every diamond bond died:**
  `mean_mean_K_alive = 0.0`, `mean_I_phi = 0.039`. SRS behaves the same. Only SC and BCC survived (K̄ ≈ 1.71 / 1.45)
  (`certs/z4_capital/verdict_grid_run/z4_verdict_grid_result.json`, panel P1 `leg3_free_CLR_reported`). So capital fell from a
  positive start to ≈ 0, and the "matter" lattice is not viable under its own plastic dynamics at its own operating noise.

---

## 3. The α chain

### 3.1 Recomputation (mine, `alpha_check.py`, mpmath 40 dp)

| Quantity | Value |
|---|---|
| R₀(2/π) = I₁/I₀ | 0.303202461669737 (matches `certs/R0_value/r0_cert.py:21`) |
| 1/R₀⁴ | 118.322982497992 |
| spine formula 1/α = R₀⁻⁴ (π/4)^−(1/√e+α/2π), self-consistent | **137.032051237**, −28.8 ppm vs CODATA-2022 137.035999177 |
| same, **without** the α/2π term | 136.993610, −309 ppm |
| `OPEN_DERIVATIONS.md:21` as written, (π/4)^(+n) | 102.158 (sign typo in that doc; MINOR) |
| exponent needed for exact CODATA | 0.6078114, vs 1/√e = 0.6065307 (Δ = 0.00128; α/2π supplies 0.00116) |
| d ln(1/α)/d ln K at 2/π | −3.63 |
| same skeleton at the true bare 2D-XY K_c = 1/0.89294 = 1.1199 | 1/R₀⁴ = 17.7 |
| same at Villain K_c ≈ 1/1.3346 | 1/R₀⁴ = 66.2 |

### 3.2 Physical meaning of R₀(2/π)

- **FATAL (wrong object).** The Nelson–Kosterlitz jump (PRL 39, 1201 (1977)) says the *renormalised* stiffness satisfies
  K_R(T_c⁻) = 2/π. The bare critical coupling of the square-lattice XY model is K_c ≈ 1.1199 (T_c ≈ 0.8929, Hasenbusch, J. Phys. A 38, 5869 (2005)).
  I₁(K)/I₀(K) is ⟨cos Δθ⟩ of an **isolated bond**, which is exactly the nearest-neighbour correlation of the **1D** XY chain. It is not an observable of
  the 2D model at either coupling. Mine (`xy_mc.py`, 2D XY, L = 32, Metropolis): ⟨cos Δθ⟩ = **0.3668 ± 0.0019** at bare K = 2/π, and
  **0.7225 ± 0.0013** at K_c = 1.1199, against R₀(2/π) = 0.3032. Using the universal renormalised number as the argument of a bare single-bond
  function is a category error. The program's own anti-pattern catalogue names it ("`2/π` bare-vs-renorm-jump", `AGENT.md:68-70`).
  `ALPHA_2PI_ROLE_AUDIT_2026-07-05.md:44-55` concedes the identification "frozen-PLM local coupling = vortex-free-energy
  stiffness" is an unstated hypothesis (H-STIFF). `PARENT/…/coherence_lattice_alpha/NUMEROLOGY_AUDIT.md` (Step 3) wrongly calls R₀ "EXACT (XY model partition function)."
- **FATAL (internal contradiction: thermal marginality inside a frozen, non-thermal state).** Marginality F = (πK−2) ln(R/a) is a
  *free energy*. The "2" is the vortex placement entropy at T = 1 in K = J/T units (`TWO_OVER_PI_DERIVATION_2026-07-06.md:36-44`).
  The α derivation evaluates it at a "frozen PLM" that is explicitly *not a thermal ensemble* (`COHERENCE_FIRST_FOUNDATION.md:392-399`).
  At T → 0 the entropy term vanishes and there is no 2/π. The paper's pinning step, "the topological constraint requires K_eff ≤ K_BKT for
  the vortex to exist" (paper.tex:763, quoted at `ALPHA_2PI_ROLE_AUDIT:77-80`), is false for a deterministic vortex, which is a stationary
  solution at any K. The program's own seeded-vortex simulation kept n_vortex = 1 with bulk bonds at 2.17 ≫ 2/π
  (`COHERENCE_FIRST_FOUNDATION.md:144-147`).
- **MAJOR (a 2D constant in 3D).** z = 4 is the 3D diamond coordination, but 2/π is 2D. The 3D-XY critical coupling (simple cubic ≈ 0.4542) is
  acknowledged at `COHERENCE_FIRST_FOUNDATION.md:329`. The "transverse-slice" carry is unproven (`:489-492`). The NUMEROLOGY_AUDIT's
  "standard physics for vortex lines in 3D" (Step 2) is incorrect: the 3D vortex-loop transition is in the 3D-XY class, with no universal
  2/π jump.

### 3.3 Choices and look-elsewhere

The effective choices are: (i) the argument K = 2/π; (ii) the function R₀; (iii) the exponent z = 4 (3D coordination on a 2D number);
(iv) the base π/4 = π/z; (v) the exponent 1/√e = e^{−σ²}, chosen as endpoint DW rather than integrated running;
(vi) the α/2π term; and (vii) the sign. The paper states the selection explicitly:
"replacing e^{−2η} with alternative exponents (σ², η, or 1−2η) produces 2–9% errors … **all ruled out. Only the exponential
Debye–Waller form … is consistent with the numerical value**" (`PARENT/…/coherence_lattice_alpha/paper.tex:899`). "Static"
integrated running gives 143, "wrong by 4.4%", so the endpoint was chosen instead (`paper.tex:620`). That is selection on the target.

- **MAJOR (numerology probability, mine, `lookelsewhere.py`).** The family was 1/α = R₀(K)^−z · b^{±(p + c(α))} with K from 8 "famous" couplings,
  z ∈ {3..6}, 12 bases, 20 exponents, and 7 correction terms: 107,520 formulas. Result: **3 hits within 29 ppm of 137.035999**. These
  are the program's formula (twice, as π/4 and 4/π), plus R₀(1/e)⁻³·(e/2)^−(e/4+α/π) = **137.036571, which is +4.2 ppm and 7× closer
  than the program's bare result**. For 60 random targets log-uniform in [100, 200], the mean was 1.37 hits and **P(≥1 hit) = 0.65**. At
  the claimed 29 ppm, the bare α result carries essentially no evidential weight against the look-elsewhere null.
- **FATAL (the ppb claim).** The step from 29 ppm to ppb uses a VP/LCE coefficient c = 3.0000 → 2.9747 → 2.9858 (`paper.tex:636-638`).
  The paper admits the embedding weight R₀² was chosen over R₀ and R₀³ because the alternatives were "ruled out numerically"
  (`paper.tex:1196`). The paper also **misstates the experimental uncertainty by 1000×**: it quotes Morel 2020 as "±0.000011 (±81 ppb)"
  (`paper.tex:1157`), but Morel et al., Nature 588, 61 (2020) give α⁻¹ = 137.035999206(11), which is **81 parts per trillion**
  ([Nature](https://www.nature.com/articles/s41586-020-2964-7)). The claimed "−1.5 ppb" residual is therefore ≈ 18σ from Morel,
  not "well inside the error bar." Deriving g = 2.002319304355 "via standard QED" from a fitted α (`paper.tex:49`) is not independent.
- **CREDIT (label).** `certs/alpha_readout/alpha_cert.py:11-17` honestly states: "NOT zero inputs," 137.032 is the bare figure, and the VP
  coefficient is OPEN. The spine's headline correction (`:178-190`) is right.

### 3.4 G ∝ α²¹ and Koide

- **MAJOR (G).** α_G is defined with the electron mass (`PARENT/…/coherence_lattice_gravity/paper.tex:47,260-266`). Mine
  (`misc_checks.py`): α_G(e) = 1.7518e−45 and log_α α_G = 20.945, so α_G/α²¹ = 1.309 (the paper's "23.6 %"). For the proton: 17.89 (α¹⁸, ratio 1.72).
  For the muon: 18.78 (α¹⁹, ratio 2.98). Because successive integer powers of α differ by a factor of 137, the chance that the nearest power lands within
  ±23.6 % is ≈ **0.10 per mass choice**. The mass choice is itself free. The paper concedes that the forward computation gives
  "an O(1) number with **no hierarchy**" and that one-α-per-walk is "**asserted**" (`gravity paper.tex:201`). It also concedes that the prefactor magnitude "rests
  on a normalization convention" (`:269`). The count z²+z+1 includes the length-0 walk, which carries a power of α with no bond traversed,
  and this is inconsistent with α ∝ R₀^z counting z bonds per α (`:193-199`).
- **MINOR→MAJOR (Koide).** Mine: Q = 0.6666605 ± 0.0000068 (PDG masses), −9.2 ppm from 2/3 (−0.9σ). Q = 2/3 is Koide's
  1981 empirical observation. Writing it as (d−1)/d, or as cos_eff (`grand_synthesis_physics_engine.md:122`), adds nothing, because 2/d and 1−1/d
  also give 2/3 at d = 3. The program generates no lepton masses ("muon j = 178.567, not half-integer", `:123`). `LT_MAP.md:241` says Koide
  "deps on refuted LT-214/215."

---

## 4. K_bulk → 16/π² and the 0.2 % r* coincidence (EXP-LT-218)

**Status in main:** `docs/EXP_KBULK_FSS_SPEC.md:4` says "NOT YET RUN." The spine still calls the r* agreement "the strongest item in the
cluster" (`COHERENCE_FIRST_FOUNDATION.md:410-416`).

**It ran (2026-09-03), on FSS-BRANCH, and is NOT merged into main.** `git merge-base --is-ancestor 99ea1166 HEAD` returns false.
Findings (`git show intake/fable-kbulk-fss-20260903:docs/intake/KBULK_FSS_2026-09-03/READOUT.md`):

- **Terminal token `KBULK-FSS-A-NOCONVERGE-L8`.** The verdict stage (L = 6, 10, 12) was refused. At L = 8, 0/8 runs converged even at 600k
  steps (READOUT §1). The reason is structural: about 100 unprunable bonds flicker across the 1e−12 threshold (§2). So "blocked by compute,
  not physics" (`EXP_KBULK_FSS_SPEC.md:20-21`) is false.
- K_bulk(600k) = 1.599 ± 0.004, κ = 0.986 (§3–4). This is **1.9 % below the run's own static-geometry baseline**. The 1.9 % is the
  difference of a **−19 % per-bond shift** and a **+17 % population-selection term** (§4). A matched null with shuffled cos (C2′) lands
  5 % lower (§4).
- **The READOUT's conclusion (§6):** "on this protocol, 'K_bulk → 16/π² under the living dynamics' is **a geometric consequence of the
  chosen r plus a −2 % net dynamical residual, not a dynamical selection of 16/π²**." It adds that K_BKT enters nowhere, and that the Fiedler channel is the
  disconnected-graph fallback for 99.99 % of calls.
- **The r audit** (`R_SELECTION_AUDIT.md` on FSS-BRANCH, §2–4) lists eleven different procedures that fix r (4.18 … 6.92). The
  static κ(r) table shows κ ≈ 1 only in a window about 0.1 wide around r ≈ 5.9 (§4). r = 5.905 was obtained **by bisecting to 16/π²**
  (§2 table). r = 5.8927 is one da₁ = 0 crossing at L = 8. Its LT-105 analogue drifts 5.89 → 4.95 from L = 6 to L = 12 (§2).
- **FATAL for the 0.2 % coincidence.** The v3 prereg referee found that the da₁ log has **six** crossings, at K_bulk 1.17/1.26/1.43/1.65/1.80/1.96. The
  one kept (1.654) was the one nearest the target: "the target chose the operating point twice" (`referee/PREREG_REFEREE_v3.md:18`
  on FSS-BRANCH). The cited `PARENT/out/lt191_overnight_report.txt` exists. All four of its scan tags put crossings in 5.8917–5.8968,
  and the scans reported there are all within ≈ 0.01 of the target. I could not verify the full scan range from that file.
- **Bulk alignment** (`BULK_ALIGNMENT_2026-09-04.md` on FSS-BRANCH): measured c = 0.9511 ± 0.0004. This is far from the c* ≈ 0.607 that
  `AGENT.md:188-190` and `CLR.lean:14-17` invoke to let "renormalized bonds pin at 2/π." It also finds that seed 1 of the frozen protocol is not
  bit-reproducible, because an unseeded `np.random.randn` fallback runs after a swallowed double `eigsh` failure (§1b).
- Also on FSS-BRANCH: `ERRATA_R_2026-09-04.md` E1 shows the α paper's `r_min ≈ 5.90` (paper.tex:186) is arithmetically false. R₀(K)/K is strictly
  decreasing with sup 1/2, so r_min = 4, and "0.339" is just 2/5.905.

**Verdict on Q4:** K_bulk ≈ 16/π² is **not a dynamical output.** It is algebra (z·K_BKT²) evaluated at an r tuned to it, plus a small
dynamical residual that cancels by coincidence. The status in main (spine §8, `OPEN_DERIVATIONS.md:55`) is stale by three weeks. The z4
cert even records `K_bulk = 1.6211389382774046` with **zero variance** for the diamond (`certs/z4_capital/z4_capital_result.json`,
params `eta_k: 0.0`). That is 16/π² to 16 digits by construction (z·K_init² with frozen K), and should not be read as a measurement.

---

## 5. The z = 4 / Conjecture S decisive experiment

The spine §9 still calls it "never run" (`COHERENCE_FIRST_FOUNDATION.md:455-456`). **It was run.**

- **Local form: FROZEN VERDICT FAIL** (`docs/Z4_KEYSTONE_VERDICT_2026-07-06.md:3-6`; data in
  `certs/z4_capital/verdict_grid_run/z4_verdict_grid_result.json`: `"verdict": "FAIL"`). P1 winner: BCC (z = 8), Δ(z4 − top) = −0.1257,
  σ_Δ = 0.0011. P2 winner: antiprism (z = 6), Δ = −0.0707. Ĉ is monotone increasing in z, with sign(∂Ĉ/∂z) = +1 at every step, and z = 4 won 0/16 seeds.
  This matches the earlier diagnostic `z4_capital_result.json` (Ĉ: srs 0.084 < diamond 0.169 < sc 0.315 < bcc 0.481; `reversal: false`).
- **Global/topology ascent: DEGENERATE** (`certs/z4_capital/verdict_ascent_run/z4_ascent_verdict_result.json`, `adjudication.frozen_verdict`).
  5 runs RUN AWAY and 3 BIND, and the ones that bind halt at **z̄ = 5.0** against the edge-law ceiling. The halt depends on initialisation.
- **MAJOR (the rescue corridor is tuned).** The fallback "z ∈ [4, 5.02]" uses the ceiling z ≤ D*/K_BKT (`Z4_SELECTION_DERIVATION_2026-07-07.md:36-43`).
  D* = 3.1957 is a **bisection of the noise to hit a pooled order parameter in the window [0.65, 0.75]**
  (`verdict_grid_run/bisection_result.json`, `target_window`). The same trace shows pooled = 0.858 at D = 2.62 and 0.951 at D = 1.64. Any window
  above ≈ 0.85 puts the ceiling at ≤ 4.1, and ≈ 0.95 puts it at ≤ 2.6. So the integer set {4, 5} is an artefact of an arbitrary window. The ceiling
  formula also uses K_bulk = z·K_BKT², which is the §4 identity again.
- **CREDIT (a true lemma).** `Foundation/Rung2_Matter_3D/CoherenceSelection.lean:370` proves there is no balanced unit tight frame of 5 vectors in ℝ³. Mine
  (`misc_checks.py`): the minimum of |Σδ|² + ‖Σδδᵀ − (5/3)I‖² over 200 restarts is **0.1667 > 0**. The derived selector
  `coherent_spanning_corridor_forces_z4` is honestly conditional on `z < 6` (`Z4_COHERENCE_SELECTION_2026-07-21.md:13-31`). The z < 6
  premise is exactly the tuned corridor above.

---

## 6. Rung bridges: derived vs relabelled

- **FATAL (EM, LT-34).** The "gauge potential" is defined as **A_k = −∂_kθ, A₀ = −∂_tθ**
  (`PARENT/papers/current/lattice_theory/canon/v4_2026-02-14/51_em_bridge_theorem.md:33-39`). This is pure gauge, so F_μν ≡ 0 except on vortex
  cores (the doc says so at `:49-50`). There are no transverse photons. An XY Goldstone mode is one massless *scalar*. The local "gauge transformation"
  θ → θ + χ is not a symmetry of the XY energy. Mine (`flat_check.py`): plaquette circulations of A take only the values {−1, 0, +1}·2π,
  so the only field strength is vortex charge. The correct standard result, which is not cited (my grep found one Dasgupta/Peskin hit in foundation docs/Lean and none in the
  α bib), is the duality. In 2+1D the XY model is dual to compact U(1) gauge theory, with the Goldstone as the single-polarisation dual photon and
  vortices as charges (Peskin 1978; Dasgupta & Halperin, PRL 47, 1556 (1981); Fisher & Lee 1989). **In 3+1D the dual of a
  Goldstone is a 2-form (Kalb–Ramond) field coupled to vortex strings, not Maxwell.** The rung ladder puts EM in 2D and
  matter in 3D, which is exactly where the duality stops producing a photon. The 2D Villain ↔ Coulomb-gas duality (Villain, J. Phys. 36,
  581 (1975); José, Kadanoff, Kirkpatrick & Nelson, PRB 16, 1217 (1977)) gives *log* Coulomb, not 3D 1/r. Villain appears in foundation docs, but not in the α bib.
- **FATAL (Yang–Mills/confinement, LT-36).** Links are **U_ij = R_iᵀR_j** and **A_μ = R⁻¹∂_μR**
  (`49_yang_mills_bridge_theorem.md:28-60`). That is a Maurer–Cartan (flat) connection, so every plaquette holonomy is the identity. Mine (`flat_check.py`):
  max |P − I| = 1.0e−15 on a **random** (non-smooth) SO(3) field. Wilson loops are identically trivial, so **no area law is possible** from
  this construction. The "Yang–Mills equation" is obtained by *positing* an effective action (Thm 6.2, "Use the effective continuum
  gauge action", `:108-123`), whose curvature term vanishes for this A. The model is a principal-chiral/sigma model with a redundant
  local relabelling. The foundation's own BRIDGE_{RIESZ,SU2,LOHE} work (`docs/BRIDGE_*_2026-07-21.md`) is correct Lean for the
  **Lohe** matrix-Kuramoto gradient on SU(2) (Lohe, J. Phys. A 42, 395101 (2009)). That is site variables with no independent link field, and it gives no
  gauge dynamics.
- **MAJOR (Dirac/g = 2).** `Dirac.lean:28-45` proves {σ_z, [[0,f],[f*,0]]} = 0 and {σ_x, σ_y} = 0. Both are 2×2 matrix identities. Dirac cones from bipartite
  hopping are standard graphene physics (Wallace 1947; Semenoff 1984). Codimension-2 nodes follow from von Neumann–Wigner counting, and the diamond
  lattice with nearest-neighbour hopping has nodal degeneracies (Fu, Kane & Mele 2007). The oscillators are classical phases, so band structure of
  their linear modes is *bosonic* (compare "photonic graphene"), with no spin-statistics, no Pauli exclusion, and no magnetic moment.
  Labelling the Pauli anticommutator "LT-80 — the g = 2 root" (`Dirac.lean:38-42`) is relabelling.
- **MAJOR (matter persistence).** "In d ≥ 3 the vortex becomes a line … that cannot annihilate pointwise — persistent matter"
  (`COHERENCE_FIRST_FOUNDATION.md:292-293`). In 3D O(2) coarsening, vortex *loops* shrink under line tension and vanish. Only lines pinned by
  boundary winding persist, which is the program's seeded setup. Persistence is imposed by boundary conditions, not derived.
- **MAJOR (gravity, LT-38).** A coarse-grained K-weighted bond covariance is a second-moment tensor. No diffeomorphism invariance, no
  Einstein equation from dynamics, and no spin-2 propagator from a forward computation is shown. The gravity paper says the forward correlator gives
  an O(1) vertex weight with neither 1/R₀ nor z/R₀ (`gravity paper.tex:269`). `LT_MAP.md:95` labels it EMPIRICALLY_SUPPORTED.

---

## 7. Literature placement

| Program result | Known classical result | Cited? |
|---|---|---|
| d log I₀/dK = I₁/I₀; R₀ as mean resultant; Turán I₁² > I₀I₂ | von Mises / Mardia & Jupp (2000) | Mardia appears in 2 foundation docs; not in α/CLR bibs |
| Kuramoto gradient flow → critical set; locking threshold | Kuramoto (1975, 1984); Strogatz (2000); Dörfler–Bullo (2014) | α bib has Kuramoto1984. No Kuramoto 1975, no Strogatz (Strogatz appears in 3 foundation docs) |
| CLR co-evolving coupling with joint Lyapunov | Seliger et al. 2002; Aoki & Aoyagi 2009; Ha et al. 2016; Berner et al. 2023 | **No** (0 hits) |
| Hebbian Kuramoto | Seliger/Tass (Maistrenko, Lysyansky, Hauptmann, Burylko & Tass 2007) | **No** (0 hits for Tass) |
| 2/π, marginality, jump | KT 1973; NK 1977 | Yes (`references.bib:10-38`) |
| XY ↔ Coulomb gas / dual photon | Villain 1975; José et al. 1977; Dasgupta–Halperin 1981 | Villain in foundation docs only; Dasgupta–Halperin in 1 foundation doc only |
| Character/strong-coupling expansions, "R₀ per bond" | Drouffe & Zuber, Phys. Rep. 102 (1983) | **No** (0 hits) |
| SU(2) matrix Kuramoto | Lohe (2009) | named in BRIDGE_LOHE |
| five regular nets | Delgado-Friedrichs, O'Keeffe & Yaghi (2003) | Yes (`Z4_SELECTION_DERIVATION:377`) |
| Numerology precedent | Wyler 1969; Eddington | Yes (`references.bib:109,118`) |

---

## 8. Strongest result, and most load-bearing unsupported claim

- **Strongest genuine-physics result (CREDIT).** The program's *own negative results* are sound physics:
  1. the bulk CLR has a stable interior fixed point that is not 2/π, while 2/π is a fixed point only for tuned c (`CLR.lean:12-17`);
  2. the RG essential singularity gives zero curvature at K_BKT, so a single-λ pinning is impossible (`COHERENCE_FIRST_FOUNDATION.md:135-148`);
  3. the z = 4 capital-max FAIL (§5).

  Among positive results, the best is the kernel-certified chain of the von Mises gradient identity plus Kuramoto LaSalle convergence (`CLR.lean`,
  `KuramotoFlowGlobal.lean`). It is correct, but classical, and weaker than the joint-Lyapunov statement that is actually available (§1.1).
- **Most load-bearing unsupported claim (FATAL).** The claim is that the **Nelson–Kosterlitz renormalised value 2/π, inserted as the argument of the
  single-bond function I₁/I₀ and raised to the 3D coordination z = 4, is the physical fine-structure skeleton** (1/R₀⁴ = 118.32,
  "~97 % of α", `COHERENCE_FIRST_FOUNDATION.md:254-256`). Every physics sector cites it: the α value, K_bulk = z·K_BKT², the z-corridor ceiling, G via α²¹,
  and g − 2. It is a wrong-object identification (§3.2), it is thermodynamically inconsistent with the frozen-PLM regime it is used in, and its
  finishing factors were selected on the target (§3.3). A 107k-formula family hits 29 ppm for 65 % of random targets.

---

## 9. Governance-level physics finding

**MAJOR.** `AGENT.md:212-243` directs agents to load the spine. As of main `d6ce82b5` the spine:

1. calls Theorem L "PROVEN … rigorous from day one" (`:204-206`), although `Ascent.lean:4-8` and the 2024 source show it is circular;
2. calls the z = 4 experiment "never run" (`:455`), although it FAILED on 2026-07-06;
3. calls the 0.2 % r* agreement "the strongest item" (`:415`), although EXP-LT-218 dissolved it and has not been merged;
4. says "Bulk CLR provably repels" flow-wide (`:130-131`), although `CLR.lean:10-17` scopes this to the c = 1 slice.

In addition, `EXP_KBULK_FSS_SPEC.md:4` still says "NOT YET RUN," and `OPEN_DERIVATIONS.md:21` has the α sign wrong. The honesty machinery works in side
documents but does not reach the document agents read first.

Sources: [Morel et al., Nature 588, 61 (2020)](https://www.nature.com/articles/s41586-020-2964-7)
