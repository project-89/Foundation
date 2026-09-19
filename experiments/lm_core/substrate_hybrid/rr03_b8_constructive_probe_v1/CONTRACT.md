# RR03-B8: constructive response-space diagnostic

Prospective protocol, 2026-09-19. Base main 8f6c2a30a9bf0cb58689095670c7ecde3935e6ec.
New question authorized by the user's request to continue experimenting. B7 is
closed adverse evidence, not restarted, rescored, repaired or superseded.
Architecture unassigned; LMHYP-0043 instrument; maximum rung zero.

## Question and information boundary

Can a bounded response-space construction acquire an observation while keeping
all other known responses almost unchanged at the SAME 128-coordinate bank
geometry? This isolates proposal quality from representation capacity. It is an
offline, retrospective diagnostic on already-inspected B7 states, not held-out
validation, a deployed learner, a new trajectory or a primitive EP update.

Use ALL 192 pre-observation snapshots from base8, base24, guard8 and guard24,
two cases and 24 attempted observations each. Never select only rejected cases.
Authenticate the complete B7 rows (SHA256
ea814135b741c403df9ceaefa72436c88d5f9bea787de2a1ccf2afcbb089c8d0),
checkpoint chains, source and fixed event census. Each snapshot is independent:
no constructed state is fed into the next snapshot. For each, exclude exactly
the three revised current and three overwritten history bits from protection;
protect EVERY other previously known atom, regardless of truth/correctness.
Input is old bank coordinates, public cue geometry and the current observation.
No historical truth labels enter construction. Exact own response functions ARE
used: this is deliberately more information/control than B7's sampled learner.
It can preserve wrong predictions and cannot repair already-lost history.

## Four fixed operators, equal zero selection budgets

1. Identity: old coordinates unchanged (preservation-by-refusal control).
2. Saved primitive: the COMPLETE paid B7 proposal already archived, not rerun.
3. Acquisition-only: response-space construction with six target constraints.
4. Protected construction: same construction, also constraining old responses.

Strongest mechanistic null: acquisition-only or the saved primitive already
does as well, or protected construction cannot produce useful witnesses.
Exact KV remains the stronger end-task comparator from B7, not an operator
pretending to satisfy bank-coordinate constraints. No memory superiority claim.
No hyperparameter sweep, outcome-driven repair, hidden restarts or best-iterate
selection for ANY operator. Compare the terminal state only.

For coordinate k define odd response
z(k) = (cutoff(k)-cutoff(-k))/(2*65536). Cue rows are sign/support.
This is a proposal coordinate, NOT an assumed exact linearization of the
integer nonlinear reader. Each target row is set to +1/14 for true and -1/14
for false (nominal 1/16 read margin around true 1/2 and false 62/128).
Protected rows equal their own pre-state row response. Starting at z(old),
perform exactly 256 iterations: orthogonal least-squares projection onto the
joint affine equations using NumPy pinv with rcond=1e-12, then clip every
coordinate to [z(-32768), z(32768)]. Both constructive operators use this
identical schedule. No convergence implies feasibility or infeasibility.
Map each terminal coordinate to the nearest z(k) from the exhaustive public
integer domain, ties to the smaller integer. Record numerical residuals/rank,
but verify the resulting integer state using the ORIGINAL exact cutoff.

## Frozen diagnostic outcomes

An acquisition witness has exact conditional mean margin STRICTLY greater
than 1/32 for ALL six target bits. A protection witness changes each protected
atom's exact conditional mean in absolute value by AT MOST 1/4096. Joint
witness = both. The preservation tolerance budgets quantization and is NOT
the zero-change theorem, a sampled confidence bound or B7 admission rule.
Also report maximum mean displacement, min target margin, count of old mean
classifications changed, changed coordinates, each state and numerical residual.
Use exact rational arithmetic for every accept/reject metric. Empty protected
sets are explicitly counted. Publish paired totals per original arm/case and
current/history split where applicable, full 192 denominators, all failures.

An exact verified integer witness establishes existence only for its finite
snapshot and thresholds. A failed search is UNRESOLVED, never a capacity
impossibility certificate. Acquisition improvement accompanied by interference
does not count as joint success. Even universal success here does not show
sustained learning, new-state distribution performance or sampled reliability.

## Execution and custody

One ordinary registered toy command: deterministic planted machinery checks
(including incompatible constraints, quantization and hostile input cases),
then the complete diagnostic. Independent FATAL-capable source/results Review
and distinct Decision; default one review plus at most one adjudicated recheck.
No separate compiler campaign: existing ProtectedInnovationUpdate motivates
the idea but its orthonormal linear premises do not certify this nonlinear
construction. No Lean, cache, model, download, network, new stochastic tapes,
training, old-run retry, deletion, registry/hypothesis/architecture/rung change.

Budget: 900 seconds outer, 780 seconds soft; 5 GiB free-disk floor (native
ordinary light-work default, not a relaxation of B7's immutable 20 GiB rule),
16 MiB streams, 16 MiB new artifacts, one serial process, NumPy 2.2.6, exact
research Python 3.12.11. No new dependencies. Preflight checks before the first
snapshot and every snapshot; preserve partial rows and failures on stop.
Performance numbers are offline construction plus verification costs, not
sampled-learning runtime/compute parity. Save raw per-snapshot/operator outputs,
summary, manifest and environment/version information. Pin all imported source
and input hashes. Fail closed on source, checkpoint or census drift.

Discovery: current main, B7 records and artifacts, LMHYP-0043, unified backlog
protected-update entries RSCH-9680c0deb51e53d9cafc and RSCH-33b31c49a03c7949c657,
registered ProtectedInnovationUpdate source, current work-object search and
dated all-ref discovery audit were inspected. This is not a fresh dangling-ref
audit or a claim that no related mechanism exists elsewhere in Foundation.
