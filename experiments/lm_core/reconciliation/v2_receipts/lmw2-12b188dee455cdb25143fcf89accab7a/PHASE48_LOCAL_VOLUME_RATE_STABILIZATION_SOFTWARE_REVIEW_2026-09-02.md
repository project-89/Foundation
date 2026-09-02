# Phase48 local-volume rate stabilization — independent software Review

Verdict: `PASS`

Review kind: `software`

Reviewer: `fresh-lm-core-software-referee` / `software_reviewer`

Reviewer session: `20260902T073752Z-fresh-lm-core-software-referee-a7487602`

Method: fresh FATAL-capable static review in an isolated successor worktree
rooted exactly at producer close commit
`c1485fdf3bf0a8fe8f595fc13bc1a874ee2928ef`. I inspected the complete Lean
source, theorem statements and proof bodies, the WorkSpec and Candidate, the
compact execution receipt, the three-commit producer lineage, and the claim
ceiling. I did not invoke Lean or Lake, rerun the registered command, edit the
source or Candidate, publish a Review object or Decision, create a review or
handoff event, commit, touch `main`, or grant scientific, capability,
integration, or architecture-rung credit.

## Exact target, independence, and lease

- Work: `lmw2-12b188dee455cdb25143fcf89accab7a`.
- Display: `LMFORMAL_LOCAL_VOLUME_RATE_STABILIZATION_001`.
- WorkSpec:
  `be2d4fddfd4a267a55d3cbcf90688ecb467c2d1ea865f7f1b49f78a9fe6793b3`.
- Candidate:
  `b28c1ecbe593dfde702505a09cb6fd2401cb4e5dff87b6a22d0d8216013871b1`.
- Candidate source commit/tree:
  `64cbc02be17926d9a376b0b1736815439b5bdb01` /
  `0d052e144c03968bcd2aa9489a98f2ebcddc3ab6`.
- Candidate-object publication commit:
  `acd7242b56b08b987d18ff9c22554bbf79013bae`.
- Producer close commit/tree:
  `c1485fdf3bf0a8fe8f595fc13bc1a874ee2928ef` /
  `16e482beaf90a8bd5b49559b7d0bda8942bda724`.
- Author: `codex-retention-sensitivity-v12-author`, session
  `20260902T065633Z-codex-retention-sensitivity-v12-author-584b1041`.
- Producer: `codex-retention-builder-v1-4`, session
  `20260902T071603Z-codex-retention-builder-v1-4-36a9f167`.

The reviewer is distinct from the author and producer. Before this report was
written, both canonical object checks passed. Projection was
`candidate_submitted`, next role `software_reviewer`, next action
`review_software`, sole blocker `missing_review:software`, merge state `clean`,
and Decision absent. The software-review budget reported `allowed=true`,
`used=0`, and `remaining=2`.

The fresh session is based on the exact producer close and has only three
leases: this one report path, this Work's `review` namespace, and
`program/events`. No source, Candidate, Decision, generated view, or main-branch
path is leased.

## Candidate and evidence custody

The lineage is linear and sole-parent:

1. `64cbc02b...` is the sole-parent child of clean main
   `0b1d981d9dc988d9886f1b58f44a5adb300877a0` and adds exactly the source and
   compact receipt;
2. `acd7242b...` is its sole-parent child and adds exactly the canonical
   Candidate object; and
3. `c1485fdf...` is its sole-parent child and adds exactly the producer handoff
   event.

Candidate inventory contains exactly these two payloads:

- source: mode `100644`, Git blob
  `096432aa80ec280e00171f31030dddf4a076d0e6`, SHA-256
  `03ce59cdbc6c427a74c818e70d79a9e49e18dc576c70e13a27d80c1407ce907f`,
  21,525 bytes, and 495 newline-terminated lines;
- compact receipt: mode `100644`, Git blob
  `3d1399b0f6d6a9a0a55d76b2a4d0410343f4ea93`, SHA-256
  `51595214bc5692a188e7f555a89d6f9623ab509f203f0ce5178e62634c1f6cac`,
  and 24,228 bytes.

The Candidate clean-main seal binds the same clean parent commit/tree as
authority and main, with an empty status digest. Source and receipt bytes in the
review tree independently reproduce the Candidate inventory. WorkSpec and
Candidate identities pass `lm-work-object-check`; no alternate generation or
payload can be substituted without breaking their content addresses.

The compact receipt binds the exact Work, WorkSpec, command, authority
commit/tree, producer, expected environment, and successful outcome. It records
one execution, exit code zero, stdout 7,992 bytes at SHA-256
`92a286ede2cd8254ed47fcca25b85a070d62c1132ebc00c5fc141aec08e07e83`,
and empty stderr at SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
The frozen command checks one explicit `lakefile.toml`, reconfiguration,
rehashing, and no-cache focused build target, followed by a 27-declaration
axiom audit. It admits only `Classical.choice`, `Quot.sound`, and `propext` and
rejects `sorryAx`. The successful receipt is evidence for that exact bounded
run; this static Review does not pretend to be a second execution.

