# Stage 4 Adversarial Audit: `d418_living_amoeba_learning`

**How this review was done:** plan mode was on, and I had no shell or file tools. Everything below comes from reading the bundle line by line, recomputing the statistics by hand, and the `git status` taken at the start of this session. I ran nothing and edited nothing. Any claim I could only check against the bundle's own self-reports is marked as such.

---

## Overall Verdict: `FAIL`

**What the FAIL covers.** The preregistered statistics are correct. The 4/5 verdict was computed honestly, and the `L2` decomposition is exact arithmetic. The package still fails as an audit-ready record, for four reasons:

1. One real defect in locked code.
2. Several invariants are presented as measurements when they are vacuous, hardcoded, or taken from a code path the organism never runs.
3. Overclaims remain after `REPORT.md` and `REPORT_ADDENDUM.md` are read together.
4. One addendum claim is contradicted by the current state of the repository.

None of this requires re-running or re-locking the confirmatory analysis. A second addendum plus one exploratory diagnostic run would clear it.

---

## Blocking Findings

### 1. Locked-code defect: sign error in the I₁ asymptotic series

**Where:** `d418_engine.py::_nb_bessel_log_i0_and_ratio`, the branch for κ > 18.

**The error.** The code computes the term ratio as `(4.0 - odd2*odd2) * inv_8k / m`. The correct ratio from A&S 9.7.1 (with μ = 4ν² = 4) is `((2m−1)² − 4)/(8κm)`. Every odd-order term of `p1` therefore has the wrong sign.

**What it does to the numbers.**
- At κ = 20 the function returns I₁/I₀ ≈ 1.012. The true value is 0.975. A ratio above 1 is impossible, because it is the mean resultant length of a von Mises distribution.
- The ratio jumps discontinuously at κ = 18, from 0.972 to about 1.014.
- In the nudge `diff = u − (I₁/I₀)·ẑ`, the radial component flips sign whenever the executed heading is close to the motor heading. The true nudge slightly strengthens |z̄|; the buggy one weakens it.

**Nothing currently catches it.** The docstring claims "~1e-15 for all κ ≥ 0," which is false. The gradcheck never reaches this branch: its drives are small, so κ stays well under 18.

**Where it matters.** κ = |z̄|/0.14 exceeds 18 only when |z̄| > 2.52.
- **Homeostatic arms are unaffected.** The per-bank cap on the motor↔hidden block (Frobenius ≤ 0.68) bounds the motor gain. That keeps |z̄| ≲ 1 and κ ≲ 7, so all arms in L1–L3 and the L4 Intact arm are clean.
- **The L4 ablation is exposed.** In `NoHomeostasis_Ablation`, `‖body_C‖_F` reaches 48 and the motor oscillators run near the amplitude rail of 6. That makes κ up to about 43 reachable.

So the comparator arm of a confirmed primary (L4) ran an incorrect EP nudge for an unknown fraction of its life.

**Required:**
- Disclose the defect in the next addendum.
- Do an exploratory re-run of the `NoHomeostasis` arm with κ and relaxation residuals logged. This changes no confirmatory number and needs no re-lock.
- Fix the sign in d419.

### 2. Invariants reported as measured that are vacuous, hardcoded, or from an unused path

The underlying properties mostly hold; I checked them in the code (Section 3). The evidence offered for them does not show what the report says it shows.

