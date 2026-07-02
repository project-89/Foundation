# Learning Thermodynamics — corpus extent, the hidden free energy, and the five theorems (2026-07-02)

*Synthesis of the 3-agent survey (workflow `wf_5d37e8e8-a62`, all citations verified) answering:
what does the program actually have on amplitude / energy / entropy / thermodynamics, and which of
the five proposed "free-energy learning" theorems are ready? Companion to
`LT03_DECALIBRATION_2026-06-24.md` (the noise-band de-calibration these results ride on).*

---

## 1. The headline: the suspicion is confirmed — with one precision

The program has not merely *hand-implemented* the pieces of `F = E − TS`; it has **proven each
piece separately** (several kernel-certified) and written free energies **sector-by-sector, five
times** — without ever writing the unified functional:

| Piece | Where | Status |
|---|---|---|
| E — Kuramoto energy + descent | `Ascent.lean`/`KuramotoFlowGlobal.lean` | **kernel-certified** (unconditional) |
| T — `β = K/D` (noise IS temperature) | LT-18 §2.4 (Langevin invariant measure) | canon, definitional |
| S — Gibbs entropy + fluctuation identity | `GibbsEntropy.lean` | **kernel-certified** (finite ensemble) |
| F (phase sector, fixed K) | LT-18: `F(β) = ⟨H/K⟩ − S_G/β` | canon-proven |
| **F (coupling sector) — THE HIDDEN ONE** | `CLR.lean`: `V(K) = η[−c·log I₀(K) + K²/r]` | **kernel-certified, never named** |
| F (single-link, spectral) | LT-59 `F = −log a_l*`; LT-60 `df_N/dK = −⟨D_eff⟩` | canon |
| F_total (only written total) | LT-160 (electron/g-2 sector) | ARTIFACT_RISK (polaron collapse) |
| `F = E − TS` verbatim | LT-45 (cover selection) | one sector-selection argument |

**The load-bearing identification** (now explicit): `Z_vM(K) = 2π·I₀(K)` is the von Mises
partition function, so `−log I₀(K) = F_vM(K) + log 2π` — i.e. the certified CLR potential is
**`V = η[c·F_vM(K) + K²/r] + const`: the learning rule is provably gradient descent on
alignment-weighted single-bond free energy plus a quadratic coupling cost.** The "missing entropy
term" has been sitting inside `CLR.lean` since it was certified. What was never written is the
functional over the *learning* variables jointly: one `F[θ, a, K; T]` whose gradient flow
generates the phase dynamics + the CLR + the noise schedule, whose entropy counts the **structure
sector S[K]** (every existing S is phase-sector-at-fixed-K), and whose temperature is the
dynamical variable the A9′ state machine (`a9.rs`) and LT-219's noise law hand-steer.

