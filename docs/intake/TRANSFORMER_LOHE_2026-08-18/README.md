# Transformer–Lohe research intake

This intake records a falsifiable theorem-and-experiment ladder. It does **not** assert that an
ordinary transformer block exactly integrates the classical Lohe equation.

The proposed destination is narrower:

> A normalized transformer residual block is a discrete, driven, directed, matrix-coupled
> Lohe-type map; under explicit residual-depth scaling and regularity hypotheses, a sequence of
> such maps may converge to a nonautonomous generalized Lohe flow.

The proposal files in this directory are intentionally independent backlog entries:

1. exact tangential-attention/Lohe-field correspondence;
2. normalized residual addition as a retraction-Euler step;
3. a controlled continuous-depth limit;
4. intervention-predictive empirical closure tests;
5. the non-injective-normalization obstruction to an ambient ODE flow; and
6. the still-conditional value-current/nonreciprocal-power bridge.

Proposal 7 is the corrected form of proposal 5. A residual bypass can restore injectivity, so the
mere presence of non-injective normalization is not sufficient. The formal lane must assume the
block itself is non-injective or explicitly factors through the normalization without an
injectivity-restoring path. Proposal 5 remains immutable intake history and must not be promoted.

All proposals are unadjudicated, creditless, and execution-disabled until separately scoped into a
WorkSpec. The empirical R24 receipt and `FoldCurrentIntegrity.lean` remain evidence and formal
infrastructure, not proof that transformers implement Lohe dynamics.

## Agent front door

The source proposal is deliberately small:

```json
{
  "domain_id": "geometric_compression",
  "hypothesis_ids": ["LMHYP-0022"],
  "priority": "P1",
  "risks": ["Name the strongest boundary."],
  "subdomain_id": "transformer_dynamics",
  "success_criteria": ["Name an observable pass condition."],
  "suggested_read_paths": ["Foundation/Rung0_Substrate"],
  "suggested_write_paths": ["Foundation/Rung0_Substrate/NewNode.lean"],
  "summary": "One falsifiable unit of work.",
  "title": "Short title",
  "work_kind": "formal"
}
```

An agent may add a concise proposal from any non-main branch:

```sh
./researchctl backlog add proposal.json \
  --actor <stable-agent-id> \
  --provider fable \
  --json
```

Use `./researchctl backlog check --json` to validate the complete queue and
`./researchctl backlog list --json` to inspect it. A backlog record grants no execution authority,
scientific credit, hypothesis state change, or permission to merge. Canonical adoption remains an
operator/OPS-INTAKE action; conversion into executable work remains an ordinary reviewed WorkSpec.
