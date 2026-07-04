# E1 DISCHARGE — "isolated nondegenerate clamped free minimum" is now a THEOREM under a checkable condition (2026-07-04)

*Discharges Gap 3 of the EP gap ledger (`EP_GAP_LEDGER_2026-07-03.md:64-75`) at the level a
gap of this kind can be discharged: hypothesis (E1) of the EP theorem
(`EP_KURAMOTO_2026-07-02.md` §2.2) is no longer a bare named hypothesis — it HOLDS, as a
theorem, at every clamped critical point satisfying a per-instance O(E)-checkable condition,
and the condition is the program's own PLM-coherence condition. What is NOT discharged —
that the dynamics reaches such a point — is stated in §6 and stays open by name.*

**Label taxonomy**: PROVEN-KERNEL (Lean, axiom basis = blessed three, verified this session)
/ PROVEN-PAPER (proof written out here, not kernel-certified) / EMPIRICAL (measured, scale
stated) / OPEN (named).

---

## 0. Status summary

| Layer | Status |
|---|---|
| Clamped Hessian = grounded weighted Laplacian (quadratic-form identity on the real certified energy) | **PROVEN-KERNEL** (`kuramotoLine_secondDeriv`, GroundedLaplacian.lean:275) |
| Grounded-Laplacian form positive definite under coherent weights + grounding | **PROVEN-KERNEL** (`grounded_quadform_posDef` :85, `clamped_dirichlet_posDef` :147) |
| At a coherent clamped critical point: every admissible line has zero slope and strictly positive second derivative (= clamped Hessian PD) | **PROVEN-KERNEL** (`kuramoto_coherent_critical_strict` :377) |
| PD Hessian at a critical point ⇒ isolated nondegenerate strict local minimum (the E1 wording) | **PROVEN-PAPER** (§5 — textbook second-order sufficiency + inverse function theorem; named remaining Lean packaging) |
| Coherence ⇒ positivity: τ*-coherent bond has cos ≥ R₀(K_BKT) = 0.3032 > 0 | **PROVEN-KERNEL margin** (τ* value cert-enforced; the implication is arithmetic, §4) |
| The dynamics REACHES a coherent critical point | **OPEN** (convergence-to-which-attractor, §6 — unchanged) |
| Instance check on the EP toy (clamped min-eigs 0.416–0.667 > 0) | **EMPIRICAL** (toy scale; `ep_toy_results.json`, referee-reproduced bit-exact per `EP_BOUNDS_2026-07-03.md:160`) |

Axiom bases verified this session (`#print axioms`, verbatim in §7): all six new theorems =
`[propext, Classical.choice, Quot.sound]`. Registry: 71 → 74 nodes, gate green.

---

## 1. Setting

Finite graph on vertices V, symmetric-role couplings; the certified substrate energy
(`Foundation/Rung0_Substrate/Kuramoto.lean:36-37`, ordered-pair convention):

    H(θ) = − ∑_{i,j} K_ij cos(θ_i − θ_j) .

