# Living Mind — canonical doorway

This file is the sole human entry point for Living Mind work in Foundation. It
contains no hand-maintained status, counts, verdicts, or capability claims.
Those belong to the machine records below. If another document disagrees with
them, the machine record wins and the prose is stale.

## Command center

The institutional boundary and staged rollout are specified in the
non-authoritative
[`Hermes–Psyche–Foundation Research Collective design`](docs/HERMES_PSYCHE_FOUNDATION_RESEARCH_COLLECTIVE_DESIGN_2026-08-10.md).
It is an implementation brief, not a second ledger: Psyche may preserve
person-scoped meaning, Hermes may coordinate attempts, and Foundation alone
owns research identity, review, credit, and integration truth.

Full scientific execution remains paused until the exact tested control-plane
descendant is fast-forwarded to a clean symbolic `main` **and** a separately
tested OS-enforced worker boundary exists. The current owner-writable
coordination-bus pathname is an application-level integrity guardrail for a
tool-denied worker, not cryptographic or host-level proof of authorship.
Registered design, preregistration, review, and formal-candidate work may
continue on scoped feature branches; they grant no experimental launch authority. Durable
questions, dependencies, scopes, stop conditions, and registered commands live in
[`program/living_mind/work_registry.json`](program/living_mind/work_registry.json).
Live ownership remains in the existing Foundation coordination bus and never
becomes scientific evidence.

Workers begin here, not by sweeping the filesystem from memory:

```bash
./foundationctl lm-work-list --json
./foundationctl lm-work-show --work LMWORK-0001 --json
./foundationctl lm-context --work LMWORK-0001 --expect-head "$(git rev-parse HEAD)" --json
```

The content-addressed context includes the whole architecture census, focused
evidence plus bidirectional correction/retraction closure, exact claims,
unlinked formal context with its real zero-credit mapping, mechanism defects,
packet boundaries, and registered commands. Parallax may schedule workers;
Foundation remains the sole authority. Embeddings may later help recall but can
never decide truth, status, credit, or permission.

The selected work-registry row and its registered commands are the only live
worker instructions. A packet's `next_action` is lifecycle history, not worker
authority: context bundles omit its prose, bind it by digest, and report any
referenced work states so a completed task cannot be revived by a stale sentence.

The local stdio MCP facade is documented at
[`experiments/lm_core/command_center/README.md`](experiments/lm_core/command_center/README.md).
Its eleven tools broker bounded reads, literal search, text patches,
source-bound creditless intake, a journaled creditless work submission,
`registered_run`, and a creditless formal-candidate seal/receipt lookup. They
can seal but cannot execute either a registered command or Lean. Execution belongs to the separate
trusted Docker supervisor: it accepts only the sealed request, rechecks the
authority tree and input blobs, applies the reviewed confinement projection,
and emits an immutable, explicitly creditless receipt. A worker cannot choose
argv, image, paths, environment, limits, or outputs and cannot mark itself
complete. Fresh review and adjudication remain separate from execution.

## Scientific launch freeze

No full Living Mind experiment may start from prose memory, a provider session,
a side repository, a feature branch, or a detached commit. The current
stabilization order is:

1. exercise and independently review the eleven-tool broker and confined
   executor canary;
2. preserve distinct submission, review, adjudication, and evidence-admission
   surfaces;
3. operate the generated queue and 54-rung/18-adapter capability board;
4. add embeddings only as recall candidates whose source objects are resolved
   through Foundation; and
5. resume parallel exploration from registered questions, with convergence
   lanes promoting only reviewed artifacts into evidence, certificates, or Lean.

Codex remains the trusted coordinator until an external boundary can remove its
ambient native tools. Claude workers may enter only through the fixed MCP-only
launcher. Provider session memory is never authority.

## Purpose and boundaries

The north star is the machine-readable `north_star` and capability ladder in
[`program/architecture/living_mind.json`](program/architecture/living_mind.json).
Do not copy that vision into a second prose specification: this doorway explains
how to work on it, while the architecture record defines what is being built.

Foundation is the court, not the eventual organism or product runtime. It keeps
the mathematical spine, reproducible certificates, experiment custody, review
history, and capability accounting together so that a result cannot gain scope
merely by being repeated in prose. Three separations are load-bearing:

- a Lean theorem proves its statement under its explicit premises; it does not
  establish that a physical implementation satisfies those premises;
- a development demonstration is not independent validation, integration, or
  rung closure; and
- Parallax, MCP clients, and provider sessions may schedule or perform bounded
  work, but only Foundation records can grant authority or credit.

## Where everything lives

