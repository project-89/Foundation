# Owner integration verification

This records owner preparation, not the independent integration verdict or
the single-use full release gate. No closed authoring driver was reopened.

The wrapper and bounded integration contract were committed before building
at 83939b6b8d01abc51bb494a0671e31231e5544df. Wrapper SHA256 is
b2359301f9d301cf2f486ee1050b23f74399da88b6a8b9f9859d6368ea61e1a8.
All five proof owners match the source-review commit exactly. The unchanged
Foundation.lean SHA256 is
bc0751ad84aa9389d6b069afb7253b9fb7a678d2aac61188b9c21d6a27574f92.

The existing isolated .lake passed the official offline dependency-cache
verification: 8113 artifacts, 8492 targets up to date, key
foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9.
No dependency acquisition, Mathlib source rebuild or additional owner cache
copy was performed. The release controller must independently clone and
authenticate its own private positive and hostile caches.

`lake --no-cache build Foundation` returned exit 0 (8715 jobs). It compiled
all three new owners, the updated registration wrapper and Foundation.
Historical modules replayed their existing warnings and printed declarations;
the new owner/wrapper builds reported no new warnings. This is integrated
compilation, not another run of the frozen authoring budget.

The unchanged exact-custody compatibility corpus passed: the pinned certificate
Python ran `-B -m unittest discover -s experiments/lm_core/tests -p
'test_*opaque*.py'`: 77 tests, 1.605 seconds, no failures/errors/skips.
No CI controller, acceptance predicate, test, opaque manifest, proof owner,
top-level umbrella, scientific WorkSpec or capability record changed.

`lake env lean --run Tools/GenViews.lean` returned exit 0: 544 registered
nodes, every proven node within the axiom allowlist, no sorry and no cross-rung
leak. This adds exactly five nodes to the previous 539-node registry. The
generator replayed its existing String.trim deprecation warning. The generated
registry is compiler output, not a hand-written status change.

Readiness, the independent integration review and the single-use positive/
negative/rung-negative release gate remain separate from these owner checks.
Their outcomes must be taken from their exact machine receipts; these owner
results do not authorize a main cutover by themselves.
