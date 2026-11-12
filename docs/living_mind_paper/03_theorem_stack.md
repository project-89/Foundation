# Part 3 — The Certified Theorem Stack

> **Retired 2026-11-11 (v15 DESIGN 11.242).** The product $C = I_\varphi\cdot\rho$ is not the program's capital of record, and no new claim rests on it. The capital of record is free capital (`JointCoherenceAscent.freeCapital`; on the spine `SpineCoherenceAscent.freeCapital_eq_spine`; thermal form `thermalCapital`), whose ascent is proved (`joint_coherence_ascent`, `coherence_ascent_on_spine`, `thermal_joint_coherence_ascent`). This draft predates the retirement; the paper pass will reword it.

*Living Mind paper, Part 3. Part 2 (`02_substrate_physics.md`) narrates the medium; this part certifies
it. The Foundation is a machine-checked derivation DAG — at the time of writing, **95 nodes**
(`generated/registry.yaml`, `node_count: 95`): 94 `proven` theorems and 1 `assumed` axiom
($K_{\mathrm{BKT}}=2/\pi$), across three rungs (80 at Rung 0, 2 at Rung 1, 13 at Rung 2). Every `proven`
node's axiom basis is the blessed three and carries no `sorry`; the CI proves it on every build. This
part reads the ladder rung by rung: for each theorem, its informal statement, its Lean name, its tier,
and — the point of a theorem stack for an *architecture* — **what it licenses**: which mechanism of the
Living Mind it makes legitimate rather than merely plausible.*

**Tier vocabulary (mandatory on every claim, never rounded up).**
**PROVEN-KERNEL** — Lean node, axiom basis $\subseteq$ blessed three (`propext`, `Classical.choice`,
`Quot.sound`), no `sorry`, gated by `ci/check.sh`. **PROVEN-PAPER** — complete paper-level proof, or
composed entirely from PROVEN-KERNEL/PROVEN-PAPER inputs with hypotheses named. **MEASURED** — frozen
empirical verdict, commit cited. **DERIVED** — composed on paper from labelled inputs. **CARRIED** —
standard physics imported and named. **HYPOTHESIS** — a named open link. **REFUTED** — a frozen
negative. **IN-FLIGHT** — pre-registered, gate commit cited, verdict not yet fired.

**Shared notation.** $\theta_i\in S^1$ phases; $K_{ij}$ learned symmetric coupling; $D$ program
temperature with $\beta = K/D$ (LT-18); $K_{\mathrm{BKT}}=2/\pi\approx0.6366$;
$\tau^\*=R_0(K_{\mathrm{BKT}})=0.30320246$; $R_0(K)=I_1(K)/I_0(K)$ von Mises mean resultant; order
parameter $r$; capital $\hat C=I_\varphi\cdot\rho$; energy $H=-\sum K_{ij}\cos(\theta_i-\theta_j)$; EP
nudge $\pm\beta_n$; Fiedler value $\lambda_2$; QLRO the critical phase.

---

## 3.0 How to read the stack

The ladder is not a list of pretty lemmas; it is a **licensing chain**. Each architectural mechanism of
the Living Mind — the plasticity rule, the two-phase learning contrast, the runtime coherence gate, the
convergence guarantee, the operating-point pin — is a design decision that could be wrong. A node in the
stack is the certificate that a given mechanism is mathematically what the architecture assumes it is.
Where a mechanism is *not* fully certified, the stack says so with a tier tag and names the open link;
the honest gaps are as much a part of the trust story as the proofs, because the anti-drift machine
(§3.M) makes a fake theorem fail to compile.

The rung structure encodes the derivation order (`ARCHITECTURE.md §4`): Rung 0 substrate, Rung 1 EM/2D,
Rung 2 matter/3D. A node lives at its birth rung and may reference only same-or-lower rungs; an upward
reference is a cleanness violation the `gen_views` rung gate turns red.

---

## 3.A Rung 0 — the Bessel / $R_0$ dressing tree (the order parameter as an invertible dial)

Everything rests on the von Mises order parameter $R_0(K) = I_1(K)/I_0(K)$, the mean resultant length of
the phase distribution. In this program $R_0$ is *not* an opaque special function: $I_0$ is the
normalizer of the von Mises distribution and $I_1/I_0$ its mean cosine, so the faithful definition is
the integral

$$
I_0(K) = \tfrac1\pi\!\int_0^\pi\! e^{K\cos\theta}\,d\theta,\qquad
I_1(K) = \tfrac1\pi\!\int_0^\pi\! e^{K\cos\theta}\cos\theta\,d\theta,\qquad R_0 = I_1/I_0,
$$