## Source and semantic audit

The file imports only
`Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalSelectedStarTrace`.
Its 27 public declarations occur in the registered order: one `abbrev`, four
`def`, six `noncomputable def`, and sixteen `theorem`. A static whole-word scan
finds no `sorry`, `admit`, `axiom`, `opaque`, `unsafe`, or `native_decide`, and
there are no command directives, `set_option` directives, `NodeMeta`, or local
instances.

The exact, narrow positive surface is:

1. `localVolumeAddressedRawRate_positive` proves strict positivity for every
   explicit finite volume `m`, coupling field, phase, and addressed
   `(site,direction)` cyclic move.
2. `localVolumeAddressedRawRate_eq` gives its exact raw thermal formula,
   `phaseRatePrefactor * Real.exp (-(1/2) * energyIncrement)`, at that explicit
   address. `localDirectPhaseProposalRate_indexed_eq_addressed` recovers this
   scalar from the existing proposal wrapper only on an active diagonal state.
3. For exactly `initialCoupling m`, `zeroPhase m`, `leftBoundary m`, and forward
   direction `true`, the energy increment is `2*a` and the raw rate is exactly
   `phaseRatePrefactor * Real.exp (-a)`. Therefore
   `localVolumeLeftBoundaryForwardRawRate_stable` proves equality of this one
   scalar clock for every pair of finite volumes.
4. `canonicalInitial_directPhaseMarginal_succ_not_projective` proves, for each
   `m > 0`, that the canonical normalized direct **phase marginal** at diagonal
   volume/budget `m` differs from the prefix restriction of the diagonal
   volume/budget `m+1` marginal. The witness is a positive fresh-site forward
   jump that restricts to old-phase self mass, while the active smaller row has
   zero phase-self mass. The `m=1` versus `m=2` theorem is an exact regression.

This is internally coherent. The raw addressed rate contains neither history
nor budget nor row normalization. The projectivity obstruction deliberately
uses normalized direct rows and changes both physical volume and record budget.
The source's own header and terminal scope string expose both seams rather than
laundering one into the other.

## Hostile inflation checks

- General addressed positivity and the formula do not make the rate stable as
  the field, phase, site, direction, history, controller, or volume changes.
- The sole stable rate is the exact initial-coupling, zero-phase,
  left-boundary-forward scalar above. It proves no learned-field, statewise,
  arbitrary-site, or arbitrary-direction stability.
- An explicit addressed rate is not a selector theorem. No global selector is
  constructed, and no selector-locality or current-task compatibility result is
  proved.
- The negative theorem concerns only adjacent canonical diagonal
  **phase marginals**. It is neither full-joint nonprojectivity nor a theorem at
  fixed record budget, and it establishes no general projectivity result in
  either direction.
- No compatible generator, generator limit, transition-kernel family,
  projectively compatible PMF family, Harris construction, or Kolmogorov
  extension is defined or proved.
- A scalar raw rate and one phase-marginal obstruction provide no cadlag,
  Markov or strong-Markov, Feller, tightness, nonexplosion or uniform
  nonexplosion, cylinder-event or other convergence, infinite-volume existence,
  thermodynamic-limit, or learning-limit theorem.
- There is no NodeMeta, `Foundation.lean` umbrella edit, registry integration,
  empirical result, runtime/device claim, Living Mind capability, safety,
  integration, architecture-rung, or scientific credit.

## Claim-ceiling observations (not punches)

1. **Name-width observation:** “rate stabilization” is much wider than the theorem surface. Only one fixed boundary clock is volume-stable. This Review accepts the theorem, not the tempting title.
2. **Parameter-separation observation:** physical volume and record budget are separated only by `LocalVolumeBudgetState`; the nonprojectivity theorem returns to the diagonal family and increments both. It supplies no fixed-budget comparison.
3. **Execution-boundary observation:** the receipt seals repository, dependency, build-control, and cache-census identities, but does not attest Python, Git, Lake, or Lean executable bytes, individual `.olean` bytes, an arbitrary cache, or a hermetic fresh-source rebuild.

These are scope-fence observations, not Candidate defects and not Review punches. They require no source correction because the WorkSpec and source scope fence already state them explicitly. Any later prose or Decision must keep these limits attached. This PASS has no punches; the corresponding Review object must use `"punches": []`.

## Verdict

`PASS` — the exact Candidate and evidence are coherent and fit for a separate
creditless Decision granting only: (a) the general explicit-address raw-rate
formula and positivity, (b) the exact all-finite-volume stability of the
initial-coupling, zero-phase, left-boundary-forward raw rate, and (c) for
`m > 0`, adjacent diagonal volume=budget normalized direct **phase-marginal**
nonprojectivity.

This PASS explicitly denies arbitrary rate stability, selector locality,
generator or transition-kernel compatibility, general/full/fixed-budget
projectivity, cadlag, Markov or strong-Markov, Feller, tightness, nonexplosion,
convergence, infinite volume, thermodynamic limits, learning limits, and every
form of scientific, empirical, runtime, capability, integration,
architecture-rung, or Living Mind credit.
