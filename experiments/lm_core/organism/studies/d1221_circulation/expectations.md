# Expectations for circ_check.py, written before any value is read (2026-11-10 08:40)

Setting: a finite set of states, jump rates q_ij > 0 off the diagonal, a strictly positive distribution pi.
a_ij = pi_i q_ij (activity), s_ij = (a_ij + a_ji)/2 (shared activity), A_ij = (a_ij - a_ji)/2 (circulation),
J_ij = 2 A_ij (the canon's probability current). Every line below is standard mathematics; the check is of my
algebra and of the statements I am about to write in Lean, not of the organism.

A. Random strict rates, m = 2..8, 200 draws each, pi = the stationary state.
   A1. row sums of A vanish (to 1e-12).
   A2. the reversible part q~_ij = s_ij / pi_i is in detailed balance with pi, and pi is stationary for it.
   A3. m = 2: A = 0 on every draw (two states cannot carry a circulation).
   A4. for a pi that is NOT stationary the row sums of A equal minus half the velocity (not zero).
B. The price at rest.
   B1. entropy production at pi equals the sum over unordered pairs of 4 A artanh(A/s) (to 1e-12).
   B2. it is at least the sum over unordered pairs of J^2/s on every draw; the ratio tends to 1 as the
       circulation is scaled to 0 and is always >= 1. No draw violates the bound.
   B3. the weaker fallback J^2/(2s) also holds (it must, if B2 does).
C. The fall to rest with a current.
   C1. relative entropy velocity of a random p against pi equals -sum_ij p_j q_ji h(x_ij),
       h(x) = x - 1 - log x, x_ij = p_i pi_j / (pi_i p_j) (to 1e-12).
   C2. it is <= 0 on every draw and < 0 when p != pi.
   C3. entropy production at p = excess + housekeeping exactly, for ANY positive reference (no stationarity).
   C4. with pi stationary both parts are >= 0 on every draw; at p = pi the excess is 0 and the housekeeping is
       the whole of B1; with a reference that is not stationary at least one draw has a negative part.
   C5. under detailed balance the housekeeping is 0 for every p.
   C6. the second-moment distance: d/dt sum_i (p_i - pi_i)^2 / pi_i = -sum_ij s_ij (h_i - h_j)^2, h = p/pi.
       It does not contain A: two rate families with the same pi and s and different A give the same value.
D. The two readings.
   D1. lagRate(f,g) = sum_i pi_i f_i sum_j q_ij (g_j - g_i) equals the derivative at lag 0 of
       sum_i pi_i f_i (exp(tau Q) g)_i (finite difference, to 1e-6).
   D2. lagRate(f,g) - lagRate(g,f) = sum_ij J_ij f_i g_j for ANY positive p in place of pi (to 1e-12).
   D3. lagRate(f,g) + lagRate(g,f) = -sum_ij s_ij (f_i - f_j)(g_i - g_j) at the stationary pi (to 1e-12),
       and fails for a pi that is not stationary.
   D4. equal-time statistics see nothing: two families with the same pi have the same sum_i pi_i f_i g_i (trivial).
E. Adding a circulation to a state at rest. Detailed-balance rates for a random Gibbs pi, plus c times a loop
   table C (antisymmetric, zero row sums), c small enough that rates stay positive.
   E1. pi stays stationary for every c (to 1e-12).
   E2. entropy production at pi grows as c^2 for small c: halving c divides it by 4 (to 1 percent).
   E3. the rates are q_ij = base_ij / pi_i + c C_ij / pi_i with base symmetric, so s = base does not change with c
       and A = c C exactly (to 1e-12).
   E4. every nonzero eigenvalue of the generator has real part <= minus the reversible part's gap
       (movement never slows the fall, in the spectral sense). No draw violates it.
F. Counting.
   F1. the space of antisymmetric tables with zero row sums on m states has dimension (m - 1)(m - 2)/2
       (rank computation, m = 2..8): 0, 1, 3, 6, 10, 15, 21.
   F2. every such table is the sum over k, l of (A_kl / 2) times the triangle loop r -> k -> l -> r, for each
       choice of the root r (to 1e-12).
G. The smallest moving thing: three states, uniform pi, clockwise rate 2, counter-clockwise rate 1.
   G1. stationary; A_01 = A_12 = A_20 = 1/6; not detailed balance.
   G2. entropy production = log 2 = 0.693147; the bound of B2 gives 2/3.

H. The oscillator medium itself (added 08:44, still before any value is read). Continuum noise law of the spine:
   drift_k = -sum_j (K_kj + K_jk) a_k a_j sin(phi_k - phi_j), density rho = exp(-H/T). Pointwise identities at random
   couplings, amplitudes and phases, n = 2..6.
   H1. the phase drifts sum to zero at every state (to 1e-12): the energy does not see a common turn.
   H2. for an extra drift v the Fokker-Planck residual at the Gibbs density, sum_i d_i (v_i rho), equals
       rho (div v + v . drift / T) (finite differences, to 1e-6 relative).
   H3. v = one common frequency: the residual is 0 and the current omega rho is not: the whole thermal shape is kept
       with a current flowing.
   H4. v = unequal frequencies: the residual is not zero at generic states (frequency differences bend the shape).
   H5. v = the flow of an antisymmetric coupling part, R_i = sum_j Ka_ij a_i a_j sin(phi_j - phi_i): its divergence
       is 0 at every state; with two units its power against the drift is 0 at every state (the shape is kept); with
       three or more the power is not zero at generic states (the shape is not kept).

What would count as a miss: any violated inequality in B2, C2, C4 (stationary case), E4; any identity off by more
than the stated tolerance. Hits and misses are reported alike in DESIGN 11.221.

## Part I, added 10:18 on 2026-11-10 (before rot_check.py was written or run; parts A to H were read first)

I. THE ROTATED PULL (the oscillator medium of part H). The extra drift is v = c J drift: a constant table J that
   changes sign when its indices are swapped, applied to the pulls, at strength c. n = 2..6, 100 draws for each
   size, T = 0.7, strengths c = 0.1, 1, 10. Finite differences with step 1e-6.
   I1. the power of the rotated pull against the pull, v . drift, is 0 at every state (to 1e-12 (1 + |v|_1 |drift|_1)).
   I2. its divergence is 0 at every state (central differences, to 1e-6 (1 + |v|_1)).
   I3. so the Fokker-Planck residual at the Gibbs density is 0 at every state and at every strength
       (to 1e-6 rho (1 + |v|_1)): the thermal shape is kept however strong the rotation.
   I4. the current it carries at the Gibbs density, v rho, is not zero at generic states: the median of
       |J drift|_2 / |drift|_2 is above 0.1 at every size.
   I5. with two units the rotated pull moves both units alike (v_0 = v_1, to 1e-12): a common turn whose speed
       follows the phase difference. With three or more it moves phase differences: the median of
       |v - mean(v)|_2 / |v|_2 is above 0.1.
   I6. CONTROL. A symmetric table M with zero diagonal in place of J: the power is not zero and the residual is not
       zero at generic states (median of |residual| / rho above 0.01 at every size): the shape is not kept.
   I7. WITHOUT NOISE. (a) drift + c J drift = 0 only where drift = 0: the smallest singular value of I + c J is at
       least 1 (to 1e-12) in every draw. (b) the energy falls along the rotated flow as fast as along the plain one:
       drift . (drift + c J drift) = |drift|^2 (to 1e-12 relative).

What would count as a miss in part I: any identity off by more than its stated tolerance, or a "not zero" median
below its stated floor.

## Part J (the seed, simulated). Written 10:45 on 2026-11-10, before seed_sim.py was written or run.

J. THE SEED IN MOTION. Three phase units, amplitudes 1, bonds k01 = 1.0, k12 = 1.3, k02 = 0.7, energy
E = -(k01 cos(phi0 - phi1) + k12 cos(phi1 - phi2) + k02 cos(phi0 - phi2)), pull d = -grad E, temperature T = 0.5.
The flow is d phi = (d + c J d) dt + sqrt(2 T) dW with J the cyclic table (Lean cyclicTable). Stochastic Heun
(predictor and corrector with one noise draw), step 0.005, 4,000 chains, ALL STARTED AT ONE FAR POINT
phi = (0, 2.5, -2.0), 30 time units discarded, then 200 time units read at every step. Strengths c = 0 (the control:
the settling medium), 1, 3 and -1. Seed 20261112. The Gibbs values are by quadrature on a 720 x 720 grid of the two
phase differences. What Lean proves is that the Gibbs density is at rest under this flow; that a medium started
elsewhere falls to it is NOT proven in the continuum, and this part tests it by simulation.

J1. THE SHAPE IS KEPT. At every strength the means of the three bond cosines are within 0.005 of their Gibbs
    values.
J2. THE METRIC IS KEPT. At every strength the six covariances of the three bond cosines (the metric of 11.219)
    are within 0.005 of their Gibbs values.
J3. A CURRENT FLOWS, AND THE ORDER OF TWO READINGS SEES IT. f = sin(phi0 - phi1), g = sin(phi1 - phi2),
    D(tau) = <f(t) g(t + tau)> - <g(t) f(t + tau)>.
    (a) control, c = 0: |D| is at most 0.002 at lags 0.005, 0.01, 0.05 and 0.2.
    (b) c = 1, 3, -1: D(0.01) is within 10 percent of 0.01 S, where S = -6 c <sin(phi0 - phi1) cos(phi1 - phi2) d_0>
        at the Gibbs density (quadrature): the slope at lag zero that the antisymmetric part of the generator gives,
        using Lean cyclic_rotatedPull_sub for v_1 - v_2 = -3 d_0. (Second-order terms in the lag are a few percent.)
    (c) handedness: D(0.01) at c = -1 is minus D(0.01) at c = 1 to within 5 percent.
J4. THE PRICE. <|d|^2> = 2 T (k01 <cos> + k12 <cos> + k02 <cos>) at the Gibbs density (integration by parts on the
    torus; quadrature, to 1e-6 relative), and the simulated <|d|^2> is within 2 percent of it at every strength.
    Then the entropy the rotation produces in a unit of time at the thermal density, <|c J d|^2> / T, is
    6 c^2 (k01 <cos> + k12 <cos> + k02 <cos>), by Lean cyclic_rotatedPull_sq (|J d|^2 = 3 |d|^2).
J5. DESCRIPTIVE, NO LINE. The mean energy at times 0.5, 1, 2, 4, 8, 16 from the far start, at each strength. My
    guess, not a consequence of anything proven: the curves agree within 0.01 from time 8 on, and before that the
    rotated runs may be ahead or behind.

What would count as a miss in part J: any of J1 to J4 outside its stated tolerance.
