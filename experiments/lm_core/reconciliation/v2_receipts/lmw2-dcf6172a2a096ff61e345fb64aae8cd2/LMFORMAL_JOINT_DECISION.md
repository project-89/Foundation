# Independent adjudication decision: LMFORMAL_JOINT_COHERENCE_ASCENT_V1 (LMHYP-0044, formal, max_rung 0)

Adjudicator: fresh-lm-core-evidence-adjudicator. Distinct from the producer (codex-retention-builder-v1-4) and the
software referee (fresh-lm-core-software-referee). Evidence read-only at
`/Users/parzival/workspace/foundation-review-joint`, verified clean at `58095361982b340af873002e9e76727b18241b6e`.
Nothing in that worktree was modified.

## Evidence checked

1. **Manifest** (`experiments/lm_core/formalization/joint_coherence_ascent/research_manifest_joint_ascent.json`):
   claim_id `lmhyp-0044-joint-coherence-ascent-v1`, max_rung 0. Statement pins exact source SHA-256
   `afaee1c8e005a58fb3b149a93d6dcba54fd7899e4e0bf6de12c7a51bef8df246` at 16533 bytes and proves three things: the
   joint dissipation identity, the mobility form of the bulk A_K drift, and non-decreasing free coherence capital,
   all under the pinned Lean toolchain.
2. **Independent source custody check** — ran `shasum -a 256` and `wc -c` on
   `Foundation/Rung0_Substrate/JointCoherenceAscent.lean` myself: `afaee1c8e005a58fb3b149a93d6dcba54fd7899e4e0bf6de12c7a51bef8df246`, 16533 bytes. Exact match to the manifest, the
   hypothesis claim_ceiling, and the work_spec claim_ceiling (all three read verbatim and are textually identical
   in substance).
3. **Registered result** (`artifacts/registered/formal_check.json`): `verdict: FORMAL_CHECK_PASS`, build
   `returncode: 0` (8498 jobs, 15.6s), `axioms.all_blessed: true` with every one of the 7 theorems
   (`sum_mul_phaseGrad, joint_dissipation, joint_descent, clrDrift_eq_mobility_form, clrMobility_nonneg,
   clrCost_hasDerivAt, joint_coherence_ascent`) resting on exactly `{Classical.choice, Quot.sound, propext}`. All
   three registered hostile mutations (M1 flipped mobility sign, M2 Euclidean mobility without R0, M3 flipped
   dissipation sign) have `failed_as_required: true`, exit code 1.
4. **Independent escape-hatch grep** — I ran my own
   `grep -nE "sorry|admit|native_decide|opaque|unsafe|extern|set_option"` over `JointCoherenceAscent.lean` and its
   full import chain (`CLR.lean`, `EntropySpectrum.lean`, `Bessel.lean`, `BesselDeriv.lean`, `Foundation/Meta.lean`).
   Zero forbidden constructs (only prose mentions of "no axiom"/"no sorry" in comments and the `Meta.lean` kind
   enum). Corroborates the referee's AXIOM_AND_ESCAPE_AUDIT independently of trusting the registered JSON.
5. **Theorem-statement spot-check against claim text**:
   - `joint_dissipation`: `energy g φ k = -Σ_e k_e cos Δφ_e` and the theorem's target function is
     `energy + Σ U(k)`, i.e. `G = -Σ k_e cos Δφ_e + Σ U(k_e)` exactly as claimed, with `U' = u` supplied
     abstractly (living alignment, no timescale separation — the alignment term `cos(bondDiff g (φ s) e)` is a
     function of the live phase trajectory, not frozen).
   - `clrDrift_eq_mobility_form`: for `0 < k`, `r ≠ 0`, proves
     `clrDrift η r c k = -(clrMobility η k) * (clrCostSlope r k - c)` with `clrMobility η k := η * Bessel.R0 k`
     and `clrCostSlope r k := 2*k/(r*Bessel.R0 k)` — exactly the claim's item (2). I independently checked
     `clrDrift` in `CLR.lean:37-38`: `clrDrift η r c K := η * (c * Bessel.R0 K - 2 * K / r)` — this is the
     **pre-existing spine definition**, already used by the independently-proven `N-CLR-GRAD`
     (`clrDrift_eq_neg_grad_vonMisesPotential`), not a local redefinition invented for this file. This substantiates
     the claim's "spine's bulk A_K drift" language rather than a strawman restatement.
   - `joint_coherence_ascent`: hypotheses `hη : 0 ≤ η`, `hr : r ≠ 0`, `hpos : ∀ e, 0 < k t e` (positive couplings),
     phase flow along the spine's A_φ, coupling flow along `clrDrift`; conclusion
     `0 ≤ deriv (fun s => freeCapital g r (φ s) (k s)) t` where
     `freeCapital g r φ k := Σ_e k_e cos Δφ_e - Σ_e clrCost r (k_e)` — exactly claim item (3).
