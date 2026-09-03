# Phase50 bounded-degree nonstar exact qualification — independent software Review

Verdict: `PASS`

Review kind: `software`

Reviewer: `fresh-lm-core-software-referee` / `software_reviewer`

Reviewer session: `20260903T174445Z-fresh-lm-core-software-referee-f0c4685b`

Hostile rule applied verbatim: “a review that finds nothing is a FAILED review”. This review found and records a real durability and hermeticity limitation: the Git-bound Candidate carries a compact receipt that binds the output streams, but the full timeout/cache/cleanup receipt and the raw streams remain only in local coordinator custody; the trusted executables and individual compiled artifacts are not byte-attested. Those are material limits on portable replay, not contradictions of this explicitly credit-false, ordinary-toolchain/verified-cache Work.

Method: fresh FATAL-capable static review in the clean producer successor worktree at source tip `aa08814a5e657f493d19715b4bfda88aa4782a9c` / tree `a7e972229c4d60929d470f119f1d9307d41b48df`. I read the complete governing files, WorkSpec, Candidate, focused and operational receipts, all 282 retained stdout lines, empty stderr, all fourteen frozen inputs, all four Lean source modules, the audit/check instrument, the preregistration, the cited imported definitions, the adoption/registration/publication history, and the producer handoff. I independently recomputed object, file, argv, environment, receipt, stream, Git-object, and source-subtree identities. I did not invoke the checker, Lean, Lake, tests, generators, gate, registration, qualifier, or any proof search; did not edit frozen source or the Candidate; did not render generated views; did not move `main`; and do not publish a Decision.

## Target, independence, and native state

- Work: `lmw2-5bb987407b988f10744a4f3fd9eb4ed1`, display `LMFORMAL_PHASE50_BOUNDED_DEGREE_QUALIFICATION_001`, generation zero.
- Manifest: 7,272 canonical bytes, raw SHA-256 `5bb987407b988f10744a4f3fd9eb4ed1ba265975ecad948a06366af874422dd3`. Its first 32 hex digits yield the Work ID and match the author context.
- WorkSpec: 9,040 canonical bytes, raw SHA-256 `b0b24c5e03ea2fea04158a7db05e6e2cb7c6348aa9580c907cdf316dd68c187e`, independently recomputed logical SHA-256 `200ad911a7fb63345bc347de60ab7aba63182615c236ace69c2c994a5180f7b3`.
- Candidate: 3,123 canonical bytes, raw SHA-256 `d71a700a795d08b478716f16afacc812e4f3c93a9634bb810bde8f90c6476299`, independently recomputed logical SHA-256 `be2b134520d8a4fcbe72866969c104d1de4b9cb3fde4b237730ca8a0789b9677`.
- Producer: `codex-retention-builder-v1-4`, session `20260903T171704Z-codex-retention-builder-v1-4-9fe6dd4f`. Author: `codex-retention-sensitivity-v12-author`, session `20260903T171311Z-codex-retention-sensitivity-v12-author-60a68ce9`. This reviewer actor/session is distinct from both.

Before opening the write session, native `lm-work-object-check` returned `PASS`, object count two, stage `candidate_submitted`, next role `software_reviewer`, sole blocker `missing_review:software`, Decision absent, merge state clean, and projection SHA-256 `83414589c352e741977e99c62969eb31ded27d31b048ae8b4179755829ec0a52`. The unfiltered native review budget contained no malformed records and reported software used zero, remaining two; the software-filtered `--check` independently returned allowed with the same counts.

## Git ancestry, source identity, and write-boundary attack

The governing introduction and execution chain is linear under native Git object inspection:

