# Independent adjudication: LMFORMAL_NPD_PROGRESS_V1 (LMHYP-0031 instrument, formal, max_rung 0)

Role: fresh-lm-core-evidence-adjudicator. Read-only against /Users/parzival/workspace/foundation-review-npdp
(clean, 9f0d2a02, branch claude/review-npdp) except the two output files below.

## Evidence checked

- `experiments/lm_core/formalization/npd_progress/research_manifest_npd_progress.json` — claim_id
  `lmhyp-0031-npd-progress-v1`, max_rung 0, claim statement, and NOT-granted list read verbatim.
- `experiments/lm_core/formalization/npd_progress/artifacts/registered/formal_check.json` — `verdict:
  FORMAL_CHECK_PASS`; build returncode 0; `axioms.all_blessed: true`, 10 theorems; module
  `source_sha256 = ece177f4eb0db26a73d7bd2157e14deadfd26177bb2b8315896a156b67251aef`, 8505 bytes; all four
  hostile mutations (S1-S4) `failed_as_required: true`.
- `Foundation/Rung0_Substrate/NestedDepthProgress.lean` (read in full) and `Foundation/Rung0_Substrate/NestedDepth.lean`
  (read in full, for the `npd` it builds on). Independently re-hashed the source file on disk:
  `sha256sum` gives `ece177f4eb0db26a73d7bd2157e14deadfd26177bb2b8315896a156b67251aef`, `wc -c` gives 8505 —
  matches the manifest claim and `formal_check.json` exactly, byte-for-byte.
- `grep` for `sorry|admit|native_decide|sorryAx|implemented_by|extern|axiom|opaque|unsafe|partial` over both
  Lean files: only hits are the words "no sorry" inside honesty-status comments — no actual proof escape.
- Program/WorkSpec/Candidate for work `lmw2-8ac6a0b4e8120aa35a5a8338eecb6f95`: candidate
  `5966cef3...9401f19a.json` (producer `codex-retention-builder-v1-4`, work_spec_sha256
  `4ca789a5...4e5d0c`, content_inventory listing `formal_check.json` and the operational receipt with git
  blob ids), review `bf420fd3...54c2505.json`.
- Review: `.../v2_receipts/lmw2-8ac6a0b4e8120aa35a5a8338eecb6f95/LMFORMAL_NPDP_REVIEW.md` and
  `LMFORMAL_NPDP_REVIEW_FIELDS.json` — verdict PASS, 7 attacks resisted, 3 P3 punches, no P1/P2.
- `experiments/lm_core/hypotheses/LMHYP-0031.json` — confirms `claim_ceiling.max_rung: 0` and that this is
  registered as an `instrument`-relation link (empirical hypothesis about capacity is separate and NOT
  what this claim is about).
- `experiments/lm_core/meter_v2/PREREG.md` §1 and §3 (read directly, line ranges located via grep):
  §1 (lines 6-19) names two "instrument defects" in prose, cites `NestedDepthProgress.lean` as the kernel
  witness for the first (level that doesn't reduce still counts as depth; two-cliques-vs-two-nodes example).
  §3 (lines 46-77) states `NPD_ms = the number of plateaus with 2 <= c < n ...` and "The c < n guard counts
  only genuine coarsening, the rule `npdProgress` formalizes" — an explicit, correctly-scoped claim that only
  the combinatorial guard is formalized, not NPD_ms's geometry.
- `experiments/lm_core/nursery_gate_v0/v03/canon_metrics.py` (the canon instrument cited by the manifest):
  independently grepped and read lines 380-490. Confirmed line 453 `npd = level + 1` sits inside the
  `if n_clusters >= 2 and pas >= tau_PAS:` block (line 452), which executes *before* the no-reduction break
  at line 484 (`if n_clusters == current_n:`) — i.e. the canon recursion's control-flow shape (count-then-
  maybe-break) is exactly what `NestedDepth.npd`/`NestedDepthProgress` structurally mirrors, and the PAS gate
  (`pas >= tau_PAS`) is a separate, undisputed condition on top of it.
- `experiments/lm_core/meter_v2/meter_v2.py` line 80: `if 2 <= c < n:` — independently confirms the guard
  PREREG §3 attributes to `npdProgress`.

## (1) Does the evidence establish the claim exactly as stated?

