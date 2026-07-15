# Semantic ear–mouth v1.5 preregistration referee — 2026-07-15

**Verdict:** **FATAL**

**Review kind:** preregistration

**Exact pre-report integration candidate attacked:**
`541745a3f2dc2b358ea950509100a52caf4816e7`

**Exact v1.5 author content commit:**
`7176e5b47118b7dd357d84c263f503bd79bbadcb`

**Exact four-receipt freeze cohort:**

1. `20260713T151844Z-LM-SEMANTIC-EAR-MOUTH-artifact-5120eaed64f3`
2. `20260713T154234Z-LM-SEMANTIC-EAR-MOUTH-artifact-e62e782b7766`
3. `20260713T163001Z-LM-SEMANTIC-EAR-MOUTH-artifact-60fb2eae0f57`
4. `20260713T170214Z-LM-SEMANTIC-EAR-MOUTH-artifact-46c6d249ee0e`

**Referee:** `fresh-ear-mouth-referee`, session
`20260715T163009Z-fresh-ear-mouth-referee-7c879a87`

## Scope and independence

This was a fresh hostile review in a dedicated worktree and ancestry-preserving branch. I reviewed only
the ordered v1.5 contract formed by the unchanged v1.4 preregistration and fixture, the v1.5 amendment,
the v1.5 lifecycle fixture, their exact four receipt events, and the existing control/rig surfaces needed
to decide whether the stated lifecycle can be implemented. I did not edit a preregistration, fixture,
rig, schema, config, requirements file, adjudicator, execution manifest, or scientific artifact. I ran no
smoke, preflight, calibration, training, verdict, or other scientific experiment.

I independently recomputed the byte laws, hashes, event identities, Git introductions, conservation
boundary, historical incident accounting, lifecycle cohort rules, and mutation routes. The review found
one fatal gap. The gap is not a scientific outcome and is not an excuse to move any threshold, seed,
split, arm, null, budget, or token.

## Decision

The v1.5 text promises an **at-most-once process launch**, but specifies no durable operation that consumes
that authorization. Selecting and promoting one execution-manifest receipt during the
`ready_to_fire -> running` transition reserves which command may run; it does not record that a process
has actually claimed the one permitted launch. A preflight PASS is deliberately stdout-only and
repeatable at the state level. The calibration entry point can therefore validate the same running
transition and selected manifest more than once. The second process invocation is forbidden by §1, but
nothing in the composed contract lets the rig detect it.

This is FATAL before freeze. The packet must not transition to `frozen`, and none of the four reviewed
freeze candidates may be promoted. The correct disposition is `proposed -> referee_blocked` with this
report and its immutable referee event as evidence.

## F1 — launch reservation is not launch consumption

The relevant v1.5 statements are unambiguous about the intended cardinality:

- the failed v1.4 process launch remains counted as exactly one;
- v1.5 may authorize at most one new calibration launch;
- a second v1.5 calibration launch is forbidden;
- one read-only preflight occurs from the exact clean running commit; and
- only preflight PASS permits one calibration launch.

The lifecycle machinery described in §3 and §6 can bind one current ready transition, one complete built
cohort, one current PASS, and one newly selected execution-manifest cohort. That is a sound reservation
of *identity*. It is not a single-use claim. The amendment and fixture define no launch-claim path,
claim schema, atomic create/compare-and-swap operation, launch ordinal, consumed state, or calibration
guard that must observe a previously unconsumed claim. M133–M142 contain no duplicate-launch attack.

The existing v1.4 rig does not supply an implicit substitute. Its calibration order is:

1. runtime and lifecycle validation;
2. settle-manifest construction and validation;
3. manifest-cursor construction;
4. a local existence test for `semantic_ear_mouth_calibration_arrays`; and
5. `RawArrayStore`, whose constructor performs `mkdir(..., exist_ok=False)`.

That directory creation is too late to consume a process-launch authorization, and it is scoped to one
worktree. It can prevent two writers from owning the same local raw directory after both processes have
already launched, but it cannot make the launch cardinality true. The new rig is required to change, yet
the preregistration does not require it to add any earlier shared single-use primitive.

### Hostile schedules admitted by the frozen text

1. **Repeated preflight.** Because a successful preflight changes no file, cursor, RNG, or control state,
   two preflight invocations can emit the same PASS authorization. The text says to run it once, but
   supplies no observable state from which the second can fail.
2. **Crash before local output creation.** A calibration process can pass lifecycle validation and be
   killed after manifest/cursor construction but before the raw directory is created. No durable state
   records consumption. A retry sees the identical authorized state and passes the same checks.
