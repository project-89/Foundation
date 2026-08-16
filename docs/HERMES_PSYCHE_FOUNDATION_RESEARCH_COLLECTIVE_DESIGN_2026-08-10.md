# Hermes–Psyche–Foundation Research Collective

## Full pipeline design specification

**Version:** 1.1-design-draft
**Date:** 2026-08-10
**Status:** non-authoritative design proposal
**Scope:** Foundation, Psyche, Hermes, Codex, Claude Code/Fable, optional Parallax runtimes, Lean work, certificates, empirical experiments, review, adjudication, personal continuity, and integration
**Revision:** adds Psyche as the person-scoped cognitive and attention layer; separates conversation, intention, proposal, institutional authority, and execution
**Authority note:** this document explains the intended system. It does not grant a role, lease, scientific credit, execution authority, packet transition, or permission to merge. Machine records and reviewed code remain authoritative.

**Current implementation note (2026-08-15):** the repository-agnostic research
contract is now the concise manifest and `researchctl` workflow documented in
[`../experiments/lm_core/RESEARCH_AGENT_GUIDE.md`](../experiments/lm_core/RESEARCH_AGENT_GUIDE.md).
Hermes should consume that interface for registration, planning, execution
status, and stop requests. The gateway, remote transport, notifications, and
dashboard described below remain future adapters; this design document is not
an alternate experiment procedure.

---

## 1. Executive decision

The research collective shall be built as four deliberately separate layers:

1. **Foundation is the court.** It is the only source of truth for work identity, dependencies, context receipts, leases, artifacts, evidence, proofs, review, adjudication, capability credit, and integration history.
2. **Psyche is the person-scoped cognitive layer and chief of staff.** It maintains consent-aware continuity, memory, hypotheses, intentions, relevance, Held Work, and attention. It understands why work matters to the person and prepares typed proposals. It does not adjudicate research truth or silently authorize scientific execution.
3. **Hermes is the body, foreman, and public square.** Its gateway, profiles, Kanban board, dashboard, execution attempts, and notifications make the collective visible and usable from Discord, Slack, a browser, or a phone. Hermes performs and communicates bounded actions; it does not decide scientific truth or personal meaning.
4. **Codex, Claude Code/Fable, Hermes profiles, Lean workers, and optional Parallax-managed CLI processes are hands.** They receive bounded work and content-addressed context, produce candidates, and submit them. They never promote their own output.

The load-bearing rule is:

> **One court, one graph, many hands.** The board may forget a card and a chat may lose its context; the work still exists because Foundation holds the identity, evidence, and lawful next action.

The complementary cognitive invariant is:

> **Foundation decides what is institutionally and scientifically true. Psyche maintains what is personally relevant, remembered, intended, and worth surfacing. Hermes records what was attempted and carries bounded action.**

Hermes must not become a second ledger. Its SQLite board is a durable user interface and process queue, but every executable card is a projection of a Foundation work record. A card mutation is either:

- a harmless presentation change;
- a proposal sent to Foundation and accepted or rejected there; or
- a creditless handoff that creates the next role-specific work item.

A card can say `done` because a scout, author, builder, or reviewer finished their assignment. It cannot thereby say that a theorem is true, an experiment passed, a capability exists, or a merge is authorized.

Psyche must not become another research ledger. For Foundation-governed work, Psyche's Held Work and WorkExecution objects are cognitive projections: they may remember why the work exists, who cares, what it blocks, what decision is needed, and what Foundation currently says. They may not independently mark it accepted, validated, integrated, or credited.

Ordinary personal or operational work follows a separate lane. Psyche may own the intention and consent record, and Hermes may execute it, without involving Foundation. Thinking aloud about research is neither Foundation intake nor permission to run it.

---

## 2. Purpose

The system exists to let a research collective explore broadly without losing its memory or allowing a confident local story to become global truth.

It must support:

- the Living Mind program;
- pure Lean mathematics and theorem discovery;
- physics, fluid dynamics, chemistry, BCI, compression, and future domains;
- multiple model providers and harnesses;
- many parallel read-heavy or independently scoped workers;
- scarce, serialized scientific execution and integration;
- mobile human oversight;
- person-scoped continuity, relevance, and attention across devices and interruptions;
- consent-aware separation between conversation, intention, proposal, and authorized action;
- exact recovery after crashes, restarts, provider changes, and context loss; and
- a durable record of positives, negatives, retractions, instrument defects, and unresolved frontiers.

The intended outcome is not merely a larger swarm. It is a research institution whose memory is stronger than any participant's context window.

### 2.1 Success conditions

The pipeline succeeds when all of the following are true:

- A new agent can enter with no private campaign history and receive the exact context needed for one bounded task.
- Two agents cannot lawfully claim the same question or overlapping write surface at the same time.
- Hundreds of ideas can wait in intake without being confused with active research.
- Many scouts and Lean authors can work in parallel while heavy experiments remain resource-gated.
- Every result has an exact path from question to bytes, review, adjudication, and any credit it earned.
- A negative or retraction is as retrievable as a positive.
- A user can ask from a phone, “What is ready, blocked, running, or awaiting my decision?” and receive an answer generated from machine state.
- A user can ask, “What actually matters to me today, and why?” and receive a Psyche synthesis whose factual claims resolve to exact Foundation or Hermes objects.
- No chat summary, Kanban drag, model memory, embedding match, or agent self-report can grant scientific authority.
- The exact tested candidate—not a nearby reconstruction—is what gets integrated.

### 2.2 Non-goals

This design does not attempt to:

- make Hermes or Discord a scientific database;
- make Foundation the ledger for a person's life, relationships, preferences, or ordinary conversations;
- let Psyche convert memory, relevance, or a plausible interpretation into scientific authority;
- replace Git object identity, Lean, certificates, or raw empirical artifacts;
- claim that a second agent is an independent replication merely because its chat is fresh;
- permit unrestricted autonomous research execution;
- infer truth from model confidence, votes, or board status;
- expose a production research host directly to the public internet;
- require every exploratory thought to traverse the full promotion lifecycle;
- formalize every empirical claim in Lean; or
- erase old mistakes for cosmetic cleanliness.

---

## 3. Design philosophy

### 3.1 Scope must live in artifacts, not heads

The recurring failure mode is a partial object silently promoted to a total one: one checkout becomes “the repository,” one search yield becomes “the landscape,” one development run becomes “the mechanism,” or one agent's recollection becomes “the program.” The remedy is not more solemn prose. Scope must be mechanically carried at the point of use.

Every work item therefore binds:

- domain and question identity;
- authority commit and tree;
- exact read and write scopes;
- dependencies and conflicts;
- allowed and forbidden claims;
- positive controls, nulls, falsifiers, and stop conditions;
- resource and concurrency class;
- assigned role and separation requirements;
- exact context digest; and
- acceptable outputs and next transitions.

### 3.2 Maximum spread, disciplined convergence

Exploration and promotion need different temperatures.

- **Spread lanes** are cheap, numerous, read-heavy, creditless, and easy to stop. They include intake, archaeology, literature review, theorem scouting, design alternatives, code inspection, and instrument probes.
- **Convergence lanes** are narrower and slower. They include preregistration, implementation, confined execution, fresh review, independent validation, integration, and capability adjudication.

The collective should tolerate ten contradictory scouts. It should not tolerate two agents mutating the same accepted artifact or one author accepting their own result.

### 3.3 Typed truth, not one seductive status

