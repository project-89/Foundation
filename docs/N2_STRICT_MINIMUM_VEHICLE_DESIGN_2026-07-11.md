# N2 strict-minimum fresh-vehicle design review — 2026-07-11

**Status:** theory/design memo only. No verdict or vehicle-selection experiment
was run. The v2.4 chain token remains `VEHICLE-INFEASIBLE-MULTISTABILITY`; §13
remains non-operative and historically FATAL.

## Correction to the cycle story

For the actual continuous energy

\[
H(\theta)=-\sum_e J_e\cos(\theta_i-\theta_j-\delta_e),
\]

with free-coordinate incidence matrix \(B_f\),

\[
g_f=B_f^\top[J\sin(B\theta-\delta)],\qquad
\nabla_f^2H=B_f^\top\operatorname{diag}[J\cos(B\theta-\delta)]B_f.
\]

A basin witness is a stationary continuous root with positive-definite free
Hessian. It is not a decoded endpoint after a fixed number of gradient steps.

For an equal-weight anchored \(n\)-cycle with total twist \(\Delta\), winding
branch \(q\) has uniform residual

\[
\rho_q=(2\pi q-\Delta)/n.
\]

It is stationary and is a strict constraint-subgraph minimum when
\(\cos\rho_q>0\). With the proposed short-cycle values \(M=5,w=2\), hence
\(\Delta=4\pi/5\), lengths 4 and 5 have only two strict winding branches and
length 6 only three. The scout's reported B=5–7 therefore cannot be the claimed
one-defect-placement mechanism. The round-5 transient and negative-Hessian
findings explain the excess.

Frustration is not itself required for cycle multistability: winding sectors can
exist on an untwisted sufficiently long XY ring. Cutting the ring into a tree is
the decisive mechanism ablation.

## Primary candidate: anchored C9(w=2) winding vehicle

Preserve the first-harmonic N1 energy, torus, hard E clamp and fixed symmetric
couplings. Replace the chain constraint topology by:

- a zero-offset `E--V1` anchor;
- a nine-variable cycle `V1...V9`;
- pinned structural-stream offsets whose sum is w=2.

The constraint-only object has exactly four analytic strict branches:

| q | residual rho_q | cos(rho_q) |
|---:|---:|---:|
| -1 | -14π/45 | 0.559 |
| 0 | -4π/45 | 0.961 |
| 1 | 2π/15 | 0.914 |
| 2 | 16π/45 | 0.438 |

The anchor removes global rotation. This choice comes from the continuous energy
before observing B; it is not an outcome-selected length.

The theorem covers only the constraint subsystem. The full L=10 torus,
unconstrained sites and replicated band channels can destroy or multiply the
branches. Each analytic root must be continued into the full energy and
re-certified there.

The candidate is disqualified if any of the following occurs:

- one branch loses positive free-Hessian curvature before the pinned physical
  coupling is reached;
- fewer than four symmetry-quotiented roots have distinct decoder labels with
  interval-certified margins;
- independent band channels create product-state inflation or ambiguous codes;
- cutting one cycle edge fails to collapse the winding mechanism;
- an oracle cannot cross the certified barriers under a dimensionless pinned
  drive range;
- G1a shows a content-free or unpredictable driven transition kernel.

## Secondary candidates—not an outcome tournament

An anchored `C4 ∨ C5` pair has two strict branches per unequal loop and hence
four product combinations before adding the medium. It is a paper fallback only:
the result may be factorized memory, not deeply coupled binding. It activates
only after a new design review if C9 is formally rejected.

Collective M-fold clock anisotropy is the last fallback. It directly installs
categorical wells and changes the scientific claim to “N2 steers engineered
clock memory.” It requires pinning-off, cycle-cut, phase-rotation and homotopy
nulls. Random fields or quenched disorder must not be swept to hunt for B.

## Fail-closed basin certificate

The next instrument must allow missed minima to undercount B; no failure may
promote an uncertain state or pair.

1. **Converge, do not stop at depth 300.** Require normalized gradient, step and
   energy-change tolerances. Maximum-iteration endpoints are unresolved. Use
   \(s_{max}=\max_i\sum_{e\ni i}|J_e|\) and
   \(E_{scale}=\sum_e|J_e|\); freeze tolerances from a precision study, not B.