3. **Two worktrees.** Two clean worktrees at the exact running commit have different raw-output paths.
   Both can validate the same immutable running event and manifest, then each can create its own local
   directory. Worktree-local exclusivity is not repository-wide exclusivity.
4. **Concurrent same-worktree invocations.** Local `mkdir` lets at most one process proceed into raw-array
   writes, but both prohibited process launches have already occurred. If the winner later crashes, the
   directory is merely an output sentinel, not a canonical launch-consumption record.
5. **Alternate invocation after a no-output abort.** Any failure before creation of the local output path
   is observationally indistinguishable from no invocation at all, despite §1 counting process launches
   separately from scientific attempts.

The distinction in item 5 matters. The incident evidence correctly establishes **one v1.4 process launch
and zero scientific calibration attempts begun**. That zero-science classification is valid because the
failure preceded settle cursor, raw store, RNG, selection, gates, estimands, and tokens. It does not turn
the v1.5 rule into “at most one completed scientific attempt.” The amendment expressly forbids a second
*launch*. A machine check at raw-store creation cannot retroactively enforce that stronger law.

### Required narrow repair semantics

The author should specify a fail-closed, repository-wide single-use launch claim. One adequate design
would require the calibration process, after revalidating the frozen lifecycle and before constructing
RNG, cursor, raw store, or any scientific state, to atomically create an exclusive claim in coordination
storage shared by every Git worktree (for example beneath the repository's Git common directory using
`O_CREAT|O_EXCL`). The canonical claim must bind at least:

- packet id and launch ordinal `1`;
- exact running commit and running-transition event id;
- exact selected execution-manifest receipt id and artifact hash;
- exact executor actor and frozen command identity; and
- an explicit consumed/claimed state with creation time used only as audit metadata, never for selection.

The claim must be fsynced with its parent directory, survive process death, be impossible to replace or
reuse, and make every later claim attempt fail `P` with `RIG-INVALID-PROVENANCE`. Preflight must only
validate the availability and shape of this mechanism; it must not consume the claim. The contract must
also define how the durable claim is preserved as immutable control evidence after the run, and add
hostile fixtures for duplicate invocation, crash-before-output, and alternate-worktree races. Equivalent
atomic shared semantics are acceptable. A prose promise, worktree-local output sentinel, PID file,
timestamp allowlist, or replaceable lock is not.

This report identifies the necessary invariant but does not author the repair.

## Checks that passed

### Exact contract objects and conservation

| object | bytes | SHA-256 | reviewed receipt |
|---|---:|---|---|
| `docs/SEMANTIC_EAR_MOUTH_PREREG_V1_4.md` | 83,175 | `c7a017484e291e65a86e94012e338aa91581afa72132a7c7be9f04fafd6cb109` | `...-5120eaed64f3` |
| `docs/SEMANTIC_EAR_MOUTH_V1_4_FIXTURES.json` | 79,520 | `052b6efb38c305e67b912dac417c460369180eba974b5e26bb572c96587290f4` | `...-e62e782b7766` |
| `docs/SEMANTIC_EAR_MOUTH_V1_5_AMENDMENT.md` | 12,315 | `5f28061d4908701f3996ed44d150384584b26c1d5c2954a28d29f2b432f0f610` | `...-60fb2eae0f57` |
| `docs/SEMANTIC_EAR_MOUTH_V1_5_LIFECYCLE_FIXTURES.json` | 4,789 | `8fec0e21321e9cf605add52e4da819843d236d8224fdff005cf6be47bf8335d0` | `...-46c6d249ee0e` |

The two parent v1.4 objects are byte-identical to their frozen blobs at author commit
`ae13f42086d535d2f4704967f00a41be01702467`. The amendment's enumerated override surface changes only
serialization/lifecycle machinery, preflight, mutation extension, and post-abort accounting. I found no
change to the scientific graph, data, arms, cuts, candidates, seeds, RNG, optimizer, epochs, thresholds,
nulls, statistics, geometry, settle/checkpoint rules, caps, selection, verdict, or token laws.

The v1.4 and v1.5 fixture files reproduce their exact raw bytes under `C_sci`: normalized values,
`sort_keys=True`, compact separators, `ensure_ascii=True`, `allow_nan=False`, and one trailing LF.

### Receipt and Foundation-event byte laws

Each of the four reviewed receipt events passed all of the following independent checks:

- exact raw `C_ctl` bytes using indented sorted JSON, `ensure_ascii=False`, and one trailing LF;
- core digest after removing exactly `id`, `content_sha256`, and internal `_path`;
- first-twelve-hex id suffix and exact event path;
- exact path, bytes, SHA-256, kind, role, status, and candidate commit in its payload;
- candidate blob identity at `7176e5b47118b7dd357d84c263f503bd79bbadcb`;
- candidate ancestry to both introduction and reviewed HEAD; and
- exactly one Git introduction. All four receipts were introduced together at
  `38353deb28728ddfa9e57fe714914966e1726cd7`, and their introduction blobs equal current raw bytes.

The seven required historical v1.4 control events likewise passed raw `C_ctl`, core hash, suffix/path,
unique-introduction, candidate-ancestry, and current-byte identity checks. Their frozen raw sizes and
SHA-256 values are:

| event suffix | bytes | raw SHA-256 |
|---|---:|---|
| `transition-b2fc7c1abe11` | 2,804 | `58f2ca5fb2618ea47aaaeb3719aac52382e2f68d5463f7d75f538eafc98ff604` |
| `artifact-59f3beb07a47` | 981 | `55e795db0b9abcba9329728af230958e2693703466ec18d80c0a80dabb8a304d` |
| `artifact-4119c8cc503d` | 854 | `474aff893c1c70615d14f317953989d0d977cf7dde8e3ad866e268519cc8f908` |
| `artifact-e2628cda2790` | 953 | `ca581d3ba7ac62d65737748c4545a0f326216e6c405f0c61d0a88418719f3f16` |
| `artifact-65211dba9900` | 873 | `708bd643df1e871b0ec699375d08e976470faace11dd4d54d4673174a2d6cd7e` |
| `artifact-faefd36c0c3f` | 871 | `eec7787147459623fe48b29331234e4e3b46f8ee49c6274457d9d2171e1f07da` |
| `referee-79ec715a3923` | 1,837 | `4026168794cbd4bba71f4a6b221583149be1d745f49cdedc15719cb4387781b9` |

The rejected ready event is exactly 2,804 raw bytes with the first SHA above. Its compact `C_sci`
reserialization is instead 2,347 bytes with SHA-256
`96e1df0992682c23b076021a94917115f34ff1b294ae44d142344cce98c009ef`. That exact mismatch reproduces
the incident without treating the valid Foundation event as malformed.

### Incident, tail/cohort rules, and mutations

- The incident report, FATAL event, exact running commit
  `746378b6d9721c958814a9f20f2e71785bbbae7c`, and repository census agree: one v1.4 process launch;
  zero scientific attempts begun or completed; zero calibration/result artifacts; zero raw directories;
  zero tokens. No observed scientific value could have influenced v1.5.
- The latest-tail rule is exact: final `running` transition, immediately preceding current
  `ready_to_fire` transition, its current PASS, a complete five-receipt built cohort, and exactly one
  newly selected manifest cohort with older active manifests superseded and unrelated cohorts untouched.
- The current control plane does not yet implement that manifest rotation, but §3 and §6 explicitly make
  its separate software review and exact full CI prerequisites to launch. That unsatisfied future gate is
  not silently treated as present evidence.
- The mutation list is the ordered unique extension M133–M142. Every row has first false predicate `P`
  and token `RIG-INVALID-PROVENANCE`: compact event, whitespace/LF drift, old core field, wrong content
  hash, wrong id/path suffix, wrong Git introduction, partial built cohort, stale ready cohort, old
  manifest, and preflight side effect.
- Preflight's stdout-only/no-file/no-RNG/no-cursor/no-scientific-state boundary is otherwise exact.

### Claim and capability boundary

The amendment creates no result, language claim, capability claim, Living Mind rung evidence, or
calibration/verdict token. All scientific gates and the relevant architecture rungs remain open. A later
calibration PASS would still select frozen hyperparameters only; verdict and capability adjudication
remain separate.

## Required disposition

Record this FATAL against the clean commit containing this exact immutable report and bind exactly the
four listed receipts. Transition `LM-SEMANTIC-EAR-MOUTH` atomically from `proposed` to
`referee_blocked`. Leave the four v1.5 freeze candidates `present` and the older v1.4 pair `frozen`.

The next action is a narrow author repair specifying and fixture-testing durable repository-wide
at-most-once launch consumption, followed by a fresh preregistration rereview of a newly receipted
complete freeze cohort. No rig build, execution manifest, preflight, calibration, verdict, result,
claim, or rung closure is authorized.
