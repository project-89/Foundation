# THE T-MEM CAPACITY THEOREM — temporal memory is governed by the medium's autocorrelation kernel (2026-07-05)

**The temporal analogue of FiniteTempEP: *time lives in the MEDIUM, learning stays LOCAL.*** For a
stationary reservoir with autocorrelation kernel `C(t)`, a linear/local readout's recoverable-past
memory is set by `C` — not by the readout. The two ends of the arc are two branches of ONE theorem:
the **deep-basin vehicle** (branch-4 carry deficit; exponential `C`, **bounded** horizon) and the
**QLRO edge** (`EDGE_MEMORY_V2_VERDICT`; power-law `C`, **divergent** horizon). This document states
the standard capacity theory, derives the exponential-vs-power-law split, verifies it numerically, and
states the honest ceiling (a fixed kernel cannot manufacture task-specific temporal features).

**Label discipline (never round up; a null is a result):**
`STANDARD` = cited prior theory · `DERIVED` = proven here from elementary summation · `NUMERIC` =
verified in `experiments/ep_kuramoto/tmem_capacity_check.py` · `MEASURED` = read from a certified rig ·
`CONJECTURAL` = flagged, not established. Both-way falsifiers are named. This is a **theory + numeric**
doc (M1: "no lake"); it is **NOT a gated substrate-verdict** — it makes no new physics claim, it
verifies elementary scalings and reproduces the already-certified `edge_memory_v2` α's.

---

## 0. The framing — the temporal analogue of FiniteTempEP

FiniteTempEP (kernel-certified, `Foundation/.../FiniteTempEP.lean`; `EP_KURAMOTO_2026-07-02.md`) is a
statement about **spatial** credit: the loss gradient at each coupling is a **local two-phase
(free/nudge) contrast** — the equilibrium *physics of the medium* does the credit assignment, the
learning rule stays local, no backprop. The `EP_VEHICLE_VERDICT` confirmed it end-to-end
(`cos(ĝ_EP, ĝ_implicit) = 1.0000000`, `EP_VEHICLE_VERDICT_2026-07-04.md:53`) and localized its **only**
deficit to the **recurrent carry** — cross-block *temporal* credit, which the equilibrium theorem does
not address (`:66`, deficit `0.083 → 0.028` on carry-reset ablation).

The T-MEM theorem is the **temporal** counterpart of the same idea. In the reservoir-computing paradigm
(the "option (iv)" of `TOPOLOGICAL_ELIGIBILITY_TRACE_2026-07-04.md:§4`; `HARMONIC_SECTOR_FRONTIER_2026-
07-04.md:§8` "read the circulation you don't train"), the **medium** holds the temporal structure —
encoded in its autocorrelation kernel `C(t)` — and the **readout** stays **local/linear**. FiniteTempEP:
the equilibrium correlation-difference is the spatial credit. T-MEM: the medium's autocorrelation `C(t)`
is the temporal capacity. In both, the *physics of the substrate* does the work a backprop pass would
otherwise do; the learning stays local.

> **The theorem (informal).** Train a linear/local readout on a stationary reservoir whose (normalized)
> autocorrelation is `C(τ)`, `C(0)=1`. Then the recoverable-past **horizon** is a functional of `C`:
> exponential `C ⇒` a bounded horizon `~ τ`; power-law `C(τ)~τ^{-α}` with `0<α<1 ⇒` an **unbounded**
> horizon that grows with the observation window as `T^{1-α}`. The reservoir does not choose *which*
> temporal features to expose — that is the fixed-kernel ceiling (§6).

---

## 1. Setup and the three capacity notions (state exactly which claim holds for which)

Discrete time `t ∈ ℤ`. A stationary reservoir produces a state `x(t) ∈ ℝ^N` (or a scalar observable
`z(t)`), driven by an i.i.d. scalar input `u(t)` (mean 0, var 1). The **normalized autocorrelation** of a
scalar reservoir observable is `C(τ) = ⟨z(t) z(t+τ)⟩ / ⟨z²⟩`, `C(0)=1`. "Matched variance" throughout
means we compare kernels at `C(0)=1`, so the comparison is about the **shape** of `C`, not its scale.

