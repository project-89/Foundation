# EP V4 runner exact-runtime successor Decision

## Disposition

**COMPLETE**, bounded to source custody and static/synthetic software qualification under claim `two-slot-ep-v4-runner-source-software-exact-runtime-successor-only` at Rung 0.

The sealed successor Candidate introduces exactly nine EP V4 runner artifacts and binds their execution only to the exact wrapper `experiments/lm_core/run_exact_python.sh`, SHA-256 `1be600491a5b4e6fa5382bfea4cff5f0d120313739d7f72be0ac397e17746de6`, 1,433 bytes, mode `100755`. The focused receipt records that the wrapper verified CPython 3.12.11 executable SHA-256 `7b83f8c544f5b359b881296bb1d91fc82a739cfa0376fac055d343bbdf438bd2` and NumPy 2.2.6 before the static hostile checker and fourteen disposable synthetic tests passed.

## Failed-predecessor scar

The earlier Candidate `e436057d94aa1243d28db4035bbb775830d4d5c83923263c0e905c0b40f9e16a` remains failed and credit-false. Its raw record is SHA-256 `9ad715e14144efb8c2aef03a80c3c0407a9747b59947c2abef7a376c4b7ae854`, 2,927 bytes; its failed focused receipt is SHA-256 `b5316b8e11c9a5ee2b1c7b541fbaee31bfa0b5dbb45be6438be36e5b97a68549`, 4,370 bytes. At closed tip `2f6247e4b5ccadc3d298b1bbc3692d69360bfab3`, tree `7e5cd771f35ad73532a037a6c9e007f1e56dca2c`, ambient Python 3.14 lacked NumPy, eight of fourteen synthetic tests failed with `ModuleNotFoundError`, and all nine attempted artifacts were rolled back. This Decision neither rewrites nor launders that failure.

## Sealed-evidence audit

- WorkSpec `db853daf71f0d08572f412a1eb65c10663a55f1f9817216a43ff6947ef4fd9ac`, Candidate `3246b92b9c20c55d11e305831af18196e693f8991c253ef042f9711ad86e4351`, and sole PASS Review `394b9b4835f68312998e327efb3dd5d4159583354870acfb173e5e792303e41f` each recompute to their content-addressed object digest.
- Reviewed custody closes at commit `af50894b6b47f34c30261468a1efc19769d17c98`. Candidate integration is commit `1e8efd631f358ee2c45f0587d05585a2fab277a2`, tree `28f8da78f95ad0e2501345629bd795691efe0ab0`, directly parented by clean authority commit `6806a9c0b271015a6789984b2132d9e317d832e3`.
- The focused operational receipt recomputes to SHA-256 `780e4b13de05ae1f7a65b20d884a9f5ab52e78798cabf8476fbf074ab2c22697`, 6,774 bytes, with exit code zero and the exact WorkSpec, command, environment, producer, authority commit, and authority tree bindings.
- All nine committed artifact SHA-256 and byte seals match the Candidate inventory. The Candidate contains exactly those nine additions plus the one focused receipt.
- The independent reviewer report recomputes to SHA-256 `e20873251c84e23a4dce056b6e5cc869c139c635f0666cc36b06dd586e045997`, 8,836 bytes. Its attacks against failed-predecessor laundering, runtime or source substitution, test inflation, static-as-science inflation, execution-authority smuggling, and rollback drift all resisted.
- `lm-work-object-check` passed with 11 objects, stage `decision_pending`, merge state `clean`, no blockers, and projection `0e3674023be83468d5b16188b37b564e2626ba57ad1b9e29a65e2b6cadbd2894`.

No runner, test, checker, seed, scientific unit, RNG, model, experiment, or result was rerun or instantiated for this Decision. The adjudication consumes only the sealed receipt/hash closure and independent PASS Review.

## Hard ceiling

This Decision does **not** authorize frozen scientific-unit execution, scientific RNG instantiation, or scientific output production. It grants no empirical result, equilibrium-propagation refinement, convergence, protected-rank growth, task success, contract/prereg/result review, device or skyrmion applicability, thermodynamic claim, Physical Nursery or Living Mind capability, integration, safety, or architecture-rung credit. The V4 preregistration remains `DRAFT / CREDIT FALSE / EXECUTION NOT AUTHORIZED`; a separate governed execution lifecycle is mandatory.

## Independence

Decision maker `fresh-lm-core-evidence-adjudicator`, session `20260821T080543Z-fresh-lm-core-evidence-adjudicator-d9a4dcc3`, is distinct from the WorkSpec author, Candidate producer, and software reviewer actors and sessions. No correction or supersession edge is introduced.