| Location | Role and authority boundary |
|---|---|
| [`program/architecture/living_mind.json`](program/architecture/living_mind.json) | North star, organs, interfaces, clocks, dependencies, ablations, and capability rungs. |
| [`Foundation/`](Foundation/) and [`generated/registry.yaml`](generated/registry.yaml) | Lean source and the compiled formal registry. The generated registry, not prose or source-file counting, determines formal status. |
| [`certs/`](certs/) | Standalone numeric and empirical certificates that rederive bounded claims from pinned inputs. |
| [`experiments/lm_core/`](experiments/lm_core/) | The deterministic modular development rig, preregistrations, raw development artifacts, controls, and local compatibility instruments. |
| [`program/living_mind/evidence.json`](program/living_mind/evidence.json) | Content-addressed evidence-to-architecture edges, including negative, correcting, superseding, and retracting evidence. |
| [`program/living_mind/work_registry.json`](program/living_mind/work_registry.json) | Registered questions, dependencies, scopes, stop conditions, concurrency class, and command profiles. |
| [`program/claims/`](program/claims/), [`program/packets/`](program/packets/), and [`program/events/`](program/events/) | Exact claims, lifecycle authority, immutable receipts, reviews, decisions, transitions, and handoffs. See [`program/README.md`](program/README.md). |
| [`program/imports/living_mind/`](program/imports/living_mind/) | Non-promoting custody for exact historical or external Git objects. |
| [`program/repositories.json`](program/repositories.json) | Sovereign Git roots and component identities. A checkout path or missed local search is not repository identity. |
| [`generated/living_mind_status.md`](generated/living_mind_status.md) and [`generated/living_mind_inventory.json`](generated/living_mind_inventory.json) | Disposable current views generated from machine truth; never edit them directly. |
| [`foundationctl`](foundationctl) and [`ci/check.sh`](ci/check.sh) | The command surface and full anti-drift gate. |

## Rigor and credit ladder

There are several independent axes, not one master status. The formal registry's
node kinds (`proven`, `assumed`, `numeric`, `empirical`, and `frontier`) describe
how a Lean declaration is classified. Evidence records separately preserve
source role, disposition, chronology, review, independent validation,
integration, and architecture mapping. Neither system silently upgrades the
other.

Rigor families:

| Mode | What earns it | What it does not earn |
|---|---|---|
| Lean `proven` | Kernel-checked declaration, no `sorry`, transitive axioms within the allowlist. | Runtime truth, empirical fit, or applicability outside its premises. |
| Lean `assumed` / imported premise | An explicit named premise preserved in the compiled dependency graph. | The status `proven`, even when many proved theorems depend on it. |
| Numeric certificate | A standalone deterministic rederivation with pinned inputs and machine-checked tolerances. | A theorem or an empirical universality claim. |
| Lean `numeric` / `empirical` | A compiled formal node explicitly delegated to a named external certificate or empirical premise. | Kernel proof of the external computation or observation. |
| Empirical result/certificate | At the strongest admission tier: preregistered scope, pinned implementation and environment, raw results, controls, and reproducible statistics. Historical diagnostics remain honestly below this bar. | Generality beyond the sampled regime or formal proof. |
| Historical import | Exact root, commit, path, blob, and chronology custody. | Evidence acceptance or capability credit merely because bytes were imported. |
| Frontier, refutation, or limitation | An explicit open claim or falsifier, or evidence that narrows/rejects another claim. | Positive capability credit; negative evidence remains first-class and cannot be erased by a later success. |

The following is the **target acceptance path when applicable**, not a monotone
scalar. A candidate may stop, fail review, be narrowed, corrected, superseded,
or retracted, and those edges remain in the record. Formal proofs and numeric
certificates do not necessarily traverse experiment-specific execution steps.

1. **Registered question:** dependencies, scope, stop rule, and authority are in
   the work registry. No scientific result exists yet.
2. **Preregistered protocol:** the immutable protocol is a strict Git ancestor
   of implementation-specific results. It grants no positive result by itself.
3. **Development diagnostic or demonstration:** diagnostics guide design;
   demonstrations additionally satisfy their frozen controls. Both remain
   development-tier.
4. **Review:** a distinct actor attacks the exact candidate, provenance, and
   interpretation. A documentary review is not an independent replication.
5. **Independent validation:** fresh execution or derivation reproduces the
   load-bearing claim under the declared independence contract.
6. **Integration:** the mechanism composes with its declared neighbours and
   survives load-bearing ablations. An isolated positive is not integration.
7. **Rung closure:** an adjudicated record binds the exact accepted evidence,
   claim, architecture rung, and lifecycle decision. Only this layer grants
   capability credit.

## Active mathematical and experimental frontier

