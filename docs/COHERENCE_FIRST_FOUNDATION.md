# The Coherence-First Foundation
## A generative axiomatization of the Coherence Lattice program

*Draft v0.1 — 2026-05-29. A re-derivation of the program's foundations from a single
primitive — oscillators coupling on coherence ascent — written after ~200 LT experiments
that the original 2024 foundation (`papers/opus_45/coherence_energy_matter.md`) predated.
This is the spine; it is explicit about what is **proven**, what is **empirically
supported**, and the one **keystone conjecture** whose closure converts the whole program
from "selected" to "derived." Companion grounding: `grand_synthesis_physics_engine.md`
(167-theorem inventory), `theorem_registry.yaml`, the α master record
(`coherence_lattice_alpha/ALPHA_RIGOR_INVESTIGATION_HANDOFF.md`).*

---

## 0. The ontological inversion

Standard physics begins with **spacetime + fields + particles**, and tunes the couplings
between them by hand (≈26 free parameters in the Standard Model + GR).

Coherence-first begins with **oscillators + coupling**, and one arrow: *coherence ascends.*
Everything standard physics takes as given is here an **output**:

| Standard primitive | Coherence-first status |
|---|---|
| Space, dimension | **Emergent** — the effective dimension of the coupling graph |
| The graph / lattice | **Emergent** — the support of a *plastic* coupling field K |
| Particles | **Emergent** — topological phase-locked modes (vortex lines, Skyrmions) |
| Vacuum | **Emergent** — the coherent ground state (not empty; maximally phase-locked) |
| Forces | **Emergent** — coupling-mediated coherence transport |
| The constants (α, G, masses) | **Emergent** — fingerprints of the crystallization steps |

> **There is no particle in a vacuum. There are only oscillators coupling, and the
> structures coherence ascent forces them into.**

The original 2024 foundation could not say this: it took the graph as a *fixed primitive*
(its Axiom 3) and froze the coupling K. You cannot derive dimension when dimension is an
axiom. The two moves that unlock the program are: **(i) the graph is not primitive — it is
the support of a plastic K; (ii) self-interference is the generator, not a throwaway.**

---

## 1. Primitives (two)

| Symbol | Name | What it is |
|---|---|---|
| $\mathcal{O}$ | The oscillator | carries a phase $\varphi \in S^1$ and an amplitude $a \geq 0$ |
| $\ast$ | Coupling | a non-negative pairwise relation $K \geq 0$ between oscillators |

**What is deliberately NOT primitive:** space, dimension, the graph, time-as-background,
particles, fields. The phase circle $S^1$ is the *only* given geometry. Richer target
spaces ($S^2$, the $SO(3)$ frame) and the spatial dimension itself are **crystallized**, not
posited (§6).

**Remark (the graph is derived).** A "graph" is just the pattern of which $K_{ij}\neq 0$.
Since $K$ is dynamical (Axiom A_K below), the graph — and hence the effective dimension —
is an *output of the dynamics*, not an input. This is the single most important structural
difference from the 2024 foundation.

---

## 2. The generative principle

**Axiom G (Multiplicity through self-interference).**
A single oscillator, through self-interference $\mathcal{O}\ast\mathcal{O}$, gives rise to a
multiplicity of coupled oscillators $\Theta$. *The number, and the pattern of coupling
(hence the effective dimension), are not specified — they emerge from the dynamics.*

This is the 2024 Axiom 1, promoted from a one-line remark to **the engine of the theory.**
Everything downstream is what self-interference produces as it climbs (§6).

---

## 3. Substrate axioms (what coupling does)

For a multiplicity $\theta = (\vec\varphi, \vec a)$ on the coupling field $K$:

- **A_H (Coupling energy).** $H(\theta) = -\sum_{ij} K_{ij}\, a_i a_j \cos(\varphi_i-\varphi_j)$.
  Minimized by phase alignment. (Kuramoto/XY form.)
- **A_φ (Phase flow).** $\dot\varphi_i = \omega_i + \sum_j K_{ij} a_i a_j \sin(\varphi_j-\varphi_i) + d_i + \xi_i$
  — gradient descent on $H$ + intrinsic frequency + drive + bounded noise.
  *[ERRATUM fixed 2026-07-03: previously written with $a_j$-only weighting, which is NOT the
  gradient of A_H when amplitudes vary (the exact gradient carries $a_i a_j$ — LT-02:65 always
  had the product; the $a_j$-only form is a per-site metric-rescaled descent of the same $H$,
  a different modeling choice). Vacuous at $a\equiv 1$, so the Lean tree is unaffected. Found by
  the 2026-07-02 amplitude survey; T5 derivation confirms the product form (doubly-noisy channel
  mean drive $= R_0(\kappa_i)R_0(\kappa_j)\sin\Delta\theta$, MC-verified).]*
- **A_a (Amplitude reinforcement).** $\dot a_i = \gamma(r_i \bar a - a_i)$, $r_i$ = local coherence.
  Coherent oscillators grow; incoherent ones decay.
  *[STATUS NOTE 2026-07-03: this law is now REPLACED at derivation level — it provably collapses
  ($d\bar a/dt = \gamma\bar a(\langle r\rangle - 1)$, no heterogeneous interior fixed point;
  `T5_AMPLITUDE_PRECISION_2026-07-02.md` §3, cert-verified). The licensed law from the precision
  reading is $\dot a = \gamma(r - R_0(a))$ in $\kappa$-units — whose Fisher-metric form in
  resultant units is the engine's $\dot a=\gamma(r-a)$. AND the pre-registered heteroscedastic
  rescue (2026-07-02) returned PRECISION DIES on the tested rig family: amplitude is behaviorally
  decorative where tested. The $a\equiv 1$ scope of the formalized substrate stands.]*
