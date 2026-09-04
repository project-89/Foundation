# BULK_ALIGNMENT — measuring the c that every r formula assumes

- Workstream `align`, 2026-09-04. Acting on `R_SELECTION_AUDIT.md` §3 and recommendation 2 ("make the alignment c an observable, not an assumption"). DEVELOPMENT tier; no rung, claim or packet credit; descriptive only, no preregistered token.
- Object: the frozen EXP-LT-218 rig, `kbulk_fss.py` sha256 `b5ed85f59d96…` (matches `FREEZE.json` `KBULK-FSS v4.1 freeze 2026-09-03`: yes). No frozen file was edited; the tool is new, at `experiments/fss/tools/bulk_alignment.py`.
- Cells: L=8, r=5.893, seeds [1, 2, 3, 4, 5, 6, 7, 8], init `vortex`, legacy 100k mode, one fresh process per seed, 8 in parallel — the cold Arm A object of the readout — plus one 600k verdict-mode rerun of seed 1.
- Method: the frozen driver's own `run_protocol` is called unmodified; the two pure post-processing entry points it resolves through module globals (`static_summary`, `decompose`) are temporarily wrapped by pass-throughs that return the originals' results unchanged and keep the arrays flowing through them (`cos_dth0` on `theta_chiral`, `K_eq`, `K_geom`). Stages 0a/0b are the reference's VERBATIM `mod.equilibrate_clr` calls; stage 0c is the rig's `equilibrate_clr_logged`; the numeric path is untouched.

**Answer.** The bulk alignment is **c = 0.9511 ± 0.0004** (mean cos Δθ over `B_dyn`; coupling-weighted 0.9596). Of the five candidates in `R_SELECTION_AUDIT.md` §3 it is within 5 % of c = 1 and a factor 1.4–10 away from every annealed one. Fed back through r = 2K/(c·R₀(K)) it gives r = 5.424 at the protocol's own K_bulk and 4.415 at K\* = K_BKT — neither is the operating r = 5.893. §7 reads this out.

## 1. Identity gate

Each re-run is compared with its stored counterpart `experiments/fss/results/runs/anchor_cold_L8_r5.893_s{seed}_vortex.json`. Floats are compared as IEEE-754 bytes (`struct.pack('<d', x).hex()`), not by tolerance.

| seed | k_bulk_mean (re-run = stored) | bits | n_alive | n_bulk | k_eq sha256 | all 9 checks |
|---|---|---|---|---|---|---|
| 1 | 1.6000003214140257 | `f000e1ef9999f93f` ≠ `81b2b455126ff93f` | 804 ≠ 811 | 374 ≠ 380 | MISMATCH | FAIL |
| 2 | 1.5992950715813272 | `5088d16db696f93f` = `5088d16db696f93f` | 811 = 811 | 371 = 371 | match | PASS |
| 3 | 1.6098535304191954 | `660288c6f5c1f93f` = `660288c6f5c1f93f` | 794 = 794 | 372 = 372 | match | PASS |
| 4 | 1.5946437445403887 | `b326b928a983f93f` = `b326b928a983f93f` | 803 = 803 | 375 = 375 | match | PASS |
| 5 | 1.603901474209436 | `7dc59b9794a9f93f` = `7dc59b9794a9f93f` | 798 = 798 | 374 = 374 | match | PASS |
| 6 | 1.5899872679199152 | `db5b4c7d9670f93f` = `db5b4c7d9670f93f` | 801 = 801 | 377 = 377 | match | PASS |
| 7 | 1.6072061271513536 | `eebba0c51db7f93f` = `eebba0c51db7f93f` | 798 = 798 | 372 = 372 | match | PASS |
| 8 | 1.5760850963502206 | `66988801a537f93f` = `66988801a537f93f` | 811 = 811 | 380 = 380 | match | PASS |

**Gate: PASS 7/8 — seed(s) [1] do NOT reproduce the stored run.** Per the brief, this is reported rather than worked around; no seed was re-rolled and no stored file was touched.

