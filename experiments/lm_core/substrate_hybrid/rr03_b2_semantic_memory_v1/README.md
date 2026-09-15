# RR03-B2 semantic memory engineering

This source implements the frozen [contract](CONTRACT.md). Acceptance belongs to
the registered Work's Candidate, independent SOFTWARE Review and Decision, not
this README or a test count. No model has been run by this engineering package.

Generation 0 failed its action ABI and independent SOFTWARE review found
incomplete failure accounting. Its evidence is immutable. The sole prospective
generation-1 repair is specified in [CORRECTION.md](CORRECTION.md); no acceptance
is implied by this source. All memory/sampling rules and original fixtures are
retained, with three focused methods added (114 total including regressions).

The worker accepts exactly a canonical base64 checkpoint and one typed command.
The schema, arm configuration, clocks, keys, knownness, retained versions and
learned values are all inside the charged checkpoint. `Client.call` creates and
reaps a fresh process for every command; its audits stay in the parent and never
return to the learner. Protocol isolation is not hostile process containment.

`schema.py` defines the public language-independent types; `semantics.py` resolves
references against own memory and performs common bounded symbolic planning.
`grammar.py` is a small abstaining language baseline, not a transformer adapter.
`memory.py` implements sampled bank, exact KV, typed lexical retrieval,
associative attention, recurrent delta state and empty memory. `mission_bridge.py`
alone imports the evaluator and executes/replays real B1 action transitions.

Important implementation limits:

- Globally increasing observation time, no late arrivals/ties; relative history
  is resolved before an assignment, not reevaluated later. Current and explicit
  absolute-time queries use distinct bank/recurrent addressing paths.
- Unknown/tombstones, uncertain bits and invalid sampled codes all abstain at
  the value interface; malformed exact record/checkpoint encodings reject.
- The bank retains exact paid key/time indices and B1 knownness. Values still
  require actual sampled read/write; this is not a fully learned index.
- Strong record controls store up to 65535 compact records (uint16 census),
  using actual available bytes and preferentially evicting superseded versions.
  Retrieval is typed lexical matching, not contextual language embeddings.
- Attention uses actual softmax and recurrent state actual online delta updates;
  their fixed engineering settings are not selected performance optima.
- Process audits report persistent and transport bytes, real sample/proposal
  costs, elapsed time, and separately sampled supervisor/worker RSS. Transient
  heap and tapes are not mislabeled persistent memory. PRG audit state is not
  learner state and does not prove independent-law sampling.
- Missions count all planned slots; an attempted abstention advances evaluator
  time while an unexecuted tail does not. Unique step IDs bind each parent
  mission. Feedback is only sensed carried-item position, through a counted
  write. Invocation-start records retain even zero-step failures; protocol
  running/failed/complete status and required feedback acknowledgements are
  separate from physical delivery. A process-interrupted prefix, including
  terminal or final-slot feedback failure, is rejected as completed replay.
  Replay shares the evaluator implementation and trusts initial custody AND
  the outer expected invocation census. It cannot authenticate a wholly omitted
  invocation or forged self-consistent log/acknowledgement.

The three `test_*.py` modules contain planted positives, negative controls,
corruptions and genuine subprocess checks. Run them only under the separately
authorized same-Work generation-1 exact-donor qualification (at most 863 seconds),
alongside all five accepted A/B1 test modules, once. No generation-0 retry or
additional repair is authorized. They establish engineering behavior only, not retention rates,
transformer necessity, comparative memory advantage or infinite learning.

Still separate: sampled overlap/displacement and conditional margin formal
bridges, fresh-law/capacity limitations, whole runtime refinement, then a frozen
development pilot with the provisioned transformer, equal arm-selection budgets
and a full failure census. No scientific corpus or pilot settings are hidden in
this source pass.