**Constraints any unified F must respect (from the corpus's own audits):**
- **LT-214 correction:** the bulk CLR flow REPELS K_BKT — the critical operating point is NOT a
  minimum of the existing V; a unified F needs the vortex-marginality wall as a *constraint term*,
  not a well.
- **LT-154 null:** thermal annealing at the physical T_eff misses gap closure by ~2 orders — the
  functional cannot pretend annealing is plain thermodynamic relaxation.
- **exp17 orthogonality:** measured `I_H ⊥ L_CE` (corr 0.095, p=0.46) — a fixed-λ scalarized
  `E_pred + λE_coh − TS` is likely the WRONG OBJECT; the sharp form is the **constrained/
  Lagrangian** one (optimize prediction subject to coherence legality — which is what the
  validated doc-46 constraint coupling already does).
- LT-22/24's "thermodynamics" is nominal (quadratic proximal descent) — do not count it as physics.
- Jarzynski/Crooks: **zero corpus hits** — the stochastic-thermodynamics toolbox is genuinely
  unopened. Landauer appears only as one-line corollaries.

## 2. Amplitude: the honest state (worse bookkeeping than anyone knew, better prospects)

- **Three inconsistent amplitude laws circulate** with no adjudicating doc:
  `ȧ = γ(r·ā − a) + ξ` (Axiom 6), `ȧ = γ(r·ā − a)` (foundation A_a / LT-02), `ȧ = γ(r − a)`
  (amplitude_as_confidence.md, `kuramoto.rs:164`, the WS2-B rig).
- **Foundation spine inconsistency (ERRATUM to fix):** `COHERENCE_FIRST_FOUNDATION.md:79`'s A_φ
  weights messages by sender amplitude `a_j` only, but the exact gradient of A_H is `a_i·a_j` —
  as written, the phase flow is a metric-rescaled descent, not the literal gradient flow the spine
  implies when amplitudes vary. (Vacuous at a≡1, which is why the Lean tree is unaffected.)
- **R_amp sign on general graphs is OPEN** (LT-02's own #1 named proof obligation); nothing
  amplitude-dynamical is in Lean; LT-15 assumes unit amplitudes; no registry LT covers amplitude
  dynamics at all.
- **WS2-B (2026-07-01, pre-registered, held-out): AMP NEUTRAL (−0.47pt) / DYNAMICS SUFFICE** —
  the first held-out test of the December amplitude evidence, and it nulled.

## 3. The five theorems — referee verdicts and attack order

**ATTEMPT FIRST — T5 (amplitude as precision).** Highest value-per-effort in the set. The native
derivation route exists: von Mises concentration κ IS circular precision; write the generative
model with `a ≡ κ`, and stationarity of F gives the fixed point **`a* = R₀⁻¹(r)`** — Axiom 6's
`a* = r·ā` is recovered as its linearization, with a concrete correction (unbounded, not bounded).
All formal ingredients (`I₀`, `R₀`, `d/dK log I₀ = R₀`) are already kernel-certified. It converts
the WS2-B null from failure into **confirmed prediction** (homoscedastic input ⇒ precision field
vacuous ⇒ amplitude inert — exactly what was observed), and it is cheaply falsifiable: the
**heterogeneous-noise rescue** on the already-locked exp96 rig (heteroscedastic input ⇒ amplitude
should bind; if it stays inert, the precision reading dies too). NOTE: it must REPLACE Axiom 6,
not reinterpret it — and the three-law inconsistency gets adjudicated for free.
Small Lean prerequisite: **R₀ strict monotonicity** (χ > 0 for K > 0) — the χ identity is proven,
the positivity inequality is not; short node, generally useful.

**SECOND — T4 (learning speed limit).** The quasi-static version already exists as LT-18 Cor 8.3
(`dS_E/dt ≥ β|E|·dC/dt`, conditional on axiom E1). The genuinely new content is the finite-time
Cauchy–Schwarz bound `(dI_H/dt)² ≤ D·σ̇·⟨‖∇I_H‖²⟩` — short, honest, publishable, in the same
formalism LT-18 §7 already uses. Blocker: the program has **no instrument for the physical
entropy-production rate σ̇** (the existing "entropy production" code is a spectral dS/dK, a
different object) — build the estimator first.

**T1 (unified functional): do only the kernel now.** The finite-ensemble **Hellmann–Feynman node**
(`d/dK of −(1/β)log Z = ⟨∂_K u⟩`) extends `GibbsEntropy.lean` in days and makes "slow K descends
⟨F⟩" principled. DEFER the full unified-F theorem: exp17's orthogonality + the validated
constraint-form coupling argue the scalarized fixed-λ F is the wrong object; the Lagrangian form
is the sharp target, and it should be designed AFTER T5 fixes the amplitude sector.

**T2 (equilibrium propagation): publish the honest downgrade.** The Dec-18 propose/test/accept
rule is **greedy zeroth-order descent — NOT EP, not gradient-matching** in any of the theorem's
senses. The Kuramoto-EP theorem is well-posed but blocked on a real engineering lift: no
nudged/contrastive settling phase exists anywhere in the program. Record the downgrade; queue the
nudged-phase build as the prerequisite.

**T3 (criticality-optimality): currently unsupported as stated — restate.** Zero positive corpus
evidence for criticality → learning-optimality (flagged open in the LM master handoff), and the
CLR provably repels 2/π. The defensible restatement is the **band form**: Fisher information per
K-update maximized within the metastable band `[D_low, D_high]` (whose skeleton is now certified
and de-calibrated) — testable, and consistent with the one clean positive (learned-K criticality
is RUNNING-sustained). Do not attempt the point form.

## 4. What this adds to the queues

- **Lean queue:** R₀ strict monotonicity (χ>0) · Hellmann–Feynman `dF/dK` node · (later) the
  T4 finite-time bound as carried-physics + numeric cert (no continuum Gibbs in kernel scope).
- **Spine errata:** A_φ amplitude-weighting (a_j vs a_i·a_j) · adjudicate the three amplitude laws.
- **Experiments:** WS2-B heteroscedastic rescue (T5's decisive test, locked rig) · σ̇ estimator
  (T4's instrument) · α_inter=0.08 A/B (from the de-calibration windows).
- **The keystone tie:** the spine's z=4 selection mechanism is `F = E − T·S_complexity` — the same
  object T1 defers to build properly. The learning functional and the crystallization functional
  are one target; whichever side reaches it first hands the other its form.

*Every claim above traces to the survey agents' verified citations; the load-bearing numerics
(WS2-B result, exp17 correlation, LT-154 magnitude) are corpus-reported, not re-run here — they
enter the record as claims-with-provenance, per the four-mode discipline.*