2. **Validate the root.** Use interval Newton/Krawczyk or an equivalent checked
   enclosure proving one stationary root in a wrapped-coordinate box.
3. **Certify strictness.** Produce a checked positive lower bound for the minimum
   eigenvalue of the free Hessian, normalized by \(s_{max}\).
4. **Quotient real symmetries.** Enumerate automorphisms preserving weighted
   offsets, clamp, embedding, decoder and wire semantics; assert full free
   incidence rank after anchoring.
5. **Identify minima continuously.** Cluster disjoint validated root boxes, not
   labels. Perturbations must reconverge to the same box. RNGs use fixed or
   SHA-derived seeds, never Python `hash()`.
6. **Certify the semantic interface.** The entire root box must decode with a
   pinned nearest-versus-second-nearest margin. Physical roots with one label do
   not supply multiple N2 states.
7. **Prove isolation in the safe direction.** A high chord or NEB path is only
   an upper bound on the minimum-energy barrier. Instead certify a geodesic ball
   with Hessian lower bound \(m_i>0\). On its radius-r boundary,
   \(H\ge H_i+m_i r^2/2\), giving a genuine lower escape barrier. NEB remains a
   falsifier: a found low path can reject; failure to find one cannot promote.
8. **Preserve usability gates.** Occupancy, OTHER ceiling, drive-off identity,
   B range and arm-neutral oracle reachability remain additional requirements.

Each certificate records energy/config hashes, root interval, interval gradient,
positive-definite LDLᵀ/eigen witness, symmetry representative, decoder interval
margin, isolating-ball witness, discovery seed and convergence trace.

## Lean targets

- incidence-matrix gradient and Hessian formulas;
- anchored connected-graph positive definiteness when every
  \(J_e\cos\rho_e>0\);
- the cycle winding stationary-root theorem and exact C9,w=2 four-branch count;
- the strong-convexity/isolation lemma;
- a checker for rational interval and LDLᵀ certificate witnesses.

Transcendental interval enclosure may begin as an external verified certificate
while Lean checks the algebraic implication.

## Downstream v3 rig must be rebuilt

Changing the vehicle cannot quarantine the v2.4 downstream FATALs. Before any
feasible run:

- preserve effective n=48 per fold; do not concatenate to 96 and divide by
  sqrt(96);
- train/select/transform/grade every T2 control within its outer fold;
- remove or rename the current N-order null, which preserves observed pairs and
  does not test a higher-order object in a one-step gamma=0 learner;
- measure G4 on the actual clamped N1 plus actual wire at every normalized drive,
  not on an unrelated finite-temperature lattice;
- calibrate G0 over independent probes and apply the sign during training;
- correct the fixed-wire convention to
  `phi_ij = Phi_j - Phi_i` for
  `g sin(theta_j - theta_i - phi_ij)`;
- use held-out G1a prediction, physical root identities before label snapping,
  and pinned OTHER handling;
- pin G1c aggregation/fallback and G2 planted-drive margins;
- make G5 call the production adjudicator over every positive, negative,
  unresolved, VOID, checkpoint and sign-mutation branch;
- version and hash-chain checkpoint payloads, validate monotone stage/schema,
  and record relative paths, argv, timestamps, exit status and artifact hashes;
- commit generators/environment manifests and deterministic RNG derivations.

## Prereg-safe sequence

1. Preserve the v2.4 VOID and §13 FATAL as immutable history.
2. Prove the cycle/strictness lemmas before implementing C9.
3. Mutation-test the certificate on known minima, saddles, gauge orbits,
   duplicate labels and curved-low-path counterexamples.
4. Run one disclosed development continuation of the four analytic C9 roots into
   the full torus. Do not compare candidates as an outcome tournament.
5. If C9 fails, stop for a new design review; C4∨C5 does not auto-activate.
6. Write an integrated v3 prereg, freeze every structure/tolerance/grid/statistic
   and blind-certify on fresh structural instances—not merely fresh relaxation
   seeds.
7. Fresh prereg referee, builder, built-rig referee, one clean fire and separate
   artifact adjudication.

The C9 winding family is the cleanest present candidate because its four intended
states follow from the actual continuous energy. The full substrate and every
one of those states must still earn their certificates.
