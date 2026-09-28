# Prior art: joint coherence ascent extensions (LMHYP-0045 draft)

**Target claims** (one formal Work, LMHYP-0045 draft, rung 0; branch `claude/thermal-joint-ascent`
in `foundation-thermal/Foundation/Rung0_Substrate/`): (a) `ThermalJointCoherenceAscent.lean` —
noisy finite phase grid in detailed balance with the Gibbs law of the CURRENT couplings, joint
with an ensemble-alignment-driven bulk CLR drift; H-theorem, thermal free-capital ascent, bridge
identity, Hebbian-decay instance. (b) `JointCoherenceAscentExtensions.lean` — positivity invariance
of the bulk CLR; an abstract matched-mobility structural term keeping a generalized capital
monotone; a CONDITIONAL Fiedler instance. (c) `JointCoherenceConvergence.lean` +
`JointCoherenceConvergenceUC.lean` — capital bounded/convergent, dissipation integral bounded,
liminf D = 0, Barbalat's lemma, and (UC) D → 0 unconditionally; convergence to the equilibrium SET.

This goes beyond the builder's own `PRIOR_ART.md` (§1–10, base result LMHYP-0044 plus the
builder's thermal canon check) and beyond four independent modality sweeps (lean / ledger /
experiments / parent) already run for this task. It reports what those sweeps found, verified by
direct re-read of the ~15 highest-stakes items — both Lean disclaimers for (a), the LMHYP-0044
`claim_ceiling` and Decision `73082ce6`, the annealed-extinction cert table, the PHASE0
sibling-program audit and its uncited Lean siblings, the `image_le_of_deriv_right_lt_deriv_
boundary` grep-absence, the FiedlerEdgeIntegrity K3 counterexample and its Weyl-gap header, the
EXP-LT-218 journal entry, the canon-21 Borkar/LaSalle theorem, and `coherence_landscape_
manifold.md`'s Fisher-Rao/single-equilibrium claims. **All held up; none is dropped or corrected.**

---

## 1. Verdict first

**(a) Thermal joint ascent — not duplicated.** No file in `foundation-main` states or proves a
continuous-time joint `(q(t),k(t))` process in detailed balance with the *current* couplings'
Gibbs law. Two files explicitly disclaim exactly this object
(`TargetCausalTwoStepCLRJointProcess.lean`, `CLRCouplingFieldDynamics.lean`). Every reused
building block (H-theorem identity, free-energy bridge, Boltzmann-rate realizability) is
fixed-coupling; the joint, non-adiabatic statement is new. Two things should reshape the
*registration*, not the claim: a large, still-active, governed sibling formal program
(`OSCILLATORY_SYSTEM_REALIZATION`) builds directly adjacent finite-thermodynamics machinery and
independently names the torus/Fokker–Planck limit as its own open item (corroborates (a)'s "not
covered here," rather than being a gap in it); and a cert-enforced numeric result shows the
*annealed/mean-field* limit of a same-shaped coupling law has no fixed point at the operating
`r ≈ 6.92` — territory (a) does not enter (no timescale separation is assumed) but worth a
boundary footnote so it is not misread as covering that regime.

**(b) Positivity invariance — not duplicated.** The one Mathlib lemma both proofs use
(`image_le_of_deriv_right_lt_deriv_boundary`) appears nowhere else in `foundation-main`; the only
prior "coupling stays bounded" precedent (`ProjectedAscent.lean`) is a *projected* ascent with an
externally imposed wall, mechanically different from the intrinsically-derived bound here. Register
as claimed.

**(b) Conditional Fiedler instance — not duplicated, correctly scoped, but under-stated.** The
carried premises (eigenbranch existence/differentiability) are a real, named, repo-wide frontier
(`FiedlerEdgeIntegrity.lean`, `ModeMap.lean`). There is now a **proven Lean counterexample**
(`equalWeightK3_repeatedFiedler_edgeGap_not_unique`) showing the scalar edge-derivative is not
canonical at a repeated eigenvalue — a hard bound on the instance's extendability the current
honest-scope note doesn't name — plus a measured, independent empirical failure mode (EXP-LT-218,
corroborated by `mechanism_harvest_2026-09-26`) showing the Fiedler channel silently degenerates to
a disconnected-graph fallback under real pruning trajectories.

