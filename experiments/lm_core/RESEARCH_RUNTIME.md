# Minimum viable research runtime

`researchctl` is a deliberately small operational layer over `foundationctl`.
Foundation remains the system of record; this layer decides how much autonomy a
coordinator may exercise without changing the activation-bound authority kernel.

The defaults are intentionally boring:

- `researchctl hypotheses` validates and lists the domain/subdomain hypothesis
  spine. Hypothesis state is reviewed synthesis, never a side effect of command
  exit status. New registrations use manifest schema v2 and name exactly one
  primary hypothesis plus any secondary test, control, replication, instrument,
  discriminator, formalization, or verification links. Historical v1 manifests
  remain readable but cannot be newly registered.
- `researchctl register MANIFEST` compiles the concise, closed
  [`research_manifest.schema.json`](research_manifest.schema.json) input into a
  full v2 WorkSpec. It derives identity, custody roles, safe environment, and a
  dedicated receipt root; `--dry-run` changes nothing.
  Registration may be invoked from an agent worktree: manifest bytes come from
  that caller, while authority, publication, and fast-forward use the one clean
  symbolic-main worktree. Referenced experiment source must already exist on
  that clean main snapshot.
- `researchctl plan` selects nothing. Use `--work ID` for one explicit item or
  `--auto` to opt into at most three ready items.
- After compatibility release, the planner reapplies global, resource-class,
  and concurrency-group limits. Unknown custom groups default to one lane, so
  compatibility cannot smuggle duplicate or heavy work around capacity.
- Frozen legacy rows are historical provenance, not permanent occupancy. The
  planner releases a row with no live, unexpired legacy claim; a live claim
  restores its exact conflict. Malformed claim state fails closed.
- `researchctl review-budget --work ID --kind software --check` permits one
  initial review and one correction. It exits `42` when that budget is spent.
- `researchctl withdraw` records an append-only operational stop before a
  Candidate exists. `resume` appends a new state; it never deletes the scar.
- Operational withdrawal does not pretend to be a scientific Decision. It
  suppresses dispatch while preserving Foundation's authority boundary.

Typical use:

```console
./researchctl hypotheses --domain living_mind --state open --json
./researchctl hypotheses --id LMHYP-0004 --json
./researchctl register experiments/my_probe/experiment.json --dry-run --json
./researchctl register experiments/my_probe/experiment.json --json
./researchctl plan --work lmw2-0123456789abcdef0123456789abcdef
./researchctl plan --work lmw2-0123456789abcdef0123456789abcdef \
  --acknowledge-grandfather
./researchctl plan --auto --max-auto 2
./researchctl review-budget --work lmw2-0123456789abcdef0123456789abcdef \
  --kind software --check
./researchctl withdraw --work lmw2-0123456789abcdef0123456789abcdef \
  --actor coordinator --reason "pre-candidate contract is impossible"
./researchctl resume --work lmw2-0123456789abcdef0123456789abcdef \
  --actor coordinator --reason "replacement contract is registered"
```

This remains an operational layer rather than a second authority kernel. The
one-shot broker establishes normal Foundation custody, runs one exact command,
and writes an operational receipt. For a single-command WorkSpec with exactly
one dedicated receipt write root, it also seals the source and receipt in a
Foundation Candidate and publishes that Candidate before producer custody
closes. A failed command gets an honest red Candidate so an independent software
reviewer can issue FATAL. Use `--no-seal-candidate` only for an explicitly
operational probe. If the actual sanitized environment does not reproduce the
registered environment digest, execution remains operational evidence and the
Candidate is explicitly deferred.

```console
./researchctl run --work WORK_ID --command COMMAND_ID --timeout 900
./researchctl status --work WORK_ID --json
./researchctl stop --work WORK_ID --actor coordinator --reason "operator stop"
```

Each run gets an isolated branch/worktree and a v2 running-activity record.
Ordinary runs use a Foundation builder session; scientific runs use the packet's
separate executor identity and cannot lease or publish the producer's Candidate.
It never retries unless `--allow-new-attempt` is explicit. Scientific WorkSpecs
are strictly one-shot and reject that override. A later `main` commit does not
reset the one-shot rule, and automatic planning suppresses work with an existing
command receipt. Output defaults to 16 MiB per stream, free disk defaults to 5 GiB, and
timeouts are mandatory. Run worktrees are preserved because they may contain
experimental data. Full CI remains reserved for release, authority, recovery, or
explicit forensic gates; focused experiment checks remain the default.

New WorkSpec publication rejects any declared write path that the current
`LM-CORE-RIG` packet and its execution role cannot lease. Immediately before a
registered run, `researchctl` also requires Foundation's read-only launch
preflight, bound to the exact active WorkSpec digest, command, actor, commit, and
tree. The packet/role predicate runs first, so a stranded formal scope is refused
before context construction, isolated-worktree creation, or Lean-cache cloning.
Engineering retries still require explicit `--allow-new-attempt`; the same flag
remains categorically invalid for scientific WorkSpecs.

