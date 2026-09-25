# Milestone 1: unregistered development diagnostic (2026-09-25)

This run was **not** made through researchctl; it is kept so nothing is lost. It was run from commit
6263188e, 5 seeds.

It has two known defects, fixed in the next commit:
1. **Oracle-arm restart.** Blocks were restored under string keys, so the arm looked up empty blocks
   and scored at chance after restart.
2. **Evaluation noise.** Dynamics noise came from the organism's own random stream, so the pre- and
   post-restart evaluations saw different noise. R3 therefore counted evaluation noise as forgetting.
   The exact replay (`restart_answers_exact`) confirmed the physical state survived the restart.

Headline (means over 5 seeds; chance 0.25):
- native shared: A 0.56, B 0.42, A after B 0.43 (fails R2 and R4);
- oracle diagnostic: A 0.96, B 0.96, A after B 0.97;
- digital scaffold: A 1.00, B 0.98, A after B 0.78 (also forgets).