- **`color_permutation_max_prob_diff = 0` and `uniform_init_max_err = 0` follow automatically from `motor_hidden_init_max_abs = 0`.** With motor↔hidden coupling at zero, the motor oscillators are uncoupled: no motor drive, no allowed motor–sensory or motor–motor bonds. Relaxation from z = 0 therefore leaves z_motor ≡ 0, so the readout is softmax(0) = 0.25, whatever the sensory input. The test cannot detect any color asymmetry in the relay or in the learning.
- **`max_c4_delta_during_ep` is the literal `0.0`** in both `audit_c1_ep_invariance` and `ep_measure_contrast`; it is never measured. The other three values returned by `ep_measure_contrast` are also literals.
- **`audit_c1_ep_invariance` tests a code path production never uses.** It exercises `_amoeba_substeps_nb(in_c1_ep=True)`. In production, EP gradients come from `_nb_relax_body_ep_phase`, and `_run_body_window` is only ever called with `in_c1_ep=False`. The real C1 guarantee is structural (Section 3), and the report should say that instead.
- **`ep_grad_rel_err = 0.0` is mislabeled.** It is the difference in state between two ODE windows, one with refractory/onset active and one frozen. It is not an EP gradient error. The actual EP-vs-finite-difference relative errors are 3.6e-3, 8.9e-4 and 2.2e-4.
- **`fresh_files_present_at_lock: []` is hardcoded** in `write_prereg_lock`. The only real check is that `results_d418.json` does not exist, and the study directory is excluded from the disjointness scan.
- **Hermiticity error = 0 holds by construction.** `_enforce_body_coupling_rules` symmetrizes the matrix (`0.5(C + Cᴴ)`, exact in IEEE arithmetic) and then measures it. Separately, I confirmed the curl update preserves Hermiticity on its own.

### 3. Overclaims that survive the addendum

The addendum qualifies L2 but leaves the following untouched.

**(a) "100% learned online via local ±β EP" (§7.1) and "E_plan targeting strictly driven by learned valences" (§1.2).** Learning picks the target bank (one valence scalar per bank). The steering in Intact is hand-coded:
- an SR thrust term;
- the E_plan planner, fed by world-computed `bank_sectors` (the grid cell of the nearest entity);
- exact `bank_vecs` (dx, dy) to the nearest entity of each bank;
- hazard attenuation with hand-set constants 0.72 / 0.55 / 0.45;
- exploration bursts below `comb_mag < 0.025`;
- hunger thresholds at 0.55 / 0.72 / 0.78;
- pre-wired routing of wall pain into Bank 3;
- a fixed curl angle.

For Gold, `bank_vecs[0]` is exactly `world.goal_vector()` under a different key name. The name-based non-linguistic check bans `goal_vec` but cannot catch this.

**(b) "Strictly bank-identical / zero pre-wired" color symmetry.** `W_seq_c` starts as a fixed ring (0.02 between consecutive hidden registers) and is never updated. The ring crosses banks in a fixed cyclic order: Gold→Green→Red→Rim→Gold (registers 3→4, 7→8, 11→12, 15→0).
- It is active in production dynamics, with an effective gain of up to 0.08 (`seq_scale` × `g_roll` × `ctx_mod`).
- It feeds the register powers that set the EP credit-focusing inhibition, and it feeds the motor readout.
- Every arm has the same ring, so the contrasts are not biased.
- But the learner is not color-permutation-equivariant, and the t = 0 check (EP kernel without C2, motor uncoupled) cannot see it.

**(c) L4 "homeostasis prevents unbounded drift."**
- Setting `use_homeostasis=False` changes at least eight things at once:
  - the reward baseline, so every empty tick gives r_eff = −0.012;
  - the per-bank motor↔hidden cap;
  - the pulls on sensory↔hidden (`C_sh`) and within-register (`C_within`) couplings back toward initial values;
  - the eligibility cap;
  - the trace decay γ, from 0.90 to 0.965;
  - capture consumption of the trace, from 0.15 to 0.85;
  - `W_ctx` decay;
  - the `w_r` clip and the baseline's initial value.
- Intact boundedness comes from hard projection. Max `‖elig_ep‖` = 4.05 with SD 0, which is exactly 0.9 × the 4.5 cap and is pinned on 20/20 seeds. Max `‖body_C‖` = 4.150 ± 0.018, which is at the cap.
- The ablation is not "unbounded" either: `entry_cap` = 6 and the amplitude rail of 6 bound it.
- Defect 1 also sits in this arm.
- Supportable wording is "reward-baseline centering plus norm projections versus the d414-like regime."