Every mechanism and capability must keep at least four independent states:

1. **Development:** untested, diagnostic, or demonstrated.
2. **Validation:** not reviewed, review-passed, independently reproduced, or failed.
3. **Integration:** isolated, neighbour-integrated, ablation-validated, or system-integrated.
4. **Credit:** false until a trusted adjudication binds exact evidence to an exact claim, organ, or rung.

No single `PASS` boolean may carry all four meanings.

### 3.4 Negative evidence is living memory

Refutations, nulls, retractions, limitations, failed controls, and instrument defects remain first-class edges. A later positive may supersede or narrow an earlier result but may not delete it. Context construction must include correction and retraction closure so a worker cannot be handed a celebrated result without the review that killed or narrowed it.

### 3.5 The worker cannot be the judge

At minimum, the following roles remain distinct when their work bears credit:

- author and preregistration referee;
- builder and built-rig/software referee;
- executor and adjudicator;
- author and adjudicator; and
- candidate author and merger/integrator for high-value changes.

Fresh context is useful procedural separation. Independent validation additionally requires the disjointness declared by the protocol: for example fresh seeds, a separate implementation, an independent oracle, or a separately built environment.

### 3.6 Mechanize the dangerous boundary, not every breath

The system should be strict where a mistake changes authority:

- claiming work;
- mutating files;
- freezing a protocol;
- launching a scientific command;
- admitting evidence;
- changing capability state; and
- merging accepted ancestry.

It should be light where failure is cheap:

- brainstorming;
- intake capture;
- read-only archaeology;
- theorem ideation;
- small instrument scouts; and
- no-credit design comparisons.

This is how the collective moves fast without turning speed into amnesia.

### 3.7 Different truths need different owners

The system must not compress several kinds of truth into one status field:

| Authority | Canonical scope |
|---|---|
| Foundation | research questions, claims, evidence, review, adjudication, scientific credit, and integration |
| Hermes | process attempts, execution sessions, heartbeats, channel delivery, tool receipts, and worker lifecycle |
| Psyche | person-scoped memory, consent state, hypotheses, intentions, relevance, attention, and cognitive continuity |
| Git, Lean, certificate, and artifact stores | exact source, proof, certificate, and experimental bytes |

Cross-system objects must carry `authority_domain`, `authority_id`, optional `authority_generation`, and `projection_only`. A projection can summarize its authority source but cannot mutate or supersede it. Psyche beliefs remain revisable hypotheses unless their factual content resolves to an authoritative external object.

---

## 4. System architecture

```mermaid
flowchart TD
    U["Human: Codex app / phone / Discord / Slack / browser"]
    H["Hermes gateway + execution fabric"]
    P["Psyche: continuity / relevance / intention / attention"]
    K["Hermes Kanban projection"]
    A["Foundation adapter / reconciler"]
    F["Foundation control plane"]
    R["Foundation records: work / claims / packets / evidence / events"]
    C["Content-addressed context builder"]
    S["Foundation scheduler projection"]
    W["Worker runtimes: Codex / Claude / Hermes / Lean"]
    E["Trusted confined executor"]
    V["Fresh reviewers and adjudicators"]
    I["Serialized integration lane"]
    G["Git + Lean registry + certs + raw artifacts"]

    U --> H
    H -->|"consented conversation event"| P
    P -->|"typed research proposal"| A
    P -->|"approved personal operation"| H
    H -->|"explicit institutional command"| A
    A -->|"validated requests"| F
    F --> R
    R --> C
    R --> S
    S --> A
    A -->|"idempotent mirror"| K
    K -->|"dispatch hint only"| H
    H -->|"start bounded role"| W
    C -->|"digest-bound context"| W
    W -->|"candidate or submission"| F
    W -->|"registered run request"| E
    E -->|"creditless receipt + raw bytes"| F
    F --> V
    V -->|"review and adjudication"| F
    F --> I
    I --> G
    G --> R
    F -->|"generated status"| A
    A --> K
    F -->|"institutional observations"| P
    K -->|"process observations"| P
    P -->|"attention-shaped response"| H
    H --> U
```

### 4.1 Layer responsibilities

| Layer | Owns | Must never own |
|---|---|---|
| Human interface | intent, prioritization, questions, approvals, visibility | scientific status by narration |
| Psyche | person-scoped continuity, consent-aware memory, intentions, hypotheses, relevance, attention, and Held Work | research adjudication, execution receipts, or silent authorization |
| Hermes gateway | Discord/Slack/browser sessions, notifications, slash commands, and message delivery | personal interpretation, Foundation identity, or evidence credit |
| Hermes Kanban | ergonomic queue, profile assignment, attempt history, comments | canonical work state or cross-domain truth |
| Foundation adapter | translation, idempotency, reconciliation, status projection | policy exceptions or scientific interpretation |
| Foundation | work graph, leases, context, artifacts, review, adjudication, credit | provider-specific hidden memory |
| Worker | bounded reasoning or implementation | self-assignment, self-review, self-promotion |
| Trusted executor | exact registered command in confined environment | choosing commands, interpreting results, granting credit |
| Reviewer | attack exact candidate and issue scoped verdict | silently editing candidate or broadening claim |
| Adjudicator | bind verdict to exact claim/evidence/status transition | authoring the candidate it adjudicates |
| Integrator | preserve ancestry, merge exact accepted candidates, rerun gates | inventing scientific credit from a clean merge |

---

## 5. Canonical Foundation objects

Foundation should expose one general work model while preserving existing Living Mind IDs and history. A later generic registry may extend the current `program/living_mind/work_registry.json`; it must not rename historical records merely for tidiness.

### 5.1 Domain

A domain is a top-level research track such as:

- `living_mind`
- `formal_foundation`
- `physics`
- `fluid_dynamics`
- `chemistry`
- `bci`
- `compression`
- `operations`

Domains define default resource pools and reviewer qualifications. They do not create separate truths. Cross-domain dependencies remain in the same Foundation graph.

### 5.2 Work item

The work item is the canonical schedulable unit. Required fields should include:

- stable ID and generation;
- domain, lane, work class, title, and `question_key`;
- exact scientific or engineering question;
- queue state and priority;
- target organ, rung, claim, theorem family, or infrastructure surface;
- dependency and conflict edges;
- read scope and write scope;
- permitted roles and required role separation;
- allowed claims and forbidden claims;
- controls, falsifiers, stop conditions, and handoff contract;
- registered command IDs;
- context policy and context digest;
- resource class, expected duration, and cost ceiling;
- provider/harness requirements, if any;
- protocol/evidence bindings;
- candidate commit and tree after submission; and
- status axes: development, validation, integration, and credit.

The existing `question_key` remains the duplicate-work guard. Similar prose with the same scientific question must resolve to one question key or an explicit relation such as replication, amendment, adversarial challenge, or independent derivation.

### 5.3 Slot

A slot is a generated opening in the architecture rather than executable work.

- Living Mind currently has 54 architecture rung slots and 18 adapter slots in the Phase-3 design.
- Other domains may define theorem, certificate, instrument, dataset, or integration slots.
- A slot with no concrete protocol is `needs_scoping`, not `ready`.
- Work targets slots; completing work does not automatically close them.

Slots prevent forgotten mechanisms without filling the queue with fake tasks.

### 5.4 Session, claim, and lease

- A **session** binds actor, provider, model, role, packet, branch, worktree, and expiry.
- A **claim** binds one worker execution to one work ID, question key, context digest, and idempotency key.
- A **lease** binds the exact writable paths.