Yes, checked term-by-term against the source:

- **Decomposition** `npd = npdProgress + shatterEnd`: theorem `npd_eq_npdProgress_add_shatterEnd`, proved by
  strong induction on `n`, case-splitting exactly on the same three branches as `NestedDepth.npd`
  (`comp n < 2`; `2 <= comp n, comp n = n`; `2 <= comp n, comp n < n`). Matches the claim's "decomposition ...
  into a progress-only depth plus a 0/1 terminal non-progressing count."
- **`shatterEnd` is 0/1**: `shatterEnd_le_one` proves `shatterEnd comp n <= 1`; by construction it is 0 when
  the descent never shatters and 1 when it terminates on a non-coarsening split. Matches "0/1 terminal count."
- **Bounds**: `npdProgress_le_npd` (`npdProgress <= npd`) and `npd_le_npdProgress_add_one`
  (`npd <= npdProgress + 1`, using `shatterEnd_le_one`) together give exactly `npdProgress <= npd <=
  npdProgress + 1` as claimed.
- **Non-coarsening level reads canon depth 1 / progress depth 0**: `npd_eq_one_of_shatter` (`2 <= comp n`,
  `comp n = n` |- `npd comp n = 1`) and `npdProgress_eq_zero_of_shatter` (`comp n = n` |- `npdProgress comp n
  = 0`). Matches verbatim.
