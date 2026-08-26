# Nursery PLM Contrast Convergence V1 — frozen engineering design

Date: 2026-08-25  
Status: frozen before access to the two diagnostic seeds  
Authority: credit-false Rung-0 engineering mechanism localization only

## 1. Question

The predecessor bridge ended at `WRITE_ESTIMATOR_SETTLING_BOTTLENECK`. Its one-chain contrast vectors at 856 versus 1712 steps had cosines 0.144651 and 0.407596, even though the EP-derived sign lowered intended-state energy. This assay asks what that failure actually is:

1. finite-chain sampling variance;
2. an unsettled source-clamped free branch;
3. signed attractive/repulsive branch variance or decoherence;
4. a stable contrast that still points to a noncontractive update; or
5. a stationarity/basin limitation imposed by sparse plastic support.

The assay does not test memory capacity, NPD, growth, or cue readout. It tests whether one frozen one-association write direction can be estimated and whether one norm-bounded update can make the prescribed joint phase pattern more locally contractive.

## 2. Frozen lineage and claim ceiling

The assay is a successor to:

- Work `lmw2-77dfedf70dcc9e00448fd4ada90abd6e`;
- WorkSpec `17a8706f82a386741efb4553398e89d9afcb986b52657d69569ef71813be6cc5`;
- Decision `96f6babd6776b1142a56e557fa88e892b0c4312d4a6bbf026c000a822f54b4ad`;
- sealed result SHA-256 `ff1dc909456e5baba9dd2910d6a4137713d254e793f8fb69e2704cc000573ce2`.

The maximum lawful conclusion is a finite, two-seed, four-association localization on one simulated 32-oscillator vehicle. The oracle knows the desired joint state and is instrumentation, never a learning rule. No generic storage-capacity, NPD, topology-invariance, growth, Nursery, Living Mind, biological-memory, scientific, architectural, or capability credit may be granted.

## 3. Frozen carrier and codes

For each diagnostic seed and association:

- carrier: predecessor `deep_sparse` scaffold at gain 0.01;
- nodes: 32, split into 16 source and 16 output nodes;
- code geometry: `balanced_harmonic`;
- associations: exactly indices 0, 1, 2, 3;
- base learned residual: zero;
- source clamp: 6.0;
- attractive/repulsive target nudge: +0.1 / -0.1;
- `dt=0.01`, `beta=20.0`;
- diagnostic seeds: `2026082523`, `2026082524`;
- synthetic-test seed only: `990002`.

No diagnostic-seed byte may be consumed before this design and LMHYP-0033 are committed. No adaptive parameter choice is permitted after seeing either diagnostic seed.

## 4. Edge roles and plastic custody

All vector arithmetic uses each reciprocal edge once, in lexicographic upper-triangle order. The scaffold's upper edges are partitioned into:

- `SS`: source-source;
- `SO`: source-output;
- `OO`: output-output;
- `NONSS = SO + OO`: every allowed edge with at least one free/output endpoint;
- `ALL = SS + SO + OO`.

`NONSS` is the primary EP write support. It matches the established rule that a plastic pair has at least one unclamped endpoint. `SS` remains an emitted negative/control slice and is never silently discarded. The runner must assert reciprocity, zero diagonal, role disjointness, exact union, and unique upper-edge custody.

## 5. Contrast ensemble

### 5.1 Frozen trajectories

For each of 2 seeds x 4 associations x 32 independent chain IDs:

1. Generate one initial state, one maximum free-noise stream, and one maximum signed-noise stream from stable purpose labels containing seed, association, and chain ID.
2. Purpose labels MUST NOT contain sign, horizon, edge role, or update arm.
3. Run one continuous source-clamped free path and retain exact snapshots after 856 and 3424 steps.
4. From a retained free snapshot, fork attractive and repulsive branches with byte-identical signed noise.
5. For each signed horizon, burn for the stated number of steps, then collect exactly 256 observations over 1024 further steps at stride 4.
6. Every shorter trajectory is an exact prefix of the corresponding maximum stream. No horizon may be independently reseeded.

The three and only three horizon configurations are:

| ID | free burn | signed burn | collection |
|---|---:|---:|---:|
| `LL` | 3424 | 3424 | 1024 |
| `FL` | 856 | 3424 | 1024 |
| `LS` | 3424 | 856 | 1024 |

For one chain and configuration, the contrast is

`C = (mean(cos(theta_i-theta_j))_attractive - mean(cos(theta_i-theta_j))_repulsive) / 0.2`

on unique upper edges. This is a stochastic finite-difference response estimate, not itself a convergence or basin certificate.

### 5.2 Predeclared ensemble split and metrics