**(c) Convergence to the equilibrium set — not duplicated by any single source.** Its "no
single-equilibrium claim" scoping matches house style (`EP_GAP_LEDGER_2026-07-03.md` GAP 3, which
predates this file). The two nearest analogues are both different and both correctly *not* reused:
`LaSalle.lean` + `KuramotoFlowGlobal.lean` prove a **stronger**, fixed-coupling-only result (every
ω-limit point IS a critical point) but hit the state-dependent-metric obstacle for the joint
system; and the informal canon-21 (`21_coherent_learning_rule.md`) proves a **structurally
parallel** convergence-to-critical-SET result via Borkar/Kushner–Yin two-timescale stochastic
approximation + LaSalle, for a different (stochastic, K-only, timescale-separated) system, with its
own caveat that the separation assumption is postulated, not derived. This canon-21 result is the
most important missing citation — `PRIOR_ART.md` §8 itself flagged the `grep -i borkar` gap; this
sweep closes it. One correction to `PRIOR_ART.md` itself: line 14's "no Fisher/mobility metric
machinery anywhere in the tree... all empty except the amplitude-sector precedent" is too broad —
an informal Fisher-Rao metric *on K* (`g_FR(K) = R₀'(K) = 1 − R₀(K)² − R₀(K)/K`) already exists in
`coherence_landscape_manifold.md`, with a fixed-`c=1` single-global-equilibrium proposition
(`Proposition 2.1`) that is the natural precedent for, and boundary against, ever strengthening (c)
to a single-equilibrium claim. None of it is Lean-formalized (still the actual obstacle), so
`PRIOR_ART`'s conclusion stands once narrowed to "no *Lean-formalized* machinery."

**No collision on the registration itself** — no LMHYP-0045 record exists anywhere in the repo.

---

## 2. Scope searched

Built on the four prior modality sweeps (their own `scope_searched` fields are authoritative) plus
a targeted verification pass this session: both Lean disclaimers for (a) re-read at `foundation-
main` HEAD `2c85a41a`; the four target files' full headers + ~100 lines of body each at
`foundation-thermal` HEAD `f624b8b6`; `PRIOR_ART.md` (226 lines) and `README.md` in full;
`LMHYP-0044.json`'s `claim_ceiling` and Decision `73082ce6`'s full JSON verbatim;
`COHERENCE_FIRST_FOUNDATION.md:193-237` (today's 2026-09-28 Theorem-L correction);
`UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md:240-290` (annealed-extinction table);
`PHASE0_DECLARATION_AUDIT.md:1-10,260-290` plus confirming its four named Lean siblings exist;
`FiedlerEdgeIntegrity.lean:1-30,384-521` in full; a repo-wide grep for `image_le_of_deriv_right_
lt_deriv_boundary` (0 hits outside the branch); the EXP-LT-218 journal entry in full (34 lines,
wayfaring parent repo); `vortex_clr_equilibrium_theorem.md:1-40` and `coherence_landscape_
manifold.md:1-140` in full; canon-21 `21_coherent_learning_rule.md:600-720` plus `GENERAL_THEORY_
v1_maximalist_2026-08-13.md:109-125`; and a registration-slot check (44 existing hypothesis files,
no LMHYP-0045 collision) plus a `registry.yaml` grep confirming the stale `kuramoto_converges_to_
PLMs` title persists and the four target files have zero registry entries.

**Not independently re-opened** (relying on the sweeps' own reports): `experiments/lm_core/
reconciliation/v2_receipts/` (~250 dirs, the likeliest place for a closer duplicate prereg per the
builder's own flag); the other four `PHASE0_...` intake documents; `Rung1_EM_2D`/`Rung2_Matter_3D`;
any `lake build`/`#print axioms` run (source reads only, every pass including this one); git
history for a prior reverted attempt; whether `TorusHaarGibbsLimit.lean`/`SparseKuramotoGibbsLimit
Binding.lean`/`SparseNoisyOscillatorThermodynamics.lean` predate or postdate the thermal branch's
commits; the ~31 remaining hypothesis JSONs beyond keyword grep; `program/packets/`,
`program/architecture/`; canon-48 (`clr_two_timescale_formalization.md`) upstream of canon-21;
`bloom_doom_bridge.md`'s Kramers lineage; `experiments/fss/results/` (the underlying EXP-LT-218
data — only the journal narrative was read; the directory is absent from the current checkout).

---

## 3. Results that prove, disprove, clarify, or limit the question

**Limits (a):**
- `TargetCausalTwoStepCLRJointProcess.lean:1-16` — lean_proven (disclaimed scope). "This makes no
  joint detailed-balance, reversible-CLR, all-time field, or runtime claim" — a discrete two-jump
  history-lift, not an ODE. Verified by direct read.
- `CLRCouplingFieldDynamics.lean:1-13` — lean_proven (disclaimed scope). "Nothing here claims a
  joint all-time phase/coupling process" — an operator-split Euler step on an immutable
  `Parameters` value. Verified by direct read at fresh HEAD `2c85a41a`.
- `PHASE0_DECLARATION_AUDIT.md:260-290` — governance note: "reuse the declarations below; do not
  create parallel theories," names the torus Langevin/Fokker–Planck diffusion limit as its own open
  item. Verified: file exists with this text; its four named siblings
  (`FiniteOscillatorFluctuationTheorem.lean`, `SparseNoisyOscillatorThermodynamics.lean`,
  `SparseOscillatorFluctuationTheorem.lean`, `FinitePhaseGridGeneratorConsistency.lean`) exist in
  `Foundation/Rung0_Substrate/` and are absent from `PRIOR_ART.md` §10's citation list (which names
  only 3 of the family) — the largest single gap in the existing PRIOR_ART.md.
