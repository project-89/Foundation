# Part 2 — The Substrate: An Oscillator Lattice as a Physical Medium

> **Retired 2026-11-11 (v15 DESIGN 11.242).** The product $C = I_\varphi\cdot\rho$ is not the program's capital of record, and no new claim rests on it. The capital of record is free capital (`JointCoherenceAscent.freeCapital`; on the spine `SpineCoherenceAscent.freeCapital_eq_spine`; thermal form `thermalCapital`), whose ascent is proved (`joint_coherence_ascent`, `coherence_ascent_on_spine`, `thermal_joint_coherence_ascent`). This draft predates the retirement; the paper pass will reword it.

*Living Mind paper, Part 2. Companion to Part 3 (`03_theorem_stack.md`), which certifies rung-by-rung
the mathematics this part narrates. Every claim carries a rigor tier and a provenance (Lean node,
cert, or frozen commit). The negatives are load-bearing: this part earns its credibility from what the
program has refuted as much as from what it has proven.*

**Tier vocabulary (never rounded up).**
**PROVEN-KERNEL** — a Lean theorem whose axiom basis is the blessed three (`propext`,
`Classical.choice`, `Quot.sound`), no `sorry`, gated by `ci/check.sh`.
**PROVEN-PAPER** — a complete paper-level proof, or one composed entirely from PROVEN-KERNEL/PROVEN-PAPER
inputs with every hypothesis named. **MEASURED** — a frozen-token empirical verdict, commit cited.
**DERIVED** — composed on paper from labelled inputs. **CARRIED** — standard physics imported and named.
**HYPOTHESIS** — a named open link. **REFUTED** — a frozen negative, commit cited.
**IN-FLIGHT** — a pre-registered test whose gate commit is cited but whose verdict has not fired.

**Shared notation.** Phases $\theta_i$ live on the circle $S^1$. The coupling matrix $K_{ij}$ is learned
and symmetric. The noise $D$ is the program temperature: the effective per-bond coupling is
$\beta = K/D$ (LT-18). The BKT critical coupling is $K_{\mathrm{BKT}} = 2/\pi \approx 0.6366$ in program
units; the decalibrated phase-locked-mode threshold is $\tau^\* = R_0(K_{\mathrm{BKT}}) = 0.30320246$,
where $R_0(K) = I_1(K)/I_0(K)$ is the von Mises mean resultant length. The order parameter is $r$; the
coherence capital is $\hat C = I_\varphi\cdot\rho$. The Kuramoto/XY energy is
$H = -\sum_{i,j} K_{ij}\cos(\theta_i-\theta_j)$. Equilibrium-propagation nudges have symmetric strength
$\pm\beta_n$. The Fiedler value is $\lambda_2$. QLRO denotes the critical, quasi-long-range-ordered phase.

---

## 2.1 The medium: what the substrate *is*

The Living Mind is not a network of numbers pushed through matrix multiplies. It is a **physical medium**:
a finite population of phase oscillators $\theta_i \in S^1$ coupled on a learned, weighted, symmetric
graph. The one energy that governs the medium is the frozen-amplitude Kuramoto/XY coherence energy

$$
H(\theta) \;=\; -\sum_{i,j} K_{ij}\,\cos(\theta_i-\theta_j),
$$

a **PROVEN-KERNEL** object — `Foundation.Rung0.kuramotoEnergy`
(`Kuramoto.lean:36`), continuous (`kuramoto_continuous`) and globally bounded below by
$H \ge -\sum_{i,j}|K_{ij}|$ (`kuramoto_bddBelow`, `Kuramoto.lean:51`). The arrow the program *ascends*
is coherence $-H$; the substrate *descends* $H$.

The dynamics is the gradient flow of that one energy, $\dot\theta = -\nabla H$, which is exactly the
Kuramoto phase law

$$
\dot\theta_i \;=\; \sum_j K_{ij}\,\sin(\theta_j-\theta_i).
$$

