# Nursery v0.10: the next leg — R4 retention, R5 revision, R6 chaining (dev record)

**Start (2026-10-11, Michael: "Move on to the next leg").**
- v0.9.2 (Decision 3673ac70) passes GEN_G1/G2 and R2 on all seeds.
- It fails the three rungs that have no mechanism:

| Rung | Registered seeds 41–45 | Failure |
|---|---|---|
| R4 | 3/5 | B learned worse than A (0.58–0.76 vs 0.83–0.98); seed 42 keeps 66% of A's gain |
| R5 | 0/5 | changed-rule accuracy 0.0 on every seed; the old rule resurrects after delay |
| R6 | 0/5 | chained x→a at chance (0.20–0.31), no better than A-only or B-only |

## Canon map (read-only sweep, standing rule)

**R4:**
- **Protected innovation.** Write only along a cue's innovation (orthogonal to committed cues); committed readouts are
  exactly unchanged. Files: `ProtectedInnovationUpdate.lean:79`, `RegularizedProtectedInnovation.lean:40,85`,
  `SequentialAddressedLearning.lean:220`, `PhysicalNurseryGrowthRefinement.lean:671,1027,1046`.
- **EP decomposition.** `CenteredEPRefinesTwoSlotProtectedUpdate.lean:276,384`: EP = ridge-protected update +
  residuals; an unprojected EP direction has no retention guarantee.
- **Laws.** `RetentionPlasticity.lean:114,160`: a shared direction means retention forces zero plasticity.
  `NonorthogonalAddressedLearning.lean:30`: collateral damage = overlap × gain × error.
  `AddressedBank.lean:50`: interference-free addresses ≤ rank (16 registers < 24 cues).
- **Precedents.** B13 projected learner (`substrate_hybrid/rr03_b13_projected_learner_v1`): 784/784 retained.
  Parent CONTINUAL_LOOP: segregated stores 1.000 through 8 tasks.

**R5:**
- **Supersede.** Append the new rule with higher authority and invalidate the stale entries (parent REVISION_2026-07-22,
  `revision_loop.py`: changed cue 1.00, others 1.00, stale resurfacing 0.00).
- **Mismatch-gated bounded writes:** SH05 (`ContinualAssociationControls.lean`).
- **Own corpus.** The v0.9 Decision P2-4: R5 fails under the organ-only read (0.17) but not under vote_fam (0.62).
  learners_v08 invalidates archive entries only in one branch, so stale entries replay.

**R6:**
- No learned-composition theorem exists.
- **Output-to-cue RE-ADDRESSING** with margin admission (`BoundedSuccessorActuation.lean:242`, `FiniteSuccessorTrajectories`,
  safeHop): decode the output after x and re-present it as the cue for o→a. In world1 (`world1.py:127-140`) o is an
  output pattern in A′ and a cue in B′.
- Directed couplings cannot carry order in Kuramoto energy (`ReciprocalTwoSlotSuccessorRepresentation`): direction must
  come from port typing.
- Learned K_succ lines are negative (SELF_PREDICTION FAIL; Lane A unresolved).

## Plan
1. **R5:** let the fast system answer familiar committed cues (D33 tests this read). Supersede on revision: invalidate
   the changed cue's stale archive and prototype entries so sleep cannot resurrect the old rule.
2. **R6:** a two-hop read. Settle on x; decode the output (o); re-present it as a cue with margin admission; read the
   action.
3. **R4:** protected-innovation projection of the dense organ's EP write off committed-cue prototypes; and the register
   capacity / overflow path.

## Dev probes (code in v09/ for imports; copies here)

**D33, R5 read path** (bandit, dev 101–104): answering familiar cues from COMMITTED registers (the fast system) raises
B by 0–0.08 and A-after-B by 0.02–0.05 on 3 of 4 seeds, but the changed cue stays at 0.0. The reopened register stays
UNCOMMITTED: the organism found the new action only 0–4 times in 10 episodes, against a 6-reward commit streak. So the
read falls back to the dense organ (old rule) and the old rule resurrects. **Revision needs supersede semantics**
(elimination exploration, authority on the first success, retiring stale evidence), not only a different read. → D35.

**D34, R6 output-to-cue RE-ADDRESSING hop** (canon `BoundedSuccessorActuation` hop / safeHop):
- Settle on the cue with its best register engaged.
- Read the output pattern p.
- If p is familiar as a cue, answer with the read of p.

Chain x→a goes 0.258 → **1.000** on 4/4 dev seeds (A-only 0.224, B-only 0.27). The hop also fired on the o-cues and
broke direct o→a (0.95 → 0.25).

**D34b, the GUARD: re-address only when the cue is UNFAMILIAR and its recalled consequence is familiar.**
- chain x→a **0.958–1.000** (R6 4/4); o→a preserved at 0.93–0.99;
- G2 held-out 0.891 → 0.907 (the hop fires on 0–7% of held-out cues);
- bandit A/B/A-after-B unchanged (the hop never fires).

**R6 is solved on dev by guarded re-addressing:** two-step inference through the body's own output.
