# RR03-B4 frozen-language / changing-memory development pilot

Read CONTRACT.md and IMPLEMENTATION_BOUNDARIES.md first. They precede the
implementation and fix the question, controls, costs and evidence limits.
The source is unqualified until the separately registered source-only test and
independent software review/Decision succeed. No model or pilot run has occurred
merely because these files exist.

The corpus contains four small assignment-twin lineages: 22 observations,
eight queries and one 12-slot mission each. The model sees only the current
message, public schema and time. It greedily emits a compact operation; it
does not receive evaluator answers, arm identity, old context or future events.
The 124 shared interpretations are charged once. The model is then checked
for unchanged parameters and closed before memory execution begins.

The six main memory arms, grammar-KV, oracle-KV, no-write-bank, reset-bank and
mismatched-bank each execute their own chronological stream. Every memory
operation uses the unchanged accepted B2 fresh-process Client. The reset and
mismatched conditions incur their actual calls, writes, reads and runtime.
Complete corpus denominator: 1,364 arm/input opportunities, including 352
queries and 44 missions / 528 planned action slots. Failed/missing input or
mission tails cannot shrink those denominators.

Source-only qualification (no model load, sampled learner, pilot run or Lean):

```text
python -m unittest experiments.lm_core.substrate_hybrid.rr03_b4_transformer_pilot_v1.test_source -v
```

The command above is to be frozen in a registered engineering Work before its
one execution. Tests use planted JSON, a fake tokenizer/client, static corpus
census, deterministic evaluator-world feasibility and malformed accounting.
They do not establish actual model quality or memory performance.

Pilot entry point, only after accepted source and separate registration:

```text
python -m experiments.lm_core.substrate_hybrid.rr03_b4_transformer_pilot_v1.runner --inputs-sha256 FROZEN_CENSUS_HASH
```

Output is exclusive artifacts/pilot_v1 under this directory. The native runner
must freeze source/helper/model/runtime/dependency identities and the full
input hash before launch; direct ad-hoc runs, provisioning and retries are not
permitted. All checkpoints, raw responses, audits, model tokens, opportunities,
scores and action traces are paid evidence. B2 raw transport is captured into
bounded payload logs, retaining byte spans per call, rather than duplicated
into the native diagnostic stream. Original per-worker supervision is unchanged.

summary.json includes all arms, missing rows, language errors, coverage,
answerable accuracy, unknown abstention, stale/collateral errors, historical
recall, mission success and fixed-slot fractions, plus measured memory costs.
accounting.json and manifest.json distinguish a completed unadjudicated pilot
from a preserved failure prefix. Full acceptance requires independent saved
result inspection and a distinct Decision. Never read complete census as proof
of positive learning, superiority, real-time performance or infinite capacity.

The grammar comparator covers these declared surface forms compositionally.
It may tie or beat the transformer. That outcome would mean this development
pilot does not establish transformer necessity; do not weaken the comparator or
silently redesign the language after observing the result.
