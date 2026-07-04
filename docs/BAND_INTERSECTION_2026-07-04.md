# THE BAND-INTERSECTION CHECK — does the engine's canonical operating noise sit inside the EP-viability band? (2026-07-04)

*Answers EP_GAP_LEDGER Appendix B's adopted question ("DO THE TWO BANDS OVERLAP?",
`EP_GAP_LEDGER_2026-07-03.md:178-187`). Unit conversion is DERIVED (with the convention
caveats named in §6); the viability sweep is EMPIRICAL (toy scale only). Companion artifacts:
`foundation/experiments/ep_kuramoto/band_intersection_sweep.py` +
`band_intersection_results.json`.*

**VERDICT UP FRONT: (iii) PHASE-RESOLVED NESTING — confirmed, and robust to the conversion
ambiguity.** The A9′ NOISE phase (D = 1.5) maps OUTSIDE the EP-viability band under both the
per-bond and per-node conversions — including by direct simulation at the NOISE-mapped
temperatures, where EP training fails the pre-registered criterion (though residual
half-strength descent remains — §3). CONSOLIDATE (D = 0) and ANNEAL (D = 0.05) map far inside
the viable band. "Learn best at criticality" and "EP dies hot" do not collide: criticality is a
K-side (coupling) statement, EP viability is a K/D (ratio) statement, and the A9′ cycle
time-multiplexes D at fixed K — gradient learning cold, escape hot. The architecture already
implements the resolution. Details, band placements, and the one genuine tension in §4.

---

## 1. Conventions verified (the unit conversion's foundation)

**Engine Langevin convention** (`lattice_engine/src/kuramoto.rs`):

- SDE (docstring, `kuramoto.rs:5`): dθ_i/dt = ω_i + Σ_j K_ij·sin(θ_j − θ_i) + √(2D)·ξ_i(t).
- Implementation: Euler–Maruyama with `noise_scale = (2.0 * config.noise_d).sqrt()`
  (`kuramoto.rs:111`) multiplied by `sqrt_dt` (`kuramoto.rs:79,114`), update
  θ += drift·dt + √(2D)·√dt·N(0,1) (`kuramoto.rs:115`). **σ = √(2D) confirmed, √dt correct.**
- Defaults dt = 0.05, 4 substeps/call (`kuramoto.rs:37-38`); each substep is a full EM step.
- Per-node override `per_node_noise[i]` stores the full σ_i = √(2D_i), not D_i
  (`kuramoto.rs:108-112`; `a9.rs` test asserts `expected = (2.0*d_low).sqrt()` at `a9.rs:561`).

**Toy Langevin convention** (`foundation/experiments/ep_kuramoto/sigma_dot_instrument.py`):

- dθ = −∇U dt + √(2T) dW, EM discretization `noise_scale = np.sqrt(2.0*T*dt)`
  (`sigma_dot_instrument.py:16,20,209`), dt = 0.01. **Same σ = √(2·) convention.**
- So the engine's D and the toy's T are the *same object* (unit mobility, k_B = 1 both sides).
  `ep_toy.py` itself is the T = 0 (deterministic settle) limit.

**The dimensionless invariant** (LT-18 §2.4, `18_entropy_bridge_theorem.md:114-122`): the
stationary (Gibbs) measure of the noisy Kuramoto/XY system depends only on **β_th = K/D per
bond** (up to time rescaling). dt drops out of the stationary measure entirely — engine dt=0.05
vs toy dt=0.01 differ only in O(dt) EM bias. All conversions below are made on the β_th axis.
(β_th, subscripted, to avoid collision with the EP nudge strength β_nudge = 0.1.)

