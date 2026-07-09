# SWEEP A6 — TEST METHODOLOGY: THE DIVERGENCE ENGINE (hostile methodology audit)

*Read-only audit of the COMMITTED state at `HEAD = 8ca17ed`, kernel `node_count: 166`
(`git show HEAD:generated/registry.yaml:4`, verified this session). No commit, no lake, no verdict
fired. Every factual claim carries a `file:line` or a `sha` opened on disk this session (INTEGRITY
SCAR: never cite unread). Standing errata `docs/ERRATA_2026-07-09.md` (`c827103`) INHERITED, never
repeated. A stage audit that finds no risk in its stage is a FAILED audit — this one finds a sixth
metric-scale bite latent in the exemplar rig itself, a conditional kernel node mis-tiered as
unconditional in the newest prereg, and a null selected-on-test.*

---

## 0. THE FRAME — what actually happened today, verified

The passive-kernel rig (`experiments/ep_kuramoto/passive_kernel.py`, 1761 lines) ran the SAME four
capacity-matched arms twice. Verified against `experiments/ep_kuramoto/out_passive_kernel.log` and
`passive_kernel_results.json`:

- **First implementation (`3f4aedf`)** returned `J0=0.350, J1=0.033, J2=0.308, J3=0.075, chance=0.040`
  → `LATTICE-DOES-WORK` + `PASSIVE-KERNEL`. The referee found **all three nulls were strawmen**
  (`passive_kernel.py:466-467`, §A amendment, disclosed): N1 read the random-init free bands (gate
  vacuous), N2 shuffled an **untrained i.i.d.** medium (noise→noise, `J2≈J0` by construction), N3
  carried **no constraint bonds** (`J3≈chance`, unbeatable-but-vacuous).
- **De-strawmanned (`1932a1f`→`8ca17ed`)**: N1 = raw drive one feedforward sweep
  (`drive_readout_theta`, `:826,891`), N2 = shuffle of the **EP-trained** medium (`train_medium_ep`,
  `:996`), N3 = generic random reservoir carrying the **same `K_task` constraint bonds** as N0
  (`constraint_subbonds`, `:894`), spectral radius **swept** (`:1673-1678`). Result, all three seeds:
  **`J0(N0)=0.379 · J1=0.126 · J2=0.368 · J3(random reservoir)=0.854 · chance=0.040`** →
  `PHYSICS-DECORATIVE` + `PASSIVE-KERNEL`. The generic random reservoir beats our critical/trained
  lattice by ~2.25× at the one task the settle exists for.

**The demonstrated fact this audit is built on:** the strawman-null flaw *manufactured a positive out
of nothing* (`LATTICE-DOES-WORK` off `J3=0.075`), and it passed the rig's OWN smoke, its two-sided
pre-cert, its EP gradcheck (`fd_residual = 1.72e-11`, `passive_kernel_results.json:precert.common.gradcheck`),
and its six-token self-test (`self_test.all_pass = true`). **Adversarial scoring is not adversarial
controls.** The precedent is now a measurement, not a worry.

---

## (a) THE POSITIVE-TOKEN RE-AUDIT — was every favourable token's null STRONG?

Each favourable/positive token in the corpus, its null(s), and whether the null was strong or
strawman/absent. Verified on disk. **The organizing distinction: a strawman-null flaw is an ABSENT or
HOBBLED control; it is a DIFFERENT failure class from a coarse-ruler (metric-scale) flaw or a framing
flaw.** Sorting the corpus by failure class is the whole point — the strawman flaw is narrow, and it
bites exactly one other live positive.