- **A_K (Plastic coupling — the CLR).** *The coupling itself evolves:*
  $$\dot K_{ij} = \eta\big[\,R_0(K_{ij})\cos(\Delta\varphi_{ij}) - 2\lambda K_{ij}\,\big],\qquad R_0(K)=\frac{I_1(K)}{I_0(K)}.$$
  **This is the decisive addition the 2024 foundation lacked** (it had fixed $K$). Plastic
  coupling is what makes the graph, the dimension, and the constants dynamical.
- **A_bound (Finite capacity).** $\sum_i a_i^2 \leq E_{\max}$.

**Partial reduction (corpus-audited 2026-05-30 — sharper than "plausible").** A_K's *bulk
channel* **is** a derived gradient flow: with the von Mises potential
$V(K)=\eta[-\log I_0(K)+K^2/r]$, one has $dV/dK = -\eta[R_0(K)-2K/r]$ exactly (since
$\tfrac{d}{dK}\log I_0 = R_0$), so the Shannon/bulk term of A_K **is** $-\nabla_K V$ (LT-21,
α-paper §2.1). *But this is not the whole story, and the gap is load-bearing:*
- The bulk gradient flow **repels** from $K_{\rm BKT}$ (recomputed: $d\dot K/dK = +0.143 > 0$
  at $K_{\rm BKT}$ with the emergent $r^\*\approx 6.92$). $K_{\rm BKT}$ is a *repelling* fixed
  point of the derived channel.
- The **Fiedler/structural channel cannot do the job *in principle*** — it is budget-neutral
  by construction ($\sum_{ij} S_{ij}=0$, verified to 1e-14), so it redistributes coupling onto
  vortex cores but **cannot relocate the scalar mean $\langle K\rangle$.** Adversarial check:
  $\langle K\rangle$ is insensitive to the $\rho$ form (p=0.5 / p=2 / uniform / degree / random
  all land $\approx 2.40$ on *both* honeycomb and diamond — none near $2/\pi$). So the robust
  fact is the *opposite* of the hoped-for one: the mean does not flow to criticality.
- **LT-214 ("self-tunes to $K_{\rm BKT}$") contains an actual ERROR, not merely an unfinished
  step (2026-05-30 deep audit, independently reproduced).** Its published stability margin
  $F'(K_{\rm BKT})/R_0 = R_0'/R_0 + d\ln R_0(K_R)/dK - 1/K_{\rm BKT} \le -0.147$ **covertly uses
  two inconsistent values of $\lambda$**: the $-1/K_{\rm BKT}=-1.571$ cost term requires
  $\lambda=R_0/(2K_{\rm BKT})=0.238$ (linear cost), while making $K_{\rm BKT}$ an actual fixed
  point of the $R_0^2$ drive requires $\lambda=R_0^2/(2K_{\rm BKT})=0.0722$ — these differ by
  $1/R_0=3.298$ and cannot both hold for one self-consistent $\lambda$. With the FP-fixing
  $\lambda$, the true normalized slope is $+0.117$ (**repelling**), and rescuing stability would
  need the BKT cliff term $<-1.425$ whereas the physical bound-vortex cliff is $+1.425$ —
  *wrong sign*. The "theorem" is a sign error away from computing the opposite of its claim.
  Also: the registry tags LT-214 `claim_label: PROVED` while its own body begins "HYPOTHESIS"
  with the stability analysis listed OPEN — an internal inconsistency to fix (downgrade to
  HYPOTHESIS).

So the honest status: **the only channel with a proven Lyapunov/gradient structure (bulk =
$\nabla_K C$) provably REPELS from $K_{\rm BKT}$; the Fiedler channel is budget-neutral and
cannot move the mean at all; and the combined LT-214 "attractor" rests on an inconsistent-
$\lambda$ derivation that, made consistent, repels.**

> **RESOLVED 2026-05-30 — the decisive computation was run, and the single-λ self-tuning
> claim is REFUTED (proof-grade).** The §9 computation (derive the Kosterlitz cliff from the
> RG; test whether one self-consistent λ makes $\mathcal{L}=-C$ a strict Lyapunov function with
> $K_{\rm BKT}$ its unique minimum) was executed end-to-end. Result: **the RG-derived vortex
> free energy carries the BKT essential singularity** $f_{\rm free}\sim e^{-2b/\sqrt{K-K_{\rm BKT}}}$,
> so $f_{\rm free}$ **and all its derivatives vanish at $K_{\rm BKT}^+$** (verified: $f=3.1\!\times\!10^{-31}$
> at $\Delta K=10^{-3}$). The vortex cost supplies **exactly zero curvature** at $2/\pi$ — it
> cannot pin anything there. The Kosterlitz response $K_R(K)$ is the universal **upward** N–K
> jump through $2/\pi$, so the cliff $d\ln R_0(K_R)/dK$ is **wrong-signed** (+, vs the required
> $<-0.387$). And the from-scratch **seeded-vortex 2D reproduction** (L=24, 20k steps): the
> vortex persists topologically ($n_{\rm vortex}=1$) but the phase field orders to
> $\cos_{\rm bulk}=0.9995$, so every alive bond floods to the $c{=}1$ bulk value and the radial
> profile is **flat at 2.17 core-to-edge**. Three independent lines (analytic single-λ, RG cliff,
> this 2D sim) agree that **there is no clean two-sided single-λ Lyapunov attractor at $2/\pi$.**
>
> **⚠ SCOPE CORRECTION (2026-05-31) — do not over-read this refutation.** What is refuted is
> narrow and exact: *"the CLR self-tunes to $2/\pi$ as an autonomous single-λ dynamical
> attractor."* It does **NOT** refute the separate, real $K_{\rm bulk}\to 16/\pi^2$ observation
> (see §8, corrected). Two distinct fixed points were conflated here: the **thermal/no-vortex**
> channel (this box) overshoots to $\approx2.1$–$2.7$; the **Kuramoto/PLM-frozen + vortex**
> channel (the regime the α derivation actually uses) lands $K_{\rm bulk}\approx1.60$ (verified:
> 24-run L=8 grid, $1.597\pm0.009$, $-1.5\%$ from $16/\pi^2$). The "flat at 2.17" sim above is the
> *thermal red herring* — it over-orders to $\cos\approx1$, which is the wrong (dead-stat-mech)
> operating point, not the living-lattice one. So $2/\pi$ remains the imported *marginality*
> value (πK−2=0, not a bulk mean), but the claim "$K_{\rm bulk}$ pins near $16/\pi^2$ in the
> living regime" is **not** refuted — it is a real ~1.5%-consistent tendency (§8).

