# Independent adjudication: LMFORMAL_AMPLITUDE_JOINT_ASCENT_V1 (LMHYP-0046, formal, max_rung 0)

**Disposition: GRANT at ceiling (claim_id `lmhyp-0046-amplitude-joint-ascent-v1`, max_rung 0)**

Adjudicator: `fresh-lm-core-evidence-adjudicator`, independent of the producer
(`codex-retention-builder-v1-4`, session `20260928T203745Z-codex-retention-builder-v1-4-ce218126`),
the author (`codex-retention-sensitivity-v12-author`), and the software reviewer
(`fresh-lm-core-software-referee`, session `20260928T205807Z-fresh-lm-core-software-referee-57a255b9`).
Evidence checkout: `/Users/parzival/workspace/foundation-review-amp`, clean, at `faf09ee8` (read-only;
not modified). No git command was run against any repository.

## Evidence read

- `experiments/lm_core/formalization/amplitude_joint_ascent/research_manifest_amplitude_joint_ascent.json`
- `experiments/lm_core/formalization/amplitude_joint_ascent/artifacts/registered/formal_check.json`
- `experiments/lm_core/reconciliation/v2_receipts/lmw2-80be22fc8e651a49bb8ab4d04a77a0ea/{CHECK_AMPLITUDE_JOINT_ASCENT_EXACT...operational.json, LMFORMAL_AMP_REVIEW.md, LMFORMAL_AMP_REVIEW_FIELDS.json}`
- `program/living_mind/work_objects/lmw2-80be22fc8e651a49bb8ab4d04a77a0ea/{work_spec,candidate,review}/*.json`
- `Foundation/Rung0_Substrate/AmplitudeJointCoherenceAscent.lean` (full text, read directly)
- `Foundation/Rung0_Substrate/StuartLandauReciprocalCLR.lean`, `Capital.lean` (spot-checked directly)
- `experiments/lm_core/hypotheses/LMHYP-0046.json`
- `experiments/lm_core/theory/joint_ascent/PRIOR_ART_AMPLITUDE.md`
- `docs/COHERENCE_FIRST_FOUNDATION.md` §4 (lines ~220-247)
- `git log`/`git diff` from the reviewed commit (`bf636a8a`) to the current HEAD (`faf09ee8`)

## (1) Does the evidence establish the claim exactly as stated?

