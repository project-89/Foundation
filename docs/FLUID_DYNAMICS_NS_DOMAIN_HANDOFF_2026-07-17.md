# Navier-Stokes domain architecture and source-audit handoff

Date: 2026-07-17

Packet: `PHY-FLUID-MIGRATION`

Actor: `codex-ns-domain`

Role: `domain_architect` (non-promoting, source-audit only)

Authorization commit: `81a41714e364b326a5c1a88829e0804f660ed758`

Parent mine commit: `b41a079ba6849da2eb0bce1cb7d9d52c0fb0ccd7`

This handoff is an audit boundary, not a regularity claim. It assigns objects,
states hypotheses, preserves negative results, and recommends the smallest true
formal rung. It does not authorize a Navier-Stokes existence claim, a CLR fluid
claim, or a promotion of either program from evidence belonging to the other.

## 1. Executive decision

The fluid corpus contains two scientifically distinct programs.

1. **Classical Navier-Stokes program.** This studies the unmodified, continuous,
   three-dimensional incompressible Navier-Stokes equations through vorticity
   amplitude/direction, topology, Beltrami residuals, Leray projection, and
   helical-shell packet diagnostics. Its strongest current result is a set of
   exact algebraic identities plus conditional regularity criteria. The
   solution-uniform absorption/depletion estimate needed for global regularity
   is not proved. The most credible current shell target is event- and
   state-conditioned; a stationary destructive-feedback law is contradicted by
   late-time Re=500 and representative Re=1000 data.

2. **CLR/coherence-lattice fluid program.** This studies a different dynamical
   system, solver, or closure based on Lohe/CLR/gauge/coherence variables. It may
   be useful as an industrial model or as a controlled regularization, but its
   boundedness cannot prove regularity of classical Navier-Stokes. Its
   hydrodynamic/continuum bridge and Reynolds-stress closure remain conditional
   or numerically adverse under corrected gates.

The programs may share definitions, diagnostics, and finite algebra. Evidence
for one must not promote the other. In particular, a bounded finite CLR lattice
does not make classical Navier-Stokes globally regular, and a classical
vorticity identity does not validate a CLR industrial closure.

## 2. Program firewall

### 2.1 Program A: classical 3D incompressible Navier-Stokes

The PDE is

```text
partial_t u + (u . grad)u = -grad p + nu Delta u,
div u = 0,
omega = curl u.
```

Admissible evidence in this lane includes classical analysis, exact algebra on
smooth solutions, finite Fourier/helical identities, and simulations of the
same PDE with explicit discretization and resolution controls.

The target claim, if eventually earned, is a theorem about the classical PDE.
No lattice correction, hyperviscosity, altered transport law, learned stress,
or finite-dimensional ultraviolet cutoff may enter the premise silently.

### 2.2 Program B: CLR/coherence-lattice fluid and closure

This lane includes mobile/gauge lattice dynamics, CLR edge evolution,
coarse-grained momentum transport, learned or coherence-derived Reynolds
stress, and industrial solver validation. Its target may be a useful, stable,
convergent model that is not identical to classical Navier-Stokes.

Admissible evidence in this lane includes its own well-posedness, conservation
or dissipation laws, convergence to a declared continuum equation, and
benchmark performance against held-out CFD data. A projection that repairs
divergence or stress after the fact must be reported separately from the raw
model output.

### 2.3 Forbidden promotion edges

- Finite ODE boundedness in Program B does not imply PDE regularity in Program A.
- A CLR-modified PDE avoiding blow-up does not show that classical NS avoids
  blow-up; it shows that the modified model differs in the tested regime.
- A forced harmonic-map term shared by both systems does not identify their
  full dynamics.
- A numerical correlation between PAS/defects and NS observables is not a
  theorem about either regularity or causation.
- A classical ABC readout passing does not show that CLR dynamics generates a
  near-Beltrami state.

## 3. Claim ledger

The categories below are disjoint. A claim appears at its strongest currently
earned tier, not at the tier used by a historical paper title or registry label.

### 3.1 Established mathematics