1. WorkSpec prepublication `42e738493ddb54265106f58afb195eb2c39de8d4` / tree `0a2d10bccadf84a8497e01720b666ef2546470a1`;
2. manifest plus WorkSpec introduction `24fe6e72b9a2843d5e1065c605c9537dbf432105`;
3. settled clean authority/main `478efcfebb39fc03faae171d8f2c07e5f0e87f9b` / tree `f47493ca5aa3d63a15992a582d025a18ca5c4b76`;
4. candidate commit `1792af28152b16fa4a0372ce4a55f0fe15ea706f` / tree `0be4063a5eab7b1b978e5ba6902f43ee18f06454`, whose only delta is the focused receipt;
5. Candidate publication `d4fa0d3098e0df5d45b61b4a12c376b151b7ed67` / tree `771b5c760d51d615e3001fbaa14358bd81a6e4b6`, whose only delta is the Candidate object; and
6. producer close `aa08814a5e657f493d19715b4bfda88aa4782a9c` / tree `a7e972229c4d60929d470f119f1d9307d41b48df`, whose only delta is the committed COMPLETE handoff event.

The accepted source commit `5f5c5fd229f40d2003e8fb7d1703b4b3af672011` is ancestral to authority. Its `Foundation` subtree is `78bc8ae9055d6d28a207b690923a90e110cc9d69`, identical at the accepted source, WorkSpec ancestor, authority, candidate, Candidate publication, and producer close. `main` remained exactly at authority throughout review. The pre-review worktree had zero ordinary porcelain-v1/v2 bytes. No frozen-source delta exists from adopted source to authority or from authority through producer close. Thus all declared canonical source write paths were unused; this does not pretend that the build made no ignored `.lake` cache/build writes.

The Candidate is genuinely receipt-only. Its sole inventory item is the 3,923-byte focused receipt, SHA-256 `485f78fa207b09c7d6a279e77685639189ae1d0ca660f97fd5a0ec544ae54f2c`, Git blob `c6ede1e5f92a7ed5c1b17b81a285d59f4fab88cd`. It does not smuggle modified theorem source under a success record.

## Frozen-input and retained-run integrity

All fourteen current frozen hashes independently match the WorkSpec, and retained stdout reports the same fourteen successful checks once before and once after the focused build/audit:

| Frozen input | SHA-256 |
|---|---|
| `BoundedDegreeLearningGadgets.lean` | `98b3a25a10468a1809f5fdd6e7f2cea7cf3793d67cacaf23970775f79953189b` |
| `BoundedDegreeLearningGadgetCascade.lean` | `de373bbb7b29de84c7e0ac587c2db37e73f7cd6f7fd9bd9d8a49d0ec3d9284f1` |
| `BoundedDegreeLearningGadgetProcess.lean` | `407565c39aa56684ba77cb94ff527db7a9a0839b5af62a04a96b367dd3c286b5` |
| `TwoSquareLocalLearning.lean` | `b595553a6cf48dcbe0340fe3c03a9c0e788359818a16b29a63dc0d619bc61223` |
| `Foundation.lean` | `90be0134dc28d244eafae15b9dfd8d8c450d6f0574abbbdcd3453686098423ff` |
| `PREREG.md` | `f324c2581bf5b254193b9d39da4ec93b5425771aad57d90ac28d5173b449c708` |
| `check.sh` | `60df6300e2fc4f43f1532ae3256d6bdb02b179f6ef7b36d105c870d8927f68a9` |
| `axiom_audit.lean` | `8705e84288026ec414da281b14ea5c15b3d8a85664fbc78d2e2715d595d353d6` |
| `authoring_manifest.json` | `9d013cf1e2eac5c6c4e5b05a3369fe9d9532088d26c23eb4d9cba0a6f2822d33` |
| `lakefile.toml` | `ff6573c055fa8a05797f7026cc829ce9c8fd22b57d3cd315bd7c3c6d5eb88b22` |
| `lake-manifest.json` | `3ea3c4e7ec2d24e7fa5858eba32f6556e8d4657bb16d5e93c033a802fcff985e` |
| `lean-toolchain` | `33cbab0d3ba76bdf58d9f3638748f12cb9e3befb1336b223ddbd3567589a09e8` |
| `AXIOM_ALLOWLIST.txt` | `40c1d234aac99f6bb05ae5ff60a03fe10f06c1c406e38d3840b1361dd5f00cbd` |
| `LMHYP-0038.json` | `761176a8eeee756830155f2dcc5bfc6b64dc65bfb462f9771ebc44d793091810` |

