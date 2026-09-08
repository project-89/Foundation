# SH-03 / SH-04 exact-source review archive — 2026-09-08

## Disposition and review boundary

**PASS-with-punches for narrow formal source review** of commit `e486fda29719d3c571d77b290eba2ad66c5423ce`, tree `c1551f2bd083a1e14b0c4e1b60e521b669dfdf75`.

This archives the completed independent review by `fresh-runtime-referee` (provider `openai`) for packet `FND-LEAN-MIND-BRIDGES`. The mandatory standard, **“a review that finds nothing is a FAILED review,”** was applied with genuine FATAL authority. The first exact-source pass returned **FATAL** for `41a59037a60d1f32038cdd4d2f847c63f6ab5883`; one semantic correction and one corrected recheck followed. This archive does not conduct a third review or erase the original FATAL.

The verdict is neither full SH-03/SH-04 acceptance nor native Work, hypothesis, capability, registry or main adoption. SH-04b remains preparatory. Compiler/audit success and independent exact-source review are distinct from the future integration/full-CI boundary. No release gate or cutover was run by this reviewer.

The review read all three complete owners, the frozen contract/driver/auditor, the same-object SH-01/02 interfaces, and the relevant intake and Nursery boundaries. It attacked the actual query/servo connection, physical decoder and energy, admission controls, reached-history probability, phase-noise shadowing, delayed-label controls, and failure custody. The referee did not author the proofs, change source, run Lean, or execute a scientific experiment.

## Exact source and verification identities

All three final source hashes were independently matched to the working files, final build snapshots and audit025 snapshots/receipt. The final proof-script changes preserved definitions, theorem statements, the corrected guards and the bundle's claim ceilings.

| Owner under `Foundation/Rung0_Substrate/` | Final source SHA256 | Explicit named theorems | All-owned theorem declarations |
| --- | --- | ---: | ---: |
| `BoundedSuccessorActuation.lean` | `a1d0cce21db76945c895f2d84163d2b4799ea8414d06623e30e9fe5dac77cd91` | 45 | 68 |
| `FiniteSuccessorTrajectories.lean` | `1e9e1111863a795f57eb9b2c4059baab009e5de7cf9f02ed2bffcc5bb37b595f` | 24 | 57 |
| `DelayedSuccessorEligibility.lean` | `8c6598666ab223127139a9f8dfe89c7b3d3ec5380cd3207d5daf7b5252d1ecf8` | 21 | 37 |

The 90 named theorems and 162 new all-owned theorem declarations are different counts: the latter includes generated helpers, not 162 independent scientific claims. Audit025 also checked the unchanged 304 SH-01 and 76 SH-02 theorem declarations, for 542 owned theorem declarations total. These are not global registered-node counts.

Inherited owner hashes remained unchanged:

- `BoundedLocalAssociationLearning.lean`: `a5b4a758e8dad4f36dea338ed910249a9f7e679693784ac87a0f3ee897c4ead1`.
- `ObservedSuccessorAssociationLearning.lean`: `0a2c048c3efac75dc5f796314f8d5fa5c32448afec40b0e4d2b315f36f9ae90b`.

