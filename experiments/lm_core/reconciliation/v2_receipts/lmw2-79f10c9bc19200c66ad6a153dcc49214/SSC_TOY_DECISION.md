# Decision: LM_SSC_STRUCTURE_SPECIFIC_CAPITAL_REPLAY_D2 (LMHYP-0031 instrument, toy, max_rung 0)

Adjudicator: fresh-lm-core-evidence-adjudicator. Evidence tree: foundation-review-ssc at f4318db8 (clean; not modified). No git writes performed.

**Disposition: complete. Credit effect: grant, at ceiling ssc-instrument (max_rung 0), narrowed as below.**

## Evidence checked
- Manifest claim ssc-instrument, max_rung 0 (statement and ceiling reproduced below); PREREG.md (frozen criteria, token table, predictions section 4, dev disclosures section 5, ceiling section 6).
- analysis.json: token SSC_PARTIAL. v0.3 SSC T1 6/6 learning units (5/5 seeds each; native dC 8.0 to 17.8 vs shuffled -0.26 to +0.68, frozen exactly 0), T2 rho 0.824, n=90, p 1e-4. v0.5 SSC T1 1/1 (v05-seg-crm 5/5; native +3.63, shuffled -0.03, frozen 0), T2 rho 0.3266, n=40, p 0.020 (fails the 0.5 and 0.01 bars). By the token table (three pass, v0.5 T2 fails) the token is SSC_PARTIAL.
- Fidelity: replay_v03.json and replay_v05.json summaries both fidelity_all true (90 + 40 = 130 jobs), same canon sha. Not INVALID.
- Review (PASS) independently reproduced analysis.json byte-for-byte, re-ran flat-herm seed 2 native and frozen with identical rows, and verified code/PREREG unchanged since the freeze (git diff abcd6ae3 empty), RNG isolation, frozen constancy, and near-clamp coherence (0.98-0.996).
- Context Decisions (Meter v2, QC-1) read as framing: SSC was built because canon C, I_phase, I_E and NPD fail to track learning.

## Answer 1: is the registered instrument claim established?
Yes, as stated. The token SSC_PARTIAL, the fidelity result and the T1/T2 values are established as registered and reproduced. The pre-stated expectation was SSC_PARTIAL (P about 0.55), so no post-hoc criterion movement; no criterion changed after dev. What the token means, precisely: in two registered toy runs, SSC separates EP-native learners from same-seed shuffled and frozen controls (T1 both versions) and tracks accuracy gain across the v0.3 population (T2 v0.3), but does not track accuracy gain across the v0.5 oscillator population.

## Answer 2: which punches narrow the grant
**P2-1 (narrows; the most important).** SSC is the organism's energy of the same clamped (cue, outcome) configuration that EP training clamps, so SSC rising under EP learning is close to built-in. The shuffled control rules out "any coupling growth raises SSC" (shuffled coupling mass grows, SSC about 0; v0.5 shuffled coupling_mass rose more than native), but it assigns random consequences, not a consistent wrong mapping, and no non-EP learner was run.
- MAY be said: SSC is a world-referenced readout of how much consequence structure EP-style learning has stored in the couplings; it separates stored-correct-association learners from random-consequence and frozen controls in these toys; it is not a disguised coupling-growth measure (coupling_mass does not track at T2, rho 0.07 and 0.02).
- MAY NOT be said: that SSC is a learner-independent capital meter; that it measures capital generally or capability; that its tracking learning is evidence beyond what the EP clamp implies; that it would track learning for non-EP learners; that it goes negative or neutral for a consistent-wrong-mapping learner (untested; predicted but not shown). Describe it as "readout of EP-trained cue-outcome associations (instrument co-movement)", not "capital meter validated".

**P2-2 (narrows).** v0.5 T2 fails through two dissociations, gaussian-twin (dSSC +20.5, dA 0.004) and shared-read (+5.7, dA -0.03); excluding the twin alone gives rho 0.43 (<0.5). v0.5 T1 rests on one arm. So in v0.5, SSC reads stored structure that can exist without behavioural readout; it must not be said to track capability/accuracy in v0.5, and the v0.5 T1 is single-arm evidence. The twin is included per QC-1's T2 rule; not an exclusion to be argued away.