The default coordinator root contains exactly one retained run directory for this Work: `20260903T171608Z-d9eb4ed1-qualify-phase50-bounded--1cb22878`. Repository custody contains one WorkSpec, one Candidate, one focused receipt, one candidate commit, one publication commit, and one producer close. The exact argv digest independently recomputes to `3028053df258f40f26063df4f91221e49f3aec2abea86a78f4a14b528e559ef1`; the actual/public environment digest recomputes to `4fddab1b3c58e4d3cd8850d835f7d5266822e268d10c67266006dc0983316c46`. Both agree across WorkSpec, focused receipt, and full operational receipt.

The retained operational receipt is 6,918 canonical bytes, mode `0444`, raw SHA-256 `044d9729dc7a53b778ffb10886bb7b8171797afe8b5be2bf29f6f36644fb7693`, independently recomputed logical digest `a728c4a8983037feb1e2c29116be63410f25388cf08a41039e12ecb1a3fac9f5`. It records `passed`, exit zero, no signal, no lifecycle errors, no truncation, credit false, duration 886.556330 seconds under the prospectively registered 1,800-second child timeout, clean post-command status, and successful cleanup/handoff. Its final source commit/tree equal the producer close.

Retained stdout is exactly 19,797 bytes at SHA-256 `5ae12f073d7fd12963c3b4cd31b48f9a99e156e9be8e44ed3ad88f718dabdc19`; stderr is zero bytes at the empty SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Stream identities agree in the files, full receipt, focused receipt, and Candidate. Stdout contains exactly one `Build completed successfully (8594 jobs).`, four module audit markers, one combined audit marker, 28 frozen-input `OK` lines, and one final `PHASE50_EXACT_SOURCE_QUALIFICATION_OK modules=4 required=24 credit=false` marker. The few `ring tactic failed to close goal` strings are successful-build linter suggestions, not failures.

Cache custody reports `clonefile` and `verified_copy_on_write`; source and worktree verification strings match on 8,492 up-to-date jobs and 8,113 Mathlib artifacts under key `foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9`. The retained marker is 990 bytes at SHA-256 `0ec4bd3c6af0ab01fae3c09b50fa0dba3e2b1823db298d6be09a3936c4eea93c`; an independent retained-cache census found 8,113 artifacts, 1,767,505,208 OLean bytes, metadata digest `629fbde122070e033040e117446f2efdfb11a354c6a7ec5adf49ea1adcf05d6e`, no missing/unsafe artifact, and all nine package heads at the manifest revisions. Cleanup records activity stopped, COMPLETE committed handoff, empty cleanup/lifecycle errors, finished state, and no surviving matching activity record.

## All-owned audit and exact required surface

The audit freezes exactly 5 + 5 + 4 + 10 required names, requires each exact module owner and `.thmInfo`, then traverses every constant owned by each module. It rejects every owned `.axiomInfo` and applies `collectAxioms` to every owned declaration, allowing only `propext`, `Classical.choice`, and `Quot.sound`. Its final count predicate is only `count >= required.length`; therefore the exact totals below are retained observations, not an instrument-enforced equality invariant.

Stdout reports module totals `32/93/26/86`, forbidden zero, required `5/5/4/10`, followed by the combined 24-name marker. Static source inspection independently found each required name as an owned theorem:

| # | Required theorem | Source line | Load-bearing content checked |
|---:|---|---:|---|
| 1 | `maskCue_gram_of_chainGeometry` | Gadgets:103 | derives the `2q/2/0` Gram values from incidence |
| 2 | `maskCLREuler_localAligned_eq` | Gadgets:213 | actual observed-phase fold equals the aligned comparison under local evidence |
| 3 | `maskCLREuler_selected_displacement` | Gadgets:277 | derives whole-field displacement under symmetry/readiness/alignment |
| 4 | `localAligned_nonempty` | Gadgets:125 | constructs a bipartition alignment witness |
| 5 | `quarterTriangle_not_zeroAligned` | Gadgets:140 | excludes the odd quarter-grid triangle |
| 6 | `cascadeField_eq_scheduledField` | Cascade:415 | derives equality for every `t <= m` |
| 7 | `cascadeSelector_eq_current` | Cascade:425 | derives the unique-hot causal owner order |
| 8 | `cascadeField_selected_delta` | Cascade:429 | derives the actual aligned update and gain `1/(2(q+1))` |
| 9 | `cascadeResidual_closed` | Cascade:445 | closes the signed residual classes |
| 10 | `cascade_terminal_retention` | Cascade:450 | proves selector none, strict subthreshold terminal residuals, and strict improvement |
| 11 | `gadgetLaw_replay_closed` | Process:98 | preserves adapted raw replay for policy-driven proposals |
| 12 | `gadgetLaw_sharpGood_supported_closed` | Process:209 | closes positive actual normalized `policyRow` atoms |
| 13 | `gadgetLaw_acceptedWrite_marked` | Process:275 | changed history implies selected-profile marking under sharp-goodness |
| 14 | `gadgetLaw_unmarked_supported_inert` | Process:252 | preserves exact history and selected profile for unmarked supported moves |
| 15 | `twoSquare_geometry_nonstar_active` | TwoSquare:271 | proves nonstar geometry, degree bound, positive initialization, every-edge activity |
| 16 | `twoSquare_initial_residuals` | TwoSquare:184 | fixes gain `1/10`, threshold `9d`, residual `(10d,-8d)` |
| 17 | `twoSquare_twoStep_learning` | TwoSquare:204 | proves counts, phases, nonalignment, selectors, residual trace, terminality |
| 18 | `twoSquare_twoStep_kernel_cylinder_positive` | TwoSquare:233 | proves both normalized atoms and positive two-step cylinder mass |
| 19 | `twoSquare_sharedRung_ablation_halts` | TwoSquare:331 | shared-rung deletion gives `(4d,-8d)` and no hot task |
| 20 | `twoSquare_cycleEdge_ablation_differs` | TwoSquare:360 | private cycle-edge deletion changes actual displacement |
| 21 | `twoSquare_nonoracle_localGate_control` | TwoSquare:400 | proves a distinct shifted accepted pair and positive normalized atom |
| 22 | `twoSquare_process_boundary_controls` | TwoSquare:466 | binds off-policy, self, unsupported, B0/B2, and frozen-actuator controls |
| 23 | `twoSquare_ambient_alignedOutside_control` | TwoSquare:525 | accepted positive outside-support move remains unmarked outside sharp-goodness |
| 24 | `twoSquare_phase50_capstone` | TwoSquare:568 | combines the finite generic class with the active two-square witness |

The four source modules contain no whole-word `sorry`, `admit`, source `axiom`, `unsafe`, or `opaque`. There is exactly one capstone `NodeMeta` and exactly one umbrella import, as frozen. That is source-shape evidence, not registry or architecture credit.

## Semantic attacks on the construction

The generic object is a finite path-overlap sufficient class, not a field of desired conclusions. `ChainGeometry` supplies ordered injective undirected edges, exact mask cardinality, consecutive overlap one/nonconsecutive overlap zero, coverage, a degree bound, and a two-coloring. Mask support at most `2q` and Gram `2q/2/0` are derived. `localAligned` is inhabited from coloring; the odd triangle control proves why that sufficient bipartite route is not vacuous.

The actuator-substitution attack fails. `maskCLREuler` is literally the fold of `selectedReciprocalCLREuler 1 cycleRadius 1` over the proposed observed phase, so the update is a real scalar CLR field operation. Scheduled fields, first-owner values, represented gain, residuals, and terminal targets are comparison/proof objects rather than inputs to the actuator. Under `q >= 3`, the cascade derives equality with the schedule, selectors `0,1,...,none`, gain `1/(2(q+1))`, the residual trace, and strict terminal retention.

