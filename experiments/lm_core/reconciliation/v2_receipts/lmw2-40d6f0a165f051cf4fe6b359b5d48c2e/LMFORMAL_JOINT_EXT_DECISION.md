# Independent adjudication: LMFORMAL_JOINT_ASCENT_EXTENSIONS_V1 (LMHYP-0045, formal, max_rung 0)

**Adjudicator**: fresh-lm-core-evidence-adjudicator (distinct from producer `codex-retention-builder-v1-4`
and from software reviewer `fresh-lm-core-software-referee`; independent of both).

**Evidence root**: `/Users/parzival/workspace/foundation-review-joint-ext`, clean working tree, `HEAD = 0458c780`
(verified `git status` clean, no modifications made).

**Disposition: COMPLETE — grant at ceiling.**

## Evidence checked

1. **Manifest** (`experiments/lm_core/formalization/joint_ascent_extensions/research_manifest_joint_ascent_extensions.json`):
   claim `lmhyp-0045-joint-ascent-extensions-v1`, `max_rung: 0`. Read the claim statement and NOT-granted clause verbatim.

2. **Registered result** (`.../artifacts/registered/formal_check.json`):
   - `verdict: "FORMAL_CHECK_PASS"`, `build.returncode: 0`.
   - `axioms.all_blessed: true`, `axioms.theorem_count: 63`, every one of the 63 bases exactly
     `["Classical.choice", "Quot.sound", "propext"]` (the blessed three) — checked the full `bases` map, not a
     sample.
   - `hostile_mutations`: all 7 (`C1_capital_bound_without_quarter_r`, `E1_positivity_without_decay`,
     `E2_structural_wrong_sign`, `T1_thermal_negative_sigma`, `T2_bridge_plus_negentropy`,
     `U1_coupling_bound_min`, `U2_ratio_limit_one`) show `failed_as_required: true`, `returncode: 1`.
   - Independently re-hashed `formal_check.json` on disk: `2610533ca7bc9ba5470f41f748510b3f08bbde9cafcdfa9ac40b5c3716606405`,
     matching the candidate's `content_inventory[0].sha256` exactly.

3. **Source sha bindings** — independently re-shasummed all four files in the evidence tree and compared byte-for-byte
   against the claim statement:
   - `ThermalJointCoherenceAscent.lean`: `44f2717a23d747b3c9387dfeecdf1c3a4d90d975ce15db4134cb044b16712e40`, 21398 bytes — match.
   - `JointCoherenceAscentExtensions.lean`: `b2402846f8eab6762ee4e8fb6c43075cf09531a5afdd88e25ad3bf5824b104a5`, 36123 bytes — match.
   - `JointCoherenceConvergence.lean`: `201ec3b8e21614de7256a8dad3e612915584561954204b027a5ae5d6e28f7de5`, 30588 bytes — match.
   - `JointCoherenceConvergenceUC.lean`: `03ab5bb2d219124aa4186305a5a08f57d67e402cd6ff34d8be882aab82ece46e`, 19709 bytes — match.
   All four sha256/byte pairs are exact matches to the manifest claim, the WorkSpec `claim_ceiling`, and
   `formal_check.json`'s own `modules[*].source_sha256`/`bytes`.

