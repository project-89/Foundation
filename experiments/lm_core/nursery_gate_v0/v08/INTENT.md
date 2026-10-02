# Organism v0.8: intent (2026-09-28)

Michael, 2026-09-28: "Ok let's do all that" (the plan: v0.8 aimed at what v0.7 exposed; theory in parallel).

v0.8 is the successor to v0.7 (Work lmw2-4addaff42ff554008e40fcb3684bff3b, Decision fcc3027b). It targets the three
things v0.7's registered run exposed, as independent problems with independent dev ablations. PRIOR_ART.md §1 and §6
say they are mechanistically decoupled.

1. **Robust fast addressing.** v0.7's novelty threshold (0.5, tuned on 2 dev seeds) let novel cues address other
   cues' committed registers. The resulting failures reconsolidated and destroyed those memories, and R2 failed on
   seeds 1 and 5.
2. **Graded arbitration.** Exclusive arbitration traded G1 (0.73 vs 0.90 without arbitration) for retention (A after
   B 0.64 vs 0.54). The goal is to beat both at once by blending the two pathways' settled answers by confidence.
3. **G2.** No variant has learned the held-out combinational rule. The open gap is that heterosynaptic pruning works
   under supervision but has never fired under reward-only learning with register competition.

**Dev protocol:**
- Dev seeds are 101-108 (8, per the Decision's instruction), with 103 no longer reserved.
- Registered seeds are fresh (11-15). v0.7's seeds 1-5 are spent.
- Each problem gets its own probe before anything is combined.
- The preregistration must carry the GEN_G2_BEATS_DIGITAL below-chance guard and the relative-only caveat for
  consolidation efficacy up front.
