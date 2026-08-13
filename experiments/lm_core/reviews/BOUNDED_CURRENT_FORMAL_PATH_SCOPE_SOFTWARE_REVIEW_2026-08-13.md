# Bounded-current formal path scope software review — 2026-08-13

## Verdict

**PASS**, creditless, for submitted work `LMWORK-0044` and the exact source
amendment `101c4ad6d0c7c3a0b83c3759bb6a56044c48089c` (tree
`a8a3dbb4554aa15afa16b192e04053b917f23565`). The amendment adds exactly four
normalized Lean source paths to `LM-CORE-RIG.write_scope`. It changes no other
packet field and grants no theorem, experiment, science, evidence, integration,
capability, promotion, packet, or rung credit.

The submitted descendant reviewed is
`aad30617a4dc0b24495626d02ba7c1c841cfe479` (tree
`3f2920cb62791be01bb6c7dbb667af1a24c0549b`) and the exact submission event is
`20260813T082728Z-LM-CORE-RIG-decision-e1fcdf712a0b`. This review authorizes only
distinct adjudication of the scope amendment. It does not register or review
any dependent formal work.

## Exact source delta

The source parent is `40fc0218a470b27b44a608000a4fc51a295ccc41`
(tree `357590db54aef2a746e284eb6641321a29e0f35f`). The source amendment has one
parent and changes one path:

- `program/packets/LM-CORE-RIG.json`

Parsed-object comparison finds exactly one changed top-level key,
`write_scope`. The old list has 29 unique members; the new list has 33 unique
members. Its ordered suffix and exact set difference are both:

1. `Foundation/Rung0_Substrate/BoundedNonsettling.lean`
2. `Foundation/Rung0_Substrate/RetentionPlasticity.lean`
3. `Foundation/Rung0_Substrate/GaugeCycleExactness.lean`
4. `Foundation/Rung0_Substrate/CurrentMemorySeparation.lean`

Removing those four members reconstructs the complete preimage object. Roles,
stage, next action, objective, success criteria, claim IDs, artifacts, and every
other field are equal. No `Foundation.lean`, `generated/registry.yaml`,
directory prefix, wildcard, scientific command, credit field, or additional
source path was added.

The first two paths are tracked files at the submitted commit. The latter two
are exact new-file paths beneath an existing non-symlink directory. All four
are relative normalized POSIX paths, none is duplicated or covered by an older
packet prefix, and no tracked path collides under case folding. The live
coordination census contains no claim or session whose write lease overlaps
any of the four paths.

## Submission and ancestry

The committed chain is linear and ancestry-clean:

1. `101c4ad` records the packet-only source amendment.
2. `0c8e0b5` adds only a transparent paused handoff after unrelated generated
   output was left unstaged.
3. `9cd9993` adds the exact submission event and moves only `LMWORK-0044` from
   `ready` to `submitted` in the work registry.
4. `aad3061` adds only the clean integrator handoff.

The source commit is an ancestor of the submission event's authority commit;
that authority commit is an ancestor of the committed event; and the event is
an ancestor of the submitted handoff tip. The event is creditless and names
the exact work ID, exact claim, prior and successor queue states, and the exact
four-path source commit in its summary. All three registered dependencies
(`LMWORK-0001`, `LMWORK-0042`, and `LMWORK-0043`) are complete.

## Prospective-row attack

I independently loaded the three frozen prospective records from
`/tmp/lmformal-frontier-rows.json` (whole-file SHA-256
`340a85589d85387a23027a96709d291318302ea70dc6b394c5f6a3dddcf502c8`, 32,042
bytes) and appended `LMFORMAL-0015`, `LMFORMAL-0016`, and `LMFORMAL-0017` to an
in-memory copy of the current registry. None was written or registered.

Against the committed packet postimage, the live work-registry validator
returns **zero errors**. Replacing only `LM-CORE-RIG` with the source-parent
packet produces exactly three errors:

- `LMFORMAL-0015`: `GaugeCycleExactness.lean` escapes packet scope;
- `LMFORMAL-0016`: `BoundedNonsettling.lean` escapes packet scope;
- `LMFORMAL-0017`: `CurrentMemorySeparation.lean` escapes packet scope.

Thus each proposed formal lane depends mechanically on one of the exact added
paths, and all three validate only after the amendment. They remain unregistered
and paused. This PASS does not endorse their mathematical statements or future
implementations.

## Independent checks and attacks

- `foundationctl check --strict`: **PASS**, 30 claims / 19 packets / 865 events /
  18 organs / 292 Lean nodes.
- `git diff --check 101c4ad^..aad3061`: **PASS**.
- Semantic preimage reconstruction: **PASS**, only `write_scope` differs.
- Duplicate, prefix, symlink, absolute-path, `..`, and case-fold collision
  attacks: **PASS**, none present.
- Role weakening, command expansion, generated-source authority, science or
  credit smuggling: **rejected by exact parsed-object equality**.
- Premature dependent registration: **absent**; no `LMFORMAL-0015` through
  `LMFORMAL-0017` row exists in the committed registry.

## Scope and ruling

**PASS.** `LMWORK-0044` is a minimal, exact, creditless authority amendment and
may proceed to a distinct adjudicator. The four paths become usable only by
separately registered work with its own claim, source seal, compilation,
hostile tests, fresh formal review, and adjudication. Nothing in this review
proves that any future theorem is true or that any Living Mind mechanism works.
