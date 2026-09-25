# negloop — stage-1 architecture (negentropy loop prototype)

Stage 1 of `design/NEGENTROPY_LOOP_DESIGN_DRAFT.md`. The question: can an overdamped phase-oscillator
body learn online through a rule that is local in space and time and acts on its own couplings while
it runs, with no backprop? And how many bits of predictive information does it gain per unit of
entropy it exports to the bath?

Everything below was built and measured in this directory. The numbers are from the test suite and the
val-only exploration scripts; no test split was used for any choice.

```
negloop/api.py        Learner base class, ThermoLedger, ledger_delta, check_predict_output
negloop/body.py       batched Langevin phase body, energy/gradient, Sekimoto midpoint heat, work booking
negloop/sampling.py   THE shared predict protocol for every energy-based arm
negloop/world.py      PrototypeWorld (exact Bayes), make_task('T1'|'T2'|'T3')
negloop/metrics.py    to_bin, predictive_info_bits, empirical_prior, circular_error, exact_kl_bits
negloop/learners/     contrast.py (A1_onebody, A1_replica, B_precise); ARMS registry in __init__.py
tests/                a gradient check, b heat instrument, c metrics/Bayes/KL, d learning smoke,
                      e API contract + tasks, f gradient noise B vs A1
scripts/              val-only exploration (explore_learning.py, explore_t2_t3.py)
results/explore/      logs of those explorations
```

Run all tests: `python3 -m unittest discover -s <abs>/negentropy_loop/tests` (about 2.5 min in total; the
slowest test takes about 50 s).

---

## 1. API contract (implemented exactly; additions are marked)

```python
class Learner:                                   # negloop.api
    name: str
    defaults: dict                               # ADDED: class-level defaults merged under cfg
    def __init__(self, n_vis: int, cfg: dict, seed: int)
    def observe(self, x: np.ndarray) -> None     # ONE sample (n_vis,), sequential, no future data
    def predict(self, cue, cue_mask, n_bins, rng) -> np.ndarray   # (m, n_target, n_bins), rows sum to 1
    def thermo(self) -> dict | None              # ThermoLedger.as_dict() of observe() only; digital arms None
    def n_params(self) -> int
    def memory_bytes(self) -> int                # default 8 * n_params (learned parameters, float64)
    @classmethod
    def hp_space(cls) -> list[dict]
    # ADDED helpers: target_indices(cue_mask), observe_stream(stream)
```

- `cue` is (m, n_vis). The task generator writes 0.0 at masked coords; true targets never appear in a
  cue, so leakage is impossible by construction. Arms must still ignore those values. Test (e) checks
  this: predictions are bit-identical when the masked values are changed.
- The target coords are the False entries of `cue_mask`, in increasing coordinate order.
- `check_predict_output(probs, m, n_target, n_bins)` (ADDED) is the shape/normalisation contract
  check.

**ThermoLedger** (units k_B = 1; one ledger per physical apparatus, summed over all of its chains):

| field | meaning |
|---|---|
| `Q_bath` | heat into the bath, Sekimoto midpoint (Stratonovich) rule, summed over chains |
| `W_param` | work from parameter changes at fixed phases: U(φ; new) − U(φ; old) |
| `W_clamp` | work from clamp/data injection at fixed parameters: U(after) − U(before) |
| `dU_total` | U(now) − U(at ledger open), **measured directly from the state**, not telescoped |
| `steps` | Langevin steps of the body; also `chain_steps`, `sim_time` |
| `closure_residual` | r = dU_total − (W_param + W_clamp − Q_bath)  (first law dU = W − Q) |
| `dS_med` | Q_bath / T |
| ADDED | `T`, `dt`, `n_chains`, `Q_by_tag` (`clamped` / `free` heat split), `W_param_abs`, `W_clamp_abs`, `closure_rel` = \|r\| / (\|Q\| + Σ\|W_param\| + Σ\|W_clamp\|), `n_param_updates`, `n_clamp_events` |
| ADDED by contrast arms | `closure_chain_mean_abs` / `closure_chain_max_abs` (per-chain first-law residuals), `n_samples_observed` |

`ledger_delta(after, before)` (ADDED) subtracts two snapshots, for example at T2 segment boundaries
to get the marginal dissipation of B.

Because dU_total is measured independently, any state change that skips the booking channels shows up as a
closure violation. Test b4 checks this: moving the hidden phases by 1 rad without booking changes
r from +0.50 to +10.69.

---

## 2. The body (`body.py`)

Energy, with k_B = 1 and all pair sums over unordered pairs:

```
E(φ) = − Σ K_ij cos(φ_i − φ_j)                (K symmetric)
       − Σ L_ij sin(φ_i − φ_j)                (L antisymmetric; coupling='complex')
       − Σ J_ij cos 2(φ_i − φ_j)              (second harmonic; OFF by default)
       − Σ Re(conj(h_i) e^{iφ_i})             (bias; bias=True)
       − Σ hz_i cos(φ_i − xz_i)               (soft Zeeman clamp; available, unused by default)
```

- **L is a bond through a quarter-period phase shifter**, because sin(a) = cos(a − π/2). K and L
  together form the complex Hermitian coupling M = K − iL: the directional-unit Boltzmann machine
  (Zemel, Williams & Mozer 1992/95).
- **h is exactly the coupling to two reference oscillators held at 0 and π/2.** Each learned
  parameter is therefore a cos-coherence bond, and the literal rule applies to every one of them.
- **Complex form, for speed.** With z = e^{iφ} and y = conj(z) M^T, the gradient is
  ∂E/∂φ_k = Im(z_k y_k). Energy and gradient are checked against an explicit double-sum reference
  (max error 1.8e-15) and finite differences (9e-10).

**Dynamics** (Euler–Maruyama, unit mobility):

  φ ← φ − ∇E dt + √(2T dt) ξ   on free coordinates.

Clamped coordinates have no drift, no noise and no heat. The clamp mask is per (chain, coordinate),
so clamped replicas and free chains run in one batch.

**Heat** is ported from `experiments/ep_kuramoto/sigma_dot_instrument.py::langevin_segment`:

  δQ_n = −∇E(φ_n + δφ_n/2) · δφ_n   (midpoint), with Q > 0 flowing into the bath.

**Work** is done only between steps, at fixed phases:

- `set_params` books W_param;
- `inject` books W_clamp when the clamped coordinates are set to new data;
- `set_zeeman` books W_clamp for soft-clamp field changes;
- `set_clamp_mask` does no work, because the mask is not part of U.

**Accounts.** After every operation the body reports the directly measured total energy to the
ledger. It also keeps per-chain accounts (`chain_closure()`).

**Temperature is a unit, not a knob.** Under (K, T, dt, η) → (cK, cT, dt/c, cη) the dynamics are
unchanged up to a time rescaling, and Q/T is invariant. We fix **T = 1**. The design draft's "T window"
(learning survives at T ≤ 0.1) referred to a fixed coupling scale. Here K learns its own scale, so the
operative quantities are dt × stiffness and η.

---

## 3. The treatment family (`learners/contrast.py`)

Every learned parameter follows the same local law on the slow clock, while the phases run on the fast
clock:

```
dK_ij = η(<cos(φ_i−φ_j)>_clamped − <cos(φ_i−φ_j)>_free) − ηλ K_ij
dL_ij = η(<sin(φ_i−φ_j)>_clamped − <sin(φ_i−φ_j)>_free) − ηλ L_ij
dh_i  = η(<e^{iφ_i}>_clamped      − <e^{iφ_i}>_free)      − ηλ h_i
dJ_ij = η(<cos2(φ_i−φ_j)>_clamped − <cos2(φ_i−φ_j)>_free) − ηλ J_ij    (only if second_harmonic)
```

"Clamped" means the visible coords are held at the data sample while the hidden coords thermalise;
this is conditioning on the data. "Free" means every coordinate evolves. With T absorbed into η, this
is exact gradient descent on KL(world ‖ model visible marginal) (test a).

| arm | chains | per-sample protocol |
|---|---|---|
| `A1_onebody` | 1 body | Clamped window: inject x into the visibles (W_clamp), then 25 burn + 25 measured steps. Free window: release the visibles (no work), then 25 burn + 25 measured steps. Then update (W_param). The free window starts from the data configuration, so its statistics are **CD-k-like**, biased toward the data. That is the price of having only one physical body. |
| `A1_replica` | R = 32 clamped replicas + 32 free chains, one batch | Inject x into all clamped replicas. Their hidden phases persist from the previous sample. Run 25 burn + 25 measured steps, with the free chains running persistently alongside (PCD). Then update. |
| `B_precise` | R = 256 + 256 | Same rule, 50 burn + 100 measured steps: the near-exact-gradient reference. |

- `update='window'` (default): one update per sample, from that sample's window means.
- `update='ema'`: exponential running averages of the clamped and free statistics (factor
  `ema_alpha`, default 0.1 per sample). The update uses these averages, which lowers variance at the
  cost of a lag of about 1/ema_alpha samples. On T1 val it gave no improvement: 0.243 at 3000 samples
  with η = 0.04, α = 0.2, against 0.268 for the default.
