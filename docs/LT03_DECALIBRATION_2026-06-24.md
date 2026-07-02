# LT-03 De-calibration — all five calibrated constants resolved (2026-06-24)

*Synthesis of the four-front investigation (workflow `wf_67dc944b-a82`, 4 agents, citations
verified). The `certs/noise_band` cert had refuted LT-03's "no free parameters remain" headline
by exposing five calibrations. This investigation asked: can each be DERIVED? Answer: yes —
but each by a different mechanism, and the honest new headline is sharper than the old one.
Machine-checkable claims are being encoded in `certs/lt03_decalibration/`.*

---

## The five resolutions

### 1. τ_PLM = 0.3 → **DEFINED**: τ_PLM := R₀(K_BKT) = 0.30320246

**Mechanism: identification with a kernel-certified constant, at zero empirical cost.**

- **Provenance is clean:** 0.3 is a bare, never-justified input (LT-01 introduces `τ_PLM ∈ (0,1)`
  abstractly; LT-03 says only "for the standard parameters τ_PLM = 0.3"; LT-05 even contradicts
  its own units, printing "0.3 rad (cos ≈ 0.955)"). Git history rules out circularity: 0.3
  entered canon 2026-02-10; the K_BKT/R₀ thread (LT-220) began 2026-03-06.
- **The identification has theorem-level consequences (EXACT, not approximate):** with
  τ* = R₀(K_BKT), strict monotonicity of R₀ makes *PLM-coherence ⟺ local supercriticality
  K/D ≥ K_BKT*; the Bessel D_high criterion collapses to **D_high = K/K_BKT = πK/2 exactly**
  (retro-explaining the doc's "3.18 ≈ π" at K=2); and LT-06's magic persistence number
  "K_intra/D > 0.64" becomes **exactly K_BKT** (0.64 was the rounded inverse-Bessel root at
  τ=0.3; at τ* the root IS K_BKT, to 1.9e-15).
- **Sensitivity is benign:** the +1.067% shift moves every LT-03 observable by ≤1.6% (controls
  at τ=0.25/0.35 move 8–26%); no band verdict flips; no empirical anchor can discriminate.
- **Canon precedent:** `00_CANONICAL_QUANTITIES.md:453` made this exact move for the L1
  dashboard in May ("CRITICAL: l1_ih_local > R₀(K_BKT) = 0.303202 … zero free parameters").
- **HONEST FRAMING (mandatory):** this is a *definitional grounding* — "free input eliminated by
  identification with a kernel-certified constant at zero empirical cost." No experiment
  currently distinguishes 0.300 from 0.3032; claiming *empirical* derivation would be numerology.
  Caveats that survive: LT-01 thresholds the INSTANTANEOUS cos, not the Gibbs mean (an
  exactly-critical bond passes ~59.4% of the time — the identification anchors the threshold
  VALUE); 0.3032 is the canon's single-bond von Mises closure value (consistent with how α/A9″/
  dashboard use that closure); and K_BKT itself remains the program's one import.

### 2. R_crit (theory 1.5 vs empirical 2.5) → **DERIVED**: R_cross = (b/s)·λ_max(C_m)/λ₁(S_intra) ≈ 2.087

**Mechanism: the gap DISSOLVES — neither 1.5 nor 2.5 was ever a physical constant.**

- **"1.5" was the detector's hardcoded acceptance knob** (the J-enhancement threshold) passed
  through two factors that are exactly 1 — one of them the `noise_band` cert's F1 index bug.
- **"2.5" was coarse-grid resolution:** bisecting the actual detector onset on the planted
  kNN-4 ring gives **2.1468**.
- **The real physics constant is the tier-crossing coupling ratio**, knob-free and K₀-independent:
  `R_cross = (b/s)·λ_max(C_m)/λ₁(S_intra)` — boundary-edges-per-pair over cluster size, times
  coarse-Laplacian top mode over the intra-cluster gap. For the doc's setup (b=3, s=8,
  λ_max(C8)=4, λ₁(open-8-segment-power)=0.7186): **R_cross = 2.0874**, within 2.9% of the true
  onset. Key correction en route: the intra subgraph is the OPEN 8-node path-power, NOT the C8
  cycle the doc's §5.4 used.
- **Proof it was a detector property:** re-running with acceptance knob 1.2 / 2.0 moves the
  "empirical" onset to 1.469 / 3.239. No fluctuation-broadening physics was ever needed — the
  measurement is deterministic eigendecomposition.

### 3. p_min = 1/N and the 2·ln N Boltzmann factor → **REFUTED and REPLACED** (Kramers first-passage)

**Mechanism: the old form was unfalsifiable; the derivable replacement is kinetic.**

- **Criterion A (keeps 2 ln N; c = 24.21) is structurally VACUOUS:** its threshold exceeds the
  ceiling λ₁/d_max ≤ N/(N−1) for every N ≥ 4 — it can never fire; unfalsifiable as stated.