The three notions the literature and this arc use are **distinct**, and the theorem's claims attach to
different ones — this is the crux the task demands be made explicit:

- **N1 — Jaeger reconstruction capacity.** `MC_k = max_w corr²(w·x(t), u(t−k)) = p_k^T R^{-1} p_k`,
  with `p_k = ⟨x(t) u(t−k)⟩`, `R = ⟨x xᵀ⟩` (the "input-driven correlation calculation", Jaeger 2002).
  Total `MC = Σ_{k≥1} MC_k`. **Reconstructing the past WHITE INPUT.**
- **N2 — persistence / integrated horizon.** `τ_int(T) = Σ_{k=1}^{T} C(k)` (windowed integrated
  autocorrelation time; `τ_int(∞)` is the standard integrated correlation time). `H_ε = max{k : C(k) ≥
  ε}` (the ε-resolution horizon). Properties of `C` **alone** — the medium's own memory depth, and the
  right notion for reconstructing/tracking a **PERSISTENT (autocorrelated) target** (a slow latent, an
  integrated/accumulated signal).
- **N3 — task-family / temporal-feature capacity.** The set of temporal functionals of the input
  history a linear readout on `x` can realize — the RC expressivity, FIXED by the kernel (§6).

**Where each theorem-claim lands (the required table):**

| notion | object | exponential `C` | power-law `C(τ)~τ^{-α}`, `α<1` | verdict |
|---|---|---|---|---|
| N1 total | `Σ_k MC_k` | `≤ N` (bounded) | `≤ N` (bounded) | **Jaeger ceiling, BOTH** (honest) |
| N1 horizon@ε | `max{k: MC_k≥ε}` | `~ (τ/2)·ln(1/ε)` (log) | `~ ε^{-1/(1+α)}` (power) | power advantage = **horizon** |
| **N2 integrated** | `τ_int(T)=Σ_{k≤T}C(k)` | `~ τ` (**bounded**) | `~ T^{1-α}` (**DIVERGES**) | **the third-kind advantage** |
| N2 horizon@ε | `max{k: C(k)≥ε}` | `τ·ln(1/ε)` (log) | `(c/ε)^{1/α}` (power) | qualitative jump |
| N3 features | processing capacity | `≤ N` fixed | `≤ N` fixed | **fixed-kernel ceiling** (Dambre) |

**The headline `T^{1-α}` divergence is an N2 statement — persistence / correlated-target — NOT N1-total.**
Input-reconstruction *total* capacity is bounded by `N` in *both* regimes (§2, §3.3); its advantage is
the horizon-at-resolution. The unbounded advantage is the medium's persistence depth, which is what a
substrate that must track slow context and accumulate evidence actually needs.

---

## 2. STANDARD — the linear memory-capacity theory (Tier 1, cited)

- **Jaeger (2002), GMD Report 152 — memory capacity.** For an ESN driven by i.i.d. input, define `MC_k`
  as above (the R² of the optimal linear reconstruction of `u(t−k)`). The **total** `MC = Σ_k MC_k ≤ N`,
  the number of linearly independent reservoir units; for a linear reservoir with independent modes it
  saturates, `MC = N`. `[STANDARD]` — this is the exact functional N1 and the `≤ N` bound.
- **White, Lee & Sompolinsky (2004), PRL 92:148102; Ganguli, Huh & Sompolinsky (2008), PNAS
  105:18970 — the Fisher Memory Curve.** For a linear network driven by a noisy signal, the **Fisher
  Memory Curve** `J(k)` is the Fisher information the current state carries about the input `k` steps
  back (the SNR-based memory trace). Total Fisher memory `J_tot = Σ_k J(k) ≤ N` for normal networks; the
  *shape* `J(k)` is the discriminating object, and **non-normal** networks can amplify specific delays.
  `[STANDARD]` — establishes that the memory *curve* (not just the total) is the physics, and that its
  **tail shape** is what a critical medium buys.