- `UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md:262-278` — computed, cert-enforced
  (`certs/annealed_extinction/annealed_extinction_cert.py`). Verified by direct read: the fully
  annealed Gibbs (mean-field, `c → R₀(K)`) limit of a same-shaped drift `η[R₀(K)² − 2K/r]` has NO
  fixed point for `r < 8.2023` and decays `K → 0` at `r* ≈ 6.92` — the same `r` the target's own
  companion numerics use (`check_joint_lyapunov.py`). Does not contradict (a); adjacent enough to
  warrant a boundary note.
- `GibbsEntropy.lean` (LT-18 core) — lean_proven. Single-scalar-β identities, no coupling vector or
  learning dynamics; confirms (a)'s own "covers no coupling learning" distinction.

**Limits (b, positivity):**
- Grep for `image_le_of_deriv_right_lt_deriv_boundary` across `foundation-main`: 0 hits outside the
  new files. Verified directly (own grep, this session).
- `ProjectedAscent.lean:106-131` (`saturated_ascent_tendsto_wall`) — lean_proven. A
  *projected/saturated* ascent with an externally imposed wall, mechanically different from
  `coupling_le_of_initial`'s bound, which is derived purely from the drift's own sign flip
  (`clrDrift_nonpos_of_ge`). Verified by direct read of both files.

**Disproves/limits (b, structural Fiedler):**
- `FiedlerEdgeIntegrity.lean:475-521` (`equalWeightK3_repeatedFiedler_edgeGap_not_unique`) —
  lean_proven, kind `.proven`. Verified by direct read of the full proof: equal-weight K3 has
  repeated least-positive eigenvalue 3, with two zero-sum unit eigenvectors giving squared edge-gap
  2 and 0 on the same edge {0,1} — the scalar edge-derivative used by `fiedler_coherence_ascent` is
  not canonical without the simple-eigenvalue hypothesis. Not cited in `PRIOR_ART.md` (predates the
  Extensions file).
- `FiedlerEdgeIntegrity.lean:1-30` ("MATHLIB FRONTIER") — verified by direct read: "Mathlib lacks
  the required Weyl / min-max machinery (`ModeMap.lean`)... branch existence... remain open,"
  matching (b)'s own honest-scope verbatim.
- `Fiedler.lean:16-26` (`fiedler_sum_zero`) — lean_proven. Confirms the canon structural channel is
  mean-centered/budget-neutral, genuinely different from (b)'s non-centered matched-mobility term.

