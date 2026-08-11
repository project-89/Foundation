# Living Mind command center Phase 3 contract

Status: preregistered software contract. This document grants no scientific,
empirical, theorem, evidence, integration, capability, packet, or rung credit.

## Purpose

Phase 3 closes the gap between a bounded multi-agent worker and a supervised
experiment without turning the model process, Parallax, MCP, or Docker into a
source of scientific authority. Foundation remains the sole court of record.

The deliverable has four separable parts:

1. a registered-run request that exposes no caller-controlled command surface;
2. a trusted, content-addressed Docker supervisor and creditless run receipt;
3. a provider-neutral scheduling projection over the registered work DAG; and
4. a complete generated catalogue of all architecture rungs and adapter slots.

The existing worker submission/referee/adjudication seam remains unchanged.
Run completion must not admit evidence, close a rung, mark an adapter
integrated, or promote any packet.

## Registered command contract

The existing seven MCP tools gain exactly one tool:

```text
registered_run(command_id, idempotency_key)
```

The model cannot supply actor, provider, session, work, claim, execution ID,
authority commit, argv, environment, cwd, image, input path, output path,
resource limit, or timeout. Identity comes only from the private launch
environment. `registered_run` creates or resumes one idempotent execution
request; it never launches a host subprocess itself.

Legacy command records remain context-only. A command is executable only when
it contains a complete `execution` object with:

- class `scientific_creditless`;
- backend `docker_desktop_v1`;
- an immutable `sha256:` image digest, never a tag;
- exact argv with no shell and no `-c`/`--eval` code string;
- fixed cwd, environment, empty stdin, timeout and resource limits;
- a finite list of exact Foundation-relative regular-file input paths; and
- a bounded declared output contract.

The request binds the claim, work record, context receipt, registry, HEAD,
tree, command record and every input Git blob. A dirty tree, stale context,
uncommitted input, source drift, registry drift, expired lease, duplicate
question claim, unknown command, or command outside the work allowlist rejects
before an execution request exists.

## Trusted supervisor contract

The supervisor is installed read-only outside every worker-writable tree and
is authenticated by SHA-256 together with the absolute Docker binary. It may
consume only a canonical Foundation run request. It does not accept replacement
argv, environment, paths, image, limits, or identity on its CLI.

For every accepted request it must:

1. verify the request and current Foundation authority;
2. copy only the committed input blobs into a stopped container;
3. run the immutable image with `--network none`, read-only root filesystem,
   non-root UID, all capabilities dropped, no-new-privileges, fixed limits,
   empty stdin, fixed environment, no host bind mounts, no Docker socket or
   devices, a bounded noexec temporary filesystem, and one isolated output
   volume;
4. enforce timeout and process cleanup;
5. reject output path escapes, symlinks, extra hardlinks, FIFOs, devices,
   sockets, sparse files, undeclared paths and budget violations;
6. inventory and hash stdout, stderr and every output byte;
7. seal the raw run directory and canonical creditless receipt; and
8. remove the container and volume only after the receipt is verified.

The operation journal uses deterministic container and volume names. A crash
may be rolled forward by collecting an exited container or rolled back by
killing and removing the named resources. The same idempotency key with a
different request is an error; the same request returns the same receipt and
never consumes the cohort twice.

The truthful security claim is limited to the reviewed child container and its
declared interfaces. It is not resistance to a hostile host user,
administrator, Docker daemon, kernel, hypervisor, side channel, or compromised
trusted launcher. It does not establish bitwise floating-point portability.

## Receipt and admission boundary

A completed run receipt contains exact authority, identity, command, image,
containment projection, start/end times, exit status, timeout state,
stdout/stderr hashes, output inventory, cleanup result and `credit: false`.
Every failure after child launch also produces a receipt. A containment or
authority preflight failure produces no child run.

The supervisor stores raw bytes in Foundation coordination storage. A separate
trusted publication action may write a compact immutable Foundation event that
binds the receipt. Publication is not evidence admission. A distinct fresh
review must bind the exact committed result before a trusted adjudicator may
append a development-tier evidence record. Independent validation,
integration, rung closure, certificates and Lean promotion remain separate
work items.

## Scheduling boundary

Foundation emits a deterministic scheduler plan from registered work, active
claims, dependencies, conflicts, concurrency groups and resource classes.
Parallax may translate the plan into PTY processes and report execution IDs; it
may not mutate queue state, select scientific outcomes, grant roles, admit
evidence, or promote packets. Provider launch profiles are private coordinator
inputs. Every worker reconstructs context from Foundation and has no inherited
conversation authority.

The plan contains only work IDs, provider class, resource class, priority,
dependency state and a content-addressed context command. It contains no
scientific answer and no host secret.

## Complete map without fake work

The generated inventory gains 72 non-claimable slots:

- `LMRUNG-<rung-id>` for all 54 architecture rungs; and
- `LMADAPTER-<organ-id>` for all 18 organ adapters.

Slots are derived from architecture and mechanism records and are never edited
by hand. Concrete versioned work records target slots and contain actual
protocols, scopes, falsifiers, resources and commands. An empty slot is
`needs_scoping`, never `ready`. Architecture dependency edges are context, not
automatic hard scientific blockers.

The generated status reports slot coverage, concrete linked work, readiness,
resource occupancy and adapter implementation/integration state. Completing a
work item cannot by itself close a rung or mark an adapter integrated.

## Rig integration boundary

Phase 3 builds the integration queue and adapter contract; it does not invent
seventeen scientific mechanisms. Each organ enters the single feature-flagged
rig only from an exact reviewed implementation and must supply deterministic
unit tests, a mechanism-only positive control, load-bearing ablation, truth
severance where applicable, and an integration test with its declared
neighbours. Until then its adapter remains visibly no-op and its slot remains
open.

## Acceptance tests

The implementation is not complete until tests prove all of the following:

- the MCP surface equals its versioned static manifest and exposes no identity
  or command-construction arguments (the Phase 3 surface was eight tools; later
  reviewed extensions are governed by the current doorway and manifest);
- malformed, stale, dirty, unauthorized and non-idempotent run requests fail;
- an adversarial container cannot write Foundation or `/etc`, read a host
  sentinel, use DNS/TCP, exceed limits, or publish undeclared output;
- only `/output` is writable and accepted output is byte-inventoried;
- timeout, fork, output-flood and crash recovery leave no live child;
- receipts are tamper-evident and grant zero credit;
- the generated slots exactly partition 54 rungs and 18 organs;
- prose words such as PASS, FATAL or VOID cannot change slot readiness;
- the scheduler never exceeds dependency, conflict or resource limits; and
- current baseline remains explicit: BODY wired but not integrated, seventeen
  adapters no-op, and no architecture rung closed by this infrastructure.

Only a fresh adversarial software review of the exact built candidate may
authorize registration of the first real scientific command.