- **Boedecker, Obst, Lizier, Mayer & Asada (2012), Theory in Biosciences 131:205 — edge-of-chaos.**
  MC and information-processing metrics are **maximized at the edge of chaos** (reservoir spectral radius
  `ρ → 1`). `[STANDARD]` — but note (§3.4) edge-of-chaos is **exponential-with-large-τ**, a *bounded*
  horizon that merely grows; it is **not** the power-law/scale-free regime. The QLRO edge is a stronger
  claim than mere critical `ρ→1`.
- **Dambre, Verstraeten, Schrauwen & Massar (2012), Scientific Reports 2:514 — conservation.** The
  **total** information-processing capacity of a fading-memory dynamical system with `N` linearly
  independent state variables is **conserved and equal to `N`**; nonlinear-memory capacity trades off
  against linear-memory capacity. `[STANDARD]` — this is the honest ceiling of §6: `C` sets the
  *allocation*, never the *total*.

---

## 3. DERIVED — the exponential-vs-power-law split (Tier 2, elementary)

### 3.1 Lemma 1 (exponential medium → BOUNDED horizon)

Let `C(k) = e^{−k/τ} = ρ^k`, `ρ = e^{−1/τ}` (`0<ρ<1`). Then, by the geometric sum,

    τ_int(T) = Σ_{k=1}^{T} ρ^k = ρ(1−ρ^T)/(1−ρ)  →  ρ/(1−ρ) = 1/(e^{1/τ}−1) = τ − 1/2 + O(1/τ).

The integrated horizon **saturates**, bounded by `~ τ`. The ε-horizon `H_ε = max{k : ρ^k ≥ ε} =
τ·ln(1/ε)` is **logarithmic** in the resolution. `[DERIVED — geometric series]`. *(Numeric: `τ_int(∞) =
99.00` for `ρ=0.99`, `τ_c=99.5`, exactly `τ−½`; §4.)*

### 3.2 Lemma 2 (power-law medium → DIVERGENT horizon)

Let `C(k) = c·k^{−α}`, `0<α<1`. By Euler–Maclaurin / integral comparison,

    τ_int(T) = c·Σ_{k=1}^{T} k^{−α} = c·[ T^{1−α}/(1−α) + ζ(α) + ½T^{−α} + O(T^{−1−α}) ],

with `ζ(α)` the (finite, negative for `0<α<1`) analytic continuation of the zeta function. The leading
term `T^{1−α}/(1−α) → ∞`: the integrated horizon **diverges**, and truncated at window `T` grows with
observation-window exponent **`1−α`**. The ε-horizon `H_ε = (c/ε)^{1/α}` is a **power** of `1/ε` — a
qualitative jump over the exponential's logarithm. `[DERIVED — Euler–Maclaurin]`. *(Numeric: the
windowed log-log slope of `τ_int(T)` matches `1−α` to 3 decimals across `α ∈ {0.060, 0.088, 0.127,
0.300}`; §4.)*

**This is the quantified "third kind of memory."** As `α → 0` the exponent `1−α → 1`: the memory depth
grows **linearly** with the observation window — an (almost) perfect integrator that weights all past
epochs nearly equally. The measured QLRO plateau (`α` down to `0.027`, §5.2) sits in exactly this
near-perfect-integration corner.

### 3.3 The N1 reconstruction memory function — the honest non-triviality

For a scalar observable `z(t) = Σ_{s≥0} ψ_s u(t−s)` with `Σψ² = 1` (unit variance),
`MC_k = corr²(z(t), u(t−k)) = ψ_k²`. Two regimes, matched variance:

- **exponential (AR(1)):** `ψ_s = √(1−ρ²)·ρ^s ⟹ MC_k = (1−ρ²)ρ^{2k}` — a **cliff**, decay rate `2/τ`;
  `Σ_k MC_k = ρ² < 1`.