The durable design queue for the unified living system lives at
[`experiments/lm_core/formalization/LIVING_SYSTEM_ROOTING_FRONTIER_2026-08-10.md`](experiments/lm_core/formalization/LIVING_SYSTEM_ROOTING_FRONTIER_2026-08-10.md).
It separates observables, objectives, constraints, currents, ports, and budgets;
records the still-open PAS/NPD/Shannon/Fiedler/CLR/vortex/directed-flow bridges;
and defines the small-file contract for parallel Lean exploration. It is a
design queue, never a status ledger. Registered work, compiled Lean, evidence,
and lifecycle records remain the only sources of authority.

Ideas that must be preserved without becoming work or evidence live in
[`program/living_mind/intake.json`](program/living_mind/intake.json). The
broker derives their source commit/tree/blob, span hashes, recorder identity,
and immutable zero-credit ceiling. The Nursery Growth Gate proposal is the
first acceptance case for that seam; its source remains an unadjudicated design
proposal until a human deliberately scopes separate work.
Any active Living Mind work claim may use this durable broker for a committed
source already inside its own declared scope; it is not tied to the completed
implementation task. Each append rereads the live ledger and receipt set under
the shared lock before allocating an ID. Intake therefore remains available to
future workers without letting an old launch context overwrite a newer idea.

[`docs/METHODOLOGY.md`](docs/METHODOLOGY.md) is legacy background for the wider
program, not the current Living Mind operating procedure. This doorway and the
[`command-center contract`](experiments/lm_core/command_center/README.md) are
the operational entry points; machine records remain authoritative over every
prose view.

## One experiment from question to promotion

This is the operating pipeline. The worker path stops at a creditless
`submitted`, `paused`, or `blocked` release. It may ask that one registered
command be sealed, but the separately installed trusted supervisor alone may
execute it. Review and adjudication are trusted coordinator operations and are
never worker self-service; promotion remains a distinct lifecycle decision.

1. **Intake or coordinator registration.** “Capture this” appends a creditless,
   source-bound intake record and stops. “Register this research question” is a
   separate human decision. Before registration, search the central evidence and all-ref audit,
   then register one question, its dependencies, scopes, concurrency class,
   falsifier, and stop conditions. Duplicate work is a registry error, not a
   chat-discovery problem.
2. **Claim and context.** The trusted coordinator opens a scoped Foundation
   session and injects its immutable `FOUNDATION_SESSION_ID`; the constrained
   worker claims one ready question on that existing session and receives a
   content-addressed context bundle. In strict worker mode it uses only the
   eleven MCP tools documented in
   [`experiments/lm_core/command_center/README.md`](experiments/lm_core/command_center/README.md);
   it receives no ambient shell or filesystem authority.
3. **Preregister, then build.** Scientific protocols land alone before their
   runner or result. Formal work states the exact theorem and axiom budget before
   proof search. No criterion is tuned after seeing a scoring result.
4. **Confined execution and raw custody.** After the separately tested OS
   boundary exists, a trusted executor may run only a registered,
   content-bound coordination-bus request in its reviewed environment and
   publish immutable raw outputs and receipts. The current pathname check does
   not prove authorship against another same-UID process and grants no full
   scientific launch authority. A scientific request can be sealed only
   from a clean symbolic `refs/heads/main` whose local tip equals `HEAD`; Git
   `assume-unchanged` and `skip-worktree` promises are forbidden, and the
   broker rechecks that authority immediately before publication.
   `registered_run` only seals the request; it never launches the child. Every
   receipt says `scientific_credit: false`.
5. **Submission, not self-acceptance.** The worker releases the claim as
   `submitted`, `paused`, or `blocked`. It cannot mark itself complete, write
   evidence credit, adjudicate, or promote a packet.
6. **Fresh review and adjudication.** A role-separated reviewer
   may return FATAL. A trusted adjudicator decides the exact sealed submission;
   rejected and narrowing evidence stays linked rather than disappearing. Until
   this separately reviewed surface lands, a submission cannot satisfy a
   dependency or receive credit.
7. **Place at the rigor it earned (pending adjudication).** The accepted output
   becomes a Lean node, a standalone certificate, a frozen empirical artifact, or an explicit
   frontier/refutation. Integration and rung closure are separately tested and
   recorded. Evidence admission and packet promotion remain separately scoped;
   completion of a work item is not capability credit.
8. **Regenerate and gate.** Render views from records, run
   [`ci/check.sh`](ci/check.sh), and merge only the exact tested descendant.

For recovery, inspect journaled command-center operations with
`foundationctl lm-operation-list`; only a trusted coordinator may use
`foundationctl lm-operation-reconcile`. Never infer ownership from a quiet
terminal or clean worktree: consult `foundationctl sessions` and the active
claim. The complete provider-neutral session and lifecycle protocol lives in
[`program/README.md`](program/README.md).

## Read in this order