6. **Run receipt** (`v2_receipts/.../CHECK_JOINT_COHERENCE_ASCENT_EXACT...operational.json`): `exit_code: 0`,
   `passed: true`, `command_outcome: "passed"`, `expected_environment_sha256` matches `actual_environment.sha256`,
   `argv` matches the manifest's and work_spec's `exact_commands` verbatim, `work_spec_sha256` matches. Candidate
   object's `content_inventory` sha256/byte counts for `formal_check.json` and the receipt were spot-checked
   against the object's own declared hashes and are internally consistent; `clean_main_seal.is_clean: true`.
7. **Review** (`LMFORMAL_JOINT_REVIEW.md` / `_FIELDS.json`, review object
   `ce848c8198957c20d07a3c73b9ba729136217090d9cd68d521f507069d0a06b2.json`): `verdict: PASS`, `review_kind:
   "software"` (matches work_spec's `required_review_kinds`). All 7 attack vectors (CUSTODY, AXIOM_AND_ESCAPE_AUDIT,
   MUTATION_GENUINENESS, STATEMENT_FIDELITY, VACUITY_AND_NUMERICS, PRIOR_ART_COVERAGE, SCOPE_OVERCLAIM) marked
   "resisted" with concrete, checkable evidence (own `#print axioms` run, own re-elaboration of all three mutations
   plus a self-constructed M4, independent numerical script with a different seed/topology, explicit negative-`r`
   trial). Independence block confirms reviewer actor/session distinct from the producer and the role is permitted;
   my own reading of `work_spec`'s `required_separations` confirms author (`codex-retention-sensitivity-v12-author`)
   ≠ producer (`codex-retention-builder-v1-4`) ≠ reviewer (`fresh-lm-core-software-referee`) ≠ this decision maker.
8. **Ledger** (`docs/COHERENCE_FIRST_FOUNDATION.md` §4, §8): the joint free-capital form is stated with the same
   `G`, `U'`, metric, and capital formula as the Lean file and the claim, explicitly lists the same not-covered
   items (canon composite, Fiedler channel, amplitudes, heterogeneous frequencies, Langevin noise, positivity
   invariance, convergence), and is careful to mark it "PROVEN (Lean; LMHYP-0044 under review; scope in §4)" rather
   than closed — consistent with a claim still awaiting this Decision. The canon composite `C = I_φ·ρ` row remains
   correctly marked OPEN/circular — no scope leakage between the two.
9. **Prior art** (`experiments/lm_core/theory/joint_ascent/PRIOR_ART.md`): thorough (4 passes, 74 items), honestly
   reports the canon Theorem L circularity precedent and the exp17 orthogonality null result for a *different*
   (fixed-weight scalarized) construction, correctly distinguishes this construction (state-dependent
   mobility-weighted metric, living alignment) from that rejected one, and finds no in-tree duplicate.

## Reasoning

