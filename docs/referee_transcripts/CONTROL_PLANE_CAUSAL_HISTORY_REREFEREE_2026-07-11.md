# Control Plane Causal-History Rereferee — 2026-07-11

**Reviewed repair commit:** `4682307bf203899304ae7e07c68bfcf39b488127`

**Locally cherry-picked candidate:** `3a81554c2de5aa430a3efdba0a1cf33521c0f6b0`

**Prior FATAL:**
`docs/referee_transcripts/CONTROL_PLANE_CAUSAL_HISTORY_REFEREE_2026-07-11.md`

**Verdict:** **PASS for the exact causal event-selection repair scope.**

**Exact scope:** independent rereview of the F1 concurrent-review-frontier and
F2 revision-stale event-introduction-cache repairs in `foundationctl`, together
with their focused unit and integration tests. This verdict does not adjudicate
the wider Foundation control plane, Living Mind science, Lean formalization,
packet contents, generated views, or experiments. The reviewer did not edit
source, tests, packets, events, or generated files.

## F1 closure — incomparable review tips resolve conservatively

The selector now performs three distinct operations in the correct order:

1. discard introduction commits dominated by causal descendants;
2. resolve the local sequence inside each remaining introduction commit by the
   declared same-commit `(at, id)` order; and
3. across incomparable maximal commits, choose the most blocking verdict
   (`FATAL`, then `PASS-WITH-PUNCHES`, then `PASS`) before using `(at, id)` only
   to break equal-severity ties.

Thus a future-dated concurrent PASS can no longer defeat a backdated concurrent
FATAL. The real merge integration fixture creates the reviews on separate Git
branches, merges them, verifies that the old packet history is unchanged and
strictly valid, and confirms that live promotion is blocked because the latest
applicable review is FATAL.

Branch-local history also remains local: the concurrent FATAL is unavailable to
a transition introduced solely on the PASS branch because it is not in that
transition's causal past. A causally later review after a merge can still resolve
the frontier normally.

**F1 is closed.**

## F2 closure — event-introduction caching is revision-scoped

The cached function is now `event_path_intro_commit_at(path, revision)`, and its
Git query names that explicit revision. The current-HEAD wrapper resolves HEAD
on every call, so a changed reachable revision produces a different cache key
instead of reusing an earlier `None` or introduction result.

The focused mock regression passed. An independent real-Git probe in one Python
process also moved HEAD from before an event existed to the repaired candidate:
the first lookup returned `None`, while the second returned
`324538a8c8e9d1e50f0956f6ef280b1684504765` without clearing the cache.

**F2 is closed.**

## Regression checks

The following neighboring invariants remained intact:

- later reviews do not rewrite earlier transitions;
- unavailable reviews cannot justify historical transitions;
- Git introduction order dominates misleading date strings on linear history;
- a later committed backdated FATAL dominates an older future-dated PASS;
- a review created by the active session is selected for its pending
  transition;
- same-commit ordering remains deterministic and bounded;
- stale reviewed candidates remain blocked; and
- referee reports must remain exact committed blobs, including content and mode
  checks.

## Verification performed

- Seven focused causal-selection unit tests: **7/7 PASS** in `4.146s`.
- Six focused integration tests covering linear history, live backdated FATAL,
  real concurrent merge, committed report identity, reviewed-blob identity, and
  prior bypass regressions: **6/6 PASS** in `137.662s`.
- `./foundationctl check --strict`: **PASS** (`26` claims, `9` packets, `74`
  events, `18` organs, `180` Lean nodes).
- Broad `tests.test_foundationctl` sweep: **25/26 PASS**. The sole failure is the
  pre-existing generated-view count drift: committed
  `generated/program_status.md` says `55` durable events while the current
  registry renders `74`. The repair changes neither generated views nor program
  events; the same `55` count is present at the reviewed parent commit. This is
  outside the exact causal repair scope and does not weaken this PASS, but the
  integrator should render generated views before final full-suite integration.

The two causal leaks named by the prior FATAL have teeth marks over them now:
closed by code, exercised by tests, and independently reproduced on real Git
history.
