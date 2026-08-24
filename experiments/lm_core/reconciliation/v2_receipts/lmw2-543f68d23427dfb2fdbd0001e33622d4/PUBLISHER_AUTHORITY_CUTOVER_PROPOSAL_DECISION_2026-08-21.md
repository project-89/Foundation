# Scientific-result publisher authority cutover proposal — Decision

Disposition: **COMPLETE**, receipt-only exact-transition authorization

- Work: `lmw2-543f68d23427dfb2fdbd0001e33622d4`
- WorkSpec: `77a471d61e4c92f4740b5f1c144216dba38f79d8b54b2d423d6d29950bd35c3a`
- Candidate: `14e5446dfb27735bffed0f58dbe3f9dd887bfa021d1a01d66e3c43ea9fc6603c`
- Software Review: `87e5def237db61df7acf7cf745bde9d9b611cab612b52df8557b4a6f2430c25c`
- Required staging Decision: `370a77d9645825365851996142f7a8265c2187de0f8476c6b519380749b8bf98`

## Ruling

The exact Candidate earns the WorkSpec's sole rung-0 claim. The receipt-only proposal qualifies exactly one future activation attempt: a distinct integrator may materialize and perform one guarded compare-and-swap of sole-parent transition commit `a268c408352997cffe3f87e7ac65eb21e8843b87`, tree `2f685107150eaf7d6cd2f18304e828a79598c467`, from exact canonical parent `157dbea26da6f2d8d135498d498bc98c1af32928`, tree `d86487d40126a90a160bc39844b21f72f3beb691`.

That transition is exactly fifteen paths: the fourteen destination postimages bound by staging envelope `447c5c298d687b543030044b9e184f26f0f3fa124a4e4a477cbaa7ae71fc19d0`, plus successor certificate `program/living_mind/work_authority_successors/4e072712b7a8680ce4d015bd20d1a02493f5e0f7362ef263a7a088be3c9bb777.json`. Its compact destination inventory is `f47ad86732eeec874abdb3751da9ab804f97d4dae596cb07e9359773968f7b62`.

This Decision does **not** materialize the transition, install a payload or certificate, mutate root activation, or perform the activation compare-and-swap. Its own eventual settlement to canonical `main` is governance integration of this receipt-only Decision lineage, not the authorized activation transition.

## Exact future release gate

A distinct activation integrator may make at most one direct guarded compare-and-swap attempt only after freshly proving all of the following:

1. symbolic canonical `main` is still exactly `157dbea26da6f2d8d135498d498bc98c1af32928` / tree `d86487d40126a90a160bc39844b21f72f3beb691`, with empty staged, unstaged, untracked, session, work-activity, running-operation, and occupancy state;
2. this exact Decision, the PASS Review, and staging Decision `370a77d9645825365851996142f7a8265c2187de0f8476c6b519380749b8bf98` are complete, applicable, current, and independently authored;
3. all fourteen canonical destinations still equal their sealed preimages, the successor-certificate path is absent, and root activation remains 35,530 bytes / file SHA-256 `ce4f8e06c59ff8a46e03d2609c47e6dadbc064616f16868f4a8bbd3f85a3e912` / semantic object `cd539bca7d6e39f9a5882c8b11cc0fe3aaf2c32bbcffb056039405ab496247c4`;
4. all fourteen staged payloads remain regular, single-link, nonsymlink files matching their sealed mode, byte count, Git blob, and SHA-256 identities, and the certificate recomputes to semantic object `4e072712b7a8680ce4d015bd20d1a02493f5e0f7362ef263a7a088be3c9bb777`, file SHA-256 `947e4377c86876d225c464a78494646d401160e459cfb819347a7bccc378ab0a`, 14,416 bytes, blob `10a6422258b7787b4e2b116bef1907613aa2f463`, mode `100644`;
5. rebuilding from the exact parent, postimages, certificate, and deterministic commit metadata yields exactly tree `2f685107150eaf7d6cd2f18304e828a79598c467`, exactly sole parent `157dbea26da6f2d8d135498d498bc98c1af32928`, and exactly commit `a268c408352997cffe3f87e7ac65eb21e8843b87`;
6. the post-transition loader and fixed validation evidence remain bound exactly as sealed, without substituting an unreviewed artifact or widening the transition.

Any mismatch refuses the transition and consumes no authority to improvise, repair, widen, or retry. The one-attempt authorization is only for the exact guarded CAS above.