| ID | Statement | Exact hypotheses and boundary |
|---|---|---|
| E1 | Smooth vorticity equation and enstrophy identity: `D_t omega = S omega + nu Delta omega` and `dE/dt = S_net - nu P`, with `E=(1/2) integral |omega|^2`, `P=integral |grad omega|^2`, `S_net=integral omega.S omega`. | Smooth divergence-free solution on the interval; periodic torus or sufficient decay/no-boundary-flux assumptions. This is conditional on smooth existence. |
| E2 | On `{a>0}`, with `a=|omega|` and `n=omega/a`, `|n|=1`, `n.partial_j n=0`, and `|partial_j omega|^2=|partial_j a|^2+a^2|partial_j n|^2`. | Pointwise on the nonzero-vorticity chart. The integrated identity requires an a.e./weak or regularized treatment across `{a=0}`. |
| E3 | `G_w := integral a^2 |grad n|^2 <= P`. | Same chart and integrability assumptions as E2. It is an algebraic energy split, not a regularity theorem. |
| E4 | Forced direction equation: `D_t n=P_n(Sn)+nu[tau(n)+2 grad(log a).grad n]`, where `tau(n)=Delta n+|grad n|^2 n`. | Smooth solution on `{a>0}`. Only `nu tau(n)` is harmonic-map heat flow; advection, projected strain, and amplitude-gradient drift are forcing. |
| E5 | Periodic Biot-Savart: for mean-zero divergence-free vorticity, `u=curl(-Delta)^(-1)omega` up to the velocity mean; strain is an order-zero nonlocal singular integral of `omega`. | Torus/Fourier convention fixed. No local pointwise replacement `S(x)~omega(x)` or `grad S(x)~grad omega(x)` follows. |
| E6 | Leray projection: `P_k=I-k tensor k/|k|^2` for `k!=0`; it is an orthogonal contraction. Helical vectors may be chosen with `i k cross h_k^sigma=sigma |k| h_k^sigma`. | The `k=0` convention, normalization, basis phase, and real-field conjugacy must be specified. |
| E7 | Finite packet bilinear reconstruction: for finite `x=sum_i x_i` and a fixed bilinear form `B`, `B(x,x)=sum_ij B(x_i,x_j)`; if `B` is symmetric, packet blocks are symmetric. | `B` is frozen. For NS, `B_u(x,y)=integral x.S(u)y` freezes `u`; the full map through `u(omega)` is not bilinear. |
| E8 | Conditional absorption: if a smooth solution satisfies `S_net <= theta nu P + B E` with `theta<1`, then Gronwall gives finite-interval enstrophy control and the standard continuation argument applies. | The absorption inequality is a premise. No current source proves it solution-uniformly for all data. |
| E9 | Near-Beltrami quadratic identity: let `lambda=<omega,u>/||u||_2^2`, `w=omega-lambda u`. Then `div w=0`, `<w,u>=0`, `integral u.S(u)u=0`, `integral w.S(u)u=0`, and `S_net=integral w.S(u)w`. | Smooth periodic divergence-free `u` with `||u||_2>0`; `omega=curl u`; scalar `lambda` is spatially constant at each time. The cross-term vanishes from the special relation `w=omega-lambda u`, not generic L2 orthogonality alone. |
| E10 | Solenoidal low-output reduction: for divergence-free vector field `w`, with `L_w=(curl w) cross w`, `L_w=(w.grad)w-grad(|w|^2/2)`; hence `P L_w=P div(w tensor w)`. At fixed output `k_0`, the derivative is `|k_0|`, not internal `|p|`, giving a finite shell-1 bound `||P_1 P L_w||_2 <= C_geo ||w||_2^2`. | Fourier normalization and finite shell crown fixed. The sign follows the declared Lamb-vector convention; the norm bound is sign-insensitive. Since `w` is a vorticity residual in this program, `||w||_2^2` is an enstrophy-defect scale, not kinetic energy and not automatically decaying. |

### 3.2 Lean-proved in Foundation

There is currently **no Lean proof of a Navier-Stokes PDE theorem, continuum
limit, vorticity-gradient split, helical completeness theorem, depletion law,
or regularity criterion** in Foundation.

The following adjacent finite results are Lean-proved and may be reused only
with their stated premises:

| ID | Foundation result | What it does not prove |
|---|---|---|
| L1 | `Ascent.lean`: `gradientFlow_hasDerivAt`, `gradientFlow_descent`; blob `3854f7efe2acbfa555997afe3bb871ffa90b2d11`. | Assumes the trajectory follows the declared negative gradient. It does not identify NS or CLR fluid dynamics as that gradient flow. |
| L2 | `CLR.lean`: scalar bulk von-Mises drift is the negative derivative of a fixed-parameter potential; blob `19c5a89b9095dc73fe13ae0500d23c3302f2194d`. | No graph hydrodynamic limit, stress closure, or PDE regularity. |
| L3 | `Fiedler.lean`: finite mean-centered structural channel sums to zero; blob `f9b27a4f410b8791bb46ebb95eecd16de78998c7`. | Budget neutrality is not local dissipation or turbulence closure. |
| L4 | `GroundedLaplacian.lean`: finite positive quadratic form under nonnegative weights, grounding, and reachability; blob `08c8a2480e941a552849b228a7c113154ac7559e`. | The hypotheses are not derived for NS strain or a continuum fluid. |
| L5 | `Cancellation.lean`: finite antisymmetric Kuramoto coupling cancels from the declared even-pair energy/force; blob `d3cfc3f5376ef34752a570ca74be2661613af895`. | This is not NS stretching cancellation and does not cover arbitrary directed dynamics. |
| L6 | `Diamond.lean`: finite tetrahedral/simplex geometry; blob `06e669d8d5869bd66dd87bcdce0921296f5ab5ce`. | No continuum-limit or fluid theorem follows from lattice geometry alone. |

### 3.3 Derived but not formalized

| ID | Statement | Missing obligation |
|---|---|---|
| D1 | Nearest-neighbor Lohe coupling with `kappa=nu/h^2` is locally consistent with `nu tau(n)`. | A uniform convergence theorem controlling the nonlinear projection, zeros/charts, derivatives, and the NS forcing terms. |
| D2 | Infinite helical decomposition and block expansion of stretching. | Completeness in the chosen spaces, convergence, sum/integral interchange, and treatment of the velocity/strain dependence on total vorticity. |
| D3 | Event-conditioned shell-1 depletion may provide an absorption estimate on dangerous states. | A solution-uniform theorem defining the event/state set and bounding all omitted packet families and times. Stationary depletion is not credible. |
| D4 | Topological degree/defect energy may constrain weighted direction gradients. | A continuum definition around the vorticity zero set, nondegenerate isolated zeros or another admissible singular set, weighted lower bounds, and a bridge from that budget to stretching. |
| D5 | Mobile/gauge lattice coarse-graining may yield Euler/NS-like transport. | Compactness, constitutive stress closure, convergence to the declared PDE, and error bounds independent of assuming a globally smooth comparator. |
| D6 | The corrected solenoidal shell-1 envelope E10 can remove an internal derivative weight from a particular low-output estimate. | It supplies only an O(1) envelope. Dynamic decay still requires a proved amplitude, geometry, or restricted-cumulant mechanism, plus a separate low-shell bound. |

### 3.4 Numerical evidence

| ID | Observation | Scope |
|---|---|---|
| N1 | Pointwise gradient decomposition and `G_w<=P` are numerically consistent. | Code check of an exact identity; useful validation, not needed as a proof premise. |
| N2 | Fixed-physical-scale PAS distributions showed resolution collapse in the tested configurations. | Finite resolutions and selected flows; supports measurement stability only. |
| N3 | Cancellation ratio `R_c` appeared bounded over Re=100--1000 in the tested IC suite, while `S/(nu P)` grew approximately like Re. | The bounded signed ratio does not control absolute stretching magnitude `Q`; no global-in-time/uniform-Re theorem. |
| N4 | Entry 12 regressions split by regime: ABC/random often met the fitted criterion; KP/TG did not, and TG coefficients grew strongly with Re. | Empirical finite-window regression, not a theorem. It falsifies an IC-independent reading of that closure. |
| N5 | Near-Beltrami ABC trajectories showed quadratic stretching in the residual and several finite-Re depletion/decorrelation trends. | E9 explains the exact quadratic channel; reported Re exponents and closure constants remain finite-protocol observations. |
| N6 | Finite helical packet block reconstruction is numerically small in many stored cases and a five-IC sweep identifies repeatable dangerous families. | First sweep uses `N=32`, `T=0.15`; its `S/(nu P)` slopes are 0.9126--1.0103, so it does not demonstrate Re-depletion. |
| N7 | Warmup shell-1 diagnostics can show destructive or near-neutral feedback in selected modes/states. | Late-time data reverses that sign in important cases; only event/state-conditioned formulations remain credible. |
| N8 | Corrected exact ABC readout passes, while generated CLR/skyrmion states have `delta_B` near 1 and do not become near-Beltrami under the tested ascent. | Negative solver-bridge evidence; not evidence against exact ABC mathematics. |
| N9 | CLR/industrial channel tests have mixed or adverse corrected results, including stress/divergence failures or projection dependence. | Program B remains unvalidated and cannot be imported into Program A. |