4. **Headline theorem statements** (read directly from source, not taken on the review's word):
   - **Thermal**: `thermal_joint_dissipation` (line 130) takes `hbal : rates.DetailedBalance (gibbs T c (k t))` —
     evaluated at the *current* coupling `k t`, not a fixed/initial value — and concludes
     `HasDerivAt (fun s => thermalCapital T U c (q s) (k s)) (T * rates.entropyProduction p + ∑ e, mob(k t e) * (u(k t e) - meanAlign c p.probability e)^2) t`.
     The bulk-A_K instance `thermal_joint_coherence_ascent` (line 198) specializes to `clrMobility η` / `clrCostSlope r`
     and additionally concludes `0 ≤ deriv (...) t` — i.e., the claimed `d/dt[⟨A⟩+T·S-ΣU] = T·σ + Σ η R0(U'-⟨c⟩)² ≥ 0`.
     This matches the claim text exactly, including "current couplings" and "fixed T > 0" (`hT : 0 < T`).
   - **Convergence**: `joint_coherence_convergence` (line 454) takes only `h0 : ∀e, 0 < k 0 e` (positive initial
     couplings) and `hφ`/`hk` holding as `HasDerivAt` facts for all `t ≥ 0` (global existence assumed, not proved —
     matches claim text verbatim), `hr : 0 < r`, and concludes positivity-for-all-t, capital `Tendsto ... (𝓝 L)`
     bounded by `m·capBound r`, the dissipation integral bound, and "frequently small" dissipation.
     `joint_dissipation_tendsto_zero` (line 400) closes the loop via `barbalat` (line 412, calling the registered
     `barbalat` lemma directly) to get full `Tendsto (dissipation ...) atTop (𝓝 0)`. Matches "boundedness and
     convergence of the free capital, integrability of the dissipation, Barbalat's lemma, and dissipation → 0 from
     positive initial couplings (r > 0)" exactly.
   - **Fiedler instance** (spot-checked since it's the most conditional claim): `fiedler_coherence_ascent` (line 512)
     requires `IsSimpleFiedlerEigenpair`, `HasFDerivAt Λ L (k t)`, and per-edge `DifferentiableEdgeEigenbranchAt` +
     `hbranch`/`hnorm` — exactly "conditional on a supplied simple differentiable eigenbranch," nothing stronger
     (no persistence-of-simplicity over an interval, no eigenbranch-existence proof) smuggled in.

5. **WorkSpec/Candidate/receipt chain**: `work_spec` (`8f3c8a28...`) claim_ceiling matches manifest verbatim;
   `candidate` (`bc2e094e...`) `clean_main_seal.is_clean: true`, `status_porcelain_bytes: 0`; `content_inventory`
   sha256s independently reproduced above; `focused_receipts[0].passed: true`, `exit_code: 0`; operational receipt
   file independently re-read and cross-checked field-for-field against the candidate object. Role separations
   satisfied and independently confirmed: author `codex-retention-sensitivity-v12-author`, producer
   `codex-retention-builder-v1-4`, software reviewer `fresh-lm-core-software-referee` — three distinct actors/sessions,
   and the review object's own `independence` block (`actor_is_distinct`, `role_is_permitted`, `session_is_distinct`
   all `true`) corroborates this. I am a fourth, distinct decision-maker role.

6. **Review** (`LMFORMAL_JOINT_EXT_REVIEW.md` / `_FIELDS.json`, verdict `PASS`): seven attack vectors (CUSTODY,
   AXIOM_AND_ESCAPE_AUDIT, MUTATION_GENUINENESS, STATEMENT_FIDELITY, VACUITY_AND_NUMERICS, PRIOR_ART_COVERAGE,
   SCOPE_OVERCLAIM), all resisted with reproducible, line-cited evidence: the reviewer independently re-ran
   `#print axioms` on 17 theorems (own `lake env lean` run, not just trusting the registered artifact), re-elaborated
   all 7 hostile mutations with untruncated errors plus one additional self-constructed false mutation, and ran an
   independent numerics check on a *different* graph topology/grid/rate construction than the in-tree reference
   script. This is materially more thorough than the minimum the WorkSpec required (`required_review_kinds:
   ["software"]` only). I did not find any defect the reviewer missed.

7. **Sources / prior art / ledger**: spot-checked `PRIOR_ART_EXTENSIONS.md`'s verdict section and
   `docs/COHERENCE_FIRST_FOUNDATION.md` line 226/391 — both consistent with the review's account, including that
   the ledger's §8 row still reads "LMHYP-0045 formal Work pending" (confirms P3-03 is accurate and is a pending
   post-Decision update, not a defect in the claim).