Even chain IDs form half A and odd chain IDs half B, 16 chains each. For every seed x association x configuration x role, emit:

- chain count and edge count;
- norm of the 32-chain mean;
- norms of half means;
- half-mean cosine;
- relative half distance `||mean_A-mean_B|| / max(||mean_all||, 1e-15)`;
- consensus SNR `||mean_all|| / sqrt(sum(sample_variance_per_edge / 32))`;
- a SHA-256 digest of the stable float64 mean-vector bytes, but not the vector itself.

Nonfinite values, an empty role, or any mean/half norm at or below `1e-12` makes that role invalid; cosine cannot rescue a vanishing signal.

For every seed x association x role also emit:

- free-horizon cosine between `FL` and `LL` ensemble means;
- signed-horizon cosine between `LS` and `LL` ensemble means;
- their relative vector distances.

No seed or association may be pooled to rescue a failed primary gate.

## 6. Frozen estimator gates and earliest-cause classifier

The primary role is `NONSS`. Each of the eight seed-association cells must satisfy:

- `LL` half cosine >= 0.80;
- `LL` SNR >= 2.0;
- free-horizon cosine `FL` versus `LL` >= 0.80;
- signed-horizon cosine `LS` versus `LL` >= 0.80.

The terminal classifier is evaluated in this order:

1. `INVALID_ASSAY`: custody, finite-value, code, stream-sharing, count, or compact-output invariant fails.
2. Sampling gate failure:
   - `OUTPUT_OUTPUT_SAMPLING_VARIANCE` if all eight `SO` cells pass the `LL` split/SNR gate and at least one `OO` cell fails;
   - `SOURCE_OUTPUT_SAMPLING_VARIANCE` if all eight `OO` cells pass and at least one `SO` cell fails;
   - otherwise `MULTIROLE_SAMPLING_VARIANCE`.
3. `MULTIPHASE_SETTLING_LIMITED` if both free- and signed-horizon primary gates fail.
4. `FREE_SETTLING_LIMITED` if only the free-horizon gate fails.
5. `SIGNED_BRANCH_VARIANCE_OR_DECOHERENCE` if only the signed-horizon gate fails. A longer signed run is not presumed better merely because it is longer.
6. Update and basin classifier from section 9.

If `NONSS` passes while `ALL` fails only because `SS` fails, emit secondary diagnostic `CLAMPED_SOURCE_EDGE_CONTAMINATION`; it does not replace the primary terminal token.

## 7. Frozen norm-matched EP updates

For each seed x association cell, form the `LL` 32-chain mean and project it onto a frozen update support. Normalize each update on unique upper edges to exact L2 norm `rho=0.05`, then symmetrize and zero the diagonal.

Arms:

- `unwritten`;
- `ep_nonss_plus`: + normalized `NONSS` contrast;
- `ep_nonss_minus`: its exact negative;
- `ep_all_plus`: + normalized `ALL` contrast, diagnostic only;
- `sparse_stationary_oracle`: exact target-knowing correction varying `NONSS` edges already present in the deep scaffold;
- `dense_stationary_oracle`: fully relaxed instrumentation control varying every possible upper-triangle pair, including `SS`, while retaining the same deep base coupling. This oracle is not a deployable EP write and cannot earn learning credit.

No decay, clipping, conflict transform, repeated write, or adaptive norm is allowed. The runner must assert exact norm within `1e-12`, reciprocity, zero diagonal, support custody, and exact +/- negation.

For EP arms emit intended joint-state energy delta, target drift RMS before/after and ratio, gauge-removed tangent Hessian minimum eigenvalue, and the alignment cosine with the exact target-energy descent coordinate `cos(theta_i-theta_j)` on the same support. Gauge removal uses an explicit orthonormal basis for the subspace perpendicular to the all-ones vector; selecting a positional eigenvalue from the unreduced Hessian is forbidden because negative transverse modes need not sort after the gauge mode. Energy decrease is algebraic direction evidence only; it is not called a basin.

The sign gate requires, independently in every cell:

- EP `NONSS` plus energy delta < 0;
- EP `NONSS` minus energy delta > 0;
- minus-minus-plus separation >= 0.25.

Failure after estimator gates yields `WRITE_DIRECTION_OR_OBSERVABLE_MISMATCH`.

## 8. Exact stationarity oracle

For a chosen variable support, orient every unique edge i<j. At the exact desired joint state, construct the linear drift map A with the implementation's drift convention and verify it by direct finite equality against the dynamics function. Let `d0` be the full base-coupling target drift.

Compute the minimum-norm stationarity correction

`xp = pinv(A, rcond=1e-12) @ (-d0)`.

