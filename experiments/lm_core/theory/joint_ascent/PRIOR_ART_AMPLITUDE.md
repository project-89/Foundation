# Prior art: amplitude joint ascent and driven capital balance (LMHYP-0046 draft)

Target: `Foundation/Rung0_Substrate/AmplitudeJointCoherenceAscent.lean` (unregistered theory, current
HEAD). Builder notes: `PRIOR_ART_SL.md`, `check_amplitude_joint.log`/`.py`. This supersedes neither;
it extends the builder's own canon check with independently verified citations, the parent
repository, and a fresh check of the ledger (docs, prereg, program claims, decisions). Four modality
sweeps (lean, ledger, experiments, parent) were run beforehand; the 12 most load-bearing findings
below were independently re-opened and verified against the actual source in this pass. One error
was found and corrected (§8).

## 1. Verdict first

**T1 (abstract joint descent).** Answered, not contradicted. No abstract, arbitrary-`E(x,k)`,
mobility-weighted joint-descent theorem exists anywhere in Foundation before this file — the only
"mobility"-weighted coupling-gradient family in the kernel is the phase-only `JointCoherenceAscent`
lineage. T1 reduces, in the no-coupling / autonomous case, to the already-proven abstract primitive
`Ascent.lean:gradientFlow_hasDerivAt` (`d/dt H(φ(t)) = -‖∇H‖²`), which is itself already lifted to a
"capital ascends" statement by `UniversalCoherenceProduction.lean` — but with a *multiplicative*
`(-H)·richness` capital, not T1's *additive* `-(E+ΣU)` free capital. T1 is new; it should cite
`Ascent.lean` as its reduction and flag, rather than silently coexist with, the second
"capital ascends along gradient flow" lineage already in the kernel.

**T2 (driven capital balance / "first law").** Answered, not contradicted, not a duplicate, but its
own in-file citation is inaccurate. `COHERENCE_FIRST_FOUNDATION.md` §4 currently has no "driven
extension" subsection under Theorem L — I re-read §4 in full and it stops at the undriven
LMHYP-0044/0045 extensions (noise, positivity, structural, convergence); the Lean file's
`node_driven_joint_balance` cites "§4 (Theorem L, driven extension)" as if that text already exists.
It does not yet. This is a citation-forward reference that should be fixed at or before registration
(either by adding the driven paragraph to §4 first, or by citing the Lean file itself, not the doc, as
primary). Substantively, no other driven/non-autonomous abstract gradient-flow "first law" exists in
the kernel (a fresh grep for `driven|Driven` across `Rung0_Substrate` turns up nothing generic besides
this file and its already-completed thermal sibling). T2 does not contradict
`CoherenceCapitalThermodynamics.lean`'s `noInput_capitalChange_nonpositive` — verified directly: that
bound is on a negentropy-*calibrated* capital under an explicit calibration hypothesis, a different
object from T2's uncalibrated relaxation Lyapunov function. It is adjacent to, but does not close, the
open program claim `PHY-NEGENTROPY-ACCOUNTING.json` (P0, frontier, next_obligation asks for exactly a
driven-oscillator first-law experiment with Joule-level bookkeeping) — T2 proves a power balance, not
Joule/bit-calibrated bookkeeping, so it should cross-link, not claim to close, that program item.

**T1′ (Stuart–Landau instance).** Answered, not contradicted, genuinely new, but sits directly against
a named canon boundary. `StuartLandauReciprocalCLR.lean`'s own node record
(`node_slFlow_eq_neg_grad_add_residuals`, verified directly) states its scope as "pointwise
decomposition, not a joint potential or descent theorem" — confirming no prior joint state/parameter
potential for SL units existed. The seam prereg (`STUART_LANDAU_CLR_SEAM_PREREG_V1.md` §3, §6,
verified directly) explicitly defers exactly this: "Do not substitute amplitude-weighted coherence
into CLR in this lane... [such a learning law] requires a new preregistration and theorem family," and
lists "a joint state/parameter potential not actually proved" among forbidden claims. §8's
registration gate names exactly three authorized files (`StuartLandauReciprocalCLR.lean`,
`StuartLandauEnergyRate.lean`, `StuartLandauNoPotential.lean`) — `AmplitudeJointCoherenceAscent.lean`
is outside that gate, confirming it needs its own fresh registration, not an amendment. LMHYP-0044 and
LMHYP-0045's own Decision statements (73082ce6, c6165b9f — grep-verified against the report files
directly) both end "NOT granted: ... amplitudes ..." — independently confirming amplitudes were
deliberately excluded from the two already-completed grants this extends. `StuartLandauNoPotential.lean`
(re-read in full) proves no global C² potential exists once couplings are asymmetric or rotation/
nonisochrony (ω or c ≠ 0) is present — this is not a competitor to T1′, it is the exact boundary that
makes T1′'s restriction to real-symmetric, ω=c=0 couplings *necessary*, not merely conservative.

