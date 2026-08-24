# EP V4 engineering-authority envelope successor Decision

## Disposition

**COMPLETE**, bounded to exact custody of one credit-false engineering-authority envelope under claim `two-slot-delay-covariance-v4-engineering-authority-envelope-v2` at Rung 0.

The sealed Candidate adds exactly one operational receipt and `experiments/lm_core/two_slot_delay_covariance_v4/engineering_authority_envelope.json`. The envelope is 6,662 bytes, file SHA-256 `76eecef4a70979c0c26066e03b6d22ce12a890bbbcd5afe3a11c50c11d6cbac9`, and carries JCS self-seal `a3d1d8df6f48619c4f0e1e642fcc9685c664263e90b7d2274a72d281f65f2c8f`. It states `engineering_authority_only: true`, `execution_authorized: false`, `scientific_seed_use_authorized: false`, `credit: false`, and `one_shot: true`. It commits to a launch nonce but discloses neither a nonce preimage nor a lease identifier.

This Decision grants custody of that static envelope only. It does not turn the envelope into live authorization.

## Sealed-evidence audit

- WorkSpec `fdeb2d2c823710c1c8c4d1a9cd635f751d08038259af5d98569dfee9d91fa910`, Candidate `257ea5dd0358968ecc95412f134bbda59e01234d240a1f757e4f0dd183ad98f9`, and sole PASS software Review `319c304704ee45c60d372ae06cc85995f70c117cbd27528fd10013f4f221d627` form the exact causal closure.
- Candidate integration is commit `dfa386bca82a3a2d94b3573781c2ab8795afa86f`, tree `7783bcbaf39bd008dfc035b4fd7ce53b32aaa6e8`, directly parented by clean main commit `889c36816f99651546e9e0802efea512dd2ddb53`, tree `619f484d35d53cc838b6943617cca426027f9865`. Reviewed custody closes at commit `deea1d79dd989f84173642c4622dc9d55d196e3d`.
- The focused operational receipt is 10,234 bytes, SHA-256 `09d29acba201f650a198509c73823f3e56c206a97683297ae17dd49e610c290d`, with exit code zero, stdout SHA-256 `a7bd97f424893c6662819f1da872aed2d2dc580150921572ba6d6ef3b9b08c44` / 1,096 bytes, and empty stderr.
- The envelope binds the completed non-circular authorization-source Decision `79648b1b939475adf0eda4afde890a17408f33ff1c78bfffe3a52aa2cf0240fc`, exact-runtime runner Decision `a78f7deac0a989c1ade45da5b63dc61f810d0933633f31499fd4db7f78cbf592`, and Lane-A formal Decision `0d5c924097595946d741a070aad26fce3bc297094178a4be7dfbda5a57ed94de`. It widens none of their prior credit.
- The received receipt records the frozen 28,824-row manifest and the 36/36 hostile static census, while explicitly recording no scientific seed instantiation, execution, lease, result, or credit.
- The independent Review report is 8,630 bytes, SHA-256 `9990eff9547f581159083b62a5dee72e071401559d3092c70aa27a03969b29f0`, with no punches. All seven attacks against lineage or inventory substitution, envelope self-seal substitution, circular future authority or nonce disclosure, source/freeze substitution, hostile-census or command substitution, failure-scar erasure, and engineering-to-science promotion resisted.
- `foundationctl lm-work-object-check` passed the exact 23-object closure: stage `decision_pending`, merge state `clean`, blockers empty, next action `publish_decision`, projection `aa4f24f4d86b438ad9516e5fb3c6a7635f620c86fc96031932e3bbbc5c4c581c`.

No Python, NumPy, checker, hostile mutant, seed, RNG, model, experiment, validator, Lean, Lake, or CI command was rerun for this Decision. The adjudication consumes only sealed Git topology, object and file hashes, receipt closure, and the independent PASS Review.

## Preserved failure scars

The failed ambient-Python runner-source predecessor Candidate `e436057d94aa1243d28db4035bbb775830d4d5c83923263c0e905c0b40f9e16a`, receipt `b5316b8e11c9a5ee2b1c7b541fbaee31bfa0b5dbb45be6438be36e5b97a68549`, and closed tip `2f6247e4b5ccadc3d298b1bbc3692d69360bfab3` remain failed and credit-false.

The first envelope attempt also remains failed and credit-false: Work `lmw2-ebf4810b9b93fab70beea91c4750b0fc`, WorkSpec `a80cdc190b720518fb1a575c3586a936c6964c3e2ac583cca1621aa61ff2f97b`, red Candidate `9fb3806b86b51a92df142fe29938a8469b21def77707ff81cb11a7a96b26c207`, failed focused receipt `3ed5c055984a2e6bfc234011fd665c9a92668ab5b35dc7cb6383060669244487`, and closed tip `d4f2916ec8a1b1e1f424a05e5a65ca5a4eab54ad`. It failed with `common.V4Error: decision path must be absolute`. The successor corrects only that defect and the pre-registration-caught untracked-path guard defect by using absolute regular Decision paths and a NUL-delimited exact porcelain guard. No retry or later success erases either scar.

## Hard ceiling

This Decision authorizes no execution, scientific seed or RNG use, lease, nonce disclosure, executor identity, scientific WorkSpec, immutable RunReceipt, output, result, empirical finding, equilibrium-propagation claim, convergence, delay learning, task success, protected-memory retention, protected-rank growth, energy or device conformance, Physical Nursery event, Living Mind capability, integration, safety, or architecture-rung credit. A later governed scientific WorkSpec, separate executor, one-shot lease, and immutable result lifecycle remain mandatory.

## Independence

Decision maker `fresh-lm-core-evidence-adjudicator`, session `20260821T125147Z-fresh-lm-core-evidence-adjudicator-f98436d2`, is distinct from the WorkSpec author, Candidate producer, and software reviewer actors and sessions. No correction or supersession edge is introduced.
