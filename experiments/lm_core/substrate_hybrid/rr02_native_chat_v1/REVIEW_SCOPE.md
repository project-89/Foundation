# Pre-inference implementation and review scope

PLAN was committed alone at `34105ede1b97b4962099398e28113a59fc440c36`.
Independent read-only preparation by `sh06_contract_referee` found no contract
blocker and confirmed the wrapper against the locked tokenizer configuration.
That reviewer also reviewed the prior failed plain-prompt instrument; this
shared context is disclosed. The reviewer did not author this implementation,
execute a model or grant execution/source qualification. One actual native
SOFTWARE/results review remains required after the newly registered command.

The reviewer emphasized four binding limits: the intervention changes the whole
wrapper including system content; unequal suffix lengths and unnormalized
likelihood remain unchanged; semantic normalization may replace only the copied
prompt field; and this is the program's second, post-failure configuration,
not an untouched holdout. These are already in the frozen PLAN; no amendment
to model inputs, scoring or gate was made in response.

Implementation uses the previous immutable protocol for user content/suffixes
and the previous immutable evaluator for truth, census, scoring and summaries.
The native validator first checks every full rendered wrapper, then constructs
new row dictionaries with plain prompts solely to reuse semantic validation.
Native rows, token IDs, scores and actions remain in the saved actual result.
No old globals or files are changed. This adapter is not a historical rescore.

Seventeen non-model unit tests are frozen for the single command: thirteen
correspond to the previous census/ruler/schema fixtures (the prompt fixture is
updated to the frozen native rendering), and four cover template/token rendering
agreement, template drift, render/token disagreement and immutable normalization.
The fake tokenizer tests structure only. Each real query independently compares
actual locked-template rendering and native tokenization before its two forwards.
No fixture proves actual logits or provides an independent model replication.

Execution remains one local model load, 72 decisions and 144 forwards accounted
by the fixed source loop, not a runtime forward hook. Parameter/buffer hashes
are checked around the whole batch, not every forward. The received row validator
does not independently reload the tokenizer; it checks strict inventories and
the worker's rendering/tokenization agreement. Source/runtime authentication,
sampled RSS and process custody retain their existing cooperative trust limits.

The terminal reviewer and adjudicator must preserve a full negative table if
it occurs. No subsequent source modification, new suffix, model, prompt variant
or retry is authorized by a completed model failure. A passing command still
grants no learning/scientific capability or full-study launch authority.
