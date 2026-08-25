# Nursery EP Mode Lineage V1 — qualification amendment

Date: 2026-08-25  
Status: frozen before qualification-v2 seeds are observed  
Credit: none

## Why an amendment exists

The first implementation used all-pairs phase moments. That statistic was
permutation invariant but aliased the five winding-code families and therefore
could not serve as a mode-identity endpoint. A replacement output-cycle
signature then included an integer winding estimate. On the first four
creditless qualification seeds it correctly exposed a query-bank defect: the
physical node count changed the RNG key, so pre-growth and post-growth queries
did not share their original-coordinate perturbations. After correcting that
defect, behavior remained strong but the winding coordinate alone crossed its
branch cut between replicates and dominated otherwise bounded harmonic drift.

Those attempts are calibration evidence, not scientific evidence. The latest
negative artifact is retained outside Git with result SHA-256
`a7d1e9eac554d164716a38776edef727bcff9821a87bd0abdd949807411830a4`
and COMPLETE SHA-256
`c9f71fea80b05735fd63cedfa521148901c0b813601f273a94452a6779aa6153`.
Its behavioral fidelity was 0.9125; its maximum harmonic-plus-winding distances
were 0.528326 after growth and 0.915122 after merge. Removing the discontinuous
winding coordinate for diagnosis only gave maxima 0.170670 and 0.318860.

## Frozen correction

Qualification-v2 uses fresh master seeds `2026082511` through `2026082514`.
For every release-terminal state:

1. Map physical oscillators to the 32 declared logical groups using circular
   mean. This is the declared many-to-one split/merge restriction.
2. Select the output logical cycle, nodes 16 through 31.
3. Form the 16 cyclic edge differences
   `wrap(theta[j+1] - theta[j])`, including edge 31→16.
4. For each `k` in `{1,2,3,4}`, compute the mean of
   `exp(i*k*edge_difference)`.
5. Concatenate real and imaginary parts in ascending-k order. Distance is
   ordinary Euclidean distance over these eight frozen components.

This signature is invariant to global phase and cycle-origin rotation. A
consistent physical relabeling is cancelled by the declared physical-to-logical
group map. It contains no target label, source identity, archive lookup,
trainable parameter, result-selected feature, or discontinuous winding scalar.

The original distance ceiling of 0.35 and every behavioral threshold remain
unchanged. The corrected query bank gives all original 32 logical coordinates
identical initial conditions and noise before and after growth; extra physical
coordinates use a separate deterministic extension bank. No v2 seed was read
before this amendment was committed.

If qualification-v2 is negative, V1 is negative. There will be no further
metric substitution or seed replacement inside V1.
