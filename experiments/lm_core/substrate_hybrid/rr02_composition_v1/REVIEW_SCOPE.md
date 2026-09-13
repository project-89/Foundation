# Pre-inference scope clarifications

Coordinator record of the independent read-only PLAN review of commit
`d5cba284` by `sh06_contract_referee`, before any model inference. The reviewer
returned PASS-with-limitations, no material contract blocker. This note is not
a native SOFTWARE Review, source qualification or execution approval.

The frozen prompt, model, census and 32/32 readiness threshold are unchanged.
The following substantive limitations are binding on interpretation:

- Missing one fact sometimes leaves the answer determined. The optimal
  compatible-world ceiling is 48/64 for the partial-unknown diagnostic, not
  64/64. Both-unknown outputs are bounded by 24/32. These are analytic
  information ceilings, not targets fitted to model scores.
- Complement and order consistency follow from all 32 complete facts being
  answered correctly. They are sanity checks, not independent evidence.
- A later disjoint learning/tape namespace does not create semantic holdout.
  This pilot exhaustively screens the tiny Boolean composition task. Any later
  learning study must disclose the screening and distinguish fresh memory
  acquisition/revision from generalization to unseen semantic operations.
- Actual model accounting is 72 decisions and 144 continuation forward passes.
  Recorded token IDs and full scores must preserve the exact frozen scoring.
- A pass means forced-choice composition of supplied facts. It says nothing
  about learned associations in this pilot, unrestricted generation, necessity
  of a transformer, or advantage over the strong symbolic bypass.

The later independent SOFTWARE/results review must authenticate actual source
and output. A negative readiness table remains negative; no model, prompt,
operation, threshold, favorable-subset or inference retry is licensed by review.