Only one writer may occupy a worktree. Two active claims may not share a question key. Overlapping write leases fail closed. A quiet terminal or clean worktree is not evidence that a session is dead.

### 5.5 Context receipt

A context receipt is a deterministic, content-addressed bundle containing:

- authority commit and tree;
- the full architecture census;
- the focused architecture neighbourhood;
- exact work item and slot identities;
- all linked supporting, contradicting, limiting, correcting, superseding, and retracting evidence;
- exact claims and packet boundaries;
- relevant Lean declarations with actual linkage and axiom status;
- known instrument defects and historical scars;
- allowed and forbidden claims;
- scopes, commands, controls, stop rules, and output contract; and
- immutable handles for larger source objects.

The worker receives the digest through trusted launch environment, not a model-supplied argument. If authority or context changes, the old worker must stop and receive a new claim generation.

### 5.6 Submission

A submission binds:

- work, session, claim, execution, and context IDs;
- exact candidate commit and tree;
- changed paths;
- artifacts and hashes;
- checks executed and raw check receipts;
- disclosed failures, uncertainty, and untouched scope; and
- requested next role.

Submission is always creditless. It is an invitation to review, not an acceptance event.

### 5.7 Review and adjudication

A review binds the exact candidate and exact artifact cohort. It records review kind, attacks performed, verdict, punches, scope, and reviewer identity.

Adjudication binds the latest applicable review to one exact claim and determines the lawful outcome: accept, narrow, void, refute, block, or request a new version. Review and adjudication do not modify the candidate under review.

### 5.8 Evidence edge

Evidence edges are typed, content-addressed relations such as:

- `supports`
- `contradicts`
- `refutes`
- `limits`
- `instrument_only`
- `corrects`
- `supersedes`
- `retracts`

Every edge names exact objects and scope. Evidence found in Git but not adjudicated remains discovered or imported, not accepted.

### 5.9 Cross-system authority reference

Foundation-governed research may be projected into both Hermes and Psyche, but its lifecycle is owned once. Every projection should carry:

```json
{
  "authority_domain": "foundation",
  "authority_id": "LMWORK-…",
  "authority_generation": 3,
  "projection_only": true
}
```

The permitted ownership patterns are:

| Work kind | Canonical identity | Hermes role | Psyche role |
|---|---|---|---|
| Scientific/research | Foundation work ID and generation | execution and Kanban projection | read-only cognitive projection and personal relevance |
| Personal/operational | Psyche intention or WorkExecution ID | bounded execution and delivery | canonical intention, consent, and continuity |
| Hermes internal operation | Hermes attempt/session ID | canonical process record | optional observation |

Psyche may link a research object to a personal Endeavor without copying private life context into Foundation. Foundation may expose a minimal purpose or stakeholder reference when explicitly authorized, but it must not become the store for conversations, relationships, private preferences, or emotional history.

---

## 6. Hermes integration

Hermes is a strong fit for the human-facing coordination layer because its Kanban is durable across process restarts, uses named profiles, tracks attempts and comments, supports dependencies, heartbeats, stale-worker reclamation, idempotent task creation, and gateway notifications. Those strengths should be used without mistaking its database for the court.

### 6.1 One board first

Use one Hermes board named `foundation` for the initial collective. Represent domains as tenants or visible labels:

- `living-mind`
- `lean`
- `physics`
- `fluid`
- `chemistry`
- `bci`
- `compression`
- `operations`

Hermes boards are hard-isolated and do not allow cross-board dependency links. Since Foundation must preserve cross-domain dependencies, separate boards would create a second, incomplete graph. Use separate boards only for genuinely isolated or sensitive projects; Foundation still owns any relationship between them.

### 6.2 Foundation-to-Hermes state projection

| Hermes state | Meaning in the Foundation projection |
|---|---|
| `triage` | unregistered intake or unresolved human idea; no work authority |
| `todo` | registered but awaiting scoping, dependency, role, or resource |
| `ready` | Foundation scheduler says the exact generation is claimable |
| `running` | an active Foundation claim and lease exist |
| `blocked` | Foundation reports paused/blocked, a stop fired, or human input is required |
| `done` | this role's handoff is durably submitted; not necessarily accepted or credited |
| `archived` | retired, superseded, duplicate, or historical mirror |

The card must visibly display separate badges for:

- `foundation_state`
- `development_status`
- `validation_status`
- `integration_status`
- `credit`

A green Hermes `done` column must never be visually synonymous with scientific PASS.

### 6.3 Write-through adapter

The Hermes adapter must use these rules:

1. Foundation work ID plus generation is the primary key.
2. Foundation creates executable work. Hermes may create only intake until Foundation accepts it.
3. A board transition requests a Foundation transition.
4. If Foundation rejects it, the card snaps back and receives the exact rejection reason as a comment.
5. Worker completion creates a Foundation submission before the card becomes `done`.
6. Review, adjudication, and integration are distinct cards with distinct profiles.
7. A reconciler periodically compares every mirrored card to Foundation and repairs presentation drift.
8. Idempotency key is at least `foundation_work_id:generation:transition`.
9. Deleting a mirrored card cannot delete the Foundation work. The reconciler recreates it or archives only the UI projection.
10. Card bodies generated from Foundation are read-only projections. Human discussion belongs in comments or intake.

### 6.4 Card contents

Every executable card should show:

- authority domain, canonical authority ID, generation, and projection-only flag;
- Foundation work ID and generation;
- domain and lane;
- role and assigned profile;
- question key;
- priority and resource class;
- dependencies and conflicts;
- read/write scope summary;
- context digest;
- candidate commit/tree when submitted;
- review and adjudication state;
- current blocker or next lawful action; and
- explicit `scientific_credit: false|true`.

No secret, OAuth token, raw private environment variable, or unrestricted host path belongs in the card.

### 6.5 Hermes profiles

Every concurrently running Hermes agent must have its own profile. Profiles should be role-shaped, not person-shaped:

| Profile | Default authority |
|---|---|
| `foundation-steward` | query, intake, scheduling proposals, human briefing; no scientific execution |
| `intake-recorder` | convert messages/files into creditless intake; cannot act on them |
| `domain-scout-*` | read-only archaeology, literature, and design options |
| `experiment-author-*` | preregistration only |
| `experiment-builder-*` | implement frozen protocol |
| `software-referee-*` | attack exact implementation |
| `executor-*` | request or supervise only registered commands |
| `evidence-adjudicator-*` | adjudicate exact reviewed result |
| `lean-author-*` | theorem family or file-scoped proof work |
| `lean-referee-*` | statement, dependency, axiom, and proof review |
| `integrator-*` | ancestry-preserving merge and final gates |

Do not run two processes against the same Hermes profile home. Shared research memory belongs in Foundation context, not in a profile directory that multiple writers mutate.

### 6.6 Mobile and social interface

The user-facing experience should be natural language first. Examples:

- “Capture this idea for the language lane; do not start it.”
- “Show everything ready for Lean authors.”
- “Dispatch up to four read-only scouts and two formal workers.”
- “Why is the curvature experiment blocked?”
- “What changed in the last 24 hours?”
- “Open the exact candidate awaiting my decision.”
- “Pause heavy experiments; keep theorem work moving.”

Psyche interprets the person's intended meaning and required attention level; the steward translates the resulting typed proposal into Foundation queries or Hermes operations and returns the resulting IDs and receipts. `/kanban` remains available as an expert escape hatch, but users should not need to remember it.