**Do-not-do / limits (b, empirical):**
- `journal/theory/2026-09-03-exp-lt-218-kbulk-fss-noconverge.md` (wayfaring parent repo) —
  informative negative, EXP-LT-218, DEVELOPMENT tier. Verified by full read: "the stage-0c 'Fiedler
  channel' is the disconnected-graph fallback (λ₂ = 0, component labels) for 1249 of 1250 calls" —
  a concrete instance of the "persistence of simplicity along the trajectory" gap (b)'s own
  honest-scope names as unaddressed. Corroborated by `mechanism_harvest_2026-09-26/README.md:91-92`.
- Same entry: a per-bond max-norm convergence flag fired 0/16 at L=8 even after a 6× step-budget
  increase, because ~100 alive bonds flicker across a 1e-12 threshold, while aggregate `K_bulk` was
  already stationary from ~13k of 600k steps — relevant to how any future numeric check of
  (c-UC)'s `D(t)→0` claim should be gated (on the aggregate, not a per-unit flag).

**Near-duplicates/limits (c):**
- `21_coherent_learning_rule.md:612-722` (Theorem CLR-1, Corollary CLR-1a) — paper claim ("proved"
  in corpus conventions, not Lean-checked). Verified by direct read of the full proof text:
  projected two-timescale SA convergence of the actual CLR `K_n` to the critical set of the mean
  ODE, via Borkar (2008, Thm 2.1) + Kushner–Yin (2003, Thm 5.2.1) + LaSalle — same claim *shape*
  (equilibrium SET) as (c)/(c-UC), different (stochastic, timescale-separated, K-only) system.
- `GENERAL_THEORY_v1_maximalist_2026-08-13.md:119` — self-critical synthesis note. Verified: "only
  *local* optima are proved; the... timescale-separation assumption... [is] postulated, not
  derived." Bounds how much weight canon-21 can carry against (c).
- `coherence_landscape_manifold.md:31,109` — working paper (2026-03-08), informal. Verified by
  direct read: builds `g_FR(K) = R₀'(K) = 1 − R₀(K)² − R₀(K)/K`, a genuine Fisher-Rao metric on K
  (not the amplitude sector) — corrects `PRIOR_ART.md` line 14 to "no Lean-formalized machinery."
  Also proves `Proposition 2.1`, a single global equilibrium `K*(r)` for the fixed-`c=1` CLR flow by
  elementary monotone-crossing — the fixed-`c` precedent for the single-equilibrium claim (c)/(c-UC)
  decline to make for the joint system.
- `EP_GAP_LEDGER_2026-07-03.md:64-91` (GAP 3) — predates this task. Verified present: already
  treats "convergence to an isolated fixed point" as deliberately unproven, with "ω-limit ⊆
  {∇H=0}" as the only unconditional result — direct house-style precedent for (c)'s scoping.
- `LaSalle.lean:59-96` / `KuramotoFlowGlobal.lean:335-354` — lean_proven (relies on the lean-
  modality sweep, not independently re-verified line-by-line here, but consistent with the headers
  read directly). Stronger, fixed-coupling-only result; correctly not reused for the joint system.
- `docs/OPEN_DERIVATIONS.md:88-90` — stale: states the ascent law is "Lean-gated on LaSalle (not
  yet in mathlib)," now false (`LaSalle.lean` exists and is used directly). Flag for reviewers.

---

## 4. Mechanisms available

**Use (confirmed correct reuse, not duplication):**
- `FiniteMarkovThermodynamics.lean`, `FiniteNonequilibriumFreeEnergy.lean`,
  `FiniteNoisyOscillatorThermodynamics.lean` — the H-theorem, free-energy bridge, and rate-
  realizability blocks (a) reuses. Fixed-coupling only; the joint extension is the new content.
- `Bessel.R0_deriv_pos`, `R0_lt_one`, `R0_div_id_strictAntiOn` (Turán), `hasDerivAt_R0_zero` — every
  near-zero/antitonicity fact (b)/(c)/(c-UC) cite is pre-existing and correctly reused (no sharper
  `R0(K) ≤ K/2` bound exists anywhere, confirmed).
- `FiedlerEdgeIntegrity.lean`'s conditional Hellmann–Feynman bridge — correctly cited, not
  re-derived, for (b)'s Fiedler instance; its own header already names the same carried premises.