**Net: $K_{\rm BKT}=2/\pi$ is an IMPORTED Kosterlitz marginality constant — verified exact
($R_0(2/\pi)=0.30320246$, πK=2 at the RG separatrix), used self-consistently, but NOT a CLR
dynamical output.** Ledger split (do not file as one ambiguous claim):
- *"Bulk/Shannon CLR repels from $2/\pi$; settles at the bulk well (2.17 at r=6 / 2.73 SOC)"* — **PROVEN** (normalized logslope +0.91; deterministic from all $K_{\rm init}$; reproduced 4 ways).
- *"Vortex is NECESSARY (one-sided wall below $2/\pi$), not sufficient"* — **PROVEN (necessity only)**.
- *"CLR self-tunes to exactly $2/\pi$ as an autonomous single-λ attractor"* — **REFUTED** (essential-singularity flatness + wrong-sign cliff).
- *"$2/\pi$ is the Kosterlitz vortex-marginality value"* — **IMPORTED / DEFINITIONAL**.

**The only surviving frontier (low-to-moderate odds):** a genuinely *two-channel* mechanism —
$K_{\rm bulk}$ with $\lambda_{\rm bulk}$ and $K_{\rm core}$ with $\lambda_{\rm core}$ tied by the
Fiedler budget $\sum S_{ij}=0$ — where the bulk is set by a *budget constraint* rather than a
potential minimum, sidestepping the curvature obstruction. This is the 3D-diamond Fiedler-drain
regime where the $16/\pi^2$ bracketing was weakly (and `converged:false`) seen. If it fails,
$2/\pi$ is *definitively* imported. Certs: `out/keystone2_*.py`, `clr_vortex_kbulk_cert.py`,
`diag2.py` (supersedes the buggy `clr_bkt_lyapunov_derivation_results.json`, y0=0.208 bug).

**Consequence for α (headline correction — propagate):** the honest claim is **not** "137.036
from zero free parameters." It is **"137.036 from one imported critical value (the Kosterlitz
$2/\pi$) plus the forced lattice skeleton."** The scheme-free content remains the 29 ppm
bare-BKT result; the critical point it sits at is imported (the *marginality* value $2/\pi$),
and the bulk operating point $K_{\rm bulk}\approx16/\pi^2$ is an EMPIRICAL-conditional tendency
(§8), not a clean theorem. **Calibrated overclaim flags (errata to fix, see §8):** the α paper's
"this closes the single conjectural step" overstates (the conjectural step — marginality forcing
the dynamical pinning — is *open*, not closed); and the `clr_bkt_soc` abstract's "universal
convergence to $K_{\rm BKT}$ independent of initial conditions / geometry / parameters" overstates
(convergence is *conditional* on the Kuramoto/vortex regime, is ~1.5% low, and is `converged:false`
in the saved L=8 artifacts). *Note: the bulk well at ~2.1–2.7 is the thermal/no-vortex channel,
NOT "every run" — the living-regime runs land near 1.60; see §8.*

---

## 4. The law: coherence ascent

**Definition.** Coherence capital $C = I_\varphi \cdot \rho$, where $I_\varphi$ is the
amplitude-weighted phase alignment ("how synchronized") and $\rho$ is the structural
richness ("how much structure sustains it"). Both are required: a synchronized but
disconnected system has $C=0$; a richly connected but incoherent one has $C=0$.

**Theorem L (Coherence ascent).** Under legality (coherence floor, drift ceiling, energy
descent, noise bound), $\dfrac{dC}{dt} \geq 0$, and legal trajectories converge to
**phase-locked modes (PLMs)** — the attractors.

**Retired 2026-11-11 (v15 DESIGN 11.242).** The product $C = I_\varphi\cdot\rho$ is not the program's capital of record, and no new claim rests on it. The capital of record is free capital (`JointCoherenceAscent.freeCapital`; on the spine `SpineCoherenceAscent.freeCapital_eq_spine`; thermal form `thermalCapital`), whose ascent is proved (`joint_coherence_ascent`, `coherence_ascent_on_spine`, `thermal_joint_coherence_ascent`). The Definition and Theorem L above are kept as the canon states them; the status bullets below say what is proved.

*Status (corrected 2026-09-28; the earlier line here read "PROVEN (2024 Thm 4.1/4.2)"):* the law has
three different forms, with three different statuses.
- **Energy form: PROVEN.** The Kuramoto flow descends $H$ and converges to PLMs unconditionally
  (`Kuramoto.lean`, `LaSalle.lean` built in-tree, `KuramotoFlowGlobal.lean`).
- **Canon capital form, $dC/dt\ge0$ for $C=I_\varphi\rho$: NOT PROVEN.** The 2024/canon proof is circular:
  hypothesis A10.2 assumes the ascent (`Ascent.lean`, `Capital.lean`). Positivity of capital does not force a
  nonnegative derivative (`positive_capital_does_not_force_nonnegative_derivative`).