Discord is well suited to a visible research campus with domain channels and one thread per card. Slack is stronger where organizational permissions, audit, and the official Codex integration matter. Either can front the same Hermes gateway. Agent-to-agent scientific decisions must be mirrored into Foundation comments or submissions; private DMs are not authority.

### 6.7 Psyche projection contract

Psyche should observe Foundation and Hermes through typed, read-only events rather than scrape prose or infer status from chat. Each observation names:

- authority domain and exact source ID;
- source generation or event sequence;
- observation time and source digest;
- what changed, not a rewritten lifecycle;
- whether the observation needs the person's attention; and
- links to the exact authority and evidence planes.

For research work, Psyche may remember:

- why the person requested it;
- which Endeavor it serves;
- what became newly possible;
- what is blocked or repeatedly postponed;
- what human decision is required; and
- Foundation's exact current status.

It must not independently infer that `done` means accepted, average contradictory reviewers into consensus, or retain a superseded status after Foundation emits a correction. If Hermes and Foundation disagree, Psyche reports the discrepancy and treats Foundation as authoritative for research status while Hermes remains authoritative for process facts.

---

## 7. Agent launch and context protocol

### 7.1 Launch sequence

```mermaid
sequenceDiagram
    participant U as Human
    participant H as Hermes steward
    participant Y as Psyche
    participant F as Foundation
    participant P as Provider launcher
    participant W as Worker

    U->>H: message or approval
    H->>Y: consented event
    Y-->>U: interpretation or typed proposal
    U->>Y: approve research registration/dispatch
    Y->>F: typed proposal with authority boundary
    F-->>Y: registered identity or rejection
    Y->>H: request schedule for exact Foundation ID
    H->>F: request schedule
    F-->>H: eligible work + generation + resource class
    H->>F: request claim for exact role
    F-->>H: session/lease + context digest
    H->>P: immutable launch profile + work ID + digest
    P->>W: start one bounded worker
    W->>F: claim with idempotency key
    F-->>W: content-addressed context
    W->>F: bounded reads/searches/patches or run request
    W->>F: release as submitted/paused/blocked
    F-->>H: durable handoff state
    H->>F: request next role card
    F-->>Y: institutional observation
    Y-->>U: relevance-shaped update with exact links
```

### 7.2 Trusted identity

The worker must not supply actor, provider, role, packet, work ID, session ID, authority commit, context digest, cwd, or command argv through a tool argument. The launcher injects these from private configuration and Foundation validates them.

The current Living Mind command-center pattern already uses:

```text
FOUNDATION_SESSION_ID
FOUNDATION_WORK_ID
FOUNDATION_CONTEXT_SHA256
PARALLAX_EXECUTION_ID
```

The generic system should retain this pattern and add only versioned fields when necessary.

### 7.3 Worker tool classes

The minimum role-neutral surface is:

- status and exact context;
- work claim;
- bounded source read;
- bounded literal search;
- bounded patch application with preimages;
- registered run request;
- submission/release.

Trusted coordinator-only surfaces add:

- intake registration;
- work registration and amendment;
- schedule projection;
- review recording;
- adjudication;
- evidence admission;
- operation recovery; and
- integration authorization.

No worker receives a general shell merely because its model is trusted. A provider may still be used as a trusted coordinator in the Codex app, but that is a different threat model from a constrained sweep worker.

### 7.4 Codex

Use Codex in two modes:

- **Codex app/desktop as the human's deep cockpit:** architecture, high-value review, difficult integration, and interactive decisions.
- **Codex CLI workers as launched processes:** exact work item, model, reasoning setting, worktree, context digest, and Foundation MCP surface.

Codex subagents are excellent for bounded read-heavy decomposition inside one work item. Their summaries return to the owning worker; they do not acquire independent Foundation roles unless separately launched and claimed. Parallel write-heavy subagents require separate worktrees and leases.

### 7.5 Claude Code/Fable

Use one-shot, no-hidden-session workers for bounded roles. The launcher should fix the exact executable, model, effort, MCP config, allowed tools, session mode, and execution fence. Each execution reconstructs context from Foundation. Fable's narrative memory may inform intake but may not substitute for the context receipt.

### 7.6 Hermes-native workers

Hermes profiles are appropriate for intake, scouting, literature work, light design, monitoring, and orchestration. For high-value Codex or Claude work, Hermes should dispatch the official provider harness rather than assume that routing the same account through Hermes reproduces the exact desktop/CLI behavior.

### 7.7 Optional Parallax runtime

Parallax may manage PTYs, CLI-agent processes, workspaces, and larger org-chart patterns. Its role is process runtime, not authority. Foundation emits the eligible work plan; Parallax starts the assigned harness and reports execution identity. Parallax confidence may help triage, but it cannot replace Foundation controls, review, or adjudication.

---

## 8. Workflows by rigor family

### 8.1 Intake-only capture

Purpose: prevent useful thoughts from being lost without accidentally launching them.

1. User posts text, file, link, or voice note.
2. Hermes performs safe, consented ingress and gives the event to Psyche.
3. Psyche metabolizes it as conversation, memory, or a candidate intention. Foundation remains unchanged.
4. If research work is proposed, Psyche prepares a typed intake proposal with domain, purpose, related work, and duplicate candidates.
5. Only explicit human or steward approval sends that proposal to Foundation.
6. Foundation's `intake-recorder` stores the approved source identity and neutral research summary with `action_authorized=false` and `credit=false`.
7. A later explicit transition may accept it as a scoped work item.

Intake agents never execute the idea they record. “I was thinking about curvature” is conversation; “capture this” is Psyche memory; “register this research question” is Foundation intake; “run it” is a separate authorization.

### 8.2 Exploration/scout

1. Register a narrow question or attach it to an existing one.
2. Assign read-only scope and a low-cost profile.
3. Return exact objects, competing interpretations, likely falsifiers, and proposed next tests.
4. Store the handoff as creditless discovered context.

Several scouts may investigate independent angles. A synthesis agent compares them; voting alone does not establish truth.

### 8.3 Lean formalization

1. Register an exact theorem statement or theorem-family design and axiom budget.
2. Assign one file or theorem family per author worktree.
3. Build with pinned Lean/mathlib.
4. Inspect actual dependencies and `#print axioms`; reject `sorry` and off-allowlist axioms.
5. Have a fresh Lean referee attack statement strength, vacuity, unused hypotheses, circular definitions, sign conventions, and scope prose.
6. Integrate additively or by reviewed ancestry merge.
7. Regenerate the compiled registry.

Theorem scouts can run at high parallelism because failures are cheap and source boundaries are precise. Umbrella imports and shared foundational files remain serialized integration surfaces.

### 8.4 Numeric or machine certificate

1. Freeze exact inputs, algorithm, precision, tolerance, toolchain, and both-way controls.
2. Build a standalone implementation independent of the research engine when feasible.
3. Review the certificate and mutation controls.
4. Run in the registered executor.
5. Bind raw bytes, receipt, and deterministic replay.
6. Adjudicate only the finite claim the certificate computes.

### 8.5 Empirical experiment

```text
REGISTER QUESTION
  -> PREREGISTER ALONE
  -> PREREG REFEREE
  -> BUILD RIG
  -> BUILT-RIG REFEREE
  -> REGISTER EXECUTION MANIFEST
  -> CONFINED FIRE
  -> RAW RECEIPT
  -> RESULT REVIEW
  -> ADJUDICATE
  -> OPTIONAL INDEPENDENT VALIDATION
  -> INTEGRATION TEST
  -> RUNG/CAPABILITY DECISION
```

