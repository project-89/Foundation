# Foundation Research Control Plane

For Living Mind work, [`../docs/research/LIVING_MIND.md`](../docs/research/LIVING_MIND.md) is the stable
human doorway. The validated records in this directory remain authoritative;
the doorway only routes readers to them and never duplicates their status.

For ordinary experiment registration and execution, use
[`../experiments/lm_core/RESEARCH_AGENT_GUIDE.md`](../experiments/lm_core/RESEARCH_AGENT_GUIDE.md).
This document is the full authority and lifecycle reference; it is not required
reading for every small experiment.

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

A packet may narrow one assigned role further with `role_write_scope`. These
entries are concrete Foundation-relative paths, never globs, and a write
session must request one of them exactly while also fitting inside the
packet-wide scope. The resulting session lease covers only the named path, not
its descendants. Roles listed in
policy `role_scoped_write_roles` require that boundary in every packet where
they are assigned; their actor cannot hold a second role in the same packet.
The intersection is checked when a lease is created and again before every
later mutation, so removing or narrowing the role boundary revokes an existing
lease. Policy `non_promoting_roles` are rejected if they appear in any packet
lifecycle transition. `domain_architect` uses both protections: it may write a
dedicated source-audit handoff and end its session, but it cannot promote claims,
artifacts, or packet stages.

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
content-addressed artifact receipt it inspected. Finalize the referee report,
commit it with the exact candidate tree it reviews, and only then run
`record-referee` against that HEAD. The worktree may differ from that commit only
at session-owned event files; the report is never exempt. Never edit a report
after its receipt is recorded: corrections require a new committed report and a
new receipt. A
`PASS-WITH-PUNCHES` cannot promote until receipts whose artifact kind is exactly
`punch-closure` are attached. Record the review and its transition without
changing the reviewed tree, then commit their event/packet mutations together.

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
equal the required set. For a review-bound artifact gate, `transition` derives
the rotation from the exact committed pre-transition packet: reviewed active
receipts are promoted to the policy status, older active artifacts with the same
gate role are superseded, and both the accepted receipt set and every status
update are sealed into the transition event. Historical review checks read that
immutable snapshot (legacy transitions read their immutable referee receipts),
never whichever artifact statuses happen to be live today. The validator
replays every receipt from the compiled Git baseline through those updates, so
a hand-edited status, removed artifact, incomplete same-transaction candidate
cohort, or drifted receipt identity fails closed. One review binds exactly one
receipt-introduction transaction. Reviewed receipts must already
exist in the reviewed commit's ancestry; older active generations can be
superseded only when their receipt-introduction commits are strict ancestors of
the reviewed cohort. Post-baseline events likewise name an ancestor candidate
commit and must remain byte-identical to their introduction blob. Therefore
receipt/review/transition commits must be merged along their candidate lineage;
cherry-picking a new durable event onto an unrelated history is invalid.
Transitions validate the
complete prospective packet and event in memory before either file is written.
CI rejects deletion or rename of any committed event.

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

## Living Mind v2 cutover (inactive until certified)

The additive v2 lane stores each `WorkSpec`, `Candidate`, `Review`,
`RunReceipt`, `Decision`, and bounded `WorkMessage` at its singular
content-addressed path beneath
`program/living_mind/work_objects/<work_id>/`. The checked-in
`program/living_mind/work_cutover.json` is an inert design descriptor; the new
producers remain disabled until the separately reviewed activation commit adds
`program/living_mind/work_activation.json` on main.

After activation, publish and inspect exact objects with
`lm-work-object-publish` and `lm-work-object-check`. `lm-work-show`,
`lm-context`, and `lm-schedule` automatically use the v2 causal projection for
opaque `lmw2-...` work IDs. `lm-work-message-send`/`list` carry bounded
coordination without stage authority. `lm-work-activity-start`/`stop`/`list`
operate only on expirable local overlay records: they require no global bus or
repository lease and can never satisfy a review, authorize execution, settle a
Decision, or grant credit.

The activation certificate freezes every nonterminal legacy row. Ordinary v2
work consults no live legacy state. Only a v2 closure that intersects one of
those frozen rows may ask the existing strict typed classifier whether that
exact row has since reached a terminal adjudication; unavailable evidence keeps
that intersection `FORENSIC_REQUIRED`. Full legacy-plus-v2 replay remains an
activation, release/promotion, recovery, authority-core-change, manual-dispatch,
and forensic-expansion gate—not an ordinary publication tax.

The authority pipeline is deliberately small:

```text
WorkSpec -> Candidate -> Review -> [RunReceipt -> result Review] -> Decision
```

The bracketed scientific-execution segment is omitted only when the WorkSpec
does not require it. Software Review and a distinct creditless Decision remain
mandatory for ordinary engineering. `under_review`, `claimed`, and `running`
are display/activity overlays, never stages.

Every retained mechanism and test must defend one of these eight invariants;
otherwise it is redundant and should be removed by a separately registered
subtraction task.

| ID | Authority invariant | Cheapest retained enforcement |
|---|---|---|
| I1 | Canonical identity | closed schemas, digest/path agreement, prepublication commit/tree |
| I2 | Atomic publication | no-follow same-directory temporary, atomic no-replace link, `nlink=1` |
| I3 | Causal custody | typed WorkSpec/Candidate/Review/RunReceipt/Decision role and ancestry matrix |
| I4 | Deterministic stage | pure DAG projection; incomparable heads are a blocker, never a clock winner |
| I5 | Non-authority overlays | messages and activity are parsed separately and never enter stage derivation |
| I6 | Cutover isolation | immutable activation certificate plus bounded grandfather compatibility |
| I7 | Mutation locality | one-path mutation census; legacy and generated roots remain unchanged |
| I8 | Fail-closed boundary | affected-closure validation; ambiguity becomes `FORENSIC_REQUIRED` |

The focused `test_work_objects.py` corpus maps canonical/schema/activation
identity attacks to I1/I6, publication attacks to I2/I7, role/transplant and
stage-table attacks to I3/I4, message/activity attacks to I5, and malformed or
ambiguous closure attacks to I8. The focused `test_work_slots.py` corpus maps
deterministic inventory/projection tests to I4 and every invalid dependency,
conflict, limit, target, or readiness input to I8. Review records the exact
test-name-to-invariant ledger; no second framework is created.

Projection settlement occurs only at submission and final
activation/convergence boundaries. Activation performs exactly one terminal
replay (`ci/check.sh`, `ci/negative_test.sh`, `ci/rung_negative_test.sh`) and
never retries a failure automatically. The MCP server remains untouched by
this cutover; readiness is `FOUNDATIONCTL_READY / MCP_PENDING` until a bounded,
separately reviewed thin-adapter successor lands.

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
.venv/bin/python -m pip install -r certs/requirements-certs.txt
bash ci/check.sh
```
