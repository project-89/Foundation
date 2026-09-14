# Implementation clarifications before execution

PLAN-alone2b494ba1 preceded all implementation and every fixture/evaluation
operation. No scientific tape or model call has occurred during authoring.
Read-only independent contract preparation is incorporated into the eventual
native Reviews, not a separate scientific approval or replicated experiment.

The inherited Learner.read allows4/13 only. New memory.Memory explicitly permits
read-only0/2/3/4/13 with live/pending guards and the unchanged _read primitive;
no arithmetic, acquisition or confidence-gate source is changed. This is a
protocol-wrapper extension, not a claim that the old public API allowed it.

At each trajectory boundary, materialize both sampled facts for all four steps
before taking model actions. Scored reads do not change memory. Each actual
model query receives only its own step's pair/instruction/order, never future
reads or answers. The symbolic bypass uses the same treatment step-read pairs
and follows its own reached path even if the model stops. Shared read costs
are counted once under treatment; bypass arithmetic has its own cost. Model
dead tails make no later model call, but precomputed read costs remain counted.
This is a fixed-memory trajectory, not learning while traversing a path.

Replicate fixes both measured-sine offset and fact order. The balanced census
covers both combinations, not an isolated order-effect or offset-effect study.
Actual associative softmax retrieval with addressed replacement may equal lookup
on this tiny task; that is a strong comparator, not trained attention evidence.

Exact checkpoint bytes, new process identity/closure, restored coordinates and
same-tape A readouts are separate records. Coordinator audit logs are retained;
only protocol-permitted current memory crosses the worker restart. No hostile
same-UID isolation or deletion of evaluator history is claimed.