- **power-law (ARFIMA(0,d,0), `d=(1−α)/2`):** `ψ_s ~ s^{d−1} = s^{−(1+α)/2} ⟹ MC_k ~ k^{−(1+α)}` — a
  **polynomial tail**, but **one power STEEPER than the autocorrelation `C~k^{−α}`**. Because `1+α>1`,
  `Σ_k MC_k` **converges** (bounded; scalar `<1`, `N`-node `≤ N`).

**So for input-reconstruction *total* capacity the power-law medium has NO unbounded advantage** — the
Jaeger `≤N` ceiling binds in both regimes (this is why the divergence claim must be attached to N2, not
N1). What the power medium buys in N1 is the **horizon at fixed readout resolution** `ε`: `H_ε^{rec} ~
ε^{−1/(1+α)}` (power) versus `(τ/2)ln(1/ε)` (log). The general `N`-node statement is Jaeger's:
`MC_k = p_k^T R^{-1} p_k`, `Σ_k MC_k ≤ rank R ≤ N`. `[DERIVED + STANDARD]`.

### 3.4 The physical bridge — why criticality gives a power-law kernel

A power-law `C` is **not** a single large timescale (edge-of-chaos, `ρ→1`, exponential-with-huge-τ). It
is a **scale-free spectrum of relaxation times**: with relaxation-time density `ϱ(τ) ~ τ^{−(1+α)}` on
`[τ_min, ∞)`,

    C(t) = ∫ dτ ϱ(τ) e^{−t/τ}  ~  t^{−α}     (Tauberian, for t ≫ τ_min).

A **critical medium has excitations at all timescales** — that is precisely a scale-free relaxation
spectrum — so criticality/QLRO produces power-law `C`, distinguishing the third kind of memory from a
merely large single `τ`. `[DERIVED — Tauberian; STANDARD superposition-of-exponentials]`. The numeric
leaky-integrator bank (§4, Part B) realizes this superposition explicitly.

---

## 4. NUMERIC verification (`tmem_capacity_check.py`, full run PASS, 58.7 s)

All eight both-way falsifiers PASS (`tmem_capacity_check_results.json`, deterministic). Synthetic
reservoirs, matched variance `C(0)=1`: exponential = AR(1); power-law = ARFIMA(0,d,0) with exact
Hosking(1981) `ψ`/ACF, `α = 1−2d`. Estimator = the `edge_memory_v2` unbiased `/(N−t)` ACF convention
(`edge_memory_v2.py:337`), mirrored — so the check also validates that estimator on ground truth
(rhymes with the G2 calibration battery).

**Part A (N2 — the headline), theoretical (exact ACF) + empirical (generated series, 3 seeds):**

| kind | param | ACF slope (tgt) | horizon slope `1−α` (tgt) | verdict |
|---|---|---|---|---|
| EXP | ρ=0.50 | — | `+0.100` → `τ_int(∞)=1.00=τ_c−½` | **BOUNDED** ✓ |
| EXP | ρ=0.90 | — | `τ_int(∞)=9.00` | **BOUNDED** ✓ |
| EXP | ρ=0.99 | — | `τ_int(∞)=99.00` (plateau_gap 0.000) | **BOUNDED** ✓ |
| POW | α=0.060 | `−0.060` (`−0.060`) | `+0.940` (`+0.940`) | **DIVERGES** ✓ |
| POW | α=0.088 | `−0.088` (`−0.088`) | `+0.912` (`+0.912`) | **DIVERGES** ✓ |
| POW | α=0.127 | `−0.127` (`−0.127`) | `+0.873` (`+0.873`) | **DIVERGES** ✓ |
| POW | α=0.300 | `−0.300` (`−0.300`) | `+0.701` (`+0.700`) | **DIVERGES** ✓ |

The horizon log-log slope equals `1−α` to **3 decimals**. Empirical (generated-series) ACF and horizon
slopes reproduce the theory within seed scatter — the generator + `edge_memory_v2`-style estimator are
faithful.

**Part B (N1 — cliff vs tail + honest ceiling):**
- scalar `MC_k` EXP: `log MC_k` slope `−0.2107 = 2·ln(0.9)` exactly — the cliff; `Σ MC_k = 1.0000`.
- scalar `MC_k` POW (α=0.127): log-log slope `−1.125` (tgt `−(1+α)=−1.127`) — the tail, **steeper than
  the ACF**; `Σ MC_k = 1.0000` — **bounded even in the power regime** (the honest N1 point).