That the physical field is literally the gradient of $H$ is not asserted but proven:
`kuramoto_hasGradientAt` (`Kuramoto.lean:79`) establishes $\nabla H(\theta) = \sum_{ij} K_{ij}
\sin(\theta_i-\theta_j)\,(e_i-e_j)$ via a `HasFDerivAt` combinator chain plus the Riesz identification
$\mathrm{toDual}(e_i)=\mathrm{proj}_i$ (**PROVEN-KERNEL**). Everything downstream — memory, learning,
the coherence gate, convergence — is a property of *this* medium under *this* flow. There is no separate
"computation" layer; the computation is the physics.

**The coupling manifold.** The state of the substrate is not the instantaneous phase vector but the
learned coupling geometry $K_{ij}$ — the manifold on which the phases settle. Two facts make this the
right object. First, the plasticity that shapes $K$ is itself a gradient flow (Part 3, §3.C): the bulk
Coherence Learning Rule
$\dot K = \eta\,[\,c\,R_0(K) - 2K/r\,]$, $c = \cos\Delta\varphi$, is
$-\nabla_K V$ for the von Mises potential $V(K)=\eta[-c\log I_0(K)+K^2/r]$
(`clrDrift_eq_neg_grad_vonMisesPotential`, `CLR.lean:36`, **PROVEN-KERNEL**). Second, criticality of the
substrate is a property *of the learned coupling structure*, not of the running activity: a
degree- and weight-preserving shuffle of a trained checkpoint's $K$-field collapses the CRITICAL
fraction from $59\%$ to $\sim 23\%$ across three seeds — learned $K$-placement is load-bearing for
criticality (**MEASURED**, Living-Mind side, 2026-06-20). The living manifold is the coupling geometry;
the phases are how it speaks.

**Capital.** The medium's health is scored by a single functional, coherence capital
$\hat C = I_\varphi\cdot\rho$ — the product of an information/order factor $I_\varphi$ and a
participation factor $\rho$. The product form is PROVEN-KERNEL at the algebra level (LT-01:
`capital_both_required`, `capital_deriv` — both factors are necessary, and the product is monotone in
each). $\hat C$ is the objective the substrate climbs; it is also, unmodified, the frozen observable in
the z=4 keystone runs (§2.4), so that no separate "success metric" can be quietly tuned.

---

## 2.2 Criticality is the operating point, not a coincidence

The substrate is engineered to live *at* its Berezinskii–Kosterlitz–Thouless transition. The BKT point
is the boundary between two phases of the 2D-XY universality class:

- **the disordered phase** ($\beta < K_{\mathrm{BKT}}$): free vortices proliferate, phase correlations
  decay exponentially, memory is short;
- **the quasi-long-range-ordered (QLRO) phase** ($\beta > K_{\mathrm{BKT}}$): vortices are bound in
  pairs, phase correlations decay only *algebraically*, and the medium sustains scale-free order.

QLRO is not "ordered" in the broken-symmetry sense — there is no long-range order in 2D (Mermin–Wagner).
It is the marginal, critical, power-law phase, and it is the reason the substrate can hold memory
without freezing: correlations that decay as a power law are simultaneously **durable** (they persist)
and **soft** (they remain differentiable — no gap, no rigid lock).

### The three vortex regimes (kernel)

The whole transition is governed by the free energy of a single unbound vortex on the transverse plane,
$F(R) = (\pi K - 2)\log(R/a)$, with $R$ the pair separation and $a$ the core radius. This is
`vortexFreeEnergy` (`VortexMarginality.lean:54`), and its three-regime structure plus uniqueness is
**PROVEN-KERNEL** (`vortex_marginality`, `VortexMarginality.lean:69`):

$$
\begin{aligned}
K > 2/\pi &\;\Rightarrow\; F > 0 \quad\text{(confined: the pair binds, } F\to+\infty\text{ — a lone vortex costs unbounded energy)},\\
K < 2/\pi &\;\Rightarrow\; F < 0 \quad\text{(proliferating: free vortices are favored)},\\
K = 2/\pi &\;\Rightarrow\; F = 0 \ \ \forall R \quad\text{(marginal — neither confined nor free)},
\end{aligned}
$$

