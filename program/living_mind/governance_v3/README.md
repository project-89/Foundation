# Governance v3 — transactional Work closures (Phase 1)

Governance v3 collapses Candidate → Review → Decision into one signed,
per-Work closure. The unit of authority is one canonical file:

`program/living_mind/governance_v3/works/<work-id>.json`

`governancectl close` constructs every field, computes the evidence digests,
issues the capability commitment, signs the same core with distinct Ed25519
role keys, validates the finished manifest, and publishes it with one atomic
file replacement. There is no input-object JSON and no digest argument. A
caller can name facts and key paths; it cannot carve the seal.

The file is also its Work index. Routine validation opens only the requested
Work path. It does not enumerate Git refs, branches, sessions, event history,
handoffs, reports, or sibling Work objects. Git commits are transport and human
history only: commit identity is absent from the signed core and from the
validity rules.

## Policy lanes

- `engineering`: author + engineering reviewer + decision maker. This is the
  lightweight correction lane.
- `scientific`: author + prereg reviewer + software reviewer + result reviewer
  + decision maker, with `preregistration`, `software_test`, and `result`
  evidence labels and an explicit credit grant/denial.

Every role must have a different actor ID and a different Ed25519 key. Each
signature binds the exact Work, generation, lane, role, actor, and common signed
core. Reports, handoffs, session identifiers, and notes may be attached under
`audit`; they are never opened and never participate in role or lane gates.

## Mechanical closure

Generate one unencrypted Ed25519 SSH key per role (production custody policy is
outside Phase 1), then run one command. For example:

```sh
./governancectl close \
  --lane engineering \
  --title 'Fix deterministic renderer' \
  --summary 'Correct the local ordering defect.' \
  --affected program/render.py \
  --evidence test=artifacts/render-test.txt \
  --signer author=agent-author=/keys/author \
  --signer engineering_reviewer=agent-reviewer=/keys/reviewer \
  --signer decision_maker=agent-decider=/keys/decider \
  --conclusion 'Focused tests pass.' \
  --capability-operation apply \
  --capability-path program/render.py
```

The command prints the generated Work ID, closure digest, and bearer capability
exactly once. The stored closure contains only the bearer-token hash. Updating
an existing Work requires `--work-id` and a compare-and-swap `--expect` equal to
the current closure digest; the generation and predecessor are derived by the
machine.

`governancectl capability-preflight` checks the token, operation, and requested
paths without writing anything. Phase 1 deliberately has no consumption API.
The execution broker added in Phase 2 will reserve and spend at process entry,
after preflight succeeds.

## Security boundary

This phase authenticates role separation, content, and transaction atomicity.
It does not yet provide an institution-wide actor-to-key trust registry or an
execution broker. Supplying all private keys to one process is suitable for
bringing construction under mechanical control, but it is not OS-level custody
separation. Activation should wait for the broker and production key custody.
