# Independent software review: LMFORMAL_JOINT_ASCENT_EXTENSIONS_V1 (LMHYP-0045, formal, max_rung 0)

**Verdict: PASS**

Work `lmw2-40d6f0a165f051cf4fe6b359b5d48c2e`, Candidate `bc2e094e9891fdd2a5017c5674661a45fbaa80a396e936009a1286b21cd82adf`.
Review checkout `/Users/parzival/workspace/foundation-review-joint-ext` at closing commit `c30e5d16`. Compiled against
`/Users/parzival/workspace/foundation-main` (authority commit `84341f1f`, four target source shas confirmed identical).

## Attack outcomes

1. **CUSTODY — resisted.** All four `sha256`/byte counts on disk equal the manifest claim and `formal_check.json`
   verbatim (`ThermalJointCoherenceAscent.lean` 44f27..., `JointCoherenceAscentExtensions.lean` b24028...,
   `JointCoherenceConvergence.lean` 201ec3..., `JointCoherenceConvergenceUC.lean` 03ab5c...). Candidate object
   `bc2e094e...json` binds `work_spec_sha256` `8f3c8a28...` = manifest claim, `receipt_sha256`/`stdout_sha256` = the
   actual receipt/registered-artifact bytes on disk (independently reshasummed), `clean_main_seal.is_clean=true`,
   `status_porcelain_bytes=0`. Candidate commit `9fc8714d` is a verified ancestor of the closing commit `c30e5d16`
   (`git merge-base --is-ancestor`); `git diff --stat 9fc8714d c30e5d16 -- Foundation/Rung0_Substrate/` is empty — no
   source drift between candidate and close. The registered build's 4.4s runtime (`formal_check.json`'s
   `build.seconds`) reflects `lake --no-cache build` finding oleans already fresh in `foundation-main`'s
   `.lake/build` (built 02:26–02:27, before the 07:xx run) — `--no-cache` only forbids the *remote* Mathlib artifact
   cache, not local up-to-date oleans, so this is expected lake behavior, not evidence of a skipped build. This does
   weaken the registered receipt as a *timing* signal for "the four modules were freshly type-checked at this
   instant" — but the axiom probe and all mutations *did* elaborate fresh (14–35s each, `lake env lean`, no olean
   reuse possible for the throwaway files), and I independently reproduced the entire axiom probe myself (below),
   which is the load-bearing evidence, not wall-clock time on the build step.

2. **AXIOM_AND_ESCAPE_AUDIT — resisted.** `grep -nE '\b(sorry|admit|native_decide|sorryAx|implemented_by|extern)\b|^\s*(axiom|opaque|unsafe|partial)\b'` over all four files: zero hits. I ran my own `#print axioms` over 17 theorems
   spread across all four files (exceeding the required ≥12), including every headline the brief names
   (`thermal_joint_dissipation`, `thermal_joint_coherence_ascent`, `thermalCapital_eq_equilibrium_sub_negentropy`,
   `clr_coupling_pos`, `joint_coherence_ascent_on_interval`, `structural_coherence_ascent`,
   `fiedler_coherence_ascent`, `freeCapital_le`, `joint_capital_tendsto`, `barbalat`, `joint_coherence_convergence`,
   `joint_dissipation_tendsto_zero_unconditional`) plus 5 more (`thermalCapital_le_equilibrium`,
   `boltzmannRates_realize`, `fiedler_partial_eq_gap`, `coupling_le_of_initial`, `tendsto_ratio_zero`), via
   `lake env lean` on a fresh scratch file against `foundation-main`. All 17 report exactly
   `[propext, Classical.choice, Quot.sound]` — the blessed three, matching `formal_check.json` exactly
   (scratch: `rr/MyAxioms.lean`).