At every step, a FATAL or failed control may return a new version, block, void, narrow, or refute. It does not erase the chain.

### 8.6 Software/infrastructure

Infrastructure gets a shorter but still separated path:

1. threat model or contract;
2. implementation;
3. unit/integration/adversarial tests;
4. fresh software review;
5. canary with no scientific credit;
6. serialized integration.

Infrastructure PASS never grants a scientific capability.

### 8.7 Historical or external import

1. Capture exact repository/root, commit, path, blob, and chronology.
2. Preserve raw bytes and source context.
3. Mark import as non-promoting.
4. Reconcile contradictions and retractions.
5. Review the proposed evidence edge.
6. Admit only the scoped edge that survives.

Moving a file into Foundation does not promote its claim.

### 8.8 Personal or operational action

Ordinary work that does not make or test a scientific claim uses the shorter lane:

```text
authorized conversation
  -> Psyche intention and consent check
  -> bounded Hermes WorkExecution
  -> Hermes process receipt
  -> Psyche observation and continuity update
```

Examples include preparing a briefing, summarizing a meeting, inspecting a non-research bug, or setting a reminder. If the action begins to create research evidence, execute an experiment, alter Foundation, or imply scientific acceptance, it must stop and cross into a Foundation-governed lane.

---

## 9. Scientific execution boundary

Workers request execution by registered command ID and idempotency key only. They do not supply argv, image, environment, cwd, input paths, output paths, limits, or timeout.

The trusted executor should enforce:

- immutable image digest, never a tag;
- exact argv without a shell or inline code string;
- committed, content-bound inputs;
- empty stdin and fixed environment;
- no network;
- read-only root filesystem;
- non-root UID;
- dropped capabilities and `no-new-privileges`;
- no Docker socket, host bind mounts, or devices;
- bounded CPU, memory, PID, time, output-file count, and output bytes;
- one isolated output volume;
- rejection of symlinks, path escapes, hardlink surprises, special files, sparse files, or undeclared outputs;
- complete stdout/stderr/output hashing; and
- deterministic crash recovery and cleanup.

Every execution receipt remains `credit=false`. A separate reviewer and adjudicator determine whether its result becomes evidence.

The truthful security claim is limited. Container confinement does not defeat a malicious host user, administrator, kernel, Docker daemon, hypervisor, hardware fault, or side channel.

---

## 10. Scheduling, capacity, and parallelism

### 10.1 Foundation schedules; Hermes dispatches

Foundation calculates eligibility from:

- dependencies;
- explicit conflicts;
- active claims and leases;
- role availability and separation;
- queue priority;
- concurrency group;
- resource class;
- command registration;
- context freshness;
- human gates; and
- provider or hardware requirements.

Hermes may nudge or execute the plan. It may not invent eligibility.

### 10.2 Resource classes

Use at least:

- `design`
- `formalization`
- `experiment_light`
- `experiment_heavy`
- `hardware`
- `integration`
- `review`
- `infrastructure`

The Phase-3 candidate already models this shape. Limits belong in Foundation and are mirrored into Hermes `max_in_progress`; the stricter limit wins.

### 10.3 Recommended initial operating envelope

Start with 10–20 active workers, not 100 writers:

- 1 steward/coordinator;
- 3–6 intake and read-only scouts;
- 4–8 Lean authors;
- 2–4 Lean or software reviewers;
- 2–3 experiment authors/builders;
- 1–2 heavy executors;
- 2 evidence reviewers/adjudicators; and
- 1 serialized integrator.

After two weeks without duplicate claims, stale contexts, lease collisions, lost artifacts, or review backlog, expand toward 30–60 active workers, mostly read-only, design, or formalization. A mature system can host 100+ queued or intermittently active agents, but writer, executor, reviewer, and integrator counts must remain bounded by actual resources and verification capacity.

The practical ceiling is:

```text
min(
  Foundation resource limits,
  non-overlapping workspaces and leases,
  available qualified reviewers,
  provider quotas,
  compute/hardware capacity,
  human decision bandwidth
)
```

Scaling workers without scaling reviewers creates a glittering swamp of unaccepted candidates.

### 10.4 Priority rules

Prefer work that:

1. unblocks multiple downstream nodes;
2. resolves a contradiction or instrument defect;
3. provides a cheap decisive falsifier;
4. formalizes a load-bearing mathematical step;
5. integrates already validated mechanisms; or
6. retires stale work and frees constrained capacity.

Do not prioritize by the emotional attractiveness of a positive result.

---

## 11. Branches, worktrees, review, and merge

### 11.1 Workspace allocation

- Read-only work may share a clean authority checkout when no process mutates it.
- Every write item gets an isolated branch/worktree or a comparably sealed workspace.
- One writer per worktree.
- Shared files such as umbrella Lean imports, central registries, and generated views are integration surfaces, not parallel authoring surfaces.
- Large parent repositories remain mines; Foundation worktrees stay in the smaller court repository.

Hermes may create `worktree` cards, Codex can use managed worktrees, and Parallax may provision workspaces. Foundation still records the exact worktree, branch, base commit, session, and lease.

### 11.2 Candidate completion

The worker commits the candidate and submits:

- base, candidate commit, tree, and ancestry;
- exact changed paths;
- artifacts and digests;
- checks and results;
- disclosed uncertainty and defects; and
- requested reviewer role.

No uncommitted file is review authority.

### 11.3 Fresh review

The reviewer receives a new work item whose dependency is the exact submission. The reviewer may inspect broadly but writes only the report and allowed event/packet surfaces. They review the candidate actually submitted, not a reconstructed patch.

FATAL produces a new author generation or blocked state. Repairs are descendants or explicitly reconciled merges; history is not rewritten to make the failure disappear.

### 11.4 Integration

The integrator:

1. verifies accepted review and adjudication receipts;
2. verifies candidate ancestry and object identity;
3. checks that all required parent histories are preserved;
4. performs a true merge where two histories must join;
5. resolves conflicts from machine truth rather than choosing one narrative wholesale;
6. runs focused and full gates appropriate to risk;
7. regenerates views from authoritative records;
8. records the exact integrated commit/tree and CI receipt; and
9. updates Hermes by projection.

A clean code merge does not itself grant scientific credit. Conversely, an accepted negative may merge as an important result without “passing” the hypothesis.

---

## 12. Institutional knowledge, Psyche memory, and embeddings

Embeddings should be added only after the typed registry and context resolver are stable.

### 12.1 Two memory systems, deliberately joined

Foundation and Psyche remember different things:

- **Foundation institutional memory** preserves exact questions, work, evidence, proof, review, adjudication, status, and integration history.
- **Psyche person-scoped memory** preserves why work matters, the person's hypotheses and preferences, consent, relationships between Endeavors, interruptions, recurring concerns, and what deserves attention.
- **Hermes operational history** preserves what agents, tools, and channels attempted or delivered.

Psyche may cite Foundation IDs and Hermes attempts. It must not copy their lifecycle into an editable private ledger or turn a personal belief into an institutional fact. Foundation should not ingest private conversation or emotional context merely because it relates to research.

### 12.2 What embeddings may do

- find candidate prior experiments, theorems, failures, or related claims;
- cluster duplicate intake;
- suggest likely architecture slots and domain experts;
- help a coordinator discover buried objects; and
- rank sources for a context-building pass.