### 3.5 Falsified or superseded

| ID | Claim | Verdict |
|---|---|---|
| F1 | Pointwise Coherence Depletion as a universal local law. | Falsified by the project's own simulations. Any formal migration must preserve the failure. |
| F2 | `c1 approximately 0.197` is a universal continuum defect-energy constant. | Not earned. The value is empirical and influenced by detector/discretization floors; the proposed `4 pi/N` behavior tends to zero with resolution. |
| F3 | Defect/PAS correlation establishes causation or regularity. | False inference. About 90% of stretching occurs farther than eight grid spacings from detected cores; degree labels are detector/radius sensitive. |
| F4 | The coherent-extreme set supplies the T11.2 anti-twist gain. | Falsified for the declared partition: `delta_C=-S_C/Q_C<0` in 15/16 configurations means `S_C>0`, so the set is pro-stretch. T11.2 is structurally inapplicable, not merely sign-misreported. |
| F5 | A universal Re-independent T11.1 linear closure was observed. | Falsified by KP/TG coefficient growth and fitted `alpha_hat>1`. |
| F6 | BKT shell crossover and destructive shell-RG explain the data. | Current BKT fit is adverse and the hard-coded Bessel ratio is wrong; measured shell-RG beta has the wrong sign. |
| F7 | Near-Beltrami proximity bounds instantaneous `Q/(nu P)`. | Falsified: that ratio grows roughly with Re even for ABC. Near-Beltrami structure instead controls signed cancellation/quadratic residual channels. |
| F8 | Stationary shell-1 feedback is destructively depleted at high Re. | Contradicted by late-time Re=500 and representative Re=1000 data listed in Section 7. The target must be event/state-conditioned. |
| F9 | An unconditional NS proof has been completed in the journal/paper chain. | Superseded and false. Later audits expose derivative/sign errors, nonuniform constants, finite-time-to-all-time gaps, and adverse controls. |
| F10 | CLR coherence ascent has already yielded an industrial NS replacement or established NS continuum limit. | Not supported by corrected validation. Stability of a modified solver is a separate engineering claim. |

### 3.6 Conjectural or speculative

| ID | Conjecture | Required firewall |
|---|---|---|
| C1 | A solution-uniform event-conditioned helical-packet absorption law may rule out blow-up. | Must quantify all smooth solutions, dangerous events, packet tails, and all times; numerical frequency is not enough. |
| C2 | Restricted shell cumulants/phase correlations dynamically suppress dangerous UV-to-IR feedback. | Must survive late-time constructive episodes and yield a deterministic inequality, not only a fitted Re exponent. |
| C3 | Defect topology supplies a weighted lower bound strong enough to control stretching. | Must define continuum defects at vorticity zeros and connect the lower bound to the nonlocal strain term. |
| C4 | CLR/coherence dynamics can be productionized as a stable alternative fluid model. | Benchmark as Program B on conservation, consistency, convergence, raw stress/divergence, and out-of-distribution flows. Do not call it classical NS without an earned limit theorem. |
| C5 | Coherence/Lohe formalism reveals a general anti-alignment principle behind NS cancellation. | Treat as a hypothesis generator until an NS-native functional and deterministic estimate are proved. |

## 4. Exact objects and hidden assumptions

### 4.1 Vorticity amplitude and direction

Define

```text
a(x,t) = |omega(x,t)|,
n(x,t) = omega(x,t)/a(x,t) on U_t={x:a(x,t)>0}.
```

