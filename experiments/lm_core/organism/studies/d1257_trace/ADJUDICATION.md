# Adjudication: the alpha chain, the BKT threshold, vortices under the coupling rule, and the "knot"

2026-11-13. Adjudicator's report on the six ledgers of 13 November and the eight reports of 12 November.

**Scope and method.** I read the six ledgers in full and the 12 November synthesis in full. I read the parts of the
other 12 November reports that bear on a disputed point (chiefly `vortex_map.md` §2-§4 and `alpha_audits.md` §0-§3). I
then checked the load-bearing lines against the primary files, by path and line. The corpus is
`CL = /Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice`. The paper is
`PAPER = CL/papers/publication/coherence_lattice_alpha/paper.tex` (last commit 3db25eb25, 2026-07-05).

I ran no corpus script, no lattice dynamics and no organism. My own numpy work on saved files is in
`/Users/parzival/workspace/foundation-runs/research_2026-11-13/adjudication_scratch/`:
- `alpha_checks.py` → `alpha_checks.out`
- `g2_state_analysis.py` → `.json`, `.out`
- `g2_conventions.py` → `.json`
- `shell_z.py` → `.json`
- `dl_driven_lattice.py.txt`, a copy of a script read with `git show`

**Labels.**
- **PROVED**: a named proof.
- **MEASURED**: a result file or code line I opened myself.
- **REPRODUCED**: my own computation.
- **DERIVED**: my own informal mathematics.
- **READER**: a ledger line, or a line of a 12 November report, that I did not check.
- **ASSERTED**: stated in the corpus without backing.
- **WRONG**: wrong, with the reason given.

---

## Answer to Michael's question

**Alpha was close as a number, not as a derivation.**
- One quantity is computed with nothing adjustable: the mean alignment of a single bond at the BKT stiffness, raised to
  the diamond coordination number. Its inverse, 1/R₀(2/π)⁴ = 118.32, is 13.7% from 1/α = 137.036. [REPRODUCED]
- Everything that moves 118.3 to 137.032 (29 ppm) was chosen while comparing with α: the base π/4, the exponent 1/√e and
  the α/2π term in the exponent. Everything that moves 137.032 to 137.035 999 (1.5 ppb) was chosen in the same way, and
  its last coefficient was solved backwards from a truncated value of α.
- The one step the paper calls proved, "base = π/z", drops a factor of 2. Done consistently, the base is π/2 and the
  formula gives 1/α = 89.9. [DERIVED, REPRODUCED]
- The 3D diamond lattice the theory runs on does not reproduce the formula's inputs. At K = 2/π it is disordered, and its
  vertex is larger than R₀⁴, not smaller. [MEASURED]
- My strongest honest sentence is in §1.4. It is a numerical observation of roughly one-in-seven chance level for the
  family of formulas that matches how it was found.

**The BKT threshold is imported, not reached.**
- The coupling rule does not tune the lattice to 2/π. [MEASURED]
  - Free-running runs pass through 2/π and settle near 2.0–2.2.
  - Frozen-phase runs sit at 1.6–4.6, depending on the chosen r, or every bond dies.
  - The one run that ends near 2/π does so at a hand-picked noise level, in a hot, disordered state.
- "K_bulk = 16/π²" appears only in one protocol: frozen, hand-imposed vortex-ring phases with a chosen r, read out over
  bonds with K > 0.1. Its value drifts across the target with lattice size (1.60, 1.63, 1.66 at L = 8, 10, 12), and
  most runs are flagged unconverged. [MEASURED]
- "K_cross = 8/π²" is a single-size coincidence at about 0.6%, and it moves away from 8/π² at the next size. [MEASURED]

**The CLR does not hold vortices in any topological sense.**
- The CLR cuts the bonds at a vortex core (the bond's equilibrium coupling is zero once its alignment drops below a
  threshold). A cut that stays cut pins the vortex the way a vacancy does. A fixed lattice with the same holes pins it
  as well or better.