**P2-3 (narrows).** v0.3 T2 rho 0.82 is mostly native vs control separation; native-only rho is 0.47 (n=30, below 0.5). Granted: "separates learners from controls and is monotone across the mixed population". Not granted: "ranks learning strength among learners" or any dose-response claim.

**P3-1 (narrows scope, not the token).** SSC needs world.rule: a supervised external probe, not organism-intrinsic. It cannot be used by an organism or an experimenter without the world's rule.

**P3-3 (noted).** Prediction 5 (coupling_mass will not track) holds at T2 only; coupling_mass passes v0.3 T1 for 4/6 bodies. Description-only metric; no grant. 15 of 130 jobs were seen in dev and informed predictions; disclosed, token unaffected since expected token was SSC_PARTIAL and tests were frozen.

## Answer 3: replacement custody (P3-2)
Acceptable, as a P3 documentation gap, not a bar to the grant. Reasons: code, command, PREREG are byte-identical (git diff empty since abcd6ae3); manifest diff is 3 descriptive lines; the failed-handoff event 708e5add names the replacement and the kill-before-v0.5 cause; no attempt-1 artifact exists in the tree or candidate; the reviewer reran a row and got identical results; the results are deterministic replays, so an unread-vs-read attempt-1 v0.3 output could not change them or motivate a changed criterion (criteria are frozen and identical). Residual: no formal withdrawal object, predecessor_work_spec_sha256 null (lineage textual), and "attempt-1 unread" is the producer's statement only. The credit is attached to this dispatch-2 Work, not to a2813; a2813 should carry no credit. Recommend a withdrawal record be added by the operator.

## Granted
Instrument evidence only, at ceiling ssc-instrument, max_rung 0: structure-specific capital SSC (organism-energy gap between world-consistent and world-inconsistent cue-consequence configurations) co-moves with learning in two registered toy runs, with token SSC_PARTIAL: T1 passes in v0.3 (6/6 units) and v0.5 (1/1 unit, single arm); T2 passes in v0.3 (rho 0.824, n=90, largely between-role) and fails in v0.5 (rho 0.327, p 0.020, n=40); fidelity valid 130/130. Read as a readout of EP-trained associations.

## NOT granted
Manifest list verbatim: no claim that capital causes or is intelligence; no growth, capability, causal or physical-law claim; no test of LMHYP-0031's capacity statement; no change to any canon definition.
Additional, from the review: no learner-independent or general capital-meter claim (P2-1); no capability/accuracy tracking in v0.5 (P2-2); no ranking-within-learners claim (P2-3); no organism-intrinsic readout claim (P3-1); no claim that coupling_mass is refuted as a meter beyond T2; no SSC_TRACKS_LEARNING.

## Follow-ups that would remove the narrowing
1. Non-EP learner (e.g. Hebbian/STDP-type or gradient-free learner reaching the same accuracy) with SSC pre-registered to track: removes P2-1 generality limit.
2. Consistent-wrong-mapping learner (trained on a fixed permuted rule): SSC against the true rule should be negative or near 0 while SSC against its own mapping rises; separates "stored structure" from "EP clamp echo".
3. Within-learner design: varied training dose/budget for natives only, pre-registered T2 on natives only (target rho >= 0.5): removes P2-3.
4. v0.5: more learning arms with shuffled controls, plus a readout-coupled variant, pre-registered to test whether SSC tracks behaviour once readout exists; specify twin/shared-read handling up front: removes P2-2.
5. Organism-intrinsic proxy (no world.rule) compared against SSC: addresses P3-1.
6. Add a formal withdrawal record for a2813 and a structural predecessor link: closes P3-2.
7. Fresh-seed (not seeds 1-2) confirmation to remove dev overlap.
