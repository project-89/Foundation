# Original Phase50 exact-source review

Verdict: PASS / ACCEPT for source adoption review of commit `5f5c5fd229f40d2003e8fb7d1703b4b3af672011`, tree `9ca3ecbd86c40aefa968ca5d1bcc0daf73f63a9f`. No fatal source defect found. This was one hostile attack, with no correction or corrected recheck.

Reviewer: `/root/phase50_exact_source_referee`, distinct from the source and instrument authors. I read the repository instructions, complete frozen contract/instruments, all four modules, relevant existing CLR/process definitions, exact umbrella delta, final ledger and receipts. I ran only read-only inspection and hashing—no compiler, tests, edits, sessions, Git mutations or governance commands.

## Exact custody

I independently observed clean Git status at the accepted commit. The four modules and umbrella matched the bytes inspected while the final audit was pending and remained unchanged afterward. The preregistration commit `144c617a91791f8f532545336d9f79e4ad4029e6` is ancestral; its preregistration, manifest, checker and audit have no subsequent delta.

SHA256 values independently recomputed:

| Artifact | SHA256 |
|---|---|
| BoundedDegreeLearningGadgets.lean | `98b3a25a10468a1809f5fdd6e7f2cea7cf3793d67cacaf23970775f79953189b` |
| BoundedDegreeLearningGadgetCascade.lean | `de373bbb7b29de84c7e0ac587c2db37e73f7cd6f7fd9bd9d8a49d0ec3d9284f1` |
| BoundedDegreeLearningGadgetProcess.lean | `407565c39aa56684ba77cb94ff527db7a9a0839b5af62a04a96b367dd3c286b5` |
| TwoSquareLocalLearning.lean | `b595553a6cf48dcbe0340fe3c03a9c0e788359818a16b29a63dc0d619bc61223` |
| Foundation.lean | `90be0134dc28d244eafae15b9dfd8d8c450d6f0574abbbdcd3453686098423ff` |
| PREREG.md | `f324c2581bf5b254193b9d39da4ec93b5425771aad57d90ac28d5173b449c708` |
| INSTRUMENT_REVIEW.md | `d46b2695f91d986f6e96ed9bb72775b87781f0bd985d0752fa25930f4c412f52` |
| axiom_audit.lean | `8705e84288026ec414da281b14ea5c15b3d8a85664fbc78d2e2715d595d353d6` |
| check.sh | `60df6300e2fc4f43f1532ae3256d6bdb02b179f6ef7b36d105c870d8927f68a9` |
| authoring_manifest.json | `9d013cf1e2eac5c6c4e5b05a3369fe9d9532088d26c23eb4d9cba0a6f2822d33` |
| DEVELOPMENT_LEDGER.md | `c96c54e8594559e87961f88c1a3ec77b36c8b95fe593ec6208e05cfa4569c5cc` |
| dev-16-17-final-check.log | `c986c2db4a8c2942353e190fbceea0b5d52b43b7d19cfd0b2db597d99d3fd616` |

Source modules are under `Foundation/Rung0_Substrate/`; evidence files are under `experiments/lm_core/formalization/phase50_bounded_degree_topology/`.

Below, G/C/P/T denote the four source modules in table order.

## Concrete hostile findings and resolutions

1. **Scope-critical: accepted bookkeeping is not local marking.** The ambient counterexample is genuine: task0 is already aligned, site5 is outside its support, the move has positive actual kernel mass and appends a record, yet the selected profile does not change (T:497–554). Thus removing active nonalignment would falsify the ownership claim. The submitted theorem retains sharp-goodness (P:64–66, 252–280), and marking means profile change (P:234–236), not record acceptance. Resolved without weakening the promised claim.