## Sealed closure

The WorkSpec, Candidate, Review, and dependency Decision recompute to their embedded content-addressed identities. The reviewed branch is closed cleanly at `f24b20ae34d930075aa222ec246ceba994cdbd71` / tree `33e5c4cd8eda004fefaab51e872ebe4761bc7bbb`. Object validation reports eleven causally visible objects, the exact complete dependency, stage `decision_pending`, merge state `clean`, no blockers, and next role `decision_maker`.

Candidate commit/tree are `888184bd7563fbb76fc37b473f532671c85021fa` / `1cf379ee74dafde18128848a410b5c0bb4cbe110`, directly above exact clean canonical parent `157dbea26da6f2d8d135498d498bc98c1af32928`. Its delta is exactly two additions: `cutover_plan.json` and its focused operational receipt. Their inventory seals match Git modes, blobs, bytes, and SHA-256 digests.

`cutover_plan.json` is 49,612 bytes / file SHA-256 `5952662e39a99ef09c708bc72fb8c8f306da98747ee039153d17be62c90d3365`; stable semantic recomputation yields object `89b130c1e7d38bf0ed5a8228ae128745d4de18a498e4eb3338716713c7a861d9`. Its state is `proposal_only`; its failure-scar compact hash is `ecc391365d2acf779996c692bac68ef7b5fe0838043ae7356c7de75e41bd5b02`.

The focused receipt is 37,534 bytes / `9b3acdbf05d128fb24c76d9cc45774d47bdceb7c348c74863157144d3852680d`. The retained operational receipt has semantic SHA-256 `80c60f389fec52dcac184bdac0b0f76ff799a269920e37bedb3dd7dbe7af0f5b`; its on-disk bytes are 39,535 / `540d3c566e20fae955621cdbd3c1bdf373fdd14606717179e19de4ec6d1e9ff5`. Terminal state is 692 bytes / `e0f32dc8c66af48f9a1193e588a2799a8fb3557b06676e51c6e5ec0a972b7594`. Outcome and command outcome are `passed`; Git status, lifecycle errors, and cleanup errors are empty; activity stopped and handoff committed; `credit` is false.

Captured stdout is 1,410 bytes / `7423554d94bb619bf277e807d2b021dc4ca16d1b9ff50b050ef691fb93145b08`. Captured stderr is empty / `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Both streams are untruncated. The sealed stdout records exact transition reconstruction, post-transition loader PASS, the frozen 92-test suite and fixed 8-test hostile matrix as passing, and false canonical-CAS, activation, science, result, and credit fields. Review and Decision reran no tests, commands, experiments, or scientific seeds; the validation result here is custody of already-sealed evidence.

All fourteen staged sources equal the proposed destination postimages, and all fourteen canonical destinations at the sealed parent equal their preimages. Pure reconstruction from those Git objects and the declared deterministic author, committer, timestamp, and message yields the exact proposed tree and commit. The proposed commit is sole-parent by construction and is not present as a live canonical transition.

## Failure-scar custody and stopping rule

The proposal binds three immutable failed-predecessor scars: `lmw2-13c6a78f6595ac86e68994d28983c50b` stopped at the unsupported object-check invocation boundary; `lmw2-8aca863683fd131ed555d588e52ca359` was rejected for two-commit Candidate lineage; and `lmw2-6d68da8b83c18db0d7a28407741212d1` was rejected for a transition path mismatch and preserves its historical residual-activity scar. Each declared closed branch, tip, tree, focused receipt, byte count, and handoff-content seal resolves exactly. These failures grant no authority of their own and cannot be retried through this Decision.

Under the fixed stopping rule, only a P0 evidence-integrity or claim-invalidating defect punches this Decision. The independent Review and fresh Decision audit found none. Lesser operational refinements remain backlog and cannot widen this exact authorization.

## Explicit ceiling

This Decision grants no scientific execution, seed instantiation, official scientific RunReceipt, result, experiment, empirical conclusion, BKT, EP, memory, safety, promotion, Nursery, Living Mind, architecture-rung, metrology, device, publisher-operational, or capability credit. It grants no general-purpose activation authority, no canonical source-install credit, and no right to alter the fifteen-path transition. Its complete disposition means only that the exact receipt-only proposal is eligible for one separately executed, freshly guarded, exact compare-and-swap attempt.
