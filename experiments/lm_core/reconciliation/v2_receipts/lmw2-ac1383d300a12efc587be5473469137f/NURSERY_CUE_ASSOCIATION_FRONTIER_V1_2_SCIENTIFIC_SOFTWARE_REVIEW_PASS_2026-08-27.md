# Nursery Cue-Association Frontier V1.2 scientific software Review

Verdict: `PASS`

Review kind: `software`

Reviewer: `fresh-lm-core-software-referee` / `software_reviewer`

Method: independent static, sealed-evidence audit only. I did not run a test,
checker, scientific command, synthetic command, dynamics, RNG, seed conversion,
result validator, rerun, recovery, or canonical-main mutation.

## Exact target and linear ancestry

- Work: `lmw2-ac1383d300a12efc587be5473469137f`
- WorkSpec: `002aa2d4eb741d0125db343c5c2defc155223e67eef573e61b9729ebe2511e3b`
- Candidate: `c0dbd43da4a93995ac6e8bb256e258952792dd764f0e14a730e0968c90572043`
- Candidate commit/tree: `3fdfaefbeea55b57c2d68d63814a7be479dcb804` / `d9e8b894f31457a2f3e157bb6633d3bcf3ed2bf8`
- Candidate parent commit/tree: `d34520f4533591213f7b25015b4d565e429e8b62` / `94801e85b4a8b9804014b5b1de8be82a6665f90c`
- Candidate publication commit: `6bdb7a179749499086a8a918024b9f925d413857`
- Clean producer-closure tip/tree: `ab2be85cf0edb39da1df36a46f4a82492ac52622` / `b585d2db40330447ddca504e305e0218f294be53`
- Preceding CONTRACT Review: `eaf8a89f7e76a5b9adcc6b286113bcaec2e841c770a604af1b8f021108be1277`
- Preceding PREREG Review: `2e08b74a987ac81fae6447cd2a69eeff11ab3b665d863f6d48e780fa9112d723`
- Linear preregistration closure tip/tree: `96b7bf93f27d1ce5001010b75e848d0b9f83a31d` / `2aad93a0c9ea7deb392857e8a6c39da778cd74cd`
- Producer: `codex-retention-builder-v1-4`, session `20260827T142002Z-codex-retention-builder-v1-4-0421e472`

The Candidate is generation zero and changes exactly one path: its immutable
readiness operational receipt. The Candidate publication and producer handoff add
only the Candidate object and closure event. They do not modify source, lease, or
result bytes.

## Activated source and authority closure

The execution authority is exact clean main `d34520f4533591213f7b25015b4d565e429e8b62`.
All fifteen postimages activated by V1.2 source Decision
`fd0eea40da935e7ba7d574f9ab0b0ddea518871539194f259372d421ecaa9a9a`
remain byte-for-byte, Git-blob-for-Git-blob, mode-`100644`-for-mode-`100644`
identical at the Candidate parent. No activated postimage changed between source
Review integration and scientific registration/readiness. The protected set is:

