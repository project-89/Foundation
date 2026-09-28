# Independent software review: LMFORMAL_JOINT_COHERENCE_ASCENT_V1 (LMHYP-0044, formal, max_rung 0)

**Verdict: PASS**

Referee: fresh-lm-core-software-referee. Read-only against `/Users/parzival/workspace/foundation-review-joint`
(worktree at closing commit `cdb1996b`); Lean compiled with `cd /Users/parzival/workspace/foundation-main && lake env
lean <path>` against main's built oleans (same lean-toolchain `leanprover/lean4:v4.31.0-rc1`, identical
`lakefile.toml`/`lake-manifest.json` to the review worktree, verified byte-identical). No worktree modified; all
scratch files under `.../review_joint/rr/`.

## Attack outcomes

1. **CUSTODY — resisted.** File on disk sha256 `afaee1c8e005a58fb3b149a93d6dcba54fd7899e4e0bf6de12c7a51bef8df246`,
   16533 bytes, identical in the review worktree and in `foundation-main`. Matches `formal_check.json`'s
   `source_sha256`/byte count, the manifest's claim statement, `LMHYP-0044.json` claim_ceiling (verbatim), and the
   work_spec claim_ceiling (verbatim). Candidate object `program/living_mind/work_objects/lmw2-.../candidate/dcebbb6e....json`
   self-hashes (`object_sha256`) to the brief's candidate sha; its `content_inventory` sha256/byte counts for both
   `formal_check.json` (2775 bytes, `a26a5e05…`) and the receipt (1849 bytes, `3daad12f…`) were independently
   recomputed on disk and match exactly. `candidate_commit fe7b7430`/`candidate_tree a81ab6fd` verified via
   `git cat-file -p`, parent `4e05cf65` matches `clean_main_seal`. Full chain: manifest ↔ hypothesis ↔ work_spec ↔
   candidate ↔ formal_check.json ↔ receipt ↔ disk bytes ↔ git commits all bind.