**(d) L3 "genuinely invert learned valences."** The inversion is partial seed by seed:
- Post-flip Red valence is +0.030 ± 0.056, with a minimum of −0.050.
- Green-vs-Red precision is 0.64 ± 0.32, with a minimum of 0.0 (seeds 41811 and 41815).
- Intact net viability after the flip is still −1.10.
- "Overall precision" includes Gold, which never flipped.
- The comparison arm, `Frozen_PostFlip`, actively chases the wrong color, which inflates Δ.

**(e) The addendum's own L2 section.**
- **Untestable mechanism.** The "Physical Mechanism" paragraph is untested and cannot be attributed. The ablation removes rim sensing, wall nociception and curl together. A simpler explanation fits just as well: an organism that is not pinned at the wall spends more time crossing a dish holding 6 toxins. And 1 − cos(0.42) = 8.7% is a geometric identity, not a model of collision rates.
- **"Completely immobilized."** On seeds 41822, 41823 and 41828 the wall-stuck fractions are only 0.0675, 0.1025 and 0.1575. The metric only counts ticks spent pushing into the wall, so the organism was more likely confined to the rim region than immobilized.
- **"Intact had 0/20 zero-capture seeds."** The ledger shows Intact Gold = 0 on seed 41811. The claim holds only if that seed had at least one Red hit, which the bundle does not show.
- **"Trapped-negative to goal-aligned."** The NoRim median cos is +0.036; its negative mean comes from four seeds. Intact's cos of 0.105 corresponds to about 84°.
- **"Strongly Confirmed."** The addendum calls S6 and S7 "strongly confirmed," but `REPORT.md` §4 labels them "Secondary / Exploratory," and they are interpreted after the primary failed.

**(f) §7.2 and §7.3.**
- "Wall bounces don't corrupt chemosensory valences" is true by construction: `wall_sig` is applied only to the Bank-3 block. It is not an empirical finding.
- "Tumbling enables escape" has no test arm.

### 4. Addendum claim contradicted by the repository

The addendum states that "`d414_resonant_amoeba_observatory/` has zero modified files." The session-start `git status` shows:

- ` M ../d414_resonant_amoeba_observatory/web/css/observatory.css`
- ` M ../d414_resonant_amoeba_observatory/web/js/app.js`
- `?? ../observatory_darkfield_ui/`

`d418_server.py` serves that same directory, so REPORT §6's "zero modifications to d414" is not true today either. Your notes say another agent has worked in the observatory area since 11-24, so I can't tell who made these edits or when.

**Required:** reconcile with `git diff`/`git log` on that path, correct the claim, and re-run the schema check against the committed d414 tree.

---

## Non-Blocking Notes & Mechanistic Observations

**N1. The think/act gate never fires.**
- `plan_substeps_per_tick` (200) equals `plan_n_steps + plan_n_polish` (180 + 20). So `plan_ready` is true on the first think tick, and every tick is an act tick. `think_wait_cost` is never paid, and the world's think-mode physics never runs.
- The data confirm this. L2 seeds with zero captures sit at −4.80 = 400 × 0.012. Seed 41828 Intact (10 Gold, 0 Red) sits at 4.00 − 4.80 = −0.80, which is the reported maximum.
- The addendum's "passive idle cost" is really act cost.
- No confirmatory claim depends on this, but the think/act economics inherited from d414 are untested in d418, and the observatory's "Think" display is cosmetic.

**N2. Curl fires on routine ticks, not only on toxin hits.**
- Since every tick is an act tick, an empty tick gives r_eff = −0.012 − baseline.
- With the ±0.02 clip, any positive capture pushes the baseline above −0.012. After that, δ < 0 on most empty ticks, so the 0.42 rad rotation is applied continuously to small updates.
- This bears directly on the addendum's L2 story and on its suggestion to gate curl by rim proximity.

