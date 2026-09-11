# Independent corrected source recheck

Root transcription of the `sh06_contract_referee` response, not a native Review
or referee-owned commit. Candidate:
`b1fa92248f26c005c612520c238c6926469ff408`.

**PASS with specific limitations, static source stage only.** The initial FATAL
is corrected: `decide` checks frozen state before inference and before returning
results. Scoring and the tie rule are unchanged. Mock tests attack both
boundaries. The six-field Control projection is explicitly distinguished from
complete Lean Control identity; the initial failure is preserved.

Remaining limitations from the reviewer:

- Weight/buffer mocks substitute a digest and test enforcement wiring, not actual
  tensor hashing.
- Boundary checks detect persistent changes, not transient mutation/restoration
  or changes to the tokenizer/configuration.
- The Control projection needs an explicit embedding and reachable-state
  translation qualification.
- No tests were executed by the reviewer. Actual model compatibility, Lean/Python
  equivalence, learning and scientific readiness remain unestablished.

The reviewer allowed the single documented development-only unittest invocation
under its 60-second/1-MiB limits, without retry, model loading, Lean invocation or
experimental sampling. This closes the allocated static correction/recheck, not
SH06, scientific acceptance, or a native engineering qualification.

Additional root scope note: the implemented digest uses `state_dict`, so the
future model qualification must inspect nonpersistent buffers and all relevant
configuration/tokenizer state as well. It must not inflate the present mock
checks into a whole-runtime immutability certificate. The science gate remains
closed while these implementation qualifications are missing.
