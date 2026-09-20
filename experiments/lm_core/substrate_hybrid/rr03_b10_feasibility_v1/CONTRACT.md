# RR03-B10: first-blocked-write feasibility diagnostic

Prospective contract, 2026-09-19 Vancouver / 2026-09-20 UTC. User authorized
the first blocked write feasibility check after B9 Decision16cee0c8. Main
35e5926baa986062e316b0c86d8f8d240bddc0f8. B9 and all older evidence remain
immutable. LMHYP-0043 instrument, unassigned architecture, maximum rung zero.
Freeze this document before implementation, certificates or new solver results.

## Exact question and selection

Can the first rejected B9 margin write satisfy the ORIGINAL B9 admission rule
within its unchanged 128 integer coordinates [-32768,32768], support four,
88/40 coordinate pools, own knownness, current/history targets and metadata?
Select the first rejected observation in each of the four saved margin streams
(H8,H24 x cases0,1), ordered H then case. Saved-data inspection already reveals
tick5 in all four, atrium-to-bay open. These are selected inspected failures,
not new independent trials or held-out evaluation. No full trajectory rerun.
Authenticate B9 rows SHA b8af79780a99e10741c5ef20499aaa3a4802adc9e7696a0735cb6e7fee20a813.
Verify all four selection prefixes, checkpoint chains and frozen input sequence;
reconstruct each pre-state and six targets, and preserve its rejected candidate.

## Three frozen linear systems, no tuning

For each selected state build all three systems, regardless of other outcomes:

1. OUTER: a necessary continuous relaxation of ORIGINAL B9 admission. Weaken
   strict target margins >1/32 to closed >=1/32 for this relaxation only.
   Protect every known nontarget's own label with margin >=min(old margin,1/32),
   or the complete closed abstention interval [31/64,1/2]. No truth-selected
   protection, omission of weak/abstaining atoms, or change to the final gate.
2. INTERIOR: targets >=1/32+1/4096, protected bounds padded inward by1/4096;
   use conservative error bounds sufficient for the unquantized response model.
   This is one prespecified witness search, not an alternative admission rule.
3. NOMINAL: B9's original proposed linear constraints, targets >=1/16 and
   protected inward padding1/4096, with B9's approximate odd-response model.
   Infeasibility of this system concerns the proposal constraints ONLY.

Every arm/system gets zero parameter/operating-point selection budget. No
restarts, best-iterate selection, adaptive variants or extra constraint systems.
All12 solves and their outcomes are retained, including unresolved results.

Use exact rational z(k)=(cutoff(k)-cutoff(-k))/131072 and
e(k)=(65536-cutoff(k)-cutoff(-k))/131072. The original exact mean is
63/128+(63/64)*(average(sign*z(k))+average(e(k))). Exhaustively evaluate all
65537 legal integer k, independently check this identity for both signs, and
derive z_min,z_max,e_min,e_max; never assume cutoff complement symmetry.
For lower mean bound L, OUTER requires a*z >=(L-63/128)/(63/64)-e_max;
for upper U it requires a*z <=(U-63/128)/(63/64)-e_min. INTERIOR uses e_min
for lower and e_max for upper instead. NOMINAL ignores e, as B9 did. Here
a=cue/4. Add the full coordinate box; unused coordinates may be eliminated
only because no row mentions them, and restored to their old values.

## Exact solver and independently checked evidence

Implement a small pure-Python Fraction Phase-I simplex. Shift used variables
x=z-z_min >=0, include each upper box row, normalize negative right sides,
introduce original slacks and artificial variables as needed, and minimize
sum artificials. Initial basis is slack for nonnegative RHS, artificial for
negative RHS. Bland smallest-index negative reduced-cost entering variable;
minimum nonnegative ratio leaving, smallest basis-variable index breaks ties.
Track exact row operations to recover dual multipliers. Max1000 pivots per
system, rational numerator/denominator max8192 bits. Limits return UNRESOLVED,
not infeasible. No dependency install, floating LP, presolve heuristic or new
solver version; fixed single process. No Phase-II objective or slack tuning.

For feasible LPs, save rational primal and check EVERY original linear row and
box exactly outside the simplex. Map once to integer coordinates by globally
nearest exact z(k), smaller integer on ties including plateaus, retaining unused
old coordinates. Reevaluate the resulting integer vector using ORIGINAL
nonlinear cutoff means and ORIGINAL strict B9 admission; serialize all per-atom
target/protection checks. A valid INTEGER witness establishes feasibility of
this specific write. LP feasibility alone or failed rounding does not.

For infeasible shifted Ax<=b,x>=0, save lambda and independently check
lambda>=0, lambda*A>=0, lambda*b<0, all rational. Equivalently lower-box
multipliers lambda*A complete a zero-normal Farkas certificate. The checker
reconstructs the system from authenticated state, not solver-supplied rows.
Only a verified OUTER certificate excludes all original admissible integer
states. NOMINAL or INTERIOR certificates exclude only those auxiliary systems.
Failed certificates are an instrument failure, never an impossibility result.

Per-state conclusion: original integer witness => FEASIBLE_WITNESS;
verified OUTER contradiction => INFEASIBLE_CERTIFICATE; otherwise UNRESOLVED.
Both appearing is a fatal contradiction. Nominal LP feasibility/infeasibility
and quantized feasibility are separately reported, never conflated. A feasible
nominal rational point diagnoses incomplete B9 linear convergence for this
state, not adequate discrete training. Saved B9 residuals are context only.

## Verification, custody and bounds

One registered toy command includes planted LP feasible/infeasible/degenerate
and hostile-certificate tests, exact-response/inverse/strict-boundary tests,
domain validation and12 diagnostic systems. Freeze test census with source.
Independent FATAL-capable source/results SOFTWARE Review and distinct Decision;
at most one adjudicated correction/recheck. Reviewer and adjudicator lease BOTH
report scope and native object namespace. Accepting numeric development evidence
is not a new Lean theorem, full formal certificate registry entry or replication.

Exact Python3.12.11; inherited NumPy2.2.6 only for old imported support. Native
900s command, driver780s soft bound,5GiB free-disk floor,16MiB streams and16MiB
new artifacts. Bounds checked per pivot/system; preserve partial rows/failure
manifest. All source/input pins before imports. No overwrite/retry, old-run
rerun, threshold amendment, fullCI, Lean/model/tapes/endpoint sampling/primitive
training, network, dependency installation, cache or deletion. No Foundation,
registry, architecture or hypothesis-state change. No physical, transformer,
general capacity, continual-learning, superiority or infinite-learning claim.
Any follow-up learner/geometry/trajectory change needs separate prospective scope.

Discovery: B9 source/accepted Review and Decision, current LMHYP-0043, B7 cue
geometry, relevant backlog/all-ref audit references. No fresh exhaustive
dangling-ref inventory claimed. Initial B9 metadata refusal and B8 custody scar
remain untouched. A negative or unresolved feasibility check is a useful outcome.
