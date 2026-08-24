# Query-dependent flow authorizer formalization proposal

Status: program-lead-authorized intake; user-supplied and agent-scoped;
unadjudicated; no scientific credit; no action or execution authority.

## Empirical scar motivating the request

The compression program's frozen R29 budget-one paired-formulation experiment
found that native/path top-one candidate-pair stability did not imply stable
directed residual-power sign. Even among rows selecting the same candidate
pair, changing the query formulation could change the candidate-level current
and residual evaluation. R29 therefore retired its lower-tertile,
componentwise selection-margin authorizer. The result did not refute the
transitive-triad residual algebra; it exposed an omitted dynamical-robustness
premise.

## Requested formal bundle

Formalize a query-dependent successor to `selectionFlow_commutes_of_winnerMargins`.
The theorem should keep the two score-selection obligations and the dynamical
flow obligation separate.

1. Preserve the native and path winners under supplied uniform score-error
   bounds, reusing `pairedTopOneSelector_invariant` or
   `physicalCandidatePair_eq_ideal_of_scoreError`.
2. Permit the candidate-level flow map to differ between the reference query
   and the perturbed formulation.
3. Decompose the selected residual into the exact serial and bypass channels
   from `TransitiveTriadResidualAlgebra`.
4. Prove residual-sign stability from supplied component enclosures, for
   example

   `|serial' - serial| <= epsilonSerial`,
   `|bypass' - bypass| <= epsilonBypass`, and
   `epsilonSerial + epsilonBypass < |serial + bypass|`.

5. Add the useful product/channel perturbation lemmas needed to derive those
   enclosures from bounded changes in the triad bond currents.
6. If the existing interfaces permit it without inventing empirical facts,
   derive a second bridge from bounded changes in attention weight, edge value
   transport, receiver residual Jacobian, and state to a scalar selected-flow
   error radius consumed by the sign theorem.

The desired project-facing certificate has two locks:

- a selection lock: both ideal winner gaps dominate twice their supplied score
  perturbation radii;
- a flow lock: the supplied formulation-induced residual-flow radius is
  strictly smaller than the absolute reference residual.

Failure of either lock must remain abstention, not a default authorization.

## Existing formal context

Relevant landed declarations include `topOne_stable_of_winnerMargin`,
`pairedTopOneSelector_invariant`, `channelMargin_preserves_residualSign`,
`physicalResidualSign_preserved`, the serial/bypass decomposition in
`TransitiveTriadResidualAlgebra`, and
`attentionResidualJacobianWrite_eq_directedMatrixCoupling`.
`CandidateIndependentBypassObstruction` should remain visible: a common
candidate-independent positive bypass factor cannot change top-one ordering,
so any retrieval-facing resonant correction must contain candidate-dependent
information.

## Scientific boundary

This request does not assert that the R29 authorizer succeeded, that its
measured proxies satisfy any proposed enclosure, that a particular transformer
satisfies the attention/value/Jacobian receipts, that a residual-sign
certificate alone proves useful retrieval, or that a transformer exactly
integrates a continuous Lohe equation. Empirical conformance, proxy calibration,
fresh-bank threshold selection, held-out transfer, and task benefit remain
external obligations.

## Intended experimental consumer

The immediate consumer is a fresh, preregistered R30 compression experiment.
R30 should freeze a two-lock authorizer on new reference/authorization data,
evaluate once on fresh held-out paired formulations, preserve both active and
abstained rows, and custody raw logs and result artifacts outside the VM. R29
may motivate the design but may not select R30 thresholds.
