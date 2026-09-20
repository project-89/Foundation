# RR03-B9: margin-constrained construction and finite exact-response trajectories

Prospective contract, 2026-09-19 Vancouver / 2026-09-20 UTC, before source or
outcomes. User authorized trying margin-preserving writes and a complete
trajectory. Base main e1244e39daf77398b84c7ca6f6d2d8e05670c578. Preserve B8
Decision86fb5ddddf09a19064b89aa020fd20d021d0a06e3d77bb01e70a21ad70843318,
all older results and its custody deviation. No old experiment is restarted.
Architecture unassigned, LMHYP-0043 instrument, maximum rung zero.

## New question and common ruler

Does allowing old responses to move within answer-preserving margin constraints
yield more useful writes than near-equality construction, including on populated
states? Can the resulting deterministic, exact-response controller maintain a
finite observation/query trajectory? This is NOT the sampled primitive EP
learner: exact own conditional means and direct global coordinate optimization
are privileged operations. No transformer, random tapes, primitive training,
physical realization, generalization, capacity or infinite-learning claim.

For each observation, target exactly three current bits and three bits in the
next history slot. Protect every other known atom, not a truth-selected subset.
Use original exact nonlinear cutoff means throughout final verification:
true label if mean>1/2, false if mean<62/128, otherwise abstain. A target passes
only if its correct mean margin is STRICTLY>1/32, as in B8.

For a protected true/false atom, preserve the SAME own label and require its
new margin >= min(old own margin,1/32). Strong memories may consume slack down
to 1/32; weak memories may not weaken. For a protected abstention require the
new mean remain in the closed interval [62/128,1/2]. No known atom is omitted.
No historical truth label enters proposal or admission; preserving an erroneous
own answer remains possible. Joint means all targets and all protection tests.
Empty protection, classification changes, target/protection failure and weak,
strong and abstaining protection counts are reported explicitly.

This is a NEW ruler, not a relabeling of B8 success. Evaluate every operator
under this common B9 ruler AND retain the B8 1/4096 near-equality diagnostic.
Never compare a B9 count to B8's old count as if their criteria were identical.

## Frozen construction

Retain 128 bounded integer coordinates, support four, fixed B7 88/40 current/
history coordinate pools and 8/24 history slots. Use B8's odd response z(k),
exhaustive integer inverse table and globally smaller-coordinate tie break.
The approximate mean proposal model is 63/128+(63/64)*cue_average(z), but only
the original exact nonlinear mean can accept a candidate.

Target constraints request nominal correct mean margin >=1/16. Protected
true/false constraints use the exact floor above plus a fixed 1/4096 inward
mean padding; abstention interval endpoints are each padded inward by1/4096.
Convert each into a halfspace a*z>=b. Order targets by atom, then protected
atoms by atom (lower bound before upper bound), followed by the coordinate box.
Start at z(old); use exactly256 cyclic Dykstra sweeps, no early stop, best
iterate, retry, warm start across observations or parameter selection. Each
halfspace carries its scalar normal correction, the box its vector correction.
Terminal state only; quantize once, then exact verification. Both acquisition-
only and protected halfspace solvers use this same fixed schedule. Failure is
UNRESOLVED bounded search, not an infeasibility certificate. Numerical residuals
are diagnostics, not proof. No new dependency beyond NumPy2.2.6.

## Part A: complete retrospective paired probe

Use all192 old B7 snapshots authenticated and reconstructed by B8, never only
the failures. Five operators per snapshot: identity, saved B7 primitive,
archived B8 protected output, new acquisition-only halfspace construction,
new margin-protected construction. Authenticate B8 rows SHA256
e3292782f653d96ae2b343c3b2f57e65eb5d330742622470e9ece44b422fccc1.
Archived outputs are not reconstructed by rerunning old experiments. Total960
operator rows. Every operator has zero tuning/selection budget. Full counts,
paired contrasts and tick>3 baseline results are reported separately, under
both common B9 and historical B8 diagnostic criteria. This is retrospective
analysis on inspected states, not held-out confirmation.

## Part B: complete finite trajectories, no adaptive selection from Part A

Run regardless of Part A outcome, without changing any parameter. Reuse the
public B7 two fixed complementary cases,24 observations and28 queries per case.
For each H in8,24 and each case, run four bank operators: identity,
acquisition-only halfspace, B8 equality-proposal, margin-protected halfspace.
B8 equality-proposal is its unchanged256-step affine/box construction, not a
rerun of B8's saved-snapshot experiment. Acquisition-only admits iff all six
targets pass; equality and margin-protected admit iff the COMMON B9 joint
criterion passes. Identity rejects every observation without a proposal.
One proposal per attempted observation, no rescue. Rejection preserves the
complete checkpoint, clock and cursor. Admission updates coordinates and the
six knownness bits, appends public key/time metadata, and advances the ring.
History means the last H ADMITTED observations, never attempted observations.

Canonical same-process checkpoint/restore before every operation, including
operator tag, schema/index metadata and whole state, <=16384bytes. No hidden
old-label cache, replay buffer or future observations inside the controller.
Queries use exact mean labels (not stochastic endpoint reads), knownness and
the unchanged semantic schema/history lookup. Invalid codes/abstentions/missing
history return unavailable and are failures against independently maintained
ATTEMPTED-world truth; rejection never removes an observation from scoring.
Report admission, query accuracy by case/current/protected/history/immediate,
unavailable history and checkpoint/compute costs. Include unchanged strong exact
KV on both cases once (not duplicated by horizon), with all observation/query
inputs and its natural budget. No artificial compute padding or parity claim.
Totals:16 bank streams plus2 KV streams =432 observations504 queries936
operations. These are new analytic trajectories on a known development task,
not new stochastic trials, model necessity, or independent replications.

## Custody, bounds and claims

One registered toy command: planted machinery tests including REAL nonlinear
inverse/retention fixtures and hostile constraints, then all Part A and B.
Freeze test census with implementation/manifest before run. Source sanity
review and one independent FATAL-capable results Review, distinct Decision;
default one review plus at most one adjudicated correction/recheck. Every
reviewer/decision lease must include both its report scope AND native object
namespace. No repeat of B8's custody omission. Native objects only via broker.

Exact Python3.12.11/NumPy2.2.6, one serial process, native900s command timeout,
780s driver soft stop,5GiB free-disk floor,16MiB streams,32MiB new artifacts.
Check bounds before each snapshot/trajectory operation; preserve partial rows
and failure manifest on stop. Source/input pins before imports. No retries,
downloads, network, dependency install, cache/compiler/fullCI/deletion, source
repair after outcomes or automatic follow-up. No Foundation/registry/hypothesis-
state/architecture/rung change. New accepted result may motivate separately
scoped sampled implementation and conditional mathematics; it supplies neither.

Discovery inspected B8 accepted records, relevant current hypothesis/backlog
and the dated all-ref audit, B3/B7 margin context, and actual B2 metadata/read
implementation. No claim of a fresh exhaustive dangling-ref search.