- ε-horizons (α=0.127 vs ρ=0.9): `@ε=1e-4` exp `H=36` vs **power `H=481`**; the power horizon is far
  deeper and grows as a power of `1/ε`.
- leaky bank (`N=60`, Cauchy `R_ij=1/(1−a_i a_j)`, scale-free `τ_i` spectrum): `Σ MC_k` = exp `2.57`,
  power `15.6`, **both `≤ N=60`** (Jaeger/Dambre ceiling holds) — the power bank spreads the **same**
  budget over `H@1e-3 = 2224` vs exp `60`: **reallocation, not manufacture.**

**Part C (measured anchor):** reproduces `edge_memory_v2` (read live from `edge_memory_v2_results.json`).

**All checks PASS** including the both-way falsifiers: exp must *saturate* (not grow) AND power must
*grow as `T^{1-α}`* (not saturate); `Σ MC_k ≤ N` for both; power horizon `>` exp horizon; measured `τ_e`
explodes with QLRO.

---

## 5. The two MEASURED anchors — one theorem, two branches

### 5.1 Deep-basin vehicle = the EXPONENTIAL / bounded branch

The recurrent vehicle is run at `ω=0, T=0` — **fixed-point (bowl) dynamics** = exponential forgetting,
short `τ`. The theorem's exponential branch predicts a **bounded, short** smooth horizon, so the
cross-block smooth carry credit should be exponentially negligible. Exactly measured:
- `EP_VEHICLE_VERDICT_2026-07-04.md:66` — carry deficit `0.083`, and carry-reset ablation closes
  two-thirds of it (`→ 0.028`): the deficit lives in the recurrent carry, the between-block temporal
  credit EP's *local* rule cannot deliver.
- `BRIDGE_TEST_2026-07-04.md:220,230` — the smooth cross-block gradient is **exponentially tiny**
  (`‖Φ‖ ≈ 1.4–2.9e-5`, `‖cross‖/‖diag‖ ≈ 6e-6`); the surviving carry is a **discrete basin-flip** (π₀),
  not a smooth recoverable gradient. Consistent with a **bounded** smooth horizon: there is no long
  smooth past to read, so neither the local EP rule *nor* the backprop oracle recovers it.
- `BASIN_CREDIT_T_2026-07-04.md` — finite-T does **not** open the door (NULL-noresurrect,
  un-concentrable): the exponential/basin medium has no readable long smooth temporal credit at any T.

**Reading:** the branch-4 refutation is not a substrate failure — it is the **exponential branch of the
T-MEM theorem** on a bowl-dynamics vehicle. Bounded horizon `⇒` no long smooth temporal credit.

### 5.2 QLRO edge = the POWER-LAW / divergent branch

`EDGE_MEMORY_V2_VERDICT_2026-07-05.md` (Column A CONFIRMED, calibrated instrument, fresh seeds):
certified **power-marginal plateau** `β ∈ {1.12, 1.30, 1.60+}`, `C(t) ~ t^{−α}`
(`edge_memory_v2_results.json`, unbiased ACF `edge_memory_v2.py:317`):

| β | measured α (mean, 3 seeds) | `1−α` = horizon exponent | measured `τ_e` (1/e, time units) |
|---|---|---|---|
| 1.00 | 0.273 (marginal-unresolved) | 0.727 | 16.6 |
| **1.12** | **0.127** | **0.873** | **146** |
| **1.30** | **0.088** | **0.912** | **1029** |
| **1.60** | **0.060** | **0.940** | **≥2000 (censored)** |
| 2.00 | 0.047 | 0.953 | ~1757 |
| 3.00 | 0.028 | 0.972 | ≥2000 (censored) |

