# Scientific-result publisher authority cutover proposal — independent software Review

Verdict: **PASS**

Target Candidate: `14e5446dfb27735bffed0f58dbe3f9dd887bfa021d1a01d66e3c43ea9fc6603c`  
Work: `lmw2-543f68d23427dfb2fdbd0001e33622d4`  
WorkSpec: `77a471d61e4c92f4740b5f1c144216dba38f79d8b54b2d423d6d29950bd35c3a`

## Scope and stopping rule

This Review assesses only the Candidate's rung-0, credit-false claim: one receipt-only proposal for a future guarded authority cutover. It does not perform or authorize the canonical compare-and-swap, activation, source or certificate installation, live acceptance, scientific execution, seed, result, or capability promotion. Under the fixed stopping rule, only P0 evidence fabrication, replacement, loss, self-authorization, or a flaw invalidating this narrow proposal claim is a punch. P1/P2 settlement work is backlog. The reviewer did not rerun the command, loader, frozen suite, hostile suite, or any science.

## Candidate and custody chain

- The pre-Review v2 object check passes at `candidate_submitted`, with next action `review_software` and sole blocker `missing_review:software`. Its exact activation-staging dependency projects `complete` with no blockers.
- Canonical authority is clean symbolic `main` at `157dbea26da6f2d8d135498d498bc98c1af32928` / tree `d86487d40126a90a160bc39844b21f72f3beb691`. The Candidate's clean-parent seal binds the same commit/tree and zero dirty bytes.
- Candidate source commit/tree are `888184bd7563fbb76fc37b473f532671c85021fa` / `1cf379ee74dafde18128848a410b5c0bb4cbe110`; publication commit is `f1bbfd48723fd48b2211036a3eec9ddbcdaff571`; the closed branch tip/tree are `5021efab8a70803780fadc3215ffac6621ce3cf1` / `e6847da611692884e53c8d93b644af4b404dcb3c` and clean.
- The Candidate source is the sole child of the sealed canonical parent and adds exactly two allowed paths: `cutover_plan.json` and the focused receipt. Independent Git-object reconstruction matches both Candidate inventory byte, mode, blob, and SHA-256 seals.
- Producer custody is actor `codex-retention-builder-v1-4`, session `20260822T060607Z-codex-retention-builder-v1-4-21513c63`. This reviewer uses distinct actor `fresh-lm-core-software-referee`, distinct session `20260822T061731Z-fresh-lm-core-software-referee-fe5da9ca`, and the permitted software-review role.

## Proposal, staging authority, and deterministic transition

- The proposal is exactly 49,612 bytes with file SHA-256 `5952662e39a99ef09c708bc72fb8c8f306da98747ee039153d17be62c90d3365`. Stable-JSON semantic recomputation yields its declared object SHA-256 `89b130c1e7d38bf0ed5a8228ae128745d4de18a498e4eb3338716713c7a861d9`; its state is `proposal_only`.
- It binds complete activation-staging Work `lmw2-1a79127ff1ff63f8d92a3a5551aafbaa`, WorkSpec `a38ea1c89e4dd9c9a94dea7df820badc0983b2f515cc79c5c20ab0c92c925893`, Candidate `916687e811d4c74feec109ef402e0a6c2653143c82f6e5a576c3fc26344e8ecf`, PASS Review `24833cfc02deb29577cbe6bb1f7babcb830cc4a215a7f0df9ebb2ee6d4dc7674`, and complete Decision `370a77d9645825365851996142f7a8265c2187de0f8476c6b519380749b8bf98`.
- The cutover envelope file/object, all fourteen payload records, and the proposed successor certificate recompute exactly. Each destination preimage equals the sealed canonical parent; each postimage equals its staged payload by bytes, mode, Git blob, and SHA-256. The certificate is 14,416 bytes, file SHA-256 `947e4377c86876d225c464a78494646d401160e459cfb819347a7bccc378ab0a`, and semantic object SHA-256 `4e072712b7a8680ce4d015bd20d1a02493f5e0f7362ef263a7a088be3c9bb777`.
- Independent in-memory reconstruction of the complete Git tree from parent `157dbea26da6f2d8d135498d498bc98c1af32928`, the exact fourteen destination postimages, and the certificate produces tree `2f685107150eaf7d6cd2f18304e828a79598c467`. Reconstructing the sole-parent commit with the sealed metadata produces commit `a268c408352997cffe3f87e7ac65eb21e8843b87`. Its diff is exactly fifteen paths: fourteen destinations plus one certificate, with no extra path.
- The live branch still has no `program/living_mind/work_authority_successors` directory, every canonical destination remains at its preimage, and root activation remains 35,530 bytes / file SHA-256 `ce4f8e06c59ff8a46e03d2609c47e6dadbc064616f16868f4a8bbd3f85a3e912` / semantic object `cd539bca7d6e39f9a5882c8b11cc0fe3aaf2c32bbcffb056039405ab496247c4`.

