# B14 — finite-precision interference bridge

Prospective contract, 2026-09-20, before new implementation, proof search,
fixtures or execution. User explicitly requested the finite-precision/oscillator
realization bridge after accepted B13 and synthesis at main
`ef18835ad6c1f08540f778ca930df5eb7bde5d03`.
Architecture unassigned; LMHYP-0043 instrument only, unchanged state.
Dependency: B13 toy Work `lmw2-bf172b8e596145ff633bb22f8106849f`, Decision
`122059c8c7086a7964460fc163bfca96faf3cb9eae28dffad65398a8e6e2f238`,
including its accepted source/formal predecessors and adverse controls.

## The object and the boundary

B14 tests bounded integer implementation of the useful projected update and
its accumulated rounding/interference error. It is NOT an oscillator model.
SH06 runtime.endpoint_at evolves a lazy Boolean chain; inputs.phase_servo
returns a supplied target. Neither licenses a claim of evolving phase dynamics.
An inverse-encoded SH06 successor would be a changed-update sampled-response
bridge, not a dynamical oscillator realization. The oscillator target is a
separate explicit choice; no new oscillator model or sampler run is licensed
by this contract.

A later dynamical stage must use learned shared coefficients in explicit phase
evolution, accept cue-only queries, and decode the resulting finite-time phase
observations. Computing a correct digital answer and then moving a servo to it
is prohibited as a realization claim. Frozen-dynamics and severed-coupling
controls, a digital bypass and strong KV must be able to defeat its claims.
Even phase-mediated readout alone does not prove oscillator-native plasticity.

## Fixed arithmetic, no exact shadow learner

Same two banks, 16 shared coordinates x 3 bits, current capacity8 and history4.
The treatment stores 96 signed fixed-point integers, scale S=2^24, coordinate
range [-32*S,32*S]. All algorithm arithmetic is checked signed128-bit integer
arithmetic, including products, accumulated dot sums and intermediate rounding
numerators. No float, Fraction, decimal, exact shadow state, target table,
replay, inverse cache or global target-state solve inside this treatment.
Python integers are a carrier with explicit bounds, not a claim about machine
instruction timing or whole-Python refinement.

R(a,b), b>0, is nearest integer with ties away from zero:
sign(a)*floor((2*abs(a)+b)/(2*b)). Every intermediate is checked and paid.
The result is additionally checked by 2*abs(b*R-a)<=b. Denominator zero,
out-of-width operations, exhausted budget or capacity are explicit refusal;
failed checked identities are implementation errors, not a different proposal.
No clipping, wraparound, precision escalation, extra iteration or fallback.

Input cues are exactly +/-S/4. Stored weights represent integer/S. Raw integer
dot products represent dot/S^2. The own reader returns R(dot,S)/S; its error
against the finite linear readout is <=1/(2*S). Decode strict >1/2 or <-1/2,
else unknown, and require all three bits. Unknown key/history reads unknown.
No metadata may contain or return an observed value.

Construct a basis in canonical protected-key/slot order using ONE modified
Gram-Schmidt sweep. For each original protected cue, start residual=c; for each
prior nonzero basis b subtract coordinatewise R(dot(residual,b)*b_i,dot(b,b)).
Keep each nonzero residual as the next basis vector; skip only exactly zero.
Then project the proposed cue by the same sweep against this approximate basis.
Require residual and all basis coordinates bounded by 4*S. Record every basis,
dot, denominator, rounding residual and final residual. Approximate orthogonality
is not assumed to be exact and is not itself the acceptance certificate.

Require dot(residual,residual)>=S^2/64 AND dot(c,residual)>=S^2/64.
Normalize v_i=R(residual_i*S^2,dot(c,residual)), with |v_i|<=128*S.
The actual normalized direction must pass:
abs(dot(c,v)-S^2)<=S^2/65536 and, for every ORIGINAL protected cue p,
abs(dot(p,v))<=S^2/65536. Otherwise refuse for certificate tolerance.
This is an approximate certificate guard, never permission to silently drop
an original protected cue or reuse desired labels. Revision excludes its own key.
The matched delta control uses v=c directly, with no protected basis work or
collateral certificate gate; all other resource and state policies match.

For each bit target t=+/-S, obtain own score z=R(dot(w,c),S), set e=t-z,
require |e|<=256*S and propose w'_i=w_i+R(e*v_i,S). Check every coordinate
and all rounding residuals. One candidate per bank. Save actual target error,
each actual original-protected readout change, and the conservative bounds;
do not impose a retrospectively chosen outcome gate or compare evaluator truth
inside admission. No bank commits if resource, size or coordinate bounds fail.

## Error obligation, including a future imperfect reader

For the normalized real quantities, let own readout z have error rho from w.c,
let |e|<=E, |v.c-1|<=eta_t, |v.p|<=eta_p, and coordinate rounding residual r
satisfy |r_i|<=1/(2*S). Cues have l1 norm4. The intended finite bridge is:

- target error |w'.c-y| <= rho + E*eta_t + 2/S;
- protected score drift |w'.p-w.p| <= E*eta_p + 2/S;
- after acquisition followed by at most31 other writes, error from its latest
  attempted label is <=rho+32*(E*eta+2/S), provided ALL those writes admit,
  old protected correctness is established, and its own revision resets the bound;
- a subsequent reader adds its own rho, and strict total error<1/2 preserves
  the +/-1 target's threshold decision.

