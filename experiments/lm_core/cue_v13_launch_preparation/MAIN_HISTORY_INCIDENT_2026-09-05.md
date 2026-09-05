# Cue V1.4 integration history incident — launch stopped

## State and responsibility

The coordinating agent introduced this error. It is not an experimental result
or a defect in the concurrent IL01 work. No scientific cohort, seed conversion,
training, trajectory, synthetic assay, or scientific execution has occurred.

Canonical main is clean at `6ca08cb2970cb1a606e1e9b1389ea058ba4cbbba`, but its
Living Mind object projection fails closed on deletion/re-add history for:

`program/living_mind/work_objects/lmw2-dc228d10fa9a8160ae0bf77f30be1c19/work_spec/510cd480db7b108243459805079e19da9958f47f2d0109cd6000a50cd9e3b691.json`

The file's current bytes are identical to its original published bytes. The
problem is immutable-object Git ancestry, not missing data or changed science.

## Exact sequence

- Main advanced independently from `cb3258213d1b9b58c478e6f1759186d407d7f3ef`
  to `40693dbb467a610ba0115af0cfc0839eff39f438` during cue registration.
- Cue registration was preserved at `0f02b971a3b7430d720edc6d5d97edf744e2d43f`.
- Merge `d85814f6fd8ff2324f1da9500a1d15261750db1a` lawfully retained both original
  registrations. Its tree is `5ec44ed8175c3f1f47ec308c61c284ae6eb099b2`.
- The coordinator's integrator lease omitted the two imported IL01 paths;
  native handoff correctly refused the out-of-scope change.
- The coordinator mistakenly reverted that merge in
  `a9e3edae4c46bbe9c279771b4134ae7e48e7e283`, closed the original lease, opened a
  correctly scoped lease, and reapplied the merge via `bd074cc1`.
- Generated settlement and `foundationctl check --strict` passed, but this
  check did not catch the immutable-object history violation. The coordinator
  then fast-forwarded main to `6ca08cb2`.
- `researchctl withdraw` failed at native Work projection with the exact
  deletion/re-add error. Withdrawal did NOT succeed. No run was dispatched.

## Independent assessment

The distinct adjudicator independently confirmed that both single-path and
batched introduction validation in `command_center/work_objects.py` reject any
HEAD-ancestral deletion. Equal restored bytes do not cure it. No later ordinary
commit can remove an ancestor; scientific publication recovery is inapplicable.
Do not weaken the validator, fabricate a Decision, or merge the bad chain back.

Read-only checks found no immutable-object deletion in `d85814f6` ancestry. That
commit contains both original registrations and includes original main
`40693dbb`. Current main differs from `d85814f6` only in three generated views
and two coordinator handoff events. No user source or experimental results
would be lost by an appropriately validated history recovery.

## Required explicit recovery authorization

Before changing main history, obtain approval to preserve the complete bad tip
under a permanent incident reference, prepare and validate a recovery descendant
of `d85814f6`, and perform one exact-old-value-guarded non-fast-forward main
replacement. Recheck live main and concurrent sessions first. If main has
advanced, stop and reassess its additional work. Preserve this incident outside
the faulty ancestry; do not cherry-pick handoff events that bind bad commits.
No history restoration or remote push has been performed.

## Separate pending publisher correction

The required independent scientific software audit found another real issue:
frozen V1.4 preregistration status is `source-only-unregistered`, whereas the
inherited publisher expected `source-donor-frozen`. The audit stopped launch
before any experiment. The original activation reviewer acknowledged missing it.

Exact two-file correction donor: `3af0b45b791275e98fc3acf49fa0e5f0cc34bac3`.
It version-binds the status, preserves all old statuses, and adds a regression
through the real prereg predicate. Frozen scientific source is unchanged.
The six-test registered qualification has NOT run. Repair manifest preview was
admissible for `lmw2-ded77c11a4362f569078aec7b9acb334`; actual registration has NOT
been attempted. Do not misreport this as tested or activated.

After recovery: qualify/review/adjudicate this repair, register a scientific
successor with its actual COMPLETE dependency, operationally withdraw unrun
`lmw2-6b200cac01ac94065a0508fe8356c8b9`, then use the native readiness Candidate,
contract/prereg/software Reviews, one separate-executor run, result publication,
independent result Review and Decision. No metric, seed, or terminal tuning.