### 1a. The seed-1 mismatch is the frozen protocol's, not the tool's

Two things localise it. First, the divergence is already present at the **end of stage 0b** — the 30 adiabatic birth steps, which are the reference's VERBATIM `mod.equilibrate_clr` calls and which this tool does not touch at all (the capture wrappers sit on `static_summary` / `decompose`, called only after stage 0c finishes). Stage 0a is identical (`K_mean = 1.80739` in every run of every seed); the stored seed-1 run ends stage 0b with `n_alive = 805`, this tool's re-run with 803.

Second, the frozen driver was then run **on its own CLI, with this tool entirely out of the loop**, exactly as the anchor stage invoked it (`kbulk_fss.py --L 8 --seed S --r 5.893 --arm A --init vortex --legacy`), in independent fresh processes:

| seed | stored anchor_cold | frozen-driver CLI reps (fresh processes) | this tool | distinct values | reproducible |
|---|---|---|---|---|---|
| 1 | 1.5896170948 | 1.5904134207, 1.5888656672 | 1.6000003214 | 4 | **no** |
| 2 | 1.5992950716 | 1.5992950716 | 1.5992950716 | 1 | yes |

Seed 2 returns one value in every channel — stored file, frozen CLI, this tool — bit-for-bit. Seed 1 returns a different `k_bulk_mean` on essentially every fresh process, including two runs of the untouched frozen CLI that differ from the stored file *and from each other*. So the object that fails to reproduce is the protocol, for this seed.

### 1b. The mechanism, isolated

`sparse_laplacian_and_fiedler` in `184b_lt183_vortex_ring_g2_convergence.py` has two branches that build the Fiedler vector from `np.random.randn` — the **process-global, unseeded** numpy RandomState, not the run's own `default_rng(seed)`: line 347 (the live graph is entirely dead) and line 418 (**both** `eigsh` attempts raised, so the routine gives up and returns `lambda_2 = 0.0` with a random vector). That vector goes straight into `fiedler_sens = (v_2[ei] - v_2[ej])**2` and hence into the structural term of `shannon_clr_Kdot` for the next `spec_interval` steps, and into the EMA thereafter. One draw is enough to fork the trajectory.

`bulk_alignment.py --rng-probe` runs stages 0a and 0b with `np.random.randn` wrapped in a pass-through counter, optionally after seeding the global RandomState:

| probe | seed | global RandomState | `np.random.randn` draws (0a / 0b) | n_alive after 0b | K-after-0b sha256 |
|---|---|---|---|---|---|
| `probe_s1_fixedrng_a` | 1 | seeded (20260904) | 0 / 1 | 793 | `158716a9b2e120f4…` |
| `probe_s1_fixedrng_b` | 1 | seeded (20260904) | 0 / 1 | 793 | `158716a9b2e120f4…` |
| `probe_s1_freerng` | 1 | left unseeded | 0 / 1 | 802 | `47cbb2f135901c09…` |
| `probe_s2_freerng` | 2 | left unseeded | 0 / 0 | 796 | `4d96581dfc6bad0a…` |
| `probe_s3_freerng` | 3 | left unseeded | 0 / 0 | 804 | `6406ec4b47c5d498…` |

The reading is unambiguous. Seed 1 takes that draw exactly once during the birth stage; seed 2 and seed 3 never take it. With the global RandomState seeded, two independent fresh processes of seed 1 return the **same** post-0b state, sha256 for sha256. With it left unseeded — which is how the rig runs — seed 1 returns a different one. Seeds 2 and 3 reproduce their stored `stage0b_n_alive` (796 and 804) with no draw at all. Since stage 0b keeps ~800 bonds alive, the branch being taken is line 418: a genuine double `eigsh` failure, silently swallowed by `except Exception`.

Two consequences worth recording separately from the alignment question:

