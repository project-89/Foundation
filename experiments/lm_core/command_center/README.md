# Foundation command center MVP

> **Specialist / low-level reference.** Ordinary experiment agents should use
> [`../RESEARCH_AGENT_GUIDE.md`](../RESEARCH_AGENT_GUIDE.md) and `researchctl`.
> This document preserves the legacy MCP broker, confinement work, and
> Foundation authority-maintenance boundary. Its older execution freezes do not
> prohibit the current bounded research runtime from running registered toy or
> engineering commands.

This directory is a development control surface, not a scientific result and
not an operating-system sandbox. Foundation remains the court of record.

The MVP has five jobs:

1. resolve one registered work item and its exact authority commit;
2. issue a deterministic context bundle containing the full architecture
   census, focused evidence (including negatives and retractions), formal
   declarations, claims, scopes, stop rules, and allowed commands;
3. permit only one live claim for a `question_key`, on top of an existing
   Foundation session and lease;
4. broker bounded source reads, literal searches, text patches, creditless
   source-bound intake, and sealing of one exact registered-run request while
   keeping child execution outside the worker process; and
5. present the same operations to Codex and Claude through local stdio MCP.

The MCP process receives identity through immutable environment variables. Its
tools never accept actor, provider, packet, session, work-item, or authority
identity from the model:

```text
FOUNDATION_SESSION_ID
FOUNDATION_WORK_ID
FOUNDATION_CONTEXT_SHA256
PARALLAX_EXECUTION_ID
```

One MCP process belongs to one worker. Parallax may schedule processes and PTYs,
but it does not become scientific authority. Durable claims, evidence, reviews,
and promotion still pass through Foundation.

Worker completion means `submitted`, never `complete`. A distinct trusted
review/adjudication action must accept the exact committed submission before a
dependency is satisfied. The v1 MCP surface deliberately exposes neither that
adjudication nor lifecycle promotion.

The first trusted Phase-2 seam is intentionally smaller than a general
scientific runner. A fresh packet-assigned reviewer may bind an existing
`record-referee` event to one exact submitted work item with `--work` and
`--submission-event`. A distinct packet adjudicator may then use
`lm-work-adjudicate` to move only that submission to `complete` after an exact
`PASS`, or to `blocked` after an exact `FATAL`. Completion remains creditless.
The adjudicator may explicitly activate a named paused dependent only when all
of its registered dependencies are complete. Candidate drift, an uncommitted or
stale review, self-review, and submitter/reviewer/adjudicator identity reuse all
fail closed.

These are trusted coordinator CLI operations, not worker MCP tools. Phase 3
added `registered_run(command_id, idempotency_key)`. The intake tool,
`intake_record(proposal, idempotency_key)`, can only append a typed proposal
whose source commit, tree, blob, byte spans, recorder identity, and zero-credit
ceiling are derived by the broker. It creates neither evidence nor work. `registered_run`
can only seal an exact committed execution request; it cannot launch a host
process. The separately installed trusted supervisor consumes that request in
a confined child container and emits a creditless receipt. Result
adjudication, evidence admission, and promotion remain separate reviewed seams.
Scientific request sealing additionally requires a clean symbolic
`refs/heads/main` whose local tip is exactly `HEAD`; hidden
`assume-unchanged`/`skip-worktree` index promises are rejected, and the broker
repeats that check under its coordination lock before publication. Branch-side design,
preregistration, formal-candidate sealing, source inspection, and read-only
validation remain available and grant no execution authority.

The content-addressed coordination-bus pathname check is only an
application-level guardrail for a tool-denied worker. Because that path is
owner-writable, it does not prove broker authorship or resist an arbitrary
same-UID process. Full scientific execution **through this restricted MCP
route** therefore remains frozen until a separately tested OS-enforced worker
boundary exists, in addition to the clean `main` requirement above. Trusted
local toy and engineering execution now uses the separate `researchctl` broker.

The versioned first-generation boundary threat model and pure lifecycle
validator are in
[`EXTERNAL_WORKER_OS_BOUNDARY_V1.md`](EXTERNAL_WORKER_OS_BOUNDARY_V1.md) and
[`external_worker_boundary.py`](external_worker_boundary.py). They compare an
exact-host macOS canary, a preferred near-term Docker worker, and a future
micro-VM; keep provider credentials behind a bounded gateway; require a kernel
peer identity, one live job per UID/epoch, descriptor closure, revocation, and
crash cleanup; and grant no execution or credit. They are design artifacts,
not an installed or passed OS boundary.