The oracle-smuggling attack fails. The primitive `gadgetLaw` actuator, cyclic sparse Kuramoto rates, unique-hot policy, and admissibility gate consult the coupling field, action, and observed before/after phases. Canonical destination phases and history stage occur in invariants and proofs, not as primitive rate/policy/gate/actuator inputs. The global nonzero phase-shifted accepted pair is concrete evidence that the gate is not a lookup table for one distinguished witness path.

The raw-rate/kernel substitution attack fails. The process proof separately establishes raw replay, then closure on positive atoms of the actual normalized `policyRow`. In the fixed witness both actual normalized atoms are positive and their PMF product is the positive two-step cylinder mass. This is not merely positivity of unnormalized rates.

The decorative-nonstar attack fails. The fixed graph has six sites, seven edges, degree vector `2,2,3,3,2,2`, and two C4 masks `{0,1,2,3}` and `{2,4,5,6}` sharing exactly the edge `(2,3)`. Every physical edge is initially positive, every selected edge receives a nonzero actual write, and the actual path is
`[1,0,0,0,0,1] -> [0,0,0,0,0,1] -> [0,0,1,0,0,1]`, with counts `0/1/2`, selectors `0/1/none`, residuals `(10d,-8d) -> (2d,-10d) -> (4d,-2d)`, and terminal retention.

All eight frozen control groups are substantive:

1. deleting the shared rung halts routing;
2. deleting a private cycle edge changes the actual displacement without laundering that weaker result into forced halt;
3. a frozen actuator can accept a record while leaving the decoded field unchanged;
4. supported off-policy, genuinely unsupported multisite, and self proposals separate support, acceptance, and state preservation;
5. budget-zero and budget-two states expose terminal/no-advance boundaries;
6. an already-aligned ambient source has a positive accepted outside-current-support move that appends history but does not mark the selected profile, making active nonalignment load-bearing;
7. a global nonzero phase shift of an accepted pair is also accepted; and
8. a triangle cannot realize zero cosine on every edge of the quarter grid.

## Attack manifest and outcomes

| Attack ID | Adversarial question | Outcome |
|---|---|---|
| `OBJECT_IDENTITY_AND_ANCESTRY_SUBSTITUTION` | Can a different WorkSpec, Candidate, authority, tree, producer, or source ancestry masquerade as this target? | `resisted`: logical digests, native objects, sole-parent chain, and invariant Foundation subtree all agree. |
| `SOURCE_MUTATION_OR_WRITE_SCOPE_ESCAPE` | Did qualification rewrite source under an allowed path, or did the Candidate hide source changes? | `resisted`: all fourteen hashes repeat pre/post, Git is clean, authority-to-close source is invariant, and Candidate inventory is receipt-only. Ignored cache writes remain explicitly outside this statement. |
| `RUN_ATTEMPT_OR_OUTPUT_SUBSTITUTION` | Are there retries, alternate retained output, truncation, or a hand-authored success marker? | `resisted`: one preserved default-root run, exact stream hashes/bytes across four bindings, no truncation, exact marker census, and exit zero. The impossibility of deleted/alternate-root/manual runs is not claimed. |
| `ENVIRONMENT_CACHE_TIMEOUT_AND_CLEANUP_ERASURE` | Were environment, prospective timeout, cache verification, or terminal cleanup omitted or contradicted? | `resisted`: env/argv digests recompute; 886.556 seconds is below 1,800; COW verification and artifact census agree; lifecycle/cleanup are clean. Full lifecycle custody is local, as limited below. |
| `HASH_PREPOST_AND_ALL_OWNED_AUDIT_EVASION` | Does the audit check only theorem names or only selected declarations? | `resisted`: exact ownership/theorem kind for 24 names plus every-owned-constant axiom traversal and a second complete frozen-input hash pass. Counts are observed rather than equality-frozen. |
| `SUPPLIED_SUCCESS_OR_ORACLE_SMUGGLING` | Are Gram values, schedule, destination, history stage, or represented gain fed into primitive dynamics? | `resisted`: incidence-to-Gram and CLR displacement are derived; primitive rates/policy/gate/actuator lack the forbidden oracle fields; shifted-pair control is accepted. |
| `DECORATIVE_NONSTAR_OR_INERT_EDGE_LAUNDERING` | Is the second cycle decorative, hub-shaped, or dynamically inert? | `resisted`: exact two-C4 incidence, degree sequence, all-edge initial positivity, selected-edge writes, and both ablations are proved. |
| `CONTROL_AND_BOUNDARY_ERASURE` | Can positive raw rates be sold as normalized path law, or marking/terminal/support boundaries be collapsed? | `resisted`: actual `policyRow` atoms/product and all eight concrete control groups are present. |
| `CLAIM_CEILING_AND_PHASE51_CREDIT_INFLATION` | Can this finite witness be inflated to minimality, all bounded-degree graphs, arbitrary targets, almost-sure/infinite-volume results, registry completion, or architecture credit? | `resisted`: the WorkSpec/source disclaim each enlargement and leave Phase51 open. |