**Duplicates:** none. **Near-duplicate (not a proof, but reusable):**
`StuartLandauReciprocalCLR.lean:410-463` already defines `amplitudeWeightedCoherence u v := ⟪u,v⟫`
and proves, for `u = r•unitVec(φ), v = s•unitVec(ψ)`, `⟪u,v⟫ = r·s·cos(φ-ψ)` — algebraically the
target file's `ampAlign` (`x_s x_d + y_s y_d`). Verified directly at lines 415-417 and 458-463. This is
a single-bond, non-indexed, non-dynamical definition, not a joint-potential proof, so it does not
weaken the verdict, but the Lean file should derive `ampAlign` from
`amplitudeWeighted_amplitudeCarrier` instead of re-deriving the polar identity, and should disambiguate
its name from the *unrelated* `I_φ` = "amplitude-weighted PAS" in `Capital.lean`.

**Numerical (runaway) finding:** genuinely new to the kernel. A fresh grep across
`foundation-main/Foundation` for `runaway|confinement|hebbian|quartic|sextic` returns nothing on point.
No Lean file, doc, or experiment log anywhere in the Foundation kernel already states or analyzes
Hebbian coupling-amplitude runaway for this bulk-CLR law. It is, however, not new to the *broader*
program: the parent repo (non-Lean, informal/empirical layer — see §8) already knows the mirror-image
instability ("amplitude death"/collapse under the *canon* A_a law) and a design-stage decay term
(`resonance-model.md` Eq. 5) anticipating exactly this class of runaway, neither of which is a proof
and neither of which duplicates the Lean numerics.

## 2. Scope searched

Read in full: the target file's doc header (lines 1-63) and Sections 1-4 of its body;
`PRIOR_ART_SL.md`; `check_amplitude_joint.log`; `check_amplitude_joint.py` (constants and integration
method). Independently re-opened and verified (not merely trusted from the sweep tables) 12
load-bearing locators spanning both repos: `StuartLandauReciprocalCLR.lean` (amplitude-weighted
coherence definitions lines 400-470, and the scope-fenced node record lines 572-587);
`JointCoherenceConvergence.lean:140-179` (`capBound`, `bond_capital_le`, `freeCapital_le` — the exact
mechanism that fails to transfer); `StuartLandauNoPotential.lean` (full no-go theorem, lines 1-100);
`Capital.lean` (header, lines 1-30 — circular canon ascent law); `STUART_LANDAU_CLR_SEAM_PREREG_V1.md`
§3/§6/§8 (lines 90-190 — forbidden claims and the three-file registration gate);
`organism.py:55-72` (`Body` dataclass defaults) cross-checked against `gate.py`, `gate_w1.py`, and
`smoke_2s.py`'s actual registered `ORG`/`BODY` dicts (all three set `g_h=1.0, s6_h=1.0`, confirming the
class *default* `g_h=-1.0, s6_h=0.0` is a real but latent footgun, not the registered configuration);
the LMHYP-0044/0045 Decision reports' verbatim "NOT granted" clauses (grep-verified against
`LMFORMAL_JOINT_DECISION.md` and `LMFORMAL_JOINT_EXT_DECISION.md`); `PRIOR_ART.md` §9 point 5 (the
precise `𝒞 ≤ Σk_e - ΣU(k_e)` phase-only boundedness mechanism, keyed to `cos ≤ 1`); the r≈6.92/
r<8.2023 numeric coincidence, cross-checked directly against `check_amplitude_joint.py:21`
(`R = 6.92`) and `PRIOR_ART_EXTENSIONS.md:38,128,249`; and `COHERENCE_FIRST_FOUNDATION.md` §4
(lines 190-240, full — confirmed no driven-extension text exists yet, and located the file's own
forward-pointing citation of it at line 456). Beyond these, relied on the four supplied modality
sweeps' broader coverage (kernel-wide greps for `mobility`, `Hermitian`, `Oja`/`BCM`, `first law`;
the parent-repo canon axioms A4-A8, the resonance-model design doc, the two amplitude-collapse journal
entries, and LT-42's K-budget normalization cost result), which this pass did not re-verify line by
line but which are consistent with, and in several places corroborated by, what was independently
checked here. Read-only; no `lake build`, no git-history search beyond what the sweeps already report,
no external web search (Phasor Agents / Kuramoto-attention / Oja / BCM are from-knowledge citations,
flagged as such, one of them corrected below).

