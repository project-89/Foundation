# ROOTS AND REPORTING CONFORMANCE — PREREGISTRATION v1.0 (2026-08-03)

**Packet** `OPS-ROOTS-REPORT-CONFORMANCE` · **claim** `OPS-CONTROL-INTEGRITY` · **author** `claude-fable`
(session `20260803T174703Z-claude-fable-b494f9e4`) · **base** `2a9ba9aa0b8bab129d5787a4dcabd3987c741fdc`
(tree `3e53d5ba4c9b00f8a5d5e6b049daf8d834248d77`).

**This document is the FREEZE CANDIDATE. It is design only.** No resolver, no CI wiring, no test
implementation is authored under it. Those begin only after a fresh contract referee reviews this
frozen design. **Operations evidence only: no physics, semantic, empirical, theorem, Living Mind
capability, or architecture-rung credit is sought or granted.** `LM-CURVATURE-ADDRESS` is not opened
here.

## 1. The defect this exists to make unrepresentable

One failure has now recurred five times in this program, each time in a new costume: **a partial view
promoted to a total one.** A truncating slice index (`KEEP_BASINS = 8`) became "the landscape has
eight basins." A search-seed axis became "a different substrate." A labelled Method-A intermediate
was published as "the catalogue." A grep confined to one Git root became "this theorem was
fabricated" — an accusation, published (scar `10049c3f`, counter-erratum `86836700`). And the first
draft registry written to prevent exactly that (`ef714ac`, parked) declared a vendor manifest path it
had verified against **the author's own checkout** rather than the canonical ref the registry itself
declared.

The lesson that survives all five: **"be more careful" has never worked, and every time a judgment was
converted into a mechanical check at the point of use, that class of error stopped.** So this packet
does not add discipline. It adds types and receipts.

## 2. Operating law (frozen)

> Exploration may happen anywhere. A scientific decision happens in FOUNDATION. Runtime truth crosses
> into FOUNDATION only by receipt.

`FOUNDATION` is the **court**, `WAYFARING` the **mine**, the Rust engine the **engine room**.

## 3. Frozen artifact 1 — the registry model (`program/repositories.json` + schema)