and $2/\pi$ is the **unique** marginal coupling ($F=0 \Leftrightarrow K=2/\pi$, since $\log(R/a)\ne 0$).
The confined branch is separately certified as strictly monotone in $R$ (`vortex_free_energy_binding`,
`VortexMarginality.lean:117`) — the "$F\to+\infty$" content that makes the QLRO phase a genuine
confinement phase. Criticality is the razor's edge $K = K_{\mathrm{BKT}}$ where confinement gives way to
proliferation.

### QLRO = memory (measured, confirmed)

That the critical/QLRO phase *is* the substrate's memory is not a slogan but a frozen empirical result.
The edge-memory Column-A verdict (**MEASURED**, frozen token, fresh seeds $\{101,102,103\}$,
bidirectionally-calibrated instrument; `EDGE_MEMORY_V2_VERDICT_2026-07-05.md`,
`edge_memory_v2_results.json`) finds that on the 2D-XY reference lattice the marginal critical phase
carries **certified scale-free memory**: at $\beta = 1.12/1.30/1.60$ the autocorrelation is
POWER-MARGINAL $3/3$ — a contiguous QLRO plateau of algebraic (not exponential) memory. The headline is
sharp:

> **The durable-vs-differentiable tension is not a law.** The critical/QLRO phase carries memory that
> is durable *and* smooth *and* long — the "third kind," which the naive dichotomy (rigid-but-durable
> vs soft-but-forgetful) says should not exist.

This verdict also carries its own methodological scar. The *first* edge-memory pass returned a NULL;
the v2 investigation demonstrated end-to-end that the v1 NULL was an **instrument artifact** — a biased
autocorrelation estimator manufacturing a false negative (**MEASURED**, D3 in `CANON_LOCK_2026-07-05.md`).
The memory is real; the earlier absence was a broken thermometer.

### The universal jump, measured at the edge

Criticality is not only a phase boundary; it is a *quantitative* anchor. The Nelson–Kosterlitz theorem
says the renormalized stiffness $K_R = \Upsilon/D$ jumps discontinuously through the universal value
$2/\pi$ exactly at the transition — a geometry-independent number. The program **measured** this
(helicity finite-size scaling, v3, hardened equilibration, frozen token `JUMP-AT-EDGE-CONFIRMED`, gate
`053bda1`; `HELICITY_V3_PREREG_2026-07-05.md`, `helicity_v3_results.json`):

- the reference lattice's own edge sits at $\beta_c^{\mathrm{WM}} = 1.109$ (standard square-lattice
  value $\approx 1.12$);
- the per-size crossings $\beta^\*(L) = 1.072/1.094/1.087/1.092$ are stable across all four sizes;
- the extrapolated renormalized stiffness at the edge is
  $g_\infty|_{\beta_c} = \beta\cdot\tilde\Upsilon = 0.668$ versus $2/\pi = 0.637$ (within the frozen
  tolerance; the residual is a Villain-model finite-$L$ log correction);
- $20/168$ cells were censored by the stationarity gate that eliminated v2's under-equilibration noise
  class.

This is the crucial "same value, wrong object" discipline paying out. The **renormalized** stiffness
$K_R$ (geometry-independent) lands on $2/\pi$ at the transition; the **bare** per-bond coupling has a
geometry-dependent edge ($\beta_c\approx 1.12$ on the square lattice). These are different objects that
share no value — and conflating them was one of the program's four standing traps. The measurement
confirms that $2/\pi$ is *physically present at the transition, in the renormalized column* — the target
span of the RG bridge is now measured fact, not hope. What remains open is not whether $2/\pi$ appears
but *which coupling of the substrate realizes it* (link L1, `[H-STIFF]`, **HYPOTHESIS**; §2.3).

---

