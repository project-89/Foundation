# Pre-execution scheduling correction

The first registration used `resource_class: experiment`, following the example
manifest. The current scheduler has no capacity entry for that spelling and
refused planning with `unknown_capacity_class`. This was an author metadata
mistake, not a model failure. The scheduler was not bypassed or modified.

Preserve original Work `lmw2-c66381988ba54ce0a288c13d1fd34cdd`, Spec
`e6be0e9adc925f9338c56f879bce5f0a2bf0f82df5a05f0f9278539b0cb389bc`, and its
immutable manifest. It is operationally withdrawn before any execution,
Candidate, unit test, model load or result. No experimental attempt was spent.

`dispatch_manifest.json` differs from the original `manifest.json` in exactly
one field: scheduling.resource_class is `experiment_heavy`, the existing
single-lane capacity used by the preceding actual transformer experiment.
No class limits or concurrency policy change. This produces a new immutable
manifest identity solely to correct admission metadata; it does not reset
an executed attempt, scientific failure or review budget.

All 15 source pins and the source-lock hash remain exact; command bytes,
model/runtime, prompt, fixture count, 72 queries, 32/32 gate, 144 forwards,
resource ceilings, controls and claim ceiling are unchanged. There is still
only one authorized model invocation across this registration pair. The old
Work must remain withdrawn and must never execute. No full learning run is
authorized by either manifest. Later review must preserve this refusal and
verify the one-field equality before interpreting the saved instrument.