## Genuine limitations and claim ceiling

The largest surviving limitation is evidence durability. The Candidate binds authority, exact argv/environment, exit status, and stdout/stderr sizes and hashes through the committed focused receipt. But the full operational receipt containing timeout, duration, cache, truncation, and activity-stop fields is only a read-only, self-hashed file in local coordinator storage; it is neither committed nor referenced by the Candidate. This is lawful only because `require_immutable_run_receipt=false`. Consequently, a portable clone cannot reconstruct the whole lifecycle envelope from Git, and the one-run census proves one preserved default-root coordinator run—not the impossibility of a deleted attempt, alternate coordination root, or manual out-of-band execution.

The build is also intentionally non-hermetic. The focused `check.sh` builds the four modules and runs their audit; it hashes but does not rebuild the root `Foundation` target, regenerate registries/views, attest executable bytes, attest individual `.olean` bytes, or prove post-hoc physical block sharing. The audit imports at `trustLevel := 1024`. Its theorem totals are observations because it enforces only a lower bound after all-owned axiom checking. These trust edges are explicitly disclosed by the registered ceiling and are why this remains engineering evidence with credit false.

This PASS certifies only the frozen finite `Fin n`/`Fin m`/`Fin e` sufficient path-overlap/bipartite class under explicit `q >= 3` and per-geometry degree bound `D`, plus one fully active two-C4, six-site/seven-edge, degree-at-most-three, co-calibrated two-write witness. It does not establish a logically minimal hypothesis characterization or all bounded-degree graphs; arbitrary-target learning; almost-sure absorption; uniform completion time; strong Markov behavior; local clocks/Harris construction; nonexplosion; infinite-volume existence or convergence; continuous physical approximation; registry/adoption completion; device, runtime, capability, integration, or architecture evidence; or any rung/credit promotion. In particular, the roadmap's stronger literal “minimal structural hypotheses” language is not discharged. Original Phase51 remains open.

## Punches and verdict

Punches: none. The limitations above are real but already inside the registered, credit-false trust boundary; none falsifies this exact Candidate.

`PASS` — the exact receipt-only Candidate, single preserved qualification evidence, unchanged adopted source, 24 required owned theorems, all-owned axiom audit, actual finite CLR/process semantics, active two-square dynamics, eight controls, and bounded claim ceiling cohere. A distinct `decision_maker` may adjudicate only Candidate `be2b134520d8a4fcbe72866969c104d1de4b9cb3fde4b237730ca8a0789b9677` at this finite sufficient-class ceiling. This Review grants no Decision, release, Phase51, registry/integration, architecture, or scientific credit.
