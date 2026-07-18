# Foundation Research Control Plane

The Foundation is the polished, executable record. The parent coherence-lattice
repository is the mine: claims are brought here only after object identification,
verification, honest re-tiering, and dependency placement.

Sessions are disposable workers. This directory, the Lean environment, certs,
frozen artifacts, and git history are the program's durable memory.

## Start here

```bash
./foundationctl check --strict
./foundationctl status
./foundationctl next --lane living_mind
./foundationctl sessions
```

Before a provider writes, it claims a packet and non-overlapping path lease from
its own branch/worktree:

```bash
./foundationctl session-start \
  --actor codex-sol \
  --provider openai \
  --packet OPS-CONTROL-PLANE \
  --role builder \
  --mode write \
  --path program \
  --path foundationctl
```

Every write lease needs one or more explicit `--path` values, and each must be a
concrete narrowing of that packet's committed `write_scope`. Recovery overrides
for a dirty tree or `main` require a written `--recovery-note`; they are visible
in the session record. Every mutation and handoff recomputes committed, staged,
unstaged, untracked, deleted, renamed, and mode-changed paths since the session
base; one out-of-lease path fails the operation. Roles cannot be claimed while
blank and cannot be overridden from the CLI: assign distinct actors in the
packet and commit that decision first. Only one writer may inhabit a worktree.

Claude Code/Fable, Codex, Hermes, and humans use the same CLI. By default the
live bus lives under the Foundation repository's git common directory, so all
Foundation worktrees on this machine see the same leases and inboxes. Set
`FOUNDATION_COORD_HOME` to a shared local path when a harness uses a different
git layout. This bus is coordination state, not scientific evidence.

Send a live message:

```bash
./foundationctl message-send \
  --session SESSION_ID \
  --to codex-sol \
  --subject "builder handoff" \
  --body "Smoke is green; exact commit and artifact hashes follow."

./foundationctl inbox --session SESSION_ID --ack
./foundationctl session-renew --session SESSION_ID --ttl-hours 8
```

Sender identity and packet come from the live session. Malformed bus records
fail leases closed. The bus is still a cooperative local transport, not a
network service: a provider harness must poll `inbox` or install a wakeup adapter
to receive messages automatically.

End a session with a committed, immutable handoff record:

```bash
./foundationctl handoff \
  --session SESSION_ID \
  --status complete \
  --summary "What changed, what did not, and the exact remaining risk" \
  --validation "./foundationctl check --strict" \
  --next-action "Fresh built-rig referee"
```

The handoff becomes a new file under `program/events/`. Commit it with the work.
Live chat is never the only copy of a decision.

## Create a new packet without a bootstrap bypass

Packet creation cannot be authorized by the packet that does not yet exist. Use
an `OPS-CONTROL-PLANE` orchestrator or integrator session and a temporary draft;
do not hand-author an initial history row or decision event.

```bash
./foundationctl session-start \
  --actor codex-sol \
  --provider openai \
  --packet OPS-CONTROL-PLANE \
  --role integrator \
  --mode write \
  --path program/packet_drafts/LM-EXAMPLE.json \
  --path program/packets/LM-EXAMPLE.json \
  --path program/events

# Write the JSON candidate under program/packet_drafts/. Its `history` must be
# absent or empty, its stage must be `scout` or `proposed`, and its write_scope
# must cover program/packets/LM-EXAMPLE.json.
./foundationctl packet-create \
  --session SESSION_ID \
  --spec program/packet_drafts/LM-EXAMPLE.json \
  --reason "Why this new object needs its own lifecycle"
```

`packet-create` reads the candidate once under the coordination lock,
prospectively validates the complete packet plus its content-addressed
`packet-created` decision, and creates both durable paths without overwrite.
The decision binds the canonical candidate hash, exact initial history row,
authorizing OPS session, OPS role, and the historical OPS role assignment at
the authorization commit. Commit the packet and event together before any
role-specific packet session is started; split introducing commits are rejected.
Creation timestamps never manufacture legacy status: the only older exceptions
are exact hashes pinned in both `foundationctl` and `program/policy.json`. If a
hard process stop strands the event before the packet create, the same original
OPS session can repeat the exact command: only an uncommitted event matching the
same candidate, stage, reason, actor, role, branch, unchanged HEAD, and original
lease window is resumed. An expired exact-match session is reactivated for one
recorded hour only after rejecting active worktree/scope collisions, keeping the
birth protected through commit and handoff. CI therefore checks out full Git
history so introducing blobs, direct parents, historical role assignments, and
tombstones remain reconstructible.

## Mining the parent corpus

Do not copy a polished-sounding parent claim and erase its history. After a
source has been re-read, re-tiered, and turned into a Foundation carrier, record
the provenance edge:

```bash
./foundationctl record-import \
  --packet FND-LEAN-MIND-BRIDGES \
  --session SESSION_ID \
  --source research_registry/theorem_registry.yaml \
  --destination Foundation/Rung0_Substrate/ImportedClaim.lean \
  --claim LM-BODY-RECIPROCAL \
  --transformation "Re-identified the object; split theorem from empirical premise; proved the finite case"
```

