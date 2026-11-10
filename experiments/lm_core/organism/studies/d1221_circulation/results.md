Circulation check: what the numbers said against expectations.md (read 2026-11-10 09:02; circ_check.py, seed 20261110).
Pure mathematics; no organism was run. The first 86 lines of the output are the first run; the D1 follow-up was added
after reading it and is marked as such in the script and here.

A. A1 HOLDS (worst row sum 1.3e-14). A2 HOLDS (2.2e-16 to 6.7e-16). A3 HOLDS (two states: largest circulation
   4.4e-16; three to eight states: 0.36 to 0.48). A4 HOLDS (8.9e-16).
B. B1 HOLDS (5.3e-15). B2 HOLDS (no draw below the bound in 1,200; least ratio 1.000000 to 1.071322; with the
   circulation scaled by 1, 0.3, 0.1, 0.03, 0.01 the ratio is 1.290915, 1.016183, 1.001748, 1.000157, 1.000017).
   B3 follows from B2 and was not printed on its own.
C. C1 HOLDS (1.5e-13). C2 HOLDS (largest velocity in 1,400 draws -2.8e-07, at two states; never positive).
   C3 HOLDS (1.8e-14, any reference). C4 HOLDS (least excess 2.8e-07; least housekeeping -1.9e-15 at two states,
   where it is zero by A3, and 5.7e-06 or more from three states on; at rest excess 0 and housekeeping equal to
   the whole to 5.3e-15); control: with a reference that is not at rest 49 of 200 draws have a negative part.
   C5 HOLDS (1.3e-14). C6 HOLDS (identity to 8.2e-14; scaling the circulation to 0.3 or 0 changes the velocity of
   the second-moment distance by 8.1e-14 at most).
D. D1 MISSES ITS STATED TOLERANCE at three to eight states (1.2e-06 to 5.1e-06 against 1e-06; two states 5.2e-07).
   Follow-up, added after the first run: with the step ten times smaller the gap is 100 times smaller at every
   size (8.8e-09 to 3.9e-08), which is the error of a second-order difference. The tolerance I wrote did not allow
   for the step I used; the identity itself is a definition unfolding and is not in doubt, and it is not proven in
   Lean (the Lean file takes the lag rate as its definition).
   D2 HOLDS (8.9e-15, any p). D3 HOLDS (2.4e-14 at rest); control: away from rest the median gap is 0.31 to 1.5.
E. E1 HOLDS (3.6e-15). E2: ratios on halving c from 0.4 are 4.1090, 4.0253, 4.0062, 4.0015. The last three are
   within 1 percent of 4; the first is 2.7 percent away (c = 0.4 is not small: the price is 4 A artanh(A/s), above
   the square). I had not said which c counts as small. E3 HOLDS (8.9e-16). E4 HOLDS (0 of 1,080 draws slower than
   the reversible part; slowest rate over the reversible gap 1.0000 to 1.4971).
F. F1 HOLDS (0, 1, 3, 6, 10, 15, 21). F2 HOLDS (1.1e-14, every root).
G. G1 HOLDS (A = 1/6 on each bond of the loop, shared activity 1/2). G2 HOLDS (0.693147 = log 2; bound 0.666667).
H. H1 HOLDS (2.2e-15). H2 HOLDS (worst relative error 1.1e-08, central differences with step 1e-5).
   H3 HOLDS to the accuracy of the difference (residual at most 5.9e-08 of the density; no tolerance was written).
   H4 HOLDS (median residual 0.41 to 3.97 of the density). H5 HOLDS (divergence at most 4.1e-10; two units: power
   0 exactly; three to six units: median power 0.33 to 0.38 of the product of the two lengths).

Misses: D1's tolerance (explained by the step; follow-up after the fact). Partly: E2's first halving.

## Part I (the rotated pull), run and read 10:19 on 2026-11-10; expectations in expectations.md (part I)

