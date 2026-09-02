# Phase49 local fixed-budget cylinder qualification V1 — blocked Decision

Disposition: **blocked**

This Decision blocks only generation-0 Work
`lmw2-da3a1bc2ab802ea89797308e2ce39547`, bound to:

- WorkSpec `cee364b1ef333b4acfb741ee879e8c1ba1f057764cc76d92e698e3cac1ab2dbb`;
- Candidate `e5fd9484a9584816cf0adb679fdf784f9770c6064c72defb3c2d9e92cf050ebe`;
- FATAL software Review
  `9fe68cd19b17193eacdb41659eab525da476ed2299a310b274bb8f7825b135a8`;
- Review report SHA-256
  `b74d849ac3924264303ec82573da79990c0e7aa6a1df61a3000f3b82b57e8fb9`.

There is no RunReceipt. A blocked Decision has no integration commit or tree.
This Work grants no credit and authorizes no retry.

## Causal closure and independence

At exact authority commit `31f877351c834458ae5fd2c95778da18f34f0082` /
tree `cf959e5b1fd61bae3d48971286aaad91a4ac904a`, the Work projection is
clean and `decision_pending`, with sole blocker `fatal_review:software` and
next role/action `decision_maker` / `publish_decision`. Its launch context
names the exact Candidate, no Decision, and an empty RunReceipt list.

This Decision consumes exactly the sorted local causal set:

1. `9fe68cd19b17193eacdb41659eab525da476ed2299a310b274bb8f7825b135a8`
2. `cee364b1ef333b4acfb741ee879e8c1ba1f057764cc76d92e698e3cac1ab2dbb`
3. `e5fd9484a9584816cf0adb679fdf784f9770c6064c72defb3c2d9e92cf050ebe`

The independent decision maker `fresh-lm-core-evidence-adjudicator` is
distinct in actor and session from:

- author `codex-retention-sensitivity-v12-author` /
  `20260902T172310Z-codex-retention-sensitivity-v12-author-c12abb0c`;
- producer `codex-retention-builder-v1-4` /
  `20260902T174022Z-codex-retention-builder-v1-4-099e24e2`;
- reviewer `fresh-lm-core-software-referee` /
  `20260902T175516Z-fresh-lm-core-software-referee-0604e1df`.

The packet assigns this actor the adjudicator role. The WorkSpec permits the
Decision-maker role and its producer/decision-maker and
software-reviewer/decision-maker separations are satisfied.

## Immutable failure and retained build fact

Candidate commit `81e85f3a006a0654acbbc8354f7165dce8aa723c` / tree
`576942c040899852b3e34d9857abefb7e117cb2d` is the sole-parent child of
clean authority `232db51d415da8a0d86ddd29b7eb21e50efe5d20` / tree
`1e8ce5e1cd310da6cf487e920aaa66a112541a39`. It adds exactly the frozen
61,845-byte Lean source and its 37,990-byte failed operational receipt.

The one execution recorded `passed=false`, `command_outcome=failed`, and exit
code 1. Stdout is empty. The 732-byte stderr, SHA-256
`a7e07750bac03fe6d0b737bd607207053408fee5d8d78a5a3652cad4189da22d`,
ends with `(interpreter) unknown declaration 'main'`.

The dynamic audit source declared `main` inside namespace
`Phase49DynamicMetaProbe`; the exact `lean --run` invocation required a root
`main`. It therefore failed before the success sentinel and result JSON. No
dynamic 153-constant census, 128-theorem classification, `collectAxioms`
result, zero-forbidden-axiom result, or exact axiom-union result exists.

One narrow positive fact survives: the focused target-build subprocess returned
zero in this execution, because the checked runner advanced past it to the
later dynamic-audit subprocess. Its captured stream identities were never
emitted. That build-return fact is evidence, not formal qualification and not a
replacement for the missing dynamic gate.

Any external `c9fd...` harness repair is outside this V1 WorkSpec, Candidate,
receipt, and Review closure. It is not V1 evidence and cannot retroactively
repair, retry, or qualify this immutable attempt.

## Denial and retained scope

The Decision narrows both read and write scope to the immutable V1 receipt
directory:

`experiments/lm_core/reconciliation/v2_receipts/lmw2-da3a1bc2ab802ea89797308e2ce39547`

It records exactly one `deny` effect for claim
`local-fixed-budget-cylinder-compatibility-qualification-only-v1`.

The source and successful target-build fact remain preserved. The Work earns no
formal source qualification, dynamic constant or theorem census, axiom-basis or
forbidden-axiom conclusion, source activation, NodeMeta, umbrella, registry,
integration, theorem, selector, generator, projectivity, process, convergence,
infinite-volume, thermodynamic-limit, scientific, empirical, capability,
safety, Living Mind, Phase50, Phase51, or architecture-rung credit. It grants no
retry, repair, correction, supersession, new execution, or integration
authority.

No Lean, Lake, target build, dynamic audit, or scientific command was invoked
during this adjudication. No source, Candidate, receipt, Review, WorkSpec,
packet, generated view, formal map, or main branch was changed.