## Do the three P3 punches narrow the claim?

No — all three are documentation/evidentiary-presentation findings, not defects in what was proven:

- **P3-01**: `formal_check.json`'s `hostile_mutations[*].first_error` fields are truncated to a 300-char temp-file
  path with no Lean diagnostic text. This is a checker-output presentation gap; the reviewer independently
  re-elaborated all 7 mutations with full error output and confirmed each is genuinely mathematically false — the
  underlying mutation-genuineness fact is established, just not legible from the registered artifact alone.
- **P3-02**: the registered `build.seconds: 4.4` reflects `lake --no-cache build` finding already-fresh local
  oleans, not a from-scratch build; `--no-cache` only forbids the *remote* Mathlib cache. Correct `lake` behavior,
  not evidence of a skipped build — the load-bearing freshness evidence is the axiom-probe and mutation
  `lake env lean` runs, which cannot reuse oleans for throwaway scratch files and did run at registered wall-clock
  times.
- **P3-03**: the ledger doc's epistemic-table row is stale pending this Decision — a housekeeping item, explicitly
  scoped in the brief as a post-Decision follow-up, not a finding against the claim.

None of the three touches the theorem statements, the axiom bases, the mutation outcomes, or the sha bindings —
they are all "the registered receipt could self-document better," not "what was proven is other than claimed."
I independently re-derived the same conclusion by reading the source theorems directly (§ Evidence checked, item 4)
rather than relying on the review's transcription.

## Disposition

**Complete — grant at ceiling** (`max_rung 0`) for `lmhyp-0045-joint-ascent-extensions-v1`. The registered evidence
(FORMAL_CHECK_PASS; 63 theorems, all axiom bases within the blessed three; 7/7 hostile mutations failing to
elaborate) plus the PASS software review, independently spot-checked against the four exact source shas and against
the theorem statements themselves, establishes the claim exactly as stated in the manifest — no more, no less. I
found no defect the referee missed, no overclaim, no vacuity, and no custody gap.

## What is granted

At the exact, sha-pinned sources listed above, under the pinned Lean toolchain:
- The thermal joint dissipation identity and ascent (finite alphabet, complete-support detailed-balance rates at the
  *current* couplings, fixed `T > 0`), the thermal equilibrium bridge, and the Hebbian-decay instance.
- Positivity invariance of bulk-CLR couplings, the matched structural term, and the Fiedler instance conditional on
  a supplied simple differentiable eigenbranch.
- Convergence of the deterministic joint flow to its equilibrium set: capital bounded and convergent, dissipation
  integrable and tending to zero (via Barbalat), for `r > 0`, positive initial couplings, global solutions assumed.

## What is NOT granted (repeated verbatim from the manifest)

"This grants no claim about the torus/Langevin limit, sparse moves, heterogeneous frequencies, amplitudes, the canon
composite C = I_phi * rho, single-equilibrium convergence, omega-limit invariance, the unconditional Fiedler instance
or persistence of simplicity, coupling survival (ascent is compatible with extinction), sustained growth, empirical
validation, or capability credit."

## Follow-ups

- **P3-01**: checker (`experiments/lm_core/formalization/joint_ascent_extensions/formal_check.py`) should capture the
  first Lean `error:` line/diagnostic snippet for hostile mutations, not just a truncated temp-file path, so future
  reviewers can verify mutation genuineness from the registered artifact alone.
- **P3-02**: document in the checker or manifest that `build.seconds` reflects `lake --no-cache build` against
  possibly-warm local oleans and is not evidence of "freshly elaborated at this instant" — the axiom-probe/mutation
  `lake env lean` runs are the freshness evidence, not the build step.
- **P3-03**: after this Decision closes, update `docs/COHERENCE_FIRST_FOUNDATION.md` §8's epistemic-ledger row (line
  391, and the related line 226) from "LMHYP-0045 formal Work pending" to cite this Work/Decision as closed, so a
  future reader does not treat the claim as unregistered.