3. **MUTATION_GENUINENESS — resisted (all 7 falsified and confirmed genuinely false; +1 own mutation).** I
   reconstructed all 7 registered mutations from `formal_check.py`'s `MUTATIONS` dict (anchors each unique in the
   current source, matching the checker's own uniqueness assertion) and re-elaborated all 7 with full (untruncated)
   error output via `lake env lean` against `foundation-main` (scratch: `rr/mutants/*.lean`, full logs captured).
   - **T1** (`-(T·σ)` instead of `T·σ` in `thermal_joint_dissipation`'s derivative): mathematically false — the
     actual derivative (proved by direct calculus in the untouched proof) is `T·σ + Σmob(...)²`; the mutated value
     differs by `2T·σ`, nonzero whenever entropy production is nonzero (generic off-equilibrium `p`). Fails at
     `linarith` inside the theorem's own proof (line 192), full context confirms the goal reduces to proving `-Tσ =
     Tσ` in general — a real elaboration failure, not a downstream artifact.
   - **T2** (`+T·D` instead of `-T·D` in the Gibbs bridge): false — differs from the true identity by `2T·D(q‖Gibbs)`,
     nonzero off the Gibbs law. Fails at `linarith` (line 271) inside `thermalCapital_eq_equilibrium_sub_negentropy`
     itself, and a second, independent failure in `thermalCapital_le_equilibrium` (line 281) which now asks to prove
     `X < X + 2TD`, i.e. `0 < 2TD`, unprovable without `D>0` (which isn't assumed — `D≥0` only).
   - **E1** (positivity without the exponential decay factor, `k0 ≤ k t` instead of `k0·e^{-η(1+2/r)t} ≤ k t`):
     false — `clrDrift` can be strongly negative (bulk drift with `c≈-1`) while `k` stays positive, so `k` can dip
     below `k(0)` before recovering; the weaker claim is a real strengthening, not implied. Fails with a clean type
     mismatch (line 184): the *only* term the proof can supply is the sharp exponential bound, which does not
     definitionally satisfy the unconditional-inequality goal.
   - **E2** (sign flip in the structural dissipation identity): false — differs from the true derivative by
     `2Σmob(...)²`, nonzero off the structural equilibrium condition. Fails at `linarith` (lines 306, 323) inside
     `joint_dissipation_structural` and `joint_descent_structural`.
   - **C1** (`capBound` without the `r/4` term): false for large `r` — the exact identity used in the real proof,
     `r/4+1/r-(k-(k²-1)/r) = (k-r/2)²/r`, is *tight* at `k=r/2` (RHS=0), so `k-U(k) = r/4+1/r` there; dropping `r/4`
     leaves a bound of order `O(1)` in `r` against a true value of order `r/4` — false once `r` is large enough.
     Fails at `linarith` in both branches of `bond_capital_le` (lines 157, 165).
   - **U1** (`min` instead of `max` in the coupling upper bound): false — the drift can push `k` up toward `r/2`
     from any positive `k(0)`, including `k(0) < r/2`, so `k(t)` can exceed `min(k(0), r/2) = k(0)`; only the `max`
     bound is sound. Fails at `linarith` in `coupling_le_of_initial`'s own proof (line 99) and again with a direct
     type mismatch downstream (line 253) where the real `max`-bound fact is offered against the mutated `min`-bound
     goal.
   - **U2** (`𝓝 1` instead of `𝓝 2` for `k/R₀(k) → 0⁺`): false — limits are unique; `R₀′(0)=1/2` forces the limit
     to be exactly `2` (`hasDerivAt_R0_zero`, `ProjectedAscent.lean:203`, itself proven from the blessed three).
     Fails inside `tendsto_ratio_zero`'s own proof (line 161), a genuine "unsolved goals" / type-mismatch pair, not
     a later usage site.
   - **My own additional false mutation** (`rr/mutants/MY1_dissipation_nonpos_false.lean`): flipped
     `dissipation_nonneg`'s conclusion from `0 ≤ dissipation ...` to `dissipation ... ≤ 0`. Concretely false: e.g.
     `r=1,η=1,k=1,φ` chosen so `cosΔφ_e=0` gives `clrCostSlope(1,1)=2/R₀(1)≈4.48`, so the per-bond term
     `≈R₀(1)·4.48²≈8.96>0`, i.e. dissipation is strictly positive at that witness, contradicting `≤0`. Fails inside
     the theorem's own `linarith` (line 193), confirmed by `lake env lean`.
   - `formal_check.json`'s recorded `first_error` fields are indeed truncated at 300 chars to bare file paths with
     no message text, as the brief warned; the untruncated re-elaboration above is what actually establishes
     genuineness, not the registered artifact's own text.

4. **STATEMENT_FIDELITY — resisted (no overclaim/understatement found).**
   - (a) `phase_capital_velocity`/`thermal_joint_dissipation` take `rates : StrictFiniteMarkovRates Ω` and
     `hbal : rates.DetailedBalance (gibbs T c (k t))` — the canon `FiniteMarkovThermodynamics` type, and the Gibbs
     law is evaluated at `k t`, the *current* coupling (`ThermalJointCoherenceAscent.lean:133,201`), not a fixed or
     initial value. `meanAlign c q e = Σ_ω q_ω c_ω e` is exactly the ensemble alignment (line 92). `thermalCapital`
     is defined literally as `Σ q·A_k - T·Σq log q - ΣU` = `⟨A⟩+T·S-ΣU` (line 95-96; `-TΣq log q = +T·S` since
     Shannon entropy `S=-Σq log q`).
   - (b) `structuralDrift η r β c k dΛ := clrDrift η r c k + β·clrMobility η k·dΛ` (line 327) — the bulk `clrDrift`
     plus the structural gradient carried by the *same* mobility `clrMobility η k`, confirmed matched. `
     fiedler_coherence_ascent`'s hypotheses are exactly `IsSimpleFiedlerEigenpair`, `HasFDerivAt Λ L (k t)`, and a
     per-edge `DifferentiableEdgeEigenbranchAt` + `hbranch`/`hnorm` (lines 512-524) — cross-checked against
     `FiedlerEdgeIntegrity.lean`'s own definitions (lines 70, 83, 261): nothing stronger (no persistence-of-
     simplicity over an interval, no eigenbranch-existence proof) is smuggled in.
   - (c) `joint_coherence_convergence`/`joint_dissipation_tendsto_zero_unconditional` take only `h0 : ∀e, 0<k 0 e`
     plus the equations of motion `hφ`,`hk` for all `t≥0` (no global-existence lemma is invoked — the hypothesis is
     literally "these `HasDerivAt` facts hold at every `t≥0`", i.e. global existence is assumed, matching the honest
     -scope note verbatim). The unconditional headline's conclusion is `Tendsto (dissipation ...) atTop (𝓝 0)` plus
     the two component pieces →0 — `D→0`, not convergence of `k(t)`/`φ(t)` to a point; no single-equilibrium claim
     anywhere in the four files (confirmed by reading every theorem statement).

5. **VACUITY_AND_NUMERICS — resisted.** `boltzmannRates_realize` instantiates `SymmetricAttemptRates` (trivially
   nonempty — e.g. `attempt x y = 1` for `x≠y` satisfies its three fields) and proves the detailed-balance hypothesis
   of the ascent theorems is realizable, not vacuous. Ran the in-tree
   `experiments/lm_core/theory/joint_ascent/check_thermal_joint.py` (triangle graph, 216-config grid, 6 trials):
   capital non-decreasing (`max drop = 0.00e+00`), finite-difference rate matches the predicted
   `T·σ+Ση R0(U'-⟨c⟩)²` to `3.17e-04` relative, Gibbs bound held, couplings stayed positive (`min k = 0.0535`). I
   wrote and ran an independent check (`rr/my_thermal_check.py`) with a **different topology** (4-cycle, not
   triangle), **different grid** (5 points/node, 625 configs, not 6/216), a **different rate construction**
   (single-node-move Metropolis acceptance `min(1,e^{-ΔE/T})` on a sparser move graph, not the reference's
   all-pairs destination-weighted rates), and a different RNG seed/params: detailed-balance residual of the
   constructed rates `1.73e-18` (numerically exact), capital drop `0.00e+00`, rate-identity relative mismatch
   `9.84e-07`, Gibbs bound held, couplings stayed positive throughout (`min k=0.283`). Both runs corroborate the
   thermal identity and confirm the hypotheses are jointly satisfiable.

6. **PRIOR_ART_COVERAGE — resisted.** `PRIOR_ART_EXTENSIONS.md` has exactly the 8 sections expected (Verdict,
   Scope searched, Results, Mechanisms available, Duplicates/near-duplicates, Do-not-do, Consequences, Completeness
   critique) and explicitly covers all five items named in the brief: LT-67/max-entropy shadow (§1(a), also cited
   directly in `ThermalJointCoherenceAscent.lean`'s own header), the stochastic-thermodynamics free-energy balance
   (Esposito & Van den Broeck 2011, cited in the same header), canon-21 Borkar/LaSalle (§1(c), §3, §7.4 — closes a
   gap `PRIOR_ART.md` itself flagged), the `OSCILLATORY_SYSTEM_REALIZATION` sibling (§1(a), §5, §7.1), the Fiedler
   repeated-eigenvalue counterexample + EXP-LT-218 (§1(b), §3), and the annealed-extinction `r<8.2023` threshold
   (§1(a), §3, and independently in the Lean file's own honest-scope section). I independently verified several of
   its highest-stakes citations from source: `TargetCausalTwoStepCLRJointProcess.lean`/`CLRCouplingFieldDynamics.lean`
   disclaimers exist verbatim as quoted; `FiedlerEdgeIntegrity.lean:492`
   (`equalWeightK3_repeatedFiedler_edgeGap_not_unique`) exists; `certs/annealed_extinction/annealed_extinction_cert.py`
   asserts `r_min=8.2023` at `K=1.894`; the four PHASE0 sibling files it names
   (`FiniteOscillatorFluctuationTheorem.lean`, `SparseNoisyOscillatorThermodynamics.lean`,
   `SparseOscillatorFluctuationTheorem.lean`, `FinitePhaseGridGeneratorConsistency.lean`) all exist in
   `Foundation/Rung0_Substrate/`. My own grep for other in-tree files mentioning `ThermalJoint`/`JointCoherenceAscent`
   /`thermal_joint_dissipation`/`joint_coherence_ascent` found nothing outside the five known files (four targets +
   the base `JointCoherenceAscent.lean`) — no missed duplicate.

7. **SCOPE_OVERCLAIM — resisted.** Compared the manifest `claim.statement`, `LMHYP-0045.json`'s `statement`/
   `claim_ceiling`, all four Lean file headers' "HONEST SCOPE" sections, and `docs/COHERENCE_FIRST_FOUNDATION.md`
   §4/§8 against what §4 of this review confirmed is actually proven. All four surfaces are mutually consistent and
   none claims: the torus/Langevin limit, sparse moves, single-equilibrium convergence, unconditional Fiedler,
   coupling survival, sustained growth, or capability credit — each is explicitly disclaimed in at least the
   manifest, the hypothesis `claim_ceiling`, and the relevant Lean file's own header. The ledger doc's §8 table row
   reads "PROVEN (Lean); LMHYP-0045 formal Work pending" — accurate as of its last edit (this Work is what makes
   that Work non-pending; that is a status update for the ledger to absorb post-Decision, not a defect in the claim
   under review).

## Punches

- **P3-01** (documentation). `formal_check.json`'s `hostile_mutations[*].first_error` fields are truncated to 300
  chars of a raw temp-file path with no Lean diagnostic text, making the registered artifact alone useless for
  verifying mutation genuineness (the brief itself anticipated this). Recommend the checker capture the first
  `error:` *line* (not just a path substring) or a short diagnostic snippet, as it already does correctly for the
  main JSON's `build.log_tail`.
- **P3-02** (documentation/evidentiary weight). The registered build step reports `4.4s` for a `lake --no-cache
  build` of the four modules; this reflects local up-to-date oleans in `foundation-main`'s `.lake/build` from an
  earlier build, not a from-scratch type-check under time pressure. Not a defect — `--no-cache` correctly forbids
  only the remote cache — but the receipt alone cannot serve as "these four files were freshly elaborated at
  14:15:44Z"; that evidence instead comes from the (correctly fresh) axiom-probe and mutation `lake env lean` runs
  in the same artifact. Recommend the checker note explicitly (as this brief already does) that `build.seconds`
  is not fresh-elaboration evidence, to avoid a future reviewer misreading it as such.
- **P3-03** (documentation). `docs/COHERENCE_FIRST_FOUNDATION.md` §8's epistemic-ledger row for the Extensions still
  reads "LMHYP-0045 formal Work pending" — will need a one-line update to cite this Work/Decision once this review
  closes, so a future reader doesn't treat the claim as unregistered.

No P1 (narrowing) or P2 findings: every attack was resisted with direct, reproducible evidence (fresh `lake env
lean` axiom probe over 17 theorems, full untruncated re-elaboration of all 7 registered mutations plus one new
false mutation of my own, an independent numerics run on a different graph/grid/rate construction, and line-level
cross-checks of every load-bearing premise against its defining file). I found no false, vacuous, or overclaimed
statement, and no custody gap.