- Measurement happens after every one of the last n_meas steps of a window.
- Statistics are accumulated as Σ z zᴴ, one complex N×N matmul per step and group.

**Defaults and why:**

| key | default | reason |
|---|---|---|
| `n_hid` | 12 | Design range 8–24. On T1 val at 3000 samples, 6 / 12 / 24 gave 0.270 / 0.268 / 0.248: hidden-unit count is not the bottleneck. |
| `coupling` | `'complex'` | See **Deviation 1** below. |
| `bias` | True | Without it E is invariant under a global rotation, so every model marginal is uniform. Implemented as bonds to the reference oscillators (above). |
| `T`, `dt` | 1.0, 0.02 | At learned scales (max \|param\| ≈ 1.6–1.8) dt × stiffness stays well below 1. Closure scales as O(dt) (test b). |
| `n_burn`, `n_meas` | 25, 25 steps (0.5 + 0.5 time units) | The hidden units re-equilibrate to each new sample in a few 1/\|field\|. The residual window/chain bias is measured (test f). |
| `eta`, `lam` | 0.02, 1e-3 | Val sweep at 3000 samples: η 0.005 / 0.02 / 0.05 → 0.277 / 0.268 / (0.209 at 2000 samples). λ = 1e-2 → 0.282. All are within about 1 SE (≈ 0.05). |
| `init_scale` | 0.1 | "Initialised small" (spec): K, L ~ N(0, 0.1²) off-diagonal, h = 0. init 0.5 reached 0.341 on val but dissipated 22× more heat (Q 4.1e5 vs 1.9e4). It is in `hp_space`. |
| `clip` | 10 | Safety cap only. It never bound in any run (max \|param\| ≤ 1.81). |
| `second_harmonic` | False | Off by default, per spec. On gives 0.318 on val, but the stiffer energy raises closure_rel to ≤ 0.8% at dt = 0.02 (residual −2370 against a booked flux ≥ 3.1e5). |

- **`hp_space`** has 72 candidates: η ∈ {0.005, 0.01, 0.02, 0.04} × λ ∈ {1e-4, 1e-3, 1e-2} ×
  n_hid ∈ {6, 12, 24} × init_scale ∈ {0.1, 0.5}. The three arms share it, and the runner draws the
  same number of candidates for every arm.
- **Extra learner methods** (ADDED): `params0` (the frozen initial parameters);
  `predict_with_params(params, ...)`, which is the frozen-K arm I; `contrast_estimate(xs, n_burn,
  n_meas, per_row)`, which gives gradient statistics for per-replica data without updating; `grad_vector`;
  `state_bytes()`, the chain states, which `memory_bytes` does not count; and `last_grad`.

**Deviation 1: default `coupling='complex'`. Please confirm or overrule.** The task states the rule
for K on cos bonds only. A real symmetric K cos(φ_i − φ_j) can prefer only aligned or anti-aligned
pairs, so a network of such bonds cannot represent prototypes whose relative phases are arbitrary. T1's
prototypes are uniform random phases. Measured on T1 val (seed 0, A1_replica, 3000 samples): **real
0.131 ± 0.042 bits, complex 0.268 ± 0.051 bits**, against a Bayes ceiling of 0.562.

The complex version adds, for each pair, a second bond through a π/2 phase shifter, and that bond
follows the same cos-coherence contrast law. It is still local and still the exact KL gradient; test a
checks it separately. `coupling='real'` is the literal rule and is kept for the arm table. Either way,
both variants should be reported.

---

## 4. The shared predict protocol (`sampling.py`)

The protocol is the same for every energy-based arm:

- Hold the observed coords at the cue values.
- Start the hidden and target coords uniform on the circle.
- Run Euler–Maruyama at the arm's own T and dt: `n_chains` = 16 chains per item, `n_burn` = 200 steps,
  then `n_samp` = 200 steps.
- Every `thin` = 10 steps, record for each target coord the exact 1-D conditional
  p(φ_t | all other coords) ∝ exp(−E/T) on a midpoint grid (`grid_per_bin` = 8 points per bin), summed
  into bins.
- The prediction is the average of these conditionals: 320 per item.

This is a Rao–Blackwellised estimator of the model's posterior predictive marginal. It is unbiased for
the same quantity the histogram estimates, with far lower Monte Carlo variance.