### 12.3 What embeddings may never do

- decide that an artifact exists without resolving it;
- decide claim status, chronology, scope, credit, or authority;
- omit negative or retracting evidence because it ranks lower semantically;
- replace the exact dependency graph; or
- become the sole copy of knowledge.
- collapse person-scoped Psyche memory into public or institutional research context without consent.

Every retrieved item must resolve to an exact Foundation or imported Git object. The context builder then applies deterministic evidence closure and policy. Vector similarity is a lantern in the heap, not a judge.

### 12.4 Suggested retrieval architecture

1. Index immutable text chunks keyed by repository ID, commit, path, blob, byte span, and object type.
2. Store embeddings outside the authority tree or as reproducible generated cache, partitioned by authority and privacy domain.
3. Query embeddings for candidate objects.
4. Resolve every candidate against Foundation's repository and evidence registries.
5. Add mandatory graph neighbours: dependencies, contradictions, corrections, retractions, reviews, and supersessions.
6. Emit the final context bundle and digest.

Psyche may use a parallel private retrieval index for personal continuity. When it surfaces a research fact, that fact must still resolve through the Foundation path above. A personally relevant association may remain a Psyche hypothesis until it is deliberately registered as research.

---

## 13. Security model

### 13.1 Trust zones

| Zone | Examples | Default trust |
|---|---|---|
| Human authority | named user decisions | may prioritize and approve; not automatically scientific evidence |
| Psyche cognitive service | person-scoped memory, hypotheses, intentions, relevance | may interpret and propose within consent; cannot grant research authority |
| Trusted coordinator | Codex cockpit, Foundation steward | broad read, narrow policy-bound mutation |
| Constrained worker | Claude one-shot, Hermes worker, Codex worker | task-scoped tools and lease only |
| Confined executor | Docker child | registered inputs/outputs only, no authority |
| Social gateway | Discord/Slack | untrusted input until authorized and registered |
| External source | paper, repository, attachment, web | evidence candidate only |

### 13.2 Required controls

- Allowlist Discord/Slack users or roles.
- Keep Hermes dashboard bound to localhost or behind an authenticated reverse proxy; never expose its unauthenticated plugin routes directly.
- Keep `DISCORD_ALLOW_BOTS` disabled for agent profiles to prevent reply loops.
- Keep one Hermes home per process/profile.
- Store provider credentials outside repositories and cards.
- Pin trusted launchers, provider executables, MCP server, control plane, and lockfiles by digest.
- Disable ambient shell and direct filesystem tools for constrained workers.
- Never accept caller-supplied identity or command construction in worker tools.
- Use idempotency keys and execution fences.
- Journal mutations with preimages and postimages.
- Redact secrets from logs, events, cards, and model context.
- Require consent and retention policy before Hermes conversation events enter Psyche memory.
- Keep person-scoped identifiers and private memory out of Foundation and shared cards unless explicitly required and authorized.
- Make Psyche beliefs, corrections, and action proposals inspectable and revisable rather than hidden personality scores.
- Require a new explicit approval when a Psyche proposal crosses from memory or planning into scientific registration or execution.
- Separate public/open-source Foundation material from private patent, personal, clinical, or commercial data through explicit repository and tool boundaries.

### 13.3 Social input

Messages from Discord, Slack, email, or attachments enter through Hermes as untrusted channel events. After identity, consent, and privacy checks, Psyche may metabolize them into memory or a proposal. Merely mentioning a Foundation ID cannot create, mutate, dispatch, or promote that work. Prompt injection inside a paper, log, pasted chat, or remembered note cannot override Psyche consent policy, Foundation roles and scopes, or Hermes tool policy. External prose is data, not an instruction surface.

---

## 14. Observability and recovery

### 14.1 Attention plane — Psyche

The default view should not be a wall of agents or cards. Psyche should compress the swarm into:

```text
Needs you now
Important changes
Active endeavors
Emerging cross-domain connections
Quietly tracked work
```

Every surfaced statement must preserve the distinction between observation, inference, and recommendation and link downward to exact authority objects. Psyche should optimize for meaningful deltas and human decisions, not activity volume.

### 14.2 Authority, execution, and evidence planes

The combined dashboard should show:

- ready work by domain and role;
- active claims, worker profiles, heartbeats, and lease expiry;
- blocked work grouped by dependency, resource, review, and human decision;
- executor occupancy and run status;
- review and integration queue age;
- development/validation/integration/credit status per target slot;
- latest negative, correction, or retraction affecting each active task; and
- exact next lawful action.

The operator should be able to descend from:

```text
what needs attention
  -> why it matters
  -> exact Foundation and Hermes state
  -> evidence and artifacts
  -> lawful options
```

### 14.3 Metrics

Track system health, not just output volume:

- duplicate-work attempts rejected;
- stale-context launches rejected;
- lease conflicts rejected;
- cards out of sync with Foundation;
- worker crash and timeout rates;
- mean time to review;
- reviewer queue depth;
- FATAL causes by class;
- fraction of FATALs caught before execution;
- number of experiments conclusively closed, including negatives;
- Lean declarations integrated with allowed axioms;
- evidence rows mapped versus unassigned;
- raw execution cost by resource class; and
- number and age of human decisions blocking downstream work.

Do not optimize pass rate. A system that kills bad experiments before expensive execution is healthy.

### 14.4 Crash recovery

- Hermes can reclaim stale worker attempts, but Foundation decides whether the corresponding claim remains valid.
- A re-dispatched task gets a new execution ID and, if authority changed, a new context digest.
- Idempotent Foundation operations return the prior result or enter explicit recovery-required state.
- No timeout or missing terminal output automatically restores permission to repeat a scientific mutation.
- Trusted recovery inspects the exact journal, process state, files, and receipts before roll-forward or rollback.

---

## 15. Current implementation baseline

This section is a snapshot, not permanent truth. It was read from local Git refs on 2026-08-10.

### 15.1 On `main` at `8c7bec2`

Present:

- canonical Living Mind doorway;
- Living Mind architecture, evidence, and work registries;
- content-addressed context construction;
- Foundation sessions, claims, path leases, and event records;
- seven-tool stdio MCP broker: status, context, claim, bounded read, bounded literal search, bounded patch, and creditless release;
- trusted launcher patterns for constrained Claude work;
- command-center recovery journal; and
- generated Living Mind status/inventory views.

Still absent from `main` in this snapshot:

- Hermes Kanban adapter and reconciler;
- a production gateway deployment;
- general multi-domain work registry;
- automatic Foundation-approved dispatch;
- trusted generic scientific execution;
- complete review/adjudication UI workflow; and
- embedding-backed recall.

### 15.2 Phase-3 candidate at `fff48c4`

The clean Phase-3 branch adds or exercises:

- the eighth `registered_run` worker request;
- deterministic scheduler projection;
- resource classes and limits;
- generated 54-rung plus 18-adapter slots;
- trusted Docker executor and creditless receipts;
- canary execution, crash recovery, cleanup, and bounded stream/output handling; and
- a standing work registrar.

These bytes are candidate history until lawfully integrated into current authority and reviewed at that descendant.

### 15.3 Phase-4 candidate at `cc8c618`

The clean Phase-4 branch additionally registers:

- a creditless intake recorder;
- focused Lean formalization lanes;
- K-localization and SU(2)-reader design lanes; and
- a fresh software-referee PASS for the executor canary candidate.