- **Criterion B (c_cross = 0.343) is algebraically orphaned** (exactly the reciprocal of the
  ln-stripped coefficient; c·c_cross ≡ 2 ln N) and its sole empirical anchor (§4.3 SBM row)
  has no reproducible provenance (the `noise_band` cert's F3/F4).
- **The data rejects 2 ln N:** measured effective ln-factor ≤ 0.69·ln N at N=64.
- **The derivable replacement:** `D_low = ΔH_min / ln(T_obs/τ₀)` — Kramers first-passage: a
  multi-cluster state is accessible within observation time T_obs iff escape-rate × T_obs ≳ 1.
  Matches the measured onset to O(1) and makes the logarithm an *observational* quantity
  (how long you watch), not a hidden ensemble choice. p_min = 1/n_looks is the union-bound
  skeleton, but n_looks ∝ N was always an unpinned postulate — superseded by the kinetic form.
- **This is a genuine correction to LT-03**, not a footnote: the D_low derivation should be
  re-founded on first-passage kinetics. Propagate as an erratum note on LT-03.

### 4. A9′ controller constants → **WINDOW-DERIVED (4/6)**, with two findings

**Mechanism: derive the admissible window; the value inside it is implementation, not theory.**

| Constant | Derived window | Chosen | Verdict |
|---|---|---|---|
| D_noise = 1.5 | (1.121, 3.179) — decohere global Fiedler mode at saturation ∧ keep neighbor PLMs | inside | ✓ margin 1.3–2.1× |
| D_anneal = 0.05 | (0, 0.339) — cluster-splitting must stay Gibbs-inaccessible | inside | ✓ margin 6.8× |
| K_intra ≈ 3.0 | > K_thresh(cluster)·margin | inside | ✓ |
| T_noise = 300 | derived window | inside | ✓ |
| **α_inter = 0.3** | < 1/R_crit — with R_cross now DERIVED this window is derived too: **α < ~0.48/R_cross-context; topology-computed edge 0.098–0.114** | **0.3 is ILLEGAL** | ✗ **FINDING: the canonical value violates the theory's own window** (doc 08's own spec says [0, 0.1]) |
| T_consolidate = 600/800 | > T_couple + T_lock ≈ 467 (convention-dependent ×~1.7) | 800 in; **600 flips OUT at the observed 10-cluster scale** | ⚠ **RETRODICTION: the T=600 run is precisely the one that hit the NPD=1 ceiling** |

The α_inter and T_consolidate findings are *predictive*, not bookkeeping: the theory's own
windows say α_inter=0.3 should underperform α_inter≈0.08, and that T_consolidate=600 was too
short at 10-cluster scale — the latter matching a known failed run. Cheapest decisive test:
A/B the LT-05 experiment at α_inter = 0.08 vs 0.3.

---

## The new honest headline

Not the old "no free parameters remain" (which was false), but:

> **Every calibrated constant in the noise band is now either defined (τ_PLM := R₀(K_BKT), an
> identification with a kernel-certified constant), derived (R_cross ≈ 2.087 from topology alone
> — both old values were detector artifacts), replaced (D_low re-founded on Kramers
> first-passage; the old Boltzmann-factor criterion was unfalsifiable), or window-derived (the
> A9′ controller, 4/6 inside derived windows — with the theory's own windows flagging one
> canonical value as illegal and retrodicting one known failure). What remains: the one
> program-wide import K_BKT = 2/π, the T_obs/τ₀ observational convention, and the
> T_consolidate cluster-scale convention — all named.**

## Propagation backlog (next errata pass)

1. LT-03: erratum notes — D_low re-founded (Kramers form); criterion-A vacuity; R_crit
   dissolution (both values artifacts; R_cross formula); τ_PLM definitional grounding.
2. LT-06: "0.64" → K_BKT exactly under τ*.
3. LT-05: T_consolidate window + the 600-flip retrodiction; α_inter window violation.
4. `certs/noise_band`: add the τ* variant/notes once the decalibration cert lands.
5. Registry: HONEST-STATUS updates for the above once verified.

## Machine-checkable claims → `certs/lt03_decalibration/` (in progress)

(a) inverse-Bessel root at τ* equals K_BKT to <1e-12 ⇒ D_high = πK/2 exactly;
(b) LT-06 persistence threshold at τ* = K_BKT; (c) R_cross formula = 2.0874 vs bisected
detector onset 2.1468 (≤3%) and knob-dependence (onsets 1.469/3.239 at 1.2/2.0);
(d) criterion-A vacuity: c(N,τ*) > N/(N−1) ∀ N ≥ 4; (e) τ-sensitivity table (≤1.6% at +1.067%).

*Everything above is from the four agent reports (each `citations_verified: true`), with the
load-bearing numerics re-encoded as cert assertions rather than trusted.*
