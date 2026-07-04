# T5 — Amplitude as Precision, done properly (2026-07-02)

*The derivation the learning-thermodynamics survey (`LEARNING_THERMODYNAMICS_2026-07-02.md` §2–3)
ranked "attempt first". Amplitude `a` is identified with von Mises concentration κ — circular
precision — and the amplitude law is derived as gradient flow on the observation free energy,
instead of being postulated (Axiom 6). Every number below was produced by the companion cert
`certs/t5_amplitude_precision/t5_verification.py` (38 assertions, exit 0 on 2026-07-02; NOT wired
into `ci/check.sh`). Labels follow the honest taxonomy: **PROVEN** (kernel-certified Lean) /
**DERIVED** (shown here, conditional on the stated model) / **MODELING CHOICE** / **NUMERIC**
(cert-verified) / **EMPIRICAL** / **RETRODICTION** / **FRONTIER** / **REPLACED**.*

---

## 0. Verdict summary

| Claim | Status |
|---|---|
| Fixed point of the amplitude sector is `a* = R₀⁻¹(r)` (concentration units), unbounded as r→1 | **DERIVED** (given §1's generative model) + **NUMERIC** |
| The rig's law `ȧ = γ(r − a)` (`kuramoto.rs:164`) is the **exact Fisher-metric flow of the same F in mean-resultant units** `a ≡ ρ = R₀(κ)`; its fixed point `a* = r` is `κ*` re-expressed: `R₀(κ*) = r` exactly | **DERIVED** + **NUMERIC** |
| LT-02 / Axiom 6 law `ȧ = γ(r·ā − a)` has **no heterogeneous interior fixed point** — it collapses globally (`ā → 0` at rate `γ(1 − mean r)`) whenever mean r < 1 | **DERIVED** + **NUMERIC** — Axiom 6 is **REPLACED**, not reinterpreted |
| Homoscedastic input ⇒ the amplitude sector is degenerate (uniform equilibrium field = a pure global coupling gain) ⇒ amplitude inert | **DERIVED** + **NUMERIC**; WS2-B compatibility is **RETRODICTION** until the rescue runs |
| Heteroscedastic input ⇒ the a-field is a **consistent estimator of per-site input precision**: `R₀⁻¹(r̂ᵢ) → κ_true,i` | **DERIVED** + **NUMERIC** (in-silico); **FRONTIER** on the real rig (`EXP_AMP_PRECISION_SPEC_2026-07-02.md` v2) |
| Phase flow must weight both endpoint amplitudes symmetrically; the exact gradient of A_H is `a_i·a_j` (spine A_φ erratum fix); the doubly-noisy channel's mean drive is exactly `R₀(κᵢ)R₀(κⱼ)·sin Δθ` | **DERIVED** (two-line gradient; exact first-moment calculus) + **NUMERIC** |
| The generative model itself (§1) | **MODELING CHOICE** — stated as such |

Kernel-certified ingredients used (verified by reading the Lean, not from memory):
`R₀ = I₁/I₀` built from the von Mises integral (`Foundation/Rung0_Substrate/Bessel.lean:22-27`);
`d/dK log I₀ = R₀` (`Bessel.lean:87`, `hasDerivAt_log_I0`); the χ identity
`R₀′ = 1 − R₀² − R₀/K` (`BesselDeriv.lean:124-125`, `hasDerivAt_R0`); the value bound
`0.3031 < R₀(2/π) < 0.3033` (`R0Interval.lean:253-254`). The **positivity** χ > 0 (strict
monotonicity of R₀) is **PROVEN** — kernel-certified the same session this doc was drafted
(`R0Monotone.lean`: `R0_deriv_pos`, `R0_strictMonoOn`; axiom basis = the blessed three), by
exactly the variance route sketched here (χ = Var_vM[cos θ] > 0; numeric cross-check min
χ = 5.65e-4 on the grid to K=60). *[Staleness fixed 2026-07-03: first draft said "queued" while
the sibling Lean track was landing it in parallel.]*

---

## 1. The generative model (MODELING CHOICE — the one non-derived step)

Oscillator i carries phase θᵢ and amplitude aᵢ. **Identify aᵢ ≡ κᵢ ≥ 0 with the von Mises
concentration of site i's local input channel**: site i models each incoming phase message as

    y_ij ~ vM(θᵢ, κᵢ),     density  p(y | θᵢ, κᵢ) = exp(κᵢ cos(y − θᵢ)) / (2π I₀(κᵢ)),

i.e. "neighbors should agree with me, and κᵢ is how much I stake on that." Neighbor j contributes
observation weight w_ij ≥ 0 (the normalized coupling; W_i = Σⱼ w_ij). At a settled state the
observed message is the neighbor's phase, y_ij = θⱼ.

The negative log-likelihood (equivalently the variational free energy under a Dirac recognition
density) is then **explicit**:

    F(θ, κ) = Σᵢ Σⱼ w_ij [ −κᵢ cos(θⱼ − θᵢ) + log(2π I₀(κᵢ)) ]
            = Σᵢ W_i [ −κᵢ cᵢ + log(2π I₀(κᵢ)) ],                        (1)

    cᵢ := (1/W_i) Σⱼ w_ij cos(θⱼ − θᵢ) ∈ [−1, 1]   (local alignment).

Two structural remarks, both load-bearing:

- **The log-normalizer `log(2π I₀(κ))` is the overconfidence penalty.** Without it, F = −κc is
  linear in κ and minimization sends κ → ∞ for any c > 0. With it, ∂F/∂κ → 1 − c > 0 as κ → ∞
  (since R₀ → 1), so F eventually **rises** in κ: confidence beyond what the data supports costs
  free energy. This term is what makes the fixed point finite — and it is exactly the von Mises
  partition-function term the survey found already sitting (unnamed) inside the certified CLR
  potential `V(K) = η[−c·log I₀(K) + K²/r]` (`CLR.lean:26-27`; `LEARNING_THERMODYNAMICS` §1). Same
  free-energy family, different sector: there the alignment multiplies the entropy term and the
  cost is quadratic in K; here the alignment enters linearly in κ and log I₀ *is* the cost.
- **F is a composite (pseudo-)likelihood**: each site fits its own local channel model; edges are
  counted from both ends. This is a modeling choice, flagged as such — it is what makes the
  amplitude sector separable (each κᵢ appears in exactly one term), which is what §4(i) turns
  into the homoscedastic-degeneracy prediction.

Consistency with the existing spine: at frozen uniform κ, the θ-dependent part of (1) is
`−κ Σᵢⱼ w_ij cos(θⱼ−θᵢ)` — the XY/Kuramoto energy A_H at a ≡ 1
(`COHERENCE_FIRST_FOUNDATION.md:77`). The new content is entirely in letting κ vary.

---

## 2. Stationarity: the fixed point is κ* = R₀⁻¹(r) (DERIVED)

Differentiate (1) in κᵢ, using the kernel-certified identity `d/dκ log I₀(κ) = R₀(κ)`
(`Bessel.lean:87`):

    ∂F/∂κᵢ = W_i [ R₀(κᵢ) − cᵢ ].                                         (2)

**Stationarity ∂F/∂κᵢ = 0 ⇔ R₀(κᵢ*) = cᵢ.** Joint stationarity in the phase sector puts θᵢ along
its local field (∂F/∂θᵢ ∝ rᵢ sin(ψᵢ − θᵢ) = 0 at θᵢ = ψᵢ, where rᵢ e^{iψᵢ} := (1/W_i)Σⱼ w_ij e^{iθⱼ}),
at which point cᵢ = rᵢ, the **local mean-resultant length**. Hence

    **κᵢ* = R₀⁻¹(rᵢ).**                                                   (3)

This is the classical maximum-likelihood concentration estimate of directional statistics
(Mardia–Jupp form R₀(κ̂) = r̄) — **IMPORTED** as a sanity anchor; here it is re-derived from (1).

**Well-definedness.** R₀ : [0,∞) → [0,1) with R₀(0) = 0; strict monotonicity is equivalent to
χ(κ) := R₀′(κ) > 0. The identity `χ = 1 − R₀² − R₀/κ` is **PROVEN** (kernel-certified,
`BesselDeriv.lean:124-125`); positivity is now ALSO **PROVEN** (`R0Monotone.lean`:
`R0_deriv_pos` via the variance route χ = Var_vM[cos] > 0, `R0_strictMonoOn`; numeric
cross-check min χ = 5.65e-4 at K = 60). Given χ > 0, κ* is unique for every r ∈ [0,1); moreover d²F/dκ² = W·χ > 0,
so F is **strictly convex per site** and (3) is the unique minimizer, confirmed against
`scipy.optimize` at c ∈ {0.1,…,0.97} to < 1e-6 (cert T2):

| r | κ* = R₀⁻¹(r) | argmin F (scipy) |
|---|---|---|
| 0.10 | 0.20101 | 0.20101 |
| 0.50 | 1.15932 | 1.15932 |
| 0.90 | 5.30469 | 5.30469 |
| 0.97 | 16.92887 | 16.92887 |

**Boundary regime (dissonant input).** For cᵢ ≤ 0, ∂F/∂κ = R₀(κ) − c > 0 for all κ > 0, so the
minimizer is the boundary **κ* = 0: anti-aligned sites switch off** (cert: argmin ≤ 2.6e-8 at
c ∈ {0, −0.4}). This is the derived form of "incoherent ones decay" (A_a's informal gloss) and of
the rescue experiment's intermediate signature `a(corrupted slot) < a(clean slot)`
(`EXP_AMP_PRECISION_SPEC_2026-07-02.md` §3, §7).

**Divergence as r → 1 (the sharp contrast with Axiom 6).** κ* = R₀⁻¹(r) is **unbounded**:
R₀(κ) = 1 − 1/(2κ) + O(κ⁻²) gives κ* ~ 1/(2(1−r)). Cert T1: R₀⁻¹(0.9) = 5.3047,
R₀⁻¹(0.99) = 50.2538, R₀⁻¹(0.999) = 500.2504 (ratio to 1/(2(1−r)): 1.061 → 1.005 → 1.0005).
Axiom 6's fixed point a* = r·ā is bounded by ā; the precision fixed point says perfect local
evidence licenses unbounded concentration. Two consequences: (i) finiteness must come from the
**capacity axiom** A_bound `Σ aᵢ² ≤ E_max` (`COHERENCE_FIRST_FOUNDATION.md:87`) or from working in
resultant units (§3), not from the amplitude law itself; (ii) any implementation that stores a in
[0,1] is storing ρ = R₀(κ), not κ — see §3, where this distinction resolves the three-law mess.

---

## 3. The dynamics, and the adjudication of the three laws

**Gradient descent on F** (Euclidean metric in κ-coordinates — itself a choice, see below), per
unit observation weight:

    ȧᵢ = −γ ∂F/∂aᵢ = γ (cᵢ − R₀(aᵢ))   →   γ (rᵢ − R₀(aᵢ)) at phase alignment.   (4)

Cert T3: (4) converges to κ* = 2.87129 = R₀⁻¹(0.8) from a₀ ∈ {0.01, 1, 12} (note: local
relaxation rate is γχ(κ*) ≈ 0.08γ near r = 0.8 — precision dynamics are *slow* near confident
fixed points; that is a prediction, not a bug).

**Small-κ linearization.** With the kernel-adjacent series R₀(κ) = κ/2 − κ³/16 + O(κ⁵) (cert:
|R₀ − series| = 1.0e-12 at κ = 0.01), (4) linearizes to

    ȧ ≈ γ (r − a/2),   fixed point a* ≈ 2r  (exact inverse series: R₀⁻¹(r) = 2r + r³ + O(r⁵),
                                              cert err 2.6e-7 at r = 0.05).

**This is NOT the rig's law.** `ȧ = γ(r − a)` has fixed point r, not 2r. The two agree only
after the unit rescaling â = a/2 (with γ̂ = γ/2): the rig's variable is not the concentration κ
but — to leading order — the **mean resultant** ρ = R₀(κ) ≈ κ/2. Cert T3 asserts the mismatch
(R₀⁻¹(0.05) = 0.10013 ≠ 0.05).

**The exact statement (stronger than the linearization).** Push (4) through the Fisher metric.
The Fisher information of the vM family in κ is exactly χ(κ) = R₀′(κ) (exponential family:
I(κ) = Var[cos] = d²/dκ² log I₀ = χ). The natural-gradient flow and its pushforward to
ρ = R₀(κ) are

    κ̇ = −γ χ(κ)⁻¹ ∂F/∂κ = γ χ⁻¹ (r − R₀(κ))   ⇒   ρ̇ = χ·κ̇ = **γ (r − ρ).**      (5)

**The rig's law `ȧ = γ(r_local − a)` (`lattice_engine/src/kuramoto.rs:152,164`) is exactly the
Fisher/natural-gradient flow of the T5 free energy, written in mean-resultant coordinates
a ≡ ρ = R₀(κ).** Same minimizer, same F: `R₀(κ*) = r` exactly, so the rig's bounded fixed point
a* = r ∈ [0,1) and the unbounded κ* = R₀⁻¹(r) are one fixed point in two parameterizations
(cert T3/T4: R₀(κ*ᵢ) − rᵢ < 1e-10 across sites; R₀⁻¹(ρ(T)) = 2.87129 = κ*). Boundedness of the
rig's amplitude is then automatic (ρ < 1), and the **precision readout is κ = R₀⁻¹(a)** —
divergent as a → 1 — which is what must be used wherever "energy-well depth / gating strength /
confidence" is meant.

### The adjudication (cert T4, heterogeneous rᵢ = 0.15 … 0.95, N = 8)

| Law | Source (verified) | Fixed point | Verdict |
|---|---|---|---|
| `ȧ = γ(r − R₀(a))` | this doc, eq. (4) | κ* = R₀⁻¹(r), unbounded | **the licensed law, concentration units** |
| `ȧ = γ(r − a)` | `kuramoto.rs:164`; `amplitude_as_confidence.md:111-118` (mislabeled "Axiom 6" there); WS2-B rig `EXP_AMP_DIFFERENTIATION_SPEC_2026-07-01.md` §1 | a* = r, bounded | **licensed** — it is (5), the Fisher flow in ρ-units. NOT the linearization of (4) in the same units (that would be γ(r − a/2), fixed point 2r + r³) |
| `ȧ = γ(r·ā − a)` | LT-02 `02_coherence_energy_matter_pure_math.md:275` (canonical law, sign open at :279); spine A_a `COHERENCE_FIRST_FOUNDATION.md:81` | **ā → 0** whenever mean r < 1 | **REPLACED** — not a gradient of (1) in any parameterization; collapse pathology below |
| `ȧ = γ(r·ā − a) + ξ` | Axiom 6, `entropy_coherence_rigorous.md:35`, `theromodynamic_questions.md:76` | noise-floor hover near 0 | **REPLACED** — the ξ is separately defensible (a finite-T Langevin reading of ANY licensed law), the r·ā drift is the defect |

**The collapse derivation (new, small, decisive).** Under `ȧᵢ = γ(rᵢā − aᵢ)`, averaging over
sites: `dā/dt = γā(mean(r) − 1) ≤ 0`, with equality iff mean(r) = 1. Fixed points require
aᵢ* = rᵢā*, whose mean gives (1 − mean r)·ā* = 0: **either total collapse ā* = 0, or r ≡ 1
(perfect coherence) with a uniform, neutrally-stable amplitude ray.** There is no heterogeneous
interior fixed point — the LT-02/Axiom-6 law *cannot track per-site reliability even in
principle*. Cert T4: ā(T=40) = 1.46e-8; fitted decay rate 0.4510 vs derived γ(1 − mean r) =
0.4500; with ξ (σ = 0.05): stationary ā = 0.035 vs mean κ* = 2.52 — it hovers at the noise floor
and tracks nothing. (Consistent with, and explaining, LT-02's own inability to prove a sign for
R_amp at :279, and with `RESTRUCTURED_FOUNDATIONS_v3.md:122`'s empirical verdict that A6 ran
"largely DORMANT / SUBSUMED".)

**Metric factors, stated honestly.** (4) vs (5) differ by the metric choice (Euclidean-in-κ vs
Fisher). Fixed points coincide; transients differ (relaxation rate γχ(a) vs γ). Which transient
the substrate realizes is an empirical question the rescue experiment's settling traces can in
principle see (**FRONTIER**); nothing downstream in this doc depends on it.

---

## 4. Predictions — the falsifiable content

### (i) Amplitude binds ONLY under heteroscedastic input (the WS2-B null is the predicted outcome)

Derivation, not assertion. The amplitude sector of (1) is separable: F = Σᵢ fᵢ(aᵢ) + (θ-terms),
with fᵢ(a) = W_i[−a·cᵢ + log 2πI₀(a)]. Homoscedastic input means cᵢ = c for all i (no
site-dependent reliability structure). Then:

1. **All fᵢ are the same function** ⇒ F is invariant under permutations of the a-field (cert T5:
   |ΔF| = 0.0 under permutation) — F is flat in exactly the sense that matters: *which site*
   carries *which amplitude* costs nothing; the a-differences carry zero free-energy information.
2. **The equilibrium field is uniform**: every site has the same unique minimizer a* = R₀⁻¹(c)
   (cert T5: dispersion 9.1e-14 across sites from random inits, a* = 1.51574 at c = 0.6). As the
   input's overall reliability varies, the equilibrium manifold is **one-dimensional** (a global
   scalar), vs N-dimensional under heteroscedasticity.
3. **A uniform amplitude field is not a mechanism — it is a units choice.** Exactly:
   H(θ; a ≡ u, K) = H(θ; a ≡ 1, u²K) (cert T5, machine-exact), and the same absorption holds in
   the phase flow. A uniform a-field is a global coupling gain, already available to the
   amplitude-free arm through its learned K scale.

Hence under homoscedastic input the T5 amplitude mechanism is **inert by derivation**: nothing
site-specific to track ⇒ the equilibrium a-field carries no information the K-scale doesn't ⇒
zero predicted advantage for the amp arm. **WS2-B** (pre-registered, held-out; law = the rig's
γ(r − a), i.e. the licensed (5)) ran on clean corpora — homoscedastic in exactly this sense — and
returned **AMP NEUTRAL (−0.47pt), DYNAMICS SUFFICE** (result as recorded in
`LEARNING_THERMODYNAMICS_2026-07-02.md:63-64`; corpus-reported, not re-run here). Under T5 that
null is the **predicted** outcome. *Honest scope caveat:* the derivation kills the
reliability-tracking channel at equilibrium; it does not address hypothetical transient uses of
amplitude during settling (positions do differ transiently in r). The claim is: the mechanism T5
licenses had nothing to bind to in WS2-B — and since T5 postdates the data, this is
**RETRODICTION** until the heteroscedastic rescue runs (§6).

### (ii) Under heterogeneous noise, the a-field tracks input reliability with the specific form a = R₀⁻¹(r)

If site i's input is genuinely vM-noisy with true concentration κ_true,i, then
E[cos(y − θ)] = R₀(κ_true,i), so the settled alignment satisfies r̂ᵢ → R₀(κ_true,i) and

    **a*ᵢ = R₀⁻¹(r̂ᵢ) → κ_true,i**  — the amplitude field is a *consistent estimator* of
    per-site input precision (calibrated, not just monotone).

Cert T6 (400k obs/site): κ_true ∈ {0.5, 1, 2, 4, 8} recovered with relative error ≤ 0.4%. The
falsifiable content on the real rig: inject known per-site vM noise, measure settled amplitudes,
plot R₀⁻¹(a_settled,i) (κ-reading) against κ_true,i — the theory predicts the **identity line**,
not merely a positive slope. In the rig's ρ-units the same prediction reads a*ᵢ = R₀(κ_true,i).
This is what separates T5 from generic "amplitude = confidence" (any monotone tracking would
satisfy the mantra; only R₀⁻¹ calibration is the precision theory).

### (iii) The phase dynamics must weight both endpoint amplitudes — the exact gradient fixes A_φ

The spine's A_φ (`COHERENCE_FIRST_FOUNDATION.md:79`) weights messages by **sender amplitude a_j
only**. The exact gradient of the spine's own A_H = −Σ K_ij a_i a_j cos(φ_i − φ_j) is

    −∂H/∂φᵢ = Σⱼ K_ij **a_i a_j** sin(φⱼ − φᵢ)      (two-line differentiation; cert T7
                                                     finite-difference check to 1.1e-10),

as LT-02 already writes it (`02_coherence_energy_matter_pure_math.md:65`) — the erratum is in the
spine doc alone, and is vacuous at a ≡ 1 (why the Lean tree is untouched). T5 adds two
model-level derivations of the *same* symmetric-weighting requirement:

- **One-sided model (this doc's F, κ-units):** ∂F/∂θ_k collects the receiver term and every term
  where k is a sender: θ̇_k ∝ Σⱼ (κ_k w_kj + κⱼ w_jk) sin(θⱼ − θ_k) — **(κᵢ + κⱼ)-weighting**.
- **Two-sided noisy channel (ρ-units) — DRAFT (a second modeling choice, though its moment
  calculus is exact):** if the j→i message carries sender broadcast noise
  η_j ~ vM(0, κⱼ) and receiver observation noise η_i ~ vM(0, κᵢ), first circular moments multiply
  exactly under convolution: E[sin(Δθ + ηᵢ + ηⱼ)] = **R₀(κᵢ)R₀(κⱼ)** sin(Δθ) = ρᵢρⱼ sin(Δθ)
  (cert T7: MC 0.23261 vs 0.23293; 0.21436 vs 0.21462). In resultant units — the units §3 showed
  the rig's a already lives in — the mean-field drive is **aᵢaⱼ-weighted, recovering A_H's form
  as the expected energy of the doubly-noisy channel.**

So the coherent package in the rig's own units is: a ≡ ρ, phase coupling ∝ aᵢaⱼ (product),
amplitude law ρ̇ = γ(r − ρ), precision readout R₀⁻¹(a).

**What changes observationally vs a_j-weighting:**

1. **Gradient structure / Lyapunov.** [Corrected 2026-07-03 per adversarial review.] For aᵢ > 0
   the a_j-only flow is θ̇ᵢ = (1/aᵢ)(−∂H/∂θᵢ) — a per-site METRIC-RESCALED gradient flow of the
   SAME H: H still descends at fixed a (no persistent drift/circulation; the earlier draft's
   stronger claim was wrong). The honest observational difference is the per-site TIME
   REPARAMETRIZATION (each site descends at rate 1/aᵢ), i.e. receiver gating of relaxation
   speed — not Lyapunov breakdown. With aᵢaⱼ the phase sector is the literal (unrescaled)
   gradient flow (LT-02 Prop 3.1's R_force = 0 branch); the aᵢaⱼ-vs-aⱼ discrimination therefore
   rests on observables 2-3 below, not on stability.
2. **Receiver gating (the sharp test).** Under aᵢaⱼ, a site's susceptibility to entrainment
   scales with its **own** amplitude: drive a site's a down (corrupt its input) and its
   re-entrainment time constant grows ∝ 1/aᵢ. Under a_j-only, susceptibility is independent of
   the receiver's amplitude: re-entrainment rate unchanged. Same corpora, one extra measurement.
3. **Dead-endpoint discriminator (product vs sum — FRONTIER).** The two T5-family derivations
   agree on symmetry but differ at the boundary: product (ρᵢρⱼ) silences a link when *either*
   endpoint is dead; sum (κᵢ + κⱼ) still transmits through the live endpoint. A site driven to
   a = 0 that still visibly entrains its neighbors falsifies the product form and favors the
   one-sided sum form. This is undetermined by the present derivation; flag for the rescue rig.

**Spine erratum fix (actionable):** `COHERENCE_FIRST_FOUNDATION.md:79` A_φ should read
`Σⱼ K_ij a_i a_j sin(φⱼ − φᵢ)` (matching LT-02:65 and A_H's gradient), with a remark that the
current a_j form is a metric-rescaled flow, not the literal gradient flow.

---

## 5. Numeric verification (the cert)

`certs/t5_amplitude_precision/t5_verification.py` — numpy/scipy, standalone, house style of
`certs/R0_value/r0_cert.py`; **exit 0 iff all assertions hold** (ran clean 2026-07-02, 38
assertions). Deliberately NOT wired into `ci/check.sh` (T5 is not adjudicated until the rescue
experiment; a cert in CI would launder DERIVED-given-model into looks-like-PROVEN). Coverage:

- **(a) fixed point = F-minimizer**: `scipy.optimize.minimize_scalar` vs `R₀⁻¹(c)` at six c
  values, agreement < 1e-6; boundary c ≤ 0 → argmin ≈ 0; strict convexity via χ > 0.
- **(b) gradient descent converges**: Euclidean flow (4) from a₀ ∈ {0.01, 1, 12} → κ* to 1e-4;
  Fisher/ρ flow (5) → ρ* = c to 1e-6; units map R₀⁻¹(ρ*) = κ*.
- **(c) the three legacy laws land at different fixed points, quantified**: rig vs κ*
  max gap 9.32 (concentration units) / 1e-10 (resultant units — same fixed point);
  LT-02 collapse ā(40) = 1.5e-8 at derived rate γ(1 − mean r) (fit 0.4510 vs 0.4500);
  Axiom 6 + ξ hovers at 0.035 ≪ mean κ* = 2.52.
- **(d) homoscedastic degeneracy**: equilibrium dispersion 9e-14 (vs 9.97 heteroscedastic);
  F permutation-invariant to 0.0; H(θ; a≡u, K) = H(θ; 1, u²K) machine-exact.
- Supporting: R₀ monotone/range, χ identity vs numeric derivative (4.5e-10), small-κ series,
  inverse series 2r + r³, κ* ~ 1/(2(1−r)) divergence, consistency κ̂/κ_true − 1 ≤ 0.4%,
  aᵢaⱼ gradient check, resultant-multiplication MC.

---

## 6. Honest status

**This REPLACES Axiom 6; it does not reinterpret it.** The fixed points differ (R₀⁻¹(r),
input-driven and unbounded in κ-units, vs r·ā, bounded and self-referential), and §3 shows the
old law is not merely un-derived but **pathological** (global collapse for mean r < 1 — a defect
invisible until one looks for the interior fixed point, and consistent with the three named
corpus symptoms: LT-02's unprovable R_amp sign, A6 running dormant, WS2-B's rig quietly using a
different law).
The bookkeeping mess the survey found — three circulating laws — resolves as: **one licensed law
in two coordinate systems (κ vs ρ), plus one unlicensed law to be retired.** Notably the *rig*
had the right law all along (in ρ-units); the *canon* (LT-02/Axiom 6) had the wrong one.

**Derivation vs modeling choice, itemized:**

| Step | Status |
|---|---|
| Generative model (1): vM channel, a ≡ κ, composite likelihood, weights = couplings | **MODELING CHOICE** (the whole theory is conditional on it) |
| d/dκ log I₀ = R₀; χ identity | **PROVEN** (kernel-certified) |
| χ > 0 (strict monotonicity) | **PROVEN** (`R0Monotone.lean`: `R0_deriv_pos`, `R0_strictMonoOn` — landed same session; (3)'s well-definedness now kernel-backed) |
| Fixed point (3); boundary κ* = 0; divergence at r → 1 | **DERIVED** given (1) |
| Euclidean vs Fisher metric for the flow | **MODELING CHOICE** (fixed points unaffected) |
| Rig's law = Fisher flow in ρ-units | **DERIVED** given (1) |
| LT-02/Axiom-6 collapse | **DERIVED** unconditionally (needs no generative model — it is a property of that ODE) |
| Predictions (i)–(iii) | **DERIVED** given (1); (i)'s WS2-B fit is **RETRODICTION**; (iii)'s product-vs-sum split is **FRONTIER** |

**What would kill this.** The pre-registered heteroscedastic rescue
(`EXP_AMP_PRECISION_SPEC_2026-07-02.md`, v2 redesign §7: redundant majority signal, corrupted
minority verb slot) is the decisive test: if amplitude stays inert on its own predicted home turf
(manipulation check passing), **the precision reading dies too** and the amplitude sector closes
at "decorative" (the spec's own words). Until that runs, T5's empirical support is one
retrodicted null — which is compatibility, not confirmation. Prediction (ii)'s calibration test
(identity line of R₀⁻¹(a) vs κ_true) is the cleanest follow-on if the rescue confirms.

---

## ADDENDUM (2026-07-03): the kill condition FIRED — empirical reading REFUTED on this rig family

The pre-registered heteroscedastic rescue ran the same night (`T5_RESCUE_PREREG_2026-07-02.md`;
raw artifacts `out/exp96_pure_lattice/results_amp_precision_2026-07-02*.json`, independently
re-run by the adversarial referee, bit-identical). **Branch 5: PRECISION DIES.** Under
demonstrably effective heteroscedastic pressure (manipulation drop 5.96 pt ≥ 3), amplitude
neither improved behavior (Δ_het = −1.36 pt < frozen bar 2.98) nor tracked reliability
(signature −0.0084, wrong sign); the homoscedastic control replicated the WS2-B amp-neutral
null; robust on untouched seeds {43,44}. **The amplitude sector closes at "decorative" on this
rig family.** Mechanism localization (secondary): the sensor weakly sees dissonance
(r_clean − r_corrupt = +0.0095) but the actuator fails (embedding-magnitude init swamps the
≤15%-per-forward relaxation).

HONEST STATUS AFTER THE VERDICT: §§1–4's mathematics stands as PROVEN/DERIVED **conditional on
the modeling choice** (the derivation is not touched by the null); what died is the claim that
this mechanism is BEHAVIORALLY LOAD-BEARING on the exp96 family. Scope limits and the three
escape routes (deeper-settling actuator, token-persistent amplitude, non-majority designs) are
recorded in the prereg §7 — each requires a NEW pre-registration; none may be invoked post-hoc
to soften this verdict. The a≡1 formalization scope of the foundation's Lean tree is unaffected
(and now doubly justified: the amplitude sector is decorative where tested).

**Queue handed onward:** χ > 0 Lean node (short; unblocks labeling (3) PROVEN-given-model) ·
spine A_φ erratum edit (§4(iii)) · retire/annotate Axiom 6 in `entropy_coherence_rigorous.md:35`
and A_a in `COHERENCE_FIRST_FOUNDATION.md:81` (pointing here) · rescue experiment (already
spec'd, v2) · dead-endpoint discriminator measurement (product vs sum weighting).

---

*Provenance: all file:line citations above were read this session, all numbers produced by
`t5_verification.py` this session (exit 0). WS2-B's −0.47pt enters as corpus-reported
(`LEARNING_THERMODYNAMICS_2026-07-02.md:63-64`), not re-run.*