1. `research_registration.py` — SHA-256 `aec973c4d85b40f3b9584009f218b3c02c1cfac90ef7b1bef90d5dce84707898`, blob `261b1753bd3a97e0bc601cbb1551051cd640d897`.
2. `scientific_result_publisher.py` — `5e952a5d34d9cb13819c8dd503808b88d565a80bb943e84f505cbea35994574c`, blob `9b39f9f7c07c91e9f82f524788b588769d75da10`.
3. V1.2 `README.md` — `d4635e10d74bcf0d6d3a555d294849acc5f965bce55899e8ac358989725cc4b2`, blob `d7a8e40c67b6f0553b406396b765b36b1f577cda`.
4. V1.2 `__init__.py` — `4460c5fe018f5243cc4a0d8f8fe264e1618e5f1e02e56bed5c85be758d8547dd`, blob `ded04d8c90f927203d25b3287cddf05837e929fc`.
5. V1.2 `model.py` — `fd779322fd53fa570f9dafe61fc023c73296665f90f766cbd5236861baaa7dbe`, blob `72656b1fa1d7191f39221f24f0b8ec53219384e2`.
6. V1.2 `requirements-science.lock` — `c52b5c58a630fa323bbc9ae984af5369ad9e87e0890f0b92156326656f7b48e3`, blob `e6d080a3a08e49629362c0714a7734913031b435`.
7. V1.2 `runner.py` — `efc00211ee22a12fd2a83af8dbd43ce1c924e8b79824eb7fb92fe4a6c01f6643`, blob `f5e5056a2a20e962fee8ac72f5f4b5b19c746c48`.
8. V1.2 `scientific_preregistration.json` — `da463421903642e4dcab56caaa4d28553e2dea5ca40c84b38b0a820d8f8b4a52`, blob `82fa06a4b364de86b752211c396aa71a8402f5dd`.
9. V1.2 `source_contract_check.py` — `18670514a7160e414a02904d55a62cb87812dce84269658ed2fcc0976fe4e205`, blob `a2010dda573b3a81872208fad33f00d5003aaf81`.
10. V1.2 tests package — `tests/__init__.py` SHA-256 `9f3fb8f3e556899b48339fbfda1850a76d23b5048c3ff7a33aad6eec4329b43c`, and `test_successor_bindings.py` SHA-256 `1d1105575c38049ace02e80324ff0b84ef16db1983762598d39d027d823eb8c7`.
11. V1.2 `validate_results.py` — `b34682cbe581d47e46fffb9b8f3c9000399b023df20a6355164228027d6316c2`, blob `40360c75bee34922ab4b4e671d572675163cfc4a`.
12. V1.2 design — `1969ecb73fe249d4252107051a02bdc216ac45cc645596dddeae13cb00a41faf`, blob `87ece1b1858512a8cc252cfd0a4340de829598e1`.
13. Runtime route test — `2495678f31d60fa5331164f8c9709509b0f0093dd5271bf0f2dbab3180afba0c`, blob `fc3cc787919f39eef6b9130cc5c7e2fe49c05481`.
14. Publisher route test — `d2a78e3b589f20849feda8c7c6e926255ec564adf26967a38b870c8b9fc56ea4`, blob `653044843ef2cadf467035e0ea222093b60acf16`.

The WorkSpec binds eight direct dependency tuples. Each named WorkSpec and
Decision exists at the execution authority, matches its tuple fields and generation,
and has terminal disposition `complete`:

1. V2 result: `lmw2-0f845171e9ed11b4153ac7a9d373ae79` / `6b31892898e002be8820fead64c749355d05de558a280657e69a662a8a52c02c` / `ef3c72ff7203bb33c0c1da9445c32099341b7e48995a04d28e54fa63457680ec`.
2. Publisher source: `lmw2-d9bce706b000f2281ea274239b13cb28` / `f88813df3af7e26f83820b315f935e6dac21ba8481ad46198ed6a6b9e5827b24` / `33db6f6ae606f7b4d4d04a3c49baaf90fcd93d2845b1b85bbd0f9716c1ebf5bc`.
3. Publisher activation: `lmw2-563867e5eda4d9649ad7fa6c14de7709` / `6ddc466eb0e24a28df8fdd63adf859044b24d819350d4367b2631272cd776081` / `5ef6a3064b034bd6a81d288eed22221fd6607ba8a754dfe53c99cfa1852edc96`.
4. V1 source activation: `lmw2-de56eb0b2fbddc3ed7306de60422f8aa` / `f9723f4634f722e24ccfb2aecf4ed5a69e9cc4f4e55e3781e30fae523d710abe` / `5012743593da55d04d0696c4c116c3d56c09b68378ae17a29886278df749691a`.
5. P2 rule localization: `lmw2-3d02b7649019dfd1213d951c8cdad5c0` / `4d080fc4b2f01e5ec4d7eb351d18f4275c1d3809955424facb4ab388849670f6` / `5429c923e505bb49d20a08bc2c1a3b4cad94dca49afc99083127d02bbadaa464`.
6. CRM source repair: `lmw2-dfa073d341ce8a21b8296fd6b404bb64` / `4558ee0eb84721d4a217dcdd93651df789bec8b5e740b794dd05a81ac78e7d1a` / `1da50142d517bf22f4663a09f7885d2b87d77a8127aeb61a5344f092f16485c4`.
7. E20 trace mechanism: `lmw2-5c60bc398454c1ac2232f33cf57fdb30` / `201648f3d3f63fb8ff1155b8310e003f1e454ff8d4bb806756d129cead541c6f` / `a20ea81d718fdfbe8270fcb013f636a5d70b2c87ff2cbf8efddeb6e14f4e52b5`.
8. V1.2 source activation: `lmw2-e22be950df04f46e935daaae495081b6` / `00f00264ba986953ef55a8b9e9c61ddb473c2a1c0795cdcde9599490127e6f8d` / `fd0eea40da935e7ba7d574f9ab0b0ddea518871539194f259372d421ecaa9a9a`.