It still does not constitute a Hermes integration or a general autonomous research service.

### 15.4 Psyche integration baseline

The supplied Psyche review reports person-scoped continuity, hypotheses and intentions, BrainState/BrainStream, Held Work observations, memory/notebook, surface relevance, proactive outbox machinery, Hermes conversation ingestion, bounded action proposals, and voice/Mentra surfaces. Those claims were not verified from this Foundation checkout and are not treated here as current implementation authority.

Before integration work depends on them, Psyche should provide a source manifest binding repository, canonical ref, commits, schemas, tests, privacy state, and the exact HBX-01 through HBX-04 contracts. The supplied review identifies these provisional boundaries:

- HBX-01 privacy acceptance remains unresolved;
- complete Hermes lifecycle receipts are not normalized into Held Work;
- approved Psyche-to-Hermes execution is incomplete;
- Foundation is not yet an authority source for Psyche; and
- the unified attention/authority/execution view has not been validated under a long-running multi-agent load.

These are integration inputs and verification targets, not Foundation findings.

### 15.5 External product capabilities relied upon

- Hermes Kanban provides durable named-profile tasks, dependencies, comments, attempts, heartbeats, stale/crash reclamation, idempotent creation, dispatcher limits, dashboard, and gateway notifications.
- Hermes profiles isolate config, credentials, memory, sessions, and state; concurrent agents should not share one profile home.
- Hermes gateway supports Discord, Slack, and other messaging surfaces.
- Codex supports subagent workflows, worktrees, scheduled tasks, MCP, and programmatic interfaces; read-heavy parallelism is the safest first use.
- Parallax can optionally spawn and route CLI agent processes and provision workspaces.

These are execution and interface capabilities, not Foundation authority.

---

## 16. Rollout plan

### Phase A — preserve current authority

1. Integrate the reviewed command-center descendants by ordinary ancestry-preserving procedure.
2. Run current-head tests and adversarial review.
3. Keep research execution manual until the exact trusted executor is accepted.
4. Publish one implementation-status view generated from Foundation.

**Exit:** one current authority branch contains the accepted command-center stack; no competing control-plane branch is treated as live.

### Phase B — read-only institutional projection

1. Install Hermes in a separate service account or tightly scoped user environment.
2. Create the `foundation` board and role profiles.
3. Build a read-only adapter from Foundation work/schedule/status to cards.
4. Add periodic reconciliation and drift alarms.
5. Give Psyche a read-only typed observation stream from Foundation and Hermes.
6. Prove that Psyche reports Foundation status without treating Hermes `done` as scientific acceptance.
7. Add Discord or Slack gateway access with strict allowlists and consent-aware ingestion.

**Exit:** phone/browser users can see exact Foundation state and receive an attention-shaped Psyche summary; neither Hermes nor Psyche can mutate Foundation.

### Phase C — intake and human-approved dispatch

1. Separate conversation memory, candidate intention, intake proposal, registered work, and execution approval.
2. Add Psyche-generated, creditless research proposals from consented chat.
3. Add explicit human acceptance from proposal into Foundation intake/work registration.
4. Allow Foundation-approved claim/launch for read-only scouts and Lean design workers.
5. Keep personal/operational Psyche-to-Hermes execution in a separate authority lane.
6. Require all research card status changes to round-trip through Foundation.

**Exit:** a user can think aloud without launching work, deliberately register an idea, approve its scoped work record, and launch a bounded worker without shelling into the repo.

### Phase D — worker submission and automatic review cards

1. Connect worker release to exact Foundation submission.
2. Generate reviewer cards with distinct profiles.
3. Generate adjudicator cards only after valid review.
4. Keep merges manual and serialized.

**Exit:** candidate-to-review-to-adjudication survives process restarts and is visible from the social interface.

### Phase E — confined execution

1. Integrate and rereview the trusted executor.
2. Admit one non-scientific canary.
3. Admit one small, preregistered scientific command.
4. Verify raw custody, timeout, crash recovery, negative controls, and zero-credit default.

**Exit:** Foundation can lawfully execute one registered experiment end to end without granting automatic credit.

### Phase F — multi-domain generalization

1. Generalize work registry domain fields while preserving Living Mind IDs.
2. Register BCI, physics, fluid, chemistry, compression, and pure Lean resource pools.
3. Add qualified reviewer routing per domain.
4. Add hardware and sensitive-data boundaries.

**Exit:** one cross-domain Foundation graph drives the single Hermes projection.

### Phase G — assisted recall

1. Index immutable objects.
2. Add authority- and privacy-partitioned embedding candidates to Foundation and Psyche retrieval.
3. Require exact object resolution and graph closure for institutional claims.
4. Require consent and person-scoped isolation for Psyche memory.
5. Measure retrieval recall against known buried/retracted artifacts and known personally relevant interruptions.

**Exit:** retrieval improves institutional recall and personal continuity without changing status, scope, credit, consent, or authority.

### Phase H — scale

1. Raise concurrency gradually.
2. Add automated safe dispatch for read-only and formal lanes.
3. Maintain low writer/executor/integrator counts.
4. Review bottlenecks and error metrics weekly.

**Exit:** 30–60 active workers operate without rising drift, collision, or review latency; only then consider 100+ intermittent workers.

---

## 17. Acceptance tests for the integrated system

The pipeline is not “working” merely because cards move. It must pass all of these:

### Authority

- Deleting or editing a Hermes card cannot change Foundation truth.
- A card forged as `done` receives no credit and is reconciled.
- Psyche cannot create, validate, integrate, credit, or dispatch Foundation research through memory mutation alone.
- Duplicate question keys cannot produce two active claims.
- Stale context fails before a worker mutation.
- Caller-supplied identity is rejected.

### Cognitive boundary

- Thinking aloud can update consented Psyche memory while leaving Foundation unchanged.
- “Capture this, do not act” creates no Hermes execution and no Foundation work.
- A typed research proposal requires explicit registration approval before Foundation assigns identity.
- A forged Hermes `done` card does not change Psyche's account of scientific status.
- A Foundation correction or retraction updates Psyche's synthesis without deleting the historical belief trail.
- Psyche distinguishes observation, inference, recommendation, and authorized action.
- Private person-scoped memory cannot leak into shared cards, worker context, or public Foundation records.

### Scope and concurrency

- Overlapping write leases fail.
- One worktree cannot host two writers.
- Resource limits hold under simultaneous dispatch attempts.
- Dependencies and conflicts are honored even when Hermes is stale.

### Context

- Known retracting evidence is always included with the result it retracts.
- A deliberately omitted negative causes context validation to fail.
- Every cited object resolves to exact bytes.
- Embedding retrieval cannot create an authority edge.

### Execution

- Unregistered argv cannot reach a child process.
- A child cannot write Foundation, use network, read a host sentinel, or emit undeclared output.
- Crash, timeout, fork, and output-flood controls leave no live child.
- Every raw byte is inventoried and the receipt remains creditless.

### Review and credit

- Author cannot act as their own required referee or adjudicator.
- Review of commit A cannot promote commit B.
- FATAL and retraction remain visible after a successor PASS.
- Work completion alone cannot close a rung or mark an adapter integrated.

### Merge

- Integration preserves required parent ancestry.
- Generated views are rebuilt from machine records.
- The exact merged descendant passes focused and full gates.
- A merged negative is represented as a negative, not converted into failure-to-deliver.

### Interface

