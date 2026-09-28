# Independent software review: LMFORMAL_AMPLITUDE_JOINT_ASCENT_V1 (LMHYP-0046, formal, max_rung 0)

**Verdict: PASS**

Reviewer: fresh, independent software referee (no involvement in building this Work). Review checkout
`/Users/parzival/workspace/foundation-review-amp` at commit `bf636a8a` (clean, unmodified). Compilation
performed against the pre-built cache at `/Users/parzival/workspace/foundation-main` (commit
`dea67153bfda500332ff3e445e1268c93383d3a3`, identical source file, `git diff` empty). No `git add`,
`git commit`, `git push`, or `lake build` was run.

## Summary

`Foundation/Rung0_Substrate/AmplitudeJointCoherenceAscent.lean` builds cleanly, all 10 theorems rest
only on the three blessed axioms (`propext`, `Classical.choice`, `Quot.sound`) as independently
re-verified with my own `#print axioms` run against the compiled environment, no proof-escape tokens
are present, and all four registered hostile mutations plus one I constructed independently fail to
elaborate at exactly the locations the registered `formal_check.json` records. The statement content
matches the manifest claim, `LMHYP-0046.json`, the file's own honest-scope note, and
`docs/COHERENCE_FIRST_FOUNDATION.md` §4 — I found no overclaim. Numerics reproduce exactly
(`check_amplitude_joint.py`) and I confirmed the exact driven-balance identity independently on a
different graph, potential, and drive.

## Attack outcomes

1. **CUSTODY — resisted.** `sha256(Foundation/Rung0_Substrate/AmplitudeJointCoherenceAscent.lean)` =
   `4ce9570f6af2d318d35421a6b3ff7ef424ec0055d8b6ccde3c875ee3fa67d6e8`, 32012 bytes, identical in the
   review checkout, in `foundation-main`, and in the manifest claim statement and
   `artifacts/registered/formal_check.json:modules.AmplitudeJointCoherenceAscent.source_sha256`.
   `program/living_mind/work_objects/lmw2-80be22fc8e651a49bb8ab4d04a77a0ea/candidate/bc1c30ce...016.json`
   content_inventory sha256s for `formal_check.json` (`d3552a47...`) and the receipt
   (`4c7c95cd...`) match the files on disk exactly (recomputed with `shasum -a 256`); its
   `clean_main_seal.main_commit`/`candidate_parent_commit` = `dea67153...` = `foundation-main` HEAD =
   the receipt's `authority_commit`. `bf636a8a` is a later, unrelated closure-metadata commit (one
   handoff JSON, `git show --stat`) that does not touch the source or artifacts.
2. **AXIOM_AND_ESCAPE_AUDIT — resisted.** `grep -nE "sorry|admit|native_decide|sorryAx|implemented_by|extern|^\s*(axiom|opaque|unsafe|partial)"` on the target file and its direct
   dependencies (`StuartLandauReciprocalCLR.lean`, `JointCoherenceAscent.lean`, `CLR.lean`,
   `Bessel.lean`, `BesselDeriv.lean`) is empty. My own `#print axioms` (scratch file
   `rr/Axioms_indep.lean`, `lake env lean` against `foundation-main`) on all 10 theorem names listed
   in `formal_check.json` returns exactly `[propext, Classical.choice, Quot.sound]` for every one,
   matching the registered `axioms.bases` verbatim.