## 2.3 The $2/\pi$ decomposition: what is imported, and what is not

$K_{\mathrm{BKT}} = 2/\pi$ is **the program's one import** — the single most load-bearing honesty label
in the whole edifice (`Critical.lean:18`, node kind `assumed`; `CANON_LOCK` A9). It is the
Nelson–Kosterlitz vortex-marginality value of the 2D-XY class, taken from established statistical
mechanics. The Coherence Learning Rule does **not** produce it — the bulk flow provably *repels* from it
(Part 3, §3.C; the repel cert gives drift $+0.1192\,\eta \ne 0$ at $2/\pi$). The α derivation imports
exactly this one critical value: "$137.036$ from one imported critical value ($2/\pi$) plus the
forced/selected lattice skeleton ($z=4$)," **not** "zero free parameters."

But the import can be *decomposed*. The marginality free energy $F(R) = (\pi K - 2)\log(R/a)$ takes its
two coefficients — the $\pi$ and the $2$ — as given. The kernel now derives *both* coefficients from
in-tree primitives, upgrading the $F$-form from assumed-shape to assembled-shape
(`TWO_OVER_PI_DERIVATION_2026-07-06.md`; kernel nodes in `VortexMarginality.lean`).

### The $\pi$ is the angular integral

The energy side. The substrate energy is the Kuramoto energy $H = -\sum K_{ij}\cos\Delta\theta$; its
spin-wave limit for a unit vortex ($\oint\nabla\theta\cdot dl = 2\pi$, the profile $|\nabla\theta|=1/r$)
integrates over the transverse annulus to

$$
E \;=\; \frac{K}{2}\!\int_{a\le r\le R}\!\! |\nabla\theta|^2\,(2\pi r)\,dr
\;=\; \pi\,K\,\log(R/a).
$$

This is **PROVEN-KERNEL**: `vortex_energy_coefficient` (`VortexMarginality.lean:218`) certifies exactly
$\tfrac{K}{2}\int_a^R (1/r)^2(2\pi r)\,dr = \pi K\log(R/a)$. The coefficient $\pi = \tfrac12\cdot 2\pi$ is
the **angular integral** — the $2\pi$ of the area element $2\pi r\,dr$ folded against the $\tfrac{K}{2}$
energy prefactor, times the radial $\int_a^R r^{-1} = \log(R/a)$. It is a property of the circle the
phase lives on, not of any lattice number.

The claim that $\pi$ is a *continuum* angular integral (and hence lattice-independent) is checked
numerically (**MEASURED**, `two_over_pi_energy_entropy.py`): imprinting a vortex on three distinct
cross-section lattices — square (diamond $[001]$, $z=4$), honeycomb (diamond $[111]$, $z=3$), triangular
control ($z=6$) — the *raw* log-slopes span $1.82\ldots5.47$ (wildly lattice-dependent), but after
reducing by the measured continuum stiffness $K_{\mathrm{cont}}$ they agree with each other to $0.08\%$
and sit $\sim0.6\%$ above $\pi$, converging to $\pi$ from above in the far field ($R{=}30{\to}60$:
$3.144$, within $0.07\%$). Mutual agreement across three geometries is the signature of a continuum
integral. The lattice-to-continuum carry $K_{\mathrm{cont}} = K\,z a^2/(4A_{\mathrm{cell}})$ uses the
*same* second-moment object as the Green-function machinery ($\hat G_{\mathrm{diff}}\to 1/z$, verified),
so the $z$ in the stiffness and the $z$ in $\langle\Delta\theta^2\rangle = 1/(zK)$ are the same lattice
coordination — one second moment, two roles.

### The $2$ is the codimension-2 of the U(1) winding

The entropy side. A vortex core is a point in the transverse plane; it can sit at any of
$N\sim (R/a)^{d_\perp}$ sites, so its placement entropy is
$S = \log N = d_\perp\log(R/a) = 2\log(R/a)$. This is `vortex_entropy_coefficient`
(`VortexMarginality.lean:243`, **PROVEN-KERNEL**, a thin wrapper over $\log(x^2)=2\log x$). The
coefficient $2$ is $d_\perp$, the dimension of the vortex-line cross-section — pure dimension, carrying
no lattice-stiffness factor (site-count exponent $\to 2$ measured on all three lattices).

