# Cue-association V1.4 — symmetric comparator-floor amendment

Architecture assignment: unassigned. Source preparation only; no scientific
execution, result, capability credit, or registration is claimed here.

The user authorized this narrowly versioned correction on 2026-09-04 after the
independent V1.3 source review found identical perfect/tiny-error arms earning
positive learned advantage. Preserve that FATAL and all historical results.

## Frozen semantic delta

For each paired learned error L and comparison error C, both finite and
nonnegative, define epsilon = 1e-15 and:

    advantage(L, C) = 1 - max(L, epsilon) / max(C, epsilon)

Apply this rule to both learned-no-cue and untrained comparisons, and to the
same transport summaries of non-oracle arms. The median of paired advantages,
not a ratio of aggregate errors, must still be at least 0.30 separately for
each required comparator. No positive tolerance is added to this threshold.
Every existing fidelity, absolute error, release, wrong-cue, prefix/cohort
aggregation and eleven-token terminal rule is unchanged. Oracle adjudication
is the exact V1.3 absolute rule; its old relative number stays diagnostic only.

Equal errors score zero at every magnitude. Two errors at or below epsilon
score zero regardless of their ordering. A regression cannot score positive.
When both errors exceed epsilon the formula is the old formula. A learned
error below epsilon is conservatively represented by epsilon, so comparisons
cannot gain from unresolved digits. This floor is a frozen numerical scoring
convention inherited from the prior instrument, NOT a proven physical error
bound or an empirically calibrated resolution. No data fit or tuning chooses it.

## Unchanged experiment and explicit limitations

The exact V1.2 carrier, integration, trainer and pulse/release dynamics are
reused, including literal complex NLMS; this is not an EP-learning experiment.
The exact V1.3 absolute oracle correction is reused. No scheduler, native clock,
new address-learning claim, different strongest null, or new A/restart/B test
is introduced. Learned-no-cue retains the target-bearing initial source state
and the learned association; it removes sustained cue drive. Success would
show incremental cue benefit in that initialization, not arbitrary recall from
an information-free initial state or a complete continually learning mind.

All arms have zero hyperparameter/operating-point search, no held-out selection,
no best-seed selection, no retries, and no pooling rescue. Four new textual
seed tokens 2026090501–2026090504 use the V1.4 namespace. They must not be
converted, sampled, or run before separate executor custody. V1.2 observations
and the unused V1.3 cohort cannot count as V1.4 support.

## Qualification and custody

Before a scientific run, independent review must attack zero/tiny ties, both
directions of the resolution boundary, true gains, regressions, median pairing,
mandatory null presence, release and terminal propagation, malformed inputs,
validator independence, source identity and unchanged dynamics. Tests are pure
receipt arithmetic: no RNG, seed conversion, learner or trajectory execution.

This amendment is frozen in a separate commit before implementation. The
successor needs its own source inventory, runner/validator identity and exact
preregistration. Source qualification does not depend on the protocol remaining
unregistered forever: activation is a later separately reviewed authority act.
No registration, launch, publisher activation, approval or result is invented
by this document. One governed run is permitted only after all existing gates
and clean-main prerequisites are actually satisfied.