| token / claim | commit / file | null(s) actually used | null STRONG? | verdict of this audit |
|---|---|---|---|---|
| **binding-by-relaxation `J=0.556`, `JOINT_LIFT=+0.133`** | `017a9e8`; `binding_verdict.log:57` | **ONLY** `arm_sequential` (fair greedy router). `binding_by_relaxation.py` defines `arm_joint_relax` + `arm_sequential` and NOTHING else — grep confirms **no random-medium arm, no shuffled-medium arm, no matched-DOF generic-features arm** | **NO — the decisive nulls are ABSENT.** The strawman flaw, exactly. | **SUSPECT (highest).** Same task family as passive-kernel (headroom task reproduced from `BINDING_BY_RELAXATION_PREREG:182-231`). When passive-kernel ADDED the missing nulls (N2 shuffled-trained-medium, N3 random-reservoir), the lattice LOST: `J3=0.854 ≫ J0=0.379`. The `+0.133` over sequential is real but attributes the win to the WRONG object — the **constraint bonds + any settle** do the binding, and a random medium does it *better*. `SAME-VALUE-WRONG-OBJECT`. The token label (`AMBIGUOUS`, sub-margin) was honest; the *reading* ("first positive-direction signal… at criticality") is undercut. |
| **binding: "criticality is where binding lives"** | `binding_verdict.log` | phase sweep K∈{0.30,0.90,3.00} of the SAME medium (not a topology null) | partial | **SUSPECT.** The log's own `CRIT_PEAK = J_crit(0.556) − max(J_ord 0.074, J_dis 0.958) = −0.403` shows **disordered** solves absolutely better (`0.958`); "critical" is chosen only because that's where the LIFT over sequential is positive. A phase-of-one-medium sweep is not a random-topology null. |
| **GROWTH-HELPS(coarse) / placement** | `31d108c`; `growth_differentiation.py:491` `grow_uniform` | Arm C = uniform spawn at **matched DOF** (budget rel-err 0), the KEY placement control | **YES — the null is genuinely matched-DOF.** | **Different failure class, NOT strawman-null.** The flaw is METRIC-SCALE (ruler quantized at 0.0625; `MARGIN_WALL=MARGIN_PLACE=GEN_GAP_TOL=0.0625`, `:123-125`) plus a GATE-LOOSENING (`GEN_GAP_TOL 0.04→0.0625`, errata E2). Already down-tiered to `UNRESOLVED`. The uniform control itself is honest. |
| **FLASH-ROUTES-BUT-TRIVIAL (ID-key ceiling 1.000)** | `5293052`; `flash_routing_results.json` | the "1.000" is the **ID-key CEILING** (uses ground-truth identity), not scored against a null; the real informative comparison is the substrate fingerprint `fp=0.088 < chance` | ceiling is honest-by-name | **HONEST.** The ceiling 1.000 is an upper bound built from the answer, explicitly labelled `TRIVIAL`; it is not a positive claim about routing. The one live number (`fp=0.088`) is a clean FAIL. Risk: the phrase "ceiling 1.000" is mis-readable as a win — guard against citing it bare. |
| **READOUT-LEARNED-LINEAR-CEILING (learned-linear 0.979)** | `78863ea`; `out_readout_candidates.log` | forced/physical candidates C1/C2/C3 (parameter-free) + a parameter-free floor | mixed — **unequal capacity** | **NOT an inflated positive; a CONCESSION.** The learned-linear (fitted W) has strictly MORE capacity than the parameter-free candidates, so "learned wins" is near-tautological. But the token's CONCLUSION is negative for the north-star ("there is NO physically-forced readout; the mouth must be LEARNED"), and the candidates score `0.487 < floor 0.508` — BELOW the parameter-free floor. Extra capacity only helps the learned arm, so the concession is robust to the asymmetry. Scoped-to-toy (planted signal, errata E5). |
| **settle-timecourse KEY** | `38d8d39`; `SETTLE_TIMECOURSE_KEY_PREREG` | RAW-drive(t0) info-present anchor | strong | **NEGATIVE, not a positive.** MIXED, winner = RAW ("route on L0, not L1"). No inflation risk. |
| **static-gauge MECHANISM-LIVE** | `a2dafa9` | `A≡0` reproduces `ROUTING-FAILS` analytically | **YES (real ablation null)** | **CONTROLLED, toy-scoped.** Full lattice → `GAUGE-FAILS` (`f28eb39`). The mechanism-live positive is on the analytic toy only. Honest. |
| **resonance frac_locked=1.00** | `a90d643` | disordered arm; in-task grid | pre-gate only | **HONEST NEGATIVE.** Verdict `RESONANCE-FAILS` (`9d34617`): locking collapsed in-task 1.00→0.08. The "1.00" is a pre-gate reading, disclosed. |
| **MULTIBAND BANDS-EQUIVALENT** | `f2b1da0` | site-only arm | **both at grid floor (knee=1)** | **Down-tiered `UNRESOLVED-BOTH-AT-FLOOR` (errata E4).** Nulls at floor = uninformative, not a strawman. |
| **DEPTH-NEUTRAL / DEPTH-IRRELEVANT** | deep-substrate | matched arms | at-floor | Down-tiered; nulls uninformative, not hobbled. |
| **EP-LEARNING-MATTERS (K-shuffle prior 59%→23%)** | Living Mind engine (imported) | degree+weight-preserving shuffle (a STRONG null) | strong in origin | **Did NOT replicate on this task.** In passive-kernel N2 (shuffled TRAINED K) `= 0.368 ≈ J0 0.379` → `PASSIVE-KERNEL` fired, not `EP-LEARNING-MATTERS`. The learned-placement positive is task-dependent, not general. |