## 3. Results that prove, disprove, clarify, or limit the question

| Relation | Locator | Status | Note |
|---|---|---|---|
| limits | `StuartLandauReciprocalCLR.lean:579-582` (`node_slFlow_eq_neg_grad_add_residuals`) | verified | scope fence says "not a joint potential or descent theorem" — confirms the gap T1′ fills |
| limits | `StuartLandauNoPotential.lean:1-92` | verified | no global C² potential once `K` asymmetric or ω/c ≠ 0 — makes T1′'s restriction necessary, not optional |
| do_not_do | `STUART_LANDAU_CLR_SEAM_PREREG_V1.md:104-105,161` | verified | "requires a new preregistration and theorem family"; forbids "a joint state/parameter potential not actually proved" |
| limits | Decisions 73082ce6, c6165b9f ("NOT granted") | grep-verified against report files | both already-completed grants explicitly exclude amplitudes |
| clarifies | `JointCoherenceConvergence.lean:148-178` (`capBound`, `freeCapital_le`) | verified | phase-only boundedness is algebraically keyed to `cos ≤ 1`; not a generic "confinement," so amplitude unboundedness is the exact, named failure of this specific lemma once `c` is replaced by the unbounded `x_sx_d+y_sy_d` |
| clarifies | `PRIOR_ART.md:153-159` (§9 point 5) | verified | states the same mechanism as `𝒞 ≤ Σk_e - ΣU(k_e)`, maximized over `k` — a second, independent statement of the identical bound |
| disproves | `foundation-main/Foundation` grep `runaway|confinement|hebbian|quartic|sextic` | verified near-empty | no prior in-kernel analysis of this failure mode |
| do_not_do | `organism.py:63-65` (`Body` defaults `g_h=-1.0, s6_h=0.0`) vs. `gate.py:60`/`gate_w1.py:54`/`smoke_2s.py:27` (`g_h=1.0, s6_h=1.0`) | verified | the class *default* sits in the runaway regime; all three registered/gate configs override to the confined regime — a real footgun independent of any proof |
| near_duplicate | `StuartLandauReciprocalCLR.lean:415-417,458-463` (`amplitudeWeightedCoherence`, `amplitudeWeighted_amplitudeCarrier`) | verified | algebraically identical to `ampAlign`; reusable, not a prior proof |
| context | `Capital.lean:1-27` | verified | canon `C=I_φ·ρ` ascent law (Thm 7.1) is recorded CIRCULAR; T1/T1′/T2's additive `𝒞=-(E+ΣU)` is a structurally different, unconnected object — three non-equivalent "capital" lineages now coexist in-tree (canon product, JointCoherenceAscent-family additive, CoherenceCapitalThermodynamics negentropy-calibrated) |
| clarifies | `COHERENCE_FIRST_FOUNDATION.md:190-240` | verified | no "driven extension" text exists under §4 yet; the target file's own `paper :=` citation at line 456 is forward-pointing |
| context | `check_amplitude_joint.py:21` (`R=6.92`) vs. `PRIOR_ART_EXTENSIONS.md:128` (`r*≈6.92`, no fixed point below `r<8.2023`) | verified | identical constant; the numeric companion's mean-field parameter matches a known phase-only extinction boundary from the sibling LMHYP-0045 work — whether the amplitude channel's runaway is entangled with that phase-only instability at the same `r` is not addressed by the numerics and is a genuine open question, not a proof either way |

## 4. Mechanisms available (not yet used by the target file, candidates for future work)

- `Ascent.lean:gradientFlow_hasDerivAt` — the pure Hilbert-space chain-rule lemma T1 reduces to when
  `m≡0` and `E` is autonomous; not currently cited by the file as its abstract building block.
