# Foundation command center MVP

This directory is a development control surface, not a scientific result and
not an operating-system sandbox. Foundation remains the court of record.

The MVP has five jobs:

1. resolve one registered work item and its exact authority commit;
2. issue a deterministic context bundle containing the full architecture
   census, focused evidence (including negatives and retractions), formal
   declarations, claims, scopes, stop rules, and allowed commands;
3. permit only one live claim for a `question_key`, on top of an existing
   Foundation session and lease;
4. broker bounded source reads, literal searches, text patches, and registered
   read-only commands; and
5. present the same operations to Codex and Claude through local stdio MCP.

The MCP process receives identity through immutable environment variables. Its
tools never accept actor, provider, packet, session, work-item, or authority
identity from the model:

```text
FOUNDATION_SESSION_ID
FOUNDATION_WORK_ID
FOUNDATION_CONTEXT_SHA256
PARALLAX_EXECUTION_ID
FOUNDATION_PYTHON
```

One MCP process belongs to one worker. Parallax may schedule processes and PTYs,
but it does not become scientific authority. Durable claims, evidence, reviews,
and promotion still pass through Foundation.

The MCP runtime and scientific certificate interpreter are separate bindings.
The former supplies the optional MCP SDK; `FOUNDATION_PYTHON` names the pinned
Foundation certificate interpreter. Registered `{foundation_python}` commands
resolve only to that path, and its exact executable hash enters every receipt.

Direct file and shell tools must be denied by the agent launcher when strict
command-center mode is enabled. The MCP facade cannot stop a process that still
has ambient filesystem or shell authority.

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
  --idempotency-key "$PARALLAX_EXECUTION_ID:claim"
```

Only registered read-only commands are executable in v1. Scientific runners
remain disabled until execution receipts, crash safety, and output publication
receive a separate design and review.