- **Why not the histogram:** thinned samples are autocorrelated, so 800 histogram samples carry about
  64 effective samples. On a trained model on val, the histogram scored 0.214 against 0.258 for RB,
  and RB is converged: 4× chains, 4× samples or 4× burn-in all give 0.259–0.260.
- **Generic by construction:** `generic_cond_logp(energy_fn)` evaluates any arm's energy with φ_t
  replaced by each grid value. Oscillator arms use the closed-form local field
  (`oscillator_cond_logp`); against the generic path the conditionals agree to 3.6e-15 and the
  predictions to 1.1e-16 with the same rng.
- **Baseline arms:** call `predict_energy_based(grad_fn, n_coords, cue, cue_mask, n_bins, T, dt, rng,
  proto, cond_logp_fn=None, energy_fn=...)`.
  - A real-valued twin (the Gaussian arm) should pass `wrap_state=False` and a `cond_logp_fn` that
    returns the **wrapped** density of the target angle on the grid.
  - `estimator='histogram'` is kept only as a cross-check.
  - Never pass `predict_proto` overrides in real runs; they exist so tests can run fast.
- **Ledger:** predict-time sampling is never booked into the learning ledger.
- **Paired comparisons:** give every arm the same `rng` seed for predict.

---

## 5. Worlds and tasks (`world.py`)

- **Generative model.** `PrototypeWorld(n_vis, blocks, protos, combos, weights, kappa, kappa_cue)`:
  pick a combination c ~ π, then set x_i = μ_{c,i} + VonMises(0, κ).
- **Cues.** Observed coords get extra noise VonMises(0, κ_cue); masked coords are set to 0.0.
  Targets are the clean x at the masked coords.
- **Bayes is exact.**
  - The cue likelihood uses the density of VM(κ) ⊛ VM(κ_cue), as a Fourier series with coefficients
    A_n(κ)A_n(κ_cue) and 120 harmonics.
  - Target bin probabilities use closed-form bin integrals of the von Mises Fourier series.
  - Checks: bin integrals match adaptive quadrature to 1.2e-16. The convolution density matches Monte
    Carlo: 5 seeds at n = 4e6 give chi² 44–68 on 63 dof. The in-suite check uses n = 4e5 and gives
    chi² = 90.3 (p ≈ 0.01, gate < 119); the larger runs show that value was chance. Two calibration identities hold on 20 000 fresh
    items: E[w_true] = E[Σw²] (0.9549 vs 0.9558, z = −1.21) and E[p(true bin)] = E[Σp²]
    (0.1982 vs 0.1987, z = −1.26).
- **Stage-1 defaults.**
  - Size: n_vis = 6, n_bins = 16, P = 4, κ = 4, κ_cue = 8.
  - Samples: n_train = 3000, n_val = 300, n_test = 600.
  - Seeds: SeedSequence([seed, k]), with k = 0 world, 1 train, 2 val, 3 test.
- **Masks are FIXED per task and identical for every arm and item.** The contract gives one mask per
  set. T1 and T2 target coords (4, 5); T3 targets (2, 5), one per block, so the cue coords (0, 1, 3, 4)
  come from both blocks.

| task | contents | extra keys |
|---|---|---|
| T1 | 4 random prototypes over 6 coords | `world`, `test_world`, `train_labels`, `prior` |
| T2 | Stream A (1000) → B (1000) → A′ (1000). B is 4 fresh prototypes; A′ is A with 2 of its 4 prototypes redrawn. | `segments`, `worlds`, `val_sets` / `test_sets` / `priors` per world, `eval_points`: A_after_A @1000, A_after_B @2000, B_after_B @2000, Aprime_after_Aprime @3000. The contract keys `val` / `test` / `prior` point at A′. Each world's prior is the empirical marginal of **its own training segment**. |
| T3 | Blocks {0,1,2} and {3,4,5}, 4 prototypes each, so 16 combos. The held-out set is a random Latin transversal (a, σ(a)), 4 combos; the other 12 are trained. Test uses the held-out combos. | `train_combos`, `heldout_combos`, `blocks`, `worlds` {train, heldout, factorized}, `compositional_world`, `val_heldout` (diagnostics only) |

- **T3 validation split.** `val` is drawn from the **train combos** (in-distribution), so
  hyperparameter selection never sees the held-out combos.
- **Two T3 ceilings.** The held-out-world Bayes knows the test combos and can exploit the fact that
  block 1 determines block 2 on them. The factorised Bayes, with a uniform prior over all 16 combos,
  is the fair compositional ceiling. Report both.