Record affine-range feasibility and norm feasibility separately. A fixed-norm oracle is feasible only when both `||xp|| <= rho + 1e-12` and the affine consistency residual `||d0 + A @ xp||_2 <= 1e-10` hold. In the nullspace of A, choose the residual component of the exact energy-descent coordinate and select the sign that maximizes energy lowering, with remaining norm `sqrt(max(0, rho^2-||xp||^2))`. Degenerate nullspace is handled explicitly. Verify:

- exact variable support and norm;
- `||drift(target, base+oracle)||_2 <= 1e-10`;
- no nonfinite value;
- the chosen nullspace sign is no worse in target energy than its opposite.

Emit variable-edge count, matrix rank and nullity, affine residual, affine-range feasibility, norm feasibility, fixed-sphere feasibility, stationarity-floor ratio `||xp||/rho`, residual drift, target energy delta, tangent Hessian minimum eigenvalue, and stable vector digest. The dense all-pair oracle's affine residual must pass; because the base drift is generated by a subset of those same columns, failure is an implementation-invalidating contradiction. Oracle infeasibility at this norm is not a universal impossibility proof.

## 9. Paired local-contraction assay and post-estimator classifier

For every seed x association x coupling arm, generate eight gauge-centered Gaussian displacements at sigma 0.35 radians. The exact same displacement is used across all arms. From both the perturbed target and the unperturbed target reference, evolve deterministically for 800 steps. Score at terminal and over the final 64 observations at stride 4:

- gauge-invariant relational error to the intended joint state;
- paired incremental separation between perturbed and reference trajectories, divided by initial separation;
- phase-lock score;
- target drift RMS and tangent Hessian diagnostic.

The contraction gate uses the mean of the eight **terminal** paired separation ratios. The final-window mean is emitted as a diagnostic but cannot replace the terminal statistic. An arm passes a cell only if:

- mean final target error is <= 0.90 times its own mean initial error;
- mean final target error is <= 0.90 times the paired unwritten final error;
- mean incremental contraction ratio is <= 0.90 times the unwritten ratio;
- mean phase-lock >= 0.90.

All eight cells must pass for a global arm pass. Report per-cell and aggregate scalars, never states or trajectories.

After sections 6 and 7 pass, classify in this order:

1. `CONVERGED_CONTRACTIVE_EP_UPDATE` if `ep_nonss_plus` passes all cells.
2. `EP_UPDATE_ALIGNMENT_BOTTLENECK` if the sparse oracle is feasible and passes all cells while EP does not.
3. `SPARSE_SUPPORT_AFFINE_RANGE_FLOOR` if the sparse affine residual fails and the dense all-pair oracle is feasible and passes all cells.
4. `SPARSE_SUPPORT_NORM_FLOOR` if the sparse affine residual passes but its minimum correction norm exceeds rho, and the dense oracle is feasible and passes all cells.
5. `SPARSE_SUPPORT_BASIN_GEOMETRY_BOTTLENECK` if the sparse oracle is fixed-norm feasible but fails and the dense oracle passes.
6. `ONE_STEP_NORM_BUDGET_BELOW_STATIONARITY_FLOOR` if the dense affine residual passes but its minimum correction norm exceeds rho.
7. `ONE_STEP_VEHICLE_BASIN_BOTTLENECK` otherwise.

A dense all-pair affine-range failure is `INVALID_ASSAY`, not a substrate result.

## 10. Compact evidence, custody, and runtime

The governed run produces exactly one create-exclusive stable JSON result, mode 0444, no more than 524,288 bytes. It contains configuration, custody hashes, exact aggregate/per-cell scalars, gate booleans, classifier tokens, and vector digests. It contains no phase states, contrast vectors, matrices, trajectories, checkpoints, or per-trial files.

The runner:

- uses an internal monotonic alarm of 180 seconds;
- is dispatched by Foundation with an external 240-second timeout, 4 MiB stream cap, and 5 GiB free-space floor;
- runs only focused source-contract and synthetic tests before the frozen diagnostic;
- never invokes full CI or a global validator;
- must leave exactly the reviewed source paths plus the sole compact result in Candidate custody.

Any internal timeout, nonfinite metric, count mismatch, compactness violation, or custody mismatch is `INVALID_ASSAY`; it must not be retried under the same Work.

## 11. Review and interpretation

One fresh software referee reviews the Candidate without rerunning diagnostic seeds. A distinct Decision maker adjudicates the exact credit-false mechanism token. A negative terminal can be `complete` if the assay is valid. Review and Decision checks are narrow and individually stopped if they exceed two minutes. No result is permission to proceed directly to a capacity or growth claim; it only chooses which small write-law repair or substrate-support experiment comes next.
