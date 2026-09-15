# Prospective B4 implementation boundaries

These details are frozen before the memory experiment runner exists or any
source qualification, model inference or learner sampling. They implement the
existing CONTRACT.md; no arm, input, selection allowance or metric is removed.

The model phase parses all 124 independent current inputs and closes with a
parameter digest and group-quiescence check before any memory subprocess runs.
It is therefore not concurrently resident with memory workers. The same
ordered parsed commands are subsequently delivered to each main memory and
causal control. This is a batch-run development experiment with chronological
external memory updates, not a demonstrated real-time latency architecture.
Model phase time remains inside the shared 14,400-second budget. Before any
inherited 60-second memory operation, require at least 60 seconds remaining;
check the shared budget before and after the call. Parent-only sampled RSS plus
the inherited memory supervisor's parent/group measurement is conservative
against the 32-GiB total limit while the model is absent. Do not report that as
instantaneous OS containment.

All six main arms and the grammar-KV, oracle-KV and no-writes-bank conditions
receive their own actual chronological observation/query/mission stream.
Reset-bank and mismatched-history-bank are also independent replayed streams,
with their own fresh memory subprocesses, charges and 22 observation
opportunities. No training costs are imputed from a donated checkpoint.

For reset-bank, keep its trained checkpoint and clone it before each scored
query or mission invocation. The clone is reset by an actual fresh subprocess,
then queried. During its mission, reset again before every goal operation;
feedback is still executed and charged, then erased by the next reset. A reset
must not accidentally erase the training stream used at later scoring times.

For mismatched history, train one bank stream per lineage on the assignment
twin's transformer-parsed observations, retaining the same target schema and
clock. Both twins share public names and topology but differ in event values.
At scored questions and mission use the target lineage's parsed request.
No evaluator value or inferred correct label is substituted into either
stream. The actual mismatched training is charged, not counted as free reuse.

Gold world events are ingested independently of all parser/memory success;
invalid parsed observations are logged as failed opportunities, never silently
rescued. A well-formed wrong-operation output is an item error and is not
executed as a different operation. Wrong well-typed location/reference values
inside an observation do propagate through the learner. A syntactically valid
but wrong delivery goal executes with its own parsed item/recipient; it cannot
earn success for the requested gold mission. The complete expected identity
census is fixed outside the self-supplied action log. Mission failure or zero
steps retains all 12 planned slots.

All policy details above are source-visible before execution and will receive
the ordinary source-only qualification and independent software scrutiny.
No pass, transformer necessity, memory superiority or infinite-learning claim
is asserted here.