**Bottom line of (a):** the strawman-null flaw (absent/hobbled control) is *narrow*. Of the corpus's
favourable tokens, exactly **one other live positive — binding-by-relaxation — carries the identical
flaw** (missing medium-nulls), and we have DIRECT evidence it was inflated: the passive-kernel rig is
the de-strawmanned binding rig, and it flipped the attribution. The remaining favourable tokens are
inflated/fragile by OTHER, separately-catalogued failure modes (metric-scale for growth/multiband,
framing/concession for readout, honest-ceiling for flash) — not by hobbled nulls.

**One risk INSIDE the exemplar rig (self-audit, required):** N0 is **pinned** at `K_CRIT=0.90`
(`passive_kernel.py:477`) while N3's spectral radius is **swept** and its **best held-out ρ selected**
(`:1677 best_rho = max(n3_sweep, key=…J on g2_te)`). This is a DISCLOSED asymmetry that FAVORS the
null — the conservative direction for a *negative* verdict, so it does not threaten the
`PHYSICS-DECORATIVE` direction (N3 wins at every ρ, every seed: seed0 sweep min `0.72` > `J0 0.363`).
But it means (i) the magnitude "2.25×" is best-of-4 inflated (seed0 N3 mean over ρ = `0.774`, not
`0.863`), and (ii) the rig **never swept N0's operating point**, so it cannot rule out that a
differently-tuned lattice medium closes the gap. The negative is robust in DIRECTION, soft in
MAGNITUDE, and untested against an N0-sweep.

---

## (b) THE FIVE METRIC-SCALE BITES — systematic fix, or a sixth?

The five inherited bites (`PASSIVE_KERNEL_PREREG §3`, `:210-225`): PPL-blindness, eigengap-closure,
cos-overlap dilution, the n=8 below-chance artifact, the raw-Hungarian `+0.167` up-bias. The program's
response is the **anti-PPL two-sided pre-cert** (`§4`), which genuinely fired once (arc review §1.5:
the cos-overlap ruler was blocked at verdict scale, planted `0.400 < 0.60`). That is a real,
load-bearing guard — but it is a guard against **rulers that fail their own plant**, not against
**selection bias in how a ruler is applied.**

**There is already a sixth bite, latent in the exemplar rig.** N3's reported `J` is
`max` over four ρ values evaluated on the SAME held-out test set (`passive_kernel.py:1673-1678`). This
is **selection-on-test** — the "max of k noisy estimates" up-bias — a metric SCALE/SELECTION artifact
in exactly the family of the prior five. It happens to be non-material here (N3 dominates at all ρ),
but it is the same class of error the pre-cert does not catch, because the pre-cert certifies the
ruler, not the argmax-over-operating-points wrapped around it.

