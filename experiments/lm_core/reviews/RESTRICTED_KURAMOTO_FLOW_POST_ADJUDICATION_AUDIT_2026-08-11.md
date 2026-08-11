# Restricted Kuramoto Flow — Post-adjudication Contract Audit

Verdict: **FATAL for treating `LMFORMAL-0004` as contract-complete or integrating its
NodeMeta records.** The two theorem statements actually delivered remain mathematically
sound at their reviewed narrow scope; this audit does not retract those theorem bytes.

## Immutable predecessor

- Work: `LMFORMAL-0004`
- Question: `FORMAL:CLAMPED_KURAMOTO:GLOBAL_FLOW_CRITICAL_SETTLE:V1`
- Candidate source commit: `cdaafbf8ad18243e5784b01ed5accd73ca62b5ab`
- Candidate source: `Foundation/Rung0_Substrate/RestrictedKuramotoFlow.lean`
- Candidate SHA-256: `d28476b9f9d96918e4dea0838037195ca2467b739b1c970dd2c1011ac60f25a2`
- Submission: `20260811T221319Z-LM-CORE-RIG-decision-cf354bfa26d8`
  (`content_sha256=cf354bfa26d8af145ea9090f230bb9497320253287b6639b7a59abca15d0f916`)
- Earlier PASS: `20260811T221828Z-LM-CORE-RIG-referee-d2e3a3d9b9e8`
  (`content_sha256=d2e3a3d9b9e8a0671062ceb2e171d1dcedf2d650eeff764639527932583373af`)
- Earlier adjudication: `20260811T221925Z-LM-CORE-RIG-decision-406a8ada8eef`
  (`content_sha256=406a8ada8eef47d94e1628b991ba6eb8ea81852e89794560ace7fe3b07c61de3`)

All predecessor bytes remain append-only history. The correction is later evidence, not an
edit or deletion.

## Decisive contract failures

The registered work record required one source file containing both a **reusable
finite-Euclidean bounded autonomous-flow helper** and the restricted Kuramoto
instantiation. The candidate constructs only Kuramoto-specific objects named
`restrictedKuramotoField`, `restrictedKuramotoSol`, and `restrictedKuramotoFlow`; it
contains no reusable helper parameterized by an arbitrary autonomous field. Its
Kuramoto-specific boundedness proof is valid, but it does not satisfy the promised
reusable-helper deliverable.

The registered work record also required exactly three registered capstones: velocity,
critical-set inclusion, and an honestly conditional cross-initial-state result. The
candidate contains only two NodeMeta records:

1. `node_restrictedKuramotoFlow_velocity`;
2. `node_restrictedKuramoto_omegaLimit_subset_critical`.

It does not define a restricted-Kuramoto instantiation of
`binding_omegaLimit_indep_of_init`, and it has no third NodeMeta record carrying the
strict-monotonicity and two into-C premises. The earlier review explicitly called the two
delivered records “the two registered capstones” but nevertheless passed a work contract
that required three. That PASS was therefore incomplete as a contract review.

## Preserved mathematical scope

The existing source still supports only these narrow conclusions:

- the constructed restricted Kuramoto Flow has exact negative restricted-gradient
  velocity;
- every omega-limit point that exists is restricted-critical.

It proves neither omega-limit nonemptiness nor point convergence, basin entry, winner
selection, unconditional cross-initial equality, or any Living Mind capability.

## Required recovery

Do not integrate this candidate into `Foundation.lean` or `generated/registry.yaml`.
Preserve the source, earlier PASS, and earlier adjudication unchanged. Register a new
versioned successor work item that depends on `LMFORMAL-0004`, supplies and actually uses
the reusable finite-Euclidean bounded autonomous-flow helper, adds the conditional
cross-initial theorem and third NodeMeta, repeats load-bearing mutations, and receives a
fresh work-bound review and adjudication before integration. No theorem, claim, adapter,
evidence, rung, or integration credit is granted by this audit.