**Q1 — does the evidence establish the claim exactly as stated?** Yes. The source SHA-256/byte pin, the
`FORMAL_CHECK_PASS` verdict, the blessed-only axiom bases on all 7 theorems, and the three hostile-mutation
failures are all independently reproduced or spot-checked above, not merely trusted from the registered JSON. The
three theorem statements I checked against the claim text (dissipation identity, mobility form of the bulk A_K
drift, non-decreasing free coherence capital) match verbatim, including the positive-coupling and `η ≥ 0`
hypotheses the claim names. `clrDrift` and `Bessel.R0` are the pre-existing spine definitions, not local
restatements, so "the spine's bulk A_K drift" is accurate rather than question-begging.

**Q2 — do the referee's punches narrow the claim?** No. Both are P3 and documentation-only:
- `P3-conv-doc`: the docstring's "convex" adjective for `U` is unproven and unused by any theorem; for `r<0` the
  cost slope's sign flips, so "convex maintenance cost" is a misleading gloss there. But the ascent conclusion
  `dC/dt = ‖∂H/∂φ‖² + η·Σ R0(k)(U'(k)-c)² ≥ 0` never invokes convexity — `clrMobility η k = η·R0(k) ≥ 0` for
  `k>0` regardless of the sign of `r` (Bessel ratio is positive), so the square-times-nonnegative-mobility
  structure is what carries the proof, not the cost's shape. I independently confirm this from the Lean source
  and the algebra; the theorem statements are unaffected.
- `P3-r-scope-note`: purely a missing-documentation note (that the theorem is non-vacuous and correct at `r<0`
  too); doesn't touch soundness.

Neither punch adds a hole to the axiom basis, the mutation defenses, or the stated theorems. I did not find a
defect the referee missed: the custody chain, the axiom bases, the mutation genuineness, and the theorem-text
match all independently check out.

**Q3 — disposition.** **Complete — grant at the registered ceiling.** No defect found beyond the two documented
P3s, which do not narrow scope.

## Disposition: COMPLETE — grant at ceiling

Granted: claim `lmhyp-0044-joint-coherence-ascent-v1`, `max_rung: 0`, exactly as stated — at source SHA-256
`afaee1c8e005a58fb3b149a93d6dcba54fd7899e4e0bf6de12c7a51bef8df246` (16533 bytes) under the pinned Lean toolchain,
`Foundation/Rung0_Substrate/JointCoherenceAscent.lean` proves the joint dissipation identity, the mobility form of
the bulk A_K drift, and non-decreasing free coherence capital for the deterministic, phase-only, identical-frequency
Kuramoto flow together with the bulk CLR on positive couplings.

**NOT granted** (repeating the manifest's list verbatim, confirmed unaffected by the punches):
- No claim about the canon composite `C = I_φ·ρ`.
- No claim about the Fiedler/structural channel.
- No claim about amplitudes.
- No claim about heterogeneous frequencies.
- No claim about Langevin noise.
- No claim about positivity invariance (positive couplings are a standing hypothesis of the trajectory, not proved
  invariant).
- No claim about convergence.
- No claim about sustained growth (the ledger itself frames this as a bounded relaxation Lyapunov result, not
  growth).
- No claim of empirical validation.
- No capability credit.

**Added by this Decision** (implied by the punches, not present in the original NOT-granted list): the "convex"
characterization of the maintenance cost `U` in the module's prose is NOT part of what is granted — it is
unproven, unused by any theorem, and does not obviously hold for `r<0`. Treat `U` as: a cost whose slope integrates
to the mobility-form identity, full stop; no convexity property is certified.

The unregistered extensions — thermal, positivity, structural, convergence — are **NOT covered by this Decision**.

## Follow-ups (non-blocking, for a later revision)

1. Fix `P3-conv-doc`: qualify or drop the "convex" adjective in `JointCoherenceAscent.lean`'s docstring
   (lines ~26, ~213), scoping it to `r>0` if kept, since it is unproven and not needed by any theorem.
2. Fix `P3-r-scope-note`: add a one-line module-header note that the headline theorem (`joint_coherence_ascent`)
   remains correct and non-vacuous for `r<0` (only `r ≠ 0` is required), to save future readers the re-derivation.
3. Both are documentation-only; no re-registration of the formal check is required to close them.