**Identity is the root commit, never a path.** A repository is identified by its initial commit —
host-independent, immutable, and the only value a resolver may use to answer "is this checkout that
root?" Local paths are supplied at resolution time from named environment variables and are
**unrepresentable in the registry**: `path_env` is constrained to `^[A-Z][A-Z0-9_]{2,63}$`, so any
value containing `/`, `\`, `~`, or `.` is rejected by construction.

**Roots versus components.** A directory that looks like an independent project but shares a parent's
Git common directory is a **component**, not a root. Modelling one as a root was a defect in the
parked draft. `COMPRESSION` and `LATTICE-ENGINE` are therefore components of `WAYFARING`
(`git rev-parse --git-common-dir` resolves to `WAYFARING/.git` for both), each carrying a
`verified_at` block proving its subpath is live **at the parent's canonical ref** — 1032 and 361
entries respectively at `WAYFARING@main`.

**Dead paths are invalid, and the known dead path is recorded as pending rather than erased.** The
`consumes` array is empty at v1.0. The real vendor seam — `COMPRESSION` embedding a byte-verified
frozen snapshot of `FOUNDATION@17b5540` — is **not declarable**, because its manifest resolves on a
development branch and not at `WAYFARING@main`. It is recorded under `pending_import` with the reason
stated, so the relationship is visible without being live. This is the parked draft's own defect,
repaired in the open.

**The hazard is named accurately.** The checkout at `WAYFARING/06_intelligence/coherence_lattice/foundation`
is **not a decoy repository** — it is FOUNDATION's *primary repository directory*, whose `.git` is the
common directory every sibling worktree shares. The hazard is that the branch checked out there is
routinely not `canonical_ref`. The schema field is `primary_checkout_hazard`, and the earlier
"decoy" framing is retired as inaccurate.

**Count truth is recorded because an earlier draft asserted its inverse.** Registered-node totals come
from the **generated/compiled registry pipeline**, whose outputs CI proves are a pure function of
their inputs. Source-text grepping is a smoke check that may disagree. The 2026-08-02 failure was
reading a non-canonical checkout, **not** reading a generated file.

## 4. Frozen artifact 2 — the search receipt (`program/schema/search_receipt.schema.json`)

A receipt binds: the registry (path + SHA-256 + version, so "all roots" is falsifiable); tool identity
and invocation digest; the query **as bytes** with its digest and matcher kind (a shell-mangled or
case-folded pattern is a different query); include/exclude path filters and the **ref domain**
(`canonical_ref_only` / `all_local_branches` / `all_refs_including_worktrees` — an absence at
canonical ref says nothing about branches); per-root root-commit, resolved ref/commit/tree, checkout
HEAD, ahead/behind, dirty flag and result count; roots **omitted**; roots **unavailable** with a typed
failure; exit status; and a conclusion.

**The central rule is structural, not advisory.** Two schema conditionals make a program-wide absence
claim *unreachable* unless every registry root was searched with zero omissions, zero unavailables,
and zero hits. **Demonstrated, not asserted:** the 2026-08-02 scar was replayed through this schema as
a receipt — one root searched, `FOUNDATION` omitted, program-wide absence asserted — and was
**rejected**; the same evidence re-scoped to `scope_limited_absence` is **accepted**; a complete-scope
receipt claiming absence despite three hits is **rejected**; a clean zero-hit complete-scope receipt
is **accepted**. Had this object existed, the accusation could not have been written.

## 5. Frozen contract 3 — the resolver (specified here, IMPLEMENTED LATER)

`foundationctl roots --check` and `search-roots` must, when built:

1. Derive repository identity from **Git common-directory facts** and the root commit — never from
   directory name, never from path shape.
2. Verify **every declared path at the declared canonical object** (`<ref>:<path>`), never against the
   caller's checkout or working tree.
3. Report ancestry and drift: resolved commit versus `canonical_ref`, ahead/behind, dirty state, and
   whether the observation pin is stale. **Drift is reported, never silently reconciled.**
4. **Fail closed** on: missing path env; path present but identity mismatched; ambiguous identity (two
   candidate checkouts, same root commit, divergent refs); dirty working tree where cleanliness is
   required; stale pin; and aliased scope (two registry entries resolving to one repository).
5. Be **strictly read-only**: it may not fetch, checkout, reset, gc, write refs, or mutate any Git
   state, and it must avoid the quarantined Git/ref/security-shaped command surface entirely. Reads
   are limited to plumbing that cannot mutate (`rev-parse`, `rev-list`, `ls-tree`, `cat-file`,
   `merge-base`, `grep <ref>`).

## 6. Frozen contract 4 — reporting conformance (specified here, IMPLEMENTED LATER)

**A structured verdict object is the source of truth; the human-readable report is generated from it.**
Every governed quoted number or verdict binds to an exact committed artifact by: repository-relative
path, **field selector (JSON Pointer)**, the selected bytes, a digest of those bytes, and the commit
and tree they were read at. The checker rejects prose quoting an intermediate or mismatched source as
a final result, and rejects any governed figure lacking a binding.

This is aimed at a defect already committed: a verdict document quoted
`method_a_union_INTERMEDIATE` as the catalogue when the contract defined the catalogue as A ∪ B
computed after Method B — in a runner that had been *specifically hardened* against that exact
confusion. The contracts bound the instrument; nothing bound the sentence. Under this contract the
sentence is generated from the bound object, so the error becomes **unrepresentable rather than
merely detectable**.

## 7. Frozen adversarial test matrix (specified here, IMPLEMENTED LATER)

Each row must be **rejected**, with valid controls preserved and passing:

| # | Attack | Must be rejected because |
|---|---|---|
| A1 | component edge naming a non-existent parent root | dangling identity |
| A2 | free-form / unknown status or role string | closed enums |
| A3 | host-absolute path in any registry field | `path_env` name pattern; `repo_relative_path` pattern |
| A4 | duplicate root or component ID | uniqueness constraint |
| A5 | path dead at canonical ref (live only in a checkout) | `verified_at` must resolve at the declared object |
| A6 | primary-checkout substitution (non-canonical branch answered as canonical) | resolver compares to `canonical_ref`, reports behind |
| A7 | partial-root negative claim escalated to program-wide | receipt schema conditional (**already demonstrated**) |
| A8 | quoted figure bound to a mismatched or intermediate field | reporting conformance binding |
| A9 | aliased scope: two entries, one repository | root-commit identity collision check |
| A10 | invalid ref name (`..`, `~`, trailing `/`, `.lock`) | `git_ref` pattern |

Controls that must continue to PASS: the v1.0 registry itself; a legitimate scope-limited absence; a
legitimate complete-scope absence; a correctly bound quoted figure.

## 8. Frozen scope fence

**In scope for this freeze:** the registry, its schema, the search-receipt schema, and this contract.
**Explicitly NOT authored under this freeze:** the resolver, the conformance checker, tests, CI
wiring, generated-view repair, and the stale node-count prose repair — all of which are specified
above and implemented only after the contract referee returns. **Never in scope for this packet:**
running science, touching semantic/N2 execution, probing host controls, granting any Living Mind or
architecture-rung credit, or opening `LM-CURVATURE-ADDRESS`.

## 9. Review gates

A **fresh contract referee** (`fresh-roots-contract-referee`) reviews this frozen design before any
implementation. A **distinct fresh software referee** (`fresh-roots-software-referee`) reviews the
exact built candidate and its failure paths before any execution or integration decision. Per
`AGENT.md §0.1`, a review that finds nothing is a failed review, and a referee that cannot return
FATAL must be re-prompted until it can.

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>