1. The failure is invisible to the rig's own instrumentation. Line 418 returns `lambda_2 = 0.0`, so the driver's Fiedler shim counts it in `lambda2_zero_calls` — the same counter as the benign disconnected-graph fallback. The readout's "the Fiedler channel is the disconnected-graph fallback for 99.99 % of calls" therefore folds an unknown number of solver failures into that 99.99 %, and no existing artifact distinguishes them. A counter that separates 184b:362 from 184b:418 would say how often this happens across the 69 stored runs.
2. The identity stage of EXP-LT-218 (seed 42, three fresh-process reps, sigma_rep = 0, identical K_eq sha256) therefore establishes reproducibility for **that seed**, not for the protocol: seed 42 cannot be taking the draw, since a draw would have split those three reps the way it splits seed 1's. The anchor object is bit-reproducible for 7 of the 8 cold Arm A seeds and not for the eighth, and nothing in the frozen rig would have surfaced that.

The one-line fix, if the rig is ever unfrozen, is to give those two branches a seeded generator (or `eigsh` an explicit `v0`); the physics intent — a fallback direction when the spectral channel is unavailable — is unchanged by making the draw reproducible.

Consequence for this report: seed 1 is retained, labelled, and reported, but the pooled alignment statistics are given twice — over all 8 cells and over the 7 gate-passing cells — so the reader can see that the conclusion does not depend on it. It does not: the two pooled c_mean values differ in the fourth decimal.

This is a rig finding independent of the alignment question and is worth its own line in the EXP-LT-218 record: the anchor object is not bit-reproducible for every seed, so any future identity gate on this protocol should be stated per seed, or the Fiedler call should be given a fixed `v0`.

The 600k verdict-mode rerun (seed 1) has no stored counterpart and carries no gate; it is reported for comparison only.

## 2. The measured alignment

`c` is `cos Δθ` on the frozen chiral phase field `theta_chiral` (the stage-0c cosines), averaged over the dynamic bulk set `B_dyn = {K_eq > 0.1}` — the bonds whose mean *is* `K_bulk`. Per seed (⚠ marks the cell that fails the identity gate, §1a):

| seed | n_bulk | K_bulk | c_mean | c_K-weighted | c_median | c_5% | c_95% | r(c_mean) | r_i median | r_i 5% | r_i 95% |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 ⚠ | 374 | 1.6000 | 0.9512 | 0.9592 | 0.9622 | 0.8659 | 1.0000 | 5.427 | 5.481 | 5.283 | 5.517 |
| 2 | 371 | 1.5993 | 0.9512 | 0.9599 | 0.9645 | 0.8673 | 1.0000 | 5.426 | 5.481 | 5.288 | 5.515 |
| 3 | 372 | 1.6099 | 0.9524 | 0.9600 | 0.9645 | 0.8673 | 1.0000 | 5.434 | 5.485 | 5.293 | 5.518 |
| 4 | 375 | 1.5946 | 0.9504 | 0.9591 | 0.9622 | 0.8659 | 1.0000 | 5.424 | 5.483 | 5.288 | 5.518 |
| 5 | 374 | 1.6039 | 0.9522 | 0.9598 | 0.9645 | 0.8673 | 1.0000 | 5.427 | 5.481 | 5.284 | 5.514 |
| 6 | 377 | 1.5900 | 0.9505 | 0.9595 | 0.9622 | 0.8659 | 1.0000 | 5.417 | 5.482 | 5.287 | 5.518 |
| 7 | 372 | 1.6072 | 0.9519 | 0.9600 | 0.9645 | 0.8673 | 1.0000 | 5.433 | 5.485 | 5.295 | 5.518 |
| 8 | 380 | 1.5761 | 0.9490 | 0.9597 | 0.9622 | 0.8615 | 1.0000 | 5.406 | 5.478 | 5.280 | 5.514 |
| **gate-passing only (7) ± SEM** | 374.4 | 1.5973 ± 0.0044 | **0.9511 ± 0.0005** | 0.9597 | 0.9635 | 0.8661 | 1.0000 | **5.424 ± 0.004** | 5.482 | 5.288 | 5.517 |
| **all 8, mean ± SEM** | 374.4 | 1.5976 ± 0.0038 | **0.9511 ± 0.0004** | 0.9596 ± 0.0001 | 0.9633 | 0.8661 | 1.0000 | **5.424 ± 0.003** | 5.482 ± 0.001 | 5.287 | 5.517 |