The result publisher's generic authority snapshot traverses every dependency in
this exact WorkSpec, so the eighth source Decision is authenticated even though
the protocol adapter's frozen inherited-mechanism minimum is the earlier seven.

## Production learning path

V1.2 owns `train_association`; it is not an alias to the V1.1 autonomous-
completion/running-mean trainer. Each presentation uses the current association
in the existing 0.25-second teacher-clamped transient. At clamp-off it captures
exactly seven teacher-output phasors. It then runs an exact 20-second completion
with the source cue held at strength 8, the carrier unchanged, the association
matrix zeroed and association gain zero, and only the seven local output drives
`8 Im(e_j exp(-i theta_j))` added.

The trace has `tau=20/log(2)`, `rho=2^(-0.005/20)`, and analytic RK4 factors
`1`, `sqrt(rho)`, `sqrt(rho)`, and `rho`. Each step multiplies the trace by
`rho`; there is no modulus normalization, phase recovery, target-bank lookup,
pseudoinverse, least-squares solver, or batch fit. The trace is a local variable
inside completion and is not returned, stored in the receipt, or exposed to any
recall API.

Only the completed state reaches the literal complex NLMS update:
`x=exp(i state[:7])`, `y=exp(i state[7:])`, `q=A x/7`, then
`A += 7 outer(y-q,conj(x))/real(vdot(x,x))`. The implementation requires source
norm 7 and post-update interpolation RMS no greater than `1e-12`. The new matrix
is fed into the next training transient.

The shared runtime builds these associations before units, supplies the learned
matrix to the correct, wrong, no-cue, half-strength, and dropout pulse arms, and
uses the all-zero matrix for the untrained arm. Release invokes carrier-only
dynamics, removing cue and learned-association drive. This is a natural closed-
loop test of whether the learned output state enters and then remains in the
carrier basin; no teacher or trace can prop up pulse/release inference.

## Version, registration, validator, and publisher isolation

V1.2 owns distinct experiment, protocol, command, package, preregistration,
question key, seed namespace, output root, lease path, claim/result/completion
schemas, journal title, validation token, registration entry, and direct publisher
adapter. V1.1 remains immutable and its negative result cannot be renamed into a
V1.2 result.

The V1.2 runner binds the original shared V1 runtime directly to the V1.2 model
and envelope; all changed globals restore in `finally`. Dynamic calls therefore
reach the local V1.2 trainer while unchanged inference stays on authority-exact
V1.1/V1 objects. The V1.2 validator binds the original shared validator to the
V1.2 model and runner and restores both in `finally`; it requires V1.2 schemas,
identities, seed commitments, training-rule token, source manifest, arm census,
pairing arithmetic, gates, aggregation, and terminal order.

The publisher route is keyed directly by
`NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2_GOVERNED`; fabricated successor aliases
remain unsupported. Its binding is protected by a reentrant lock and restored in
`finally`. Its isolated loader removes ambient `experiments.*` modules, puts only
the execution-authority worktree first, authenticates every executable V1.2,
V1.1, V1, and V2 carrier byte against the authority commit, verifies namespace
and module origins, pins the direct V1.1 base and V2 carrier identities, retains
authenticated NumPy, and restores `sys.modules` and `sys.path`. I found no route
for stale-checkout module bleed or cross-version relabeling.

## Custody, refusal order, and one-shot boundary

