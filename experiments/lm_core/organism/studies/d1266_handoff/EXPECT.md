# Band hand-off look: expectations, written 2026-11-14 17:05 before this script's values are read

Post hoc look (no preregistered line; nothing is judged). Source: stored traces of judged cells only (the soft
ladder at 16, 24 and 32 back in d1215/runs_ks, C64d and C64f in d1215/runs64_ks, C128d in d1247/runs). For each
cell and band b (rate 1/(2*3^b)): the band's share of the reading's power, its between-context share, and the
within-band weight w_b = (between share / power share) / (7/8). The window is z = (D - 1)/(2*3^b) in [5/24, 5/8].

NOT BLIND. Already seen: the worker's table of band shares at 96 per combination for 16, 24, 32 and 64 back
(law_mechanism_first.md section 2.2: the largest band share 0.030 to 0.043), and 11.254's band 4 and band 5 at 128
back (0.0127 and 0.0443). Not seen: the within-band weights, the band power shares at 128 back, the per-run values.

- H1. At every depth (16, 24, 32, 64, 128) the cell-mean weight of the band inside the window is at least 0.17
  (my hand value of the worker's model at the window's upper edge with F = 0.67).
- H2. At every depth the band inside the window carries the largest between-context share, or is within 15% of
  the largest.
- H3. Every band's power share lies between 0.12 and 0.20 at every depth (bands 0 to 5).
- Guess: the sum of the six weights is 0.35 to 0.75 at every depth, and lowest at 128 back.
