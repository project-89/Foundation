# RR-03 engineering foundation

See PLAN.md for the proposed serial experiment and boundaries. This directory
contains the first source candidate, not a launched transformer experiment.

- bank.py: finite signed sparse-cue bank using unchanged sampled SH06 primitives.
  Overlap changes real shared coordinates. It has no permission scheduler,
  semantic codec, fact map, RNG, model or gold evaluator. One-hot conformance is
  primitive-level; the old full controller is not refined by this source.
- storage.py: compact bounded update-aware Boolean-atom key-value comparator.
  Oldest-write eviction is explicit and read-only queries preserve checkpoints.
- world.py: evaluator-only versioned fact history and actual-action semantics.
  Its gold reference resolver must never be exposed to memory/model workers.
- metrics.py: exact full-census, cohort-preserving and stopped-tail rulers.
- test_*.py: deterministic planted/adversarial fixtures. They do not generate
  experimental seeds, run a model or measure stochastic learner success.

All checkpoint headers and records count toward persistent bytes. These codecs
demonstrate value restoration only, not actual process restart or crash safety.
The KV address map, substrate cue encoder, full semantic interface, temporal
storage policy, recurrent/retrieval/attention controls, process isolation,
language pilot, Lean qualification and scientific result adapter remain open.

Exact qualification uses the existing registered qualification_transaction
with the three test modules. No automatic run on import and no science CLI is
provided. Independent review and Decision are required before accepted source
placement; a passing fixture suite is engineering evidence only.
