# SH06 two-reference aperture — independent native software Review

Verdict: PASS, strictly for future packet path eligibility. Architecture
unassigned; scientific, theorem and capability credit false. This Review does
not admit reference source, run a compiler, accept SH01–05, qualify translation,
activate source or publication, or move main. A distinct Decision is required.

## Actual sealed evidence

- Work: `lmw2-426d27d148f484df57102f64ce1d028e`, generation 0.
- WorkSpec: `9d5061d4dca5be2ed01eef1442051ab8d17f773a7833b829a2c2f83edc9d8b23`.
- Candidate: `c0d4c840e26f18093a1bbf00c3915ec6caaba695ebdc4499856d6eb0fcaa197a`.
- Candidate commit: `4ab5ad24f9504920bf111bb2c9a52f6a05f11d5a`.
- Candidate tree: `1d8036e7d426ac321d083ad614dd819f6647ce32`.
- Clean authority/sole parent: `3f435c84469e18c660f7e4447ee5deb2f486d336`.
- Producer: `codex-retention-builder-v1-4`, session
  `20260912T180624Z-codex-retention-builder-v1-4-6b138860`.
- Reviewer: `fresh-lm-core-software-referee`, session
  `20260912T180759Z-fresh-lm-core-software-referee-88ed7509`;
  packet `LM-CORE-RIG` role `built_rig_referee`, native `software_reviewer`.

I read the actual WorkSpec, Candidate, focused receipt, command, raw execution
receipt and streams; independently rehashed their applicable content-addressed
identities; verified Candidate parent/tree and changed-path inventory; and
compared committed and current bytes. This is not merely the earlier preflight.

The Candidate changes only `program/packets/LM-CORE-RIG.json` and its focused
operational receipt. Packet preimage is 11,347 bytes, SHA-256
`4784bcd3ec025c075a70978f40945ede2c5d29221b30aced53237c8bcd0e9c8b`.
Packet postimage is 11,485 bytes, SHA-256
`57553d12c1c8906fac57d559a74b5a0df4de3f72e7e8ef29802bb07cc2059752`.
Both are canonical stable JSON. All 115 old unique write-scope entries remain
the exact ordered prefix; the only additions, in order, are:

1. `Foundation/Rung0_Substrate/ExecutableAssociationKernel.lean`
2. `Foundation/Rung0_Substrate/ExecutableAssociationController.lean`

The postimage has 117 unique entries. The Git diff shows only the necessary
comma and these two appended strings. Every other packet field is equal;
assignments, stage, history, claims and role boundaries are unchanged. Neither
reference source itself is introduced or altered.

The 3,579-byte focused receipt hashes to
`a3358c57f30fa0ce2547f146db12ca7429f34bbe38aa9e620d312bedec77c82b`.
Its argv/cwd and expected/actual environment bind the exact WorkSpec command;
the independently rederived environment digest is
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`.
The actual operational receipt content digest is
`a75c4c12f43c4935f309faaba00f5fdc4c769c69a383e6d4a392bcd635ffd6fa`.
It records one passed exit-zero run, 120-second timeout, 13.917836 seconds total,
untruncated streams and no lifecycle errors. Only this execution is present in
the local runtime run directory for this Work. No reviewer retry occurred.

Actual stdout is 381 bytes, independently verified SHA-256
`53e1c3c0f30018f2138985064b6089782ab0c5f8619e1437df501876d2cc4892`.
It reports precisely the two paths, expected packet hash, passed true, credit
false, and eligibility-only scope. Stderr is empty, SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## Adversarial findings and limits

The mandatory instruction “a review that finds nothing is a FAILED review”
was applied. FATAL was available; no blocking defect was found at this ceiling.

1. **Broad aperture disguised as two paths — resisted.** Exact postimage and
   ordered-prefix checks rule out blanket directories, duplicate entries,
   unrelated path changes and reordered prior scope. The candidate diff and
   actual receipt independently agree, rather than relying on stdout alone.
2. **Role or lifecycle escalation — resisted.** Every non-write-scope packet
   field is unchanged; the reviewer assignment and required actor/session
   separations remain intact. No source acceptance follows from eligibility.
3. **Green result from another command or packet — resisted.** Native object,
   Git parent/tree, complete inventory, argv/environment and raw stream hashes
   were independently checked against the exact WorkSpec and Candidate.
4. **Implicit compiler/scientific grant — resisted by scope.** The inline
   command manipulates only the packet's closed byte image through the existing
   exact-Python wrapper. No Lean, reference build, oracle, model, scientific
   runner, publisher, activation certificate or fence is touched. The future
   translation Work must freeze its own source, command, budget and evidence.
5. **Crash-durability overclaim — limitation retained.** The command fsyncs its
   temporary file then atomically replaces the packet, but does not fsync the
   containing directory. It is not a power-loss/crash-durability certificate.
   An interrupted run could preserve the exclusive temporary file and must
   not be automatically retried or have that evidence silently removed.
6. **Budget overclaim — limitation retained.** The inline program does not
   enforce its own outer timeout, stream cap or disk floor. These belong to
   researchctl launch controls. The saved receipt confirms 120 seconds and
   tiny untruncated streams, but does not itself attest the requested 20 GiB
   floor or 1 MiB cap values. No stronger resource attestation is claimed.

No open blocking punch remains. These limitations narrow this PASS rather than
granting the excluded properties. No new tests or executions were performed by
the reviewer; read-only identity checks were the only evidence computations.

## Next boundary

One distinct native Decision may accept this exact eligibility-only packet
delta and its protected placement. It must grant neither source admission nor
SH06 completion. The old proof attempts remain closed. I have changed only this
review report and its native Review/handoff records, not source or packet bytes,
and have not moved main. Procedural independent review is not replication.