BULK reference (`β ≤ 0.8`): `α ~ 1.5–2.8` (steep), `τ_e ~ 0.5–2` (fast exponential). **The measured 1/e
memory time `τ_e` is the empirical horizon proxy, and it EXPLODES** — `O(1)` in the bulk to `146 →
1029 → ≥2000` (censored at the record length) as `α → 0` — exactly the theorem's divergent branch
(`H_ε = (c/ε)^{1/α}`). The Edge Law / homeostat (`EDGE_LAW_PINNING_2026-07-04.md`; `TPD_THEOREM`) holds
the substrate **at this edge** = in the **power-law / divergent-horizon phase**.

- **Honest on the exponent.** The verdict's `α ≈ η/2 = 1/(4πβ)` is a spin-wave *hypothesis band*
  (`edge_memory_v2.py:45`). Measured vs `1/(4πβ)`: `β=1.12` 0.127 vs 0.071; `β=1.30` 0.088 vs 0.061;
  `β=3.0` 0.028 vs 0.027. The relation is **approximate/asymptotic — exact only deep in the QLRO phase**
  (`β ≳ 3`), with measured α running `~1.3–1.8×` the spin-wave value near the transition. The *sign and
  trend* (α ↓ as β ↑, hence horizon exponent `1−α ↑ → 1`) is the load-bearing fact; the precise `1/(4πβ)`
  law is not certified near the edge. `[MEASURED, honest]`.