**Engine canonical A9′ D values** — verified in canon LT-05 (`05_npd_growth_rate.md:354-357`):
N = 64 kNN-4 ring, **K_init = 2.0**, K_max = 10.0, **D_noise = 1.5, D_consolidate = 0,
D_anneal = 0.05**, α_inter = 0.3. Honest note: the *deployed* `a9.rs` does not hardcode this
triple — it computes per-node D at runtime from `SpectralConstants` (`a9.rs:340-343`;
CONSOLIDATE D = d_low exactly, `a9.rs:136,365`; NOISE per flags, `a9.rs:379-395`), with
d_low = K·λ₂·arccos²(τ)/(4 ln N) and d_high = K·d_max·(1−τ)/τ (degree form) at hardcoded
τ = 0.30 (`spectral.rs:33,57-58` — **not yet decalibrated to τ\* = 0.3032**). The LT-05 literal
triple is the canonical experiment protocol Appendix B asks about, and is what is converted here.

**Engine K scales** (sources): K_init = 2.0 (`05_npd_growth_rate.md:354`); K_intra ≈ 3.0
(`03_spectral_constants_derivation.md:497`; window-verified in `LT03_DECALIBRATION_2026-06-24.md`
§4); K_bulk ≈ 16/π² = 1.621 analytic, measured 1.597 ± 0.009 (`COHERENCE_FIRST_FOUNDATION.md:156`)
up to 2.17 at the z=4 free-CLR equilibrium (`KEYSTONE_Z4_PREREG_DRAFT_2026-06-24.md:280,466`).
Working range **K ∈ [1.62, 3.0]**.

**Toy coupling scale** — `ep_toy_results.json` records no W statistics (checked), so measured
directly on the seed-0 instance (`ep_toy.make_weights`, entries N(0, 0.5²) symmetric,
`ep_toy.py:53,78-84`), over the 175 trainable pairs:

| statistic | value |
|---|---|
| mean \|W_ij\| | 0.4159 |
| rms W_ij | 0.5184 |
| median \|W_ij\| | 0.3758 |
| max \|W_ij\| | 1.801 |
| per-free-node Σ_j\|W_ij\| | mean 8.06 (range 5.75–11.07) |
| trained mean \|W_ij\| (after 150 EP epochs, sweep arms) | 0.4235 – 0.4786 (+2% to +15% vs init) |

The per-bond W_typ used below is the **[mean\|W\|, rms] = [0.4159, 0.5184] band** — never a
single rounded number; every converted quantity is quoted as a range over this band.

---

## 2. The conversion table (DERIVED, caveats §6)

**Engine per-phase β_th = K/D** (K ∈ [1.62, 3.0]; point value at K_init = 2):

| A9′ phase | D (LT-05) | β_th range | β_th at K=2 |
|---|---|---|---|
| NOISE | 1.5 | **1.08 – 2.00** | 1.33 |
| ANNEAL | 0.05 | **32.4 – 60.0** | 40.0 |
| CONSOLIDATE | 0 | **∞** | ∞ |
| CONSOLIDATE (deployed: D = d_low) | K·λ₂·arccos²τ\*/(4 ln N) | **217 (K cancels)** | 217 |