- `r(c_mean) = 2 K_bulk / (c_mean · R₀(K_bulk))` with K_bulk the run's own `k_bulk_mean`; R₀(K) = I₁/I₀ via `scipy.special.i1e/i0e`. At the pooled K_bulk = 1.597622, R₀(K_bulk) = 0.619355.
- `r_i = 2 K_eq_i / (cos_i · R₀(K_eq_i))` per bond, on the 374.4-bond bulk set restricted to cos_i > 4/r = 0.6788 (below that the static CLR fixed point does not exist and the ratio is undefined). In these cells the restriction removes nothing — every bulk bond is above the threshold (0 excluded across all 8 cells).
- The alignment the operating r would need at the measured K_bulk: `c_needed = 2 K_bulk / (r · R₀(K_bulk))` = **0.8754 ± 0.0009**.

## 3. The same on the static set

`B_geom = {K_geom > 0.1}` with `K_geom_ij = mod.solve_clr(cos_ij, r)` — the per-bond static fixed point on the same cos array, the run's own geometric baseline.

| seed | n_geom | K_geom_bulk | c_mean | c_K-weighted | r(c_mean) | r_i median | max_i \|r_i − r\| |
|---|---|---|---|---|---|---|---|
| 1 | 554 | 1.6290 | 0.8941 | 0.9218 | 5.817 | 5.893000 | 1.24e-14 |
| 2 | 554 | 1.6290 | 0.8941 | 0.9218 | 5.817 | 5.893000 | 1.24e-14 |
| 3 | 554 | 1.6290 | 0.8941 | 0.9218 | 5.817 | 5.893000 | 1.24e-14 |
| 4 | 554 | 1.6290 | 0.8941 | 0.9218 | 5.817 | 5.893000 | 1.24e-14 |
| 5 | 554 | 1.6290 | 0.8941 | 0.9218 | 5.817 | 5.893000 | 1.24e-14 |
| 6 | 554 | 1.6290 | 0.8941 | 0.9218 | 5.817 | 5.893000 | 1.24e-14 |
| 7 | 554 | 1.6290 | 0.8941 | 0.9218 | 5.817 | 5.893000 | 1.24e-14 |
| 8 | 554 | 1.6290 | 0.8941 | 0.9218 | 5.817 | 5.893000 | 1.24e-14 |
| **mean ± SEM** | 554.0 | 1.6290 | **0.8941 ± 0.0000** | 0.9218 | **5.817** | 5.893000 | — |

The per-bond `r_i` on `B_geom` returns the input r to machine precision at every bond, as it must (K_geom solves `K = (r/2)·cos·R₀(K)` bond by bond). That is the closed-form check that the ratio arithmetic and the R₀ evaluation are right; the same arithmetic applied to the dynamical `K_eq` is what column `r_i median` of §2 reports.

**A caution the static set makes visible.** On `B_geom` the bond-level relation holds *exactly*, and yet the mean-field form the whole r table uses — `r = 2⟨K⟩/(⟨c⟩·R₀(⟨K⟩))` on the same bonds — returns **5.817**, not 5.893: a -1.29 % convexity (Jensen) gap from replacing a distribution by its two means. Every r quoted in `R_SELECTION_AUDIT.md` §3 is computed in that mean-field form. So even in the ideal case where the fixed-point relation is exact bond by bond, the formula that defines those r's carries a ~1 % error of its own before any physics enters. The dynamical numbers in §2 should be read with that floor in mind.

## 4. Alignment histograms (12 bins on [−1, 1], pooled over the 8 seeds)

