# Registration packet preflight source qualification Decision

## Disposition

**COMPLETE**, bounded to claim
`registration-packet-preflight-exact-source-qualification-only-v1` at Rung 0.

The sealed Candidate and the independent PASS software Review support inert source
qualification of exact donor commit
`6bc25604b0c4ac16494f489306b43a088c6dcb17`, tree
`b751fddeb6238991bfc973763341c3adcebf0079`, from sole parent
`29f5995d4d3df44180ec8d7df71efa72aa4e8abc`, tree
`85bc276f645543fdf72e318e07dadc819c168652`. The donor changes exactly seven existing
paths, with compact preimage/postimage inventory SHA-256
`8066b2938b0a5b1556c9f7f68c3df3310f4e832cc68b8f1efd6663cb9b5be7ee`:

- `experiments/lm_core/RESEARCH_RUNTIME.md`
- `experiments/lm_core/command_center/hermes_adapter.py`
- `experiments/lm_core/command_center/research_runtime.py`
- `experiments/lm_core/tests/test_research_runtime.py`
- `experiments/lm_core/tests/test_work_objects.py`
- `foundationctl`
- `tests/test_foundationctl.py`

This Decision qualifies those exact source bytes only. It does not import, activate,
integrate, or cut over the donor.

## Evidence closure

- WorkSpec `317a171276b912cee8da9b3f96195cd2fe4cb12689c51a467c5f47e4ad0da859`,
  Candidate `e5c132b8b58597fb5a564a23b014625f6d0bd31c1241afa3e32aa67a2de7101d`,
  and sole PASS software Review
  `142a155b5e80a937af8ebea3d616e13908a390c0c9262d06881879b2d858405a`
  form the exact causal closure.
- The Candidate binds content commit
  `b9447a021a115d714498d2819bc5bdc959a3a0d3`, tree
  `0821bbce995977281d5ddd6e4ff9d9a245ecfd9a`, and exactly one added operational
  receipt. It contains no canonical source postimage.
- The receipt is 8,598 bytes, SHA-256
  `42ee203e09e0ea66ef46d37d12a1539535c23f330490b5bf660fbd5ab32b6bcf`.
  It records exit zero, 1,388-byte stdout with SHA-256
  `b2a01c564f651b8f8a1255600d792f7c901bc44f92fd9c2f69bed0a7e434408c`,
  and empty stderr. The retained output reports PASS for 62 invocations / 61 unique
  tests in 11.7462 seconds inside the registered 285-second internal wall and
  360-second operator ceiling.
- The independent Review report is 5,855 bytes, SHA-256
  `d19ea7437facd893e311ef37e21e962f303058390bf1a2b2c470f7289d67d36b`.
  All six declared attacks resisted with no punches.
- Review custody closes at commit
  `2d65cbe47d707c55bea38c5adaeaa510e7cf1177`, tree
  `226f739520836be2bc909ed784ce80b296917303`, and fast-forwarded cleanly to
  canonical main.

No test, broad validator, source import, activation, scientific command, or experiment
was run for this Decision. The adjudication consumes only the sealed evidence.

## Preserved scars and limitation

The research-runtime module remains a recorded 29/31 result with two pre-existing
duplicate-WorkSpec errors for Work `lmw2-12d0e8d8c2ab891ae2ce4e939562aa3b`.
The broad `tests/test_foundationctl.py` run remains a 600-second timeout with exit 124
and no terminal summary. Neither is laundered into a pass; both remain explicit,
non-gating limitations of this narrow claim.

The Review's readiness-role parity limitation is carried forward unchanged. Publication
checks the WorkSpec's ordinary launch role, while a future scientific
`--readiness-candidate` route uses the builder plus a derived Candidate namespace. Under
future exact per-role packet scopes, registration could therefore succeed while that
optional route correctly fails closed at launch. Before activation is treated as complete,
a separate activation-aware Work or follow-up repair must test combined scientific-readiness
publication and explicitly decide whether registration must prove both routes leaseable.

## Hard ceiling

This grants no active runtime behavior, policy or packet-authority change, retry of science,
scientific seed, result, theorem, formal claim, empirical claim, safety claim, Nursery or
Living Mind capability, architecture-rung credit, or general correctness of the broad test
surface. Exact seven-path activation requires a later distinct Foundation Work, independent
Review, and Decision consuming this Decision.

## Independence

Decision maker `fresh-lm-core-evidence-adjudicator`, session
`20260826T070827Z-fresh-lm-core-evidence-adjudicator-19354500`, is distinct from this
Work's author, Candidate producer, and software reviewer actors and sessions. No correction
or supersession edge is introduced.