Since cos is even, H depends only on W_ij := K_ij + K_ji; "edge (i,j)" below means an
unordered pair with W_ij ≠ 0. Partition V = B ⊔ F: **clamped** coordinates B held fixed
(inputs, in EP's use), **free** coordinates F. A **clamped critical point** θ* satisfies
∂H/∂θ_i = ∑_j W_ij sin(θ*_i − θ*_j) = 0 for every i ∈ F (nothing is required at B; the
clamp supplies the constraint force).

Define the **effective weights** at θ*:

    w_ij := W_ij · cos(θ*_i − θ*_j) .

## 2. The clamped Hessian is the grounded weighted Laplacian

Direct second differentiation of H at θ*, restricted to F×F (i, j ∈ F, i ≠ j):

    (∇²_FF H)_ij = − w_ij                      (free–free, adjacent; 0 otherwise)
    (∇²_FF H)_ii = ∑_{j ~ i} w_ij              (sum over ALL neighbours j ∈ V — clamped
                                                included: that is the GROUNDING)

The diagonal keeps the clamped neighbours' contributions while the off-diagonal loses them
— exactly a weighted graph Laplacian "grounded" at B (the Dirichlet Laplacian of the free
subgraph with boundary B).

**Quadratic-form identity** (the standard grounded-Laplacian energy identity; check by
expanding): for x ∈ ℝ^F,

    xᵀ (∇²_FF H) x = ∑_{i∈F} x_i² ∑_{j~i} w_ij − ∑_{i≠j∈F} w_ij x_i x_j
                   = ∑_{free–free edges (i,j)} w_ij (x_i − x_j)²
                     + ∑_{free–clamped edges (i,b)} w_ib x_i² .          (★)

*Proof of (★).* Split the diagonal's neighbour sum into free and clamped parts. The free
part combines with the off-diagonal term: for each unordered free–free edge {i,j}, the
contribution is w_ij(x_i² + x_j² − 2x_i x_j) = w_ij(x_i − x_j)². The clamped part is
∑_{i∈F} ∑_{b∈B, b~i} w_ib x_i², the grounding term. ∎

**Kernel-certified form of (★)** — better than the hand proof: extend x by 0 on B. Then
the all-vertices double sum ∑_{i,j∈V} K_ij cos(θ*_i − θ*_j)(x_i − x_j)² contains the
free–free difference terms AND the grounding terms automatically (a free–clamped pair
contributes w_ib x_i² because x_b = 0; a clamped–clamped pair contributes 0). And that
double sum **is the second directional derivative of the actual certified energy**:

    d²/dt²|₀ H(θ + t·x) = ∑_{i,j} K_ij cos(θ_i − θ_j)(x_i − x_j)²

is PROVEN-KERNEL (`kuramotoLine_secondDeriv`, GroundedLaplacian.lean:275 — two
`HasDerivAt` chains on cos/sin of affine arguments; no matrix Hessian assumed, any θ, not
only critical points). So the Hessian-form identity enters the Lean tree directly in
directional form, sidestepping matrix plumbing entirely.

## 3. The theorem

**THEOREM (E1 under the coherent-weights condition).** Let θ* be a clamped critical point
of H with B ≠ ∅. Suppose:

  **(a) Coherent weights.** w_ij ≥ 0 on every edge incident to F (both-clamped edges are
  exempt — they contribute nothing to the form);

  **(b) Grounded components.** every free vertex reaches some clamped vertex through a
  chain of edges with w > 0. (If all F-incident weights are strictly positive, (b) reduces
  to: every connected component of the free subgraph touches ≥ 1 clamped vertex.)

Then xᵀ(∇²_FF H)x > 0 for every x ≠ 0: the clamped Hessian is positive definite, hence θ*
is an **isolated, nondegenerate, strict local minimum** of the clamped energy — hypothesis
(E1) of the EP theorem holds at θ*.

*Proof.* By (★) the form is a sum of terms w_ij(x_i − x_j)² and w_ib x_i², all nonnegative
under (a). If the total vanishes, every term vanishes: x is constant across every edge with
w > 0, and x_i = 0 on every free vertex carrying a positive grounding term. By (b), from
any free vertex a positive-weight chain reaches B; propagating equality along the chain and
using x = 0 on B (grounding: the chain's last free vertex has a positive w to B, killing
its value; equivalently in the extended-by-zero convention x_b = 0 directly) forces x = 0.
So the form is strictly positive for x ≠ 0. Positive definiteness gives invertibility
(nondegeneracy) and, at a critical point, strict local minimality and isolation — §5. ∎

**PROVEN-KERNEL**, in two forms plus the capstone
(`Foundation/Rung0_Substrate/GroundedLaplacian.lean`, all axiom-clean):

- `grounded_quadform_posDef` (:85) — abstract grounded form
  ∑ w_ij(x_i−x_j)² + ∑ wb_i x_i² > 0, connectivity encoded as genuine reachability
  (`Relation.ReflTransGen` of the step relation `0 < w a c`) — the zero-form ⇒
  constant-along-positive-edges ⇒ zero-at-grounded-vertices ⇒ zero-by-reachability chain is
  proved, not assumed. (The abstract-connectivity trap named in the task brief — "∀x, form
  = 0 → x = 0" as a hypothesis — was avoided: that would assume the conclusion.)
- `clamped_dirichlet_posDef` (:147) — the support form the instantiation needs (grounding
  by x ≡ 0 outside F; weights hypothesized only on F-incident pairs).
- `kuramoto_coherent_critical_strict` (:377) — on the REAL certified energy: at a clamped
  critical point with (a)+(b), every nonzero free-supported direction has
  d/dt|₀ H(θ*+t·x) = 0 **and** d²/dt²|₀ H(θ*+t·x) > 0. The slope-zero half
  (`kuramotoLine_deriv_zero_of_critical` :323) derives the line-criticality from the
  physical gradient field `∑_j (K_ij+K_ji) sin(θ_i−θ_j)` via an index-swap/sin-oddness
  regrouping (:288) — so the theorem consumes exactly the criticality the ascent law
  (`kuramoto_converges_to_PLMs`) delivers on ω-limits.

Note the direction-wise form is not a weakening: x ↦ d²/dt²|₀H(θ+t·x) IS the Hessian's
quadratic form (kernel-certified identity, §2), and "quadratic form positive for all x ≠ 0"
is literally positive definiteness.

## 4. The τ_PLM tie: PLM-coherence ⇒ positive weights, with margin

Condition (a) factors, per bond: w_ij = W_ij cos(Δθ_ij) > 0 ⟺ (W_ij > 0 ∧ cos Δθ_ij > 0)
or both negative. On **positive couplings** (W_ij > 0, the attractive/ferromagnetic sector
the substrate's coupling-strength fields live in), positivity is exactly

    cos(Δθ_ij) > 0  ⟺  |Δθ_ij| < π/2 (mod 2π) .

The program's own PLM condition supplies this **with margin**: the decalibrated coherence
threshold is τ* := R₀(K_BKT) = 0.30320246 (`LT03_DECALIBRATION_2026-06-24.md` §1 — DEFINED,
cert-enforced; R₀(2/π) value kernel-bracketed in `R0Interval.lean`). A τ*-coherent bond —
eligibility c = time-averaged cos Δθ ≥ τ*, which at a settled state is the settled cos Δθ —
satisfies

    cos(Δθ_ij) ≥ 0.3032  >  0 ,   i.e.  |Δθ_ij| ≤ arccos(0.30320246) = 72.35° < 90° .

**So: at a settled state whose F-incident bonds are τ*-coherent (on positive couplings),
condition (a) holds with margin 0.3032, and E1 reduces to the grounding condition (b).**
This is the sense in which E1 is the program's own PLM condition wearing a Hessian: the
same threshold that gates CLR eligibility and defines PLM membership is, verbatim, a
positive-definiteness certificate for the clamped free minimum.

Honest converse note: (a)+(b) is SUFFICIENT, not necessary. Frustrated or mixed-sign
instances can still have PD clamped Hessians — the EP toy is exactly such an instance
(Gaussian couplings, signs mixed, `ep_toy.py:79-81`), and it passes E1 by the direct
eigenvalue check, not by the sign certificate (§7).

## 5. From PD Hessian to the E1 wording (PROVEN-PAPER)

E1 as stated (`EP_KURAMOTO_2026-07-02.md` §2.2) asks: critical point, invertible free
Hessian, local minimum — isolated and nondegenerate. From PD:

1. **Nondegenerate**: PD ⇒ all eigenvalues > 0 ⇒ ∇²_FF H(θ*) invertible.
2. **Strict local minimum**: H is analytic; second-order Taylor with λ_min > 0 gives
   H(θ* + x) ≥ H(θ*) + (λ_min/2)‖x‖² + o(‖x‖²) > H(θ*) for small x ≠ 0.
3. **Isolated critical point**: ∇_F H is C¹ with invertible derivative at θ*; the inverse
   function theorem makes θ* an isolated zero of ∇_F H.

All three are textbook finite-dimensional facts; they are the named remaining Lean
packaging (second-order sufficiency needs the multivariate Taylor/`iteratedFDeriv` layer —
deliberately not forced this session; the load-bearing content, the form identity and its
positivity, is kernel-certified). No new mathematics hides here.

## 6. What is discharged — and what is NOT

**Discharged**: "E1" no longer needs to be carried as an opaque hypothesis. Every
downstream statement that carried "(E1: isolated nondegenerate free minimum)" may now carry
instead: "(E1: holds at any clamped critical point passing the O(E) coherence+grounding
check — theorem, `kuramoto_coherent_critical_strict`)". The hypothesis became a checkable
property with a proof behind it.

**NOT discharged, stated plainly**:

1. **Reaching a coherent critical point.** `kuramoto_converges_to_PLMs` puts ω-limits in
   the critical SET; nothing proven selects a coherent minimum over an incoherent critical
   point or saddle. That is convergence-to-which-attractor — still OPEN, exactly as the
   ledger says.
2. **Saddle avoidance** is generic-initial-condition territory (gradient descent avoids
   strict saddles from a.e. initial condition — literature-standard, center-stable-manifold
   argument; IMPORTED if ever needed, not proven here).
3. **Engine deltas** unchanged (`EP_KURAMOTO` §2.3(d,e): Langevin noise, heterogeneous ω).

The right mental model after this session: **E1 was a hypothesis about a state; it is now a
theorem about a checkable state-property. The remaining openness is about the trajectory.**

## 7. Per-instance checkability (what any rig runs at a settled state)

Two independent sufficient certificates, both per-instance:

- **The sign certificate (O(E), no eigensolve).** At the settled θ*: compute
  w_ij = W_ij cos(θ*_i − θ*_j) on every F-incident edge; check w_ij ≥ 0 (τ*-coherent bonds
  on positive couplings pass with margin ≥ 0.3032·W_ij); BFS/DFS the positive-w free
  subgraph for clamped contact (condition (b)) — O(V+E) total. PASS ⇒ E1 holds at θ*, by
  the theorem.
- **The eigenvalue certificate (O(F³), exact, works on frustrated instances).** Assemble
  the grounded Laplacian, check λ_min > 0 directly. This is what the EP toy already did:
  clamped free-Hessian min-eigenvalues at the 6 settled states = 0.504, 0.416, 0.667,
  0.434, 0.503, 0.513 — strictly positive (`EP_KURAMOTO_2026-07-02.md` §3.2, from
  `ep_toy_results.json`, referee-reproduced bit-exact: max drift 0.0,
  `EP_BOUNDS_2026-07-03.md:160`). The unclamped control (eigenvalue nearest zero
  −1.4×10⁻¹⁵, eigenvector aligned 1.000000 with 1/√N) is condition (b) FAILING by
  construction — no clamped contact, the uniform mode escapes: the theorem retrodicts both
  toy observations.

Numerical cross-check of §2 run this session (scratch, N=12 random graph, 4 clamped):
finite-difference clamped Hessian vs the grounded-Laplacian formula agree to FD noise
(7×10⁻⁶); identity (★) and the extended-by-zero double-sum form agree to machine precision
(9×10⁻¹⁶); a coherent instance (|Δθ| < 0.2) with all components grounded gave λ_min = 1.26.

## 8. Lean landing report (this session)

New file `Foundation/Rung0_Substrate/GroundedLaplacian.lean` (wired into `Foundation.lean`);
build green, warning-clean; `gen_views` gate green, **71 → 74 nodes**, all `proven` ⊆
allowlist, no sorry, rung-clean. Node records: `node_grounded_quadform_posDef`,
`node_kuramotoLine_secondDeriv`, `node_kuramoto_coherent_critical_strict`. Supporting
theorems (compiled, not separately noded): `clamped_dirichlet_posDef`,
`kuramotoLine_hasDerivAt`, `kuramotoLine_deriv_eq`, `kuramotoLine_deriv2_hasDerivAt`,
`kuramotoLine_deriv_sum_regroup`, `kuramotoLine_deriv_zero_of_critical`,
`kuramoto_clamped_hessian_posdef`.

`#print axioms`, verbatim, all six public theorems:

    'Foundation.Rung0.grounded_quadform_posDef' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Foundation.Rung0.clamped_dirichlet_posDef' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Foundation.Rung0.kuramotoLine_secondDeriv' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Foundation.Rung0.kuramotoLine_deriv_zero_of_critical' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Foundation.Rung0.kuramoto_clamped_hessian_posdef' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Foundation.Rung0.kuramoto_coherent_critical_strict' depends on axioms: [propext, Classical.choice, Quot.sound]

The Lean deliverable landed at the FULL level of the plan (both honest-fallback options
superseded): the reachability chain is proved (option (a)), not left as a named lemma
(option (b)), and the criticality half landed too.

*Discipline note: every file:line above was read or produced this session; the τ*, min-eig,
and zero-mode numbers are quoted from their committed artifacts; the §7 scratch check was
run this session (numbers above are its output, not memory).*