2. **High-risk circularity attack: geometry or history secretly supplies success.** `ChainGeometry` contains simple-edge incidence, mask cardinality/overlap, coverage, degree and bipartition data only (G:22–36). Support is separately bounded by `2q` (G:49–66). First ownership is the minimum actual owner; selected-edge readiness follows from the derived current-or-predecessor classification (C:18–61, 164–191). Gram values, selector order, schedule equality and replay are conclusions. No success field is smuggled into the interface.

3. **High-risk actuator substitution attack.** The primitive actuator literally folds the existing `selectedReciprocalCLREuler 1 cycleRadius 1` over selected edges using the observed proposed phase (G:164–172; P:24–28). Off-edge preservation holds for arbitrary fields/phases (G:219–233). Symmetry/readiness hypotheses in the general displacement lemma are subsequently discharged for the cascade. The represented gain is not an actuator argument. In particular, transplanting the old `1/8` gain into the q4 identity would represent `5d/4`, not the actual `d`; the submitted gain is correctly `1/10`.

4. **High-risk oracle/support attack.** Primitive policy, rates, gate and actuator consult decoded coupling, action and observed phases—not `currentTask`, a scheduled field or witness words (P:24–46). History count appears in invariant statements, not the primitive law. Positive `policyRow` support is inverted through the actual PMF map and forbidden-rate theorem (P:185–205), then gives terminal/self/genuine-move closure (P:209–217). The literal finite-path corollary uses these positive atoms (P:293–301).

5. **High-risk decorative-topology attack.** Seven distinct off-diagonal edges and both full masks are concrete (T:21–37). The degree sequence is `2,2,3,3,2,2` (T:53–55). Injective cycle vertices/edges, mask coverage, cyclic adjacency and absence of a hub are proved (T:39–51) and explicitly included in the capstone (T:579–586). Every physical edge starts positive and every selected edge receives a nonzero actual write (T:247–282, 587–590). This is not a star with inert cycle padding.

## All 24 required obligations

All statements—not merely declaration names—meet the frozen obligations.

| Owner | Required theorem and checked substance |
|---|---|
| G | `maskCue_gram_of_chainGeometry` (103): derives `2q/2/0` from incidence. |
| G | `maskCLREuler_localAligned_eq` (213): reduces the actual observed-phase fold under local cosine evidence. |
| G | `maskCLREuler_selected_displacement` (277): whole-vector actual displacement, with explicit symmetry/readiness/alignment premises. |
| G | `localAligned_nonempty` (125): alignment witnesses from task parity and exhibited bipartition. |
| G | `quarterTriangle_not_zeroAligned` (140): excludes all-zero-cosine quarter-grid triangles. |
| C | `cascadeField_eq_scheduledField` (415): schedule equality is derived, for every `t ≤ m`. |
| C | `cascadeSelector_eq_current` (425): derives unique-hot order for every task. |
| C | `cascadeField_selected_delta` (429): actual observed-phase update and q-dependent represented-gain identity. |
| C | `cascadeResidual_closed` (445): signed active/untouched/recent/earlier coefficients `2(q+1)/2q/2/4`. |
| C | `cascade_terminal_retention` (450): no selector, strict subthreshold residuals and strict improvement over initialization. |
| P | `gadgetLaw_replay_closed` (98): adapted replay survives every policy-driven proposed phase. |
| P | `gadgetLaw_sharpGood_supported_closed` (209): closure on positive actual normalized joint-kernel atoms. |
| P | `gadgetLaw_acceptedWrite_marked` (275): changed raw history implies selected-profile marking under sharp-goodness. |
| P | `gadgetLaw_unmarked_supported_inert` (252): exact raw-history and selected-profile preservation. |
| T | `twoSquare_geometry_nonstar_active` (271): nonstar, degree bound, positive initialization and actual every-edge activity; full cycle certificate also in capstone. |
| T | `twoSquare_initial_residuals` (184): gain `1/10`, threshold `9d`, residuals `(10d,-8d)`. |
| T | `twoSquare_twoStep_learning` (204): counts `0,1,2`, actual phases, intermediate nonalignment, terminal state, selectors and remaining residual trace. Decoder equalities are proved at 113, 145 and 175. |
| T | `twoSquare_twoStep_kernel_cylinder_positive` (233): both actual normalized atoms, exact two-step cylinder/product equality and positive cylinder mass. |
| T | `twoSquare_sharedRung_ablation_halts` (331): actual omission gives `(4d,-8d)` and no hot task. |
| T | `twoSquare_cycleEdge_ablation_differs` (360): actual private-edge omission differs from full-mask displacement. |
| T | `twoSquare_nonoracle_localGate_control` (400): distinct globally shifted accepted pair, accepted count and positive normalized atom. |
| T | `twoSquare_process_boundary_controls` (466): supported off-policy, self, unsupported multisite, B0/B2 and frozen-actuator controls. |
| T | `twoSquare_ambient_alignedOutside_control` (525): positive accepted outside-support transition without marking, outside sharp-goodness. |
| T | `twoSquare_phase50_capstone` (568): combines generic structural/replay results with full active C4 realization and actual positive finite-path probability. |