| bin | cos range | B_dyn count | B_dyn % | B_geom count | B_geom % |
|---|---|---|---|---|---|
| 0 | [-1.0000, -0.8333) | 0 | 0.00 | 0 | 0.00 |
| 1 | [-0.8333, -0.6667) | 0 | 0.00 | 0 | 0.00 |
| 2 | [-0.6667, -0.5000) | 0 | 0.00 | 0 | 0.00 |
| 3 | [-0.5000, -0.3333) | 0 | 0.00 | 0 | 0.00 |
| 4 | [-0.3333, -0.1667) | 0 | 0.00 | 0 | 0.00 |
| 5 | [-0.1667, +0.0000) | 0 | 0.00 | 0 | 0.00 |
| 6 | [+0.0000, +0.1667) | 0 | 0.00 | 0 | 0.00 |
| 7 | [+0.1667, +0.3333) | 0 | 0.00 | 0 | 0.00 |
| 8 | [+0.3333, +0.5000) | 0 | 0.00 | 0 | 0.00 |
| 9 | [+0.5000, +0.6667) | 0 | 0.00 | 0 | 0.00 |
| 10 | [+0.6667, +0.8333) | 37 | 1.24 | 1232 | 27.80 |
| 11 | [+0.8333, +1.0000) | 2958 | 98.76 | 3200 | 72.20 |

`B_geom` is the same 554-bond set in all eight cells — the chiral phase field carries no seed, so the static baseline is identical run to run and the pooled B_geom column is 8 copies of one histogram. `B_dyn` is what the dynamics selects out of it.

Of the 2995 pooled bulk bonds, 0 sit at or below the existence threshold cos ≤ 4/r = 0.6788 and 0 have cos ≤ 0; the whole dynamic bulk is above the threshold, so no bond had to be dropped from the per-bond ratio set.

## 5. Which row of the r table

`R_SELECTION_AUDIT.md` §3: every r on record is `r = 2K*/(c·R₀(K*))` with (c, K*) supplied by hand. The candidate alignments, against the measured c_mean = 0.9511 ± 0.0004:

| candidate c | value | where it appears | c − c_mean | c_mean / c | r at (c, K*=K_BKT) | r at (c, K*=K_bulk measured) |
|---|---|---|---|---|---|---|
| c = 1 (fully aligned) | 1.0000 | LT-75 r_BKT | +0.0489 | 0.951 | 4.199 | 5.159 |
| c = 2/3 (cos_eff) | 0.6667 | alpha_137_verification.py Step 7 | -0.2844 | 1.427 | 6.299 | 7.738 |
| c = 2 R0(2/pi) | 0.6064 | LT-188 emergent r*, CLR.lean header | -0.3447 | 1.568 | 6.925 | 8.507 |
| c = R0(2/pi) | 0.3032 | singly annealed R0^2 drive (LT-214) | -0.6479 | 3.137 | 13.850 | 17.015 |
| c = R0(2/pi)^2 | 0.0919 | doubly noisy channel (T5) | -0.8592 | 10.346 | 45.679 | 56.118 |
| **measured c_mean** | **0.9511** | this tool, B_dyn | 0 | 1 | 4.415 | **5.424** |
| measured c_K-weighted | 0.9596 | this tool, B_dyn | +0.0085 | — | 4.376 | 5.376 |
| c needed for r = 5.893 at K_bulk | 0.8754 | inverse of the same algebra | -0.0757 | — | — | 5.893 (by construction) |

Nearest candidate: **c = 1 (fully aligned)**, c = 1.0000 — the measured alignment is 4.89 % below it. That is the only candidate in the same neighbourhood; the next-nearest is c = 2/3 (cos_eff), 43 % away. The measurement is nonetheless not *consistent* with c = 1: the seed-to-seed SEM is 0.0004, so the 0.0489 shortfall is 124σ, and the bulk genuinely contains a 1.2 % tail below cos = 0.833. Read it as: the dynamics is on the c ≈ 1 row, not on any annealed row, and is 5 % short of perfect alignment.