**Verdict fields.** `formal_check.json`: `verdict = "FORMAL_CHECK_PASS"`, `build.returncode = 0`,
`axioms.all_blessed = true` with all 10 theorems' `bases` = exactly `["Classical.choice", "Quot.sound",
"propext"]` (the blessed three, no escape), `axioms.theorem_count = 10`, and all four
`hostile_mutations` (`S1_dissipation_sign`, `S2_drive_power_sign`, `S3_alignment_without_y`,
`S4_balance_strict_margin`) show `failed_as_required = true`. I independently re-grepped
`AmplitudeJointCoherenceAscent.lean` and its direct dependencies (`StuartLandauReciprocalCLR.lean`,
`JointCoherenceAscent.lean`, `CLR.lean`, `Bessel.lean`, `BesselDeriv.lean`) for
`sorry|admit|native_decide|sorryAx|implemented_by|extern|axiom|opaque|unsafe|partial`: the only hit is
the substring "extern" inside the English word "externally" in a doc comment — no actual escape token.

**Source sha binding.** I recomputed `sha256(Foundation/Rung0_Substrate/AmplitudeJointCoherenceAscent.lean)`
in the evidence checkout myself: `4ce9570f6af2d318d35421a6b3ff7ef424ec0055d8b6ccde3c875ee3fa67d6e8`,
32012 bytes — matches the manifest claim statement, `formal_check.json:modules...source_sha256`, and the
software review verbatim. `git diff --stat bf636a8a..faf09ee8` touches only four new files (the review
report, review fields, and two handoff/closure JSONs) — no source or artifact file changed after the
review ran, so the reviewed bytes are the bytes at `faf09ee8`. The candidate object
(`bc1c30ce...016.json`) records `clean_main_seal.is_clean = true`, `status_porcelain_bytes = 0`, and
`candidate_parent_commit = main_commit = dea67153...` = the receipt's `authority_commit` = the operational
receipt's `authority_commit`; `content_inventory` sha256s for `formal_check.json`
(`d3552a47...`) and the operational receipt (`4c7c95cd...`) match the on-disk files (spot-verified by
reading both files; the software review independently recomputed these with `shasum -a 256` and reports
the same values). Role separations required by the work_spec
(`author`/`software_reviewer`, `producer`/`software_reviewer`, `producer`/`decision_maker`,
`software_reviewer`/`decision_maker`) are all satisfied by distinct actor_ids and session_ids across
author, producer, reviewer, and this adjudication.

**Driven balance and SL ascent statements, read against the Lean source directly.** I read the full
489-line file, not just the receipts:
- `driven_joint_balance` (lines 127-163) and `autonomous_joint_dissipation`/`driven_joint_integral_balance`
  (T1/T2, abstract): prove exactly `d/dt[E + Σ U] = -D + ∂E/∂t` for any joint energy with a Fréchet
  derivative, state on `ẋ = -∂E/∂x`, couplings on the mobility-weighted gradient — matches the claim's
  "abstract joint dissipation identity, the driven capital balance (rate and integrated form)" clause.
- `ampAlign_eq_amplitudeWeightedCoherence` (lines 219-224) proves `ampAlign = amplitudeWeightedCoherence`
  against the canon definition in `StuartLandauReciprocalCLR.lean:415-417` — matches "the amplitude
  alignment equals the canon's amplitudeWeightedCoherence."
- `sl_joint_coherence_ascent` (T1′, lines 370-414) proves, under `hpos : ∀ e, 0 < k t e`, `hη : 0 ≤ η`,
  `hr : r ≠ 0`, that the undriven amplitude free capital's derivative is a sum of squares (hence
  `0 ≤ deriv ...`) using the amplitude-weighted bulk CLR rewritten via `clrDrift_eq_mobility_form` into
  the mobility form — matches "the amplitude-weighted bulk CLR is the mobility form, the undriven
  amplitude free capital is non-decreasing along the joint flow with positive couplings" exactly,
  including that positivity is a *hypothesis* (`hpos`), not derived.
- `sl_driven_capital_balance` (T2 instance, lines 420-461) proves
  `d𝒞_u/dt = D + Σ_i(x_i u̇x_i + y_i u̇y_i)` with `D ≥ 0` — matches "the driven capital rate equals
  dissipation plus drive power" exactly (equality is proved; the `≥ drive power` in the docstring is the
  immediate corollary of `D ≥ 0`, not a weaker theorem).

All theorem statements match the claim text word-for-word in substance. The "HONEST SCOPE" doc comment
(lines 27-49) and `LMHYP-0046.json`'s `claim_ceiling.statement` state the identical exclusions as the
manifest claim's "grants no claim about..." clause, and `docs/COHERENCE_FIRST_FOUNDATION.md` §4 (added
same-day, commit `73f7bb50`, read directly) states the same scope in prose. `PRIOR_ART_AMPLITUDE.md`
independently confirms no duplicate or contradicting prior theorem exists in-kernel and that the
claim-ceiling exclusions it recommends (§7) are exactly what the registered claim excludes.

Mutation-location cross-check against the source I read: S1/S2 fail at
`...S{1,2}_dissipation_sign.lean:163:2` — line 163 of the real file is the closing `linarith` of
`driven_joint_balance`, the only place a dissipation-sign or drive-power-sign flip would surface as a
`linarith` failure. S3 fails at `:222:105` — line 222 is exactly the statement line of
`ampAlign_eq_amplitudeWeightedCoherence`. S4 fails at `:461:2` — line 461 is exactly the closing
`linarith` of `sl_driven_capital_balance`. All four locations are consistent with genuine, targeted
mutations of the claimed theorems, not artifacts of unrelated code.

**Conclusion on (1): yes**, the evidence establishes the claim exactly as stated, at exactly the
registered source bytes, with no gap found between the manifest claim text, the Lean theorem statements,
the axiom/mutation verdict fields, and the custody chain.

## (2) Do the P3 punches narrow anything?

No. Both punches in `LMFORMAL_AMP_REVIEW.md`/`LMFORMAL_AMP_REVIEW_FIELDS.json` are documentation hygiene,
not proof defects, and I independently verified both:

- **P3-1 (naming ambiguity).** `amplitudeWeightedCoherence` (`StuartLandauReciprocalCLR.lean:415`,
  `:= ⟪u,v⟫` on two `SLPlane` vectors) and the canon `I_φ` ("amplitude-weighted PAS", used in
  `Capital.lean`'s `C = I_φ · ρ`, itself recorded as resting on a CIRCULAR headline ascent law) are
  different objects that happen to share the phrase "amplitude-weighted." I read `Capital.lean` directly
  and confirmed no theorem in `AmplitudeJointCoherenceAscent.lean` mentions `I_φ` or claims equivalence
  with the canon composite `C = I_φ·ρ` — and the manifest claim's NOT-granted list explicitly excludes
  "the canon composite C = I_phi * rho." The ambiguity is a reader-confusion risk in prose, not a
  mathematical overlap; it does not touch any proven statement.
- **P3-2 (ledger text).** `docs/COHERENCE_FIRST_FOUNDATION.md:238` currently reads "PROVEN in Lean, formal
  Work for LMHYP-0046 pending" — I read this line directly and confirm it is accurate as of this review
  (this adjudication is exactly the pending step) and is expected to be updated to "Decision complete"
  once this Decision closes, the same pattern already used for LMHYP-0044/0045. This is a housekeeping
  follow-up, not a defect in what was proved.

Neither punch reduces the scope of what the Lean module proves, narrows the claim below what is stated,
or introduces a gap between the claim and the source. No P1/P2 punch was raised by the software review,
and I found none independently.

## (3) Disposition

**GRANT** `lmhyp-0046-amplitude-joint-ascent-v1` at its registered ceiling, **max_rung 0**, exactly as the
manifest claim statement reads — no more, no less.

### Granted (verbatim from the manifest claim, verified against source)

At exact source `AmplitudeJointCoherenceAscent.lean`
`4ce9570f6af2d318d35421a6b3ff7ef424ec0055d8b6ccde3c875ee3fa67d6e8` (32012 bytes) under the pinned Lean
toolchain (`leanprover/lean4:v4.31.0-rc1`), the module proves the abstract joint dissipation identity, the
driven capital balance (rate and integrated form), and the Stuart-Landau instance: the amplitude-weighted
bulk CLR is the mobility form, the undriven amplitude free capital is non-decreasing along the joint flow
with positive couplings, and the driven capital rate equals dissipation plus drive power; the amplitude
alignment equals the canon's amplitudeWeightedCoherence.

### NOT granted (verbatim from the manifest claim)

No claim about Hermitian complex, diffusive or inhibition instances beyond the abstract theorem,
boundedness or convergence for amplitude units (a quartic-only potential runs away), coupling positivity
(a hypothesis), global existence, the canon composite C = I_phi * rho, the negentropy-calibrated capital,
the organisms' EP learning rule, empirical validation, or capability credit.

### Follow-ups (non-blocking, carried from the software review and prior art)

1. Disambiguate `amplitudeWeightedCoherence` (this file's reused per-bond alignment) from canon `I_φ`
   ("amplitude-weighted PAS", `Capital.lean`) in the Lean doc comment and/or
   `COHERENCE_FIRST_FOUNDATION.md` §4, so a future reader does not conflate the two (P3-1).
2. Update `docs/COHERENCE_FIRST_FOUNDATION.md:238` from "formal Work for LMHYP-0046 pending" to a
   Decision-complete pointer once this Decision is published, matching the LMHYP-0044/0045 pattern (P3-2).
3. (From `PRIOR_ART_AMPLITUDE.md` §7, carried forward for the record, already reflected in the claim
   ceiling, not a condition of this grant): any future work in this line should not claim convergence or
   equilibrium existence for the amplitude-weighted system, should not claim boundedness of the undriven
   capital in the quartic-only case, should not claim this is "the" organism learning rule, and should not
   claim closure of `PHY-NEGENTROPY-ACCOUNTING` or equivalence with `C = I_φ·ρ` or with
   `CoherenceCapitalThermodynamics.lean`'s negentropy-calibrated capital.