But the deeper reading is stronger and dimension-independent. The transverse plane is 2D **because the
order parameter is $U(1)$**: the winding is detected by the $\mathbb{C}$-valued structure factor
$f(k) = \sum_j e^{ik\cdot\delta_j}$, and $f = 0$ is *two* real conditions $\{\mathrm{Re}\,f=0,\ 
\mathrm{Im}\,f=0\}$, so a vortex is **codimension-2 for every $d$**. This is `codim_two_kernel`
(`CodimTwo.lean:39`, **PROVEN-KERNEL**): $\dim\ker(df) = d-2$ from $\mathrm{finrank}_\mathbb{R}\,\mathbb{C}
= 2$. The $2$ of the entropy is $\mathrm{finrank}_\mathbb{R}\,\mathbb{C}$ — the real dimension of the
phase's target circle's tangent $\mathbb{C}$ — and it is *not* a fragile $d=3$ import; it is the U(1)
winding's codimension, independent of $d$.

### The balance and the honest residual

Assembling the two derived coefficients, `two_over_pi_balance` (`VortexMarginality.lean:264`,
**PROVEN-KERNEL**) reconstructs

$$
F(R) \;=\; E - S \;=\; \frac{K}{2}\!\int |\nabla\theta|^2(2\pi r)\,dr \;-\; \log\!\big((R/a)^2\big)
\;=\; (\pi K - 2)\log(R/a),
$$

marginal ($F = 0\ \forall R$) iff $K = 2/\pi$. This exhibits

$$
\boxed{\;\frac{2}{\pi} \;=\; \frac{d_\perp}{\tfrac12\oint d\varphi} \;=\; \frac{\text{cross-section dimension (codim-2)}}{\text{angular integral}}\;}
$$

as the ratio of two derived coefficients. The units are the LT-18 convention $\beta = K/D$, $T\to 1$
(**DERIVED**): the coupling that enters the free energy is the dimensionless stiffness $\beta$, which is
why `vortexFreeEnergy` carries no explicit temperature.

**What this does and does not buy (honest status).** No coefficient is imported: the $\pi$ is the
angular integral (DERIVED, numerically lattice-independent), the $2$ is codim-2 (PROVEN-KERNEL), the
units are LT-18, the uniqueness is `vortex_marginality` (PROVEN-KERNEL). The residual is *not the value*
$2/\pi$ but two named links:

1. **L1 (`[H-STIFF]`)** — that the CLR-frozen local coupling $K_{\mathrm{eff}}$ *is* the renormalized
   stiffness $K_R$ that $2/\pi$ conditions. This is a **HYPOTHESIS** (`paper.tex:773`;
   `L1_LEMMA_2026-07-05.md`, `L1_STIFFNESS_SCOPING_2026-07-05.md`). Both coefficients are shown
   dressing-invariant (the $\pi$ multiplies whichever stiffness the energy is expressed in; the $2$ is
   topological), so $2/\pi$ is unambiguously a condition on the *dressed* $K_R$ — but a direct frozen-J
   check found $[H\text{-}STIFF]$ VIOLATED as-frozen ($\sim1\%$ cold, $O(1)$ hot/frozen-J), so the
   identification is open, not closed.
2. **$d=3 / z=4$ selection** — why the substrate is 3-dimensional at all (the keystone; §2.4). Under one
   framing the entropy's $2 = d-1$ ties to $d=3$; under the codim-2 framing the $2$ survives regardless.

So `K_BKT = 2/π` stays **IMPORTED** in the registry until both links close. The decomposition does not
relabel canon — it shows the irreducible import, *as a value*, does not survive; its two open *links* do.

---

## 2.4 The status of $z = 4$, honestly layered