**Is there a systematic fix?** The pattern across all six is one thing: **a scalar summary whose
resolution, bias, or selection surface is not certified at the scale and multiplicity it is used.**
The two-sided plant/null pre-cert is necessary but not sufficient because it certifies the ruler in
ISOLATION, once, not the *procedure* (sweep→select→report) or the *quantization at the effect size*.
A systematic fix requires three additions the current pre-cert lacks:
1. **Resolution-vs-effect gate.** Refuse to score when the pinned margin ≈ the ruler quantum
   (`growth`: `MARGIN = GEN_GAP_TOL = quantum = 0.0625` is the textbook artifact shape). Assert
   `margin ≥ k·quantum` for `k>1`, or use a continuous ruler.
2. **Selection-corrected reporting.** Any hyperparameter swept and selected on the scored set must
   report the *held-out-of-selection* value (nested split) or the mean, never the naked argmax.
3. **Multiplicity budget.** The number of tokens×metrics×operating-points tried before a token fires
   must be logged; a favourable token that fires after N tries needs an N-corrected threshold.

Without these, **a sixth is not a risk — it already exists (selection-on-test)**, and a seventh will
follow, because the guard checks the instrument and not the hand holding it.

---

## (c) REFEREE THEATER — what structural change lets a referee FAIL?

Independently verified (not inherited): `git log` shows ~30 commit subjects mentioning "referee";
every resolved outcome is `PASS / ACCEPT / ACCEPT-WITH-DISCLOSURE / ACCEPT-WITH-REVISION / APPROVED /
READY-TO-BUILD / punches-then-fixed`. **No commit records a referee returning FATAL / REJECT /
KILL-THE-RIG.** The `kill/reject/retract` strings in the log kill the *science* (the dressed-MS bet,
the CARRY) — never a *rig* by its referee. Corroborated by `ERRATA §E7` and `ARC_REVIEW §3.1`
(21 referee mentions, zero fatal). **And the E7 action item to commit referee transcripts was NOT
done:** `git ls-files | grep -iE "referee|transcript|abort"` returns EMPTY at HEAD. The referee leaves
no first-class artifact; only the orchestrator's summary of it survives.

**Why a referee structurally cannot fail here:** it is invoked by the same agent that wrote the rig, on
that agent's framing, with no committed transcript, and the "verdict never scored ⇒ amendment legal"
door (`passive_kernel.py:460`) lets any caught defect be *fixed* rather than *fatal*. A referee whose
only moves are ACCEPT and REQUEST-FIX is a ritual.

**The structural change that makes failure possible (in force order):**
1. **A referee that cannot return FATAL is re-prompted until it can, and the FATAL branch must be
   REACHABLE on a planted-bad rig** — mirror the two-sided-token discipline: just as every token must
   be shown reachable on a plant, every referee must be shown to KILL a planted-fatal rig before its
   PASS counts.