`n` is not defined on the zero-vorticity set `Z_t={a=0}`. Statements using
`grad n`, degree, or harmonic-map energy must choose one of these honest
routes:

- restrict pointwise claims to `U_t`;
- prove an a.e. weighted extension in which `a^2|grad n|^2` is defined through
  `|grad omega|^2-|grad a|^2`;
- introduce an explicit regularization and prove its limit;
- or assume nonvanishing vorticity, which is a strong conditional hypothesis.

Silently assigning an arbitrary direction on `Z_t` is not sufficient for
derivative, degree, or energy claims.

### 4.2 Weighted gradient decomposition

For each coordinate `j`,

```text
partial_j omega = (partial_j a)n + a partial_j n,
<n,partial_j n> = 0.
```

Therefore

```text
|grad omega|^2 = |grad a|^2 + a^2|grad n|^2,
P = integral |grad a|^2 + G_w,
G_w = integral a^2|grad n|^2 <= P.
```

The hidden premise is unit-direction orthogonality. At zeros, this is a
weighted/a.e. identity, not a globally smooth polar-coordinate chart.

### 4.3 Harmonic-map tension versus NS forcing

The constrained harmonic-map tension is

```text
tau(n)=Delta n+|grad n|^2 n.
```

The NS direction equation includes `nu tau(n)` but is not pure harmonic-map
heat flow. It also includes material advection, projected strain alignment, and
the amplitude-gradient drift. Any Lyapunov calculation for pure HMHF must carry
the deformation and forcing terms when applied to NS.

The source's Theorem 5.2 must not migrate as written. For pure HMHF,
Dirichlet-energy dissipation is proportional to `-integral|tau|^2`, not
`-integral|grad tau|^2`. Rewriting `tau` using `Delta n` yields
`-|Delta n|^2+|grad n|^4=-|tau|^2`; the quartic term is not an additional
independent production channel. With advection, commuting `D_t` and `grad`
also produces velocity-gradient deformation terms.

### 4.4 Defects and continuum status

The simulations do not directly detect a continuum singularity of `n`.
Implemented choices include:

- direction mask `a > 10^-6 a_max`;
- high-vorticity region `a > 0.05 a_max`;
- high-`|grad n|^2` threshold with a floor proportional to `1/dx^2`;
- connected components on a grid;
- cube-shell finite-difference degree, rounded to an integer;
- a chosen shell radius.

These outputs depend on grid spacing, threshold, radius, masking, and component
connectivity. A continuum topological defect requires a well-defined map on a
closed surface around a zero/singular set and a justified degree. “The image
intersects every great circle” does not imply nonzero degree. Nonextendability
is not equivalent to nonzero degree without additional domain and boundary
hypotheses.

### 4.5 PAS and smoothing scale

PAS is a numerical coherence observable built by smoothing/averaging the
direction field. If the kernel width is `sigma=4 dx`, the physical measurement
scale changes under refinement. Resolution claims should use fixed physical
`sigma_0`, report mask handling, and repeat the result across kernels. PAS is
not an established continuum invariant and does not itself bound strain.

### 4.6 Biot-Savart nonlocality

Strain is nonlocal:

```text
S = sym grad curl(-Delta)^(-1) omega.
```

This is a Calderon-Zygmund/Riesz-type operator. It is bounded on `L^p` for
`1<p<infinity`, not on `L^infinity` in the naive form used by several
heuristics. Consequently:

- `S(x)` cannot be replaced by a local multiple of `omega(x)`;
- `grad S(x)` cannot be replaced by `grad omega(x)` pointwise;
- a maximum-point twist argument must retain nonlocal commutators;
- matching blow-up exponents without strict coefficient inequalities proves
  nothing.

### 4.7 Leray projection and helical shells

For `k!=0`, use `P_k=I-k tensor k/|k|^2`. State the `k=0` convention. A helical
basis is defined only up to phase; physical block quantities must be invariant
under that basis gauge. Real fields require conjugacy between `k` and `-k`.

Every shell theorem must declare:

- exact lattice shell/radius bins;
- mode truncation and dealiasing;
- Fourier normalization;
- packet completeness residual;
- whether low-energy packets are dropped;
- whether a theorem is finite or an infinite-limit statement;
- whether the strain field is frozen while vorticity slots are expanded.

### 4.8 Near-Beltrami residual object identity