**N3. What the EP gradient is actually a gradient of.**
- The EP gradient is the score of a surrogate policy: a von Mises over the executed heading, evaluated at the noise-free relaxed equilibrium with frozen inhibition.
- The action itself comes from a different process: the noisy ODE state plus SR plus E_plan plus jitter or bursts.
- The three-factor rule is therefore reward-modulated alignment with the executed heading. It is not an unbiased policy gradient.
- The divisive "lateral inhibition" is computed in Python as a global max across banks, with strength 60, and the rim bank is exempt.

**N4. EP convergence in production is never reported.**
- Production relaxation uses 160 steps and tol 1e-6. The gradcheck used 2500 steps and tol 1e-13, at t = 0, on a randomly perturbed C, with inhibition fixed at 0.05, on one seed.
- `c1_audit["max_ep_relax_res"]` is tracked but never written out.
- Convexity (roughly λ_max(C) < 1.8) is never checked at runtime.
- In NoHomeostasis, clipping at the rail can prevent the system from reaching equilibrium at all.
- The centered difference cancels common-mode transients, so the impact on homeostatic arms is probably small, but it is unmeasured.

**N5. What `EP_Only_NoSR` does and does not isolate.**
- It removes SR and E_plan *thrust*. `W_ctx` plasticity stays on, and E_plan still sets the planner target.
- `W_ctx` only modulates gain and cannot create motor drive from zero coupling, so body_C motor↔hidden learning is *necessary*. Whether it is *sufficient on its own* is not shown.
- S4 compares EP_Only against a Shuffled arm that has SR and E_plan; the matched control would be EP_Only with shuffled outcomes.
- Intact minus EP_Only late net viability is about +0.95 (not tested), so the hand-coded modules supply roughly half of Intact's gain. EP_Only's precision is actually higher: 0.960 versus 0.934.

**N6. L1a compares learning to a random walk.** `Frozen_Init` is effectively a random walker (motor ≡ 0, `w_r` ≡ 0, zero valences, so it only ever bursts). L1b is the informative rung.

**N7. The L1 learning-curve windows have different lengths** (150, 200, 250 and 300 ticks, and "late" overlaps "mature"), so their sums aren't comparable. Per-tick rates (−0.0060, +0.0053, +0.0064, +0.0067) still rise, so the qualitative conclusion stands.

**N8. "Identical entity streams" is overstated.**
- Shared across arms: the initial layouts and the body, pacemaker and planner noise streams.
- Diverging across arms: respawn RNG consumption depends on captures, and the action RNG differs once behavior differs.

**N9. Small statistical points.**
- p-values are rounded to 8 decimals before Holm (slightly conservative).
- The "4.64×" wall-stuck reduction is 4.62× from unrounded values.
- The L2 Red SDs (1.59, 1.32) are not in the bundle. The means do back-solve exactly to 2.70 and 1.55.

**N10. Report template.** The locked `generate_report.py` prints success prose ("resolves all three…") whatever the outcome; only the verdict line is conditional. Future templates should make claims conditional on rung verdicts.

**N11. Provenance is self-attested.**
- The study directory is untracked (`?? ./`). The lock time, results and parity record all vouch for themselves.
- The hashes show that files are unchanged since the lock. They don't show that the lock came before the fresh run.
- The timeline is internally consistent: the lock and the disjointness file share 00:37:21Z, and parity ended at 00:45:19Z after the 20-seed run plus a 115 s parity check.
- Next time, commit the lock before the fresh run (with your approval).