3. **MUTATION_GENUINENESS — resisted.** Re-derived and re-elaborated all four registered mutations
   myself (`rr/S{1,2,3,4}_*.lean`, `lake env lean`):
   - S1 (drop the dissipation negation) and S2 (flip drive-power sign) are false for any nontrivial
     gradient flow — e.g. `E(x)=x²/2`, `m=0`: `d/dt E = -x²` but S1 claims `+x²`; a static-`x`,
     time-linear `E(x,t)=t` witness gives `d/dt E=+1` but S2 claims `-1`. Both independently fail at
     `S{1,2}_dissipation_sign.lean:163:2: linarith failed to find a contradiction`, exactly the
     registered `first_error` line/column, with a cascading type mismatch at `:206:102` in the
     integral-balance corollary — a genuine failure from the changed (false) goal, not a spurious one.
   - S3 (drop the `y`-quadrature term from `ampAlign`) breaks the bridge lemma
     `ampAlign_eq_amplitudeWeightedCoherence`: my re-elaboration shows the residual unsolved goal is
     literally `x_s·x_d = x_s·x_d + y_d·y_s`, false in general. Fails at `:222:105: unsolved goals`,
     matching the registered location exactly.
   - S4 (require the drive-power margin `+1`) is false at any equilibrium point (e.g. `D=0`, drive
     power term `=0` ⇒ `deriv=0 ≱ 1`). Fails at `:461:2: linarith failed to find a contradiction`,
     matching the registered location.
   - **Independent 5th mutation (mine, not in the registered set):** flipped the ascent direction of
     `sl_joint_coherence_ascent`'s conclusion from `0 ≤ deriv …` to `deriv … ≤ 0` (claims the
     undriven amplitude capital is non-increasing instead of non-decreasing) — false, since the
     derivative is proven equal to a sum of squares. Fails at `:414:2: linarith failed to find a
     contradiction` (`rr/MY_S5_ascent_direction_flip.lean`).
4. **STATEMENT_FIDELITY — resisted.**
   - (a) `gradX`/`gradK`/`drivePower` are literally `L` evaluated at the three coordinate basis
     directions (lines 85–91); `clm_joint_apply` (lines 111–125) proves `L` splits into exactly
     `Σv·gradX + Σw·gradK + τ·drivePower`, and `driven_joint_balance`'s hypothesis
     `hE : HasFDerivAt E L ((x t, k t), t)` binds `L` as the actual Fréchet derivative of `E` at the
     current point — so these are genuinely the partials of `E`, and the conclusion is exactly
     `d/dt[E+ΣU] = -D + drivePower` (lines 127–163).
   - (b) `slEnergy` (line 252–253) is exactly `Σ V(x²+y²) − Σ k(x_s x_d+y_s y_d) − Σ(x·ux+y·uy)`; I
     hand-derived `∂slEnergy/∂x_i` term-by-term (potential term `2x_i V'(ρ_i)`, coupling term
     `−bondPull g k x i` via the index-swap lemma `sum_mul_bondPull`, drive term `−ux_i`) and it
     matches `slGradX`'s definition exactly (and `slGradY` by symmetry) — confirmed independently of
     the Lean proof, which also derives this via `HasDerivAt` combinators. The coupling law used is
     `clrDrift η r (ampAlign g x y e) (k t e)` (lines 380, 433), i.e. `c := ampAlign`. The bridge
     `ampAlign_eq_amplitudeWeightedCoherence` (lines 221–224) proves `ampAlign = amplitudeWeightedCoherence`
     against the canon definition `amplitudeWeightedCoherence u v := ⟪u,v⟫`
     (`StuartLandauReciprocalCLR.lean:415–417`), verified by hand (`PiLp.inner_apply` +
     `Fin.sum_univ_two` on real `EuclideanSpace ℝ (Fin 2)` gives exactly `x_s x_d+y_s y_d`, no
     conjugation subtlety since the scalar field is `ℝ`).
   - (c) Grepped the whole file for `Hermitian|rotation|bounded|positivity|EP rule|invariant|monotone|
     global existence` (case-insensitive): every hit is in the "HONEST SCOPE" doc comment (lines
     27–49) disclaiming these, never in a theorem statement or node-record `title`/`paper` field. No
     theorem claims Hermitian couplings, rotation/nonisochrony, boundedness, positivity invariance, or
     the EP learning rule.
5. **VACUITY_AND_NUMERICS — resisted.** Re-ran `check_amplitude_joint.py` in full: output is
   byte-for-byte consistent with the checked-in `check_amplitude_joint.log` (undriven capital: 0 drops
   across 4 seeds; driven finite-difference rate matches `D+P` to ≤1.1e-8 relative error; integrated
   balance matches to ≤0.1 absolute out of ~190; quartic-only regime runs away as claimed, `k` up to
   ~74). I additionally wrote and ran an independent check (`rr/my_independent_check.py`) from scratch
   with a **different** graph (5-node path, not two triangles), **different** potential (`(μ/2)ρ²−(g/2)ρ`,
   not the cubic Landau form), **different** drive (linear ramp on all 5 sites, not a rotating field on
   2), and different `η,r`: across 5 random positive-coupling seeds the driven identity
   `d/dt[E+ΣU] = -D + dE/dt` holds to ≤1.1e-9 relative error, and couplings stayed strictly positive
   throughout every run — confirming the hypotheses (`hpos`, nontrivial gradients) are jointly,
   non-vacuously satisfiable, not an empty-domain artifact.