The residual used in the classical near-Beltrami program is

```text
lambda(t)=<omega,u>/||u||_2^2,
w=omega-lambda u.
```

It is a **vorticity residual**, though it has the same vector units as vorticity
and is divergence-free. Applying a velocity Lamb-vector or self-strain formula
to `w` requires explicitly saying whether `w` is being treated as a vector
field in an algebraic identity or first reconstructed to a velocity through
Biot-Savart. Confusing `w` with a velocity converts enstrophy-defect bounds into
incorrect kinetic-energy claims.

## 5. Negative evidence that must remain visible

1. Pointwise Coherence Depletion is falsified.
2. `c1 approximately 0.197` is a finite-resolution detector output, not a
   universal theorem.
3. Defect/PAS correlation does not establish causation or regularity.
4. Roughly 90% of measured stretching lies farther than `8 dx` from detected
   defect cores in the cited runs.
5. The coherent-extreme set is pro-stretch in 15/16 theorem-diagnostic
   configurations; T11.2's anti-twist premise fails for that partition.
6. KP and TG violate the proposed Re-independent linear closure at elevated Re.
7. The first global packet sweep shows `S/(nu P)` increasing approximately like
   Re, not depleting.
8. Late-time Re=500 and representative Re=1000 shell-1 feedback became
   constructive. Warmup destructive feedback is not a stationary law.
9. Corrected CLR-generated states are not near-Beltrami and corrected industrial
   channel tests have not earned a solver/closure theorem.

## 6. Smallest useful Lean rung

Do **not** begin with global regularity, PDE differentiability, topology, or an
infinite Fourier basis. The smallest useful rung is the finite algebraic core
of the weighted vorticity-gradient decomposition.

### 6.1 Proposed theorem object

Let:

- `V` be a real inner-product space;
- `J` be a finite coordinate type;
- `a da : R`/`J -> R` as appropriate;
- `n : V`, `dn : J -> V`;
- `||n||^2=1`;
- `<n,dn j>=0` for every `j`;
- `domega j=(da j) scalar_mul n + a scalar_mul dn j`.

Prove

```text
sum_j ||domega j||^2
  = sum_j (da j)^2 + a^2 * sum_j ||dn j||^2,
```

and hence

```text
a^2 * sum_j ||dn j||^2 <= sum_j ||domega j||^2.
```

### 6.2 Why this rung is correct

- It is true without assuming an NS solution exists globally.
- It avoids division by `a` and therefore does not formalize through the zero
  set prematurely.
- It exposes the exact load-bearing premise `<n,dn j>=0`.
- It can later receive a physical corollary on `{a>0}` or a weighted a.e.
  formulation.
- It creates a reusable algebraic atom for both classical and lattice work
  without asserting that their dynamics coincide.

### 6.3 Mandatory mutation/falsifier

Remove unit-direction orthogonality. With `a=da=1` and `n=dn=(1,0)`, the cross
term survives and the claimed equality fails. The theorem must depend visibly
on orthogonality; automation must not prove a stronger false statement by
changing definitions.

### 6.4 Second rung, only after the first

The already proposed finite packet theorem is a valid second rung: symmetric
blocks and exact double-sum reconstruction for a frozen finite symmetric
bilinear form. Its mandatory mutations are:

- remove one significant packet;
- perturb one block;
- use a nonsymmetric bilinear form;
- retain a near-zero denominator and test mixed absolute/relative error.

Each mutation must fail the corresponding gate.

## 7. Empirical continuation matrix and strongest falsifiers