- **Joint free-capital form: PROVEN in Lean (kernel-checked, blessed axioms only; formal Work LMFORMAL_JOINT_COHERENCE_ASCENT_V1
  for LMHYP-0044: FORMAL_CHECK_PASS, independent Review PASS ce848c81, Decision 73082ce6 complete, grant at ceiling).** Under A_φ (identical frequencies, $a\equiv1$) together with the bulk channel of
  A_K, the joint deterministic flow is ONE gradient flow: of
  $G=-\sum_e K_e\cos\Delta\varphi_e+\sum_e U(K_e)$, $U'(K)=2K/(rR_0(K))$, in the metric
  $d\varphi^2+\sum_e dK_e^2/(\eta R_0(K_e))$. Hence the free coherence capital
  $\mathcal C=\sum_e K_e\cos\Delta\varphi_e-\sum_e U(K_e)$ never decreases along trajectories with
  positive couplings: $d\mathcal C/dt=\|\partial H/\partial\varphi\|^2+\eta\sum_e R_0(K_e)(U'(K_e)-\cos\Delta\varphi_e)^2\ge0$.
  - $\sum_e K_e\cos\Delta\varphi_e=S\cdot\bar A$ is total coupling times coupling-weighted alignment, so
    $\mathcal C$ is alignment × richness, net of a maintenance cost $U$. (Review note: $U$ is not claimed
    convex, and nothing needs it; only $r\neq0$ and $\eta\ge0$ are used, so $r<0$ is admitted.)
  - The alignment moves with the phases; no timescale separation is assumed.
  - Source: `JointCoherenceAscent.lean` (`joint_coherence_ascent`, `joint_dissipation`,
    `clrDrift_eq_mobility_form`).
  - Not covered: the canon composite $I_\varphi\rho$, the Fiedler/structural channel, amplitudes,
    heterogeneous frequencies, Langevin noise, positivity invariance, and convergence to joint equilibria.
  - **Extensions: PROVEN in Lean (LMHYP-0045: FORMAL_CHECK_PASS, Review PASS 43ac9d97, Decision c6165b9f complete,
    grant at ceiling).** Sources: `ThermalJointCoherenceAscent.lean`,
    `JointCoherenceAscentExtensions.lean`, `JointCoherenceConvergence.lean`, `JointCoherenceConvergenceUC.lean`.
    - NOISE, finite phase grid. Phases follow the master equation in detailed balance with the Gibbs law of the
      current couplings; $A_K$ is driven by $\langle\cos\rangle$. Then $\langle A\rangle+T S-\sum U$ rises at rate
      $T\sigma+\eta\sum R_0(U'-\langle c\rangle)^2$, with no timescale separation.
    - POSITIVITY of couplings is invariant.
    - A matched STRUCTURAL term keeps the ascent. Fiedler is only conditional on a simple eigenbranch.
    - CONVERGENCE to the equilibrium set: the capital converges and the dissipation tends to 0.
    - Not covered: the torus limit, a single-equilibrium limit, and coupling survival. Ascent is compatible
      with extinction: the annealed single-bond limit has no positive fixed point for $r<8.2023$.
    - Scope and prior art: `experiments/lm_core/theory/joint_ascent/PRIOR_ART_EXTENSIONS.md`.
  - **Amplitude units and the driven extension: PROVEN in Lean (LMHYP-0046: Review PASS 009d6c7c, Decision 9cfb7450
    complete, grant at ceiling)**
    (`AmplitudeJointCoherenceAscent.lean`).
    - **Abstract result.** State gradient flow plus a mobility-weighted coupling gradient descends E + ΣU.
    - **Driven extension.** With an explicit drive, the free capital obeys dC/dt = D − ∂ₜE, and
      C(b) − C(a) = ∫D − ∫∂ₜE. Capital can exceed its undriven relaxation only through drive power, which is the
      step from the relaxation law toward the growth thesis.
    - **Stuart–Landau units.** For Landau-potential units with real symmetric couplings, the amplitude-weighted bulk
      CLR, driven by amplitudeWeightedCoherence (the canon observable Re(conj w_s · w_d), not Capital.lean's amplitude-weighted PAS I_φ), keeps the undriven capital non-decreasing.
    - Not covered: Hermitian complex couplings, rotation, and boundedness. A quartic-only potential runs away
      numerically, so confinement is required.
  - It is a RELAXATION law. $\mathcal C=-G$ is bounded, and its rise is dissipation to the bath, so the
    substrate settles into coherent structure. It is not sustained growth, which still needs a resource
    (consistent with the generalized second law in `CoherenceCapitalThermodynamics.lean`).

The energy form was rigorous from day one. The capital form was not; it holds now only in the joint
free-capital form above.

> **This is the whole arrow:** coherence increases; disorder self-destructs; structure is
> what survives the ascent.

---

## 5. The keystone conjecture: structure as the attractor of the ascent

**Conjecture S (Crystallization / emergence).**
Plastic coupling (A_K) under coherence ascent (L) drives the multiplicity (G) to
**crystallize** the coupling structure — its graph, its effective spatial dimension, and its
oscillator target space — that *maximizes sustainable coherence capital*. The observed
configuration (spatial $d=3$, internal $SO(3)$, coupling-as-dynamical-field) is the **global
attractor** of this meta-dynamics.

*Status:* **OPEN — and this is the keystone.** Everything else in the program is either
proven (L), an honest substrate axiom (A_*), or a sector that crystallizes *given* the
structure (§6). Conjecture S is the single statement that, if closed, moves dimension, the
graph, and $z=4$ **from the axiom column to the theorem column** — and with them, the whole
program from "selected" to "derived."

The 2026-05-29 $z=4$ investigation sharpened *why* S is the only route: every attempt to
*select* $z=4$ from a menu of lattices either under-determines it (the simplex/Dirac
argument forces only $z\geq 3$ + no-antipodes) or is circular (propagator matching) or is
refuted (the metastable-band has no $z$-selectivity). **Selection cannot do it; only
emergence can.** The decisive, never-run experiment is in §9.

---

## 6. The escalation grid: what crystallizes, and where

Self-interference (G) under coherence ascent (L) does not climb one ladder — it climbs a
**grid** with three escalation directions. Each step opens a new closed sector of physics.
*This grid is the actual discovery order of the 200 experiments — the program climbed it
empirically before anyone wrote it down.*

> **Corpus-audited refinement (2026-05-30).** The three directions are genuinely orthogonal:
> a **spatial axis** (d: 1→2→3→4, controlling vortex dimensionality point→line→surface and
> coordination z=d+1), an **internal-target axis** (S¹→SO(3)→SU(2), controlling
> spin/fermion/gauge), and a **plasticity gate** (fixed-K → dynamical-K). They are
> **independent as phase transitions** (the SO(3) sector orders at its own critical coupling,
> 6σ-distinct, LT-94; mixed phases exist where EM orders but the frame sector doesn't) but
> **entangled as physics payoff** (the strong-force result lives *only* where 3D spatial and
> SO(3) internal meet; the gauge *group* is a spatial output, LT-87: A_d→SU(d+1)). Two
> cleanness facts to keep honest: **(a)** Dirac, g=2, and chirality are *born on the 2D
> honeycomb* (LT-77/80/89) — they are graph-grading/target-space results, not spatial-3D; only
> the *line-like* refinements (LT-79/85/86/101) are genuinely 3D. **(b)** $\alpha$ is
> colloquially "the BKT (2D) result" but ~97% of it (the $R_0^4\to118$ skeleton) is already
> Rung-2, because the exponent z=4 is the 3D coordination. The formula literally fuses a
> Rung-1 base with a Rung-2 exponent — see §7.

```
                       INTERNAL TARGET SPACE  (what each oscillator IS)
                       S¹ (phase, U(1))            →   SO(3) frame (non-abelian)
  SPATIAL    2D    ┃  RUNG 1: EM sector                (frame sector not yet
  DIMENSION        ┃  BKT, light, Maxwell,             needed in 2D)
  (WHERE the       ┃  Coulomb, α-root
   oscillators     ┃─────────────────────────────────────────────────────────
   sit)       3D   ┃  RUNG 2: matter sector       →   RUNG 3: strong sector
                   ┃  Dirac, electron=vortex-line,    SU(2) links, Yang-Mills,
                   ┃  QED, α read out, g=2            Skyrmion=proton, confinement

  META (the coupling K itself):  fixed → plastic (A_K) → DYNAMICAL FIELD  ⇒  RUNG 4: gravity
```

### Rung 0 — The substrate (dimension-agnostic)
One oscillator → many; phase flow, amplitude reinforcement, plastic coupling; coherence
ascent; PLM attractors. Holds on *any* graph, *any* dimension. **Born here:** nothing
numerical yet — these are the structural theorems (L, the PLM/Fenichel manifold, NPD).
*LT-01, 14, 16, 21.*

### Rung 1 — Self-interference in 2D: the electromagnetic sector
BKT criticality is **intrinsically two-dimensional** — and the historical record confirms
the program found Maxwell, light, and Coulomb here *before* it ever needed the third
dimension. Plastic coupling self-tunes to $K_{\rm BKT}=2/\pi$ (Nelson–Kosterlitz vortex
marginality, pure 2D-XY). The von Mises closure gives $R_0(2/\pi)=0.3032$. The U(1) phase
Goldstone is the **photon**; its transport equations are **Maxwell**; vortices are **point**
charges. **Born here:** $K_{\rm BKT}=2/\pi$, $R_0=0.3032$, $\eta=1/4$, $\sigma^2=1/2$ —
*the entire root of $\alpha$.* *LT-34 (EM bridge) and the 2D-XY constants.*

**Why promotion is forced.** In 2D the topological defects are *points* — they annihilate by
diffusion. **Matter does not persist in two dimensions.** Coherence ascent cannot stabilize
structure here, so the multiplicity climbs.

### Rung 2 — Promotion to 3D: the matter / Dirac sector
In $d\geq 3$ the vortex becomes a **line** (codimension-2) that cannot annihilate pointwise —
**persistent matter.** Bipartiteness gives a chiral Bloch Hamiltonian $H=[[0,f],[f^\*,0]]$
with protected nodal lines — the **Dirac** structure; the electron is the vortex line.
Coordination crystallizes at $z=4$ (the maximally-symmetric Dirac-protected, $\mathbb{R}^3$-
spanning coordination — currently soft-selected; emergence-pending per Conjecture S).
**$\alpha$ is *read out* here:** $1/\alpha = R_0(2/\pi)^{-4}\cdot(\pi/4)^{-(1/\sqrt e + \alpha/2\pi)}$
— a **Rung-1 constant raised to the Rung-2 coordination.** **Born here:** $z=4$, the $118\to137$
exponent, $\alpha=1/137.036$, $g=2$, the Casimir mass tower. *LT-80, 85, 87, 89; the α paper.*

**Why promotion (internal) is forced.** A phase has no orientation; it cannot carry a
non-abelian charge. To open the strong sector the *oscillator itself* must escalate.

### Rung 3 — Internal escalation: $S^1 \to SO(3)$ frame, the strong sector
Promote the oscillator's target space from a phase to a **frame** ($SO(3)$, with $SU(2)$
links). Non-abelian gauge structure crystallizes: **Yang-Mills**, **confinement** (area
law), the **proton** as an $SO(3)$ Skyrmion ($\pi_3$ charge), spontaneous matter genesis
(a vortex nucleates a Skyrmion). **Born here:** the gauge constants, the Koide relation
$Q=2/3$, the proton mass. *LT-36, 43, 58, 63, 119, 195–198.*

### Rung 4 — The coupling becomes a dynamical field: gravity
The final escalation is meta: the coupling field $K$ — which mediates everything else — itself
becomes a **dynamical, covariant participant.** Its coarse-grained, $K$-weighted bond
covariance **is the metric** $g_{\mu\nu}$; geodesics, the inverse-square law, and Newton's
$G$ (from walk-counting, $G\propto\alpha^{21}$) follow. Gravity is what coherence looks like
when the medium that carries it can itself bend. **Born here:** $G=6.674\times10^{-11}$.
*LT-38; `coherence_lattice_gravity`.*

---

## 7. The constant-to-rung map

Every derived constant has a **birth rung** — the level of self-interference at which it
first becomes meaningful. This is the single cleanest statement of "where the numbers come
from."

| Constant | Value | Birth rung | What it is | Output? |
|---|---|---|---|---|
| $K_{\rm BKT}=2/\pi$ | 0.6366 | **1 (2D)** | 2D-XY Nelson–Kosterlitz jump — **imported**, held fixed across d, carried to 3D by an *unproven* transverse-slice argument; genuine 3D-XY coupling is a different number (K_c≈0.4542) | ✗ imported (self-tuning is HYPOTHESIS, LT-214) |
| $R_0=I_1/I_0(2/\pi)$ | 0.3032 | **1 (2D)** | von Mises ratio — a *function evaluation* of $K_{\rm BKT}$, not itself dynamical | ✗ (evaluation of an input) |
| $\eta=1/4,\ \sigma^2=1/2$ | — | **1 (2D)** | BKT anomalous dimension / phase variance | ✗ (from imported K) |
| $\tau=0.96/\sqrt d$ | — | **0** | bond-death threshold on $S^{d-1}$ (target-sphere dim) | — |
| $z=4$ | 4 | **2 (3D)** | coordination — **selected** (z≥4 proved for 3D bipartite spanning, LT-82; never crystallized) | ✗ hand-fed (§9) |
| $\alpha$ | 1/137.036 | **2 (3D)** | $R_0^{-4}$: **Rung-1 base raised to Rung-2 exponent** (~97% is the 3D z=4 skeleton) | derived value, not dynamical output |
| $g$ | 2.00231930 | **2 (3D)** | tree g=2 born on 2D honeycomb (LT-80); precision needs dynamical-K | — |
| PAS | 0.766 | **3 (frame)** | $SO(3)$ hybridization coherence | empirical |
| Koide $Q$ | 2/3 | **3 (frame)** | $(d-1)/d$ — also encodes d=3 | — |
| $G$ | $6.674\times10^{-11}$ | **4 (dyn-$K$)** | walk-counting $\alpha^{21}$ on the metric (bare $\alpha^{21}$=23.6% is the rigorous headline) | — |

**The quantitative seam (the honest headline of the whole map):** *the corpus outputs
**coupling values**, never **connectivity**.* The only would-be dynamical outputs are
$K_{\rm BKT}$ and the noise amplitude — and even those are not yet proven (LT-214 is
HYPOTHESIS; the bulk-CLR flow repels from $K_{\rm BKT}$, §3). **No constant in this table is a
proven dynamical output today.** Dimension and coordination are *selected among inputs*, never
crystallized. That is not a weakness to hide — it is the precise location of the keystone (§9).

---

## 8. Epistemic ledger

| Layer | Statement | Status |
|---|---|---|
| **The law** | Energy descent + PLM convergence (L, energy form) | **PROVEN** |
| **The law** | Free-capital ascent under A_φ + bulk A_K (joint, `JointCoherenceAscent.lean`) | **PROVEN (Lean; LMHYP-0044 Decision 73082ce6, grant at ceiling; scope in §4)** |
| **The law** | Extensions: finite-grid noise, positivity invariance, matched structural term (conditional Fiedler), convergence to the equilibrium set | **PROVEN (Lean; LMHYP-0045 Decision c6165b9f, grant at ceiling; scope in §4)** |
| **The law** | $dC/dt\geq 0$ for the canon composite $C=I_\varphi\rho$ | **RETIRED 2026-11-11** (not the capital of record; not pursued; the 2024 proof is circular, A10.2) |
| **Substrate** | A_H, A_φ, A_a, A_bound | **AXIOMS** (honest modeling choices) |
| **Plasticity** | A_K (the CLR) | **AXIOM**; the bulk channel is now **DERIVED** as the natural gradient (mobility $\eta R_0$) of the joint free-capital functional (`clrDrift_eq_mobility_form`); the Fiedler channel remains **open**; a gradient of the retired canon composite is not pursued |
| **Generator** | G (self-interference → multiplicity) | **AXIOM** |
| **Rung sectors** | EM (1), Dirac/α (2), strong (3), gravity (4) | **EMPIRICALLY SUPPORTED / partially derived** (200 LT) |
| **Keystone** | S (structure = attractor of the ascent) | **OPEN — the whole game** |

**Axiom-count honesty (corpus-audited — do not inflate this).** The 2024 foundation had
~17 independent assumptions (8 axioms + 6 postulates + a *defined* α). Real reductions that
**hold up**: fixed-K → CLR bulk channel (genuine gradient flow); Maxwell/photon →
LT-34/35/39; defined-α → the $R_0^4$ skeleton (integer-rigid, exact given $R_0,z$);
gauge-group → LT-87 (PROVED). But the honest residual is **~6–7 assumptions, not 2** — the
"2 hard axioms" framing hides smuggled structure that the selection principle silently needs:
(a) the S¹ target, bipartiteness, and the star-vertex $R_0^z$ form are un-axiomatized inputs;
(b) $K_{\rm BKT}=2/\pi$ is an imported 2D constant, not an output; (c) the Fiedler channel
required for every "self-tunes to $K_{\rm BKT}$" result is engineered, monotonicity only
numerical; (d) the graph/dimension is hand-fed in **100% of experiments** (`genesis.rs:90` =
`DiamondGraph::cubic_3d`). The reduction is real (~17 → ~6–7); the "→ 2" was aspirational.
The cost is honest and concentrated: it is carried on **Conjecture S** (graph crystallization)
plus the **$K_{\rm BKT}$-stability** gap — neither yet a theorem.

**Overclaim ledger (caught by the 2026-05-30 corpus audit — flagged so they never propagate):**
- LT-214 (CLR self-tunes to $K_{\rm BKT}$) — **REFUTED (single-λ), 2026-05-30** (was already
  mislabeled `PROVED` in the registry while its own body said HYPOTHESIS). Decisive computation
  run: essential-singularity flatness + wrong-sign cliff + flat-profile sim. See §3. Downgrade
  the registry `claim_label` accordingly.
- `clr_bkt_soc` paper abstract ("we prove… universal convergence to $K_{\rm BKT}$ independent of
  initial conditions, lattice geometry, and CLR parameters") is **contradicted by its own
  `data/` and a fresh rerun** (all runs land 2.1–2.17, gap +30% to +240%). Overclaim — fix.
- α derivation's "this closes the single conjectural step / 137.036 from zero free parameters"
  is **false as stated**: $K_{\rm BKT}=2/\pi$ is imported, not a CLR output. Correct headline:
  "137.036 from one imported critical value (Kosterlitz $2/\pi$) + the forced lattice skeleton."
- **The $K_{\rm bulk}\to 16/\pi^2$ status — CORRECTED 2026-05-30 from the ACTUAL journals (read
  directly this time; my prior "cherry-picked / overshoots to 2.1" was WRONG — it measured the
  wrong dynamics).** Verified sources (these files exist and were read):
  `journal/theory/2026-03-06-kbulk-crossing-reconciliation.md`,
  `2026-03-07-kbulk-follows-from-base.md`, `2026-03-08-kbulk-maxent-derivation-attempt.md`,
  `2026-04-05-kuramoto-not-mc-bkt-operating-point.md`.

  - **The "overshoot to 2.1" is a DIFFERENT DYNAMICS, not a refutation (the key correction).**
    There are two distinct fixed points: the **MC thermal** one (Gibbs-averaged $\cos\Delta\theta$
    → $K_{\rm bulk}\approx2.0$–$2.1$) and the **Kuramoto / PLM-frozen** one (phases lock, $\cos$ is
    the frozen value → $K_{\rm bulk}\approx1.6$). The α derivation legitimately uses the
    PLM-frozen point (justified by the PLM-Freezing Lemma: a living/CLR lattice settles into
    phase-locked modes, it is *not* a thermal ensemble). **The 2.1 the simplified scripts and the
    prior adversarial pass produced is the thermal red herring — they over-ordered to $\cos≈1$ or
    ran the MC dynamics, not the PLM-frozen operating point.**
  - **What the Kuramoto/PLM sims actually show:** deterministic Kuramoto+CLR co-evolution lands
    $K_{\rm bulk}\in[1.59,1.66]$ across seeds at $L=6,8$, center $≈1.62$ — **consistent with
    $16/\pi^2=1.6211$ at the ~3% level.** Honestly NOT converged to tight tolerance; $L\to\infty$
    from only two sizes; FSS incomplete.
  - **The value is DERIVED conditional on ONE physical claim — vortex marginality, $K_{\rm
    eff}=K_{\rm BKT}=2/\pi$.** The algebra $K_{\rm bulk}=z\,K_{\rm BKT}^2=16/\pi^2$ is *proven*
    given marginality (via the proven base$=\pi/z$ + bipartite halving). The maxent route gives
    the same: $K_{\rm bulk}\propto z/\pi^2$ structure derived, but the coefficient $16$ requires
    the marginal vortex — i.e. *every route (algebra, maxent, sim) reduces to marginality.* The
    marginality itself is the open dynamical question.
  - **The $r^*$ coincidence is GENUINE PARTIAL SUPPORT (not back-solving).** FIRST-HAND VERIFIED
    (`out/lt191_overnight_report.txt`, file confirmed to exist, contents read 2026-05-30):
    `files=136`, `points_branch_pure=1157`, `delta_omega_zero_cross_r=5.892721` — a spectral
    $\Delta\omega$ sign-change crossing that does **not** reference $16/\pi^2$. The
    **thermodynamic** route $\langle K\rangle_{\rm bulk}=16/\pi^2$ gives $r^*=5.905$ (paper.tex:786,
    verified). They agree to 0.2% from *different observables* — this is the strongest item in the
    cluster. **Caveats I CAN verify:** it is 0.2% on $r^*$, not on $K_{\rm bulk}$ (which is ~1.5%
    low, below); both routes share the CLR framework. **A $\lambda$-independence control (vary
    $\lambda$, check $r^*_{da_1}$ tracks $r^*_{\rm BKT}$) would settle whether the agreement is a
    genuine coincidence vs an artifact of a tuned $\lambda$ — I PROPOSE this; I have NOT verified
    whether it was run, and attribute it to no source.**

  **Reconciliation with the $K_{\rm BKT}$-self-tuning refutation (§3):** these are consistent and
  both correct on their narrow points. The refutation showed there is no clean *two-sided
  single-λ Lyapunov attractor* at $K_{\rm BKT}$ — true. But the actual mechanism is **not** a
  two-sided attractor: it is **CLR drive (pushing $K$ up) against the vortex-marginality cap
  (which forbids a free vortex above $K_{\rm BKT}$)** — a one-sided wall + drive → constrained
  operating point at the cap. The refutation's own "vortex is NECESSARY (one-sided wall), not
  sufficient (no two-sided attractor)" finding *is* this picture. So: $K_{\rm BKT}$ is not an
  unconstrained dynamical output, but $K_{\rm bulk}\approx16/\pi^2$ as the **constrained**
  operating point (CLR drive ∧ marginality cap) is a real, ~3%-consistent tendency with a
  suggestive 0.2% independent $r^*$ corroboration.

  **Honest node kind: EMPIRICAL (conditional) / partially-derived.** Value algebraically forced
  *given* marginality; marginality is a strong physical argument with ~3%-consistent sims and a
  0.2% spectral coincidence, but lacks (a) a tight multi-seed FSS and (b) the $\lambda$-control
  for $r^*$ independence. **Stronger than "refuted"; weaker than the α paper's "DERIVED, 3/3
  converged."** The two open experiments (FSS + $\lambda$-control) are the genuine remaining work.
- LT-47 (Wilson-Fisher $d_c=3$) is **HYPOTHESIS**-labeled, and the canon reads "d=3: marginal
  (triviality)" — it argues d=3 is the *trivial Gaussian* point, which is a *weaker* and
  arguably *opposite* statement to "the special dimension where matter closes." Do not cite it
  as a clean independent d≤3 ceiling.
- "EM is Rung-1 2D" is true for the *field equations* (LT-34/35/39, actually dimension-generic)
  and the *base number* $R_0$, but **false for the value of α** (97% Rung-2).

---

## 9. What "done" looks like — and the one decisive experiment

**Done** = Conjecture S is a theorem: a single variational principle ("maximize sustainable
coherence capital") whose sequence of increasingly-stable critical points, indexed by
(spatial dimension, internal target space, coupling status), has its global maximum at
$(d=3,\ SO(3),\ \text{dynamical-}K)$ — so that $z=4$, $d=3$, the gauge sector, and gravity
*all* fall out of the ascent, and the substrate axioms reduce toward three.

**The one experiment that would crack the keystone** (never run; every selection route
bottlenecks on exactly its missing clause):

> Take the CLR coherence-capital functional $C[\{\delta\}]$ as a function of bond geometry,
> at $K=K_{\rm BKT}$, and ask whether the equiangular tetrahedron **strictly maximizes native
> coherence capital** ($I_\varphi$ / PLV / capital — *not* an imported fermion or Coulomb
> criterion) over all non-antipodal, $\mathbb{R}^3$-spanning, equal-length bond sets
> $\{z{=}3\ \text{octant},\ z{=}4\ \text{simplex},\ \text{non-antipodal}\ z{=}5\ \text{cone},\ z{=}6\ \text{antiprism},\ \text{hyperhoneycomb}\}$.

*(Note, 2026-11-12. The product capital $C = I_\varphi\cdot\rho$ named in this section was
retired as the capital of record on 2026-11-11 (v15 DESIGN 11.242). A neighbouring test has
been run since this section was written: across whole lattices, $z=4$ as the maximum of that
product was refuted on 2026-07-06 (`docs/living_mind_paper/10_validation_ledger.md`, row N1:
the product rises with $z$ at every step, and bcc with $z=8$ tops both panels). That row
leaves the structural $z=4$ untouched and names the constrained form as the live hypothesis.
Whether it settles the experiment above, which restricts to non-antipodal bond sets, has not
been checked. Nothing else in this section is reworded.)*

If the simplex wins on the substrate's *own* observable, $z=4$ becomes a theorem and
Conjecture S has its first concrete instance. If a $z=3$ or $z=5$ competitor ties or beats
it, $z=4$ is confirmed soft and S needs a different mechanism. Either way it is decisive,
and it is the local form of the grand question: **does coherence ascent, left alone,
crystallize coordination-4?** That is the experiment the whole program has been walking past
since 2024.

**The global form of the same experiment (the one unbuilt rung).** Every emergence primitive
already exists — nucleation (LT-196), attractor-genesis (LT-197), clean-vacuum genesis
(LT-220), self-organized criticality (LT-214), derived noise (LT-219), K-as-metric (LT-38) —
**except** a theorem/experiment where the *graph itself* (d, z) is the fixed point of recursive
self-interference. Even the "matter from nothing" genesis runs on a hand-fed diamond
(`genesis.rs:90` = `DiamondGraph::cubic_3d(l)`). The decisive global experiment: **replace the
hard-coded diamond with an amorphous/random initial graph (or a CLR-on-connectivity rule that
evolves the edge set) and test whether local d→3 and z→4 emerge.** Falsifier: if nothing near
diamond/z=4 crystallizes from a generic graph, then d=3/z=4 are permanently *inputs* and
"self-interference generates the graph" (Axiom G's graph-half, Conjecture S) is false. Nothing
else in the program is more decisive — it converts S from aspirational to established, or kills
it.

**Second keystone gap (co-equal): the $K_{\rm BKT}$-stability problem.** Prove (not numerically
confirm) that the coupled CLR + Fiedler + vortex fixed point at $K_{\rm BKT}$ is an *attractor*,
with a $\rho$ whose monotonicity is derived rather than engineered. The bare bulk-CLR flow
*repels* from $K_{\rm BKT}$ (§3), so the entire "$2/\pi$ is an output" claim rests on this
unproven stabilization. Closing it promotes LT-214 HYPOTHESIS → theorem and yields the
program's **first genuine dynamical output**. (Third, deeper seam: derive a *3D* critical
coupling intrinsically instead of importing $2/\pi$ via the transverse-slice argument, or prove
that slice reduction rigorously — else the α value sits on a 2D constant the 3D theory has not
earned.)

---

*Draft v0.1. The dream stated precisely: one substrate (oscillators + plastic coupling), one
law (coherence ascent), one open keystone (structure as the attractor). Everything else —
dimension, the graph, the particles, the constants — is what the ascent builds on its way up.*