**N12. Observatory hardening.**
- `GET /api/replay/export` triggers `build_sample_trajectory`: heavy compute plus cache writes. Simple cross-origin GETs often carry no Origin header, so a web page could burn local CPU (it can't read the response).
- Request bodies are unbounded, and so are `seed` values, which means unbounded `.numba_cache` session files.
- A `RecursionError` from deeply nested JSON is not caught; it returns a 500 or drops the WebSocket.
- `1e999` parses to `inf` and slips past `parse_constant`, but `_is_finite_number` catches it downstream.
- The adapter's `set_manifold_mode` changes only the organism's Lie system, while `LivingAmoebaSession.apply_command` also changes the world.
- Exit code −15 means the server was stopped with SIGTERM.
- Replay seed 41816 was picked after unblinding; label it as illustrative.
- The docstring frame times are 8 ticks off: the goal moves at t = 392 and the flip happens at t = 512.

**N13. Files missing from the bundle:** `results_d418.json`, `results_dev.json`, the d414 adapter, the observatory verification harness, and the replay `.jsonl`. Hash matches, schema validity and the smoke test are therefore self-reports here.

**N14. Trivial:** the RNG salts 41801 and 41802 equal dev-seed values. This is harmless, but the scan would miss it because it excludes the study directory.

---

## Section-by-Section Checklist

### 1. Pure physics: no ML libraries, no bare asserts — **PASS**
- **Imports in all 9 files:** standard library, `numpy`, `scipy.stats.t`, `numba.njit`, and `fastapi`/`starlette`/`uvicorn` in the server only. No torch, jax, tensorflow or sklearn.
- **No `assert` statements.** Guards use `_require`, which raises `ValueError` and therefore still runs under `-O`.
- **Framing:** learning algorithms are hand-written in numpy (EP, a TD-trained SR `M_sr`/`w_r`, softmax readouts). That meets the mandate; the "zero AI" docstrings are framing, not a technical claim.

### 2. Tabula rasa and anti-shortcut — **PARTIAL**
- **Motor↔hidden = 0 + 0j at birth: PASS.** 512 bonds are allowed, all start at zero, and `_enforce_body_coupling_rules` keeps them at zero.
- **Relay bank-identical: PASS.** The values (0.55, 0.25, 0.20) are the same for all 16 registers, rim included.
- **Color-permutation check: passes numerically but is vacuous** (Blocking 2).
- **No Gold/Green/Red labels in the engine: PASS.** Banks are indexed. Only Bank 3 (rim) is special-cased, as a modality.
- **"Zero hidden heuristics": FAIL** (Blocking 3a and 3b).
- **`EP_Only` isolation: PARTIAL** (N5).
- **Bank-3 nociception:** local by construction (`body_C[motor, hidden 24:32]`, using `_last_grad_ep`). The routing is pre-wired, and `NoRimNoCurl` disables it together with the rim input.
- **Divisive WTA:** symmetric across the 3 entity banks; computed in Python; rim exempt.
- **Tumbling:** the same code runs in every arm. How often it fires depends on how well each arm is doing.
- **Curl:** preserves Hermiticity (dC_mh·e^{iθ} and dC_hm·e^{−iθ} keep dC_hm = dC_mhᴴ). It is active in every arm except `NoRimNoCurl`.

### 3. EP and C1 invariants — **math PASS; asymptotic branch FAIL; evidence mislabeled**
- **Nudge force: verified.** I derived ∂ℓ_vM/∂z̄* and chained it through `conj(dm_o)·nudge_coeff`; it matches the kernel.
- **Contrast convention: verified.** I derived the Re/Im parts of `grad[i,j] = z_i z̄_j` and they match the FD of Hermitian-paired perturbations. This agrees with cosine 0.99999999.
- **O(β²) behavior: consistent.** Error ratios 3.987 and 3.996 fit a centered difference; at production β = 0.002 the relative error is 8.9e-4.
- **Bessel function:**
  - κ ≤ 18: recursions and small-κ limits (κ²/4 and ½ − κ²/16) are correct.
  - κ > 18: wrong (Blocking 1).
- **C1 purity: structurally true.** `_nb_relax_body_ep_phase` contains no FHN, onset, C2, `W_ctx`, noise or C4 terms, and C4 is display-only. The reported numbers come from elsewhere (Blocking 2).

### 4. Preregistration, provenance, determinism — **PARTIAL**
- **Lock hashes:** 9/9 match per `audit_extract`. This is a self-report; I could not recompute the SHA-256s.
- **Lock flow is sound.** `--lock` refuses to run if results already exist, and the confirmatory mode requires the lock. Fresh seeds can't be run through `run_d418.py` before locking (direct import would bypass this).
- **Disjointness scan logic is correct**, with stated limits:
  - It checks JSON seed keys, integer constants in Python ASTs, and `results_dev.json`.
  - The scan root `parents[4]` is `foundation-frontier`.
  - It excludes the study's own directory and ignores `.jsonl`, `.md`, `.csv` and `.npz` files.
- **DP Wilcoxon unit check: verified by hand.** 37 subsets have sum ≤ 19 (1 + 3 + 10 + 23), giving 74/512 = 0.14453125.
- **py vs `-O` parity:**
  - It is valid as a regression check. Without asserts or `__debug__`, identical output is expected.
  - Pooled-vs-probe equality covers seed 0 only.
- **"Not tampered after lock":** can't be established (N11).

### 5. Statistics and claim calibration — **numbers PASS; calibration FAIL**
- **Means:** recomputed from the ledger for all 5 primaries (5.3955, 4.963, −0.1025, 6.551, 6.5545). All match.
- **Student-t CIs** (t = 2.0930): recomputed for L1a, L2 and L4. Match.
- **Leave-one-out bounds:** recomputed for L1a and L2. Match.
- **Exact Wilcoxon counts:**
  - L1a and L3: 2/2²⁰.
  - L1b: 4 (its single loss has rank 1).
  - L4: 28 = 2 × 14 sets of distinct ranks summing to ≤ 6.
  - L2: I get W⁺ = 80.5 by hand; the normal approximation with continuity correction gives p ≈ 0.57, consistent with 0.5742.
- **Sign tests:** recomputed for L1b, L4, L2, S4, S5 and S10. Match.
- **Holm:** all 5 adjusted p-values match.
- **BH:** all 11 q-values match.
- **L2 decomposition: exact.** It holds because every tick is an act tick (N1), so costs cancel, and `n_nutrients = 0`. That gives ΔV = 0.40·ΔGold − 0.35·ΔRed = 0.300 − 0.4025.
- **Calibration:** overclaims remain (Blocking 3).

### 6. Observatory — **PARTIAL**
- **Host/Origin checks: correct.** They handle IPv6 brackets, ports, userinfo and `null`. WebSockets are checked inside the handler, which is necessary because `BaseHTTPMiddleware` skips WebSockets. POST requests require JSON content-type.
- **Path confinement: correct.** It resolves symlinks, uses `is_relative_to`, and checks the suffix. The CLI `--replay`/`--record` paths are confined too.
- **Finite-float validation: holds**, as far as the validators reach (N12).
- **Replay arithmetic: consistent.** 1 + 119 × 8 = 952. Frame 0 drift and valences are 0, as expected at tabula rasa.
- **Bare asserts:** none in either observatory file.
- **Schema compatibility with d414:** can't be verified (the harness isn't in the bundle), and the d414 tree is modified (Blocking 4).

---

**What would clear the FAIL:**
- An exploratory κ and relaxation-residual diagnostic on the `NoHomeostasis` arm (Blocking 1).
- A second post-lock addendum that relabels the Blocking 2 evidence and narrows the Blocking 3 claims.
- Reconciling the d414 diff (Blocking 4).
- Committing the study directory, with your approval.

Read-only commands to run next: `git diff --stat -- ../d414_resonant_amoeba_observatory`, `git log --since=2026-11-28 -- ../d414_resonant_amoeba_observatory`, and `shasum -a 256` over the 9 locked files.
