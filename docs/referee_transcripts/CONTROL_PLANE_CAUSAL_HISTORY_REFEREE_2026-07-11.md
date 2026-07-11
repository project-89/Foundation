# Control Plane Causal-History Referee — 2026-07-11

**Reviewed commit:** `424d67c7e884db6f53afb80afac476457f9b9a75`

**Verdict:** **FATAL. Do not integrate the reviewed commit unchanged.**

**Exact scope:** independent correctness review of only the causal
event-selection logic added to `foundationctl` and its focused unit/integration
tests. This review does not adjudicate the wider Foundation control plane,
Living Mind science, Lean formalization, packet contents, or any experiment.
The reviewer changed no source, test, packet, event, or generated file.

## F1 — concurrent review frontiers can select PASS by self-reported time

`latest_git_introduced_event` correctly removes review introductions dominated
by a later causal descendant. It then collects every maximal review on the Git
frontier and returns `max((at, id))`. That is safe for multiple events introduced
in one commit, where `(at, id)` is the declared deterministic within-transaction
order. It is not a causal order between events introduced by incomparable
commits.

Consequently, two branches may independently introduce conflicting reviews,
merge, and allow a PASS to defeat a concurrent FATAL merely by carrying the
larger user-provided `at` value or ID. A direct probe with incomparable
introduction commits, a FATAL dated `2000-01-01`, and a PASS dated `2099-01-01`
returned `pass`. Both the historical and live selectors delegate to this
function, so a post-merge transition can inherit the unsafe choice.

This violates the required fail-conservative behavior. An incomparable maximal
frontier must have no implicit winner. The command should reject the ambiguity
and require a new causally later review/resolution introduced after the merge
(or another explicit policy whose safety is machine-checked). A test must cover
conflicting PASS/FATAL events on separate branches followed by a merge.

## F2 — the event-introduction cache is not bound to a Git snapshot

`event_path_intro_commit` is an unbounded `lru_cache` keyed only by path text,
but its query is `git log ... -- <path>` against implicit current `HEAD`.
Reachability is mutable even though commits are immutable. No cache invalidation
or pinned-history argument is present.

The reviewer reproduced this in one Python process: with `HEAD` before event
introduction, lookup returned `None`; after moving `HEAD` to the reviewed commit,
the cached lookup still returned `None`; after `cache_clear()`, it returned the
actual introduction commit
`324538a8c8e9d1e50f0956f6ef280b1684504765`. A command that observes concurrent
HEAD movement can therefore combine stale introduction data with a fresh HEAD
used by the stale-candidate check and persistence path.

The selector must operate against one explicit, pinned Git snapshot (and recheck
that snapshot before persistence), or include that snapshot in the cache key and
invalidate on any repository-state change. A focused regression must exercise
two lookups across a reachable-history change in one process.

## Cases closed by this review

The following ordinary linear-history cases behaved correctly:

- later reviews did not retroactively rewrite an earlier transition;
- a review outside a transition's causal past was rejected;
- Git introduction order overrode misleading event date strings;
- a later committed, backdated FATAL dominated an older, future-dated PASS;
- an uncommitted review created by the active session was selected for its
  pending transition;
- same-commit ordering by `(at, id)` was deterministic and bounded before the
  transition;
- stale reviewed candidates remained blocked; and
- untracked, dirty, mode-drifted, absent-from-commit, and hash-mismatched referee
  reports remained blocked by the committed-report checks.

Those successes do not close F1 or F2.

## Verification performed

- `python3 -m unittest -v` on the five new focused causal-selection unit tests:
  **5/5 PASS**.
- `python3 -m unittest -v` on the two new causal integration tests plus committed
  report, reviewed-blob, and second-round bypass suites: **5/5 PASS** in
  `119.576s`.
- `./foundationctl check --strict`: **PASS** (`26` claims, `9` packets, `74`
  events, `18` organs, `180` Lean nodes).
- Independent concurrent-frontier probe: **unsafe result reproduced**,
  `concurrent_selected=pass`.
- Independent same-process cache probe: **stale result reproduced**,
  `after_reachable_cached=None` while a cleared lookup returned
  `324538a8c8e9d1e50f0956f6ef280b1684504765`.

The existing green tests establish the intended linear paths, but they omit the
two state-space boundaries where causal selection still leaks.
