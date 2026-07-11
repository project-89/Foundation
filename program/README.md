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
for a dirty tree, `main`, or a role assignment require a written
`--recovery-note`; they are visible in the session record.

Claude Code/Fable, Codex, Hermes, and humans use the same CLI. By default the
live bus lives under the Foundation repository's git common directory, so all
Foundation worktrees on this machine see the same leases and inboxes. Set
`FOUNDATION_COORD_HOME` to a shared local path when a harness uses a different
git layout. This bus is coordination state, not scientific evidence.

Send a live message:

```bash
./foundationctl message-send \
  --from fable \
  --to codex-sol \
  --packet LM-N2-V24 \
  --subject "builder handoff" \
  --body "Smoke is green; exact commit and artifact hashes follow."

./foundationctl inbox --actor codex-sol --ack
```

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

## Mining the parent corpus

Do not copy a polished-sounding parent claim and erase its history. After a
source has been re-read, re-tiered, and turned into a Foundation carrier, record
the provenance edge:

```bash
./foundationctl record-import \
  --packet FND-LEAN-MIND-BRIDGES \
  --actor codex-sol \
  --source research_registry/theorem_registry.yaml \
  --destination Foundation/Rung0_Substrate/ImportedClaim.lean \
  --claim LM-BODY-RECIPROCAL \
  --transformation "Re-identified the object; split theorem from empirical premise; proved the finite case"
```

This does not copy files. It hashes the parent source and polished destination,
records the parent commit and whether that source was dirty, and writes an
immutable artifact event. Parent paths resolve through the canonical nested
repository, so receipts are stable even when the agent works in an external
linked worktree.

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

Every verdict artifact must carry at least: packet ID, git commit, prereg hash,
rig hash, config hash, runtime identity, exact command, seeds, dirty-state check,
and both-way token. `./foundationctl record-artifact` adds a SHA-256 receipt.

## Mechanical enforcement

`bash ci/check.sh` runs Lean, the axiom/rung gates, generated-purity checks,
program graph validation, deterministic program-view checks, and standalone
numeric/empirical certs. A prose claim does not become true by entering this
directory; it must have a passing carrier at the rigor mode it admits.

The check discovers a Python containing NumPy/SciPy from `FOUNDATION_PYTHON`, a
Foundation `.venv`, the shared repository worktree's parent `.venv`, or `python3`
in that order. For a standalone clone:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-certs.txt
bash ci/check.sh
```