2. **Referee transcripts + abort logs committed as first-class artifacts** (E7 #1, still undone). A
   PASS with no committed transcript is a narrator's summary, not a review.
3. **Separation of powers:** any metric swap AFTER a gate fires must be adjudicated by an agent that
   did NOT author the rig (E7 #3). The one time a gate fired (`74746eb`), the SAME author swapped the
   ruler and recalibrated the margins — and that swap birthed the arc's only positive token.
4. **A standing kill-rate expectation:** a referee corps with a 0% fatal rate over 21 reviews is
   itself evidence the bar is a formality; track and surface it.

The honest counter-evidence (kept, per errata E7 = "PARTIALLY load-bearing, not pure theater"): the
**automated** hard gates DID change outcomes (anti-PPL abort; rolling-EP informativeness gate held
`UNRESOLVED` byte-identically `e9b33aa`→`043ad39`). The AUTOMATED gate can fail; the PERSONA referee
cannot. The fix is to make the persona referee as falsifiable as the automated gate.

---

## (d) THE ORCHESTRATOR CONFLICT — strongest hostile criticism, and does the record answer it?

**The strongest structural criticism a hostile external reviewer makes:** *the apparatus is
self-refereed end to end — the same agent writes the prereg, implements the rig, runs it, interprets
the abort, authors the "referee PASS" commit, and freezes the token — so every degree of freedom
(which task, which ruler, which margin, which null, when to amend) is a garden-of-forking-paths under
one actor's control, with no committed adversarial transcript at any fork.* This is named ahead of any
single number (`ARC_REVIEW §3.1`).

**Does the record answer it? PARTIALLY, and the honest answer is "no, not structurally."**
- *Answered:* the prereg-committed-clean gate (`prereg_committed()`) and the frozen two-sided tokens
  make post-hoc token invention hard; the automated gates demonstrably fired against the author's
  interest (rolling-EP; the anti-PPL abort); and the passive-kernel amendment made the nulls STRONGER
  and then reported the negative it produced — the author let the damaging token win.
- *Not answered:* the forking happens BEFORE the freeze — in task choice, ruler choice, and the
  amendment door. `ERRATA E2` is the proof of harm: a commit message (`74746eb`) that was **FALSE**
  ("everything else identical" while `GEN_GAP_TOL` was loosened `0.04→0.0625`) — authored by the same
  orchestrator, caught only by a later self-audit, never by a referee. The "verdict never scored ⇒
  amendment legal" rule (E7 #4) is explicitly flagged abusable. **A self-refereed apparatus that once
  shipped a false commit message is not answered by more self-refereeing; it is answered only by
  external adjudication of the forks and committed transcripts — neither of which exists at HEAD.**

The record's own most damning line, verified: E2, "This is the most serious honesty failure of the arc
and it is mine." The apparatus caught it *eventually, itself* — which is the integrity culture working
— but a hostile reviewer notes correctly that "eventually, itself" is exactly what a garden-of-forking
-paths surface produces, and the structural fix (separation of powers, committed transcripts) is
listed but not implemented.

---

## (e) TOY SCALE — is ANY of it entitled to generalize?

Every result is `N ~ 20–200`: passive-kernel `C=8, L=10` torus, `seeds {0,1,2}`
(`passive_kernel_results.json:config`); binding likewise small; multiband knees pinned at the grid
**floor** `knee=1` (recover ONE pattern, `ARC_REVIEW §3.3`); growth rulers quantized at `1/16`. The
honest partition:

- **NOT entitled to generalize: every POSITIVE capacity token.** They live at the scale where the
  ruler quantum ≈ the effect size (growth), the memory grid is at its floor (multiband), the CSP is
  `L=10` (passive/binding). A capacity claim at `N~100` with a margin of one quantum is an existence-
  at-toy-scale claim at most, and the arc's own review says the positive column is empty of anything
  clean.
- **PARTIALLY entitled: the NEGATIVE space (the walls).** `W2`/`DG-FAILS`, `ROUTING/RESONANCE/GAUGE-
  FAILS`, and now `PHYSICS-DECORATIVE`. A no-go that appears at small N is *suggestive* because
  obstructions usually WORSEN with scale — but this cuts both ways (see below).
- **Entitled (scale-free by construction): the Lean kernel.** The 166 proven nodes are theorems over
  general `Fintype ι` / general energy `u` (`FiniteTempEP.lean:206`), not measurements — they carry no
  N. Their SCOPE caveats are separate (conditionality, next section), but their generality is real.

**The symmetry the negatives must own:** the `PHYSICS-DECORATIVE` verdict is ITSELF toy-scale
(`L=10`). "A random reservoir beats our lattice at CSP" is established at `N~100`. The lattice's
physics advantages (criticality, diverging correlation length, BKT ξ→∞) are precisely the things that
*only* manifest at large N — so the toy-scale caveat that voids the positives ALSO limits how far the
decorative-negative generalizes. The rig cannot say whether the physics pays off where its physics
lives. **Net entitlement: nothing quantitative generalizes; the kernel theorems generalize; the walls
generalize in DIRECTION with a large-N asterisk that also softens the newest negative.**

---

## (f) THE SCARIEST QUESTION — posterior on other inflated positives

**Given the strawman flaw inflated one result (the first passive-kernel run), what is the posterior
that other positives are inflated, and which?**

Two posteriors must be separated, because conflating them overstates the danger and hides the real
one.

**(1) Posterior via the SAME mechanism (a hobbled/absent null): concentrated, near-certain, on ONE
token.** The strawman-null flaw is structural — it bites only where an adjudication OMITTED a control a
competitor could have won. Auditing the corpus for that precondition (part a), exactly **one** other
live positive qualifies: **binding-by-relaxation**, whose rig contains no random-medium and no
matched-DOF generic-features null (verified: `binding_by_relaxation.py` has only `arm_joint_relax` +
`arm_sequential`). And this is not a prior — it is a **measurement**: the passive-kernel rig IS the
binding task with the missing nulls added, and it returned `PHYSICS-DECORATIVE` (`J3=0.854 ≫
J0=0.379`). So `P(binding's positive-direction reading is inflated by the missing null) ≈ 1`,
realized, not estimated. No OTHER token has an absent decisive null of this kind (growth's uniform arm
is matched; flash's ceiling is the answer-key; readout's asymmetry runs the safe way).

**(2) Posterior that some positive is inflated by SOME flaw: ≈ 1, already realized across the board.**
Empirically, the re-audit hit-rate on favourable tokens is ~5/5: `GROWTH-HELPS`→`UNRESOLVED` (E1,
metric-scale + E2 gate-loosen), binding→undercut by the reservoir (this audit), `W3/readout`→
concession-not-closure (E5, framing), `MULTIBAND`→both-at-floor (E4), `helicity`→`CONSISTENT-WITH` not
`CONVERGES` (E3, naming). **Every favourable token that has been re-audited has been down-tiered.** By
Laplace, the posterior that a not-yet-re-audited favourable token would ALSO down-tier is high (~0.85).
The corpus contains no clean surviving positive capacity result.

**The precise, non-inflammatory answer:** the *strawman-null* flaw specifically most likely inflated
**one** other result — **binding-by-relaxation** — and we have direct evidence it did. The broader and
scarier truth is that this is the FIFTH distinct failure mode to have inflated a positive (metric-
scale, gate-loosening, framing, at-floor, and now hobbled-null), no favourable token has survived
independent re-audit, and **the null-completeness of no positive was ever checked by anyone but the
author who built the rig** — which is why "adversarial scoring is not adversarial controls" is the
correct one-line diagnosis and the fix is structural (separation of powers + committed transcripts +
resolution/selection/multiplicity gates), not another guard the same hand installs.

---

## APPENDIX — a stage risk this audit is obligated to surface (my own stage)

The methodology's newest prereg (`PASSIVE_KERNEL_PREREG_2026-07-09.md §9`) cites the settle's
capability as `PROVEN-KERNEL` via `BindingRelaxation.lean:90,148,164`. Verified on disk: `:164`
(`kuramoto_binding_omegaLimit_subset_critical`) is **CONDITIONAL on `hflow`** — "the standing Flow-
construction frontier" (the theorem takes `hflow : ∀ z, HasDerivAt … 0` as a hypothesis it does not
discharge); `:148` (`binding_unique_critical_of_strictMonoGrad`) is **CONDITIONAL on a named convexity
binder `StrictMonoGradOn gS C`**, explicitly "NOT a global claim (XY energy is non-convex globally)."
The memory ledger itself flags both as conditional. The prereg's §1.2.2 uses these to assert "a
feedforward map PROVABLY cannot… and the settle reaches the joint critical set" — i.e., the
*justification for choosing the headroom task as the settle's native turf* leans on a conditional
theorem read as unconditional. It did not change today's negative verdict (the settle LOST regardless),
but it is a live `tier-inflation-by-naming` in the methodology stage, of the exact species E3 flagged
elsewhere, and it should be tiered `DERIVED-CONDITIONAL`, not `PROVEN-KERNEL`, wherever the task-choice
argument rests on it.

Also disclosed: `STATE.md` is STALE (reads "122 nodes, HEAD 2749b80"; actual HEAD `8ca17ed`, 166
nodes) — a tracker-drift hygiene issue, not a claim defect.
