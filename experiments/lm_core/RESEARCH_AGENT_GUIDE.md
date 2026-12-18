# Research agent guide

This is the short, provider-neutral entrance for experimental work. Codex,
Fable, Hermes, another agent, or a human follows the same five operations:

```text
sweep prior art -> register -> plan -> run -> independently review
```

Foundation keeps identity, evidence, and credit. `researchctl` performs bounded
operational work. The experiment remains ordinary repository code: no agent
needs to understand activation recovery, authority epochs, the legacy MCP
broker, or the full program ledger to test one scoped hypothesis.

## Save an insight before it becomes an experiment

Intake is the canonical research inbox. Any agent or human can preserve a
question, observation, possible mechanism, formalization direction, or future
experiment without pretending it is ready to execute. A hypothesis link is
helpful but optional at intake time.

Create a concise proposal JSON containing only `title`, `summary`, `domain_id`,
and `subdomain_id`. `work_kind` (default `architectural`), `priority` (default
`P2`), and the arrays
`hypothesis_ids`, `success_criteria`, `risks`, `suggested_read_paths`, and
`suggested_write_paths` are optional. Preview and add it with:

```bash
./researchctl intake add path/to/proposal.json \
  --actor AGENT_OR_HUMAN_ID --provider openai --dry-run --json
./researchctl intake add path/to/proposal.json \
  --actor AGENT_OR_HUMAN_ID --provider openai --json
./researchctl intake list --json
./researchctl intake check --json
```

The add operation compiles the proposal into an immutable, content-addressed
record under `program/research_backlog/`. The unified list also projects
preserved historical intake without rewriting it. Every intake record is
explicitly `action_authorized=false`, `execution_authorized=false`, and
`credit=false`. Promotion into executable Work remains a separate scoping and
registration act. The older `researchctl backlog` spelling remains a
compatibility alias; new callers should use `researchctl intake`.

## 1. Choose the hypothesis and experiment tier

Inspect the live spine first:

```bash
./researchctl hypotheses --json
./researchctl hypotheses --domain living_mind --subdomain sequential_memory --json
```

Every new manifest (schema v2) names exactly one primary hypothesis and may
name secondary hypotheses. The link says whether the work tests, replicates,
controls, instruments, discriminates, formalizes, or verifies it. A green
command records execution; it never changes hypothesis state. Support,
opposition, or refutation requires an explicit result synthesis.

| Type | Use it for | Default review | Credit boundary |
|---|---|---|---|
| `toy` | A small lattice, mechanism probe, counterexample, or directional check. | One independent software/results sanity review. | Development evidence only. |
| `engineering` | A tool, harness, adapter, metric, or implementation change. | Independent software review. | No scientific claim by itself. |
| `formal` | A focused Lean definition, lemma, theorem, or formal counterexample. | Software/formal review; run the named focused Lean command. | Formal credit still comes from the compiled registry. |
| `scientific` | A result intended to support or reject a scientific claim. | Contract, preregistration, software, and result review with a separate executor. | Full scientific completion remains partly manual in the current MVP. |

Start with `toy` unless the result is intended to carry scientific credit. A
toy can be promoted later through a new scientific registration; its original
status does not inflate merely because it was interesting.

## 1b. Sweep prior art before you freeze the design

The program has a large heap of proofs, verdicts, preregistrations, intake
items, and negative results, much of it older than any one agent's memory.
Designs that skip it reinvent mechanisms, duplicate finished work, or test a
question a theorem already settles. LIVING_MIND.md already requires checking
the central ledger and the all-ref audit before a new experiment; this step
makes that check an artifact that registration binds and review attacks.