| Continuation | Minimum valid protocol | Strongest counterexample, null, or falsifier |
|---|---|---|
| Event-conditioned helical depletion | Pre-register event functional, threshold, packet basis, horizon, resolution, and IC family; evaluate all events and non-event controls. | One admissible dangerous event family whose positive block ratio grows without the required absorption margin, or persistent late-time constructive feedback under matched resolution/horizon. Existing Re=500/Re=1000 late-time reversals are already adverse controls. |
| Stationary shell-1 depletion | Long stationary windows, protocol-matched warmup, forcing, sampling, and mode representatives. | Sign reversal from destructive to constructive at late time; already observed. Do not pursue the stationary claim without a new mechanism. |
| Restricted-cumulant/phase depletion | Define the cumulant basis-invariantly; compare actual, phase-randomized, and amplitude-preserving surrogates at matched states. | No separation from phase-randomized surrogates, basis-phase dependence, or nondecaying/growing cumulant on representative dangerous events. |
| Bounded cancellation ratio `R_c` | Longer time, dual resolution, broad smooth ICs, event maxima, and uncertainty intervals. | `R_c` or the signed-to-absolute stretching fraction grows with Re/time for one admissible IC family. Even success does not close magnitude `Q`. |
| Defect energy lower bound | Fixed physical detector scales, threshold/radius sweep, manufactured degree maps, grid refinement, and a continuum target. | Minimum normalized defect energy follows the `1/dx^2` floor, vanishes with refinement, changes under shell radius, or nonzero rounded degree disappears under a consistent detector. |
| PAS/defect control of stretching | Fixed physical PAS scale; spatial shuffles preserving amplitudes; lagged and intervention-style controls; far-field bins. | Correlation survives only common trends, vanishes under fixed-scale refinement, or stretching remains dominated by far-field regions independent of detected defects. |
| Near-Beltrami finite-Re law | Symmetry-broken and non-ABC flows matched by initial `delta_B`, resolution, horizon, and norms. | Same `delta_B` but incompatible closure constants, loss of quadratic residual scaling, or inability to maintain the threshold over the claimed interval. |
| Solenoidal shell-1 envelope | Direct Fourier reconstruction with fixed conventions and mutation of incompressibility/Leray projection. | Internal `|p|` dependence returns after the exact solenoidal projection, or the inequality fails on a manufactured divergence-free field. This tests algebra, not Re-decay. |
| Lohe/HMHF continuum limit | Manufactured smooth solution with known tension; `h` refinement, fixed physical time, zero-set-free first case, then chart/zero tests. | Failure of the predicted convergence rate, constants growing with `h^-1`, or convergence only after omitting NS forcing terms while claiming full NS equivalence. |
| CLR industrial closure | Raw and post-projection outputs; conservation, stress, divergence, stability, grid convergence, held-out geometries, and classical baselines. | Any raw stress/divergence gate failure, dependence on corrective projection for the claimed property, no refinement convergence, or degradation on held-out flows. Existing LT96Y/LT96Z results are adverse. |
| CLR as a classical NS bypass | State the modified equations and compare their continuum limit to NS before singular regimes. | A nonvanishing correction/closure term in the refinement limit. Then the model may still be useful, but it is not classical NS and cannot resolve the Millennium problem. |

## 8. Source provenance and repository state

### 8.1 Parent repository

- Git root: `/Users/parzival/workspace/oneirocom/project89/wayfaring`
- Mine root: `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice`
- Inspected commit: `b41a079ba6849da2eb0bce1cb7d9d52c0fb0ccd7`
- Inspection state: 80 dirty entries globally, 79 below the mine at inventory
  time. The tracked primary fluid sources cited here were individually clean.
  Unrelated dirt was not reverted or treated as evidence.

Core tracked sources:

| Mine-relative path | Git blob |
|---|---|
| `papers/current/physics/navier_stokes_topological.md` | `c7109458ab62e859941186a2c7a35f687a97b1e2` |
| `papers/current/physics/ns_global_helical_packet_program.md` | `51e7a96c54418199e262a37d57167b473358153e` |
| `papers/current/lattice_theory/extended_continuum_limit_theorem.md` | `0a0b1d8b8917e71c74485a69973b5d1f406e15e2` |
| `papers/current/lattice_theory/clr_reynolds_stress_closure_theorem.md` | `98ee272a438ec2e15b88408375417c899386c88c` |
| `experiments/physics/navier_stokes/JOURNAL.md` | `8092762771505b50e67ab3b094625aa81e8f2326` |
| `audits/2026-05-11-cfd-status-audit.md` | `57a505296642781109fc805964b1f910a8b6484c` |

Key tracked result artifacts:

| Mine-relative path | Git blob | SHA-256 | Audit use |
|---|---|---|---|
| `experiments/physics/navier_stokes/ns_global_helical_packet_sweep_results.json` | `8c909f40b84833b98a8e48fd87911945a5e78114` | `f74f803d25360d23f23fcced3fab6aa823689f0771dfc5feab7152cb19781d18` | Five-IC global-packet reconnaissance; increasing `S/(nu P)`. |
| `experiments/physics/navier_stokes/ns_theorem_results.json` | `f3c2ec64551cf919c202ee76470f52e287da67a5` | `57a821419b2686549b578779c35878d0431585881492b712d2c503ce5b54e5eb` | T11 regime split and A2/T11.2 audit. |
| `experiments/physics/navier_stokes/ns_fixed_sigma_results.json` | `5cf31556c4b2cb6bf83c6056a60539b2b3d2b855` | `72e22c10cc341144fa9258e9b762cc7f9efef540139902f0a769f388e4ef356a` | Fixed-physical-scale PAS study. |
| `experiments/physics/navier_stokes/ns_shell1_cumulant_block_timeseries_Re500.json` | `de1afb7cac2aec45e19d3ddb194df9f02499fde5` | `d5c3622631e22b3e482a086e5d5354a182f834ab88576db53f24a7aecc9b3824` | Late-time sign reversal: at step 150 all six representative `Gamma` values are about 1.0055--1.0132; at step 500 all six are constructive, about 2.3623--4.2104. |
| `experiments/physics/navier_stokes/ns_shell1_cumulant_block_timeseries_Re1000_mode100_final.json` | `70be1671ead6cd75f740404c4463b63433fe7802` | `4edfba5f82398962797a9f02245269f3fb2c641e006daec5d595c30ab19cd0fa` | Representative final `(1,0,0)` feedback is constructive: `Gamma=1.51615`, proxy `1.29870`. |

### 8.2 Foundation repository

- Foundation root: `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/foundation`
- Authorization source branch: `codex/fluid-dynamics-foundation`
- Authorization commit: `81a41714e364b326a5c1a88829e0804f660ed758`
- Domain worktree branch: `codex/ns-domain-handoff`
- Domain handoff path lease: exactly
  `docs/FLUID_DYNAMICS_NS_DOMAIN_HANDOFF_2026-07-17.md`

This actor did not edit Lean, packets, claims, generated files, experiments, or
certificates. The recommended Lean rung is a specification for a separate
builder and fresh referee.

## 9. Provenance risks

1. Parent paper summaries and theorem-registry labels are not authoritative
   when later journal entries or stored data contradict them.
2. The parent worktree is dirty. Only pinned Git blobs or separately hashed
   immutable snapshots should be imported.
3. Ignored `out/` artifacts are mutable and must receive a content-addressed
   snapshot before use.
4. Same-name observables are not interchangeable. In
   `ns_c0_universality_results.json`, non-ABC series named alongside `C0` are
   actually `S/(nu P)`.
5. Mixed warmup, averaging, forcing, resolution, and horizon protocols cannot
   be combined into one Re-scaling fit.
6. Thresholded defect and PAS observables carry discretization and physical-
   scale choices that must be part of the claim.
7. Numerical exponents are descriptive over the sampled window; they are not
   asymptotic laws or proof premises.

## 10. Builder and referee instructions

1. Build only the finite weighted-gradient algebra rung first.
2. Keep the classical and CLR programs as separate packets/claims.
3. Do not use simulations as Lean premises.
4. Do not migrate the topological energy identity, stationary shell depletion,
   T11.2 anti-twist claim, BKT law, or unconditional proof language.
5. Preserve the zero-vorticity, nonlocal Biot-Savart, and finite/infinite packet
   boundaries in theorem statements.
6. Require a fresh task to referee the exact candidate commit. This domain
   architect helped develop the source theory and is not the final adjudicator.

## 11. Final domain verdict

There is a real mathematical spine in the mine: the weighted vorticity-gradient
decomposition, the forced direction equation, the exact near-Beltrami quadratic
identity, finite packet bilinear algebra, and the solenoidal low-output
reduction. None currently closes global 3D Navier-Stokes regularity.

The strongest honest classical research target is a deterministic,
solution-uniform, event-conditioned absorption theorem for helical packet
interactions, with late-time constructive feedback treated as a mandatory
adverse case. The strongest honest CLR target is an independently validated
modified fluid/closure model. The two routes can inform each other, but the
evidence ledger must keep their theorem burdens separate.
