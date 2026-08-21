# JOINT SPATIAL–TEMPORAL BKT REPLICATION PREREGISTRATION

**Preregistration ID:** `LM-BKT-ST-JOINT-2026-08-20`

**Date:** 2026-08-20

**Status:** **DRAFT · UNEXECUTED · EXECUTION NOT AUTHORIZED**

**Machine-readable freeze:**
`experiments/lm_core/critical_memory_bkt/joint_prereg.json`

**Structural checker:**
`experiments/lm_core/critical_memory_bkt/check_prereg.py`

This is the missing one-body experiment. Spatial correlation, temporal correlation, relaxation
time, helicity, energy, vortex density, and global order are all read from the **same fresh
trajectories**. It asks whether the power-law memory signal and the spatial BKT/QLRO signal actually
cohabit the same finite-size operating region, and whether their exponents satisfy a separately
tested dynamic-scaling relation.

It does not assume that spatial QLRO implies temporal memory. It does not rename autocorrelation as
semantic memory. It does not force the helicity amplitude to `2/π`. It does not turn a censored
relaxation crossing into the end of the record and call that a measurement.

The machine JSON is authoritative wherever prose and JSON disagree. The checker validates the
design surface only; it does not authorize or run the experiment.

---

## 1. Why this run exists

The existing record contains real but separate pieces:

- `EDGE_MEMORY_V2` found a calibrated temporal power-marginal phase on fresh chains.
- the helicity programs separately localized and probed the lattice edge;
- the formal Green and McBryan–Spencer work concerns spatial equilibrium correlations;
- `PowerLawMemoryHorizon.lean` proves what a temporal power envelope buys in integrated
  persistence;
- `SpatialTemporalMemoryBridge.lean` makes the dynamic-scaling and task-readability bridges
  explicit.

Separate runs cannot establish that the spatial and temporal effects occur on the same physical
sample, at the same bare coupling, with a common dynamic exponent. Nor can they distinguish a real
absence of a crossing from a trajectory too short to observe it. This run repairs those seams.

Hypothesis bindings are frozen to:

- `LMHYP-0006` — critical temporal retention carrier;
- `LMHYP-0020` — spatial BKT/QLRO bridge;
- `LMHYP-0021` — spatial–temporal dynamic-scaling bridge.

No hypothesis identifier is created or mutated here. This scratch artifact supplies an executable
design for the already registered intake descendant
`docs/intake/SEQUENTIAL_CRITICAL_PHYSICAL_LEARNING_2026-08-20/05a_spatial_temporal_bkt_joint_replication.json`.

---

## 2. Object dictionary: same number is not the same object

| Name | Symbol | Role |
|---|---:|---|
| Bare lattice control | `β = K/D`, here `D=1` | knob on the square-lattice Langevin model |
| Spatial exponent | `η` | fitted from equal-time `G_L(r)` |
| Dynamic exponent | `z` | fitted from censored `τ_q(L) ∼ L^z` |
| Temporal exponent | `α` | fitted independently from co-rotating `C_L(t)` |
| Helicity/stiffness read | `g=βΥ̃=Υ/D` | renormalized response observable |
| Universal comparison | `2/π` | post-fit comparison for free helicity amplitude only |
| Persistence horizon | `Σ_{t<T} C(t)` | finite integrated carrier persistence |
| Task readout | task-specific fidelity | **not measured by carrier autocorrelation** |
| NPD | coherence-gated recursive graph depth | optional structural diagnostic only |
| Effective rank | spectrum-dependent coordinate | optional diagnostic only |
| Protected rank | dimension of a certified protected memory span | requires its own learning protocol |

The tested scaling relation is

\[
\alpha \stackrel{?}{=} \frac{\eta}{z}.
\]

It is never imposed in the spatial, temporal, or relaxation fits. Equality is adjudicated only
after all three estimates and uncertainties exist.

---

## 3. Fresh physical cohort

The model is the periodic two-dimensional cosine XY lattice with overdamped Langevin dynamics,
Euler–Maruyama step `dt=0.02`, noise `D=1`, and therefore bare `K=β`.

Frozen cohort:

- sizes `L = {32,48,64,96,128}`;
- bare couplings
  `β = {0.80,0.95,1.05,1.10,1.12,1.14,1.18,1.30,1.60}`;
- fresh seeds `{271,277,281,283}`, disjoint from prior `{101,102,103,104}`;
- ordered and disordered initializations for every `(L,β,seed)`;
- `30,000` anneal steps;
- burn schedule `{80k,120k,180k,300k,480k}` by increasing `L`;
- `12,000` production samples at stride `10`.

Both initialization trajectories must independently pass stationarity and then agree at their
endpoints within the frozen standardized tolerance. Their admitted samples are pooled **within the
seed**; the ordered/disordered pair, not an individual frame, is the seed-bootstrap unit.

The schedule is deliberately finite. A slow cell that cannot equilibrate or cannot show its
crossing is censored. It is not silently converted into short memory.

---

## 4. The same-chain covenant

Every admitted trajectory emits all of the following from identical production samples:

1. spatial `G_L(r)`;
2. temporal `C_L(t)`;
3. all `τ_q(L)` values derived from that `C_L(t)`;
4. helicity moments;
5. energy;
6. vortex density;
7. global order `r`.

The trajectory identifier includes model version, `L`, `β`, seed, initialization, integrator,
`dt`, anneal, burn, sample count, stride, and an append-only sample-chunk digest.

**Coupled censoring is mandatory.** If a trajectory is rejected for stationarity, every observable
from that trajectory is rejected together. It is forbidden to keep its attractive spatial curve
while dropping its ugly helicity trace, or vice versa.

This is the load-bearing experimental bridge: colocation means the observables survived together
on the same matter, not merely that two different runs produced compatible plots.

---

## 5. Spatial channel: `G_L(r)` and `η`

For each admitted production frame,

\[
G_L(r)=\left\langle
\cos\!\left(\theta_x-\theta_{x+r}\right)
\right\rangle_{x,\,\mathrm{axis},\,\mathrm{time}}.
\]

Distances use the torus chord

\[
d_L(r)=\frac{L}{\pi}\sin\left(\frac{\pi r}{L}\right),
\]

over the frozen window `r=2,…,floor(L/4)`, requiring at least seven positive points.

Two free-amplitude families compete:

\[
G_{\rm power}(r)=A_s d_L(r)^{-\eta},\qquad
G_{\rm exp}(r)=A_e e^{-d_L(r)/\xi}.
\]

The spatial power flag requires:

- `AICc_exp − AICc_power ≥ 6`;
- the seed-bootstrap 95% interval for `η` lies inside `[0.02,0.50]`;
- all positivity/window gates pass.

This is a finite-window algebraic classification. It is not a mathematical lower-bound theorem for
the infinite-volume XY model.

---

## 6. Temporal channel: `C_L(t)`, `α`, and the finite horizon

The zero-mode-safe observable is the co-rotating single-site autocorrelation

\[
C_L(t)=\left\langle
\cos\!\left(
[\theta_i(s+t)-\phi(s+t)]-[\theta_i(s)-\phi(s)]
\right)
\right\rangle_{i,s},
\]

where `φ(s)` is the instantaneous circular mean. The estimator uses the exact number of available
time origins at every lag: no zero padding and no biased fixed-denominator tail.

Fits use lags from two sample intervals through one quarter of the admitted record, with at least
500 time origins. Two free families compete:

\[
C_{\rm power}(t)=A_t(1+t/t_0)^{-\alpha},\qquad
C_{\rm exp}(t)=B_t e^{-t/\tau}.
\]

The temporal power flag requires:

- `AICc_exp − AICc_power ≥ 6`;
- the seed-bootstrap 95% interval for `α` lies inside `[0.01,1.25]`.

Before real-data unblinding, the exact estimator and classifier must pass the frozen synthetic
battery:

- planted powers `α={0.04,0.25,0.75,1.20}`;
- planted exponentials `τ={8,32,128}`;
- absolute exponent error at most `0.05`;
- correct-family rate at least `0.90`;
- temporal block-shuffle false-power rate at most `0.10`.

The reported integrated horizon is always finite-cutoff

\[
H_T=\sum_{t<T} C_L(t).
\]

No finite simulation earns an “infinite memory” token.

---

## 7. Relaxation channel: censored `τ(L)` and `z`

For each `q∈{0.8,0.6,e^{-1}}`, define `τ_q` by the first bracketing interval in which
`C_L(t)` crosses `q C_L(0)`.

- An observed crossing contributes its bracketing interval.
- An absent crossing is **right-censored** at the maximum admitted lag.
- Replacing an absent crossing by the record cap is forbidden.

The joint censored model is

\[
\tau_q(L)=a_q L^z,
\]

with one shared `z` and a free amplitude `a_q` for each level. The fit uses interval/right-censored
likelihood and seed-pair bootstrap. At least three sizes are required; four are preferred. Resolved
level-specific estimates must agree with the shared estimate within
`max(0.35, 2 SE_q)`.

If spatial and temporal power flags colocate but fewer than three sizes supply usable relaxation
information, the result is **`Z-CENSORED`**, not a failed scaling law.

---

## 8. Dynamic-scaling test

After independent fits, test

\[
\left|\alpha-\frac{\eta}{z}\right|
\le
\max\!\left(
0.05,
2\sqrt{
SE_\alpha^2+
(SE_\eta/z)^2+
(\eta SE_z/z^2)^2}
\right).
\]

The spatial and temporal transition-region estimates must colocate within `|Δβ|≤0.04`. Neither
the relation nor the colocation tolerance may be changed after seeing the fresh cohort.

A pass says that this observable is empirically compatible with the frozen dynamic-scaling bridge.
It does not say `z` is universal, and it does not turn carrier persistence into task readability.

---

## 9. Helicity channel: free amplitude, no `2/π` magnet

The same production frames supply the helicity response

\[
g(L,\beta)=\beta\widetilde{\Upsilon}=\Upsilon/D.
\]

The primary surface is