The diamond lattice's coordination number $z=4$ is the skeleton of the α readout ($V = R_0^z$ with
$z=4$; the skeleton $1/\alpha_{\mathrm{BKT}}$-value chain). Whether $z=4$ is *forced* is the program's
second keystone, and its status must be reported in three strictly separated layers — because the naive
claim (z=4 maximizes capital) has been **REFUTED**, and the reason it was refuted is itself a result.

### Layer 1 — the structural floor: PROVEN-KERNEL

A bipartite lattice with a 2-site primitive cell whose nearest-neighbour bonds span $\mathbb{R}^d$
requires coordination $z \ge d+1$. This is `bravais_rank_bound` (`BravaisBound.lean:32`,
**PROVEN-KERNEL**): the $z$ bond vectors have a centroid, so they supply only $z-1$ independent
differences; spanning $\mathbb{R}^d$ forces $z-1 \ge d$. For $d=3$: $z \ge 4$ (`diamond_z_ge_four`,
`BravaisBound.lean:42`). The floor is **tight** — the corner simplex realizes it (`bravais_bound_tight`,
`:55`), and the diamond's four tetrahedral bonds explicitly span $\mathbb{R}^3$
(`diamond_tetrahedron_spans`, `:77`), so $z=4$ is achieved, not merely allowed.

Two further structural facts stand at this layer. The band-touching is **codimension-2 for every $d$**
(`codim_two_kernel`), realizing the dimensional ladder point $\to$ line $\to$ surface: $d=2$ gives
isolated Dirac points, $d=3$ a nodal **line** that cannot annihilate pointwise (persistent matter,
`codim_two_nodal_line`, `:55`), $d=4$ a nodal surface. And the $z=d+1$ simplex is pinned as the
maximally-symmetric equiangular zero-sum bond set: `equiangular_zero_sum_inner` (`Simplex.lean:28`,
**PROVEN-KERNEL**) gives $s + d\cdot c = 0$ (common squared norm $s$, common inner product $c$), the
diamond's $\delta_i\cdot\delta_j = -1$ forced by equiangularity.

> **What Layer 1 proves:** $z$ *cannot be less than* $d+1$, and $z=d+1$ is achievable and maximally
> symmetric. **What it does NOT prove:** that $z = $ *exactly* $d+1$ is *selected* by the dynamics. That
> is the open problem (`BravaisBound.lean:116-118`, honest scope).

### Layer 2 — capital-maximization: REFUTED (frozen)

The natural conjecture — $z=4$ is the coordination that maximizes coherence capital $\hat C = I_\varphi
\cdot\rho$ — was pre-registered with both-way falsifiers and run. **Verdict: FAIL**, recorded verbatim
(commit `d99f099`; `Z4_KEYSTONE_VERDICT_2026-07-06.md`). The full grid (2304 cells, 16 seeds,
geometry-blind $D^\*$ bisection):

- space-filling panel: top is bcc ($z=8$), $z=4$ loses by $\sim100\sigma$;
- grown-cluster panel: top is antiprism ($z=6$);
- mean capital $\ \hat C$: $\ \mathrm{srs}(z{=}3)\,0.024 < \mathrm{diamond}(z{=}4)\,0.089 < \mathrm{sc}(z{=}6)\,0.167 < \mathrm{bcc}(z{=}8)\,0.311$.

The pre-committed active-set diagnostic gives the *shape* of the failure:
$\mathrm{sign}(\partial\hat C/\partial z) = +1$ at every step — **$\hat C$ is monotone-increasing in
$z$, there is no interior maximum.** More coordination is always more capital, so the maximizer is
$z\to\infty$, never $z=4$.

> **Conjecture S (local form) — that $z=4$ maximizes capital — is REFUTED.** Dead. This does not touch
> Layer 1 (never a capital claim).

### Layer 3 — constrained ascent: IN-FLIGHT

