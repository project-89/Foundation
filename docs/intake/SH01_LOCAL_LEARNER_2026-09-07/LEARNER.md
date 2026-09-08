# Proposed learner and proof route

**Contract-review mathematics, not a formal proof or experiment.** All
performance and implementation bounds below must be derived in the owned
Lean source. They cannot become fields of an assumed successful learner.

## 1. State, tasks and locality

There are two cells, indexed by `Fin 2`, each containing three unit-amplitude
oscillators: cue, antiphase reference, and live output. Encode the signs
`+1` and `-1` as phases `0` and `pi`. The reference encodes the opposite of
the cue. No signed primitive coupling is introduced.

Persistent learner state is two integers `k[i]`. Define

```text
Q = 131072 = 2^17
d[i] = k[i] / Q
B = 1/2
initial domain: |k[i]| <= 32768 for both cells
physical domain: |k[i]| <= 65536 for both cells
```

Inside cell i, the only nonzero directed coupling entries are

```text
K(cue, live) = K(live, cue) = (B + d[i]) / 4
K(ref, live) = K(live, ref) = (B - d[i]) / 4.
```

All cross-cell edges are zero. The existing `kuramotoEnergy` sums ordered
pairs. Consequently the exact embedded energy must be proved to be

```text
H(d, cues, outputs) = -sum_i d[i] * cues[i] * outputs[i].
```

Each cell's total directed coupling mass is B. The quarter factors are
essential: ignoring the double sum changes the learner and EP normalization.
The learner uses a finite two-phase heat-bath law; this is not a derivation
of a two-phase restriction of the continuous Kuramoto flow.

The task family is an **arbitrary pair** `tau : Fin 2 -> {-1,+1}`. A cue is
`(i,c)` with c a sign, and its correct target is `tau[i]*c`. The two values
of tau are independently selectable: this is not one parity bit masquerading
as two independent associations. There are four possible task maps and four
cue instances. The fixed polarity equivariance within each cell is an
architectural bias, not an acquired extra bit.

Training receives only one observed `(i,c,y)`. The implementation does not
receive tau; correctness of that training example means `y=tau[i]*c` in
the theorem. The selected live node reads its two incident reciprocal bonds,
the cue/output alignment, and bounded local counters. The teacher can nudge
the selected output during training. It is absent from prediction.

Addresses and phase encodings are supplied. Learning the address system,
selecting an unsupplied target location, and discovering a successor relation
are not SH-01 claims. Changes to another cell's state or remote random words
must not affect the selected update. Only the four ordered coupling entries
in the selected cell may change. A scalar differential coordinate realizes
reciprocity locally; no global protected-bank projection is available.

## 2. Ideal thermal reference and actual bounded sampler

For a fixed selected cell write d for its scalar parameter and s for its
live output sign. The 0/1 loss and nudged coherence are

```text
L_y(s) = (1-y*s)/2
u_lambda(s) = d*c*s - lambda*L_y(s), beta = 1
p_Gibbs(s=+1) = exp(z)/(1+exp(z)), z = 2*d*c + lambda*y.
```

All couplings are frozen throughout a measurement epoch, both cue phases
are clamped, and directed actuation is off. Only the selected live phase
is resampled. This is its conditional Gibbs reference, not a claim that an
asynchronously frozen whole bank has mixed to its full Gibbs distribution.

Use `lambda=-1/2` and `lambda=+1/2` for training; use lambda=0 for prediction.
On the stated training domain, and on the full post-update domain for free
prediction, `|z|<=1`. Rather than assuming a perfect irrational-probability
coin, define this finite integer sampler:

```text
R = 65536 = 2^16
a = R*z (an integer for every state used here)
D = 12! * R^12
E(a) = sum_(j=0..12) (12!/j!) * a^j * R^(12-j)
t(a) = floor( R*E(a) / (D+E(a)) )
```

In a training branch, `a=k[i]*c + R*lambda*y`, so it is the exact integer
`k[i]*c +/- 32768*y`. In free prediction it is exactly `k[i]*c`.
Evaluate each polynomial term by first forming `a^j`, multiplying by
`R^(12-j)`, then by the exact integer `12!/j!`, and accumulate in increasing
j order. The cutoff is nonnegative integer division of `R*E(a)` by
`D+E(a)`; proving positivity makes its floor interpretation unambiguous.

Each resampling draw is a uniform 16-bit word `u` in `[0,R)`. Set the new
live sign to +1 iff `u < t(a)`, otherwise -1. Each lazy step also draws a
fresh independent fair hold bit: hold with probability 1/2, resample with
probability 1/2. Draw the 16-bit word even on a hold, to keep resource use
exact. No floating-point exp, oracle-supplied equilibrium sample, adaptive
stopping rule or unbounded rejection loop appears in this reference.