6. **PRIOR_ART_COVERAGE — resisted.** `PRIOR_ART_AMPLITUDE.md` explicitly and correctly covers: the
   `StuartLandauNoPotential.lean` boundary (independently confirmed the file contains exactly the two
   no-go theorems `slDirectedDiffusive_no_scalarPotential` and `oneSiteRotation_no_scalarPotential`,
   i.e. asymmetric coupling and rotation/nonisochrony are the excluded cases, matching T1′'s
   real-symmetric/`ω=c=0` restriction); the seam preregistration deferral
   (`STUART_LANDAU_CLR_SEAM_PREREG_V1.md` §3, quoted verbatim); the near-duplicate reuse of
   `amplitudeWeightedCoherence`/`amplitudeWeighted_amplitudeCarrier`; the
   `CoherenceCapitalThermodynamics.lean` second-law reconciliation (I independently checked
   `IsCapitalNegentropyConversion`/`IsOpenSystemResourceLedger`: these are calibration *hypotheses*,
   not automatically satisfied by `slFreeCapital`/`slDrivenCapital`, so "no contradiction, different
   object" is accurate, not hand-waved); and the runaway finding. The document is unusually
   self-critical (§8 finds and corrects its own earlier citation error).
7. **SCOPE_OVERCLAIM — resisted.** Cross-checked the manifest claim statement, `LMHYP-0046.json`'s
   `claim_ceiling`, the Lean file's "HONEST SCOPE" note, and `docs/COHERENCE_FIRST_FOUNDATION.md` §4
   (lines 238–247, added in commit `73f7bb50` the same day, following the same "PROVEN in Lean, …
   pending" pattern already used and later closed out for LMHYP-0044/0045) against what is actually
   proven: all four sources agree on exactly the same exclusions (Hermitian/diffusive/inhibition
   instances beyond the abstract theorem, boundedness/convergence for amplitude units, coupling
   positivity as a hypothesis not an invariant, global existence assumed, no equivalence with canon
   `C=I_φ·ρ` or the negentropy-calibrated capital, no EP-rule or empirical/capability credit). The
   `node_driven_joint_balance` citation of "§4 (Theorem L, driven extension)" is now accurate (that
   subsection exists as of the same-day doc commit), resolving what `PRIOR_ART_AMPLITUDE.md` had
   flagged as a forward-reference when it was written.

## Punches

- **P3-1 (naming ambiguity, not a proof defect).** `amplitudeWeightedCoherence`
  (`StuartLandauReciprocalCLR.lean:415`, reused here) and the canon `I_φ` ("amplitude-weighted PAS",
  `Capital.lean`) are two different objects that share the phrase "amplitude-weighted"; the risk of a
  reader conflating them is flagged by `PRIOR_ART_AMPLITUDE.md:64-65` itself but not disambiguated in
  the Lean file's doc comment or in `COHERENCE_FIRST_FOUNDATION.md` §4.
- **P3-2 (housekeeping, expected to resolve itself).** `docs/COHERENCE_FIRST_FOUNDATION.md:238` reads
  "PROVEN in Lean, formal Work for LMHYP-0046 pending" — accurate today (this review is exactly the
  pending step) but will need the same "Decision complete" update LMHYP-0044/0045 received once this
  Work's review/Decision closes; not a defect, just a forward pointer to keep on the follow-up list.

No punch rose to P1 or P2: I found no false statement proven, no smuggled axiom or proof escape, no
mutation that should have failed but didn't, no misrepresentation of the coupling law or the canon
bridge, no non-vacuous-hypothesis failure, no prior-art omission, and no scope overclaim.