**Reading:** the QLRO substrate lives in the **power-law branch**. This is why
`EDGE_MEMORY_V2_VERDICT`'s headline — "the durable-vs-differentiable tension is NOT a law; it dissolves
in the QLRO phase" — is exactly the T-MEM statement: in the power branch the horizon is unbounded (`τ_int
~ T^{1-α}`) **and** `C` is smooth/learnable — durable + differentiable + long, all at once, which the
exponential/bowl branch structurally cannot have.

---

## 6. THE HONEST CEILING — what a FIXED kernel cannot do (Tier 3, N3, the named open)

The theorem is about the **horizon**, not about **which temporal features** the medium exposes. A fixed
kernel `C` fixes the temporal-feature family:

1. **Fixed filter bank.** A fixed reservoir realizes one fading-memory filter bank; a linear readout can
   only form linear combinations of the lags `C` exposes. It **cannot** realize task-specific temporal
   features that need **input-dependent time constants** (multiplicative / nonlinear-in-history memory) —
   the time constants are set by the *medium*, not the *task*.
2. **Conservation (Dambre 2012).** Total processing capacity `= N` (linearly independent state
   variables), and nonlinear-memory capacity **trades against** linear-memory capacity. Richer temporal
   features **cost** linear-memory horizon. `C` sets the **allocation** across lags (cliff vs tail; `~τ`
   vs `~T^{1-α}`), **never the total.**
3. **Reallocation, not manufacture (verified, §4 Part B).** The power-law medium spreads the *same* `N`
   units over a longer horizon (thinner per lag: `Σ MC_k` bounded by `N` in both regimes). It does not
   create capacity; it re-weights it toward the deep past.

**The named open.** To exceed the fixed-kernel family — to select *which* temporal features to expose —
you must **move the kernel = train the medium**, which leaves the local-readout/reservoir paradigm. This
connects to `learned-K-sustains-criticality`: the homeostat picks the **phase** (power-law), and the
coupling `β` picks the **exponent** (`α ≈ 1/(4πβ)`, approximately) — but *which* `α`, and thus which
temporal features, is set by **physics, not task**. A reservoir with a fixed critical kernel **maximizes
horizon** yet **cannot task-select** its temporal computation. Closing that gap is the
`§12.8` trained-readout / winding-readout frontier (`TOPOLOGICAL_ELIGIBILITY_TRACE_2026-07-04.md:§4`,
still unbuilt) — **OPEN, not claimed here.**

*(Scope caveat — do not conflate sectors. The `HARMONIC_SECTOR §8` "fading-memory ceiling = dim H¹"
statement is about the `ω≠0` harmonic sector, which `OMEGA_VEHICLE_TEST_2026-07-04.md` showed **chaoses**
on generic coupling. The T-MEM result stands entirely on the **`ω=0` overdamped QLRO ACF**, which IS
certified — it does not depend on, and does not establish, the harmonic-sector conjecture.)*

---

## 7. What is NOT claimed / falsifiers

- **Not** an N1-total divergence: input-reconstruction total capacity is bounded by `N` in **both**
  regimes (§3.3). The `T^{1-α}` divergence is the **N2 persistence / correlated-target** notion only.
- **Not** a claim that mere edge-of-chaos (`ρ→1`) suffices: that is exponential-with-large-τ (bounded);
  the power-law/scale-free spectrum (§3.4) is a distinct, stronger regime.
- **Not** a certification of `α = 1/(4πβ)` near the edge (approximate, §5.2); the certified facts are the
  power-law *shape* and the horizon *trend*.
- **Not** a new substrate claim, not gated: this doc verifies elementary summation scalings and
  reproduces certified `edge_memory_v2` α's. `[M1: theory + numeric, no lake.]`
- **Both-way falsifiers (all PASS, §4):** exp `τ_int` must saturate (`slope ≤ 0.15`) AND power must grow
  (`slope ≥ 0.55`, and `= 1−α ± 0.06`); `Σ MC_k ≤ N` for both; power horizon `>` exp horizon; measured
  `τ_e` explodes with QLRO. A FAIL on any would refute the corresponding branch. The one smoke-mode FAIL
  (`A_exp_bounded` at `ρ=0.99`) is a window artifact (`12τ_c ≈ 1194 > smoke kmax 300`), resolved at full
  resolution — recorded honestly.

---

## Files

- `docs/TMEM_CAPACITY_2026-07-05.md` — this document.
- `experiments/ep_kuramoto/tmem_capacity_check.py` — the rig (Parts A/B/C, both-way falsifiers,
  deterministic; imports nothing from the frozen edge rigs, reads `edge_memory_v2_results.json` read-only
  for Part C).
- `experiments/ep_kuramoto/tmem_capacity_check_results.json` — full run (PASS, 8/8, 58.7 s).
- `experiments/ep_kuramoto/tmem_capacity_check_results_smoke.json` — smoke (machine check).

## References (STANDARD, verified 2026-07-05)

- Jaeger, H. (2002). *Short term memory in echo state networks.* GMD Report 152. `[MC = Σ MC_k ≤ N]`
- White, O.L., Lee, D.D., Sompolinsky, H. (2004). *Short-term memory in orthogonal neural networks.*
  Phys. Rev. Lett. 92, 148102.
- Ganguli, S., Huh, D., Sompolinsky, H. (2008). *Memory traces in dynamical systems.* PNAS 105(48),
  18970–18975. `[Fisher Memory Curve]`
- Boedecker, J., Obst, O., Lizier, J.T., Mayer, N.M., Asada, M. (2012). *Information processing in echo
  state networks at the edge of chaos.* Theory in Biosciences 131, 205–213.
- Dambre, J., Verstraeten, D., Schrauwen, B., Massar, S. (2012). *Information processing capacity of
  dynamical systems.* Scientific Reports 2, 514. `[total capacity conservation = N]`
- Hosking, J.R.M. (1981). *Fractional differencing.* Biometrika 68(1), 165–176. `[ARFIMA ψ, ACF]`
- Granger, C.W.J., Joyeux, R. (1980). *An introduction to long-memory time series models and fractional
  differencing.* J. Time Series Analysis 1, 15–29.
- Beran, J. (1994). *Statistics for Long-Memory Processes.* Chapman & Hall. `[fGn ACF ~ τ^{2H−2}]`

## PROVENANCE (2026-07-05)

Written against the certified `EDGE_MEMORY_V2_VERDICT_2026-07-05` (Column A CONFIRMED) and the
`EP_VEHICLE_VERDICT_2026-07-04` (branch-4). The numeric rig is self-contained and deterministic; Part C
reads `edge_memory_v2_results.json` live (falls back to hardcoded values with provenance if absent). No
git commit performed (per discipline). This is a theory + numeric synthesis, not a gated verdict.