Required implementation lemmas include `D>0`, `E(a)>0`, `0<t(a)<R` for
`|a|<=R`, and the exact equality `E(a)/D=sum_(j=0..12) z^j/j!`.
Taylor's theorem on `[-1,1]`, with `exp(1)<3`, gives the candidate bound
`|E(a)/D-exp(z)| <= 3/13!`. The positive-ratio map x/(1+x) does not amplify
this absolute error. Flooring contributes less than 1/R. In particular,

```text
|t(a)/R - p_Gibbs(+1)| <= 1/32768.
```

This inequality is an obligation of the actual polynomial-and-floor circuit,
not a sampler calibration premise. No numerical simulation establishes it.
Bounds `D<2^221`, `|E(a)|<2^223`, and a conservative `<2^240` bound on
ordered intermediate magnitudes should permit signed 256-bit arithmetic.
The exact evaluation order and all integer division semantics must be
frozen from this recipe and verified before claiming that storage bound. An abstract Int
proof without those intermediate bounds does not establish machine conformance.

## 3. Finite measurement and the actual write

In each nudge branch, run `N=16384` independent trials. Reset the selected
live phase to +1 before each trial. Run exactly `m=6` lazy sampler steps
and record the final local alignment `A=c*s`, which is -1 or +1. Do not
replace this procedure by independent equilibrium samples.

Define signed integer totals `S_minus` and `S_plus`, the two sums of A.
The centered finite-nudge contrast and write are exactly

```text
h = 1/2
g_hat = (S_minus/N - S_plus/N)/(2*h)
eta = 1/8
k_after[i] = k_before[i] - (S_minus-S_plus)
k_after[j] = k_before[j] for j != i
d_after[i] = d_before[i] - eta*g_hat.
```

Measurement arithmetic, gain calibration and the write are exact integers
and power-of-two rational decoding. Zero arithmetic/observation/projection
residuals must follow from these definitions and the phase-alignment bridge,
not from supplied zero-valued error receipts. Quantized thermal probabilities
remain a separate nonzero error debt. Projection is unnecessary because the
all-path bound below keeps every physical coupling nonnegative.

The random law is the explicit independent product of fair hold bits and
uniform 16-bit words indexed by `(branch, trial, step)`. The whole trial is
a deterministic six-step replay from its reset state. Independence, mean
and variance facts must be derived from disjoint product coordinates.

Prediction at cue `(j,c')` resets that cell's live output to +1, runs six
steps of the **same integer sampler with lambda=0**, and returns the final
phase sign. Define `risk6(k,j,c',y')` as its expected 0/1 error over fresh
prediction randomness. An analytic equilibrium risk is an intermediate
comparison only; it cannot replace this actual finite-time readout.

## 4. Quantitative proof route

This is a conservative derivation to audit, not proof acceptance.

1. Always `|S_minus-S_plus|<=32768`. Thus the selected tick remains in
   `[-65536,65536]`, `|d_after-d_before|<=1/4`, and each changed ordered
   coupling entry moves by at most 1/16. The other cell is unchanged.

2. The exact Gibbs alignment mean is `tanh(d+lambda*c*y/2)`. With
   `tau=c*y`, the ideal centered contrast is
   `g=tanh(d-tau/4)-tanh(d+tau/4)`. On `|d|<=1/4`, derive
   `-tau*g>=1/4`. A derivative bound `tanh'(x)>=1/2` for `|x|<=1/2`
   suffices. This is finite-h task alignment, not an assumed equality to a
   ridge-protected correction or merely an infinitesimal EP identity.

3. The integer sampler changes a resampling sign mean from its Gibbs value
   by at most `1/16384`. The exact lazy six-step mean is
   `2^-6*s_initial + (1-2^-6)*mean_integer_sampler`. Consequently each
   branch's finite-settling and thermal-approximation bias is at most
   `1/32 + 1/16384` for A.

4. Independent bounded endpoint variables have variance at most one.
   Chebyshev at empirical-mean tolerance `1/16` bounds each branch's
   failure probability by `256/N=1/64`. A two-branch union bound gives a
   single good-training event of probability at least `31/32`. No union
   over evaluation cues is needed: the same parameter displacement covers
   both polarities.

5. On that event,
   `|g_hat-g|<=3/16+1/8192`, so `-tau*g_hat>=1/32` conservatively and
   `tau*(d_after-d_before)>=1/256`.

