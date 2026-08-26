# Software Review — NURSERY_CUE_ASSOCIATION_FRONTIER_V1_SCIENTIFIC_001

Verdict: **PASS**

Review kind: `software`  
Work: `lmw2-6873a115814c6658c318b59dcc341031`  
WorkSpec: `8c04b2b14a502f83655eab58966d942bf37aac208792d34498c91ef7cdc1f69f`  
Candidate: `324b32a3a59860eb9e52abb6620ec56ee8f4e8a89948d76d4c0563249b997a67`  
Closed producer tip: `78355ad75204735cd0520692053e9da5fb279498`

## Finding

The static software boundary is fit for one later governed execution. The
readiness Candidate is an exact fail-closed builder-custody scar, not a
scientific result: the registered command exited `2`, wrote no stdout, and
wrote exactly these 87 bytes including the terminal newline:

`INVALID_ASSAY: governed scientific execution requires packet-assigned executor custody\n`

Their SHA-256 is
`1de403327fc8db433d02807f7d52bf749701e74aa8e541f3c8efa63f94ae6bd7`.
That identity and the empty-stdout digest
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
agree across the immutable runtime receipt, the focused operational receipt,
and the Candidate.

The refusal is the intended boundary. Readiness ran as producer
`codex-retention-builder-v1-4`, session
`20260826T215256Z-codex-retention-builder-v1-4-8a25448c`, with runtime role
`builder`. The runner accepts governed execution only when the one active
protocol Work is assigned to packet executor `foundation-ci`. No exception,
timeout, truncation, lifecycle error, or dirty terminal state obscures that
refusal.

## No premature science

The runner checks governed output and claim path identity and then calls
`require_governed_executor_custody()`. Only after that call succeeds does it
invoke `scientific_seed_values(executor_custody=True)`. Numeric scientific seed
conversion, RNG construction, perturbation generation, association training,
dynamics, output resolution, corpus creation, and lease issuance all occur
after the custody gate.

Because readiness stopped at that gate, it did not convert the frozen textual
seed cohort, instantiate scientific RNG, enter dynamics, create or inspect the
governed result corpus, or create or inspect the governed lease. The diff from
authority `595fb5cc927f6b221b5cd572cdd5eef6974780c9` through closed producer tip
contains only the focused receipt, the Candidate object, and the handoff event.
There is no result, lease, source, seed, or scientific RunReceipt path.

Candidate commit `418b3d8452bc253617e3bacdbad2693a4c0a81c3`, tree
`0382eab2fc3d0297fb3e5473dd205751f8d2456b`, is a direct child of that exact
clean authority. It changes only the 1,942-byte focused receipt with SHA-256
`4f9ad3ed69acb53b6e8f357a369ed15139641bcef1196fed94fa1383d5ee087b`.
The runtime receipt records `execution_mode=candidate_readiness`,
`credit=false`, stopped activity, clean handoff, empty Git status, and no
retry override.

## Executor and runtime isolation

The runtime separates the two modes in code. A scientific Candidate-producing
run must explicitly be `--readiness-candidate` and uses builder custody. A real
scientific run must use a pre-existing Candidate, disable Candidate sealing,
and uses executor custody. Scientific `--allow-new-attempt` is rejected both by
the coordinator and executor, so a main advance cannot turn the command into a
retry. The exact environment digest
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`
is checked before launch.

Each invocation receives a new isolated linked worktree and branch, a bounded
environment, a session scoped to the three registered write roots, one active
Work record, bounded stdout/stderr drains, and terminal activity-stop and
handoff handling. The real executor must therefore be distinct in actor,
session, and role from Candidate producer custody before the runner can cross
the seed gate.

## Activated source and publisher authority

All sixteen cue-association source postimages at the readiness authority are
byte-identical to donor commit
`20634f98ac325dda40def7729fd0d4cd65c6eaff`, tree
`d5de9dd1a2e9cba112c33bb6bb8516844cee5327`, inventory
`fee62dc4da794240e47fe227eb7e87f692a62437bbd722ec3b8a1e32fdb4eee2`.
There is no drift from combined source publication
`456806d7b7dcc2cc58d5e36ea64d2738e2320a8a` to readiness authority. The
WorkSpec names the exact COMPLETE combined qualification/activation Decision
`5012743593da55d04d0696c4c116c3d56c09b68378ae17a29886278df749691a`.

The direct cue-association publisher adapter pins and checks the exact settled
V2 result Decision
`ef3c72ff7203bb33c0c1da9445c32099341b7e48995a04d28e54fa63457680ec`,
publisher-source Decision
`33db6f6ae606f7b4d4d04a3c49baaf90fcd93d2845b1b85bbd0f9716c1ebf5bc`,
and publisher-activation Decision
`5ef6a3064b034bd6a81d288eed22221fd6607ba8a754dfe53c99cfa1852edc96`.
Each object exists with its exact WorkSpec identity and `complete`
disposition. Generic authority-snapshot validation additionally requires the
exact combined cue-source Decision, so the adapter cannot omit or substitute
that fourth dependency.

## Publisher containment

Publication is unavailable until the Work projects `execution_ready` with
independent PASS contract, preregistration, and software Reviews. The publisher
then requires a scientific WorkSpec, the pre-existing Candidate, immutable
RunReceipt controls, a separate executor, and no earlier RunReceipt replay. It
authenticates the Candidate and every dependency object byte-for-byte at the
executor authority commit and verifies isolated linked-worktree custody.

The protocol adapter is direct, not a generic fallback. It authenticates the
cue runner, model, validator, and imported V2 modules against the authority
commit; loads the validator in an authority-first isolated module namespace;
checks module and NumPy identity; and pins the exact command, cwd, protocol,
rung-0 claim ceiling, preregistration, three write roots, lease shape, four-file
corpus, 5,000,000-byte ceiling, terminal-token vocabulary, completion hashes,
numeric recomputation, and stdout-to-result binding. Publication yields a
credit-false RunReceipt and still requires an independent result Review and
Decision.

## Adversarial disposition and ceiling

- Builder custody masquerading as executor custody: resisted.
- Premature numeric seed conversion, RNG, dynamics, output, or lease access:
  resisted.
- Candidate, command, environment, or runtime-receipt substitution: resisted.
- Activated source or dependency Decision drift: resisted.
- Cross-worktree validator or imported-module substitution: resisted.
- Result replay, unreviewed publication, or false scientific credit: resisted.

No tests, checker, validator, dynamics, RNG, scientific command, publisher, or
Decision was run for this Review; it is an independent static audit of the
sealed lineage and source. There are no punches.

This PASS grants software readiness only. It grants no execution, retry, seed
expenditure, RunReceipt, result, empirical finding, learned cue association,
autonomous recall, basin certificate, capacity, generic NPD, growth, biology,
Nursery, Living Mind, architecture, safety, or capability credit.
