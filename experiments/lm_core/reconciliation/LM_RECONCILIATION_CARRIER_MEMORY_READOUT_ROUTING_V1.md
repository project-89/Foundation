# Living Mind carrier / memory / readout / routing reconciliation

**Status:** candidate only · historical custody only · no authority · no gate, rung,
claim, packet, capability, integration, or promotion credit.

Machine candidate:
`LM_EVIDENCE_CANDIDATE_CARRIER_MEMORY_READOUT_ROUTING_V1.json`.
Reproducible builder: `build_corrected_living_mind_tranche.py`.

## What this candidate is

This is a full schema-shaped candidate ledger, not an append fragment. It contains the
current six central records, the corrected 37-record Foundation-native proposal, and
fourteen imported reconciliation records. In total it has **57 records** and binds all
**67** objects in import bundle
`LMHI-CARRIER-MEMORY-READOUT-ROUTING-V1` through their Foundation custody paths.

The imported objects remain inert historical evidence. Their bindings identify the exact
bundle, source ID, custody path, blob, byte count, source commit graph, and the committed
non-promoting import receipt:

`20260807T213647Z-LM-CORE-RIG-artifact-9d1384963621`

The receipt binds 67 source objects and explicitly grants no claim, packet, capability,
integration, or rung credit.

## Corrections that are load-bearing

### 1. The routing count is dead; the experiments remain

The phrase “the nine routing failures” is retired. Four source documents disagree on its
membership, and one says nine above a seven-row table. No experiment is removed.

The replacement is the thirteen per-experiment rows **LMEV-0018 through LMEV-0030**.
Each row binds its own result and preserves its actual token. In particular:

- `MIXED` remains mixed;
- `PARTIAL` remains partial;
- `SUBSTRATE-NOT-READOUT` remains a routing-arm negative beside a partial memory control;
- `FLASH-ROUTES-BUT-TRIVIAL` keeps its ground-truth 1.000 ceiling labelled trivial;
- future routing evidence adds a row rather than changing a supposedly canonical count.

LMEV-0042 records only the retirement of the unstable aggregate and points to those
thirteen rows. It grants no new conclusion.

### 2. Chronology is typed and symmetric

Every record now carries one of `witnessed`, `same_commit`, `absent`,
`partially_witnessed`, or `not_applicable`. The rule is applied to positive and negative
evidence alike.

- LMEV-0016 is **partially witnessed**: its original preregistration strictly precedes
  both results, while the amendment adding the carry sweep shares a commit with that
  sweep.
- LMEV-0031, LMEV-0037, LMEV-0038, and LMEV-0039 are **same commit**.
- The headline router positive inside LMEV-0045 is **same commit**, while its later
  energy-legality result is strictly later; the combined record is therefore
  **partially witnessed** and says which half has which status.
- The imported LOHE router negative LMEV-0054 is also **same commit**.

Same-commit, absent, and partially witnessed empirical records are retained as
`source_reported`; none is called a development demonstration. Same-commit evidence is
not misconduct and is not discarded, but it must never be cited as preregistered.

### 3. The router positive is one mechanism family, not replication

LMEV-0045 preserves the toy result—content-addressed K at 1.000 versus a best static arm
at 0.360, chance 0.25—but removes the false replication framing. In `router_test.py`, row
normalization sits outside the optional softmax branch. With `sim_floor = 0`, the max
subtraction cancels under row normalization, so clipped-exp and softmax-row compute the
same normalized-exponential mechanism family. The two 1.000 arms are one computation
presented twice, not independent confirmation.

The record also carries the design deviation, the wired address/content split, the
same-commit chronology, and the energy-legality narrowing. It is a toy routing primitive,
not an integrated organ.

### 4. The K carrier chance floor is 1/6

LMEV-0046 corrects the strongest carrier summary:

- functional K recall: **0.755**;
- direct structural K read: **0.731**;
- chance: **1/6 = 0.167**;
- blind theta-snapshot arm: **0.144**, labelled `BLIND`.

The 0.144 value is not chance. The later radial-erosion correction remains explicitly a
reimplementation whose means do not numerically reproduce the original run; it therefore
narrows rather than silently overwrites the first result.

### 5. The composition failure and repair are separate history

The original phase/frame composition positive is LMEV-0049. Its preregistration chronology
was clean, but the result is **FATAL/refuted and void** because the true precedence was read from the
manifest and supplied after the delay. The source's own `SUPPLIED is empty` sentence does
not survive its later code review.

The repair is not missing and is not used to resurrect the old result:

- LMEV-0050 binds the preregistered repair, result, raw run, and adversarial review;
- LMEV-0051 binds the preregistered corruption test, raw controls, review, standing rule,
  and erratum.

The narrow surviving statement is development-tier: SU(2) order and K value coexist across
one 400-step episode and decoder output collapses when the carriers are corrupted. It does
not establish autonomous inference, a Living Mind rung, or general maintenance. The world
value is a wired supervised observation, maintenance is load-bearing only on the order
channel in this experiment, and the original R2.1 boolean remains False while a later
machine-checked erratum states the corrected collapse rule.

### 6. Nothing imported can promote itself

The candidate preserves the off-main WIRE theorem/preregistration/referee cohort as
LMEV-0056, and its packet snapshot separately as LMEV-0057. The separation is deliberate:
the packet's frozen role is `audit_manifest`, but it declares no scientific file inventory
and therefore must not be treated as the manifest governing LMEV-0056's report and status
objects. Its FATAL review travels with it. Import does not change packet stage, rotate an
artifact, grant formal credit, establish integration, or make a source branch canonical.

## What the corrected record says in plain language

The historical substrate has more real ore than the old status board showed, but less
validated integration than its strongest prose claimed:

- reciprocal U(1), winding, SU(2), retention, and several readout constraints have formal
  or developmental support at their stated scopes;
- K has measured association memory, and topological winding behaves as a protected
  register, not as a processor;
- non-abelian order-sensitive encoding exists, while general sequence readout is still
  open;
- content-addressed K is a useful toy primitive, not yet a lawful integrated routing
  organ;
- the original composition headline was invalid, while a later repair supplies narrower
  carrier-dependent composition evidence;
- the bulk of these imported results remain source-reported, not independently validated
  or integrated.

## Mechanical checks required before promotion into the central ledger

1. Re-run the builder and require byte equality with the candidate.
2. Validate against `program/schema/living_mind_evidence.schema.json`.
3. Run Foundation's cross-object Living Mind validator, including Git-derived chronology,
   receipt identity, custody-path identity, role preservation, and relation acyclicity.
4. Require the set of imported source IDs used by the candidate to equal the manifest's
   source-ID set: 67 of 67, no missing or invented source.
5. Diff the promoted ledger against this candidate and reject any credit, integrated state,
   independent-validation claim, or chronology upgrade not separately reviewed.
6. Obtain a fresh, FATAL-capable reconciliation review before replacing the central ledger.

Until those checks pass, this file is a map beside the court—not a ruling from it.