**Decline, with reason (confirmed correct declines):**
- `ProjectedAscent.lean`'s saturated-wall technique — declined for (c-UC)'s upper bound; the
  mechanism differs (externally imposed projection vs. intrinsic drift sign-flip).
- `LaSalle.lean` + `KuramotoFlowGlobal.lean`'s fixed-coupling machinery — declined for the joint
  system: packaging `(φ,K)` as one `Flow` on a fixed `InnerProductSpace` hits the state-dependent-
  metric obstacle; (c) instead proves the weaker, unconditional statement via monotone-bounded-
  capital + a from-scratch Barbalat's lemma — confirmed the first formalization of Barbalat
  anywhere in this codebase (0 other hits, own grep).
- `StrongPLMBasin.lean`'s Gronwall single-limit-point technique — available for a different flow but
  needs supplied strong-monotonicity + forward-invariance not established here; correctly not
  attempted, corroborating the "Łojasiewicz-type, out of scope" note.
- Canon-21's Borkar/Kushner–Yin machinery — not directly reusable (different, stochastic system; not
  Lean-formalized) but should be *cited* as the nearest structural analogue.

---

## 5. Duplicates and near-duplicates

- **None of (a)/(b)/(c) duplicates any closed, granted, or Lean-proven result.** LMHYP-0044
  (Decision `73082ce6`) explicitly excludes "positivity invariance of the couplings" and
  "convergence to joint equilibria" from its grant — the exact boundary licensing (b)/(c). Verified
  verbatim in both the `claim_ceiling` and `credit_effects[0].statement`.
- **Near-duplicate, structural, for (c):** canon-21 Theorem CLR-1/Corollary CLR-1a — same claim
  shape, different system; should be cited and distinguished at registration (the `grep -i borkar`
  gap `PRIOR_ART.md` §8 named; this sweep closes it).
- **Name-collision risk, not content duplication:** "joint phase/CLR" is already attached to a
  sealed, different object — a discrete two-step Markov "CLR joint process"
  (`TargetCausalTwoStepCLRJointProcess.lean`, Phase-41, audit status `sealed`), with five
  `*joint_process*opaque_audit.json` manifests under this name family. Disambiguate at registration.
- **Name-collision risk:** `LT_MAP.md:216` titles LT-192 "Thermal CLR: Coherence Learning at Finite
  Temperature" (external canon/papers tree) — referenced only in one stub row here, content
  unverified beyond the stub. Disambiguate from (a) in the write-up.
- **Adjacent, not duplicate:** the sibling `OSCILLATORY_SYSTEM_REALIZATION` program builds directly
  adjacent finite-thermodynamics machinery under an explicit "do not create parallel theories" note.
  (a) does not duplicate it (joint phase+coupling vs. fixed-coupling realism layers) but should cite
  it by name.

---

## 6. Do-not-do constraints

- **Do not** treat (a)'s torus-diffusion-limit and sparse-local-moves gaps as self-declared only —
  they are named, still-open items in a larger, governed, actively-audited sibling program; cite it
  rather than re-disclaiming the same gap in isolation.
- **Do not** assume the thermal instance's ensemble-alignment drift is safe in the fully-annealed/
  mean-field limit at `r ≈ 6.92` — the cert-enforced table shows no fixed point below `r < 8.2023`
  there. (a) does not enter that regime, but the registration should say so explicitly.
- **Do not** assume the conditional Fiedler instance's simple-eigenvalue/eigenbranch premise
  persists along a real, pruning-driven trajectory without verifying the coupling graph stays
  connected and simple — a measured, not hypothetical, failure mode (EXP-LT-218: 1249/1250
  disconnected-fallback calls under pruning).
- **Do not** cite `ProjectedAscent.lean`'s wall technique as precedent for (c-UC)'s coupling upper
  bound; the mechanisms differ.
- **Do not** claim canonicity of the Fiedler edge-derivative at a repeated eigenvalue without the
  simple-eigenvalue hypothesis — a proven Lean counterexample exists.
- **Do not** state flatly that no Fisher/mobility-metric machinery exists anywhere in the tree (as
  `PRIOR_ART.md` line 14 does) — an informal one exists on K itself; narrow to "no Lean-formalized."