- `JointCoherenceAscentExtensions.lean`'s positivity-invariance technique (linear-barrier comparison,
  discharging `hpos`) is a candidate route to close T1′'s "positivity of couplings is a hypothesis"
  gap, though its `|c|≤1`-keyed argument does not transfer as-is (consistent with the file's own
  honest-scope note).
- `ProjectedAscent.lean:saturated_ascent_tendsto_wall` (verified directly, lines 1-45) — an
  already-proven "monotone ascent bounded by an externally imposed wall converges to the wall" lemma.
  Mechanically different from a Landau-potential-derived (intrinsic) bound — it needs an *external*
  wall, not a sextic term — but a candidate mechanism for a future projected/saturated version of the
  amplitude-weighted CLR.
- `LT-42` (parent repo, `multiscale_clr_convergence.md`, per the supplied sweep, not independently
  re-verified here) already implements and *costs* a K-budget normalization for phase-only CLR
  (estimation error grows as `Ω(N/B)`, vacuous at large `N`). If cited, this is a sharper, in-repo,
  costed precedent than the generic "Oja/BCM is classical, cited from knowledge" line currently in
  `PRIOR_ART_SL.md` — worth naming as a caution that confinement/normalization fixes are not free.
- `BridgeLohe.lean` (non-abelian/Hermitian coupling energy as an induced-metric gradient flow) and
  `Zeeman.lean`/`DELTA_QUESTION_2026-07-08.md` (a Hermitian phase-twist `J·e^{iδ}` splitting into two
  independently EP-trainable pieces) are the nearest worked instances for the file's own disclosed gap
  ("Hermitian couplings ... no instance is spelled out here").

## 5. Duplicates and near-duplicates

No duplicate of T1, T2, or T1′ exists anywhere searched (Foundation kernel, ledger, or parent repo).
The one near-duplicate is `amplitudeWeightedCoherence`/`amplitudeWeighted_amplitudeCarrier` in
`StuartLandauReciprocalCLR.lean` (§1/§3 above): same observable, single-bond, no energy/dynamics
context, not a joint-potential proof. It should be cited and reused, not re-derived, and its name
should be disambiguated from `Capital.lean`'s unrelated `I_φ` ("amplitude-weighted PAS").

## 6. Do-not-do constraints

- Do not present this as an amendment to the Stuart-Landau seam prereg (LMHYP-0016) — the seam
  registration gate names exactly three files and explicitly defers this theorem family to a fresh
  registration (verified, §1/§3).
- Do not claim T1′ contradicts or supersedes `StuartLandauNoPotential.lean`'s no-go result — T1′'s
  restriction to real-symmetric, ω=c=0 couplings is exactly the boundary that theorem draws, not an
  independent simplification (verified).
- Do not claim the driven "first law" (T2/T1′-4) is an efficiency bound, a Joule-calibrated energy
  balance, or a resolution of the open `PHY-NEGENTROPY-ACCOUNTING` program claim — it is a power
  balance for a relaxation Lyapunov function only (consistent with the file's own honest-scope note,
  independently confirmed against `CoherenceCapitalThermodynamics.lean`).
- Do not claim boundedness, convergence, or "healthy" long-run behavior for the amplitude-weighted CLR
  without sextic confinement (or another explicit mechanism) — the quartic-only regime provably runs
  away, and the phase-only convergence apparatus (`JointCoherenceConvergence*.lean`) is algebraically
  tied to `cos≤1`, not to confinement in the abstract, so it does not transfer (verified, §3).
- Do not cite `COHERENCE_FIRST_FOUNDATION.md` §4 "Theorem L, driven extension" as existing prior text —
  as of this check, that text does not exist in the doc; fix the citation or add the text first
  (verified, §3).
- Do not assume Oja/BCM-style normalization is a free, ready fix: an already-run, unregistered dev
  diagnostic on this exact organism (recruit() in `learners.py`, per the supplied sweep) applied
  Oja-normalized Hebbian learning to receptive fields and logged "runaway ... every module saturates" —
  a negative result on the identical failure class, on a related but not identical substrate (receptive
  fields, not the bulk edge coupling `k_e`).