\[
g(L,\beta)=
A_{\rm crit}\!\left(1+\frac{1}{2(\log L+C)}\right)
+S(\beta-\beta_c)+Q(\beta-\beta_c)^2,
\]

with **all five parameters** `Acrit,C,S,Q,βc` free. Frozen broad physical bounds appear in the JSON.
The universal number `2/π` appears nowhere in the fit, locator, prior, or bound. Only after the
free-amplitude seed bootstrap is complete is the 95% interval for `Acrit` compared with `2/π`.

Resolution requires at least four sizes and a 95% interval width no larger than `0.22`. Synthetic
amplitudes `{0.50,2/π,0.80}` must be recovered without snapping to the universal value.

This is an empirical universality fingerprint. The exact jump value for the interacting model
remains outside the Lean theorem and outside what a finite simulation can prove.

---

## 10. Stationarity, censoring, and anti-oracle gates

Each trajectory is split into four production blocks. Energy, vortex density, helicity, and global
order must satisfy:

- split-half standardized difference `≤0.25`;
- absolute linear drift across the record `≤0.10` pooled standard deviations;
- rank-normalized `R-hat≤1.05` across seed/start chains;
- bulk ESS `≥400`;
- ordered/disordered endpoint difference `≤0.25` pooled standard deviations.

At least three admitted seed pairs are required per `(L,β)` cell. Fewer than four uncensored sizes
makes a `β` unresolved for joint finite-size adjudication.

Calibration, provenance, same-chain identity, or coupled-censor failure emits **`INVALID`**. Ordinary
stationarity failure censors the affected trajectory/cell; it is never counted as evidence for an
exponential short-memory phase.

Analysis windows, thresholds, exclusions, model families, and the token decision order are frozen
before execution. No manual “pretty interval” may replace them.

---

## 11. Off-critical and instrument controls

The hot controls `β={0.80,0.95}` are expected to favor finite spatial correlation length,
exponential temporal decay, and saturating integrated horizon. They are scientific controls, not
excuses to invalidate an inconvenient result.

The cold controls `β={1.30,1.60}` may remain algebraic throughout the low-temperature QLRO phase.
They are positive phase controls, not transition-specific negatives. Treating the deep-cold phase
as if it must be exponential would bake the desired edge story into the test.

Instrument negatives are:

- temporal time-origin block shuffle;
- spatial site permutation;
- planted exponential synthetic processes.

Control outcomes are reported verbatim. They are never relabelled after the real curves are seen.

---

## 12. Frozen mutually exclusive outcomes

The machine applies this decision order:

1. **`INVALID`** — calibration, same-chain, coupled-censor, or global stationarity contract failed.
2. **`Z-CENSORED`** — spatial and temporal power colocated, but the relaxation ladder could not
   resolve `z` without cap imputation.
3. **`JOINT-CONFIRMED`** — valid; spatial and temporal power colocated; `z` resolved; the independent
   `α≈η/z` test passed; and the colocated free-amplitude helicity edge had an `Acrit` interval
   containing `2/π`.
4. **`SPATIAL-ONLY`** — only the spatial primary channel passed.
5. **`TEMPORAL-ONLY`** — only the temporal primary channel passed.
6. **`HELICITY-ONLY`** — only the helicity primary channel passed.
7. **`NULL`** — none of the three primary channels passed.
8. **`PARTIAL`** — every remaining valid case: two channels without the third, non-colocation,
   dynamic-scaling mismatch, or a resolved free helicity amplitude excluding `2/π`.

This priority makes the tokens exhaustive and mutually exclusive. All component booleans and
intervals are still reported, so `PARTIAL` cannot hide which plank broke.

---

## 13. Output and custody contract

A future runner must write:

- append-only raw sample chunks or an append-only cryptographic chunk manifest;
- exact code, prereg, environment, and parameter hashes;
- per-trajectory stationarity and censor receipts;
- a same-chain identity/coupled-censor receipt;
- spatial, temporal, relaxation, dynamic-scaling, and helicity fit receipts;
- all bootstrap distributions or deterministic reconstruction seeds;
- the frozen primary token plus every secondary diagnostic.

No verdict file may exist before the prereg commit. This document currently authorizes **no run**.

---

## 14. Honest ceiling

Even `JOINT-CONFIRMED` would establish only a strong empirical bridge on this finite lattice:
spatial algebraic order, temporal algebraic persistence, critical slowing, and a compatible
free-amplitude helicity fingerprint coexist on the same trajectories and satisfy the preregistered
dynamic relation within uncertainty.

It would not prove:

- the rigorous BKT transition or exact Nelson–Kosterlitz jump;
- a two-sided infinite-volume XY correlation theorem;
- the missing finite-torus logarithmic Green and contour-shift premises in Lean;
- semantic memory, protected-rank growth, or task readability;
- growth of NPD or effective rank;
- unlimited capacity in fixed finite matter.

Those are other tunnels in the warren. This experiment’s job is smaller and load-bearing: find out
whether space, time, and stiffness are singing from the same piece of matter—or merely rhyming in
separate notebooks.
