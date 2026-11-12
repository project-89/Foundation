# Does the coupling rule hold a vortex? A small 2D test

Researcher report for the lead, 2026-11-12. Exploratory numerics plus a source trace. No repository was modified. Scripts, raw outputs and the analysis plan are in `/Users/parzival/workspace/foundation-runs/research_2026-11-12/vortex_test/`.

Evidence labels: PROVED (kernel theorem, file:line), MEASURED (corpus data file present and traced), REPRODUCED (computed by my own script in the scratch folder; for new results this means "obtained by my script, raw data saved"), DERIVED (informal mathematics), ASSERTED (stated in the corpus, no data traced), WRONG (with reason), NOT FOUND.

---

## 0. Bottom line

1. **In 2D, the live coupling rule does not hold a vortex–antivortex pair.** In 69 simulations with no prepared core, where frozen uniform couplings let the pair annihilate, no adaptive arm held the pair to the end of the run. Fast adaptation (η = 1) usually *speeds* annihilation (0.3–0.8× the frozen time at T = 0.05). Slow adaptation (η = 0.02, the corpus's coupled-dynamics rate) *slows* it at low noise (1.6–6.2×) and does nothing at T = 0.2 (0.93–1.37×). REPRODUCED (own script, 5 seeds × 2 noise levels per cell).
2. **A frozen dead core does hold the pair, and so would any frozen weak spot.** Couplings dug by the rule around a fixed pair and then frozen held the pair in 16/16 runs (the cores moved at most 2 sites). When the same rule keeps running, the pair is released: at η = 1 it annihilates as fast as with no preparation; at η = 0.02 it is delayed to t ≈ 800–1000 (7–14× frozen) and still creeps together. The hold is static pinning, the same physics as a vacancy pinning a vortex. It does not show the learning rule holding anything. REPRODUCED.
3. **The rule does not make a "knot". It cuts the core open.** Under live dynamics each core becomes two opposite dead bonds, each carrying a phase jump of about ±170–180° (a "π-slit"), in 76–95% of records. In the Shannon-only arm a line of dead bonds joins the two cores, and the pair slides along it. For a ± pair the net winding is zero, so topology never forbids annihilation; any hold would have to be energetic. REPRODUCED + DERIVED.
4. **The corpus's "dead core" and "disconnected graph" numbers come from seams in its initial phase fields, not from the vortex.** I re-derived LT-174's 108 dead bonds and λ2 ≈ 0 exactly from its initial field. 86 of the 108 dead bonds lie more than 3 spacings from either core, the field holds 8 plaquette vortices instead of 2, and all 20 bonds with the largest Fiedler sensitivity lie 7–16 spacings from the cores. A seamless field at the same positions has 8 dead bonds, all at the cores, and the graph stays connected. LT-105's diamond field gives the same picture: 29.8% of bonds have cos ≤ 0, and 516 of those 610 bonds lie more than 2.3 bond lengths from either vortex line. Numbers REPRODUCED; the topological reading is WRONG.
5. **The Fiedler (structural) term barely matters in a seamless 2D field.** The graph never disconnects (λ2 ≥ 0.034 in every full-CLR run; the uniform torus value is 0.0372). The term keeps core bonds at K ≈ 0.2–0.3 instead of 0 and slows annihilation 1.0–1.55× relative to Shannon-only, which is still at or faster than frozen. Plain Hebbian learning with the same bulk fixed point behaves like the CLR in every cell. REPRODUCED.
6. **Inside the corpus's "BKT window" (r = 4.5), noise T = 0.2 makes the Shannon-CLR lattice go extinct.** All bonds die by t ≈ 100–200 and about 780 thermal vortices appear. Hebbian survives. A harmonic self-consistency estimate predicts this (K → 0). REPRODUCED + DERIVED; consistent with the Foundation's annealed-extinction note (ASSERTED there as a Python certificate).

What this does **not** test: 3D vortex lines on the diamond lattice, where the corpus places its claim (alpha paper.tex:292; clr_bkt_soc paper.tex:561–567). It also does not test the thermal regime T ~ K, or the corpus's spontaneous-formation protocol (random phases, K0 ≪ 1). Section 8 is a preregistration draft that covers these.

---

## 1. The CLR as the corpus defines it

### 1.1 Equations

| # | Form | Where | Status |
|---|---|---|---|
| E1 | Uniform mean-field: K̇ = η R0(K) − 2λK, r = η/λ, R0 = I1/I0; equilibrium R0(K*) = 2K*/r | `papers/current/lattice_theory/bkt_clr_interplay_theorem.md:17,83-87` (LT-75, LT-60) | DERIVED in corpus |
| E2 | Per-bond Shannon channel: **K̇_ij = η[R0(K_ij) cos Δθ_ij − 2K_ij/r]** | Lean `Foundation/Rung0_Substrate/CLR.lean:37` (`clrDrift`, λ = 1/r); `clr_bkt_soc/paper.tex:131-136`; `clr_vortex_kbulk_cert.py:11-13`; `coherence_lattice_alpha/paper.tex:165` (first term) | gradient flow PROVED, `CLR.lean:43` (`clrDrift_eq_neg_grad_vonMisesPotential`, V = η[−c log I0(K) + K²/r]) |
| E2′ | Same with decay written η·2λK, λ = η/r (identical to E2 only when η = 1) | `169_shannon_clr_dynamics_verification.py:296,346` | code |
| E3 | Full ("Shannon-sensitive") CLR: **K̇_ij = E2 + η·I_phase·S_ij**, S_ij = ∂ρ/∂K_ij − ⟨∂ρ/∂K⟩ | `shannon_sensitive_clr_theorem.md:71-81,393` (LT-174); `coherence_lattice_alpha/paper.tex:162-165` | budget neutrality Σ S_ij = 0 PROVED, `Fiedler.lean:26` (`fiedler_sum_zero`) |
| E3 code | ∂ρ/∂K_ij = N_active[B_fb/|E_active| + K̄ (v2,i − v2,j)²/d_max], B_fb = λ2/d_max, I_phase = Σ K R0(K) cos Δθ0 / Σ K | `169_...py:213-218, 348-360` | code (differs from the doc's B_fb = 1 − μ2(P), `shannon_sensitive_clr_theorem.md:85-89`) |
| E4 | Transformer variant: S_ij = (v2,i − v2,j)² − mean, dK = η·coherence·gate·S, clamp 0.05 | `coherence_lattice/learning/shannon_clr.py:1-14, 98-110, 136, 180-181` | code; different normalisation, not used here |

### 1.2 Survival line

Fixed points of E2 at fixed alignment c solve K = (r c/2) R0(K). Because R0′(0) = 1/2 and R0(K)/K decreases strictly, a positive fixed point exists, and is unique, iff (r c/2) > 2, i.e. **c > 4/r**.

| Piece | Status |
|---|---|
| Existence for (r c/2) > 2 | PROVED, `ProjectedAscent.lean:252` (`scha_fixed_point_exists`) |
| Existence and uniqueness, unconditional | PROVED, `BesselTuran.lean:349` (`scha_fixed_point_existsUnique_uncond`), via `scha_sharp` at `BesselTuran.lean:316` |
| R0(K)/K strictly decreasing on (0, ∞) | PROVED, `WeylDenominator.lean:47` (`gS1_strictAnti`) |
| No positive fixed point for c ≤ 4/r | DERIVED: a one-line corollary of the line above plus R0′(0) = 1/2. No named declaration found. |
| `CLRBondCollapse.lean` / `clr_bond_survives_iff` | NOT FOUND in `foundation-lean-integrate2`, in the coherence_lattice `foundation` repo, or in any git history (`git log --all -- '*CLRBondCollapse*'` is empty). This agrees with the lead's 2026-11-07 correction note. |

Caveat that matters here: the line is a statement about a bond whose alignment c is **fixed**. Near a moving vortex, c depends on the phases, and the phases depend on K. The line alone cannot say whether a vortex persists.

### 1.3 Version implemented, and why

- **H** (Hebbian control): K̇ = η[a cos Δθ − 2K/r] with constant a = R0(K0) = 0.7242. This is E2 with R0 frozen at its bulk value. It has the same bulk fixed point K0, the same decay rate on a 90° bond, no Bessel threshold and no Fiedler term.
- **S**: E2 exactly as in Lean/cert. η factors out of the fixed point, so the survival line is cos > 4/r for every η.
- **C**: E2 + exp-169's structural term (E3-code). I_phase uses the instantaneous cos Δθ instead of the frozen cos Δθ0, because the phases here move. v2 comes from block inverse iteration (block 2, 15 CG iterations, warm start) every n_spec = max(2, round(2/η)) steps, with sensitivity EMA α = 0.2 (≈ exp-169's 0.5 K-time units). Accuracy check: the run's λ2 at t = 20 and 40 (0.03591, 0.03572) matches dense `eigh` on the saved snapshots (0.035890, 0.035717).
- K is floored at 10⁻⁶. This stands in for exp-169's K_seed = 10⁻⁸; with exact K = 0 the Shannon channel would be absorbing. Per-step |ΔK| is clipped at 0.5; the clip never fired in any run.

I chose E2/E3-code because they are what the corpus's own dynamics scripts run and what Lean formalises. E4 is a transformer adaptation with different scaling.

---

## 2. What the corpus already says about vortices under the CLR

| Claim | Where | Label and finding |
|---|---|---|
| Per-bond equilibrium kills vortex core bonds; "70% of core bonds have zero coupling"; "~31% of bonds remain below threshold no matter how large r" | `vortex_clr_equilibrium_theorem.md:81-97` (LT-105; status HYPOTHESIS, line 3; last commit fe0108f29, 2026-03-01) | Numbers REPRODUCED approximately from a verbatim port of script 108's field (29.8% with cos ≤ 0; 47.1% below 4/4.18, against the claimed 31% and 48.2%). As a property of the vortex this is **WRONG** (§3). |
| A vortex pair at r = 6 leaves 108 bonds dead, λ2 = 0, "the vortex core bonds … are the sole bridges"; Fiedler sensitivity "~10^25× bulk" | `shannon_sensitive_clr_theorem.md:18,38-49,204` (LT-174, "VERIFIED", line 3) | 108 and disconnection REPRODUCED exactly. The attribution to the core is **WRONG**: the bridges are seam bonds (§3). |
| Shannon-CLR revives dead bonds 98–100%, 6/6 gates | `shannon_sensitive_clr_theorem.md:315-359`; `169_...py:298` (phases frozen: `cos_dth0` computed once) | These results are about couplings on a **frozen** phase field. They cannot test whether a vortex persists. The 6/6 is MEASURED in the doc, but no output log was traced. |
| "The Fiedler channel saves the vortex" | `coherence_lattice_alpha/paper.tex:208-222` | In a seamless 2D field it saves some coupling, not the vortex (§5.4). REPRODUCED. |
| "Weak K → phases free to wind → bonds with large |Δθ| lose coupling → core hardens → topology locks in" (diamond, spontaneous) | `coherence_lattice_alpha/paper.tex:470-475` | ASSERTED for 3D. Not tested here. |
| In d = 2, "all point vortices annihilate within ~1000 CLR steps"; in d = 3 lines persist | `coherence_lattice_alpha/paper.tex:292`; `clr_bkt_soc/paper.tex:549-567` | ASSERTED (no 2D log traced). The corpus's own certificate data are mixed: `clr_vortex_kbulk_cert_results.json` "lt214" at K_init = 0.01 ends at 6000 steps with **2 vortices and 24% dead bonds**, `converged: false` (MEASURED). That run starts from random phases and tiny K, a regime I did not test. |
| June 2026 audit: a "seeded-vortex 2D simulation (L=24) orders to cos_bulk=0.9995 with a flat radial K-profile" | `clr_bkt_soc/paper.tex:44-46` (correction dated 2026-06-20); script `clr_vortex_kbulk_cert.py` (added 00a1a7166, 2026-07-06) | MEASURED (the saved json is L = 16, not 24). Weak evidence in either direction: (i) the radial medians count only bonds with K > 0.1, so dead bonds are excluded (`cert.py:261-268`); (ii) core phases are pinned (`pin_core`, `cert.py:186-188, 229-231`), and the docstring says pinning "keeps a single isolated vortex from annealing away"; (iii) a single vortex on a torus is topologically inconsistent. A verbatim port of its template has 30 of its 31 bonds above 90° on the box seam, and its plaquette counter sees 5 nonzero plaquettes summing to −3 because of exact-π bonds (`cert_template_check_out.txt`). REPRODUCED. |
| Learning = confinement (Thm 7.1); CLR-driven vortex annihilation (Cor 7.2) | `bkt_clr_interplay_theorem.md:523-561` | DERIVED for **uniform** K only; the paper says spatially varying K_ij is not derived (line 711). My per-bond runs agree that fast adaptation speeds annihilation, but the mechanism is different: a dead slit, not a rise in K. |
| Vortex free energy F = (πK − 2) log(R/a): confined for K > 2/π, marginal at 2/π | `VortexMarginality.lean:69,117` | PROVED as real analysis. Its identification with the CLR coupling ([H-STIFF]) is a HYPOTHESIS (file header). It says nothing on persistence under adaptation. |
| Any Lean statement on defect persistence under adaptive couplings | searched `Rung0_Substrate` (`VortexMarginality`, `CycleWinding`, `KuramotoTopologyTransport`, `Fiedler*`) | NOT FOUND |

---

## 3. Static check: the corpus's initial fields are seamed

Script `seam_check.py`, output `seam_check_results.json` / `seam_check_stdout.txt`. No dynamics.

The corpus builds vortex fields as θ = arctan2(minimum image to + core) − arctan2(minimum image to − core) (`169_...py:141-152`; `108_...py:333-369`). The minimum-image cut differs for the two cores. That leaves seam lines, where the phase jumps by up to ~180°, crossing the whole torus. In 3D (script 108) the minimum image is taken to a core **point** for a **line** defect, which seams the field throughout the volume.

| Field | Bonds with cos ≤ 4/r (r = 6) | …within 1.5 of a core | …beyond 3 | cos ≤ 0 | Plaquette vortices | Alive-graph components | Largest bond angle beyond 3 from cores |
|---|---|---|---|---|---|---|---|
| exp-169 / LT-174, L = 32 | **108** (claimed 108) | 18 | **86** | 96 | **8** | **2** | 176.5° |
| Seamless (my construction), same cores | 8 | 8 | 0 | 2 | 2 | 1 | 23.9° |

| Field | λ2 at pure-CLR K* (dead = 1e-8) | 20 most Fiedler-sensitive bonds: distance to cores | Core/bulk mean Fiedler sensitivity |
|---|---|---|---|
| exp-169 seamed | 2.5×10⁻⁹ (λ3 = 0.019) | **7–16** (all K = 1e-8: seam bonds) | 9.6 |
| Seamless | 0.077 | 0.5–4.5 (top 4 = the 4 dead core bonds) | 36 |
| Live full CLR, run 4 seed 1, t = 20 / 40 | 0.0359 / 0.0357 | mostly 0.5–3.5 | 30 / 38 |

The seams in exp-169 sit at rows 7/8 and 23/24, right next to the cores. Each core sits on the other core's minimum-image seam, which is why extra vortices appear around each core.

Script 108's diamond field (L = 8, port of `make_diamond_lattice` / `assign_vortex_phases` / normal plane): 610 of 2048 bonds (29.8%) have cos ≤ 0. Of these, 18 lie within one bond length (0.433) of a vortex line and 516 lie more than 1.0 away. The distance quantiles of these bonds match those of all bonds (median 1.67 vs 1.63), so they are spread through the volume. In a smooth texture a bond exceeds 90° only within ~0.3 of the line (DERIVED: Δθ ≈ a/ρ). Two more facts make a seamless straight line impossible in this box: the line direction e_t comes from the SVD of a band-structure Jacobian, and it is not a lattice vector, so a straight line along it cannot close periodically (DERIVED).

**Consequence.** LT-105's "irreducible topological fraction" (31%), its core and far-field dead fractions, and the v_D² "BKT window" built on them (vortex_clr_equilibrium_theorem.md:59-97; alpha paper.tex:453-466) are statistics of seams. LT-174's "structural catastrophe" (λ2 → 0) and the "10^25" Fiedler concentration are statistics of seams as well.

---

## 4. The simulation: setup and every choice (exploratory)

**Lattice and dynamics.** Periodic L × L square lattice, L = 48, phases θ[y, x]. Euler–Maruyama: θ += dt·Σ_j K_ij sin(θ_j − θ_i) + √(2T dt)·ξ, with dt = 0.05; the linear stability margin is dt·8K0 = 0.87 < 2. Couplings are updated every step from the current phases, before the phase step.

**Initial field (seamless).** I solve the lattice Poisson equation Δψ = 2πq on the dual lattice by FFT and set A = curl ψ, so each plaquette circulation is exactly 2πq and site divergence is zero. I add the uniform twist that makes every torus holonomy a multiple of 2π; for a dipole of separation d along x this is h_y = 2πd/L² = 0.0436 rad, as predicted. Then I integrate θ. + core at plaquette (24, 16), − core at (24, 32), d0 = 16. The field then relaxes for t = 1 with frozen K0 and T = 0; the winding is unchanged (cores at (16.5, 24.5) and (32.5, 24.5)). All arms start from the identical field and use the identical noise stream (common random numbers; the Fiedler start uses a separate stream).

**Parameters.** r = 6 (exp-169 primary), K0 = K*(c = 1, r) = 2.1725, survival line cos > 0.667 (|Δθ| < 48°). Additional cells at r = 4.5: K0 = 1.0210, line cos > 0.889. η ∈ {1 (exp-169 / LT-177 K-only value), 0.02}. The second value is the corpus's coupled-dynamics rate: η_K = 0.01 per CLR step of 0.5 phase-time in `clr_vortex_kbulk_cert.py:338`. Noise T ∈ {0.05, 0.2} (main) and 0.005. The corpus's coupled runs add torque noise σ·ξ per 0.1-time substep, which is effective T = 0.1σ²/2 = 0.002–0.0045 (`cert.py:227-229`). Mixed convention, the same as the corpus's coupled scripts: R0(K) is a T = 1 thermal average, while the phases are at T ≪ K.

**Arms.** F (frozen uniform K0), H, S, C as in §1.3. Pre-dug variants FD, HD, SD, CD: couplings are first evolved for t = 50 at η = 1 with the phases held fixed and no noise (the LT-105/LT-174 protocol, using rule S for FD and the arm's own rule otherwise), then the phases are released. FD keeps the dug couplings frozen; the others continue their rule at the stated η. At r = 6 the dig kills 8 bonds, the 4 bonds of each core plaquette; at r = 4.5 it kills 16.

**Measures, every 1 time unit.** Plaquette windings, + and − positions, minimum-image separation, displacement from start, K on the 4 bonds of each core plaquette, K in rings (0–1, 1–2, 2–3, 3–5, > 8) around the + core, mean K, dead fraction (K < 0.1 K0), λ2 (C arms). Snapshots of K and θ at t = 10, 20, 30, 40, 80, 160, 320, 640, 1280. Annihilation time t_a is the first record with zero vortices.

**Plan written before any adaptive L = 48 run** (`plan_before_adaptive_runs.txt`, 2026-11-12 00:54 MST): d0 = 16, T ∈ {0.05, 0.2}, seeds {1, 2}, t_run = 1500, η ∈ {1, 0.02}. Calls: HELD = survives to t_run; SLOWED = t_a > 3× frozen; SPED = t_a < frozen/1.5; else NO EFFECT. **Deviations:** runs took seconds, so I used 5 seeds (seeds 1–2 give the same calls). I added the S arm, the pre-dug arms, r = 4.5 and T = 0.005, which were not in the plan. Pre-dug, r = 4.5 and T = 0.005 runs use t_run = 600 or 1000. Run 3 is a strict subset of run 4 (seed 1 reproduced bit for bit).

**Calibration (frozen only, before adaptive arms; run 2).** At T = 0 and d0 = 16 the frozen pair is lattice (Peierls–Nabarro) pinned to t = 1000. At T = 0.05/0.2 it annihilates at 131/65 (seed 1). At d0 = 8 annihilation is too fast (11–13), leaving no time for adaptation. Hence d0 = 16.

**Runs.** I read "at most 12 runs, each under 3 minutes" as 12 script executions, each under 3 minutes. Together they contain 207 short simulations; the longest execution took 2 min 9 s, and total CPU was about 7 minutes. If the lead meant 12 simulations, this exceeded it; every simulation is listed.

| Run | Content | Wall |
|---|---|---|
| 01 | smoke, L = 24, d0 = 6, T = 0.1, η = 1, F/H/S/C, seed 1, t = 40 | 2 s |
| 02 | frozen calibration, d0 ∈ {8, 12, 16} × T ∈ {0, .05, .1, .2, .4}, seed 1 | 3 s |
| 03 | η = 1, T = .05, seed 1, F/H/S/C (subset of 04) | 5 s |
| 04 | η = 1, T = .05, seeds 1–5, F/H/S/C, t_run 1500 | 25 s |
| 05 | η = 1, T = .2, seeds 1–5, F/H/S/C | 27 s |
| 06 | η = .02, T = .05, seeds 1–5, H/S/C | 49 s |
| 07 | η = .02, T = .2, seeds 1–5, H/S/C | 14 s |
| 08 | η = 1, T = .05, seeds 1–5, C (regression vs 04: identical) + FD/HD/SD/CD, t_run 600 | 58 s |
| 09 | η = 1, T = .2, seeds 1–5, FD/HD/SD/CD, t_run 600 | 40 s |
| 10 | η = .02, T ∈ {.05, .2}, seeds 1–3, HD/SD/CD, t_run 1000 | 129 s |
| 11 | r = 4.5, η = 1, T ∈ {.05, .2}, seeds 1–3, F/H/S/FD/SD, t_run 600 | 59 s |
| 12 | T = .005, seeds 1–3: η = 1 F/H/S/C; η = .02 H/S/C, t_run 600 | 54 s |

Static analysis scripts (no dynamics): `seam_check.py`, `fiedler_check.py`, `core_check.py`, `cert_template_check.py`, `analyze.py`.

---

## 5. Results (all REPRODUCED by `vsim.py`; tables from `analyze_out.txt`)

### 5.1 Annihilation times, no pre-dig, r = 6, L = 48, d0 = 16

Frozen uniform t_a, seeds 1–5: **T = .05: 131, 86, 116, 96, 97. T = .2: 65, 71, 67, 65, 87. T = .005: pinned in 3/3 (separation 16 at t = 600).**

| η | T | H | S | C | Ratio to frozen | Call |
|---|---|---|---|---|---|---|
| 1 | .05 | 46, 44, 45, 49, 49 | 42, 44, 45, 49, 47 | 53, 55, 65, 73, 50 | 0.32–0.76 | SPED (14/15; C seed 4 0.76) |
| 1 | .2 | 51, 40, 80, 65, **746** | 43, 39, 49, 60, 53 | 55, 52, 65, 93, 53 | 0.55–1.43 (H seed 5 8.6) | SPED or NO EFFECT; one Hebbian outlier |
| 1 | .005 | 44, 44, 44 | 43, 44, 44 | 55, 57, 61 | frozen pinned | adaptation **releases** a lattice-pinned pair |
| .02 | .05 | 587, 144, 442, 594, 392 | 590, 136, 441, 577, 363 | 559, 135, 431, 551, 341 | 1.6–6.2 | SLOWED 4/5 per arm, seed 2 NO EFFECT |
| .02 | .2 | 89, 69, 73, 86, 81 | 89, 69, 73, 89, 81 | 90, 69, 73, 89, 81 | 0.93–1.37 | NO EFFECT 5/5 |
| .02 | .005 | alive at 600, sep 7, 7, 7 | alive, sep 8, 7, 8 | alive, sep 6; 585; 6 | frozen stays at 16 | creeps together (16 → 6–8); frozen does not move |

**HELD (no pre-dig, frozen annihilates): 0 of 69 adaptive simulations** (30 at η = 1, 30 at η = 0.02, 9 at r = 4.5). H ≈ S ≈ C within a few time units at η = 0.02. At η = 1, C/S = 1.0–1.55.

### 5.2 The Hebbian outlier: holding by orientation, not by a knot

In H, seed 5, T = 0.2, the pair stayed at separation 16 for ~580 time units while both cores slid sideways, along y, by up to 5 sites. Both core plaquettes had their **x-bonds** dead (the slit oriented across the axis), so motion along y cost nothing and motion along x did. At t ≈ 580 the + core's slit re-oriented (its y-bonds died) and the pair annihilated within ~160 time units (t_a = 746). This happened once in 30 runs at η = 1, and in the Hebbian arm. It is a hold by slit orientation, and it is not specific to the CLR.

### 5.3 Pre-dug cores: static pinning vs live release

| η | T | FD (dug, then frozen) | HD | SD | CD |
|---|---|---|---|---|---|
| 1 | .05 | **held 5/5** to 600 (+ core never moved; sep 15–16) | 45–55 | 40–48 | 61–76 |
| 1 | .2 | **held 5/5** (sep 14–16, max displacement ≤ 2) | 39–133 | 38–53 | 54–83 |
| .02 | .05 | (as above) | 970, 904, 889 | 953, 881, 861 | alive at 1000 ×3, sep 8–11 |
| .02 | .2 | (as above) | 922, 819, 810 | 922, 819, 806 | alive (sep 11), 940, 936 |
| 1, r = 4.5 | .05 / .2 | **held 6/6** | — | 51, 45, 51 / extinct | — |

A frozen dead core (4 dead bonds) holds the pair. The live rule moves the hole with the vortex: at η = 1 a pre-dug pair annihilates as fast as an undug one. Slow plasticity delays release by about 10× but does not prevent it.

### 5.4 Core structure under live dynamics (records with one ± pair, t ≥ 10)

| Run / arm | P(0, 1, 2, 3, 4 core bonds dead) | Slit along axis / across | Mean min core K |
|---|---|---|---|
| η 1, T .05, H | 0, .01, **.95**, .04, 0 | .92 / 0 | 0.000 |
| η 1, T .05, S | 0, .01, **.76**, .21, .02 | .73 / 0 | 0.002 |
| η 1, T .05, C | **.52**, .06, .33, .09, 0 | .08 / .19 | **0.17** |
| η 1, T .2, H (dominated by seed 5) | 0, .02, .97, .01, 0 | .20 / .73 | 0.000 |
| FD (frozen dug) | 0, 0, 0, 0, **1.0** | — | 0 |
| η .02, T .05, S | .49, .35, .16, 0, 0 | .16 / 0 | 0.48 |

Snapshots (`core_check_out.txt`, run 4 seed 1) show that the dead bonds carry the winding. In S at t = 20, the + core's dead bonds carry −177° and +168° while its live bonds carry +5° and −10°; the H and S cores look the same. At t = 40 in S, the y-bonds along row 24 have K ≤ 0.22 (≈ 0.1 K0) from x = 17 to x = 33, and below 0.01 on most of that stretch: a dead string joining the two cores, laid down along their paths. When the cores are close, the bonds between them die ahead of them. At the midpoint, Δθ ≈ 4/d (DERIVED), which falls below the survival line when d < 4.8 at r = 6. This matches the observed final run-in: separation 9 → 1–3 within 5 time units. In C, the core bonds sit at 0.2–0.3 with Δθ of 120–180°, which is the Fiedler push at work.

My working explanation of the speed-up (ASSERTED by me, not tested by a dedicated control): crossing a dead bond costs nothing; the slit lines up with the pair axis; and at η = 1 the leading bond dies in about r/(2η) ≈ 3 time units, faster than the frozen hop time.

### 5.5 Fiedler channel

- λ2 in every C and CD run: start 0.0372 (uniform), minimum 0.0338–0.0368 (`analyze_out.txt`). The graph never disconnects, and the "bridge" regime of LT-174 never occurs.
- Fiedler sensitivity concentrates on the core 30–38× (exact eigensolver on snapshots). That is enough to hold core bonds at ~0.2–0.3, roughly a tenth of bulk. After annihilation C leaves no dead bonds, while S leaves a scar: 17–21 bonds at the 10⁻⁶ floor, which revive only after about ln(10⁶)/(η(1/2 − 1/3)) ≈ 80 time units at c ≈ 1.

### 5.6 r = 4.5 extinction

With T = 0.2 and S/SD at r = 4.5, mean K fell 1.02 → 0.73 (t = 20) → 0.42 (t = 60) → 0.04 (t = 100) → 0 (t = 200). The vortex count rose 4 → 40 → 628 → ~780 (all 3 seeds). Hebbian stayed at K ≈ 0.955. A harmonic estimate (⟨cos⟩ ≈ exp(−T/4K), iterated with the fixed point) gives K → 0 at (r, T) = (4.5, 0.2). It gives survival in every other cell used: 0.957 at (4.5, .05), and 2.08–2.17 at r = 6 (DERIVED). This matches the Foundation's note that the fully annealed single-bond CLR has no positive fixed point for r < 8.2023 (`ThermalJointCoherenceAscent.lean`, doc lines 52–55; a Python certificate, ASSERTED). The corpus places the electron in the BKT window 4.18 < r < 5.38 (alpha paper.tex:477-489). There, modest noise kills the Shannon-CLR lattice outright.

---

## 6. Answers to the questions asked

- **Pin, slow or speed?** No pinning by the live rule in any cell where frozen couplings allow annihilation. Fast adaptation speeds annihilation (robust at T = 0.05: 14/15 SPED; mixed at T = 0.2). Slow adaptation slows it at T = 0.05 (12/15 SLOWED, 1.6–6.2×) and has no effect at T = 0.2 (15/15). At corpus-like noise (T = 0.005) frozen couplings hold the pair by lattice pinning, and adaptation releases it, quickly at η = 1 and by creep at η = 0.02.
- **Robustness.** The direction of the effect is stable across seeds within each (η, T) cell. Its sign flips with η: the rate of the rule relative to vortex hopping decides it. One rare orientation hold appeared in the Hebbian arm.
- **What the cores' couplings do.** Live: two opposite dead bonds carrying ≈ π (a slit), occasionally three or four; a dead trail in S; held at 0.2–0.3 in C. Dug with frozen phases: all four core bonds dead, the "dead core" of the corpus, which only exists as a static object. The corpus's larger dead regions are seams (§3).
- **Is the CLR "holding the vortex as a topological knot"?** Not in 2D. A ± pair carries zero net winding, so topology never protects it against annihilation (DERIVED). The only holds seen are energetic: a frozen hole (16/16), a hole aging under slow plasticity (delayed, then released), and one orientation episode. All three also occur with plain Hebbian learning. The 3D line case, where the corpus actually places its claim, remains open. Antiparallel lines in a periodic box also carry zero net winding, so the same argument applies there and topology alone will not protect them either (DERIVED).

## 7. Limits of this test

2D square lattice only; one L (48), one separation (16), one pair. Two values of r, two of η, three of T. 3–5 seeds per cell, with t_a recorded at 1-time-unit resolution. Mixed temperature convention (as in the corpus's coupled scripts); the thermal regime T ~ K, where a single pair is not a well-defined object, is untested. The Fiedler vector is inexact (checked against the exact λ2 on two snapshots). The K floor of 10⁻⁶ sets how long the scar persists (logarithmically). The pre-dig used t_dig = 50 at η = 1 for every arm. No dt-halving check was run. The speed-up mechanism in §5.4 is an observed description, not a tested model.

---

## 8. PREREGISTRATION DRAFT — "Does the coupling rule hold a phase vortex?"

**Question.** In XY-phase lattices whose bond couplings learn by the CLR (E2, E3), does a vortex–antivortex pair, or a pair of antiparallel vortex lines, survive far longer than with frozen couplings, in regimes where frozen couplings let it annihilate? The test must start from seamless fields with no couplings prepared around a fixed defect. A second question: is any such effect specific to the CLR, i.e. does it beat matched Hebbian learning?

**Systems.**
- **A (primary, 2D):** periodic square lattice, L ∈ {48, 96}; seamless pair (Poisson + twist construction, `common.seamless_pair`), d0 ∈ {12, 24} along x, d0 ≤ L/4. Overdamped Langevin, dt = 0.05, with a dt = 0.025 check in one cell. r ∈ {6, 8}; r = 4.5 only for cells where the frozen-K0 bulk CLR survives (extinction check first).
- **B (3D, the corpus's claim):** periodic simple-cubic L³, L = 32. (i) Two antiparallel straight lines along z, built by extruding the 2D seamless pair. (ii) A vortex ring of radius 8 built from a seamless 3D construction (Biot–Savart phase plus periodic correction, verified by plaquette windings). If a lattice-commensurate seamless construction exists for the diamond lattice, the same arms run there.
- **C (corpus protocol):** random phases, K0 ∈ {0.01, 0.1}, the corpus's coupled step (η_K per CLR step, 5 phase substeps of 0.1, noise σ ∈ {0.2, 0.3}). 2D L = 32 and diamond L = 8. Vortex density and line length are counted with plaquette or ring windings.

**Arms (common random numbers per seed).** F (frozen uniform K0); FD (frozen at the S-dug profile: static-pinning control); H (Hebbian, a = R0(K0)); S (Shannon CLR); C (full CLR, exp-169 structural term; v2 from an exact or convergence-checked eigensolver every n_spec, EMA as exp-169). Secondary: HD, SD, CD. For System C, add F_match: a frozen uniform K equal to the CLR run's mean K at each time.

**Factors.** η ∈ {0.003, 0.01, 0.03, 0.1, 0.3, 1}. T per (r, L, d0), chosen on dev seeds from F alone: T_lo such that the median frozen t_F ∈ [100, 500], and T_hi such that t_F ∈ [20, 100]. Cells where F does not annihilate within the cap are reported separately as "frozen pinned".

**Seeds.** Dev 1–10, used only for calibration and code checks. Fresh 101–120 for the claim. Replication 201–220, required for any positive claim.

**Order.** For each cell, run F on fresh seeds, fix t_max = 20 × median t_F, then run the other arms. Write the judge before reading any non-F arm.

**Code gates (before any fresh run).** Exactly 2 plaquette vortices (2D), or the expected ring and line windings, at t = 0. No bond above 60° beyond distance 2 from a core. R0 error below 1e-12. Bit-identical regression on one dev cell. λ2 within 1% of dense eigh on two snapshots. dt-halving changes median t_F by less than 15%.

**Measures.** M1 t_a, right-censored at t_max. M2 hold fraction at t_max. M3 separation, displacement, transverse excursion. M4 core structure: number of dead bonds, Δθ on them, slit orientation. M5 λ2 and core/bulk Fiedler concentration. M6 extinction flag (mean K < 0.1 K0 at any time; such a cell is reported EXTINCT, never "held"). M7 nucleation flag (more than 2 vortices, or extra line length above 5%).

**Lines (fixed in advance).**
- **L1 — the rule holds a defect:** in at least one cell where F annihilates, the no-dig arm C has hold fraction ≥ 16/20, with no extinction or nucleation flag. The same holds for L = 96 or d0 = 24 at that (η, T, r), and it replicates on seeds 201–220.
- **L2 — CLR-specific:** in the L1 cell, H holds ≤ 6/20 and median t_a(C)/t_a(H) ≥ 5, with a log-rank p < 0.01 after Bonferroni correction over the cells tested.
- **L3 — live, not prepared:** only no-dig arms can meet L1. A hold by FD, CD, SD or HD is reported as "static persistence of a prepared hole".
- **L4 — does not hold:** in every cell where F annihilates, C's hold fraction ≤ 2/20 and median t_a(C) ≤ 3 t_F.
- **L5 — slows:** any cell with median t_a(C) > 3 t_F but below the L1 threshold is reported as "slows, does not hold", with the hazard ratio.
- **L6 — corpus protocol (System C):** "lock-in" means the vortex density or line length at the end of the run is ≥ 5× that of F_match and is stable over the last third of the run. Freezing the final K field and continuing the phases must not let the defects annihilate; otherwise the lock-in is attributed to static pinning by the dead network, the same class as FD.

**Expectations (from this study).** In 2D: L4 or L5 in every cell (η ≥ 0.3 speeds; η ≤ 0.03 slows at T_lo; no effect at T_hi); FD holds everywhere; H ≈ S ≈ C at small η; extinction at r = 4.5 for T_hi. In 3D: no expectation from data; by D1 topology gives no protection to antiparallel lines or rings. System C: lock-in is possible at K0 = 0.01, as in the corpus's own json (2 vortices, 24% dead, not converged), and the F_match plus frozen-final-K controls decide whether it is static pinning.

**What the results would mean.** "The CLR holds a vortex" = L1 ∧ L3 (add L2 for "specifically the CLR"). "The CLR does not hold a vortex" = L4 in every cell of Systems A and B. Holds seen only in FD, in dug arms or in System C's frozen-final-K control mean that a dead core is a static pinning centre. Any frozen weak spot does that, so it is not evidence for the learning rule.

**Compute.** System A at L = 96 costs about 4× L = 48 per step; the C arms dominate. System B at L = 32 costs about 15× System A's L = 48. Run cells as single-thread, niced, detached jobs, at most 8 concurrent.

---

## 9. Files (all in `/Users/parzival/workspace/foundation-runs/research_2026-11-12/vortex_test/`)

- `common.py`: R0 continued fraction, windings, seamless pair, verbatim port of exp-169's field, union-find.
- `vsim.py`: the simulation (current). `vsim_v1_runs03-07.py`: the version used for runs 3–7; the run 8 regression reproduced run 4 bit for bit.
- `calib.py`, `run12.py`: drivers. `plan_before_adaptive_runs.txt`: the plan.
- `seam_check.py` / `seam_check_results.json`, `fiedler_check.py` / `fiedler_check_results.json`, `core_check.py` / `core_check_out.txt`, `cert_template_check.py` / `cert_template_check_out.txt`, `analyze.py` / `analyze_out.txt`.
- Raw results: `res_run01…12*.json`, stdout `run01…12*.txt`, K/θ snapshots `snap_*.npz`.