- Do not instantiate `Body()` with bare defaults expecting confinement — `g_h=-1.0, s6_h=0.0` is the
  class default and sits in the numerically-runaway regime; only the explicit `ORG`/`BODY` configs used
  by `gate.py`, `gate_w1.py`, and `smoke_2s.py` add the sextic term (verified, §2/§3).

## 7. Consequences for the registration and claim ceiling

- T1, T2, and T1′ can be registered as new, non-duplicate formal Work (LMHYP-0046) at the scope the
  file's own honest-scope note already states: real symmetric couplings, `ω=c=0`, global-existence
  assumed, positivity of couplings a hypothesis (not invariant), no Langevin noise, drive is a power
  balance not an efficiency bound.
- The claim ceiling should explicitly exclude: convergence or equilibrium existence for the
  amplitude-weighted system (none is proved, and the phase-only machinery does not transfer);
  boundedness of the undriven capital in the quartic-only case (proved false numerically, not merely
  unproved); any claim that this is "the" organism learning rule (the organisms learn by EP contrast,
  not this CLR, per the file's own note); and any claim of closing `PHY-NEGENTROPY-ACCOUNTING` or of
  equivalence with the canon composite `C=I_φ·ρ` (still circular) or with
  `CoherenceCapitalThermodynamics.lean`'s negentropy-calibrated capital.
- Fix the `node_driven_joint_balance` citation (`COHERENCE_FIRST_FOUNDATION.md` §4, "driven extension")
  before or at registration: either land that paragraph in the doc first, or cite the Lean file itself
  as primary and drop the doc pointer until it exists.
- Registering the numerical (runaway) finding as part of the same Work is reasonable — it is genuinely
  new to the kernel — but it should be scoped as "numerical, not proved": no confinement theorem is
  offered, only the observation that sextic confinement empirically suffices and quartic-only
  empirically does not.
- Consider a forward pointer (not a claim) to `ProjectedAscent.lean`'s wall-convergence lemma and to
  `JointCoherenceAscentExtensions.lean`'s positivity-invariance technique as candidate mechanisms for a
  future confinement/positivity proof, so the next Work in this line does not re-discover them.

## 8. Completeness critique

- **One sweep error found and corrected.** The "ledger" modality's finding on Trappe's "Phasor Agents"
  (arXiv:2601.04362) claimed it is cited "twice elsewhere in this codebase (once for LMHYP-0044's own
  prior art [`PRIOR_ART.md` §2.2], once in the overlay-learning-law synthesis)." I checked both
  claimed locations directly: `PRIOR_ART.md` has no §2.2 (its sections are 1-10, numbered
  differently, and none mentions Phasor Agents or arXiv:2601.04362 — grep-verified empty), and a
  repo-wide grep for the same strings across `experiments/lm_core/` and `docs/` finds exactly **one**
  hit, `docs/OVERLAY_LEARNING_LAW_2026-07-10.md`. The citation itself is real and on-point (Stuart-
  Landau oscillators with amplitude degrees of freedom, explicitly flagged there as non-cosine-energy-
  constrained, i.e. relevant external prior art for the runaway finding) — only the "cited twice"
  claim and the §2.2 locator are wrong. Any registration citing this source should point to
  `OVERLAY_LEARNING_LAW_2026-07-10.md` only.
- Not independently re-verified in this pass (relied on the supplied sweeps): the full parent-repo
  modality (canon axioms A4-A8, `resonance-model.md` Eq. 2/4/5, the two amplitude-collapse journal
  entries, LT-42's K-budget cost result, `inertial_kuramoto_extension.md`'s LT-35 energy-balance
  theorem) — these look consistent with what was checked here (an independent instance of the same
  "driven power balance" shape, and a real informal precedent for coupling decay/confinement) but were
  not re-opened line by line.
- Not done here or by any sweep: a `lake build`/`#print axioms` check of the target file; a search of
  git history for reverted amplitude/Stuart-Landau attempts; a full read of the
  `~250`-directory `reconciliation/v2_receipts/` tree beyond the specific decisions already cited; a
  check of whether Mathlib has a generic product/warped-metric gradient-flow lemma that would make T1's
  abstract statement a near-instance of existing Mathlib machinery; verification of the external
  Phasor Agents/Oja/BCM claims against the actual papers (from-knowledge only, flagged).
- The four supplied sweeps are themselves thorough and, on the sampling done here, accurate except for
  the one Phasor Agents citation error above — no other checked claim required correction.