Every line of part I holds. Worst values are given divided by the stated tolerance (a hit is at most 1).
- I1 HOLDS: the power of the rotated pull against the pull is 0 (at most 5.1e-05 of the tolerance).
- I2 HOLDS: its divergence is 0 (at most 1.9e-03 of the tolerance).
- I3 HOLDS: the residual at the Gibbs density is 0 at strengths 0.1, 1 and 10 (at most 1.9e-03 of the tolerance).
- I4 HOLDS: the median of |J drift| / |drift| is 1.001, 1.735, 2.159, 2.529, 3.089 at sizes 2 to 6 (floor 0.1).
- I5 HOLDS: two units move alike (largest difference 0.0e+00); at sizes 3 to 6 the median share of the rotated pull
  that moves phase differences is 0.664, 0.906, 0.930, 0.944 (floor 0.1).
- I6 HOLDS (control, a symmetric table): median |power| 0.348 to 17.056, median |residual| / rho 1.187 to 29.259
  (floor 0.01): the shape is not kept.
- I7 HOLDS: the least singular value of I + c J is at least 1 (at most 7.8e-03 of the tolerance below it); the
  energy falls as fast as along the plain flow (at most 6.0e-03 of the tolerance).

## Part J (the seed, simulated), run once and read 10:57 on 2026-11-10; expectations in expectations.md (part J)

Every line of part J with a tolerance holds. The descriptive line J5 did not fall as I guessed.
- J1 HOLDS: the means of the three bond cosines are within 0.00058 of their Gibbs values at every strength
  (tolerance 0.005; standard errors 0.00012 to 0.00039). Gibbs: 0.80245, 0.83424, 0.77487.
- J2 HOLDS: the six covariances are within 0.00063 of their Gibbs values at every strength (tolerance 0.005).
- J3 (a) HOLDS: in the control the order of the two readings makes no difference: |D| at most 0.000033 at lags
  0.005 to 0.2 (tolerance 0.002; each value within its standard error of zero).
- J3 (b) HOLDS: D(0.01) = +0.019886, +0.059464, -0.019891 at c = 1, 3, -1, against 0.01 c S with S = 2.044091:
  ratios 0.9729, 0.9697, 0.9731 (asked: within 10 percent). At lags 0.005, 0.01, 0.05, 0.2 the ratio D / (lag c S)
  is 0.9865, 0.9729, 0.8668, 0.5207 at c = 1 and 0.9851, 0.9697, 0.8133, 0.1302 at c = 3: the slope is right at
  short lags and the difference dies away at long ones, sooner at the larger strength.
- J3 (c) HOLDS: the handedness flips the sign: +0.019886 against -0.019891 (relative gap 0.0002; tolerance 0.05).
- J4 HOLDS: <|d|^2> = 2.42936343 by quadrature and by 2 T (sum of k <cos>) (relative gap 1.8e-16); simulated
  within 0.00116 of it at every strength (tolerance 0.02). The rotation's entropy production at the thermal density
  is then 3 c^2 <|d|^2> / T = 14.576 at c = 1 and 131.186 at c = 3, in a unit of time.
- J5 (descriptive, no line): NOT as guessed. From time 8 on the four mean energies differ by up to 0.0249, and I
  guessed 0.01. Each mean has a standard error near 0.009, so four of them spread about that far with no real
  difference between them: the guess was tighter than the sampling allows, and the line shows nothing either way.
  Early on the rotated runs were AHEAD of the control from this one start: at time 0.5 the mean energies were
  +0.010 (control), +0.037 (c = 1), -0.153 (c = 3), -0.354 (c = -1), and at time 1.0 they were -1.243, -1.351,
  -1.444, -1.598 (standard errors near 0.02). One starting point; the two handednesses differ; no claim.

Noted after the expectations were written (so not an expectation): the slope S has the closed form
6 T <cos(phi0 - phi1) cos(phi1 - phi2)> at the Gibbs density, by parts. The script prints both: 2.044091 each.

Misses in part J: none among J1 to J4. J5's guess failed (descriptive).
