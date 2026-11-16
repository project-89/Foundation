# 11.277 development: expectations, written at 19:07 on 2026-11-15 before any run of the lists below is read

Question (Michael, 15 November): on a living lattice with random phases and noise, do vortices form? And the March
claim: under the Shannon form of the rule they form, and at that edge sits a number related to BKT.

What I read first (all from stored files, none from these runs):
- The March script clr_bkt_convergence.py uses the same plain rule as the hole test; its noise is T = 0.0045 in
  today's units and its rate is eta = 0.01. Its stored output (data/clr_bkt_convergence.json, L = 16): start K 0.01
  ends with 2 windings counted, 12.9% of bonds dead, K 2.154; starts 0.05 to 1.0 end with 0 windings, no dead bonds,
  K 2.168. No run ends near 2/pi.
- The registry's own note of 2026-06-20 on LT-214 withdraws "the rule tunes itself to 2/pi" and keeps a one-sided wall.

Development only. Seeds 1 and 2. Nothing is claimed from these runs; a line worth claiming gets fresh seeds and a
preregistration.

## Part A, the quench (L 32, dt 0.05, random phases; lists A)
Arms: static K = K_b; living with start K in {0.01, 0.1, K_b} and eta in {0.01, 0.1, 1.0}; T in {0.0045, 0.1}.
A1. Static: every winding is gone before step 60,000 on all four runs.
A2. Living from K_b: no winding on a fully live plaquette in the last quarter at eta 0.1 and 1.0 (today's law: a fast
    rule lets the vortex walk); at eta 0.01, zero to two may remain. A few per cent of bonds at most are dead.
A3. Living from K 0.01 (the March start): eta 0.01 leaves a living lattice with a share of dead bonds (5% to 30%) and
    windings counted only on plaquettes that touch a dead bond; none on fully live plaquettes at the end.
    eta 1.0 kills the lattice (dead share above 0.9): the couplings fall faster than the phases align.
    eta 0.1: alive, with a network of dead bonds.
A4. Nowhere does the mean live coupling end within 10% of 2/pi (0.637) or of 16/pi^2 (1.621); living runs end near
    2.0 to 2.17.

## Part B, heating the living lattice to its edge (L 24, dt 0.02, 300,000 steps; lists B)
Mean-field guess (cosine replaced by its average c): a nonzero coupling needs c > 4/r = 2/3; the living branch ends
in a fold.
B1. The living state lasts up to a temperature between 0.6 and 1.0 (best guess 0.85), then the lattice dies whole.
B2. Just below that, the mean live coupling is between 1.0 and 1.7 and Y/T is above 2/pi (guess 0.9 to 1.5): the
    lattice collapses before it reaches the Kosterlitz-Thouless edge.
B3. No temperature in the list holds a living lattice (dead share below 0.5) with Y/T within 10% of 2/pi together
    with more than 1% of live plaquettes carrying a winding.
B4. Instrument: the static lattice at K = 1 crosses Y/T = 2/pi between T = 0.9 and 1.0; at K_b between 1.9 and 2.2.
B5. The living results at eta 0.02 agree with eta 0.1 (the state does not depend on the rate) where both are alive.
I am least sure of B1 to B3: with fluctuations the edge may be a mixed state of live and dead patches, and that
would be the interesting outcome.