Formalization runs use a separate resource class. Before opening producer
custody, the broker verifies canonical `.lake` with `ci/lean_cache.py`, creates a
copy-on-write clone in the isolated worktree, and verifies that clone again.
Formal manifests separately bind the login-home Elan toolchain while keeping the
child's ordinary `HOME` sanitized; non-formal environment identities do not
change.
There is no physical 13 GiB copy fallback and no network fallback. A missing,
stale, or non-cloneable cache stops at preflight without spending command custody.
The formal source itself must already be present in the registered clean-main
snapshot; agent authoring remains an ordinary, separately scoped engineering
step before registration.

Successful registration worktrees are different: they contain only bytes that
have already been committed and fast-forwarded to `main`, so the registrar
removes its own temporary worktree and branch. A failed registration worktree is
preserved and reported for diagnosis. Registration never deletes experiment run
worktrees or their data.

The deliberate MVP boundary is narrow. The concise manifest therefore exposes
one top-level command. That driver may perform a complete multi-step experiment;
the boundary gives the run one timeout, receipt, and Candidate. Legacy
multi-command WorkSpecs are executed one command at a time but
their Candidate seal is deferred until a group executor can place every focused
receipt in one Git tree. Review and Decision remain separate custody: the
producer cannot review or approve its own Candidate. `researchctl status --json`
reports whether the Candidate was published, deferred, or failed.

## Bounded engineering fast path

One engineering Work may qualify exact source bytes and request their protected
activation when both acts use the same closed inventory, claim ceiling, and
focused test command. Seal one Candidate, publish one independent software
Review, and let one terminal Decision make the activation grant. This fast path
never grants scientific credit or authority to run science, publish or recover a
result, or alter a publication fence.

After the Candidate bytes are frozen, independent contract, preregistration, and
software audits may run in parallel, but their immutable objects publish
linearly from one Git tip. Do not add a receipt-only activation Work, duplicate
dry-run or checker pass, or route audit without a concrete blocker. Successful
clean registration worktrees may be removed after verifying that no process is
using them; preserve failed, dirty, and experiment-run worktrees.

## Scientific result publication

Scientific execution and result publication are separate custody steps. Run an
already registered scientific WorkSpec with its pre-existing producer Candidate
and `--no-seal-candidate`. A distinct trusted coordinator may then transport the
completed corpus into Git and append one immutable v2 RunReceipt:

```console
./researchctl run --work WORK_ID --command COMMAND_ID \
  --timeout 172800 --no-seal-candidate --json
./researchctl publish-result --work WORK_ID --run RUN_ID \
  --actor RESULT_PUBLISHER --json
```

The publisher accepts no caller-supplied evidence paths or digests. A reviewed
protocol adapter derives them from the exact WorkSpec command and operational
receipt. It rejects a partial, mutable, linked, mismatched, truncated,
over-quota, or replayed corpus; checks the Candidate inventory, dependency
Decisions, authority/source ancestry, separate executor, lease claim, runtime,
streams, result chain, and complete corpus Merkle root; then makes exactly two
Git commits. The first commits the corpus and credit-false custody manifest. The
second publishes the existing content-addressed RunReceipt object. Neither
commit grants scientific credit. A fresh result reviewer and terminal Decision
remain mandatory.

The current reviewed adapter set contains only the two-slot delay-covariance EP
V4 protocol ID. Other scientific manifests may still be registered and reviewed,
but their projection reports `scientific_completion_supported=false` and the
publisher refuses them until a protocol-specific seal adapter is reviewed. A
scientific run also caps each stdout/stderr stream at 64 MiB so every successful
operational receipt remains publishable under the same bounded transport.

Publication uses an append-only O_EXCL fence and hash-chained journal. If the
process dies between durable stages, recovery only rolls forward the same
operational-receipt identity:

```console
./researchctl recover-result --work WORK_ID --run RUN_ID \
  --actor RESULT_PUBLISHER --json
```

Recovery never deletes or replaces a lease, corpus, incident, commit, or receipt.
An execution failure or publisher-detected corruption is preserved as a sealed,
scientific-credit-false incident; an exit-zero corrupt corpus does not receive a
RunReceipt.

This implementation changes activation-bound RunReceipt semantics and schema:
the public environment mapping is reconstructed and bound to the WorkSpec digest,
and the exact command digest is checked. It therefore remains fail-closed until
an independent software Review, Decision, integration, and explicit Living Mind
v2 activation/cutover successor bind the new bytes. No current activation file is
modified by this implementation.

Large scientific corpora require room for both the worktree files and Git's
durable object copy. For the 10–12 GiB EP V4 envelope, plan roughly 36–40 GiB of
free space before launch; the historical 20 GiB preflight is not enough worst-case
headroom for publication. The publisher validates custody only. It does not run
frozen seeds, interpret a terminal scientific status, review a result, or grant
EP, device, Nursery, or capability credit.