- **Do not** gate a future numeric check of (c-UC)'s `D(t)→0` claim on a strict per-bond threshold
  flag; verify the aggregate dissipation or capital plateau instead (EXP-LT-218's own diagnosis).
- **Do not** let "joint phase/CLR" terminology collide unremarked with the sealed Phase-41 usage.

---

## 7. Consequences for the design

1. **Cite the sibling `OSCILLATORY_SYSTEM_REALIZATION` program** in (a)'s prior-art/honest-scope
   section, both to satisfy its own governance note and to strengthen the "torus diffusion limit not
   covered" disclaimer with external corroboration.
2. **Add one boundary sentence to (a)'s honest scope** distinguishing the theorem (no timescale
   separation assumed) from the fully-annealed/mean-field limit, where a cert-enforced result shows
   no fixed point at the operating `r`.
3. **Strengthen (b)'s Fiedler honest-scope note**: name the proven repeated-eigenvalue non-
   canonicity counterexample explicitly (not only "eigenbranch existence assumed"), and add a
   do-not-infer-runtime-persistence line citing the measured EXP-LT-218 degeneration. This narrows
   what a reader could mistakenly infer, not what is actually proved.
4. **Cite and distinguish the canon-21 Borkar/LaSalle result in (c)'s registration**, closing
   `PRIOR_ART.md` §8's own flagged gap, rather than leaving a reviewer to find it unacknowledged.
5. **Correct `PRIOR_ART.md` line 14's overbroad claim** to "no Lean-formalized [metric] machinery" —
   the substantive obstacle for (c) is unchanged, but `coherence_landscape_manifold.md` is worth
   citing as a reparametrization-trick template and as the reason a future single-equilibrium
   strengthening of (c) is not obviously hopeless.
6. **Flag `docs/OPEN_DERIVATIONS.md`'s stale LaSalle line** so a reviewer does not cite it against
   the convergence claims.
7. **Disambiguate "joint" terminology** from the sealed Phase-41 process and the LT-192 stub.
8. **No change to the claim ceiling's substance is required** beyond item 3 (which narrows, not
   removes, part of (b)'s Fiedler scope note); (a) and (c) are supported as drafted, with the added
   citations/boundary notes above.

---

## 8. Completeness critique

- No `lake build`/`#print axioms` was run on any cited lemma in this pass or any of the four prior
  sweeps — every "blessed three axioms" claim is trusted from doc headers and the builder's own §9
  report, not independently re-verified.
- `experiments/lm_core/reconciliation/v2_receipts/` (~250 dirs) was not opened — flagged by the
  builder's own `PRIOR_ART.md` §8 as the likeliest place for a more direct duplicate prereg.
- The relative timestamps of `TorusHaarGibbsLimit.lean`/`SparseKuramotoGibbsLimitBinding.lean`/
  `SparseNoisyOscillatorThermodynamics.lean` against the thermal branch's commits were not checked —
  if they postdate it, the PHASE0-program citation in §7.1 softens from "prior art" to "concurrent
  related work," though the citation recommendation itself still holds.
- `Rung1_EM_2D`/`Rung2_Matter_3D` were not searched, on the same unverified assumption as the
  underlying sweeps that a substrate-only claim has no higher-rung prior art.
- git history was not searched in this pass for a prior, reverted attempt at this content; the
  "experiments" sweep ran keyword-filtered `git log --all` greps and reported none, not reproduced
  here.
- EXP-LT-218 was verified from its journal narrative only; `experiments/fss/results/` (the
  underlying data) was not located in the current `foundation-main` checkout.
- Canon-48 (`clr_two_timescale_formalization.md`, upstream of canon-21) and `bloom_doom_bridge.md`'s
  Kramers lineage were located but not opened — both plausible sources of further context for (a)'s
  barrier framing and (c)'s convergence lineage.
- This note verified the ~15 highest-stakes findings by direct re-read; the remaining ~50
  lower-stakes findings across all four sweeps (context/clarifies items, negative-search results,
  most `mechanism_available` citations not listed in §4) were not independently re-opened and are
  reported here only insofar as consistent with what was directly verified.
