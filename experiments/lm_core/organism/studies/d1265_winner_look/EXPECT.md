# Winner-gain look: expectations, written 2026-11-14 16:46 before any value is read

Post hoc look (no preregistered line; nothing is judged). Source: the stored traces of the six C64d runs
(d1215/runs64_ks) and the six C128d runs (d1247/runs): ck120_match (each slot's row match at the evaluation's
target onsets) and ck120_rows (context, target, winner, action, ok, ...). The winner's gain is the as-built bar
gain of its match (floor 3/5, neutral 17/20, lift 7/5). Compared with the read certificate's stored summaries
(11.262): winner power 5th percentile and median, certified share.

Question: are the weak winners of 11.262 the winners whose gain is low?

- E1. Over the 12 runs the 5th percentile of the right winners' gain correlates with the 5th percentile of the
  winner's power at r >= +0.5.
- E2. The share of right recalls whose winner sits below the lift plateau (gain < 1.39) is larger at 128 back than
  at 64 back, by 0.02 to 0.15 in the cell means.
- E3. Over the 12 runs the uncertified share correlates with that below-lift share at r >= +0.5.
- Regime guess: most right winners are at the lift (gain 7/5) at 120 per combination; a tail sits at neutral or
  below. (RaceOrderCertificate's header says the ladder's right homes sat near neutral at 16 to 32 back, so this
  guess may be wrong.)