- The corpus's own free-phase test lost its vortex by sweep 2,800. In the 12 November reproduction, fixed couplings keep
  that same vortex. The journal and the registry recorded the opposite ("survives 20,000 sweeps, π₁ protection
  confirmed"). [MEASURED]

**The "knot"** most plausibly traces to the same two days of March 2026 (LT-195 / EXP-LT-197). That record claims two
things:
- a vortex line "π₁ stable, survives 20k sweeps", which its own data file contradicts;
- a gauge-dressed hedgehog "Skyrmion" whose "mass" stayed at 330 ± 6 for 20,000 sweeps.

From the saved state I find that this "mass" is the lattice-wide thermal floor of an extensive measure.
- 99% of it is reproduced by the far-field deficit per bond times the number of bonds.
- The L = 4 run of the same protocol has nearly the same floor per bond (0.044 against 0.048).
- Nothing is localized in any gauge-invariant quantity.
- The injected texture was gone by sweep ~600, i.e. *faster* than without gauge links (16,300 sweeps).
- In addition, the run's code uses three mutually inconsistent bond energies, so it has no well-defined local gauge
  symmetry. Under the coupling it actually used, the injected "hedgehog" is not a degree-1 texture at all.
- No integer topological number exists for this field content.

[MEASURED, REPRODUCED, DERIVED; §4]

**What would settle it.**
- A ten-minute rerun of G2 with no kick, predicted here: its "mass" reads about 330.
- A census of windings around CLR-cut holes, together with a 3D hold test that includes a "same cuts, frozen" arm. This
  would settle whether the rule does anything beyond vacancy pinning.
- For α: an operator-level definition of the coupling inside the model, evaluated once, or a second number registered
  before comparison.

The remainder of this report gives the evidence.

---

## 1. The alpha chain

### 1.1 The chain in its final published form (PAPER:885-905, :997, master equation; c from :960-978)

| # | Link | Status | Evidence |
|---|---|---|---|
| 1 | 3D diamond lattice, z = 4 | **chosen** (selected) | PAPER abstract (:47-49) states "z = 4 is selected". Alternatives with the full formula: z = 3 → 34.9, z = 5 → 517.4, z = 6 → 1905.7 [REPRODUCED]. The z = 4 keystone verdict FAILs: capital is monotone in z [READER, `alpha_audits.md` §2] |
| 2 | K = 2/π, used as the argument of R₀ | **imported**: the universal *renormalized* 2D stiffness at BKT, used as a bare coupling on a 3D lattice. [H-STIFF] is open (PAPER:773) [READER] | 3D diamond XY Monte Carlo at K = 2/π is disordered: `CL/experiments/lattice_theory/out/plaquette_correction_alpha_results.json` gives σ²∞ = 2.052 (formula 0.5) and V∞ = 0.01606 (R₀⁴ = 0.00845) [MEASURED]. The bare 2D critical coupling is 1.12 [READER, registry LT-187 note] |
| 3 | R₀(K) = I₁(K)/I₀(K) = 0.3032025 | **proved** (single-bond Bessel ratio) | [REPRODUCED] |
| 4 | α_bare := R₀^z (star-graph vertex) | **chosen**: the closest to 1/137 of six candidates. Route D has ratio 1.158; the other routes are 12.6–34.3× off | `CL/papers/current/lattice_theory/effective_coupling_constant_theorem.md:21-32` [MEASURED]. The star-graph identity ⟨∏e^{iΔθ}⟩ = R₀^z holds on a tree [DERIVED, elementary] |
| 5 | base = π/z = π/4 | **chosen**. First it was identified from a measured K_cross ≈ 0.806 matched to 8/π²: "This is empirical, not derived" (`CL/papers/current/lattice_theory/alpha_first_principles_summary.md:50-56`) [MEASURED]. Later it was "proved" as the variance ratio [1/(zK)]/[1/(πK)] (PAPER:718-722) [MEASURED]. That ratio is **WRONG**: the Gaussian nearest-neighbour variance is 2/(zK), by equipartition (K⟨Δθ²⟩ = 0.49999 on a 256² square lattice against 2/z = 0.5) [DERIVED, REPRODUCED]. The consistent base is 2π/z = π/2, which gives **1/α = 89.90** [REPRODUCED] | The correct value, under the name "Villain 1/(2K) = π/4", sat in the same table as the lattice and RG variances. The exponent was then picked by which variance gives 137 (139.3 / 137.03 / 130.5) (`CL/journal/theory/2026-03-07-exponent-derivation-dw-intensity.md:88-110`) [MEASURED]. Using the measured K_cross itself, the base is 2/π ÷ 0.806 = 0.7899 and 1/α = **136.56 (−0.35%)**. With the L = 10 values 0.791–0.800 it is 135.0–135.9 [REPRODUCED] |
| 6 | exponent n₀ = e^{−σ²} = 1/√e, with σ² = 1/(πK) = 1/2, intensity rather than amplitude, evaluated at one e-fold | **chosen** from listed alternatives. With the same base the alternatives give: σ² = 1/2 → 133.55; η → 125.73; trajectory average → 143.13; amplitude e^{−1/4} → 142.85; 1 − π/8 → 137.06; 2R₀ → 137.03 [REPRODUCED]. The 15-candidate scan (`close_one_efolding_gap.py:139-175`) and l = 1 "proven not derivable" [READER, E1 ledger; `alpha_audits.md` §3] | |
| 7 | + α/(2π) inside the exponent | **chosen** to fit the residual. The total exponent needed for CODATA-2022 is 0.6078114; 1/√e supplies 0.6065307; α/2π supplies 0.0011614 of the 0.0012807 gap (91%) [REPRODUCED] | |
| 8 | the self-consistent fixed point | arithmetic: **1/α_BKT = 137.0320512, −28.81 ppm** [REPRODUCED]. Existence and uniqueness are proved on an unmerged branch [READER, synthesis row 2] | |
| 9 | α_BKT read as a coupling at a lattice scale, run to Q = 0 by one-loop electron vacuum polarization | **chosen**, introduced on 2026-03-12/13 after the analytic corrections all went the wrong way [READER, AB ledger] | |
| 10 | Q_lat = (2/√3) m_e (lattice spacing = (√3/2) λ_C) | **chosen**: calibrated to the electron, with m_e as an input | PAPER master equation (:997) [MEASURED]. 1/α shifts ±56.5 ppb per ±0.1% in Q_lat, and by about ±5.6 ppm per ±10% [REPRODUCED] |
| 11 | Q_match = Q_lat e^{−l}, l = 1 − cR₀⁴ | **chosen** form. l = 1 was "by far the closest natural candidate" in a scanned list [READER, AB ledger, vp-efold journal :68-80] | |
| 12 | c = c₁ + δc₂ = 2.985826 | **solved from the measured value**. c_exact comes from `brentq` on CODATA (`alpha_crossover_scale.py:166-169`; `plaquette_linked_cluster.py:98-99`) [MEASURED]. The weight w = R₀²/(z(z−1)) was picked among ten models against `INV_ALPHA_CODATA = 137.035999` (`two_vertex_lce.py:49`, `:975-984`) [MEASURED]. The published c lands **0.05 ppb** from that truncation; c solving to the truncation is 2.985925 [REPRODUCED]. The May 2026 rigor investigation retired the dumbbell for a hexagon R₀⁶ term; the paper was not updated [READER, `alpha_audits.md` §3] | |
| 13 | one loop, electron only | **chosen** truncation. Two-loop vacuum polarization adds about **+254 ppb** (Källén–Sabry low-q² ratio) [DERIVED, REPRODUCED] | |

Final published value: 137.0359989935. Its residuals are −1.34 ppb against CODATA-2022, −1.55 ppb against Rb-2020
(−19σ with Morel's true 81 ppt; PAPER:1157 prints "±81 ppb", **WRONG** by ×1000 [MEASURED]) and −0.38 ppb against
Cs-2018 [REPRODUCED]. The convergence table at PAPER:635-639 prints the c = 3 row as −6.7 ppb. Against any reference it
is **+5.2 to +6.7 ppb**, so the table's sign is **WRONG** [REPRODUCED].

### 1.2 Count of choices

| Kind | Links | Count |
|---|---|---|
| proved | 3 (R₀ values) and 8 (fixed-point arithmetic); the star-graph identity inside 4 | 2 |
| imported | 2 (K = 2/π as the argument) | 1 |
| chosen or selected among alternatives | 1, 4, 5, 6, 7, 9, 10, 11, 13 | 9 |
| solved from the measured value | 12 (two back-solved pieces: c₁ form and w) | 1 |
| derived informally and correct | none of the links that move the number | 0 |

Six of these (1, 2, 4, 5, 6, 7) carry the number to 29 ppm. The 12 November synthesis counted 13 inputs; the
difference is bookkeeping, not substance.

### 1.3 What agreement survives if every back-solved or selected element is removed

None, strictly. Without z = 4 and without R₀^z as "the" coupling, the formula makes no prediction.

Granting the two most natural selections (diamond, star vertex), the surviving agreement is the skeleton:
1/R₀(2/π)⁴ = **118.32, 13.7% below 1/α** [REPRODUCED]. Two lattice measurements move even that further away:
- The 3D lattice at K = 2/π raises the vertex. With the corpus's own observable (⟨∏cos⟩), V_MC = 0.01606 gives
  1/V ≈ 62 [MEASURED].
- With the paper's observable, about 1.13 R₀⁴ gives about 105 [READER, `alpha_steelman` s7].

### 1.4 The strongest sentence about alpha that can be defended today

> The inverse fourth power of the single-bond Bessel coherence at the universal BKT stiffness, 1/R₀(2/π)⁴ = 118.32, lies
> 14% from 1/α. A dressing (π/4)^(e^{−1/2} + α/2π), whose base, exponent and Schwinger term were each selected while
> comparing with α (the published derivation of the base contains a factor-2 error), brings it to 137.0321, 28.8 ppm
> below experiment. One-loop electron vacuum polarization from a scale chosen near m_e has the right sign and size to
> absorb the rest, but the ppb digits come from a coefficient solved from α itself. This is a numerical observation, not
> a derivation, and the lattice simulations do not reproduce its inputs.

### 1.5 What would have to be derived or measured for it to become a derivation

| Item | What it is | Difficulty |
|---|---|---|
| A. An operator-level α inside the model | Name, before computing, which correlator of the model is the fine-structure constant (for example the vortex–dual-photon coupling, or a current-correlator residue) and evaluate it once by Monte Carlo on the model's actual state | Hard: weeks of theory plus a modest Monte Carlo. Decisive either way |
| B. Why a 2D renormalized stiffness enters a 3D bare-bond formula ([H-STIFF]) | Measure on the CLR-living diamond lattice whether bond ⟨cos⟩ = R₀(Υ), with Υ the helicity modulus, and whether Υ = 2/π | About a day of Monte Carlo. The existing evidence says no: the diamond lattice is disordered at 2/π |
| C. The dressing from a partition function | Derive base and exponent with one convention throughout. The consistent variance ratio already gives π/2 → 89.9, so the present dressing structure is refuted, and a new one would be needed | Hard, and possibly impossible |
| D. The matching scheme | Derive Q_lat, l and c from a lattice-to-continuum matching calculation. The corpus's own May 2026 audit found l = 1 not derivable and the ppb layer scheme-dependent [READER] | Very hard. ppb precision would need two-loop vacuum polarization and a real matching computation |
| E. A second number | Register, with a hash and a date, one more dimensionless constant built from the same ingredients with no new choices, then compare | Hours. Cheap and informative |

---

## 2. The BKT threshold

### 2.1 Does the coupling rule tune the lattice to K_BKT = 2/π? **No.**

| Run | Setup | Result | Label |
|---|---|---|---|
| `CL/out/living_vacuum_shannon.json` | 3D diamond L = 6, free Kuramoto phases, per-bond Shannon CLR, 8 seeds | final K 2.0169 on all 8 seeds, vortex fraction 0 | MEASURED |
| `living_vacuum_history.json` (standard CLR) | same, 1 seed | K crosses 2/π near step 500 as a waypoint and settles at 2.017 | READER (E2 ledger) |
| `living_vacuum_thermal.json` | same, K-dependent noise, 7 settings | only K_th = 1.0 lands near 2/π (0.615, 0.643), in a hot disordered state (cos 0.26 / 0.25, 26–27% vortex plaquettes); the other settings give 0.05–0.26 | MEASURED |
| `CL/out/stability_map_full.json` | frozen ring phases, 72 trials | convergence_rate 0.0; K_eq 3.36–4.56; `alpha_from_Keq` ≈ 0.48–0.49. The "universal attractor, 1/137.032" summary is the K_BKT-only constant, identical in every trial by construction | MEASURED |
| `CL/out/keystone2_dressed_results.json` | analytic CLR with three cliff models | `fixed_points_SOC_lambda: []`; every initial K → 0 | MEASURED |
| `CL/papers/publication/clr_bkt_soc/clr_vortex_kbulk_cert_results.json` | 2D L = 16 | control without vortex: k_bulk 2.1724; seeded vortex **with the core pinned**: 2.1613 | MEASURED |
| LT-188 bipartite R₀² CLR | analytic | K_BKT repelling, dK̇/dK = +0.117 | READER (AB, C ledgers; COHERENCE_FIRST :107-125) |

No run supports tuning to 2/π. Independently of the coupling rule, the 3D diamond lattice is not critical at 2/π
(§1.1, link 2).

### 2.2 Is K_bulk = 16/π² = 1.6211 established? **No.**

For (every one of these uses frozen, imposed chiral-ring phases, r ≈ 5.89 and a K > 0.1 readout):

| Run | Value | Size and convergence | Label |
|---|---|---|---|
| `CL/out/kbulk_at_crossing_L8.json` | 1.5971 ± 0.0091 (24 runs) | L = 8, **all `converged: false`**; readout cut chosen after the mismatch | MEASURED |
| `CL/out/lt191_k_readout_audit_rsweep_L8.json` / `_L10.json` / `_L12_r5893.json` | 1.599–1.607 / 1.627 / 1.657 | L = 8 and 10 converged, L = 12 not. Over all alive bonds the mean is 0.78–0.83 and the median 0.010–0.065 | MEASURED |
| `cos_eff_vs_L`, `cos_eff_extended` | 1.590, 1.638, 1.655, 1.67–1.68 at L = 6, 8, 10, 12 | L = 10–12 not converged; the value climbs through the target | READER (AB, E1, E2 ledgers) |
| EXP-LT-218 (`CL/experiments/fss/results/REPORT.md`) | 1.599 ± 0.004 at 600k steps | terminal token `KBULK-FSS-A-NOCONVERGE-L8`. Static per-bond fixed point on the same phases, no dynamics: κ_geom = 1.005 (L = 8), 0.996 (L = 16), 0.9955 (L = 20) | MEASURED |

Against:

| Run | Value | Label |
|---|---|---|
| Shannon CLR, LT-174 | 2.08 | READER |
| living vacuum, free phases | 2.017 | MEASURED |
| stability map | 3.4–4.6 | MEASURED |
| `clr_dynamics_diagnostic_L8.json`, 500k steps | wanders 1.63 → 1.45 → 1.51 | READER |
| `virtual_bench_s1b_joint_curves.json` | 0.8–1.1 at the susceptibility peak, 26σ from 16/π² by the file's own bootstrap | READER |

Reading:
- 1.6 is a static property of the imposed phase field plus the chosen r. The REPORT's static table reproduces it with no
  dynamics.
- The paper's algebraic route (K_bulk = 2z K_BKT/π) rests on the erroneous base π/z. With the consistent base 2π/z, the
  same algebra gives **8/π² = 0.81** [DERIVED].

### 2.3 K_cross = 8/π² = 0.8106

- **Measured**: 0.806 ± 0.01 at L = 8 [READER, `alpha_first_principles_summary.md:50` MEASURED as text]. The LT-191
  branch families at L = 8 give k_mid 0.799–0.813; at **L = 10, 0.791–0.800** (`CL/out/lt191_branch_families_all_report.txt`)
  [MEASURED]. The crossing moves away from 8/π² as L grows. The operating r* = 5.892665 is the "LT-191 calibrated
  coexistence point" (`gauge_skyrmion.py:56-57`) [MEASURED].
- **"Derived"**: LT-189's sublattice-doubling argument is dimensional (I ~ K, A ~ K) [READER]. "K_cross/K_BKT² = 2.000000
  Exact" quotes the hypothesis, not a measurement [READER, AB ledger].
- **Test**: the triangular-lattice prediction (0.405) found **no crossing** at 0.405 or 0.81
  (`CL/experiments/lattice_theory/out/triangular_kcross_mc.json`, L = 8–16: only a noise crossing at K = 0.21; the file
  notes the Bessel crossings "are not BKT physics") [MEASURED].
- **Status**: a finite-size coincidence at about 0.6% at one size, with a calibrated r, drifting away at the next size.
  Not established.

---

## 3. Vortices under the coupling rule

### 3.1 Every run with free phases and per-bond adaptive couplings

| Run | Lattice, run length | Result | Control with fixed uniform K | Label |
|---|---|---|---|---|
| **EXP-LT-195 E2** (`CL/out/coupled_vortex_skyrmion_E2_L12_s42.json`) | 3D diamond L = 12, Metropolis β = 5, adiabatic per-bond CLR, 20,000 sweeps | W = 1 to sweep 1,100; flickers (0, 2, −1, −4, 6, …); **W = 0 from 2,800 to 20,000**; verdict VORTEX_DISSIPATED | the 11-12 reproduction: fixed uniform K **keeps** it (W_local ≠ 0 in 100% of the last half, seeds 42 and 1) while the CLR loses it by 3,400 / 1,800 (`research_2026-11-12/vortex_map/e2diamond_L12_summary.txt`) | MEASURED (data and reproduction outputs) |
| **Foundation driven lattice** (`claude/driven-lattice:.../driven_lattice.py`, `.log`; 2026-09-29) | 2D L = 24, open in x, overdamped Langevin T = 0.2, CLR η = 0.5, r = 6.92, one seed | after the drive stops: CLR arm **5.3 vortices**, 4.3% bonds pruned; fixed arm **0**; two-temperature CLR 44 vortices with 25.5% pruned | **yes**, the only corpus run with this contrast. There is no "same cuts, frozen" arm | MEASURED (log and script) |
| 2D pair, 11-12 reproduction (`vortex_map/pair2d_L32_*`) | L = 32, T = 0.1, 3 seeds | annihilation at fixed K: 1,050–1,300; CLR η = 1: 700–800; η = 0.1: 3,200–3,900; **η = 0.01: 25,850–27,650**; η = 0.001: held | the CLR runs start with 9–10 core bonds already at K = 0. **Fixed K with the same holes holds 3/3 for 30,000 steps** | MEASURED (outputs opened); simulation by the 11-12 reader |
| 2D pair, `vortex_test` (L = 48, 207 simulations) | | 0/69 held where frozen K annihilates; frozen dug core holds 16/16 | | READER |
| EP lattice, `clr_only` arm (2026-09-29) | 2D L = 16, starts at a perfect vortex | fidelity 0.993 → 0.027 | no | READER (synthesis) |
| living vacuum (standard and Shannon) | 3D diamond L = 6, free Kuramoto phases | 147 initial plaquette vortices → 0 by step 1,000; Shannon 0/8 seeds keep any | no | MEASURED (Shannon), READER (history). **Missed by the 11-12 synthesis** |
| living vacuum thermal | same, strong noise | 26–34% of plaquettes vortex at the end: a thermal plasma, not a held defect | no | MEASURED |
| LT-214 thermal arms (cert file) | 2D L = 16, noise 0.3, nothing pinned | K_init 0.01: 2 vortices, 24% dead, not converged; K_init ≥ 0.05: 0 vortices | no | MEASURED |
| D7 da1 "spontaneous vortex", D8 S4 anneal, D9 LT-199 D3, diamond convergence | 3D | seeded and driven, or turbulent tangles with 71–94% of bonds dead | no | READER (`vortex_map` D6–D9) |
| `virtual_bench_s1b_joint_curves.json` | L = 2–8 noise sweep | windings proliferate as K collapses; bond death absorbing | no | READER (E2 ledger). Missed by the 11-12 synthesis |
| Frame sector: G1 (`CL/out/gauge_skyrmion_G1_L12_bginf_s42.json`) | frames free (MC), adiabatic per-bond K_F, no links | a defect with 46 dead bonds in 13 clusters persists from about sweep 1,000 to **16,300**, then heals (M 258 → 60) | no fixed-K control. The injected configuration is not a hedgehog under the code's coupling (§4.2) | MEASURED |
| Frame sector: E1, LT-192 D | as above, with the correct alignment convention | E1 dissipates at 11,750. 192D: SKYRMION_FORMED at 5,000 for seed 42 only; seed 99 and L = 8 dissipate | no | MEASURED (`coupled_vortex_skyrmion_E1_L12_s42.json`, `skyrmion_spontaneous_D_*.json`) |

**Runs with imposed, frozen, pinned or driven phases**, which cannot test holding:

| Kind | Runs |
|---|---|
| frozen | LT-103, LT-105, LT-153, LT-160, LT-169, LT-171, LT-174 ("parameter-free vortex protection" is revival of seeded dead bonds with θ frozen), LT-176, LT-177/178, LT-179/180, LT-183/184 (chiral ring, 1,084/2,048 bonds anti-aligned and permanently pruned), the whole da1/184b/LT-191 family, `kbulk_at_crossing`, `cos_eff_*`, `clr_dynamics_diagnostic`, `analytical_proof_prep`, `bipartite_*` (all bonds die), `stability_map`, `gauge_dressed_clr` (2D frozen pair), EXP-LT-218 (frozen-phase protocol), `rg_*` (thermal phases then frozen), EXP-LT-191 (frames frozen), D9 Phase 1 (vortex frozen; `CL/out/d9_kuramoto_circ_L8.log`, "evolve_phases=False") |
| pinned | the LT-214 seeded-vortex certificate: `pin_core=True` (`clr_vortex_kbulk_cert.py:230-231`, `:337-340`) [MEASURED] |
| driven | `koide_d9_protocol` (ω = atan2/2π kept on during the CLR), D9 Kuramoto bootstrap, `da1_spontaneous_vortex`, Rust genesis/hydrogen (uniform phase coupling, no CLR on the phases) |

### 3.2 Answer

- **Persistence longer than with fixed uniform couplings.** Yes, in two places:
  - the 2026-09-29 driven lattice: 5.3 vortices against 0, one seed;
  - the 12 November 2D reproductions: slow CLR gives a lifetime up to about 20× that of fixed couplings.
- **The mechanism in both** is that cut bonds pin the vortex. In the reproductions, fixed couplings with the same holes
  hold indefinitely. A fast rule (η = 1) loses the pair *faster* than fixed couplings. The driven lattice's vortex count
  tracks its pruned fraction.
- **The corpus's only clean free-phase test** (E2) shows the rule losing a vortex that fixed couplings keep.
- **The frame-sector "persistence"** (G1, E1, 192D) has no fixed-K control and goes with dead-bond clusters.
- **Topological protection** beyond what a static hole gives appears nowhere. [MEASURED and READER as marked]

---

## 4. The "topological knot"

### 4.1 What the memory most plausibly corresponds to

The best match is the LT-195 / EXP-LT-197 pair of 2026-03-03/04, read together with the "vortex protection" language of
LT-103/105/174.

**Vortex half.**
- What was written: "E2 … Survives full 20,000 sweeps … VORTEX_STABLE (π₁ protection confirmed)"
  (`CL/journal/theory/2026-03-03-lt195-coupled-vortex-skyrmion-negative-result.md:49-53`) and "(E2) Isolated vortex:
  pi_1 stable, W=+1 survives 20k sweeps" (`CL/research_registry/experiment_registry.yaml:3612`) [MEASURED].
- What the data says: the vortex is gone by sweep 2,800 (§3.1). **WRONG**.

**Knot-like half.**
- What was written: "G2 … Skyrmion survives ALL 20,000 sweeps with M_sky=330±6, ZERO DRIFT … 5.5x above noise"
  (`experiment_registry.yaml:3673-3678`); "M_skyrmion is the correct metric … M_sky ≫ 60 (thermal noise) = ALIVE" (journal
  `2026-03-04-lt195-gauge-confinement-skyrmion-stabilization.md:141`) [MEASURED].
- What it actually is: §4.5.

**"CLR holding"** comes from LT-174's title ("Parameter-Free Vortex Protection"), LT-103 ("CLR heals far field but cannot
unwrap vortex core"), and the D9 narrative: "dead-K zone at the vortex core nucleates the Skyrmion … survives alone,
thanks to gauge confinement" (C ledger, master journal :126-131) [READER].
- All of these have frozen or driven phases.
- D9 printed NO_NUCLEATION with M_sky ≈ 3, at the noise floor, on a single seed [READER, AB addendum; `vortex_map` B4].

**Other sources of the word "knot"** are essays: `papers/opus_45/coherence_origin_of_spacetime.md` "Mass as Coherence
Knot" (Dec 2025), and a reframing line in the Foundation harmonic-sector frontier [READER]. No code anywhere computes a
knot or linking invariant [READER, `vortex_map`, `vortex_math`].

### 4.2 What G2 is, as coded (`CL/experiments/lattice_theory/scripts/gauge_skyrmion.py`)

**Fields.** Site frames R ∈ SO(3), link quaternions V ∈ SU(2) with adjoint V_so3, and K_F per bond, set adiabatically
each sweep to K*(cos_dressed) (:1458-1459). The Wilson action is on hexagonal plaquettes (:738-767). Parameters:
β = 5, β_g = 2, r_F = 6, 2,000 + 20,000 sweeps, one seed (42) [MEASURED].

**The injection** (:1432-1437, :362-373). R_i ← h(r_i) R_i, with f = π(1 − r/R) and **rotation angle 2f** about r̂.
- The brief's "angle π(1 − r/kick_radius)" is the profile f, not the angle. The angle runs from 2π (identity) at the
  centre to 0 at r = R = 2.598, which is **3.0 bond lengths**.
- 82 sites receive the kick [MEASURED, REPRODUCED].

**M_skyrmion** (:328-345) is n_bonds·c(K*) − Σ_b c(K_b), where K* is the mean of the top half of alive K. It is a
**lattice-wide** sum of capital deficits against a reference drawn from the same thermal distribution, so it has a
positive thermal floor proportional to the number of bonds [MEASURED code; consequence DERIVED].

**"Core gauge flux"** (:1145-1163) is the mean of ‖V_so3 − I‖_F over bonds with |midpoint − centre| < 3. This is
gauge-variant, not a flux. The midpoint is computed without the minimum image, so 42 boundary-wrapping bonds land in the
"core": 263 bonds instead of 221 [MEASURED, REPRODUCED].

**New finding: the bond energies are inconsistent.** The einsum `'bji,bij->b'` at :785 computes **tr(R_i V R_j)/3**, not
the documented tr(R_iᵀ V R_j)/3 [REPRODUCED numerically on random matrices]. As a result:
- K_F and M_skyrmion use tr(R_A V R_B). The saved K_F equals K*(tr(R_A V R_B)/3) to 4×10⁻⁹, and differs from the
  documented convention by up to 1.64. The recorded `cos_dressed_mean` 0.9550114 is reproduced exactly [MEASURED,
  REPRODUCED].
- Frame moves at A sites use tr(R_A V R_B). Frame moves at B sites use tr(R_B Vᵀ R_A) (:833-848).
- Link moves (numba, :970-983) use tr(R_Aᵀ V R_B).
- These are three different functions. The model has no consistent Hamiltonian, Metropolis on it is not detailed
  balance for any one energy, and it has no exact local gauge symmetry [MEASURED code; DERIVED consequence].
- G1 (V = I) is consistent but uses tr(R_A R_B), which is the standard σ-model in the variables (R_Aᵀ, R_B). In those
  variables the "hedgehog" injection puts h on one sublattice and h⁻¹ on the other: a staggered misalignment, not a
  smooth texture [DERIVED].
- The same einsum pattern sits in the D9 frame Metropolis (`d9_vortex_mc_gauge.py:1077-1078`), while D9's own
  measurement uses the documented form (:306-309) [MEASURED]. Its consequence for D9 is not quantified here.

### 4.3 Gauge-invariant quantities, and whether any integer exists

Quantities that are invariant under any link transformation V → g_A V g_B⁻¹:
- plaquette and loop holonomies of V (traces, flux angles);
- Z₂ signs of plaquette traces (the centre acts trivially on frames).

In the documented model, R → gR with V → gVgᵀ, the following are also invariant:
- the dressed links U = Rᵢᵀ V Rⱼ and their traces (cos_dressed), up to a global right rotation;
- K* of those traces, and the capital deficit.

In the code as written, the frame-dependent quantities are tied to three different conventions. I report all three
(§4.5).

**Integer topological number: none is defined.** [DERIVED]
- (a) Frames transform in a representation that the gauge group acts on transitively, so unitary gauge sets R ≡ I. Any
  winding of the frames (π₃ degree, Hopf invariant of the director) is gauge-variant: a gauge transformation of any
  degree changes it.
- (b) What remains is a 3D lattice SU(2) gauge field on T³. That carries no integer charge: the instanton number needs
  4D, and the Chern–Simons number is neither an integer nor invariant under large gauge transformations. On a lattice it
  needs a smoothness condition even to be defined.
- (c) With SU(2) links there are no twisted flux sectors on T³. The only discrete invariants left are the Z₂ plaquette
  signs; all 6,912 are positive in the saved state [MEASURED].
- (d) In the documented model the injection R ← hR with V unchanged is a gauge transformation applied to the frames
  alone. The kicked state is therefore gauge-equivalent to unkicked frames with links hᵢᵀVhⱼ: a flat, zero-flux twist. It
  can relax with no topological obstruction.

### 4.4 Does the initial texture carry an integer?

As a frame field with the documented coupling, it is the standard B = 1 hedgehog (SU(2) lift q = (cos f, sin f r̂)).
- The positive-cone degree on a Delaunay tetrahedralization of the 570 sites with r < R + 2.5 is **|deg| = 1 for 5 of 5
  target points, with exactly 1 preimage each**, for both the continuous lift and a lift rebuilt from the SO(3) matrices
  [REPRODUCED].
- This holds even though the texture is lattice-scale: the neighbour rotation angle averages 63°, reaches 120°, and
  exceeds 90° on 32% of bonds [REPRODUCED].

Under the coupling the code actually used (S_A = R_Aᵀ), the same injected field gives **target-dependent counts 2, 2, 1,
1, 1 with 4–15 preimages**. There is no integer [REPRODUCED].

In G2 any such degree is gauge-variant anyway (§4.3).

### 4.5 What the saved final state is (`CL/out/gauge_skyrmion_G2_L12_bg2.0_s42_state.npz`, rerun 2026-03-21, final M identical to the 03-03 JSON)

| Quantity | Kick ball (r < 2.6, 158 bonds / 82 sites) | Bulk / null | Label |
|---|---|---|---|
| M_skyrmion | reproduced **330.31** (file 330.3152) | — | REPRODUCED |
| capital deficit inside the kick ball | **6.61** | random-centre null 7.03 ± 1.13 (z = −0.37); uniform expectation 7.48 | REPRODUCED |
| far-field deficit per bond × all 6,912 bonds | — | **327.4, i.e. 99.1% of M** | REPRODUCED |
| per-bond floor, same protocol at L = 4 (`gauge_skyrmion_G2_L4_bg2.0_s42.json`, kick dissipated by sweep 100) | — | 11.23/256 = 0.0438 per bond → 303 at L = 12 | MEASURED |
| G1 floor per bond (L = 4, L = 12) | — | 0.0081, 0.0086; G2/G1 at L = 12 = 0.0478/0.0086 = **5.5**, the registry's "5.5× above noise" | MEASURED |
| cos_dressed, code convention | 0.961 (r < 1), 0.964 (1–2), 0.954 (2–2.6) | 0.948–0.957 | REPRODUCED |
| cos_dressed, documented convention | 0.971, 0.965, 0.967 | 0.959–0.964 | REPRODUCED |
| 20 most misaligned bonds | none inside the kick ball (r = 3.1–9.7) | — | REPRODUCED |
| dead bonds | 0 | 0 | MEASURED |
| plaquette flux angle 2 arccos\|q₀\| | 0.616 | far null 0.624 ± 0.021 | REPRODUCED |
| negative plaquette traces | 0 | 0 of 6,912 | REPRODUCED |
| ‖V − I‖_F (gauge-variant) | 1.335 (r < 3, 221 bonds) | 0.409 | REPRODUCED |
| frame rotation from identity in the saved gauge (gauge-variant) | 1.43 rad | 0.14 rad | REPRODUCED |
| core frames closer to the injected hᵢ than to I | 49% | — | REPRODUCED |

Shell-by-shell against 200 random centres, one shell outside the injection region (3.5 < r < 4.5) shows z = +3.2. That
excess is +5 units, or 1.6% of M. With six shells tested this is marginal. The three shells inside the kick radius are
within 1.5σ of the null (z = −0.15, −1.46, +0.72) [REPRODUCED, `shell_z.json`].

**Reading.**
- The final state is a thermal state of the G2 parameters, uniform in every invariant measured.
- The only localized trace is gauge-variant: in the saved gauge, the frames and links near the centre stay rotated
  against each other. This is a gauge scar of where the kick was applied, and it carries no energy or flux excess.
- M_skyrmion ≈ 330 is the extensive thermal floor. The run history fits this reading: M falls from 508 at sweep 100 to
  332 by sweep 600, dead bonds go 41 → 0 by 600, and M stays flat afterwards (`gauge_skyrmion_G2_L12_bg2.0_s42.json`)
  [MEASURED].
- The injected structure therefore dissipated by about sweep 600. The file's own verdict (SKYRMION_DISSIPATED,
  `dissipation_sweep` 600) was right.
- The journal's switch to M_sky, judged against G1's floor of 60, turned a floor into a survival.
- Gauge links made the defect die about 27× faster than without them (G1: 16,300).

### 4.6 The decisive measurement, if one is wanted

1. Rerun `protocol_g2` unchanged with `kick_strength = 0` (L = 12, β = 5, β_g = 2, seeds 42, 1, 2), recording M_skyrmion
   every 100 sweeps.
   - Registered prediction: the mean over sweeps 1,000–20,000 is 330 ± 15 for seed 42, and within ±20 of the kicked run.
   - If the no-kick floor is below 300, my reading is wrong and a localized remnant exists.
2. Rerun G1 and G2 with :785 corrected to `'bji,bjk,bki->b'`-type tr(Rᵢᵀ V Rⱼ), and with the frame moves made consistent.

Cost: the original run took 349 s (`elapsed_sec`), so about 6–10 minutes per run single-threaded. Five runs fit within
an hour.

None of this can produce a topological charge (§4.3). A genuine knot needs different field content (§8, item 5).

---

## 5. The strongest case that "we were very close", and my judgment

### 5.1 Alpha, as its best advocate would put it (record-supported only)

"Take the most natural coherence quantity on the most natural lattice. That is the mean alignment of one bond at the
universal BKT stiffness, raised to the diamond coordination number. With nothing adjustable it gives 1/118.3, already
within 14% of α, while every other natural combination at that point is off by 12–34×. That residual is a 3% correction
in ln α. A power-law dressing built from the BKT exponent at one e-fold takes it to 136.99, and the self-consistency term
to 137.032, 29 ppm. The remaining 29 ppm has exactly the size and sign of electron vacuum polarization between a scale
near the electron Compton wavelength and zero momentum: at Q_lat/e it closes 95% of the gap. Even the hostile audits
agree the 29-ppm arithmetic has no fitted continuous parameter. And in the family of formulas that mirrors how it was
found, a hit this close happens about one time in seven, not one time in two."

Every factual clause there is in the record [REPRODUCED / READER for the 1-in-7].

**My judgment.** Close as a number, not close as a derivation.
- "No fitted continuous parameter" is not "no selection". Base, exponent, Schwinger placement, matching scale and c were
  each picked from alternatives while looking at α.
- The one derivation offered for the base is off by a factor of 2, and corrected it gives 89.9.
- Taking the base from the very measurement it was identified with gives 136.56, −0.35%.
- The lattice at 2/π is disordered, and its vertex moves the wrong way.
- A 29-ppm agreement is 30–3,000× tighter than the method's own error budget, which is the signature of selection.
- The distance to a derivation is not one lemma but three named items (§1.5 A, C, D), and the one cheap check (B) already
  points the wrong way.

### 5.2 The vortex, as its best advocate would put it

"The intuition was that the rule makes a home for the vortex, and it does. At every core the rule drives the twisted
bonds to zero, and the survival line c > 4/r is proved in Lean. A dead cluster is a hole, and a winding round a hole is
protected like flux in a superconducting ring. In the one corpus run with a fixed-coupling control after a drive, the CLR
kept 5.3 vortices and fixed couplings kept none. In 2D reproductions a slow CLR held a pair about 20× longer than fixed
couplings. In the frame sector, adaptive couplings kept a localized defect for 16,000 sweeps. SelfWritingRing proves that
a self-written winding is a strict capital maximum on a ring. The knot is the winding round the CLR-cut hole, and the CLR
dug the hole."

**My judgment.** No: not "very close" to the CLR holding a vortex as a topological knot.
- The cutting is real and the pinning is real, but it is vacancy pinning. Frozen holes of the same shape hold as well or
  better, and a fast rule loses the vortex faster than fixed couplings do.
- The corpus's own free-phase test (E2) lost its vortex while fixed couplings keep it.
- The "knot" that did not drift (G2) is a thermal floor in a model whose code has inconsistent energies.
- No winding round a CLR hole has ever been measured over time, and no knot or linking invariant has ever been computed.
- What is real and worth testing is narrower: whether a CLR-cut hole carries a winding (a "fluxoid") longer than a frozen
  hole would. In 3D, whether a carved tube or a stored twist can keep linked vortex loops from reconnecting. That is the
  honest form of the intuition, and it is untested.

---

## 6. Corrections to the earlier reports

### 6.1 Statements contradicted or weakened

| Where | Statement | Correction | Basis |
|---|---|---|---|
| `vortex_map.md` §2e E4s | G2 "dead frame bonds 41 → 0 by 5,100", "flat from sweep 5,100"; "G1 … M 197 → 60" | Dead bonds reach 0 at sweep 600 and M is flat from about 600–700. G1 runs 334.6 → 258 → 59.7; 197 is E1's number | MEASURED (JSON histories) |
| `vortex_map.md` E4s; synthesis §4.3(e) | "the stabilized quantity is a gauge-dressed capital deficit" | Incomplete in a way that matters: it is the extensive thermal floor (99% from the far field; the L = 4 floor per bond agrees). Nothing was stabilized, and the texture died by sweep about 600 | REPRODUCED §4.5 |
| synthesis §6 row "G2" | correction says only "verdict SKYRMION_DISSIPATED; M_sky is a capital deficit" | Add: the file's dissipation_sweep 600 is correct. The "5.5×" is the ratio of the G2 and G1 floors per bond | MEASURED |
| ADJUDICATOR_BRIEF (lead's check) | "initial texture … angle π(1 − r/kick_radius)" | the rotation angle is 2π(1 − r/R); π(1 − r/R) is the profile f (`gauge_skyrmion.py:362-373`) | MEASURED |
| ADJUDICATOR_BRIEF | "core gauge flux about 1.2 against 0.4" | that is ‖V − I‖_F, gauge-variant, with 42 wrap-around bonds in the "core". The invariant plaquette flux in the core equals the bulk (0.616 vs 0.624 ± 0.021) | MEASURED, REPRODUCED |
| AB ledger, LT-195 E2 entry, flag (a) | "E2 vortex persisted 20k sweeps while K adapted" | WRONG: the ledger relied on the journal. The JSON shows W = 0 from 2,800 | MEASURED |
| AB and C ledgers, G2 entries | "hand-placed Skyrmion persisted 20k sweeps … stabiliser is the gauge sector" | WRONG, as above | REPRODUCED |
| synthesis §2 D2 note and `alpha_audits` §0.3 | base error "kept the one that gives 137" | The synthesis's partial correction is right: the "WAIT" at `kbulk_derivation.py:472` concerns η versus 2η, while the correct value sat in the table as "Villain 1/(2K)" (`2026-03-07-exponent-derivation-dw-intensity.md:94-106`) | MEASURED |
| `COHERENCE_FIRST_FOUNDATION.md:144-147`, cited in synthesis §4.5 and the C ledger | "seeded-vortex 2D reproduction (L = 24, 20k steps): the vortex persists topologically (n_vortex = 1)" | The saved run is L = 16, 6,000 steps, with the **core pinned every substep**, and it ends with n_vortex = 3 (`clr_vortex_kbulk_cert.py:230-231, :337-340`; results JSON `main.final`) | MEASURED |
| synthesis §1 rows 26–27, §4.5 | Lean statements (SelfWritingRing, SpineGauge, CLRBondCollapse) | not checked here | READER |

### 6.2 Important items the earlier reports missed

1. The convention defect in `gauge_skyrmion.py` (three inconsistent bond energies; the injection is not a hedgehog of the
   coded coupling), and the same einsum in the D9 frame Metropolis. [MEASURED, REPRODUCED]
2. The G2 floor and the L = 4 floor-per-bond control, which settle that nothing persisted in G2. [MEASURED, REPRODUCED]
3. The free-phase, per-bond living-vacuum runs on 3D diamond: vortices are annihilated, and K → 2.017 on 8/8 seeds. These
   are absent from the synthesis's run table. [MEASURED]
4. `stability_map_full.json`: 0/72 converged, K_eq 3.4–4.6, and the "universal attractor" is a constant.
   `virtual_bench_s1b`: K at proliferation 0.8–1.1, 26σ from 16/π². [MEASURED / READER]
5. The K_cross drift with size (L = 10: 0.791–0.800). With the measured K_cross in place of 8/π², the formula gives
   136.56. [MEASURED, REPRODUCED]
6. The EXP-LT-218 static table: κ_geom ≈ 1.00 with no dynamics. The 16/π² "match" is a property of the imposed phase field
   and r. [MEASURED]
7. The sign error in PAPER's convergence table (c = 3 row). [REPRODUCED]
8. The 12 November reproductions' CLR arms start with the core bonds already cut. This is why slow CLR equals slowly
   healing holes. [MEASURED, outputs]

### 6.3 Statements the fuller reading confirms

- The skeleton 118.32; the fixed point 137.0320512 (−28.81 ppm); the factor 2 in base and 1/α = 89.90; the alternatives
  table; the c back-solves (`brentq` lines); w judged against 137.035999; Morel ×1000; two-loop +254 ppb.
  [REPRODUCED / MEASURED]
- E2 lost its vortex; the journal and registry are WRONG. [MEASURED]
- No run shows the CLR holding beyond what frozen holes do, and every hold is pinning. [MEASURED, READER]
- The driven-lattice contrast (5.3 vs 0) and its pruning. [MEASURED]
- LT-174 has frozen phases. [MEASURED via the C ledger's code check, and the synthesis]
- D9 is frozen or driven, with NO_NUCLEATION. [READER]
- No charge or knot invariant was ever computed. [READER, with my code reading of `gauge_skyrmion.py`]
- 2/π is imported; LT-214 is refuted; K_bulk ≈ 1.6 is geometry plus a chosen r. [MEASURED]
- The PAPER:470-475 "not hand-seeded" claim. [READER]

---

## 7. What is still unread

From the ledgers' closing sections (files cut short, pointers out, not found):

| Item | Why it matters | Could it change an answer? |
|---|---|---|
| `papers/current/lattice_theory/alpha_minimal_derivation.md`, `alpha_137_derivation_master.md`, `alpha_complete_derivation.md`, `da1_kbulk_bkt_theorem.md`, `k_cross_sublattice_derivation.md`, `open_derivations.md`, `emergent_clr.md`, `vortex_clr_equilibrium_theorem.md`, `spontaneous_skyrmion_genesis.md` (pointers from AB, D1, D2; partly read by the 11-12 reports) | the alpha chain's own write-ups | Unlikely. They restate a chain whose links are verified above in the paper and scripts |
| `papers/publication/coherence_lattice_alpha/{ALPHA_RIGOR_INVESTIGATION_HANDOFF, NUMEROLOGY_AUDIT, LCE_FRONTIER2_DERIVATION_NOTE, CLR_SHARP_SCALE_FRONTIER}.md`, Foundation `docs/ALPHA_2PI_ROLE_AUDIT`, `TWO_OVER_PI_FINAL_STATUS`, `ADVERSARIAL_AUDIT` (not on any 11-13 list; read by `alpha_audits`) | the program's self-audits | No: they are more critical than this report |
| journal 2026-03-12 electron-mass derivation (source of h = (√3/2)λ_C), 2026-03-11 Zeeman vertex, 2026-04-21/22 session files (NOT FOUND) | the origin of Q_lat | No: the vacuum-polarization layer is chosen and scheme-dependent either way |
| `scripts/virtual_bench.py` (the firmware-twin update rule, unread by E2) | whether K and θ co-evolve there | Unlikely: it is a noise sweep about proliferation, not a persistence test |
| `out/lt72–lt177` JSONs not opened; `out/lt183b_*` logs; `out/D5_*`, `D6_*`; `d9_state` history arrays | the g−2 and frozen-vortex families | No for §3: those phases are frozen |
| `lattice_engine/out/genesis_l48_enhanced/`, `canonical_coevolution_a9pp/training.log` (NOT FOUND) | genesis "53 particles", a9″ validation | No for §3–4: the phase coupling is uniform, with no CLR on the phases (`proton_mass.rs:8-11`, READER) |
| `coherence_capital_product_theorem.md`, about 500 unread items; the long bench files | mostly Schwinger-chain and bench | Unlikely |
| a G2 run without a kick, or more seeds, or the G3 β_g scan ("PENDING", no files) | the floor control | It would confirm §4.5. Nothing unread could create an integer charge (§4.3) |

Nothing on the unread list is likely to change §1–§4. The only answer that new data could move is §3: a fluxoid census or
a 3D hold test with a frozen-holes arm.

---

## 8. What to do next (at most five, in order of value for effort)

| # | Item | What it would settle | Cost |
|---|---|---|---|
| 1 | **Correct the record**: EXP-LT-195 E2 and EXP-LT-197/LT-195 in the registry; journals 2026-03-03 §3.2 and 2026-03-04 §3.2–§5; COHERENCE_FIRST :144-147; PAPER :208, :470-475, :635-639, :718-722, :1157. Annotate or fix `gauge_skyrmion.py:785` and `d9_vortex_mc_gauge.py:1077-1078` | stops the two false "held 20,000 sweeps" claims that most plausibly seeded the memory | hours |
| 2 | **G2 floor control**: no-kick G2 on 3 seeds, plus G1/G2 with the convention fixed, under the prediction in §4.6 | settles §4 empirically | under 1 h of compute |
| 3 | **Fluxoid census, then the 3D hold test.** For each saved state and a driven-lattice rerun that saves fields, compute the winding on cycles of the live graph round each dead cluster. If any is nonzero, run the preregistered 3D test with arms frozen, frozen + same cuts, Hebbian, CLR at several η, and bistable R₀² | whether the CLR does anything beyond vacancy pinning: the honest form of "the CLR holds the vortex" | hours for the census; about a day for the test |
| 4 | **Alpha: register a second number** from the same ingredients with no new choices (§1.5 E), or measure the paper's vertex on the CLR-living diamond lattice (§1.5 B) | whether the 29-ppm hit is more than selection | hours to a day |
| 5 | **If a knot is still wanted, choose field content that can carry one**, either (a) the director n = Re₃ with a Faddeev–Skyrme term of the stabilizing sign (Hopfions), or (b) stored twist (complex couplings) holding a linked pair of vortex loops. Prove the lattice version of the twist statements in Lean first, then preregister | whether the program can hold any integer-invariant object at all; the present frames-plus-gauge content cannot | days to weeks |

---

## Files

- This report: `/Users/parzival/workspace/foundation-runs/research_2026-11-13/ADJUDICATION.md`.
- Scratch: `/Users/parzival/workspace/foundation-runs/research_2026-11-13/adjudication_scratch/`.
  - `alpha_checks.py`, `.out`: R₀, skeleton, fixed point, alternatives, z table, equipartition check, vacuum-polarization
    ladder against five references, back-solved c, cutoff sensitivity, K_cross propagation, two-loop size.
  - `g2_state_analysis.py`, `.json`, `.out`: M reproduction and radial decomposition, three conventions, plaquettes,
    gauge-variant scar, degree of the initial texture.
  - `g2_conventions.py`, `.json`: which convention the run used; the injection under each; staggered-reading degree.
  - `shell_z.py`, `.json`: random-centre null.
  - `dl_driven_lattice.py.txt`: the driven-lattice script as read with `git show`.
- No repository was written. No git write was made. No process was signalled. `foundation-runs/d1244` was not read.