built from scratch with no Bessel axiom (mathlib has no modified-Bessel API — this tree is upstreamable).

- **The gradient-flow identity** — $\dfrac{d}{dK}\log I_0(K) = R_0(K)$. `hasDerivAt_log_I0`
  (`Bessel.lean:87`, **PROVEN-KERNEL**, differentiate under the integral, $I_0'=I_1$). *Licenses:* the
  entire CLR-as-gradient-flow chain (§3.C) — it is the one library fact the learning rule needs, proven
  rather than postulated.
- **Strict monotonicity** — $R_0$ is strictly increasing on $[0,\infty)$: `R0_strictMonoOn`
  (`R0Monotone.lean`, **PROVEN-KERNEL**). *Licenses:* the order parameter is an **invertible dial** —
  the band-edge injectivity (§3.G) and the well-definedness of $a^\* = R_0^{-1}(r)$.
- **The susceptibility** — $\chi = dR_0/dK > 0$ for $K>0$ (von Mises variance positivity):
  `R0_deriv_pos` (**PROVEN-KERNEL**), with the closed form $R_0' = 1 - R_0^2 - R_0/K$
  (`susceptibility_eq`). *Licenses:* linear-response monotonicity; the capacity slope $dC/d\beta=\beta\chi>0$.
- **The certified value** — $R_0(2/\pi) \in (0.3031, 0.3033)$, i.e. $\tau^\* = 0.30320246$:
  `R0_two_div_pi_bound` (`R0Interval.lean`, **PROVEN-KERNEL**, Wallis $\to$ Taylor enclosures). *Licenses:*
  the PLM threshold $\tau^\*$ and its correction of the frozen $0.2975$ erratum; it feeds the α skeleton
  $\mathrm{inv\_R0\_pow4\_skeleton} \in (118.1,118.6)$ (**PROVEN-KERNEL**), the integer-rigid core of
  $\ln(1/\alpha)$.
- **The entropy/spectrum dictionary** — $R_0 = e^{-m}$ (coherence is the damped mass gap,
  `R0_eq_exp_neg_massGap`), $m = -\log R_0$ (`massGap_eq_neg_log_R0`), $\mathrm{ZPE} = \int_0^\beta(1-R_0)$
  (`zpe_eq_integral`), all **PROVEN-KERNEL** (LT-57). *Licenses:* the information-theoretic reading of the
  substrate (Part 2's "coherence = order").
- **The Turán inequality** — $I_1(K)^2 > I_0(K)\,I_2(K)$ for $K>0$: `turan`
  (`BesselTuran.lean:294`, **PROVEN-KERNEL**). Proven by the derivative-ascent route (the pointwise
  symmetrized kernel $1+ab-a^2-b^2$ is *not* sign-definite — $S(0,\pi)=-2$ — so the naive route dies):
  $D(K)=I_1^2-I_0I_2$ has $D(0)=0$ and $D'=(I_0/2)(I_1-I_3)>0$. *Licenses:* the sharp
  susceptibility-gap inequality **[SCHA-SHARP]** $K(1-R_0^2)<2R_0$ (`scha_sharp`, `BesselTuran.lean:316`),
  which makes $R_0(K)/K$ strictly antitone and hence the SCHA/CLR dressed coupling **single-valued** —
  §3.H's uniqueness, now unconditional.

> **What Rung 0's dressing tree buys:** the order parameter is a certified, invertible, strictly monotone
> dial with a certified value at $2/\pi$, an exact gradient identity, and a sharp Turán bound. Every later
> claim that "the coupling determines the coherence and vice versa" cashes out here.

---

## 3.B Rung 0 — capital (the objective, LT-01)

Coherence capital $\hat C = I_\varphi\cdot\rho$ is the functional the substrate climbs. The product
structure is certified: `capital_both_required` (**PROVEN-KERNEL**) — both factors are necessary, the
capital vanishes if either does; `capital_deriv` and `capital_le_of_le` — the product is monotone in each
factor. *Licenses:* using $\hat C$ as the ascent objective and as the frozen z=4 observable (Part 2,
§2.4) without a separately-tunable success metric.

---

## 3.C Rung 0 — the learning rule is a gradient flow (N-CLR-GRAD)

The plasticity that shapes the coupling manifold is the bulk/Shannon channel of the Coherence Learning
Rule:

$$
\dot K \;=\; \eta\big[\,c\,R_0(K) - 2K/r\,\big],\qquad c=\cos\Delta\varphi,\ \ \lambda=1/r,
$$

and it is **PROVEN-KERNEL** that this is $-\nabla_K V$ for the von Mises potential
$V(K) = \eta[-c\log I_0(K) + K^2/r]$: `clrDrift_eq_neg_grad_vonMisesPotential` (`CLR.lean:36`), resting on
the Bessel gradient identity of §3.A. *Licenses:* the plasticity is a genuine **Lyapunov/gradient flow**
— the one channel with a proven gradient structure, so learning descends a potential rather than
wandering.

**Honest scope, stated in the node itself.** This does *not* make $K_{\mathrm{BKT}}=2/\pi$ a dynamical
output: the bulk flow provably *repels* from it. The repel cert (`certs/clr_repulsion/repel_cert.py`,
**MEASURED/cert**, drift $+0.1192\,\eta$, slope $+0.1428>0$ at $2/\pi$) is exactly why the operating
point is a *constrained* boundary optimum (§3.G), not an attractor — and why a single-$\lambda$ CLR
self-tuning to $K_{\mathrm{BKT}}$ is **REFUTED** (LT-214, three independent lines). What survives: the
vortex mechanism is necessary (PROVEN), and $K_{\mathrm{bulk}}\approx16/\pi^2$ is EMPIRICAL-conditional.

---

## 3.D Rung 0 — learning without backprop: finite-temperature equilibrium propagation

This is the node that licenses the Living Mind's most consequential architectural claim: that a physical
substrate can compute the exact gradient of a task loss by settling twice, with no adjoint pass. At
temperature $D$ (with $\beta=K/D$) the settled substrate is the Gibbs ensemble
$\rho_\beta(i)\propto e^{\beta u_i}$, $u=-H/K$. Nudging the output toward the target *tilts* the energy by
the loss, $u\mapsto u-\lambda L$. The theorem:

$$
\boxed{\ \partial_K\langle L\rangle_{\mathrm{free}} \;=\; -\,\partial_\lambda\big|_0\,\big\langle \partial_K u\big\rangle_{\mathrm{nudged}}\ } \qquad
\big(= \beta\,\mathrm{Cov}_{\mathrm{free}}(L,\partial_K u)\big).
$$

`finiteTempEP` (`FiniteTempEP.lean:206`, **PROVEN-KERNEL**, exact at finite ensemble — no small-$\lambda$
approximation). "Run the physics twice — free and nudged — difference the *local* thermal averages of
$\partial_K u$, and you have the exact loss gradient." The two faces meet by covariance symmetry: the
$\lambda$-face is the EP engine (`gibbsTilt_hasDerivAt`, nudge-response $=-\beta\,\mathrm{Cov}$), the
$K$-face is LT-21's score identity with the task cost in place of $I_H$ (`gibbsLossGrad_hasDerivAt`).

*Licenses:* **the learning rule.** The symmetric-$\pm\beta_n$ two-phase EP contrast IS gradient descent
on the expected loss, with $O(\beta_n)$ one-sided bias ($O(\beta_n^2)$ symmetric) — the second equilibrium
*is* the gradient computation, no backpropagation. The zero-temperature envelope form is the $\beta\to\infty$
limit (CARRIED); the continuum/Langevin version is CARRIED.

**Two riders on the same machinery.**
- **The legality multiplier (KKT).** At a constrained optimum of the Gibbs-averaged loss subject to a
  legality constraint $g(K)\le 0$, the multiplier $\mu$ exists, is $\ge 0$, vanishes off the boundary
  (complementary slackness = the exp17 interior zero-correlation regime), and on the boundary balances the
  score-identity gradient: `gibbs_kkt_stationarity` (`KKT.lean:163`, **PROVEN-KERNEL**), built on a 1-D
  inequality-KKT theorem `kkt_stationarity_1d` that is **absent from mathlib** (checked 2026-07-03 —
  upstreamable). *Licenses:* "$\lambda$ is the legality multiplier" — the old scalarization knob exists
  only as the state-contingent KKT multiplier of the constraint form.
- **The information face.** $C(\beta) = -\log I_0(\beta) + \beta R_0(\beta) = \log 2\pi - S_{\mathrm{vM}}
  = \mathrm{zpe} - \beta(1-R_0)$, with $dC/d\beta = \beta\chi > 0$: `channelCapacity_hasDerivAt`,
  `channelCapacity_eq_entropy_deficit` (`ChannelCapacity.lean`, **PROVEN-KERNEL**). This **kernel-refutes**
  LT-78 Cor 9.2 (its claim rested on $dC/dK=R_0$, which is false — the correct derivative is $\beta\chi$, so
  the "capacity-as-CLR-objective" corollary collapses). *Licenses:* the honest statement that capacity
  *rises* along any CLR segment with $\dot K>0$ but is **not** the Lyapunov functional — the certified
  Lyapunov is $V$ (§3.C).

---

## 3.E Rung 0 — the coherence gate (E1 discharge, the grounded Laplacian)

Equilibrium propagation has a silent precondition (E1): the free phase must settle at an isolated,
nondegenerate minimum of the clamped energy. At a clamped critical point $\theta^\*$, the free-block
Hessian of $H$ is the **grounded weighted Laplacian** with effective weights
$w_{ij} = K_{ij}\cos(\theta^\*_i-\theta^\*_j)$, whose quadratic form is the grounded Dirichlet energy. The
kernel proves:

- **abstract positive-definiteness** — the grounded-Laplacian form is PD when weights are nonnegative and
  every vertex reaches a positively-grounded vertex through positive-weight edges (connectivity encoded as
  genuine `ReflTransGen` reachability, nothing about the conclusion assumed): `grounded_quadform_posDef`
  (`GroundedLaplacian.lean:85`, **PROVEN-KERNEL**);
- **the Hessian identity on the real energy** — the second directional derivative of $H$ *is* the weighted
  Dirichlet form $\sum_{ij}K_{ij}\cos(\theta_i-\theta_j)(x_i-x_j)^2$, proved by two `HasDerivAt` chains,
  no matrix Hessian assumed: `kuramotoLine_secondDeriv` (`GroundedLaplacian.lean:275`, **PROVEN-KERNEL**);
- **the capstone** — at a coherent clamped critical point (weights $\ge 0$ on incident bonds, free
  components grounded) every admissible line has zero slope and strictly positive second derivative:
  `kuramoto_coherent_critical_strict` (`GroundedLaplacian.lean:377`, **PROVEN-KERNEL**).

The $\tau^\*$ tie makes the sign hypothesis the program's own: a $\tau^\*$-coherent bond has
$\cos\ge R_0(K_{\mathrm{BKT}})=0.3032>0$ (phase gap $\le 72.35^\circ$), so PLM-coherence supplies weight
positivity *with margin* (`tau_star_coherent_pos`, `BandEdge.lean:79`).

*Licenses:* **the runtime coherence gate.** E1 is discharged as a checkable $O(E)$ condition — verify
$\tau^\*$-coherence before each EP measurement — rather than assumed as a universal reachability theorem
(the trajectory half stays OPEN, wired-not-proven; the O(E) gate is a runtime module,
`experiments/ep_vehicle/coherence_gate.py`). This is the "wire, don't prove" decision made law.

---

## 3.F Rung 0 — the ascent law (convergence to phase-locked modes)

The canon's "Theorem 7.1 (coherence ascent)" was found **circular** — its proof reads "Item (1) is
exactly assumption (A10.2)," and A10.2 *assumes* $dC/dt\ge\delta_+$. The Foundation replaces it with a
genuine, unconditional convergence law, built as a ladder:

1. **Gradient-flow descent** — along $\dot\theta=-\nabla H$, $\frac{d}{dt}H(\theta(t)) = -\lVert\nabla
   H\rVert^2 \le 0$: `gradientFlow_hasDerivAt`, `gradientFlow_descent` (`Ascent.lean`, **PROVEN-KERNEL**,
   fully general on any real Hilbert space) — the Lyapunov mechanism the circular canon only assumed.
2. **LaSalle invariance** — descent + bounded-below $\Rightarrow$ the $\omega$-limit set lies in
   $\{\nabla H = 0\}$: the LaSalle principle, **absent from mathlib**, built here
   (`lasalle_gradientFlow_omegaLimit_subset_critical_of_bddBelow`, **PROVEN-KERNEL**, upstreamable).
3. **Kuramoto instantiation** — $H$ has gradient `kuramotoGrad` everywhere (`kuramoto_hasGradientAt`),
   is continuous, and is globally bounded below ($H\ge-\sum|K_{ij}|$, `kuramoto_bddBelow`) — so the
   bounded-below hypothesis is *automatic* for the real energy, nothing assumed.
4. **The global flow** — the Kuramoto ODE is packaged as a genuine `Flow` (field globally Lipschitz +
   bounded $\Rightarrow$ global existence, uniqueness `kuramoto_integralCurve_unique`, group law, joint
   continuity — `KuramotoFlowGlobal.lean`, mathlib has no Flow-from-vector-field constructor).

The capstone:

$$
\textbf{kuramoto\_converges\_to\_PLMs} \;:\; \text{the Kuramoto gradient flow's }\omega\text{-limit}\subseteq\{\nabla H = 0\}\ \ (\textbf{unconditional}),
$$

**PROVEN-KERNEL** — the genuine, non-circular replacement for canon Thm 7.1. A reusable spinoff,
"bounded + globally-Lipschitz field $\Rightarrow$ global `Flow`," falls out (upstreamable).

*Licenses:* **convergence.** The Living Mind's substrate is guaranteed to settle to phase-locked modes
(critical points of the coherence energy) — the ascent law the architecture assumes is now derived from
descent + boundedness, with the one honest remainder (the LaSalle capstone fires on the real system once
the `Flow` is in hand, which it now is). *Honest scope:* the $I_\varphi\leftrightarrow -H$ bridge that
turns energy-descent into *capital*-ascent (the composite $\rho$ machinery + amplitude/drive sectors)
stays FRONTIER.

---

## 3.G Rung 0 — the edge (the operating point is a boundary optimum on the BKT line)

Why does the system live *at* criticality? Not by fine-tuning, but because the operating point is a
constrained boundary optimum, and the boundary *is* the BKT line.

- **The band edge is the BKT line** — for the effective coupling $\beta=K/D$, the legality band's hot
  edge $R_0(K/D)=\tau^\*$ holds iff $K/D = 2/\pi$ exactly: `band_edge_is_KBKT` (`BandEdge.lean:52`,
  **PROVEN-KERNEL**, via $R_0$ injectivity), with the corollary $D_{\mathrm{high}}=\pi K/2$
  (`band_edge_D_high`). No free parameter is left in the edge noise. *Honest:* $2/\pi$ is IMPORTED; this
  pins *where* the edge sits given that import — a graph-local per-bond analogue of the 2D-XY BKT line.
- **The marginality kernel** — the three vortex regimes and the uniqueness of $2/\pi$ (`vortex_marginality`,
  Part 2 §2.2, **PROVEN-KERNEL**), with the coefficient decomposition $2/\pi = d_\perp/(\tfrac12\oint
  d\varphi)$ (Part 2 §2.3).
- **The composed Edge Law (statics)** — a KKT point of the objective on $\{g\le 0\}$ with *nonvanishing*
  objective gradient is **boundary-pinned** with strictly positive multiplier: $g(K^\*)=0$ and
  $\exists\mu>0,\ f'(K^\*)+\mu g'(K^\*)=0$. `edge_law_pinned` (`VortexMarginality.lean:146`,
  **PROVEN-KERNEL**). The interior branch (which would force $f'=0$) is logically excluded; the
  nonvanishing-gradient hypothesis is discharged by the repel cert ($V'(K_{\mathrm{BKT}})=-0.1192\,\eta\ne0$).

*Licenses:* the operating point is a **boundary optimum** with $\mu = +0.1192\,\eta > 0$ — constrained
ascent pressing a wall, not attraction to a fixed point. This explains why interior self-tuning is false
(§3.C), why the homeostat is bang-bang, and why α is read *at* the edge (the system mechanically lives
there — DERIVED conditional statics; the dynamics half is L2, §3.I). The role audit locates
`paper.tex:763` as the same pinning the α paper derived informally months earlier (DERIVED, role audit).

---

## 3.H Rung 0 — the reduced $L_2$ (constrained ascent presses the wall) and SCHA uniqueness

The dynamics that lands on the Edge-Law boundary, in its provable reduced form:

- **Saturated ascent converges to the wall** — a projected/saturated ascent $K(t)$ (monotone, bounded by
  the wall $w$, following the drive $\dot K = v(K)$ below the wall) with an **interior-fixed-point-free**
  drive ($v>0$ on $[K_0,w)$, the repel-cert regime) converges to the wall, $K(t)\to w$:
  `saturated_ascent_tendsto_wall` (`ProjectedAscent.lean:106`, **PROVEN-KERNEL**, extreme-value theorem +
  Lagrange MVT + monotone convergence). Companion: strictly increasing below the wall
  (`drive_ascent_strictMonoOn`). *Licenses:* the ascent *presses* the wall — no plateau stops it short.
- **The seamless composition** — converges to the wall AND is pinned there with $\mu = v(w) = -f'(w) > 0$:
  `reduced_l2_converges_and_pinned` (`ProjectedAscent.lean:423`, **PROVEN-KERNEL**), tying the dynamics
  (`saturated_ascent`) to the statics (`edge_law_pinned`) in one statement — the static multiplier equals
  the dynamical drive at the wall.
- **The SCHA/CLR self-consistent fixed point** — for $c=(r/2)\cos\Delta\varphi>2$ there is a positive
  self-consistent coupling $K^\* = c\,R_0(K^\*)$: `scha_fixed_point_exists` (`ProjectedAscent.lean:252`,
  **PROVEN-KERNEL**). Because $R_0=\langle\cos\rangle_{\mathrm{vM}}$ is a *thermal average*, the drive
  writes the fluctuation-averaged alignment back into the coupling — a self-consistent (SCHA-like)
  stiffness equation. Uniqueness ($R_0(K)/K$ strictly antitone) follows from **[SCHA-SHARP]**
  (§3.A / Turán), so `scha_fixed_point_existsUnique` is now **unconditional** for $c>2$
  (`scha_fixed_point_existsUnique_uncond`, `BesselTuran.lean:349`, **PROVEN-KERNEL**).

*Licenses:* the dressed CLR coupling is a **single-valued function** of the gain $c$, and constrained
ascent provably rides to the $2/\pi$ wall in the reduced (1-D collective) case. *Honest scope:* this is
the reduced/decoupled case (the multi-dim *product* case is done, `product_saturated_ascent_tendsto_wall`;
the coupled N-body T-PD flow is §3.I). The identification $[H\text{-}STIFF]$ and the $c\le2$ nonexistence
stay CARRIED FRONTIER.

---

## 3.I Rung 0 — T-PD (the homeostat's almost-sure limit)

The full living loop is three timescales: fast Langevin $\theta$ at fixed $(K,D)$; slow per-bond CLR
$\dot K = \eta[R_0(K)c - 2K/r]$ on the EP/Hellmann–Feynman-estimated gradient; slowest projected legality
ceiling $g = K_{\mathrm{eff}} - 2/\pi \le 0$. The Network T-PD theorem asks: does this loop converge to
the KKT boundary of the constrained-ascent program?

**Status: PROVEN-PAPER (reduced-collective form), conditional on a named ledger H1–H10; network N-body
form FRONTIER** (`TPD_THEOREM_2026-07-05.md`). The reduced-collective statement — started cold and below
the ceiling, the loop's effective coupling is pinned at the wall, $[EFF\text{-}K_{\mathrm{eff}}]\to 2/\pi$,
the constraint is active, and the multiplier is strictly positive, $\mu = v(2/\pi) = +0.1192\,\eta$
(SCHA-dressed $+0.1131\,\eta$ at the measured $c=0.980$) — is carried by three composed steps, each
riding a PROVEN-KERNEL or PROVEN-PAPER result:

1. fast-settle to the basin Gibbs law (`kuramoto_converges_to_PLMs` §3.F + the E1 grounded-Laplacian PD
   Hessian §3.E + a local-basin LSI);
2. slow descent of the $\theta$-averaged objective (the adiabatic two-timescale descent + the certified
   stochastic-estimator error budget, `STOCHASTIC_ESTIMATOR_CERT`, `certs/langevin_estimator` 9/9);
3. projected ascent onto the wall (`saturated_ascent_tendsto_wall` + `edge_law_pinned`, §3.G/§3.H).

*Licenses:* the homeostat's **almost-sure limit** — the living loop rests on the KKT boundary coupling
$[EFF\text{-}K_{\mathrm{eff}}]=2/\pi$ with $\mu>0$. *Standing guard enforced at the conclusion:* the loop
lands on the constraint-boundary coupling, **not** on the renormalized stiffness $[RENORM\text{-}\Upsilon]$
— that identification is L1/$[H\text{-}STIFF]$, measured VIOLATED-as-frozen. The three FRONTIER remainders
(the coupled N-body form; the network T-PD convergence; L1) are named with exact statements, not smuggled.
The EP-vehicle verdict adds the honest empirical counterweight: on a *recurrent* vehicle EP
**underperforms** (held-out $0.637 <$ BPTT-oracle $0.720$, pre-registered NEGATIVE, `EP_VEHICLE_VERDICT`),
with the deficit carry-localized to backprop-through-time — the equilibrium gradient itself is exact
($\cos(\hat g_{\mathrm{EP}},\text{implicit})=1.0$).

---

## 3.J Rung 1 — the one import ($K_{\mathrm{BKT}}=2/\pi$)

$K_{\mathrm{BKT}} = 2/\pi$ is the single **IMPORTED** node — Lean kind `assumed`
(`Critical.lean:31`, `node_K_BKT_imported`), the Nelson–Kosterlitz vortex-marginality value of the 2D-XY
universality class, taken from established statistical mechanics. The only *proven* Rung-1 node is the
marginality arithmetic $\pi\cdot K_{\mathrm{BKT}} = 2$ (`pi_mul_K_BKT`, **PROVEN-KERNEL** — but trivial;
the *content* is the physics import, recorded by the `assumed` node, not by the arithmetic). The α
derivation imports exactly this one critical value. It is the honesty anchor of the whole program: "137
from one imported critical value plus the selected z=4 skeleton," never "zero free parameters."

---

## 3.K Rung 2 — matter (the z=4 skeleton and the Dirac sector)

The structural facts of Part 2 §2.4, all **PROVEN-KERNEL** at Rung 2:

- **the Bravais rank floor** $z \ge d+1$ (`bravais_rank_bound`, `BravaisBound.lean:32`), its $d=3$
  instance $z\ge 4$ (`diamond_z_ge_four`), tightness (`bravais_bound_tight`), and the diamond simplex
  saturating it (`diamond_tetrahedron_spans`) — *licenses:* the z=4 skeleton is a structural floor,
  achievable and maximally symmetric (selection of $z=$ exactly $4$ stays OPEN);
- **the codim-2 nodal ladder** — $\dim\ker(df) = d-2$ from $\mathrm{finrank}_\mathbb{R}\,\mathbb{C}=2$
  (`codim_two_kernel`), giving Dirac points ($d=2$), a persistent nodal **line** ($d=3$,
  `codim_two_nodal_line`), a nodal surface ($d=4$) — *licenses:* persistent matter (a line defect cannot
  annihilate pointwise) and the codim-2 reading of the entropy coefficient (Part 2 §2.3);
- **simplex equiangularity** — $s + d\cdot c = 0$ for the equiangular zero-sum bond set
  (`equiangular_zero_sum_inner`, `Simplex.lean:28`), the diamond's $\delta_i\cdot\delta_j=-1$
  (`diamond_equiangular`);
- **the Dirac sector** — chiral grading $\{\Gamma,H\}=0$ for the bipartite Bloch Hamiltonian
  (`chiral_anticomm`, `Dirac.lean:30`, LT-89, particle-hole symmetry) and the Clifford anticommutator
  $\{\sigma_x,\sigma_y\}=0$ with $\sigma_x^2=I$ (`pauli_anticomm_xy`, `pauli_sq_x`, LT-80, the tree-level
  $g=2$ root) — *licenses:* the algebraic core of the matter sector (electron-as-vortex-line, $\pm E$
  pairing). *Honest scope:* the algebraic core only; the α *value* and the full $g=2$ magnetic-moment
  computation are separate numeric chains.

The global manifold statements (that $f^{-1}(0)$ is a smooth $(d-2)$-manifold; that the z=4 minimum is
*selected*) are **FRONTIER/mathlib-gap**, documented in the node headers, not claimed.

---

## 3.L The stack at a glance

| Cluster | Headline node | Tier | Licenses |
|---|---|---|---|
| §3.A Dressing tree | `hasDerivAt_log_I0`, `R0_strictMonoOn`, `turan` | PROVEN-KERNEL | invertible order-parameter dial; SCHA uniqueness |
| §3.B Capital | `capital_both_required` | PROVEN-KERNEL | the objective $\hat C$ |
| §3.C Learning rule | `clrDrift_eq_neg_grad_vonMisesPotential` | PROVEN-KERNEL | CLR is a Lyapunov gradient flow |
| §3.D EP | `finiteTempEP` | PROVEN-KERNEL | two-phase learning = exact gradient, no backprop |
| §3.D KKT / capacity | `gibbs_kkt_stationarity`, `channelCapacity_hasDerivAt` | PROVEN-KERNEL | legality multiplier; refutes LT-78 |
| §3.E Coherence gate | `kuramoto_coherent_critical_strict` | PROVEN-KERNEL | the $O(E)$ runtime E1 gate |
| §3.F Ascent law | `kuramoto_converges_to_PLMs` | PROVEN-KERNEL | unconditional convergence to PLMs |
| §3.G Edge | `band_edge_is_KBKT`, `edge_law_pinned` | PROVEN-KERNEL | operating point = boundary optimum, $\mu>0$ |
| §3.H Reduced $L_2$ | `saturated_ascent_tendsto_wall`, `scha_fixed_point_existsUnique` | PROVEN-KERNEL | ascent presses the wall; single-valued dressing |
| §3.I T-PD | (reduced) T-PD theorem | PROVEN-PAPER / FRONTIER | homeostat a.s.-limit at $2/\pi$, $\mu>0$ |
| §3.J Import | `K_BKT` | IMPORTED (`assumed`) | the one critical value |
| §3.K Matter | `bravais_rank_bound`, `codim_two_kernel`, `chiral_anticomm` | PROVEN-KERNEL | z=4 floor; persistent matter; Dirac/$g=2$ |

---

## 3.M The anti-drift machine — the trust infrastructure

A theorem stack for a project edited by thousands of agents over months is worthless if its dependency
structure can silently rot. The Foundation's core design decision is that **the ordering structure lives
in an artifact that fails loudly when it drifts**: a Lean build compiles or it does not. *The compiler is
the anti-drift mechanism* — that, not the prestige of formal proof, is why the flow is Lean-style
(`ARCHITECTURE.md §1`).

**Unforgeable dependency edges.** Each node is an ordinary `def _ : NodeMeta` whose `decl` field is a
**name literal** (`` ``theoremName ``). Name literals resolve at elaboration time, so a node referencing a
renamed or deleted theorem *fails to compile*. A dependency is not a string in a YAML file an agent can
break; it is a typed reference the kernel checks on every build (`Meta.lean`). The "X references Y but Y
was never established" error class becomes a compile error, not something a human must notice.

**`gen_views` — the axiom gate.** `Tools/GenViews.lean` scans the compiled environment, runs
`Lean.collectAxioms` on every node, and emits `generated/registry.yaml` — a *report*, never hand-edited.
It gates every `proven` node three ways: no `sorry` (`sorryAx` absent), axiom basis $\subseteq$
`AXIOM_ALLOWLIST.txt`, and rung-monotonicity (no node transitively depends on a higher-rung node — the
cleanness invariant that makes "EM is genuinely Rung-1 2D" a *checked* property). Both violations have
proven negative tests: `ci/negative_test.sh` (a `sorry`'d `proven` node turns the gate red) and
`ci/rung_negative_test.sh` (a cross-rung upward reference turns it red).

**The blessed three.** The allowlist's mathematical core is exactly the standard classical foundation —
`propext`, `Classical.choice`, `Quot.sound`. Every `proven` node in the registry carries precisely this
basis (`axiom_basis: [propext, Classical.choice, Quot.sound]`, `sorry: false`) — machine-verified, not
asserted. Spine axioms (the honest modeling assumptions $A_H$, $A_\varphi$, $A_a$, $A_K$, $A_{\mathrm{bound}}$,
$G$) are added to the allowlist only as a *reviewed event* (CODEOWNERS-protected); today the registry
carries exactly one non-`proven` node, the IMPORTED $K_{\mathrm{BKT}}$ (`assumed`).

**The cert battery (Gate 4).** Numeric and empirical facts run *outside* Lean as standalone
numpy/scipy scripts with no engine dependency, so the repository is verifiable by a stranger with only
the repo and a toolchain. `ci/check.sh` re-runs the full battery — **nine certs**: `R0_value` (the
$R_0(2/\pi)=0.30320246$ value that catches the $0.2975$ erratum), `clr_repulsion` (the repel drift
$+0.1192$ that discharges the Edge-Law nonvanishing-gradient hypothesis), `alpha_readout`
($1/\alpha_{\mathrm{BKT}}=137.032$, honest: imported $2/\pi$ + selected $z=4$), `noise_band` (LT-03, with
the "no free parameters" claim refuted to 5 calibrated labels), `bessel_ratios` (Turán/LT-61 point 7),
`lt03_decalibration`, `annealed_extinction`, `edge_memory_instrument` (the frozen bidirectional
calibration battery), and `edge_verdicts` (the frozen edge-memory verdict records). Each is re-run, not
trusted.

**The full gate sequence.** `ci/check.sh` runs: Gate 0 `lake build` (the compiler is the source of
truth); Gates 1/2/3 the `gen_views` axiom/`sorry`/rung gate; Gate 7 `generated/registry.yaml` purity
(a stale registry is a red diff — the report cannot diverge from the build); Gate 4 the nine certs; and
the two negative tests. A green CI is a machine proof of the entire ledger's honesty state — proven /
assumed / empirical / numeric / open — and no agent can quietly turn an open problem into a fake theorem.

**Why this is the credibility.** The tier tags in this document are not editorial courtesies; they are
enforced. A claim tagged PROVEN-KERNEL that lost its proof would fail Gate 0 or Gate 1–3; a value tagged
by cert that drifted would fail Gate 4; a hand-edited registry would fail Gate 7. The negatives of Part 2
(capital-max REFUTED, ROUTING-FAILS, SUBSTRATE-NOT-READOUT, holonomy = backprop, harmonic chaos,
basin-credit null) are frozen tokens gated the same way. The durability guarantee, in one line:

> **If it drifts, it doesn't compile.**

---

*Provenance. Lean nodes: `foundation/Foundation/Rung*/`; the live registry
`foundation/generated/registry.yaml` (95 nodes, source-of-truth). Certs: `foundation/certs/`, re-run by
`ci/check.sh`. The one IMPORTED constant: $K_{\mathrm{BKT}}=2/\pi$ (`Critical.lean`, `assumed`). Full
tiered ledger: `docs/CANON_LOCK_2026-07-05.md`; the T-PD assembly `docs/TPD_THEOREM_2026-07-05.md`; live
tracker `STATE.md`. Tiers never rounded up. The standing failure mode — "same value, wrong object" (four
caught instances) — is enforced throughout: before importing any number or word, ask which object it is.*