The eleven-tool surface also exposes
`formal_candidate_seal(candidate_paths, declarations, idempotency_key)` and
`formal_candidate_check(request_id)`. The first content-binds committed Lean
sources, declarations, authority, checker source, toolchain inputs, argv, and
output bounds. The second retrieves only a request-bound validated receipt or
the explicit `checker_image_not_installed` state. No independently built and
reviewed Lean+Mathlib checker image is installed, so formal execution, theorem
status, credit, and promotion all fail closed. The disabled checker entry point
compiles every selected source to an explicit module-shaped `.olean` in a
temporary sealed tree. It discovers the pinned Lake environment once, invokes
the resolved Lean executable directly with that candidate tree first in the
effective `LEAN_PATH`, and never lets `lake env` reorder the final import path.
A checker-owned nonce command then uses `Lean.findModuleOf?`, `Lean.findOLean`,
and `Lean.collectAxioms` to bind each declaration to one selected module, the
exact physical `.olean`, and a counted allowlisted axiom basis; an unparseable
name fails rather than disappearing. It does not trust a candidate-shadowable
`#print axioms` command. Child diagnostics are streamed under their byte caps,
and the final result bytes are bounded before publication. Real
pinned-toolchain tests cover
multiple selected modules, a transitively imported declaration, a stale
same-named `.olean`, and a candidate that redefines the ordinary axiom-printing
command. These are checker-design tests, not theorem or scientific credit. The
worker never runs the checker.

The optional MCP runtime is a dedicated, hash-locked environment. Worker-side
command execution remains disabled: exact argv was insufficient because
worker-patchable Python could turn a nominally read-only check into arbitrary
code. `registered_run` therefore produces only a canonical request. The
separately installed `trusted_executor.py` revalidates the content-addressed
coordination-bus request, clean symbolic local `main`, registered command, image, inputs,
environment, resource bounds, and output contract before starting a Docker child with no network, a read-only root,
dropped capabilities, a non-root identity, and a quota-backed output volume.
Its raw outputs and receipt are stored outside the worker-writable tree and are
always scientific-credit false.

The executable broker closure is self-hosting-sensitive. Worker patches are
therefore forbidden from changing `foundationctl` or anything under this
directory. Install `trusted_launcher.py` outside every worker-writable tree,
make that installed copy and the MCP runtime read-only, invoke it with Python
`-I`, and bind the exact server, control-plane, and lockfile digests in the
private launch environment. Direct self-hosting changes belong to a trusted
coordinator lane and require a fresh broker restart and review.

Direct file and shell tools must be denied by the agent launcher when strict
command-center mode is enabled. The MCP facade cannot stop a process that still
has ambient filesystem or shell authority.

The Codex example allowlists the exact eleven-tool surface and uses `writes`
approval mode. The MCP server also publishes explicit read/write annotations,
runs its static surface check on every startup, and tells workers the claim-first
and no-credit rules through server instructions. These are client guardrails,
not a replacement for launcher confinement.

An exactly pinned Claude Code binary exposing the reviewed flags can form a
one-shot application-level MCP-only worker with
`--print --bare --tools "" --disable-slash-commands --no-chrome --strict-mcp-config`,
the one generated MCP config, an exact eleven-tool `--allowedTools` list,
`--permission-mode dontAsk`, and no session persistence. Codex CLI currently
has no equivalent built-in tool allowlist; until an external OS boundary is
tested, Codex remains a trusted coordinator, not an unprivileged sweep worker.
`trusted_claude_launcher.py` fixes that exact Claude argv and authenticates the
Claude executable plus the one private MCP config. Install it beside the MCP
launcher in the read-only trusted-launcher directory; Parallax may attach its
PTY and supply one task prompt on standard input, but must not append or
override arguments. Each new execution reconstructs context from Foundation;
no hidden conversation state survives between workers.

The Claude launcher also requires an absolute current-user-owned mode-0700
`FOUNDATION_EXECUTION_FENCE_DIR`. It holds a nonblocking OS file lock derived
from `PARALLAX_EXECUTION_ID` until the one-shot worker exits, so launching the
same private config twice fails before either process receives a prompt. Set
`FOUNDATION_CLAUDE_MODEL` and `FOUNDATION_CLAUDE_EFFORT` explicitly; both are
fixed on the Claude argv rather than inherited from a moving client default.
The private MCP config repeats those exact model/effort values, pins canonical
Git and ripgrep executables by SHA-256, and the MCP launcher forwards only its
fixed environment allowlist. Git global/system configuration is disabled,
ripgrep is always invoked with `--no-config`, and ambient coordination-home,
claim, Git-worktree, and search-configuration overrides are rejected.