(Deployed-CONSOLIDATE row and the legality band below use the canonical reference graph, the
kNN-4 ring N = 64 with TRUE λ₁ = 0.04806 — the `noise_band_cert.py` F2-corrected value, not the
doc's C64 0.0096.) The decalibration's *derived* NOISE window D ∈ (1.121, 3.179) at K = 2
(`LT03_DECALIBRATION_2026-06-24.md` §4) maps to **β_th ∈ (0.629, 1.784)** — the entire derived
NOISE window, not just the canonical point, sits at the hot end.

**The de-calibrated legality band [D_low, D_high] on the β_th axis** (formulas from
`foundation/certs/noise_band/noise_band_cert.py` at τ\* = R₀(K_BKT) = 0.30320246 per
`LT03_DECALIBRATION_2026-06-24.md` §1; R₀(2/π) recomputed = 0.30320246, and the inverse-Bessel
root at τ\* equals K_BKT = 2/π to 4e-9 — reverified this session):

| band edge | formula | β_th value |
|---|---|---|
| hot edge (Bessel D_high = πK/2, EXACT at τ\*) | β = K/D_high = 2/π | **0.6366** (K-free, graph-free) |
| spectral D_high variant | β = τ\*/(λ₁(1−τ\*)) | 9.05 (kNN-4 N=64) |
| degree D_high variant (deployed `spectral.rs:58`) | β = τ/(d_max(1−τ)) | 0.107 (d_max=4) |
| cold edge (D_low, Boltzmann form) | β = 4 ln N/(λ₁·arccos²τ\*) | **217.1** (K-free, kNN-4 N=64) |

So the legality (metastability) band, headline Bessel/Boltzmann edges: **β_th ∈ [0.637, 217]**.
Flag: the decalibration *replaced* the D_low Boltzmann form with Kramers first-passage
(D_low = ΔH_min/ln(T_obs/τ₀)); the cert's form is used here as the task specifies, with the
replacement named.

**Toy β_th at the coarse viability bracket** (W_typ band [0.4159, 0.5184]):

| toy T | β_th per bond | β_node = Σ\|W\|/T |
|---|---|---|
| 0.1 (survives) | **4.16 – 5.18** | 80.6 |
| 0.3 (dies) | **1.39 – 1.73** | 26.9 |

**Engine → toy temperature map** (T_toy = W_typ/β_th^engine):

| A9′ phase | β_th^engine | T_toy equivalent |
|---|---|---|
| NOISE | 1.08 – 2.00 | **0.21 – 0.48** (K_init=2: 0.31–0.39) |
| ANNEAL | 32.4 – 60.0 | **0.007 – 0.016** (K_init=2: 0.010–0.013) |
| CONSOLIDATE (LT-05) | ∞ | **0** |
| CONSOLIDATE (deployed) | 217 | 0.0019 – 0.0024 |

**Cross-check under the alternative (per-node) projection** — engine β_node = z·K/D at z = 4 vs
toy β_node = Σ\|W\|/T ≈ 8.06/T: NOISE 4.3–8.0 vs toy-dies-at 26.9 (outside, factor ≥ 3.4);
ANNEAL 130–240 vs toy-survives-at 80.6 (inside, factor ≥ 1.6). The per-bond and per-node
projections disagree by ~16× in absolute β (dense frustrated toy vs sparse ferromagnetic
engine — §6.1), **but both place NOISE outside and ANNEAL/CONSOLIDATE inside**. The verdict is
projection-robust; the precise boundary value is not.

---

## 3. Refining the viability boundary (EMPIRICAL, toy)

**Protocol** (`band_intersection_sweep.py`): exactly `sigma_dot_instrument.train_arm` — same
task instance (ep_toy seed 0: 20 oscillators, 6 patterns, 175 trainable pairs), same
150 epochs, symmetric nudge β_nudge = 0.1, lr = 0.05, dt = 0.01, 1000 settle + 1000 measure
steps/segment, Langevin settling at temperature T. Criterion inherited verbatim
(`sigma_dot_instrument.py:586`): **learning survives iff loss_final < 0.5 × loss_initial**
(measured thermal loss). Additions: 7 log-spaced T through the coarse bracket [0.1, 0.3] ×
2 seeds each (the original scoping was single-seed; its own T=0.03 ratio 0.4495 vs T=0.1 ratio
0.4025 inversion shows seed noise ~0.05 in the ratio), the three engine-mapped temperatures
(0.0130 ANNEAL / 0.3888 NOISE-K_init / 0.4800 NOISE-hot-edge), and a T=0 deterministic
re-evaluation of each arm's trained W to separate estimator failure from thermal readout floor.

**Results** (17 arms, 849.7 s total; full per-arm data in `band_intersection_results.json`;
five arms were independently recomputed in a parallel process and all five (T, seed) pairs
reproduced bit-identically — protocol determinism confirmed):

| T (toy) | maps to | ratio per seed | seed-mean | 0.5× criterion | T=0 eval of trained W |
|---|---|---|---|---|---|
| 0.0130 | **ANNEAL** (K=2, rms) | 0.2822 | 0.2822 | **SURVIVES** (best in sweep) | 1.587 (−65.5%) |
| 0.1000 | — (coarse anchor) | 0.3923 / 0.3679 | 0.3801 | SURVIVES | 1.675 / 1.999 |
| 0.1201 | — | 0.4545 / 0.4841 | 0.4693 | SURVIVES | 2.184 / 2.223 |
| 0.1442 | — | 0.5214 / 0.4368 | 0.4791 | SURVIVES (seeds split) | 2.325 / 1.946 |
| 0.1732 | — | 0.5965 / 0.5044 | 0.5504 | FAILS (both seeds) | 2.406 / 2.416 |
| 0.2080 | NOISE (K_intra, mean\|W\|) | 0.5431 / 0.5212 | 0.5322 | FAILS (both) | 2.417 / 2.408 |
| 0.2498 | — (near NOISE K_intra-rms map 0.259) | 0.5822 / 0.5616 | 0.5719 | FAILS (both) | 2.371 / 2.590 |
| 0.3000 | — (coarse anchor) | 0.4673 / 0.5354 | 0.5014 | straddles (orig seed: 0.5536) | 2.159 / 2.321 |
| 0.3888 | **NOISE** (K_init=2, rms) | 0.5291 | 0.5291 | **FAILS** | 2.131 |
| 0.4800 | **NOISE hot edge** (K_bulk) | 0.5631 | 0.5631 | **FAILS** | 2.239 |

(T=0 reference from the original scoping, seed 1000: ratio 0.390. T=0 eval baseline:
t0_eval(W0) = 4.602.)

**Boundary:** the seed-mean ratio crosses 0.5 between T = 0.1442 (0.4791) and T = 0.1732
(0.5504); ln-interpolation gives **T_crit ≈ 0.152**. Above the crossing the ratio does not
diverge — it **plateaus at 0.50–0.57**, with seed noise (±0.05) straddling the criterion as far
up as T = 0.3 (three seeds across sessions: 0.4673 / 0.5354 / 0.5536). The boundary is a soft
shoulder, not a cliff.

**Deliverable numbers:** **T_crit ≈ 0.15 (toy units; ln-interp 0.152, bracket [0.144, 0.173])**
→ **β_crit = W_typ/T_crit ≈ 2.7 – 3.4 per bond** (range over the W_typ band; per-node
β_node,crit ≈ 53). In engine units at K = 2 the viability edge is **D_crit ≈ 0.59 – 0.73**.
EMPIRICAL, single task instance, protocol-specific (§6.7).

**The moderating honest finding (T=0 re-evaluation):** the trained weights of the HOT arms
still beat the initialization deterministically — T = 0.3888/0.4800 retain 51–54% T=0
improvement, the 0.17–0.25 arms 47–48%, vs 57–66% for the cold arms. So above T_crit the EP
estimator **degrades to roughly half-strength descent rather than dying to zero**; the coarse
scoping's "dies by 0.3" is a statement about the pre-registered 0.5× thermal-loss criterion
(which the rising thermal readout floor helps push over the line), not about the gradient
signal vanishing. A second horizon caveat points the same way: the hot arms' loss curves are
mostly *still descending slowly* at epoch 150 (e.g. T = 0.3888: epochs 90–115 mean 2.818 →
125–150 mean 2.380), so the 150-epoch criterion also encodes a speed penalty, not only an
endpoint. Both facts matter: the criterion verdict below is stated as pre-registered, with
these diagnostics named beside it.

---

## 4. The verdict: phase-resolved nesting, stated precisely

Placing everything on the one β_th axis (per-bond projection; hotter = left):

```
 β_th:   0.107     0.637      1.08–2.00       ~2.7–3.4        9.05     32–60          217      ∞
          |          |         |———NOISE———|      |                       |      |—ANNEAL—|       |       |
      degree-    LEGALITY   canonical NOISE   EP-VIABILITY           spectral   canonical    LEGALITY  CONSOL
      D_high     hot edge   (derived window   edge β_crit            D_high     ANNEAL      cold edge  (LT-05
      variant    (πK/2)      0.63–1.78)       [EMPIRICAL, toy]       variant                (D_low)    D=0)
                              ESCAPE ZONE  ←──────|──────→  GRADIENT-LEARNING ZONE
```

1. **(iii) PHASE-RESOLVED NESTING.** The canonical operating point is not one β_th — the A9′
   cycle *is* a β_th schedule. NOISE (β_th 1.08–2.00, and its entire derived-legal window
   0.63–1.78) sits on the hot side of the viability edge β_crit ≈ 2.7–3.4 — confirmed by
   direct simulation at the NOISE-mapped temperatures, which FAIL the pre-registered criterion
   (T = 0.3888 ratio 0.5291; T = 0.4800 ratio 0.5631). ANNEAL (32–60) and CONSOLIDATE
   (∞ literal / 217 deployed) sit far on the cold side — confirmed directly: the ANNEAL-mapped
   arm T = 0.0130 posts the best ratio in the entire sweep (0.2822, better even than the T = 0
   reference 0.390 — mild noise appears to help settling escape poor branches). Gradient
   learning cold, escape hot; the architecture already alternates.

2. **Not (ii) — but name the near-miss honestly.** There IS no single-temperature operating
   point that is simultaneously canonical-NOISE and EP-viable (by the pre-registered
   criterion): if EP updates were computed *during* the NOISE phase, the headline claims would
   collide. The collision is avoided by scheduling, not by overlap. Any EP-on-L1 build that
   nudges during NOISE re-creates verdict (ii) locally. Softener from the T=0 diagnostic:
   NOISE-phase EP would be degraded-to-half-strength and criterion-failing, not zero — the
   collision is a performance cliff-shoulder, not a hard wall.

3. **Legality vs viability band placement.** The EP-viability edge β_crit ≈ 2.7–3.4
   falls **inside** the legality band [0.637, 217]: the metastable band splits into a hot legal
   segment [0.637, β_crit) — structure survives, EP learning does not (this is where NOISE
   lives, by design: escape without structure loss) — and a cold legal segment [β_crit, 217]
   where both metastability and EP learning hold (ANNEAL and deployed-CONSOLIDATE live here).
   The bands are *nested in the phase-resolved sense*: {NOISE} ⊂ legal∖viable,
   {ANNEAL, CONSOLIDATE} ⊂ legal∩viable. Neither band contains the other.

4. **The criticality claim does not conflict.** "Learn best at criticality" (Fisher-max) pins
   the **K-side** operating point — the coupling sits at the critical band edge; K_bulk
   1.62–2.17 and the BKT-critical placement are statements about K at fixed graph. EP viability
   constrains the **ratio** K/D. At the canonical critical K, the A9′ controller moves D across
   the band, so the same critical-K substrate passes through EP-viable (cold phases) and
   EP-nonviable (hot phase) temperatures every cycle. The two headline claims live on different
   axes and intersect only in the NOISE phase — where no one proposes to take gradients.

---

## 5. What it means for the vehicle build (Track 2's temperature choice)

- **Nudge and measure only in CONSOLIDATE/ANNEAL-mapped temperatures.** The EP contrast
  (free vs ±β_nudge settles) should run at β_th ≥ ~2× β_crit for margin — in engine units at
  K = 2: **D ≲ 0.29 – 0.37** (= K/(2·β_crit) over the W_typ band). D_anneal = 0.05 (β_th = 40)
  clears β_crit by ≥ 11.7×; D = 0 settles (the `ep_toy` regime) are certified by the existing
  Gap-4 bounds. The canonical D_noise = 1.5 (viability edge D_crit ≈ 0.59–0.73 at K = 2, so
  2.0–2.6× too hot) must never host an EP measurement phase.
- **The A9′ cycle is the curriculum, not an obstacle.** The natural EP-on-L1 schedule is:
  free+nudged settles and the K-update inside CONSOLIDATE (or late ANNEAL); NOISE runs
  unmeasured as the escape/exploration kick between updates. This is the "annealed nudging /
  per-phase temperature" resolution the ledger hypothesized — it requires zero new mechanism,
  only gating the EP measurement on the A9′ phase flag.
- **Finite-T EP is not free even when viable:** below T_crit the sweep still shows the descent
  degrading with T (ratio 0.2822 at T = 0.013 → 0.4791 at T = 0.1442), consistent with the σ̇
  scoping's monotone η = −ΔL/Q (0.128 at T = 0.001 → 0.024 at T = 0.3). Colder is better for
  the gradient; the *only* reason to run warm is escape — which is NOISE's job. One nuance the
  sweep adds: the ANNEAL-mapped T = 0.013 arm beat the T = 0 reference (0.2822 vs 0.390),
  so a *little* Langevin noise during settling looks beneficial (basin escape), supporting
  D_anneal-scale rather than strictly-zero measurement temperature.
- **If a single compromise temperature is ever forced** (no phase gating), it must sit at
  β_th ≥ β_crit, i.e. inside the cold legal segment — and it thereby loses the NOISE phase's
  Fiedler-mode decoherence entirely. Phase gating is strictly better; this is now quantified.

---

## 6. Caveats ledger (the conversion is DERIVED only modulo these)

1. **Single-scalar β_th projects a matrix.** The Gibbs measure depends on the full {W_ij/T};
   β_th = K/D is exact only for homogeneous K. The toy's W is heterogeneous AND random-sign
   (frustrated), the engine's K is positive (ferromagnetic). Per-bond and per-node projections
   bracket the ambiguity (~16× in β); the verdict holds under both, the boundary VALUE is only
   meaningful per-projection.
2. **Topology mismatch.** Toy: dense (~19 neighbors/free node), N = 20. Engine: sparse z = 4
   diamond (`kuramoto.rs:10`), N ~ 10³–10⁵. Barrier structure and effective fields differ; no
   exact finite-N mapping exists.
3. **The engine is not a pure gradient system.** Drift includes ω_i (`kuramoto.rs:89`) and
   external drive (`kuramoto.rs:99-100`); β_th-as-inverse-temperature presumes the ω = 0 /
   drive-off probe discipline (EP_KURAMOTO §2 hypothesis note (e),
   `EP_KURAMOTO_2026-07-02.md:220-224`). The conversion applies to probe/settle phases, not
   full running dynamics.
4. **dt.** Stationary measure is dt-free, but engine dt = 0.05 carries ~5× the toy's O(dt) EM
   bias (toy dt = 0.01; the σ̇ cert measured +0.77% at dt = 0.01, halving with dt).
5. **W drifts during learning.** Trained mean|W| grew from 0.4159 to 0.4235–0.4786 across arms
   (+2% to +15%) — β_th drifts (mildly) cold as learning proceeds; the quoted toy β uses the
   seed-0 init band, with trained values reported in §1.
6. **LT-05 literal vs deployed runtime D** (§1): the deployed engine computes D from runtime
   spectral constants with the *degree-form* d_high (much hotter than the Bessel form) and
   τ = 0.30 not yet decalibrated (`spectral.rs:33`). The conversion here is of the canonical
   LT-05 protocol.
7. **The viability criterion is protocol-bound.** 0.5× on the *measured thermal* loss at 150
   epochs, β_nudge = 0.1, lr = 0.05, fixed settling depth, one task instance, 2 seeds — and the
   boundary is a soft shoulder (ratio plateaus 0.50–0.57 above T_crit, seed noise straddling
   the criterion up to T = 0.3). The T=0 re-evaluation (§3: hot arms retain ~half the
   deterministic improvement) shows part of the high-T "failure" is thermal readout floor, not
   estimator death. β_crit is an order-of-magnitude-and-a-side instrument, not a constant of
   nature.
8. **D_low form.** The legality cold edge uses the cert's Boltzmann form; the decalibration
   replaced it with Kramers first-passage (observational-time-dependent). The cold edge is
   therefore convention-carrying; the hot edge (πK/2) is exact at τ\*.

---

## Files

- `foundation/experiments/ep_kuramoto/band_intersection_sweep.py` — the sweep (protocol-inherits
  `sigma_dot_instrument.train_arm`).
- `foundation/experiments/ep_kuramoto/band_intersection_results.json` — per-arm results
  (T_crit_interp = 0.15215).
- `foundation/experiments/ep_kuramoto/band_intersection_foreground.json` — 5 arms independently
  recomputed in a parallel process; all bit-identical (determinism cross-check).
- This document.
