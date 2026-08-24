# Lane B power-law/BKT hermetic source-prereg Decision

## Disposition

**COMPLETE**, bounded to source/preregistration custody and donor-head static/synthetic checker qualification under claim `powerlaw-persistence-bkt-source-prereg-hermetic-successor-custody-only` at Rung 0.

The sealed Candidate introduces exactly eight artifacts: four Lean source modules, the joint spatiotemporal BKT preregistration narrative, `joint_prereg.json`, its schema, and `check_prereg.py`. Their exact SHA-256 and byte seals match the Candidate inventory. The focused receipt binds clean donor heads `8bee79321b74b7a88d967b08220792a22757684e` / tree `5d87735b46440fcd99d3645fc62b3c921b32d58f` and `008dfa8cf6edf4cb241010451791c4ad19876623` / tree `964e00bfd2a4f6676ba8c6e154c2a318b12c16f1`, then records the hermetic donor-head checker rejecting 32 of 32 mutants with `execution_authorized=false` before atomic publication.

## Failed-predecessor scar

Failed Work `lmw2-afbbb58b3015f9fc79ee9cef56beb5df`, WorkSpec `612edeff89eeb42a57f0a5c5943531eebf3af4f6cb35e27eb5e4543cd7537bc5`, Candidate `9f17b01fac306b86c0b3bbe025ba0c2af0d6418f594bc0ca59478a4e118f59d2`, and focused receipt SHA-256 `f5d10fe7760d2e12325a5c2a14d07c1c198cce6900aa17387b1a76441b625a84` remain failed and credit-false. The predecessor exited one before payload publication because direct isolated script execution omitted the checker directory from `sys.path`; stderr SHA-256 `32893641a6431fbdb40cb82bf9ecc9075e18ae4f644b081b6012343413022602`, 911 bytes, records `ModuleNotFoundError` for `joint_analysis`. Its Candidate inventory contains only the failed receipt and no promoted payload. This Decision does not rewrite or launder that failure.

## Sealed-evidence audit

- WorkSpec `d553b0e4c19a91cc942eaaed17d887764a154e64ab9e16b456a4214e422af937`, Candidate `a6b9a227c896abd4cb9eca6bc8e6876cd033ac4219bac2a6f536790012cfa9e6`, and sole PASS Review `3de120c7d813f8d264b7ad2b034b411e66b27b1bc04b14e57b9943e8de32d017` each recompute to their content-addressed object digest.
- Reviewed custody closes at commit `861f1cc8b0885077ced26fa2bb9f5383dd5ddcb3`. Candidate integration is commit `c474f0593de4f287cc46fba170dc60089ac148e3`, tree `2d21822a0e9dc0c12390ccf9f82201b0b2a9b47d`, directly parented by clean authority commit `cf0631184049120eb8558efea6bb9fad27924770`.
- The focused operational receipt recomputes to SHA-256 `df44d70bb572355ecf1ec69e272493fc3c375ea9782e4456f1cd2a57be7fab41`, 9,275 bytes, with exit code zero, empty stderr, and exact command, WorkSpec, environment, producer, and authority bindings.
- All eight committed artifact SHA-256 and byte seals match the Candidate inventory. The Candidate contains exactly those eight additions plus its sole focused receipt.
- The independent reviewer report recomputes to SHA-256 `e7a05a3f0af59a887d5e6e425e7338d7b219577b8aedc778b7b0f3f1b9656d0c`, 10,453 bytes. Its attacks against predecessor laundering, root-cause substitution, payload drift, mutant/authority drift, scope widening, integrated-capability inflation, source-as-result inflation, and rollback drift all resisted.
- `lm-work-object-check` passed with seven objects, stage `decision_pending`, merge state `clean`, no blockers, and projection `7353dae98c7ffa8b7e6acf0bdc11428250df796ba6d1044bbbc296c088c47e57`.

No checker, Lean compiler, CI target, scientific runner, validator, test suite, seed, RNG, model, experiment, or analysis was rerun for this Decision. It consumes only the sealed receipt/hash closure and independent PASS Review.

## Checker boundary and hard ceiling

The promoted `check_prereg.py` imports `joint_analysis`, but no governed `experiments/lm_core/critical_memory_bkt/joint_analysis.py` is present in this Candidate or current promoted payload. Therefore the checker receives donor-head static/synthetic qualification only and is **not** a standalone executable capability. Standalone checker, analysis, runner, validator, test, or execution credit requires a separately governed `joint_analysis` promotion and its own review lifecycle.

This Decision grants no Lean compilation or theorem qualification, and no BKT, QLRO, temporal-memory, power-law-memory, persistence, learning, NPD, richness, task-readability, empirical, integration, device, Physical Nursery, Living Mind, capability, safety, or architecture-rung credit. The preregistration remains unexecuted and grants no scientific-result claim.

## Independence

Decision maker `fresh-lm-core-evidence-adjudicator`, session `20260821T090515Z-fresh-lm-core-evidence-adjudicator-9a0c2bb6`, is distinct from the WorkSpec author, Candidate producer, and software reviewer actors and sessions. No correction or supersession edge is introduced.
