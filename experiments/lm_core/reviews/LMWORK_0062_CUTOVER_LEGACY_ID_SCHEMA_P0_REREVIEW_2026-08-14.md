# LMWORK-0062 cutover legacy-ID schema P0 rereview

Date: 2026-08-14  
Packet: `LM-CORE-RIG`  
Referee: `fresh-lm-core-software-referee`  
Role: `built_rig_referee`  
Credit: false  
Verdict: **PASS**

## Exact reviewed boundary

I rereviewed only terminal tip
`fe895dd8614ea332948507012f3f8384f15318db`, tree
`8d9103d69215a5424ddc17aefdfdc24f1707d46c`. The source repair is
`ca3a933de063e9d25d5c1561dd8be0c5e90490ed`; canonical `main` remained its
clean parent `dee385eff3ef747545ea2fd53ba979cefcca71d6`.

The repair changes exactly one production line in
`work_activation.schema.json` (+1/-1), extends the existing single I6 test
method (+18/-1), and adds only the failed-attempt and worker handoffs. No
Foundation command code, authority module, object type, registry, MCP,
generated view, or architecture changed. Activation was absent and custody was
empty before this fresh review session.

## P0 disposition

No P0 remains.

The legacy-ID definition widened from `^LMWORK-[0-9]{4,}$` to exactly
`^LM(?:WORK|FORMAL)-[0-9]{4,}$`. These are the two namespaces that enter the
real frozen grandfather snapshot. The 20-row snapshot contains 19 `LMWORK`
rows and one `LMFORMAL` row; every work ID and dependency satisfies the new
closed pattern. The exact formal row is `LMFORMAL-0013`, depending on
`LMWORK-0001`, `LMWORK-0042`, and `LMFORMAL-0008`. Thus the previously rejected
formal-to-formal edge is admitted without accepting arbitrary legacy prefixes,
short numeric suffixes, or new object types.

For precision, the full living-mind registry also contains `LMEXP` scientific
rows. None enters `legacy_grandfather_snapshot()`, so the activation schema
correctly does not widen for that unrelated namespace. The schema follows the
producer's actual frozen output rather than broadening to the entire registry.

The existing I6 test now carries representative `LMFORMAL-0013` custody with
the `LMFORMAL-0008` dependency and validates the complete constructed
certificate against the real schema. It remains one test and one authority
mechanism.

## Independent exact-parent construction

I independently reconstructed, in memory only, the complete prospective
activation transaction from exact parent `fe895dd...`:

- the exact 0062 submission, PASS review, and PASS adjudication lifecycle;
- 15 parent-blob bindings;
- the 20-row grandfather snapshot and all five roots;
- the full certificate, including deterministic activation-preflight receipt;
- the simultaneous legacy audit echo with exact lifecycle/content bindings and
  `terminal_replay_required=true`; and
- the two-target recovery plan with both preimages exactly `ABSENT`.

The certificate is 35,530 bytes, file SHA-256
`5e190b11d3a3879e7b2f91085cd167229c157a02a1e464145675efab3edf8d16`,
object SHA-256
`7eadda1ae53c7da3ad89f0873b1a2abff37f15032465b6c10c9d191d772cc178`,
and has zero schema errors. The prospective audit echo also has zero event
schema errors. The real coordination projection validated 57 historical
terminal reservation journals, zero claims, and `effective_active=[]`.

Nothing was published. Introduction-count, sole-parent, and introduction-blob
validation necessarily remain deferred until the separately authorized
certificate introduction commit exists; this is the only deferred validation.

## Bounded verification

- Python compilation: PASS for `foundationctl`, `work_objects.py`,
  `work_slots.py`, and both focused test modules.
- Focused work-object tests: PASS, 29/29 in 2.351 seconds.
- Focused scheduler tests: PASS, 18/18 in 0.063 seconds.
- Repair range and worktree `git diff --check`: PASS.
- Strict validation: PASS — 30 claims, 19 packets, 1,075 events, 18 organs,
  320 Lean nodes.
- Exact-parent in-memory certificate, audit echo, and recovery plan: PASS.
- Real snapshot namespaces, formal edge, roots, bindings, and coordination
  residue: PASS.
- Activation remained absent. No command exceeded 20 minutes.

I did not invoke activation, settle projections, render generated views, run
any terminal replay member, run a broad Foundation suite, build Lean, run
GenViews, mutate `main`, or touch MCP.