Final dependency-ordered builds 022/023/024 all returned exit 0 with genuinely empty logs, whose common SHA256 is `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Their current compiled objects matched the receipts:

| Build / owner | Olean SHA256 |
| --- | --- |
| 022 / SH-03 | `f381ddeb7ee0e4598808c6068e1daee07fe5781057e0bd8dcfb47cf6bb2c3b15` |
| 023 / SH-04a | `83620151e200fc704de5956d3e1bd8d926d765df49640ad2edafae9ef8291e88` |
| 024 / SH-04b-prep | `f83a863e54806974aa82d91256dfdd2ba8cf224c0c759192abdedf08c2f543c2` |

The final all-five-owner audit025 genuinely returned **exit 0** in **289.50214195251465 seconds**, within the unchanged 300-second per-call cap. Its raw log SHA256 is `c87f66dfb92eb15974012b7e10844b33be66c55c78e099a3d97f6d4a045ad357`; every owner reports forbidden count zero. The audit enumerates declarations by actual module ownership, checks the allowed namespace including private/generated declarations, rejects new owned axioms, and checks transitive axioms against `{propext, Classical.choice, Quot.sound}`. It does not merely inspect the headline names.

Receipts, source snapshots and logs are under `docs/EP_RUNTIME_BRIDGE_SH03_SH04_2026-09-08/attempt/call-NNN/`. They are author verification evidence independently authenticated by the referee, not a separate referee compilation or independent physical replication.

## F1 — original FATAL and the single semantic correction

The original SH-03 source hash was `1fb0afcee8c1e5116095c11abea6523df7ba3002730e57e2e4736413534241ba`; SH-04a was `019bc4c5239d55f33cc82bc179eacfd548b0ab201a89a19873a24d79b46f3f4f`. SH-04b already had its final unchanged bytes.

**High-severity defect:** `label_is_cosine_sign` required the declared `Admissible` lifted-phase interval, but both `settle` and `safeHop` admitted on signed margin alone.

The concrete attack used a true cue and all-hold query words. SH-01's actual reset/replay then yields raw=true, SH-02 predicts true, and the servo starts at normalized phase zero. Errors `(0,-1)` produce normalized phase `-1`. Its lifted true margin is `3/2`, so the old guards admitted and returned true, while `cos(-pi)=-1` gives the opposite physical cosine-sign label.

This counterexample violates `SmallErrors`; it does **not** refute the bounded-error success theorem. It refutes the broader margin-only admission behavior. Treating that distinction as merely a documented finite-model limit would have missed the actual guard defect.

The semantic correction at `d85adaa4e0d7160a14fdb05410cc2514fdc76968` requires **Admissible AND margin** in both guards. It retains the original actuator, error bounds, readout law and bounded positive theorems. The new `out_of_domain_quarantined` and `rejected_winding_witness` prove rejection and scalar logical retention; `safe_hop_rejects_domain` and `safe_hop_rejects_winding` reject the same actual all-hold-query counterexample in the trajectory admission path.

The corrected source therefore closes F1. No changed operating point, replacement learning law, hidden target argument or weakened scientific threshold was used to obtain that closure.

## Separate namespace-audit failures and preserved attempt

Two author-verification failures remained red while the corrected semantic recheck was pending:

- **Audit012:** exit **1**, not timeout. It rejected the generated declaration `_private.Foundation.Rung0_Substrate.BoundedSuccessorActuation.0.Foundation.Rung0.TransactionalGrowthSemantics.TransactionalGrowthOutcome.logicalState.match_1.splitter`. Raw log SHA256: `61880ff146d1f5d909261c81a71b6388c7fda94e928f39c2f6d30cd461fbc737`. Commit `28bc3a50` replaced three settle proof scripts with explicit constructor/case reductions without changing their then-current statements or definitions.
- **Audit021:** exit **1**, not timeout, with measured child duration **99.415410 seconds**. It rejected `Foundation.Rung0.BoundedLocalAssociationLearning.predict.eq_1`. Raw log SHA256: `b23b641b3966e56c5fa0fefd60da19f65208c2b97e2c272cd8880bd80d8b1121`. The final `e486fda2` delta changed only the proof bodies of `query_prefix_endpoint` and `safe_hop_rejects_winding`: definitional reduction and explicit all-hold witnesses replaced inherited unfolding requests.

These were namespace-policy failures, not discoveries of a forbidden axiom or mathematical refutations. They were not reclassified as passes. The unchanged audit025 subsequently passed the exact final compiled owners. These proof-script verification repairs remained within the pending second/final semantic review, not a third semantic round.

The attempt began once at contract commit `6109637364eb63586171680fd8be44188bf36edb`. Its original limits were 7200 wall-clock seconds, 90 compiler/audit calls and 300 seconds per call. Final audit completion was 2793.472179889679 seconds after that same begin, using 25 calls. There was no authoring-clock reset or replacement actuator.

The frozen files matched both that commit and `begin.json`:

| Frozen file in the bundle directory | SHA256 |
| --- | --- |
| `ATTEMPT.md` | `470f66192edee6bfcf6b6d2d1f77dbc8e17efb799308d16c3d8827f7ed7a7148` |
| `check.py` | `ef507faf4db4bbe9e325ebd3fcafac86d4c597cd3e623e1a53e9f07d4bb01c15` |
| `axiom_audit.lean` | `dcd053fb5a3828535a2ab2553fe7541be2a60ea31c4bc655c1bbbc49b240ca97` |

The author closeout preserves failed calls 001/003/005/007/009/012/016/018/021 and reports no timeout. In particular, failed development builds and their error-recovery diagnostics were not substituted for the final clean builds. The author's complete-census rehash is an author observation; this referee independently authenticated the load-bearing final build/audit bindings and the two namespace-failure logs described above, rather than claiming a separate rerun of all author commands.

## What survived the attack, and the remaining punches

**SH-03.** The controller is a named out-of-energy discrete-phase extension of the same two-cell/six-site reciprocal learner. It uses the literal SH-02 prediction, not private successor truth. The query has SH-01's fixed reset and six-step native replay; servo output uses absolute phase, explicitly distinguished from the query's cue-relative decoding. The actual six-site embedding agrees at binary endpoints and yields the actual ordered-pair Kuramoto energy. The two-step interval, displacement, `21/64` endpoint error, `11/64` margin and separate `7/64` score-noise margin are derived. The single-free-port support and unaddressed-port preservation survived inspection.

Retained limits: this is not an autonomous Kuramoto ODE, basin-selection proof, hardware actuator or oscillator-specific advantage. Energy change is not required to be negative; the separate squared-displacement budget is not heat or thermodynamic work. Drive-off identity applies to the added servo while other evolution is frozen. No-actuation still pays for the physical query, which can move its output. Reverse, symmetric, fair-command and bulk controls have their actual bounded conclusions; bulk/direct forcing can tie the selected destination metric.

**Transaction and resource punch.** `settle` reuses canonical `TransactionalGrowthOutcome Bool ℝ` and exact-restore types. It is a scalar-port disposition, not a full `NurseryTxnState` owner/version/checkpoint protocol or full-device rollback. `safeRun` stops on rejected admission. Its recurrence reads exact phases; the bounded score-noise lemma is not a sensor/runtime conformance certificate. Domain-and-margin admission is not a checker for an arbitrary actuator's intermediate trace or resource expenditure. Cost bounds still require `SmallErrors`.

**SH-04a.** K is frozen, each new address comes from reached output, and the deterministic physical recurrence agrees with the literal sampled-successor recurrence even on off-target histories. Fresh balanced-polarity query risk is bounded at every address. The target map occurs in evaluation, not the controller. The kernel's all-correct probability is at least `(1025/2048)^H` conditional on SH-02 GoodAcquisition, versus exactly `(1/2)^H` for zero memory. This avoids a vacuous long-horizon union bound, but the eight-hop lower bound is still only about 0.394%, not reliable planning. The inherited `15/16` concerns acquisition, not hop accuracy.

Retained probability punch: pointwise `physicalRun` agreement and the per-hop `physical_query_law` are explicit theorems; no single theorem pushes a whole independent word-array measure through `physicalRun`. The phase-noise shadow bound compares the same words and reached-address law; it does not establish tracking across different tasks or co-adapting kernels.

**SH-04b preparation.** A forward one-slot eligibility state retains observed predecessor/cue/token and bounded remaining lifetime. Neutral ticks preserve memory, matching observations consume exactly one unchanged SH-02 episode write, unmatched tokens do not consume the latch, and expiry gives no write. Actual inherited good-event risk improvement and wrong-address, passive/no-write and one-step controls are proved.

Retained credit punches: event tokens and clean labels are supplied correlation inputs, not discovered causal ownership or a general stale-replay defense. Acceptance is `delay < lifetime`: lifetime 8 accepts delays 0–7 and expires at 8. The 73-state carrier gives seven-bit information capacity, not a compiled structure layout. Shuffled consequences have zero mean signed write, not a proved nonlinear risk-at-chance result. The specified scalar-gated antisymmetric XY trace remains exactly null. These lemmas do not establish reward-only multi-event structural credit, repeated-update safety, full SH-04b, or SH-05 readiness.

## Archive custody and the future integration boundary

The author evidence was committed in `56ffd88f10799c728ee1d62ef8eb09ee8cb67f12`; its separate COMPLETE handoff was committed in `4d22610e472b19de17705defaea11b2a9b05311c`. Author session `20260908T182718Z-codex-runtime-author-339c547b` is closed. Its event is `program/events/20260908T192427Z-FND-LEAN-MIND-BRIDGES-handoff-4d823d2744df.json`, raw SHA256 `942c9a500b7dfcdc5d2b39f1cc7961b79d5e76bc8a138590005a8e430aa95207`, embedded content SHA256 `4d823d2744df953aae26e4f04959965f9d39b3bded66a279d6530ca6f8854721`. The event records a clean handoff and explicitly denies native stage, registry and main adoption.

Before this archive, the branch was clean at that event-only descendant and no active sessions remained. The report-only referee lease is `20260908T192842Z-fresh-runtime-referee-8dcf55c2`, scoped to this exact file. This archival descendant is not the reviewed source commit and receives no falsely pre-bound `record-referee` receipt. The report and its subsequent non-rendering archival COMPLETE handoff are to be committed separately.

Canonical main was independently checked clean at `caf65b788a48793d7f19ae49d6ceee2e712447e3`, tree `60f4a149220ede73d0c313cdee46000f1df1fa68`; it is untouched by this archive. The author's evidence/closure descendants also left the reviewed Foundation source, umbrella, CI and generated views unchanged.

**Final disposition:** corrected exact-source PASS-with-punches, original FATAL and audit failures preserved. Carry all three exact owners together to a separately authorized integration, narrowly worded registry review, owner readiness and one fused full gate when requested. This report itself runs none of those operations, reopens no CLOSED authoring driver, and grants no SH-stage or capability promotion.