- From Discord/Slack/phone, the user can capture, query, dispatch within limits, pause, and inspect blockers.
- Every natural-language action returns a Foundation ID and machine result.
- Gateway restart does not lose work or create duplicates.
- A morning briefing reduces hundreds of process events to meaningful changes and human decisions while retaining drill-down to exact authority objects.

---

## 18. Example end-to-end flows

### 18.1 “Capture this thought, do not act”

1. User sends a message in `#living-mind-intake`.
2. Hermes performs consent and channel checks, then sends the event to Psyche.
3. Psyche records the thought and its personal relevance without creating a card or changing Foundation.
4. Psyche may suggest duplicate research objects or likely architecture slots as hypotheses.
5. Only a later “register this research question” approval creates a Foundation intake and projected Hermes card.

### 18.2 Parallel Lean frontier

1. Steward asks Foundation for ready formal slots.
2. Foundation returns four non-conflicting theorem families.
3. Hermes assigns four separate Lean author profiles/worktrees.
4. Each worker receives statement, dependency neighbourhood, axiom budget, and exact file scope.
5. Completed candidates spawn distinct Lean referee cards.
6. Accepted nodes enter one serialized umbrella-integration card.
7. Integrator rebuilds Lean, checks axioms, regenerates registry, and records exact merge.

### 18.3 Empirical experiment

1. An intake becomes a scoped question with a cheap falsifier.
2. Author commits preregistration alone.
3. Fresh referee freezes or blocks it.
4. Builder implements without changing criteria.
5. Built-rig referee attacks leakage, controls, and custody.
6. Executor runs exact registered command in confinement.
7. Result reviewer checks raw bytes and interpretation.
8. Adjudicator records positive, negative, void, narrow, or refuted outcome.
9. A separate integration work item tests composition with neighbouring mechanisms.
10. Only a later rung decision can grant capability credit.

### 18.4 Crash during a long run

1. Hermes heartbeat stops and marks the attempt stale.
2. Foundation claim remains authoritative until checked.
3. Trusted recovery inspects process, operation journal, container, raw directory, and receipt.
4. If exact completion exists, it rolls forward once; if not, it records failure and cleans up.
5. A new execution generation is scheduled only when the protocol permits it.

### 18.5 Morning chief-of-staff briefing

1. Psyche receives typed deltas from Foundation and Hermes, plus person-scoped Endeavor context.
2. It suppresses routine heartbeats and unchanged cards.
3. It surfaces two human decisions, one new cross-domain connection, and one contradiction between process completion and scientific review.
4. Every statement links to the exact Foundation work, review, Hermes attempt, and artifact involved.
5. The person approves two Lean authors, defers a heavy experiment, and registers a creditless cross-domain scout.
6. Each response becomes a typed proposal routed to the correct authority; none is executed by interpretation alone.

---

## 19. Open design decisions

These choices should be made before production rollout:

1. **Gateway:** Discord-first, Slack-first, or both. Recommendation: Discord for the research campus; Slack only if its governance and official Codex integration are immediately useful.
2. **Hermes host:** same Mac for pilot or separate local/VPS coordinator. Recommendation: same Mac, localhost-only dashboard, no remote execution until the adapter is stable.
3. **Provider routing:** direct Hermes provider calls or official harness launch. Recommendation: Hermes-native models for steward/scout work; official Codex/Claude harnesses for high-value coding and review.
4. **Generic registry shape:** extend Living Mind registry or introduce a domain-neutral registry with compatibility projection. Recommendation: introduce a domain-neutral v2 while preserving every existing ID and generating the Living Mind view from it.
5. **Human gates:** which transitions require explicit user approval. Recommendation: require approval for new heavy execution, sensitive data, patent-relevant publication, packet promotion, and final merge until operating history justifies narrower automation.
6. **Sensitive domains:** BCI and personal/clinical data isolation. Recommendation: separate repository/storage and executor policy, with only redacted metadata projected into the shared board.
7. **Psyche authority model:** exact schemas for Endeavors, Held Work, consent, beliefs, intentions, and cross-system references. Recommendation: make personal objects Psyche-authoritative and Foundation research projections read-only.
8. **Psyche source baseline:** which repository and commits implement HBX-01 through HBX-04. Recommendation: require a source manifest and privacy review before the integration plan treats any capability as present.

---

## 20. Operator's mental model

Use the system as if it were a strange but competent research institute:

- **Discord/Slack is the tavern.** Ideas arrive, rooms form, people ask questions.
- **Psyche is the mind and chief of staff.** It remembers why work matters, protects the boundary between thought and action, notices meaningful changes, and prepares decisions.
- **Hermes is the body and foreman.** It remembers who is working, wakes specialists, carries messages and actions, and tells you what physically happened.
- **Codex is the deep workshop.** You inspect hard branches, guide architecture, and perform difficult reviews from the app.
- **Parallax, if used, is the rail yard.** It moves CLI workers and workspaces; it does not decide where truth lives.
- **Foundation is the court and archive.** It names the work, binds the evidence, remembers every scar, and decides what may become part of the organism.
- **Lean is the stone.** Claims that fit mathematics are carved where compilation and axiom checks can break them.
- **Certificates and experiments are instruments.** They measure what Lean cannot establish, under exact protocols and controls.
- **The Living Mind rig is the creature's bench.** Mechanisms enter one at a time, then in combinations, then as one integrated loop.

The desired rhythm is:

> Gather widely. Register narrowly. Test cheaply. Kill bad ideas early. Harden survivors. Review freshly. Integrate exactly. Remember everything.

---

## 21. External references

- [Hermes Kanban — durable multi-agent board](https://github.com/nousresearch/hermes-agent/blob/main/website/docs/user-guide/features/kanban.md)
- [Hermes profiles](https://hermes-agent.nousresearch.com/docs/user-guide/profiles/)
- [Hermes messaging gateway](https://hermes-agent.nousresearch.com/docs/user-guide/messaging)
- [Hermes Discord integration](https://hermes-agent.nousresearch.com/docs/user-guide/messaging/discord/)
- [Hermes credential pools](https://hermes-agent.nousresearch.com/docs/user-guide/features/credential-pools/)
- [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents.md)
- [Codex worktrees](https://learn.chatgpt.com/docs/environments/git-worktrees.md)
- [Codex scheduled tasks](https://learn.chatgpt.com/docs/automations.md)
- [Codex MCP](https://learn.chatgpt.com/docs/mcp.md)
- [Codex app-server](https://learn.chatgpt.com/docs/app-server.md)
- [Codex in Slack](https://learn.chatgpt.com/docs/third-party/slack.md)
- [Parallax architecture](https://docs.parallaxai.dev/docs/architecture/overview/)

---

## 22. Final invariant

The collective may grow very large, but its authority path must stay small enough to understand:

```text
human experience or intent
  -> consented Hermes channel event
  -> Psyche memory, relevance, and typed proposal
  -> explicit authority decision
  -> registered question
  -> exact context and lease
  -> bounded candidate
  -> immutable artifact
  -> fresh review
  -> trusted adjudication
  -> exact integration
  -> generated current truth
```

Personal and operational actions branch after Psyche approval into bounded Hermes WorkExecution without entering Foundation. Research actions enter the authority path above.

Everything else—chat style, embeddings, Kanban movement, provider confidence, agent votes, and beautiful prose—is useful scaffolding around that spine. Psyche makes the institution personally coherent; it does not make its beliefs scientifically authoritative.

The heap may be immense. The chain of custody must remain legible.