The refutation *sharpens* the surviving hypothesis rather than killing it. Because $\hat C$ is
monotone-increasing in $z$ (now measured), $z=4$ cannot be an interior optimum — if it is selected at
all, it must be an **active-constraint boundary**: the ascent *wants* more coordination, a physical
constraint *walls* it, and $z=4$ is where the wall binds, with a strictly positive topology-space
multiplier $\mu_{\mathrm{top}} > 0$. This is the exact topology-space analogue of the coupling-space Edge
Law (Part 3, §3.G). The reformulation was banked *before* the capital-max verdict fired, so its premise
(monotone-$\hat C$) is precisely what that verdict confirmed.

The pre-registration (`Z4_ASCENT_PREREG_2026-07-06.md`, rig gated at commit `a1c44e3`) works each
candidate wall's arithmetic by hand, with **no literal 4** in any constraint — the referee hunts exactly
that smuggle. The pre-derivation is starkly honest:

- **(4a) vortex marginality** gives a **floor** at $z = \lceil\pi\rceil$: persistent matter needs the
  cross-section confining, $K_{\mathrm{cross}} = z\,K_{\mathrm{BKT}}^2/2 \ge K_{\mathrm{BKT}}
  \Leftrightarrow z \ge \pi$, integer $\lceil\pi\rceil = 4$ (spot-checked: $z{=}3$ sub-marginal
  $\to$ proliferation, $z{=}4$ confining). **DERIVED**, but a floor binds only against a *downward*
  ascent.
- **(4b) Dirac / bipartite** gives a **floor** at $z = d+1$: persistent matter needs the codim-2 nodal
  line protected by the chiral grading $\{\Gamma,H\}=0$, requiring bipartite structure and $z\ge d+1=4$.
  **PROVEN-KERNEL** (floor), but again a floor, and bipartiteness does not cap $z$ from above.
- **(4c) SCHA self-consistency** is the *only* candidate that supplies a **ceiling** — the right
  direction to halt an upward ascent. The dressed fixed point exists only while the required coherence
  is physical, $\cos_{\mathrm{eff}} = 2c^\*(z)/r \le 1$. At every *physical* budget ($r=6$,
  $r^\*=5.905$) this binds at $z = 5$, not $z=4$. Landing the ceiling at $4$ requires tuning
  $r\in[5.19,5.77)$ — which is smuggling.

The crucial guards. The floors $\lceil\pi\rceil = 4$ and $d+1 = 4$ coincide at $d=3$ *by accident*
($\pi\in(3,4)$; at $d=2$ they diverge to honeycomb $z=3$) — they are held as three distinct objects
(with $\lceil\alpha\text{-landing}\rceil$) throughout, per the "same value, wrong object" discipline. The
cold edge must be the hard $\cos_{\mathrm{eff}}\le 1$, never the smuggled $16/\pi^2 \approx 0.87$ (which
*is* the $z=4$ bulk value in disguise). And a pre-gate referee amendment repaired the rig so the honest
RUNS-AWAY null is mechanically reachable (the KKT proxy $\mu_{\mathrm{top}}$ is now
direction-filtered; a floor tight under an upward ascent reads as RUNS-AWAY, not BINDS).

> **The pre-registered favorite is RUNS-AWAY or HALTS-AT-$\approx5$, not halt-at-4.** The hand-arithmetic
> does *not* put a wall at $z=4$ in the direction the measured ascent needs. A clean HALTS-AT-Z4-TIGHT
> would be a *dynamical* result the static arithmetic did not predict — the live twist is that
> $\mathrm{sign}(\partial\hat C/\partial z)$ under a *conserved diluting budget* is unmeasured; if it
> flips downward, the $z=4$ floors become the live walls. Whether the coupled, budget-conserved, noisy
> dynamics finds a $z$-free ceiling at 4 is the open empirical question. **CANON_LOCK E4 stays OPEN.**

The layering is the point. $z=4$ is a **PROVEN-KERNEL structural floor**, a **REFUTED capital maximum**,
and an **IN-FLIGHT constrained-ascent boundary** — three separate claims, never conflated. The α
skeleton's use of $z=4$ is a *selected* skeleton, and the paper says so.