6. The equilibrium prediction risk is
   `(1-tau*tanh(d))/2`. Its directional derivative has magnitude at least
   1/4 on the outer physical domain. Hence its decrease is at least
   `1/1024`. The fixed reset bias cancels in a before/after comparison.
   Six lazy steps scale the equilibrium decrease by `63/64`; comparing
   the two integer sampling probabilities costs at most `2/32768`.
   Since `(63/64)/1024 - 2/32768 > 1/2048`, the actual `risk6` decrease
   is at least `1/2048` for **both** cue polarities in the selected cell.

7. Define bank risk as the uniform average over the two cells and two
   polarities with the true task map tau. The other cell's two risks stay
   equal, so bank risk decreases by at least `1/4096` on that same event.

The formal headline quantifies over every admissible initial tick vector,
each of the four independent task maps, each selected cell and training
polarity. Probability is over the actual training product law. It bounds
expected fresh prediction error after the resulting write, **not** the
success of every binary prediction or every training sample.

Nonvacuity includes the zero-tick bank, all four task maps, both addresses
and both polarities. At zero ticks the polynomial sampler has probability
1/2 exactly; the uniform-polarity bank risk is 1/2 despite the finite reset
bias on an individual cue. The controller never receives an improvement
certificate or hidden task map.

## 5. Separate debts and finite costs

| Debt | What must pay it |
|---|---|
| Gradient-to-task direction | Direct finite-h sign/margin theorem for the defined task, plus the embedding and conditional Gibbs identities. |
| Finite nudge | Actual h=1/2 contrast analyzed directly; no small-nudge limit claim or unpriced Taylor residual. |
| Settling | Exact six-step lazy recurrence, bias at most 1/32 per branch. |
| Sampling | Actual independent reset trials, variance and two-branch 1/32 failure bound. |
| Thermal implementation | Explicit polynomial/floor circuit, probability error at most 1/32768. |
| Calibration and arithmetic | Exact integer count/write identity; finite intermediate bounds. |
| Observation | Binary physical phase alignment equals the recorded sign; no noise channel is postulated. |
| Projection/write support | Four incident ordered entries only; reciprocal nonnegative embedding and unchanged other cell. |

One training update uses exactly 196608 lazy steps, 196608 hold bits and
3145728 resampling bits: **3342336 fresh fair bits** in total. Branch cutoffs
can be computed once per branch because weights and clamps are frozen.
Counters fit the signed ranges above. A prediction uses six lazy steps
and 102 bits. Reset/clamp operations and four ordered-entry writes must be
listed separately; no wall-clock speed or energy estimate is inferred from
step counts. Serial resets do not require 16384 physical copies of a cell.
There are exactly 32768 trial resets, two initial cue/reference phase
assignments, two nudge settings and one nudge removal, followed by one tick
write reflected in four ordered coupling entries. The reference treats
that reciprocal coupling update as one atomic local transaction; a device
or engine must separately justify its realization and any switching cost.

The initial domain is not claimed invariant under indefinitely repeated
updates. Only the larger physical domain is preserved by this one write.
A later stage may not repeatedly apply the theorem after its smaller
initial-domain premise fails. Continuous-time realization, sensor noise,
hardware temperature, a compiled implementation and engine/hybrid
conformance are not established by this finite reference result.

## 6. Mandatory controls

- **No write:** identical parameter state implies identical finite-time
  risk. Resampling phase noise alone is not persistent learning.
- **Sign-reversed write:** on the same good event the reversed update
  worsens the selected true-task risk by at least 1/2048. Its physical
  domain bound is the same. Do not equate reversal with a failed sampler.
- **Wrong teacher:** replacing y by -y swaps the two nudge distributions;
  learning aligns with the opposite task. The evaluation truth stays fixed.
- **Target shuffled:** a balanced independent teacher sign cancels the
  population contrast by branch swapping. Prove zero mean signed update,
  not zero update on every finite sample, and do not assert unchanged
  nonlinear expected risk without an additional proof.
- **Excessive step:** with initial selected d=1/4, the finite sample event
  `S_minus=-N, S_plus=N` has positive probability. Replacing eta=1/8 by
  eta=1/4 sends d to 3/4 and makes an embedded coupling negative. Prove
  the event's positive mass from the actual sampler's interior cutoffs.
  This tests admissibility, not an unfounded claim that large steps always
  worsen this monotone binary loss.
- **Capacity/locality:** all four two-bit task maps are expressible, but
  no independent third association or learned address is claimed. The
  unchanged second cell is a required control, not an assumed retention field.

All controls share the actual sampler and observation/readout definitions.
Their modified intervention must be explicit; none substitutes a different
baseline law into the successful headline.