Before registering, write `PRIOR_ART.md` in the experiment directory (inside
the manifest's `read_paths`, so the WorkSpec content-binds it). Search with no
date limit across four modalities: the Lean kernel (`Foundation/`), the ledger
(`docs/`, intake, protocols, hypotheses, reconciliation Reviews and
Decisions, `program/`), experiments and the off-main heap (all of
`experiments/`, the all-ref audit, `git log --all`), and the parent research
repository. Use these headings:

1. **Verdict first:** does prior work already answer, contradict, or reshape
   this experiment? Name any duplicate.
2. **Scope searched:** exactly what each modality covered and did not cover.
   A search that missed something reports its scope; absence from one
   checkout is not absence from Foundation.
3. **Results that prove, disprove, clarify, or limit the question**, typed with
   the evidence-edge vocabulary and cited as `path:locator` with their status.
4. **Mechanisms available:** use each one, or decline it with a reason.
5. **Duplicates and near-duplicates:** earlier preregistrations, intake items,
   and hypotheses, and how this work differs.
6. **Do-not-do constraints:** Lean no-go results, refuted designs, and
   negative results.
7. **Consequences for the design:** what changed because of the sweep.
8. **Completeness critique:** what a further search should still check.

The reusable multi-agent sweep is `.claude/workflows/prior-art-sweep.js`: four
searchers, one per modality, a skeptical verifier per searcher, and a
synthesizer. Pass it `experiment_paths`, `question`, and `topics`. A sweep that
runs after registration says so, and informs interpretation and review only.

## 2. Register one small manifest

Copy [`research_manifest.example.json`](research_manifest.example.json), then
state one question, one primary hypothesis link, one claim ceiling, exact
read/write scope, scheduling class, and one top-level command. Preview it first:

```bash
./researchctl register path/to/experiment.json --dry-run --json
./researchctl register path/to/experiment.json --json
```

The top-level command is the experiment driver. It may perform several internal
steps—generate fixtures, run treatment and controls, compute the frozen metric,
and write a result—as one bounded execution. Registration derives the work ID,
safe environment digest, role separation, receipt directory, immutable
WorkSpec, generated views, and clean-main integration. The input manifest is
committed beside the WorkSpec.

Registration is intentionally opinionated:

- one command means one timeout, one attempt receipt, and one Candidate seal;
- output files must remain inside declared write paths;
- the command runs in an isolated Git worktree;
- no automatic retry occurs;
- failed commands remain evidence and can receive a FATAL review; and
- a successful registration grants permission to try, not scientific truth.

## 3. Schedule and run

```bash
./researchctl plan --work WORK_ID
./researchctl run --work WORK_ID --timeout 900 --json
./researchctl status --work WORK_ID --json
```

For bounded autonomy, a coordinator may select up to three ready, nonconflicting
items by default:

```bash
./researchctl plan --auto --max-auto 3 --json
```

Parallelism is determined by path conflicts, declared conflicts, concurrency
group, resource class, and current activity—not by agent brand. Separate
worktrees keep unrelated toy, engineering, scientific, and formal jobs apart.
Disk and compute remain physical limits.

## 4. Review without building a review mill

The default budget is two reviews per review kind: one attack and one corrected
recheck. A review that finds a real defect is useful; it should not recursively
redesign the control plane. Classify findings:

- **experiment defect:** fix the experiment once, then recheck;
- **claim narrowing:** preserve the result and lower its wording or tier;
- **control-plane defect:** withdraw this work and open a separate engineering
  task; do not repair the operating system inside the experiment review; or
- **nonblocking improvement:** record it for later.

```bash
./researchctl review-budget --work WORK_ID --kind software --check
./researchctl withdraw --work WORK_ID --actor coordinator --reason "bounded reason"
```

Every review also runs the attack `PRIOR_ART_COVERAGE`: the reviewer checks
that `PRIOR_ART.md` exists and was written before the freeze, then runs its own
spot-searches for prior work on the same mechanism. Missing a prior result that
proves, disproves, or duplicates the registered question is a P1 punch; a
missed mechanism or constraint that would have changed the design is P2.

No experiment gets unlimited adversarial rounds. Authority-kernel changes,
releases, and forensic recovery may use stronger gates because their blast
radius is different.

## Entry-point map

| Entry point | Read when | Status |
|---|---|---|
| [`AGENT.md`](../../docs/governance/AGENT.md) | Starting any Foundation task. | Repository-wide operating rules. |
| [`LIVING_MIND.md`](../../docs/research/LIVING_MIND.md) | Locating authoritative Living Mind state and credit. | Canonical human doorway. |
| This guide | Designing or running an ordinary experiment. | Canonical experimental workflow. |
| `./researchctl intake` | Saving or triaging a research insight before execution scope exists. | Canonical inert research inbox. |
| [`RESEARCH_RUNTIME.md`](RESEARCH_RUNTIME.md) | Operating details, limits, receipts, and recovery. | Current runtime reference. |
| [`research_manifest.schema.json`](research_manifest.schema.json) | Writing a registration manifest or integration. | Machine input contract. |
| [`command_center/README.md`](command_center/README.md) | Maintaining legacy MCP, low-level Foundation authority, or confinement. | Specialist control-plane reference, not experiment onboarding. |
| [`program/README.md`](../../program/README.md) | Editing claims, packets, durable events, or formal lifecycle authority. | Full low-level governance reference. |
| `docs/HERMES*DESIGN*` | Integrating a future external coordinator/runtime. | Design proposals; not current execution authority. |
| [`../../docs/HERMES_FOUNDATION_ADAPTER_CONTRACT_2026-08-22.md`](../../docs/HERMES_FOUNDATION_ADAPTER_CONTRACT_2026-08-22.md) | Connecting a board or process foreman to current Foundation work. | Implemented read-only projection and trusted-launch preparation contract. |
| `generated/` and `program/living_mind/work_objects/` | Checking current truth. | Machine-derived/current authority. |

When prose conflicts with machine state, machine state wins. When two prose
entry points disagree, this guide governs ordinary experiments and
`program/README.md` governs authority maintenance.

## Current MVP boundary

Ready now: concise registration, bounded scheduling, isolated one-shot
execution, operational receipts, automatic single-command Candidate sealing,
failure preservation, review budgets, stop/withdraw/resume, and concurrent
nonconflicting work.

Still missing: automatic publication of independent Reviews and Decisions,
scientific RunReceipt/result completion, grouped multi-command Candidate
sealing, a network service for remote agents, and Hermes repository transport.
Those are adapters around this workflow, not reasons to stop toy or engineering
experiments today.
