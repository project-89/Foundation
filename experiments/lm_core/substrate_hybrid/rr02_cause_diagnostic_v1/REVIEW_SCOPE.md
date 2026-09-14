# Cause-diagnostic review scope

This freezes implementation details before registration, fixtures or model
execution. PLAN.md was committed alone at cc7700b11032e06a5cc1e4ddea59ffbf00fcec0b.
The author is codex-retention-sensitivity-v12-author. The independent reviewer
fresh-lm-core-software-referee read the PLAN in a read-only preparation pass;
that is preparation for ONE eventual SOFTWARE/results review, not a separate
contract approval. The reviewer may return FATAL and the distinct adjudicator
decides custody/acceptance only after the published Review. A review that finds
nothing is a FAILED review; findings must be real, not manufactured.

That preparatory pass identified three constraints retained here and in source:

- Finite full/reference disagreement remains diagnostic data, never substituted
  or dropped and never mislabeled as a readiness failure/success.
- Greedy selection is torch.argmax: first/lowest token ID on exact ties. Include
  the EOS ID in saved IDs/text and stop immediately at EOS; otherwise stop after
  exactly eight tokens. Top-five tied-token ordering is diagnostic only and does
  not choose the generated token. Leading word parser is fixed before execution;
  unparsed text remains in every denominator and earns no complement/order credit.
- Only sum-versus-mean uses identical logits with a pure aggregation change.
  Case/tokenization, output boundary, native wrapper and the rule prefix are
  bundled interventions. Multiple contributors and an unresolved remainder are
  legitimate outcomes. No cell is selected as a winner or readiness certificate.

Twenty non-model fixtures are executed only inside the one registered command.
Synthetic rows authenticate finite Boolean accounting and strict schema/negative
cases, not real logits. The fake tokenizer intentionally defaults to a mapping
when tokenize=True, matching the locked Transformers 5.5.0 behavior that the
previous native-chat g0 mock missed; the actual run also checks template,
rendered text and explicitly return_dict=False token equality. The reused
reviewer participated in that earlier missed API issue; disclose this history,
inspect the actual pinned API, and do not describe this as an uninformed fresh
model replication. Source author, producer, reviewer and adjudicator remain
distinct actors; root coordinates, and no reviewer authors source or runs inference.

All 164 contexts, 984 full continuations, 1476 independent prefix token forwards,
164..1312 greedy forwards, 24 forced-choice cells, four greedy cells, 28 copy
records and 88 paired contrasts remain in the output. Margins are true-minus-
false for both aggregations. Parameter digests are batch endpoints. Counters
are source-backed wrapper counts, not an independent profiler. Token/reference
tolerance 1e-4 is frozen. Runtime/process controls are unchanged accepted code.
Joint-text tokenization mismatches are reported without changing the scorer.
Original-context remeasurement and descriptive historical length normalization
are explicitly post-failure development analysis, not a new holdout. All cells
share one model and deterministic task census; no significance claim is made.

Only complete structurally valid data earns diagnostic_complete; this describes
data delivery, not accuracy, readiness, learning, causally necessary transformer
or oscillator advantage. Numerical disagreement may itself identify a problem.
Bad performance and negative copy/generation results are retained. Operational
failure preserves exclusive result/raw partial stream and ends this scope: zero
automatic correction, retry, model replacement, production fix or follow-on run.
One independent SOFTWARE/results Review, a distinct terminal Decision, then exact
closed evidence custody on main; no positive scientific integration identity,
hypothesis state/registry/rung/architecture promotion or Lean/full CI is requested.