2. **AXIOM_AND_ESCAPE_AUDIT — resisted.** Own scratch `#print axioms` on all 7 theorems
   (`sum_mul_phaseGrad, joint_dissipation, joint_descent, clrDrift_eq_mobility_form, clrMobility_nonneg,
   clrCost_hasDerivAt, joint_coherence_ascent`) independently reproduced `{propext, Classical.choice, Quot.sound}`
   for every one, matching `formal_check.json`. Grep for
   `sorry|admit|native_decide|sorryAx|axiom|opaque|unsafe|implemented_by|extern|set_option|partial` in
   `JointCoherenceAscent.lean` and its full import chain (`CLR.lean`, `Bessel.lean`, `BesselDeriv.lean`,
   `EntropySpectrum.lean`, `Foundation/Meta.lean`) found zero forbidden constructs (only prose mentions like "no
   axiom" in comments). `lake env lean` on the unmodified file exits 0 with no diagnostics.

3. **MUTATION_GENUINENESS — resisted.** M1 (flipped mobility sign) and M2 (Euclidean mobility, no R₀) were checked
   algebraically and numerically: both claim `clrDrift = ±(mobility form)` identities that are concretely false
   (e.g. η=1,r=1,c=0,k=1: true clrDrift=-2; M1 claims +2; M2 claims ≈-3.539). M3 (flipped dissipation sign) was
   checked by simulating the actual joint flow: measured dG/dt matches the correct prediction to ~1e-10 relative
   error and disagrees with the flipped-sign prediction by relative error ~8.2 (i.e. wrong by a large margin, not a
   rounding artifact). All three are genuine hostile (mathematically false) mutations, not proof-script breakage.
   Independently re-elaborated all three with `lake env lean` (not trusting the registered JSON): all fail with
   exit code 1, reproducing `failed_as_required: true` for each. Constructed an additional own mutation (M4: flip
   the sign of the capital-derivative claim in the headline `joint_coherence_ascent` theorem, which combined with
   its own `0 ≤ deriv` conjunct would force a sum of two nonnegative, generically-nonzero terms to be ≤0) — fails
   to elaborate (`Application type mismatch`, exit code 1).

4. **STATEMENT_FIDELITY — resisted.**
   (a) `phaseGrad g φ k i = Σ_e k_e sin(Δφ_e)·([i=src e]-[i=dst e])` is exactly `∂H/∂φ_i` for
   `H=-Σ_e k_e cos Δφ_e` (hand-derived and matches); `hφ` sets `φ̇_i=-phaseGrad`, i.e. gradient descent on H with
   both endpoints signed oppositely — algebraically re-derived to the standard Kuramoto form
   `φ̇_i = Σ_e k_e sin(φ_j-φ_i)` over neighbors j, confirming physical correctness, not just internal consistency.
   (b) `clrDrift η r c K := η*(c*Bessel.R0 K - 2*K/r)` in `CLR.lean:37-38` matches `η[R₀(K)c-2K/r]` exactly;
   `Bessel.R0 K := I1 K / I0 K` in `Bessel.lean:27`.
   (c) `clrCost_hasDerivAt` (lines 192-210) is a real FTC-right-derivative proof (continuity of the slope on
   `Ioi 0`, interval-integrability, `intervalIntegral.integral_hasDerivAt_right`) — not a stub — and its conclusion
   `HasDerivAt (clrCost r) (clrCostSlope r k) k` holds for every `k>0` as claimed.
   (d) Hypotheses are non-contradictory and jointly satisfiable: the finite-difference numerical checks (attack 5)
   construct actual trajectories obeying `hφ`/`hk` simultaneously, so the theorem is non-vacuous. For `r<0`
   (explicitly allowed by `hr : r ≠ 0`): re-ran the identity numerically at `r=-3.5` (relative error ~5e-11,
   matches positive-r trials) and confirmed algebraically that `clrMobility η k = η·R₀(k) ≥ 0` never depends on the
   sign of `r`, so the dissipation/ascent term `η·R₀(k)·(U′(k)-c)² ≥ 0` remains valid and the conclusion stays
   correct and non-vacuous for `r<0`. Minor documentation nuance only (see punches).

5. **VACUITY_AND_NUMERICS — resisted.** Ran the registered `check_identity_pointwise.py` unmodified: max relative
   error 3.79e-10 over 200 random states. Wrote and ran an independent script (own seed 20260928, ring+random-chord
   topology different from the registered script's upper-triangular random graph, wider `r`/`η` ranges): max
   relative error 9.36e-11 over 50 states; separately confirmed the mutant (M1/M2/M3-style) identities do NOT match
   the true drift/dissipation on the same states, and an explicit negative-`r` trial reproduces the identity to
   ~5e-11.

6. **PRIOR_ART_COVERAGE — resisted.** `PRIOR_ART.md` is unusually thorough (4 independent search passes, 74 items)
   and honest: correctly identifies the canon Theorem L circularity (A10.2 assumes the ascent — independently
   corroborated by `Ascent.lean:7`'s own header), correctly frames this as the unfiled successor to the deferred
   `STUART_LANDAU_CLR_SEAM_PREREG_V1` joint-potential prereg, and documents the exp17 orthogonality null result
   without hiding it. Independent greps (`joint_dissipation|joint_coherence_ascent|JointCoherenceAscent`,
   `natural gradient|mobility-weighted|state-dependent metric`, `freeCapital|clrMobility|clrCostSlope`) across all of
   `Foundation/` found zero occurrences outside `JointCoherenceAscent.lean` itself — no in-tree duplicate exists.
   No missed near-duplicate found.

7. **SCOPE_OVERCLAIM — resisted.** Manifest claim statement, `LMHYP-0044.json` claim_ceiling, the work_spec
   claim_ceiling, the Lean file's "HONEST SCOPE" docstring (lines 28-39), and `COHERENCE_FIRST_FOUNDATION.md` §4
   (lines 211-227) and §8 row (line 378) are textually consistent and all explicitly disclaim: the canon composite
   `C=I_φ·ρ`, the Fiedler/structural channel, amplitudes, heterogeneous frequencies, Langevin noise, positivity
   invariance, convergence, sustained growth, empirical validation, and capability credit. §8 correctly marks the
   row "PROVEN (Lean; LMHYP-0044 under independent review)" rather than closed/accepted.

## Punches

- **P3-conv-doc**: `JointCoherenceAscent.lean:26,213` describe `U` as a "convex … maintenance/structure cost."
  Convexity of `U` is never proven anywhere in-tree (not even for `r>0`) and is not used by any theorem in this
  file — it is decorative prose only. For `r<0` the cost-slope sign flips (`U'(k)=2k/(r·R₀(k))<0` for `k>0`), so
  the "cost"/"convex" framing does not obviously apply there even though the theorem's correctness is unaffected
  (the ascent term is a square times a nonnegative, r-independent mobility). Suggest qualifying the comment to
  scope "convex" to `r>0` or dropping the adjective, so it cannot be misread later as a proven property.
- **P3-r-scope-note**: none of the Lean docstring, manifest, or ledger explicitly states that the headline theorem
  remains correct and non-vacuous for `r<0` (only that `r≠0` is required). This referee verified it is (see attack
  4d/5), but a one-line note in the module header would save a future reader the re-derivation.

No P1 or P2 punches found.