The governed runner checks exact output and lease arguments, then queries the
Foundation activity projection and requires exactly one matching active V1.2
Work assigned to actor `foundation-ci`. Only after that custody gate does it
check interpreter/NumPy identity, preregistration identity and textual seeds, and
fresh output-root absence. It then creates the exact lease as a regular,
single-link, read-only file using `O_EXCL`; only after the sealed lease exists does
it convert the four seed strings to integers. Dynamics start after conversion.

The four seeds are fresh protocol-scoped text `2026083101` through `2026083104`,
with the four exact WorkSpec commitments. No arm, prefix, outcome, terminal, pass,
or fail label is admitted into RNG purpose strings. The runtime forbids the
scientific retry override, excludes `candidate_readiness` from attempt
consumption, and records a 600-second outer wall; the assay itself installs its
480-second internal wall.

The result root must be absent. Corpus writes use exclusive closed creation and
produce exactly `result.json`, `EXPERIMENT_JOURNAL.md`, `output-manifest.json`,
and `COMPLETE.json`; every file must be regular, single-link and read-only, and
the total is capped at 5,000,000 bytes. The scientific publisher requires an
execution-ready projection with CONTRACT, PREREG, and SOFTWARE Reviews, refuses
an existing RunReceipt, validates the Candidate Git seal, authenticates every
WorkSpec dependency at the execution authority, checks exact write scope, lease,
corpus and stdout bindings, then emits one immutable RunReceipt for later RESULT
Review. Executor/result-reviewer/decision-maker separation remains mandatory.

The actual readiness receipt is 1,954 bytes, SHA-256
`8597ae48b85ea4eff6f4db2679da524aa700d95e6ba92c5eb1a0a48f8dc0b06f`.
It records `candidate_readiness`, the exact environment digest
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`,
a 600-second outer wall, exit code 2, empty stdout, and the exact 87-byte stderr
`INVALID_ASSAY: governed scientific execution requires packet-assigned executor custody`.
That stderr has SHA-256
`1de403327fc8db433d02807f7d52bf749701e74aa8e541f3c8efa63f94ae6bd7`.
The producer worktree is clean, and both exact V1.2 lease and result roots remain
absent. No RunReceipt exists. Thus readiness stopped before lease creation, seed
conversion, RNG, training, pulse, release, result, or publication.

## Hostile findings and ceiling

| Attack | Outcome |
|---|---|
| Source or dependency substitution | Resisted: exact activated postimages and all eight COMPLETE tuples bind. |
| Legacy trainer or open-loop mechanism substitution | Resisted: local trace+CNLMS training feeds the next transient and learned pulse arms. |
| Teacher/trace leakage into recall | Resisted: trace is local and discarded; pulse/release APIs have neither teacher nor trace. |
| Cross-version relabeling or stale-module bleed | Resisted: distinct identities, direct route, authority bytes, isolated imports, and restoration bind. |
| Custody bypass or early seed conversion | Resisted: packet actor, fresh-root, sealed lease, then conversion ordering is fail-closed. |
| Lease/output collision or partial corpus | Resisted: absence guards, `O_EXCL`, sealed files, exact four-path census, and byte ceiling bind. |
| Readiness failure laundered as science | Resisted: exact custody refusal, receipt-only Candidate, absent roots, and no RunReceipt bind. |
| Retry, seed selection, or attempt laundering | Resisted: disjoint committed quartet, no selection budget, readiness exclusion, and one-shot scientific execution bind. |
| Scientific/capability claim escalation | Resisted: execution remains credit-false finite simulated Rung 0 pending RESULT Review and Decision. |

Punches: none.

This PASS is only software readiness for the exact WorkSpec and Candidate. It
does not execute or interpret the assay, spend a seed, prove P2-P5 entry or
retention, construct a Lean `CueEntryReceipt`, certify a `StrongPLMBasin`, prove
asymptotic recall or learned memory write, establish arbitrary cue learning,
generalization, capacity, generic NPD, topology invariance, growth, biology,
biological memory, Nursery, Living Mind, architecture, safety, promotion, or
capability. Scientific execution remains one-shot under the exact executor,
corpus, independent RESULT Review, and distinct Decision boundaries.

## Verdict

`PASS` — the exact readiness Candidate is fit to advance to one governed
scientific execution only after this Review is published and the scheduler grants
packet-assigned executor custody. It grants no result or scientific credit.