## Receipt and historical validation evidence

- The focused receipt is exactly 37,534 bytes with SHA-256 `9b3acdbf05d128fb24c76d9cc45774d47bdceb7c348c74863157144d3852680d`. It binds this Work and WorkSpec, exact authority commit/tree, producer custody, environment `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`, exit zero, `passed: true`, and command outcome `passed`.
- The operational execution receipt has semantic SHA-256 `80c60f389fec52dcac184bdac0b0f76ff799a269920e37bedb3dd7dbe7af0f5b`, outcome `passed`, `credit: false`, clean Git status, empty lifecycle and cleanup errors, stopped activity, and committed handoff.
- Captured stdout is exactly 1,410 bytes / `7423554d94bb619bf277e807d2b021dc4ca16d1b9ff50b050ef691fb93145b08`; stderr is empty / `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`; neither stream is truncated. The sealed stdout reports the exact proposal and transition identities, post-transition loader PASS, frozen tests 92, hostile tests 8, and false canonical-CAS, activation, science, result, and credit fields. These are prior sealed execution results, not reviewer reruns.

## Three failed-predecessor scars

The proposal preserves three distinct failed attempts with compact scar digest `ecc391365d2acf779996c692bac68ef7b5fe0838043ae7356c7de75e41bd5b02`. Independent branch, receipt, and handoff checks confirm:

1. Work `lmw2-13c6a78f6595ac86e68994d28983c50b` failed at the unsupported pre-transition object-check flag, exit 1, closed tip/tree `0da2780838d1ad68683926e8d246ca66bb4ef331` / `32bbaf915bb5e4c501fe07017622f9dfd0d5a02e`.
2. Work `lmw2-8aca863683fd131ed555d588e52ca359` passed its command but Candidate publication rejected a two-commit lineage, closed tip/tree `9dc5007f13f63c9af2e7101dd5d2c1ce0737937a` / `6815b81884042e73162fa678cf8127aea81a07c4`.
3. Work `lmw2-6d68da8b83c18db0d7a28407741212d1` passed its command but publication rejected an authority-successor transition path mismatch and recorded the residual-activity custody scar, closed tip/tree `6c37baefb11d16d03b98dae3d9f0227e34731536` / `375d691db96f6affed58099cd30194078ef02635`.

For all three, the named branch resolves to the exact closed tip/tree; focused receipt bytes and SHA-256 match; handoff content digests match and report failed status; controller operational outcomes match the scar records. The current shared activity projection is empty, so no historical residual custody is being hidden as live ownership.

## Settlement boundary and conclusion

The Review resisted Candidate/WorkSpec substitution; proposal file/object replacement; staging authority laundering; destination, payload, certificate, tree, commit, parent, or metadata substitution; receipt or stream replacement; failure-scar erasure; producer/reviewer custody collision; and activation/CAS/science/result/credit expansion. No P0 punch remains.

Canonical inventory staleness is explicitly a deterministic final-settlement item, not a defect in this receipt-only proposal. A future integrator must recheck exact canonical parent/currentness, refresh deterministic inventory as governed, and refuse the CAS on any mismatch. This Candidate therefore earns a software **PASS** only for its bounded proposal claim. A distinct complete Decision remains mandatory before one direct guarded CAS may be attempted.