Every mutation writes a pre/postimage recovery journal before publication.
Interrupted or incompletely rolled-back operations remain in a recoverable
running state. A trusted coordinator process can inspect them with
`foundationctl lm-operation-list` and deterministically roll them forward or
back using the interrupted operation's recorded session lease identity with
`foundationctl lm-operation-reconcile`; workers receive no reconciliation tool.
The external launcher and operator—not the worker—attest who is exercising that
recorded recovery authority. Recovery is refused once that original lease is
closed or expired, or while another writer overlaps its worktree or paths.

Create the optional MCP runtime from `requirements-mcp.lock`, not the shorter
authoring input file. The lock pins every resolved distribution artifact by
SHA-256. Keep that runtime outside the Foundation authority tree and make it
read-only to worker processes after installation.

Current residual: launch validation binds the interpreter, lockfile, launcher,
server, control plane, Git, and ripgrep bytes, but it does not yet independently
manifest every installed `site-packages` file. The dedicated runtime must be
installed exactly from the hash-locked file and made immutable. Until an
installed-runtime manifest is independently reviewed, this is a deployment
trust assumption rather than a complete transitive runtime attestation.

`client-config.example.toml` is the Codex stdio shape;
`claude-client-config.example.json` is the equivalent Claude project-local
shape. Generate one private launch profile per worker. Do not commit live
session, context, claim, or execution identifiers.

## CLI pilot

```bash
./foundationctl lm-work-list --json
./foundationctl lm-context --work LMWORK-0001 --json
./foundationctl lm-claim \
  --work LMWORK-0001 \
  --session "$FOUNDATION_SESSION_ID" \
  --context-sha256 "$FOUNDATION_CONTEXT_SHA256" \
  --execution-id "$PARALLAX_EXECUTION_ID" \
  --idempotency-key "$PARALLAX_EXECUTION_ID:claim"
```

`lm-intake-record` and the matching MCP tool accept only a narrow proposal;
durable IDs, hashes, identity, authority, status, and credit fields are never
caller inputs. Source spans are half-open byte ranges into one exact committed
UTF-8 Foundation blob:

```json
{
  "source_path": "experiments/lm_core/intake/ONE_PROPOSAL.md",
  "provenance_label": "user_supplied",
  "summary": "A proposal to preserve for later human scoping.",
  "atoms": [{
    "kind": "design_proposal",
    "text": "One bounded proposal atom.",
    "source_spans": [{"byte_start": 0, "byte_end": 42}],
    "mapping_suggestions": {
      "organ_ids": [], "rung_ids": [], "claim_ids": [],
      "formal_declarations": [], "work_ids": []
    },
    "relations": {"duplicate_of": [], "contradicts": []}
  }],
  "supplied_answer_risks": []
}
```

The broker emits `authority=user_supplied_unadjudicated`, `credit=false`,
`action_authorized=false`, and `execution_authorized=false`. A later human
registrar must create separate work before anyone may act on an atom.
The recorder is a durable broker capability of every active Living Mind work
claim, not a privilege of the completed task that implemented it. It may bind
only a committed source already inside that work item's declared read/write
scope. The broker reloads and validates the live intake ledger and its receipts
under the shared lock before deriving the next ID, so two calls from one frozen
worker context append rather than replace one another. Broker registries and
event paths are never admissible as proposal sources.

Legacy registered command profiles remain context-only. An executable command
must carry a complete `registered_science` contract; workers may request it but
cannot alter its image, argv, inputs, environment, limits, or outputs. The
trusted supervisor, its receipts, crash safety, and output inventory are the
execution boundary. Every receipt remains scientific-credit false.

The deterministic scheduler is projection-only:

```bash
./foundationctl lm-schedule --json
```

It reads registered dependencies, conflicts, concurrency groups, and resource
limits and proposes eligible work IDs. It does not create a worker, claim work,
execute a command, or grant credit. Parallax or another orchestrator may consume
that plan, but each worker still enters through `lm-claim` and the exact context
digest, and Foundation remains the sole authority.