Empty task capacity is explicitly covered by P:81–85. Generic sharp-good statements use record budget equal to task count; the primitive law itself remains budget-independent.

## Mandatory controls

All eight groups are present and load-bearing:

- Shared rung: `ablatedField 2` erases the edge from the actual fold, retaining readout masks (T:284–358).
- Private cycle edge: `ablatedField 3` genuinely omits edge13 and proves displacement inequality; it does not falsely claim routing must halt (T:360–374).
- Frozen actuator: one accepted record still decodes to initialization and differs from the actual first write (T:435–459, 477–495).
- Off-policy/self/unsupported: the off-policy proposal is physically supported; its controlled-row atom is also positive (T:556–562). The multisite proposal is locally aligned but genuinely unsupported, has zero rate and preserves history (T:413–433, 466–487). Self preserves exact state.
- B0/B2: zero budget stops despite selector0; the two-record state stops universally (T:461–495).
- Ambient outside-support: the concrete counterexample described above is proved.
- Global shift: both configurations are shifted by nonzero quarter-grid `+1`, both are distinct, and acceptance persists (T:400–411).
- Odd triangle: excluded without assuming the desired contradiction (G:140–152).

## Audit, budget and source boundary

The final receipt records successful build at line240; four audits at 241–244 report `32/93/26/86` owned theorems, required groups `5/5/4/10`, and `forbidden=0`; combined success, completion and exit0 appear at 245–247. The frozen audit verifies theorem kind/ownership, rejects owned axioms and scans every owned declaration’s transitive axiom basis (axiom_audit.lean:48–69).

I recomputed all sixteen raw-log hashes, matching the ledger. The recorded 17 compiler invocations and completion at `07:57:07Z`, 55m39s after the first authoring action, satisfy the 70-call/180-minute budget (DEVELOPMENT_LEDGER.md:15–41). Invocation1’s launch time is honestly an interval, not a fabricated precise timestamp.

There is exactly one new NodeMeta, rung0/kind proven (T:610–613), and exactly one added umbrella import (Foundation.lean:193). The accepted source delta changes no existing proof, scalar calibration or process law.

## Residual limitations and acceptance ceiling

This is exact-source review using preserved developer receipts, not independent compiler execution or hermetic reconstruction. Ordinary toolchain/cache trust remains explicit; logs and local custody do not prove the absence of every unrecorded host action. Root’s subsequent authoring-Work withdrawal is not independently adjudicated here and is not a portable Decision.

Acceptance covers a finite sufficient path-overlap/bipartite gadget class and one fully active two-square example with co-calibrated targets. It does not establish all bounded-degree graphs, logical minimality, arbitrary-target learning, almost-sure absorption, uniform completion times, infinite-volume behavior, physical/runtime implementation, architecture integration or rung credit. Original Phase51 remains open. Nothing in this review authorizes restarting the stopped IV04/IV05 support gate or qualifier.

