# Horizon pair: expectations, written 2026-11-10 11:25, before judge_1215.py --arm ks is run on the complete set

Seen so far (the driver's done lines only): HZ32_105_t3 eval 0.9896, shuffled 0.2161, frozen 0.2344;
HZ32_106_t3 eval 0.9896, shuffled 0.2448, frozen 0.2526. Not seen: the horizon runs' checkpoints (P24-P384), their
slip over P 384-512, their columns, their certificates, the audit on them.

Lines are 11.215's, as written; nothing here changes them.

1. H-HORIZON, evaluation clauses: decided by what is already seen. An evaluation is at most 1, and both P512 values
   are 0.9896, so "P512 >= P256 - 0.03" and "P512 >= P384 - 0.03" hold whatever the checkpoints are (as long as the
   checkpoints exist). So this part is not a test any more; it is recorded as such.
2. H-HORIZON, slip clause (the open part): expect the owners' slip over P 384-512 at most 0.01 on both runs (the
   ladder's late slip under the soft gain was 0.000-0.001 in every cell; as built it was 0.086-0.155 at tag 1). The
   line asks at most 0.05. If the slip is above 0.01 but at most 0.05 the line holds and my expectation fails.
3. H-BOUND: expect it holds: every column at most 2 + 1e-9 at the six checkpoints and in the trained organism, the
   certificates' bound clause true, and answer_gain_cut > 0 on both horizon runs. The risk I can name: a code path
   first exercised past P256.
4. PHYSICS (judge_c6s): expect it passes on 24 runs (18 ladder, 2 horizon, 4 K = 32 guards) and the Gate lives.
5. Every other line reads as it did on 2026-11-09 20:56 (same files): H-READ, H-SLIP, H-HOLD hold; GUARDS as then
   (the judge still reads the retired memories clause on S_K32_108).
6. Descriptive guess, not a line: the P256 and P384 checkpoints of both horizon runs lie in 0.97-1.00.