This does not copy files. It hashes the parent source and polished destination,
records repository identity, parent commit, git-root-relative path, HEAD blob,
worktree bytes and dirty/tracked state, and writes a content-addressed artifact
event. A dirty or untracked source is refused unless `--source-snapshot` points
to an exact archived copy inside Foundation. Foundation files cannot be
self-imported as parent evidence. Parent paths resolve through the canonical
nested repository, so receipts remain stable in external linked worktrees.

## Three graphs, no duplicated truth

- `generated/registry.yaml` is generated from compiled Lean `NodeMeta` values.
  It alone decides which formal declarations are kernel-certified.
- `program/claims/*.json` records exact scientific claims, their objects,
  assumptions, evidence, falsifiers, and links to existing Lean declarations.
- `program/packets/*.json` records work lifecycle, ownership, prereg/build/fire
  state, role separation, artifacts, and the next legal transition.

Claims may reference proof nodes; they do not restate whether those nodes compile.
Packets may reference claims; they do not promote them. Promotion remains a
separate adjudicated action.

Claim `formalization.certs` are CI-executed carriers that may support a claim or
a preregistered machine-certificate closure. `formalization.instrument_regressions`
are separately typed CI checks for ruler/checker behavior; they cannot satisfy a
claim certificate, numeric/empirical status, or architecture rung closure. The
validator rejects placing the same path in both fields.

`program/architecture/living_mind.json` is the machine-readable organ/dependency
map. `./foundationctl render` generates compact human views in `generated/`.

## Required empirical lifecycle

```text
SCOUT -> PROPOSED -> REFEREE -> FROZEN -> BUILD -> BUILT-RIG REFEREE
      -> READY -> FIRE -> ADJUDICATE -> {COMPLETE | VOID | REFUTED}
```

A failed referee returns the packet to `referee_blocked`; a failed feasibility
gate lands `void`. Neither is silently rerolled. Author/referee,
builder/built-rig-referee, and executor/adjudicator must be different actors.
Fresh context is procedural separation, not independent replication.

The latest applicable review dominates older reviews, including when it is
FATAL. A promoting review names the exact unchanged candidate commit and every
content-addressed artifact receipt it inspected. The worktree may differ from
that commit only at the referee report and session-owned event files. A
`PASS-WITH-PUNCHES` cannot promote until receipts whose artifact kind is exactly
`punch-closure` are attached. Record the review and its transition against one
candidate tree, then commit them together.

Every durable mutation (`record-artifact`, `record-import`, `record-referee`,
`transition`, and `handoff`) is session-bound. The command verifies the active
session's packet, assigned role, worktree, branch and lease. Stage changes are
content-addressed transition events. Freeze requires a hashed prereg/design
artifact and review-bound receipt; ready-to-fire requires a verified rig or
software artifact and review-bound receipt; running requires a verified
execution/provenance manifest; terminal outcomes require a verified verdict
plus adjudication. Prerequisites name acceptable predecessor outcomes
explicitly—for example `void`, not a generic terminal bucket. Pre-control-plane
history, artifacts, and events live in an exact hash allowlist; timestamps
cannot create new legacy records, and every non-legacy event needs a session at
any timestamp. Lifecycle artifacts use explicit `gate_role` values
(`freeze_candidate`, `built_candidate`, `execution_manifest`, or `verdict`) so
an unrelated existing file cannot satisfy a gate. A review's receipt set must
equal the required set. Transitions validate the complete prospective packet
and event in memory before either file is written. CI rejects deletion or rename
of any committed event.

## Clean experiment layout

New campaigns should use one directory per packet:

```text
experiments/<packet-id-lower>/
  README.md               # object, scope, exact commands
  prereg.md               # frozen before verdict data
  rig.py                   # safe smoke default; explicit verdict flag
  fixtures/                # planted positive + real null
  artifacts/              # deterministic outputs; never overwritten by smoke
  reviews/                 # prereg and built-rig reviews
```

Existing experiments are not moved merely for tidiness. Their packet records
point at their verified current locations; migration happens only when it cannot
break provenance.

Commit an artifact before recording its receipt: Foundation verifies that the
current bytes, SHA-256 and byte count are the exact blob stored at the named
commit. Every verdict artifact must carry at least: packet ID, git commit, prereg hash,
rig hash, config hash, runtime identity, exact command, seeds, dirty-state check,
and both-way token. `./foundationctl record-artifact` adds a SHA-256 receipt.

## Mechanical enforcement

`bash ci/check.sh` runs Lean, the axiom/rung gates, generated-purity checks,
program graph validation, deterministic program-view checks, and standalone
numeric/empirical certs. A prose claim does not become true by entering this
directory; it must have a passing carrier at the rigor mode it admits.

The same gate is installed at `.github/workflows/foundation-ci.yml` for a
standalone Foundation checkout; it installs the pinned certificate runtime and
runs both negative controls. Local full gates remain authoritative when no
remote is configured.

The check discovers a Python containing NumPy/SciPy from `FOUNDATION_PYTHON`, a
Foundation `.venv`, the shared repository worktree's parent `.venv`, or `python3`
in that order. For a standalone clone:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-certs.txt
bash ci/check.sh
```