## 6. The 600k verdict-mode rerun (seed 1)

| quantity | legacy 100k (seed 1) | verdict 600k (seed 1) | Δ |
|---|---|---|---|
| K_bulk | 1.6000 | 1.5857 | -0.0143 |
| n_bulk | 374 | 377 | +3 |
| n_alive | 804 | 796 | -8 |
| c_mean (B_dyn) | 0.9512 | 0.9493 | -0.0019 |
| c_K-weighted (B_dyn) | 0.9592 | 0.9589 | -0.0003 |
| r(c_mean) | 5.4273 | 5.4180 | -0.0093 |
| r_i median | 5.4808 | 5.4855 | +0.0046 |
| c_needed for r | 0.8760 | 0.8728 | -0.0032 |
| c_mean (B_geom) | 0.8941 | 0.8941 | +0.0000 |

steps_used 600000, tier-1 flag fired: False, verdict_converged: False, wall cap hit: False — the readout's `NOCONVERGE-L8` picture, unchanged.

Two caveats on this table. Seed 1 is the cell that fails the identity gate (§1a), so the left column is one draw from a non-reproducible cell rather than a fixed reference, and the 600k run is a different draw again. Read it as "does a six-fold budget move the alignment?", not as a paired difference.

It does not. The 600k c_mean is 0.9493, inside the seed-to-seed range [0.9490, 0.9524] of the eight 100k cells; the coupling-weighted alignment moves by 0.0003 and r(c_mean) by 0.009. The alignment is a property of the phase field and of which bonds survive, both settled long before 100k steps — consistent with the readout's finding that the bulk mean is stationary from ≈ 13k. Six times the budget buys no movement in c.

## 7. Reading

**The bulk is essentially fully aligned.** Over the eight cold Arm A cells the bonds that carry K_bulk have mean alignment c = 0.9511 ± 0.0004 (coupling-weighted 0.9596; 98.8 % of them sit in the top histogram bin, cos > 0.833). Against the five candidates that is unambiguous: it is 4.9 % below c = 1 and 43 %, 57 %, 214 % and 935 % above 2/3, 2R₀(2/π), R₀(2/π) and R₀(2/π)². **On the bulk set B_dyn the dynamics sits on the c ≈ 1 row — LT-75's row, 5 % short of it — and on none of the annealed rows.** One caveat the referee raised: the mean cosine over the wider *alive* set (K_eq > 1e-3) is 0.681–0.688 across the eight cells, within 3 % of the cos_eff = 2/3 used by `alpha_137_verification.py` Step 7; so 2/3 is a fair description of the alive set and an unfair one of the bulk set whose mean is K_bulk. The comparison that matters for r is the bulk set. The whole R₀-annealing family (LT-188's 'emergent r*' at 6.925, the singly annealed R₀² drive at 13.85, the doubly noisy channel at 45.7) assumes an alignment the bulk of this protocol does not have, by a factor of 1.6 to 10. The `alpha_137_verification.py` Step-7 value cos_eff = 2/3, which produces r = 5.885 and is the closest thing in the record to a numerical hit on the operating r, is wrong about the alignment by 43 % — it gets a near-correct r from a badly incorrect c.

**But the measured alignment does not return the operating r, on either choice of K\*.** Put c = 0.9511 into the one piece of algebra every row uses, r = 2K\*/(c·R₀(K\*)). At LT-75's K\* = K_BKT = 2/π it gives r = 4.415 (LT-75's own c = 1 gives 4.199); at the protocol's own bulk coupling K\* = K_bulk = 1.5976 it gives r = 5.424 ± 0.003. The per-bond version — solve for the r each surviving bulk bond would need in order to sit at its own static fixed point — gives a median r_i = 5.482, 5–95 % band [5.29, 5.52]. All of these are below the operating r = 5.893: measuring c does not close the gap, it relocates it. Read inversely, to produce the observed K_bulk at r = 5.893 the load-bearing bonds would have to be aligned at c_needed = 0.8754; they are actually aligned at 0.9511, a factor 1.086 too well. The residual is not alignment. It is that the relaxation leaves each surviving bond about 19 % below the static fixed point its own cosine would give it — the readout's Δ_bond, now visible as an r deficit of -7.0 % rather than a κ deficit.