- **T3 design check (test e, test split):**
  - held-out-world Bayes: 0.870 ± 0.029 bits;
  - factorised Bayes: 0.720 ± 0.030;
  - a *perfect whole-pattern memory of the train combos* (Bayes under the train world): −0.153 ± 0.041.

  Whole-pattern lookup therefore fails, as the design intends.

---

## 6. Metrics (`metrics.py`)

- `to_bin(x, n_bins)`: floor((wrap(x) + π)/(2π) · n_bins) mod n_bins.
- `predictive_info_bits(probs, true_targets, prior_probs)`: the mean over items and target coords of
  log2 p(bin_true) − log2 prior(bin_true). **Every** probability, model and prior alike, is first
  floored at 1e-4 and renormalised. Companions: `predictive_info_items` (per item and coord),
  `info_summary` (mean, SE over items, per coord), `paired_info_diff`.
- `empirical_prior(stream, target_idx, n_bins, alpha=1)`: the Laplace-smoothed marginal over the
  train stream.
- `circular_error(probs, true_targets)`: mean |wrap(circular mean over bin centres − truth)|, in
  radians. `log_score_bits` is also provided.
- `bayes_ceiling(world, cue, cue_mask, true_targets, prior)`.
- `exact_kl_bits(model_energy_fn, world, T, grid, n_hid)`: KL(world ‖ model visible marginal) in bits,
  by uniform-grid quadrature. It is valid only for tiny configs (n_vis + n_hid ≤ 4) and marginalises
  hidden coords with logsumexp. Checks:
  - a model equal to the world gives KL = −6.5e-16 bits;
  - the uniform model gives 3.123376, matching the analytic value 3.123376;
  - a decoupled hidden unit leaves the KL unchanged.

---

## 7. Test outcomes (all PASS; numbers measured)

**a — gradient check.** Setup: 2 visible + 1 hidden, 4000 replicas × 10 windows, dt = 0.005, 4 time
units of burn-in + 4 measured per window.

- The FD vs contrast identity holds to 8 digits: +0.56952261, +0.17865606, −0.03327134, matching
  contrast_check.py.
- **Real K (the contrast_check config):** z = +0.61, −1.38, +0.74.
- **Complex K + L + h (12 parameters):** z = +0.01, −2.60, +0.65, −0.90, +0.79, −0.44, −0.26, +1.36,
  −1.32, −1.13, −0.77, +0.38.
- All |z| ≤ 3.

**b — heat instrument.** Setup: 18 oscillators, random complex couplings and biases, 2000 chains.

- **Equilibrium heat over τ = 20:**
  - dt = 0.02: ⟨Q⟩ = −0.302 ± 0.129 per chain (z = −2.33);
  - dt = 0.01: −0.009 ± 0.123 (z = −0.07).
- **Itô control** gives the rate +⟨|∇U|²⟩: 72.730 vs 72.732 and 71.216 vs 71.246 (≤ 0.04% deviation).
- **Per-trajectory closure over τ = 10** at dt 0.02 / 0.01 / 0.005: mean |dU + Q| =
  0.270 / 0.117 / 0.064, log-slopes 1.21 and 0.87.
- **Driven closure during learning** (per chain, 40 samples):
  - replica: 0.0956 / 0.0586 / 0.0247, fitted slope 0.98;
  - onebody (24 independent bodies): 0.406 / 0.182 / 0.117, fitted slope 0.90;
  - ledger closure_rel ≤ 4.4e-3.
- **Tamper control** detects an unbooked jump.

**c — metrics.**

- **Prior predictor:** exactly 0.
- **Prior from an independent sample:** +0.0116 ± 0.0055 (val), +0.0046 ± 0.0045 (test).
- **Uniform predictor:** −0.80 (val), −0.74 (test).
- **Confidently wrong predictor:** −7.35 (val), −7.29 (test).
- **T1 Bayes ceiling:** 0.562 ± 0.042 bits per target coord (val) and **0.681 ± 0.025 (test)**.
  - Per coord (test): 0.346 (coord 4) and 1.016 (coord 5). In seed 0, three of the four
    prototypes share nearly the same coord-4 phase (1.97, 1.98, 2.28).
  - Bayes beats mis-specified Bayes, paired over items:
    - κ = 2: +0.199 ± 0.017 (test);
    - κ = 8: +0.199 ± 0.029;
    - cue noise ignored: +0.004 ± 0.003.

**d — learning smoke.** A1_replica defaults, T1 seed 0, 1000 samples, VAL:

- **Frozen initial K:** −0.894 ± 0.033 bits per coord.
- **After learning:** **+0.256 ± 0.044**; paired gain +1.151 ± 0.051. Val Bayes is 0.562.
- **Ledger:** Q_bath = 7429 (clamped 4399, free 3031), W_param = −17273, W_clamp = 23619, dU = −1124,
  closure −40 (closure_rel 5.1e-4), over 64 chains.

**e — contract.** All three arms satisfy the contract, and the tasks have the right structure.

- n_params = 342 at the default n_hid = 12 (110 at the test's n_hid = 4).
- The T2 Bayes ceilings (test) are A 0.688, B 0.727, A′ 0.844.

**f — gradient noise** at fixed parameters (A1_replica after 300 samples) and a fixed x:

| arm | noise_rms per window | signal_rms | heat per window |
|---|---|---|---|
| A1_replica | 0.139 | 0.281 | 9.8 |
| B_precise | 0.038 | 0.276 | 84.2 |

- The noise ratio is **3.6×**.
- A1 and B means differ by 0.034 rms, against 0.023 expected from sampling. The excess, 0.026 rms, is
  window/chain bias.
- For context, variability across different data samples is 0.306 rms. That, not the sampling noise
  of the estimator, dominates each update's noise.

---

## 8. Exploratory findings (VAL only, T1 seed 0, one learner seed; not gates)

| run (3000 samples unless noted) | val bits | Q_bath |
|---|---|---|
| A1_replica default (complex) | 0.268 ± 0.051 | 1.87e4 |
| A1_replica coupling='real' | 0.131 ± 0.042 | 8.1e3 |
| **B_precise** | **0.271 ± 0.051** | **2.11e5** |
| A1_onebody | 0.241 ± 0.049 | 5.1e3 |
| second_harmonic | 0.318 ± 0.051 | 7.7e4 |
| init_scale 0.5 | 0.341 ± 0.049 | 4.1e5 |
| Bayes ceiling (val) | 0.562 | — |

- **B ≈ A1.** In the language of decision rule 3, the local rule's estimator is *not* the bottleneck at
  these settings. The substrate or model family is. The draft's rule 3 predicts this reading when B and
  A1 are close.
- **T2 (val, A1_replica default):** complete forgetting. The eval points read:
  - A_after_A: +0.262;
  - **A_after_B: −2.418** (confidently wrong, below the prior);
  - B_after_B: +0.258;
  - Aprime_after_Aprime: +0.076.
- **T3 (val, A1_replica default):** in-distribution +0.162 (factorised Bayes 0.713); held-out combos
  **−0.121** (factorised Bayes 0.709). There is no composition at default settings.

---

## 9. Known risks

1. **Free-chain mode mixing (PCD).** Once K concentrates on four prototype modes, the persistent free
   chains can stay in the modes they happen to occupy, which biases ⟨·⟩_free. Nothing proves mixing
   (draft §8). Monitor the free-chain occupancy across prototypes, or run R-hat across chains, before
   crediting any η. B_precise with 256 chains reached the same accuracy, which is mild evidence
   against gross mis-mixing on T1.
2. **Clamp-jump work dominates the heat.** Most dissipation is data-injection work that relaxes into
   the bath. It is not "learning heat": in the smoke run W_clamp = 23.6k against |W_param| = 17.3k.
   Even a frozen body (arm I) pays it. η must be reported against matched controls (frozen-K ledger,
   arm G). Q_by_tag splits clamped from free chains.
3. **Heat scales with chains.** R replicas dissipate R times as much (B_precise 2.1e5 vs A1_replica
   1.9e4 at equal accuracy), so bits per k_B favour few chains. Also, A1_onebody's ledger covers 1
   chain while A1_replica's covers 64.
4. **ΔS_sys is not measured.** dS_med = Q/T is the medium entropy only. A total η needs a system
   entropy estimate, or must be argued as quasi-stationary.
5. **Euler–Maruyama bias.** The equilibrium heat at dt = 0.02 sits at z = −2.33, and it is 0.07 at
   dt = 0.01. This is an O(dt) stationary bias, visible on a stiff random body. The second harmonic
   raises the stiffness: closure_rel was ≤ 0.8% at dt = 0.02 in the one run where it was on.
   Halve dt if J is on.
6. **Window/chain bias** in A1_replica. The clamped replicas carry their hidden state across samples
   and the windows are 0.5 + 0.5 time units, which produced the excess 0.026 rms measured in test f.
   A1_onebody is a CD-k-like estimator by construction.
7. **Gradient-check margin.** One of 15 z-scores reached −2.60. That is compatible with chance over 15
   comparisons, but it was not re-run with other seeds or a smaller dt.
8. **Val/test ceilings differ** (0.562 vs 0.681 on T1 seed 0). Small sets and prototype collisions on
   coord 4 make the per-task numbers seed-dependent. Report across the 10 world seeds.
9. **Representational limits** (Deviation 1 and §8). Even the complex model is a product of experts,
   not a mixture, so a gap to the Bayes ceiling is expected for every energy arm.
10. **Deviations from the draft to confirm:**
    - hard clamp by default (the soft Zeeman clamp exists but is off; the F4 soft-clamp bias gate has
      not been run);
    - complex couplings by default;
    - bias bonds to reference oscillators;
    - the RB predict estimator;
    - fixed masks;
    - T3 val drawn in-distribution.

---

## Digital and readout baselines D, E, F (`learners/backprop.py`, `reservoir.py`, `kv.py`)

The module docstrings are the full spec. Shared pieces are `learners/masking.py` (self-supervised
masks) and `learners/mlp.py` (numpy MLP with manual backprop and Adam, reused as E's readout).
Tests are in `tests/test_digital_baselines.py` (g1–g5). Val-only explorations are in
`scripts/explore_baselines*.py`, with logs in `results/explore_baselines/`.

**Runner contract (required).** Pass `cfg["target_idx"] = task["target_idx"].tolist()` to D, E and F.

- With `target_idx` set, the default is `mask_mode='task'`: every training sample masks exactly the
  test protocol's fixed target coords. That matches world.py's point-mass mask distribution, and it
  is an advantage the energy arms do not get.
- Without it, the default is `mask_mode='random'` (same mask size, uniform over coords); `'mixed'`
  is also available.
- D and E heads exist only for coords that can be targets, so predicting an unseen target coord
  raises.

| arm | what learns | params at defaults | thermo |
|---|---|---|---|
| `D_backprop` | tanh MLP [6], input (cos, sin) of cue coords with masked coords zeroed plus mask bits, 2 softmax heads; Adam lr 1e-2, one pass, batch = the current sample (no replay) | 338 (A1: 342). hp widths [6] / [12] / [18] / [8, 8] give 338 / 644 / 950 / 512 | None |
| `E_reservoir_pos` / `_signed` | fixed PhaseBody (vis–hid g_in = 3, hid–hid g_rec = 1, scaled by 1/√fan-in; \|N\| vs N couplings; no bias; vis–vis 0), R = 16 chains, hard-clamped cue, features ⟨cos, sin⟩ of hidden phases over 50 steps after a 150-step burn; linear softmax readout, Adam lr 1e-2 | 800 learned + 138 fixed | body ledger; W_param = 0 exactly |
| `F_kv` | stores samples (uint8 angles, capacity 4096, reservoir sampling or FIFO); weights exp(κ_obs Σ_obs cos(cue − x)), top-k; von Mises (or histogram) density of neighbours' targets per bin; Laplace (n_eff p + α)/(n_eff + 16α). (κ_obs, k, κ_tgt, α) are chosen from 420 candidates by prequential scoring on the stream (discount 0.998) | 6 bytes per sample + 3360-byte score table | None |

**Measured (VAL unless marked; T1 world seed 0 unless marked; one learner seed; val Bayes 0.562).**

| run, 3000 samples | T1 val bits |
|---|---|
| F_kv default | 0.538 ± 0.041 (paired gap to Bayes +0.024 ± 0.012) |
| F_kv test split | 0.648 vs Bayes 0.681 (gap +0.033 ± 0.008) |
| F_kv world seeds 1, 2 (val) | gaps +0.035 ± 0.010 and +0.033 ± 0.011 |
| D_backprop default | 0.471 ± 0.047 |
| D, lr 3e-3 / hidden [12] / [8, 8] | 0.438 / 0.449 / 0.479 |
| D, mask_mode random | 0.402 |
| E_reservoir_pos (n_burn 50 / 150 / 300) | 0.275 / 0.285 / 0.285 |
| E_reservoir_signed (n_burn 50 / 150 / 300) | 0.321 / 0.346 / 0.362 |
| E_signed complex | 0.359 (n_burn 50) |
| A1_replica (§8, for reference) | 0.268 ± 0.051 |

- **T1 is easy for lookup.** F_kv lands within about 0.03 bits of Bayes on three world seeds, so T1
  leaves no memory headroom. F, D and both reservoirs all score above A1_replica on T1 val at
  defaults.
- **T3 (val_heldout, diagnostics only; factorised Bayes 0.709; E at default n_burn 150):**
  - D: +0.357;
  - E_signed: +0.381;
  - E_pos: +0.065;
  - F_kv: +0.029, consistent with whole-pattern lookup failing by design;
  - A1_replica (§8): −0.121.
- **T3 in-distribution val:** D 0.587, E_signed 0.500, E_pos 0.324, F_kv 0.717 (factorised Bayes
  0.713).
- **T2 (val):**
  - A_after_B: D −2.30, E_pos −1.11, E_signed −1.10 (all forget), F_kv +0.34 (its
    reservoir-sampled memory keeps A).
  - A′_after_A′: D 0.611, E_pos 0.060, E_signed 0.315, F_kv 0.577 (Bayes 0.854).
  - F with FIFO and capacity 1000: A_after_B −1.89, A′ +0.758.
- **E ledgers are large.** Q ≈ W_clamp ≈ 4e5 per 1000 samples over 16 chains (about 25 k_B per
  chain-sample, against 0.74 per clamped chain-sample for A1). Injection work scales with g_in².
  closure_rel ≈ 2e-3.
- **E train/predict feature mismatch.** Persistent chains relax slowly from the previous sample's
  state. The rms difference at the same cue is 0.12 (pos) and 0.16 (signed) at n_burn 150, against
  0.086 and 0.145 for pure estimator noise.
- **Memory accounting.** memory_bytes excludes optimizer state (D `optimizer_state_bytes()`) and
  chain states (E `state_bytes()`), as for A1. F's `capacity` is a matching constraint for the
  runner, not in hp_space; a larger capacity always wins on val. A1's default memory is 2736 B, the
  same as about 456 uint8 samples before the score table.

---

## Stage-1 runner (`run_stage1.py`) and cost estimate (`scripts/estimate_stage1_wall.py`)

The module docstring is the full spec, and `definitions` in every output JSON repeats it.

**Protocol for one task (or several with `--task T1,T2,T3`, sharing one pool):**

1. **Symmetric selection.** Each arm's candidates are the first k entries of one fixed
   permutation of its `hp_space` (`--selection-seed`, the same for every arm). The draw is nested
   in k, and arms on the same 72-entry grid get identical candidates.
   - Every candidate is trained with learner seed 1000.
   - It is scored on val: T1 val; T2 the mean of the 4 eval-point val sets; T3 in-distribution
     val.
2. **Final runs.** The winner is retrained with learner seeds 0..n-1 and scored on test (T2 at
   every eval point).
   - Each seed also gets an untrained-state test score, with the same predict rng.
   - The predict rng is shared by all arms at a given seed.
3. **Intervention nulls.** A1_replica's trained couplings get `spectrum_null_params` and
   `timeconstant_null_params` (`--null-draws` each). The comparison is paired and uses the same
   rng.
4. **Tied arms.** By default, `G_heat_matched` and `I_shuffled` run A1_replica's selected hp
   rather than their own selection.
   - Reason for G: its shadow must reproduce the reported A1_replica run. The JSON check
     `checks.G_shadow_equals_A1_replica_heat` gave |dQ| = 0 on T1/T2/T3.
   - `--untie` restores independent selection.
   - `--tie B_precise` is available but off.
5. **Runner contract.** D, E and F get `cfg['target_idx']` from the task.
   - F_kv keeps capacity 4096, which is NOT memory-matched; use `--kv-capacity`.

**Efficiency** is I_nats / (dS_med / n_stream), in nats per target coord per (k_B per training
sample). The numerator is ln2 × test bits against the train-stream prior. dS_med = Q_bath / T
over all chains during observe().

- Companions: `efficiency_gain` (the numerator is the gain over the untrained state) and
  `efficiency_per_chain`.
- This is not the Goldt–Seifert η, and the draft's η ≤ 1 gate does not apply to it.

**Outputs:**

- one JSON per task (selection table, per-seed results with ledgers and timings, summaries,
  Bayes ceilings, checks);
- `*_items.npz` with per-item test bits, for paired analyses.

**Cost** (measured 2026-09-22 with 8 parallel workers under an external load average of about
25–60; `results/stage1/bench_costs*.json`):

- B_precise takes 118 / 286 / 388 ms per sample at n_hid 6 / 12 / 24 (wall). That is 63–67% of
  all compute.
- Every oscillator arm's predict costs about 10–20 ms per item.
- Projected full stage 1 (T1 + T2 + T3, stream 3000, k 6, 3 seeds, 3 null draws, 8 workers):
  - 64 min packed at the measured load;
  - 37 min on an unloaded machine (CPU-seconds proxy);
  - 88 / 48 min if the three tasks run sequentially.