1. **Vision and mechanism topology:**
   [`program/architecture/living_mind.json`](program/architecture/living_mind.json)
   defines the north star, organs, interfaces, clocks, dependencies, ablations,
   and experiment rungs. It is the only architecture namespace.
2. **Formal mathematics:** [`generated/registry.yaml`](generated/registry.yaml)
   is generated from compiled Lean declarations. It decides what is proved,
   assumed, empirical, numeric, or frontier; prose never upgrades it.
3. **Evidence ledger:**
   [`program/living_mind/evidence.json`](program/living_mind/evidence.json)
   binds evidence to the architecture. An artifact that is merely found in Git
   or mentioned in a document has no credit until it has an accepted edge here.
4. **Historical custody and reconciliation:**
   [`program/imports/living_mind/`](program/imports/living_mind/) preserves exact
   off-main and external Git objects inside Foundation without granting them
   authority. The current corrected reconciliation, its reproducible builder,
   and its scope report live under
   [`experiments/lm_core/reconciliation/`](experiments/lm_core/reconciliation/).
   Imported bytes are evidence to adjudicate, never promotion by relocation.
5. **Formal declaration crosswalk:**
   [`experiments/lm_core/reconciliation/formal_map/formal_declaration_map.json`](experiments/lm_core/reconciliation/formal_map/formal_declaration_map.json)
   accounts for every registered Lean declaration and records only mechanically
   supported claim, organ, and frontier links. An unlinked theorem remains a
   theorem; it does not silently become a Living Mind capability claim.
6. **Claims and lifecycle:** [`program/claims/`](program/claims/) defines exact
   claims; [`program/packets/`](program/packets/) and
   [`program/events/`](program/events/) record authorization, custody, review,
   and transitions. These layers do not borrow authority from one another.
7. **Executable development bench:**
   [`experiments/lm_core/README.md`](experiments/lm_core/README.md) describes the
   modular rig. Its local mechanism registry and evidence ledger are
   development instruments, not the program-wide authority.
8. **Generated current views:**
   [`generated/living_mind_status.md`](generated/living_mind_status.md) and
   [`generated/living_mind_inventory.json`](generated/living_mind_inventory.json)
   are disposable renderings of the sources above. Regenerate them; never hand
   repair them.
9. **Historical discovery audit:**
   [`experiments/lm_core/audit/FOUNDATION_LIVING_MIND_ALL_REF_AUDIT_2026-08-06.md`](experiments/lm_core/audit/FOUNDATION_LIVING_MIND_ALL_REF_AUDIT_2026-08-06.md)
   and its [`manifest.json`](experiments/lm_core/audit/manifest.json) inventory
   off-main and dangling work. Discovery is creditless: the audit is a map of
   the heap, not a promotion ceremony.

## Authority precedence

When two records appear to conflict, use this precedence and stop rather than
silently reconciling them:

1. Git object identity and the compiled Lean environment.
2. Validated architecture, evidence, claim, packet, and immutable event records.
3. Generated views produced from those records.
4. Exact preregistrations, raw artifacts, and independent reviews at their
   declared scope.
5. Development registries and dated audit snapshots.
6. Narrative documents, chat handoffs, and remembered results.

Higher precedence does not make a broader claim. A theorem is not a runtime
demonstration; a demonstration is not independent validation; validation is not
integration; integration is not a closed rung. These states remain separate.

## Rules that prevent drift

- Every Living Mind artifact names an existing architecture organ/rung or is
  explicitly unassigned.
- Every evidence edge is typed (`supports`, `contradicts`, `refutes`, `limits`,
  `instrument_only`, `corrects`, `supersedes`, or `retracts`) and content-bound
  to exact bytes.
- Preregistration chronology is derived from the preserved Git graph, not prose.
  `same_commit`, `absent`, and `partially_witnessed` evidence may remain useful
  development history but cannot masquerade as a witnessed demonstration.
- External or off-main objects enter through a non-promoting custody capsule and
  receipt. Moving bytes into Foundation never grants scientific or lifecycle
  credit.
- Negative results, retractions, instrument defects, and narrowing reviews are
  first-class evidence and may not be deleted by a later positive result.
- Status boards are generated. Human documents link to them and do not mirror
  their numbers.
- Searches that miss an artifact report their exact ref/object scope; absence
  from one checkout is never absence from Foundation.
- New experiments begin only after checking the central ledger and all-ref
  audit for prior work on the same mechanism.
- Full scientific execution begins only from the exact reviewed descendant
  fast-forwarded to clean local `main`. Design, preregistration, formal
  candidates, and read-only validation remain branch-capable and creditless.

## Working commands

```bash
./foundationctl check --strict
./foundationctl status
./foundationctl next --lane living_mind
./foundationctl lm-work-list --json
./foundationctl lm-schedule --json
./foundationctl render --check
```

The doorway stays still. The records behind it move.