**Where the alignment does do work is selection.** The static bulk set is broader and less aligned: 554 bonds at c = 0.8941, with 28 % of them in the 0.667–0.833 bin. The dynamics keeps 374 of them, and the ones it keeps are the better-aligned tail — c climbs from 0.8941 to 0.9511 and the 0.667–0.833 bin empties from 28 % to 1.2 %. That is the +17 % population term of the readout's decomposition, seen directly: the living dynamics is an alignment filter. So the two large terms that nearly cancel in κ have distinct alignment signatures — selection makes the surviving set look *more* like the c = 1 row, and the per-bond shift makes each survivor look like it belongs to a *smaller* r. They do not cancel here.

**What this settles for the r question.** Recommendation 2 of the audit asked which row of the r table the dynamics is on, on the grounds that the five candidate c's span a factor of 75 in r. The answer, for this protocol at L = 8, r = 5.893, vortex init (c(L) and c(r) unmeasured), is the c ≈ 1 row: the four annealed-c formulas do not describe the bulk set, and LT-75's r_BKT = 4.199 is the only alignment-consistent formula in the record — and 4.199 is nowhere near the operating 5.893. The entire distance between them is therefore carried by the *other* input, K\*: LT-75 evaluates at the imported K_BKT = 0.6366, while the protocol's bulk sits at 1.5976 ≈ z·K_BKT². Measuring c does not make r fall out; it shows that r was never being set by c, and hands the whole question to the choice of K\* — which is the program's single imported node. Two further cautions belong with that: c is a distribution, not a constant (5–95 % spanning [0.866, 1.000]), so 'the alignment' is only ever a summary of the phase field and the survival filter, both protocol inputs; and the mean-field form in which every r on record is quoted carries a -1.29 % convexity error even where the underlying relation is exact bond by bond, which is the same order as the 'agreements' the record treats as meaningful (LT-106's '0.1 % coincidence', the 0.2 % between 5.893 and 5.905).

## 8. Files

- `experiments/fss/tools/bulk_alignment.py` — this tool (new; nothing frozen was touched).
- `experiments/fss/tools/out/bulk_alignment.json` — every number above, plus the full identity-gate check list and per-cell blocks.
- `experiments/fss/tools/out/cells/cell_{legacy_s1..s8,verdict_s1}.json` — per-cell records and worker logs.
- `experiments/fss/tools/out/replication/rep{k}_s{seed}.json` — the frozen driver's own CLI run in independent fresh processes (§1a), tool out of the loop.
- `experiments/fss/tools/out/replication/probe_*.json` — the `--rng-probe` runs of §1b.

Reproduce with:

```
python experiments/fss/tools/bulk_alignment.py                       # 8 legacy + 1 verdict, then report
python experiments/fss/tools/bulk_alignment.py --replicate 1,2 --reps 2   # §1a
python experiments/fss/tools/bulk_alignment.py --rng-probe --seed 1 --fix-global-rng --out P.json
```

Nothing in `FREEZE.json` was written to; `experiments/fss/results/runs/` was read only.


---

Referee round (Opus 5, 2026-09-04): PASS with one major (the 2/3 comparison; corrected above) and minors (per-bond percentage wording; scope restatement, added above; seed-1 run-to-run spread 0.018 exceeding seed-to-seed spread, see §1a; two statements firmer than the instrumentation). The seed-1 non-reproducibility traces to an unseeded process-global numpy RandomState in the reference's Fiedler fallback (184b:347/418), a rig finding recorded for the EXP-LT-218 record; the driver's λ₂-zero counter conflates the benign disconnected-graph fallback with a genuine double-eigsh failure branch.