- **Two-cliques / two-nodes witnesses**: `twoCliques 12 = 2` (two 6-clique super-nodes), `twoCliques 2 = 2`
  (those two super-nodes don't further merge — comp 2 = 2, a shatter); `npd_twoCliques: npd twoCliques 12 =
  2`, `npdProgress_twoCliques: npdProgress twoCliques 12 = 1`. `twoNodes n = n`; `npd_twoNodes: npd twoNodes 2
  = 1`, `npdProgress_twoNodes: npdProgress twoNodes 2 = 0`. Matches "two cliques whose super-nodes do not
  merge: canon 2, progress 1; two single nodes: canon 1, progress 0" exactly.
- **Source binding**: sha256 and byte count independently reproduced from the file on disk, matching both the
  manifest claim text and `formal_check.json`'s `modules.NestedDepthProgress` entry exactly.
- **Axiom basis**: `formal_check.json.axioms.all_blessed = true`; the only axioms used across all 10 theorems
  are `propext` and `Quot.sound`, both inside the blessed three (`propext`, `Classical.choice`,
  `Quot.sound`) per the registered allowlist the review cites. No `sorry`/escape hatches found by independent
  grep.
- **Hostile mutations**: all four (S1-S4) registered as `failed_as_required: true` in `formal_check.json`; the
  review independently re-elaborated three of them and reproduced the exact failure location for one,
  confirming the mutations are genuinely false (not vacuously/accidentally failing) rather than artifacts of a
  broken build.
- **Custody**: candidate object's `content_inventory`, commit-chain fields, and `work_spec_sha256` line up
  with the review's independent re-hash and `git show` walk (`2221f995 -> de91622e -> a74dbad5 -> ba18b703`);
  nothing in the files I read contradicts this chain.

Every clause of the registered claim statement is backed by an actually-proved theorem in the exact-hash
source, with a PASS software review that attacked custody, axioms, mutation genuineness, statement fidelity,
vacuity, cross-document consistency, and scope-overclaim and found no P1/P2 issues. The claim is established
exactly as stated, at the registered max_rung 0 ceiling.

## (2) Do the P3 punches narrow anything?

No. Checked both specifically:

- **"Defect" framing (P3-1)**: the word "defect" does **not** appear in the registered claim statement
  (`research_manifest_npd_progress.json`'s `claim.statement`) or in the manifest's `question` field, which
  both describe the decomposition, bounds, shatter behavior and witnesses in purely structural/set-theoretic
  terms ("decomposes as...", "counts a level only if...", "a non-coarsening level reads..."). "Defect" is
  prose that appears in the Lean file's own header/docstring and in `PREREG.md` §1 ("Two instrument defects
  explain the first and second gaps..."), i.e. outside the object-level claim being adjudicated here. Whether
  the canon behavior is properly called a "defect" is a design-judgment question about `NestedDepth.npd`'s
  suitability as an instrument; it has no bearing on whether `NestedDepthProgress.lean` actually proves the
  decomposition/bounds/witnesses it is registered for. Does not narrow the claim.
- **Omitted PAS gate (part of P3-1)**: the claim's own NOT-granted list already explicitly excludes "the PAS
  gate" and "the multiscale NPD_ms instrument." Independently confirmed against `canon_metrics.py:452-453`
  and `:484-486` and `meter_v2.py:80`/PREREG §3: the PAS-gated acceptance (`pas >= tau_PAS`) is a materially
  different, separate condition from the structural coarsening guard (`2 <= comp n < n`) that
  `npdProgress`/`npd` formalize. Since the claim already disclaims the PAS gate, its omission from this file's
  own header (as opposed to `NestedDepth.lean`'s fuller header, which does state it) is a documentation
  completeness gap, not a scope violation or an overclaim — it doesn't narrow what is granted because the
  PAS gate was never granted here.
- **P3-2 (LMHYP-0031.json bookkeeping lag)** and **P3-3 (work_spec hash-before-embed convention)**: both are
  administrative/documentation observations unrelated to the mathematical content of the claim; neither
  affects the truth or scope of what was proved.

All three punches are correctly rated P3 (informational) by the review; none is grounds for narrowing the
grant.

## (3) Disposition

**Grant**, at the registered ceiling only (max_rung 0, Layer B combinatorial recursion over the
component-count function). The evidence — exact-hash source binding, the ten proved theorems matching every
clause of the claim statement term-by-term, a blessed-only axiom basis with no proof escapes, four genuinely
false hostile mutations all correctly failing, and an independent PASS software review whose only findings are
three non-narrowing P3 punches — fully supports the claim exactly as registered, no further and no less.

## Granted

- The decomposition `npd = npdProgress + shatterEnd` (`npd_eq_npdProgress_add_shatterEnd`).
- `shatterEnd` is a genuine 0/1 terminal count (`shatterEnd_le_one`).
- The bounds `npdProgress <= npd <= npdProgress + 1` (`npdProgress_le_npd`, `npd_le_npdProgress_add_one`).
- A non-coarsening level reads canon depth 1, progress depth 0 (`npd_eq_one_of_shatter`,
  `npdProgress_eq_zero_of_shatter`).
- The two-cliques / two-nodes representation witnesses: canon 2 / progress 1 for two cliques whose
  super-nodes do not merge; canon 1 / progress 0 for two single nodes (`npd_twoCliques`,
  `npdProgress_twoCliques`, `npd_twoNodes`, `npdProgress_twoNodes`).
- Every theorem's axiom basis within the blessed three, and all four registered hostile mutations failing to
  elaborate, at exact source sha256 `ece177f4eb0db26a73d7bd2157e14deadfd26177bb2b8315896a156b67251aef`
  (8505 bytes), under the pinned Lean toolchain.
- This is Layer B (the combinatorial recursion over the component-count function) only.

## NOT granted (manifest's list, carried forward verbatim)

- No claim about the geometric coarsening operator.
- No claim about the PAS gate.
- No claim about the multiscale NPD_ms instrument (its geometry is not formalised, only its `2 <= c < n`
  guard is noted in PREREG §3 as the same guard `npdProgress` formalizes at the combinatorial level).
- No claim about capacity (LMHYP-0031's actual statement, which concerns robust shared-carrier association
  capacity — this instrument work is linked to LMHYP-0031 only as `instrument_only`/`instrument`, not as
  capacity evidence).
- No empirical validation.
- No capability credit.
- No claim that "defect" is anything more than a design-judgment characterization made in prose outside the
  registered claim (P3-1) — the registered claim itself is scope-neutral on this point.

## Follow-ups (non-blocking, informational)

- Update `experiments/lm_core/hypotheses/LMHYP-0031.json`'s `links.evidence`/`links.lean_declarations` to
  reference this candidate/work (P3-2) so the hypothesis record and this instrument work are cross-linked;
  currently a bookkeeping lag, not a false claim.
- Consider restating the PAS-gate nuance directly in `NestedDepthProgress.lean`'s own header (it is currently
  only in `NestedDepth.lean`'s header) so a reader of this file alone sees the caveat without needing the
  sibling file (P3-1).
- No action needed on P3-3 (hash-before-embed convention in the work_spec file) beyond the review's note that
  it is expected behavior, not corruption.