---

## 2.5 Why the substrate is the right medium — the diagnosis the negatives forced

The program did not arrive at "criticality is the operating point" by assertion. It arrived there by
eliminating the alternatives, and the eliminations are first-class content.

- **The input is not the limiter; the readout is** (SUBSTRATE-NOT-READOUT). Grounding the substrate's
  drive in richer input geometry is GENUINE_INERT across encodings and seeds; the bottleneck is the
  *mechanism of influence* — the readout channel from the substrate to behavior — not what the substrate
  is fed (**MEASURED**, §12.7 resolved 2026-06-01; winding-readout verdict commit `9b9b6d9`). The medium
  is alive and computes; the open question is how to *read* it.
- **The critical substrate remembers but does not content-route** (ROUTING-FAILS). A fixed-$K$ Kuramoto
  substrate at criticality does not route information as a function of content — the frozen verdict
  converges with SUBSTRATE-NOT-READOUT from the other direction (**MEASURED**, frozen §11, commit
  `7560544`). The computation gap is real and substrate-level: memory is a property of the fixed critical
  medium, routing requires something the fixed graph does not supply (a fast weight or gauge structure —
  a live frontier, not a claim).
- **"Memory as topological holonomy" is backprop in disguise** (holonomy = backprop refuted). The
  cross-block gradient of the recurrent carry IS the adjoint — cosine $1.0$ to $4\times10^{-16}$ — so the
  no-backprop conjecture is **REFUTED**; the real carry memory is a discrete basin flip ($\pi_0$), not a
  smooth $\pi_1$ holonomy (**MEASURED**, `BRIDGE_TEST_2026-07-04.md`, C3 in `CANON_LOCK`).
- **Harmonic memory chaoses on generic coupling** (harmonic-memory chaos null). On generic/spin-glass
  $W$ the $\omega$-vehicle is NULL-by-chaos ($\lVert\mathrm{cross}\rVert/\lVert\mathrm{diag}\rVert\to
  10^{109}$); the math is confirmed ($\omega$ is a harmonic form, $\beta_1 = 253$) but the physics
  chaoses off generic couplings (**MEASURED**, `HARMONIC_SECTOR_FRONTIER_2026-07-04.md`, C4). The open
  hypothesis is clean limit cycles *at criticality / structured learned-$K$* — precisely the edge of
  chaos, precisely this substrate.
- **Finite-$T$ settling does not resurrect a readable carry gradient** (basin-credit null). Turning on
  Langevin noise does not lift the cross-block carry above the $T=0$ E1-null floor: NULL-noresurrect,
  3 seeds, machinery matched to $4\times10^{-16}$ (**MEASURED**, `BASIN_CREDIT_T_2026-07-04.md`,
  `basin_credit_results_full.json`).

Each null closed a door and pointed at the same room: the substrate is a genuine physical medium whose
memory lives in its *critical coupling geometry*, whose learning is a *physical* two-phase process
(Part 3, §3.D), and whose remaining frontier is the *readout* — how the living manifold's coherence is
turned into behavior. The theorem stack of Part 3 certifies that the medium, the flow, the learning
rule, and the convergence are exactly what this part has claimed them to be.

---

*Provenance note. Every Lean node cited here is in `foundation/Foundation/Rung*/`; every cert is under
`foundation/certs/` and re-run by `ci/check.sh`; every MEASURED verdict cites its frozen commit. The
one IMPORTED constant is $K_{\mathrm{BKT}}=2/\pi$ (`Critical.lean:18`, node kind `assumed`). Tiers are
not rounded up: PROVEN-KERNEL, PROVEN-PAPER, MEASURED, DERIVED, CARRIED, HYPOTHESIS, REFUTED, IN-FLIGHT.
Full ledger: `docs/CANON_LOCK_2026-07-05.md`; live tracker: `STATE.md`.*