Use E=256, eta=1/65536, rho=1/(2*S). Prove the resulting worst-case32-write
bound plus final read error is <1/4 (and hence <1/2). Rejected revisions do NOT
inherit attempted-truth correctness; expired history does NOT inherit recall.
The runtime must check the actual direction/rounding premises from its own state.
A generic rho theorem is not a proof that an oscillator reader satisfies rho.
Formal obligations include the update identities, target/collateral inequalities,
finite telescoping accumulation, threshold preservation, concrete constants,
and integer rounding certificate/error relation. No NodeMeta or registry edits.
Only allowed Lean axioms propext/Classical.choice/Quot.sound; no sorry escape.

## Causality, capacity and accounting

Reuse B13's causal key/tick interface, current first8 admissions, no current
eviction, history slot(tick-1)%4, attempted-time expiry BEFORE either bank attempt,
independent current/history commits, and strict canonical checkpoint restore.
This stage permits strictly increasing ticks1..32 only; that is the declared
finite episode bound, not indefinite retention. Invalid input changes nothing.
Current keys0..65535; values0..7, strict integer types. Fresh reads cannot mutate
persistent state. Full checkpoint includes config, scale, clock, keys/tags and
both banks; ceiling32KiB, public byte/type guard before decoding.

One observation-wide 100,000 checked integer arithmetic/comparison operations
covers BOTH bank attempts, discarded work, certificate and diagnostic arithmetic.
Each add/subtract/multiply/divide/absolute/comparison is paid; structural metadata,
hash inputs/coordinates and serialized bytes are separately counted. A declared
conservative simultaneous integer-slot reservation <=4096 is separately reported
from Python RSS. Limit integer transport inputs before oversized arithmetic.
No fairness claim from equal numeric operation counts across integer and rational
algorithms. Query, evaluator diagnostic and paired fresh-reader work are separate,
fully reported costs; none may be disguised as observation work or free computation.

## Frozen paired refinement experiment

Use the EXACT previously accepted B13 evaluation cue and label recipes, four
lineages0..3 and32 observations per lineage, unchanged key/revision chronology.
This is a KNOWN development refinement benchmark, not new held-out data or
independent replication. B13 scores and geometry were known before this design.
S, tolerances and bounds above are selected analytically, not swept on B14 outcomes.
All seven arms have zero outcome-selection budget. No reseeding or fallback.

Arms: fixed projected; fixed unprotected delta; fixed zero-write; fixed full-reset
after observation16 before queries; fixed mismatch (value XOR1); unchanged B13
exact-rational projected reference; strong unchanged full32KiB B13 KV control.
The fixed nulls follow B13's definitions including zero admission suppression.
The exact/KV controls are separate stateful arms, never available to treatment.
There is NO new SH06 sampled execution in this numerical-refinement stage.

All896 observations,13552 performance queries and56 actual current-checkpoint
fresh-process checks must finish. Per arm:128 observations,912 known-current,
112 unknown-current,488 window-history and424 expired-history queries. Keep
all expired and refused attempted truths in their full denominators. Report all
acquisitions/revisions, before/after unchanged competence, refusal classes,
geometry, readout errors, certificate residuals, state bytes and actual costs.
Fresh checks occur at16/32 for all arms and receive only checkpoint+requests,
never observation replay. They are outside the performance denominator.

Positive fixed competence requires128/128 current AND history admissions,
32/32 acquisitions,96/96 changed revisions,912/912 known-current and488/488
window answers, zero unchanged-correct losses,8 exact fresh restores and every
resource/error certificate. The unchanged exact reference must pass its own
competence gates, but is not an oracle input to treatment. Projection benefit
additionally needs fewer unchanged-correct losses AND higher known accuracy than
fixed delta; observation dependence must beat each zero/reset/mismatch arm.
Strong KV may tie useful recall and win history/storage; no advantage follows.
Report actual fixed-vs-exact scores/state differences; do not require coordinate
equality between different rounding trajectories or call ordinary drift a bug.

Separate planted boundary fixtures cover signed rounding/ties, width and
operation exhaustion, low/zero residual, nearly dependent cues, target/protected
certificate rejection, self-protection, coordinate/codec limits, ninth key,
clock/expiry, malformed restoration and deliberately over-budget accumulated
error. Correct refusal is boundary safety, not successful learning.

## Pipeline, resources and stop rules

Freeze this contract before implementation/proof search. One independent
FATAL-capable design attack and at most one clarification/recheck. Then source
engineering qualification on disjoint B13 fixture domain ONLY, with the fixed
fixture census frozen before its first execution; exact source pins before
imports. Source budget300s native270s soft,5GiB disk,2GiB cooperative RSS,
16MiB streams. Independent SOFTWARE Review and distinct Decision.

Next separately registered focused Lean qualification, <=900s aggregate over
one attempt and at most one explicitly adjudicated same-Work correction; no
extra compiler probes. Freeze inventory before registration, inherited verified
COW/no-build Mathlib only, Lean16384MiB/one thread, cooperativeRSS24GiB,
5GiB disk,16MiB streams. No download/rebuild/fullCI.

Only after source and formal acceptance, one registered full paired toy with
native1800s/soft1680s,5GiB disk,2GiB cooperative RSS,16MiB streams and128MiB
new artifacts. Preserve failure/partial evidence; no reduced census, tuning,
automatic retry or identity reset. Independent saved-results/software Review,
distinct Decision, exact clean-main integration and scoped synthesis.

A review that finds nothing is a FAILED review; FATAL must remain available.
No source mutation during execution, new model call, package install, network,
major deletion, older-run restart, scientific credit or broader milestone closure.
Oscillator target selection remains explicit; this contract grants no dynamical
oscillator result and does not turn an unanswered scope question into permission.
