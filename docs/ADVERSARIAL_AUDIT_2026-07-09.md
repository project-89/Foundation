# ADVERSARIAL AUDIT — 2026-07-09

*Compiled from ten source documents (five finder briefs + five referee verdicts) produced this session
at Michael's request, at foundation HEAD `9c6593a` (STATE.md:6, registry `node_count: 166`) / working
tree `828d1dc` (docs-in-flight; `registry.yaml`: 166 decls, 165 `kind: proven` + 1 `kind: assumed` =
`Foundation.Rung1.K_BKT`, `registry.yaml:876-878`). This document is the audit's permanent record; it
will be gate-committed and cited by the new preregs the campaign spawns (§5). Every number and
`file:line` anchor below is reproduced from a source document that itself opened the artifact on disk
this session — nothing here is re-derived from memory. Companion corrections applied elsewhere as part
of the same pass: `docs/LIVING_MIND_ARCHITECTURE_2026-07-06.md` (STALE banner prepended),
`docs/PASSIVE_KERNEL_PREREG_2026-07-09.md` §B (post-verdict erratum appended),
`docs/HANDOFF_JUDGMENT_2026-07-06.md` (2026-07-09 correction appended), `research_registry/
CURRENT_STATE.md` (B_succ/U-gate re-tier annotations), `certs/clr_repulsion/repel_cert_cr_sweep.py`
(new alignment-resolved evidence for §1 KERNEL CRITICAL-2 below).

---

## §0 METHOD

Five **finders** were each assigned one lane of the program and told to attack it as hard as possible,
citing only claims they could verify by opening the artifact on disk this session (never citing what
they had not read — the standing INTEGRITY SCAR discipline). Five **skeptics** (one per finder) then
independently re-opened every cited file, re-ran every arithmetic claim, and returned a verdict per
finding: `CONFIRMED`, `CONFIRMED with correction/nuance`, `OVERSTATED`, `PARTLY REFUTED`, or
`UNVERIFIABLE`, plus a `MISSED ITEMS` section naming what the finder's brief overlooked. Both passes
were run at **FATAL-capable** authority — a skeptic could and did reverse specific sub-claims where the
disk record disagreed. The five lanes:

| lane | finder brief | referee verdict |
|---|---|---|
| **PIPELINE** — serial-bottleneck map + contamination map across the five deployed-engine stages | `audit_pipeline_brief.md` | `audit_pipeline_verify.md` |
| **POSITIVES** — every claimed positive result, re-adjudicated | `audit_positives_brief.md` | `audit_positives_verify.md` |
| **DOCTRINE** — does the mind-side program actually require sitting at `K/D = 2/π`? | `audit_doctrine_brief.md` | `audit_doctrine_verify.md` |
| **KERNEL** — kernel scope vs. surrounding prose across the 166-node Lean corpus | `audit_kernel_brief.md` | `audit_kernel_verify.md` |
| **NEGATIVES** — are the ~19 frozen negative tokens independent, and are they scoped correctly? | `audit_negatives_brief.md` | `audit_negatives_verify.md` |

Outcome: **zero fabricated citations detected across all ten documents** (kernel-verify's explicit
check: "No fabricated citations detected; every quoted number matched disk"). Several findings were
**strengthened** by the skeptic pass (new evidence the finder missed — e.g., kernel CRITICAL-2's
`c*≈0.607` regime, doctrine's `HANDOFF_JUDGMENT` WORLD_I "un-refuted" passage), several were
**softened or reversed** (negatives CRITICAL-1's five-token capacity claim, negatives CRITICAL-3's
binding "unexploited positive" reading), and none were retracted outright. This document folds every
correction in; where brief and verify disagree, **the verify verdict is what is reported as the
finding**, with the brief's original framing kept only where it survives.

---

## §1 FINDINGS, RANKED (skeptics' corrections folded in)

Severity as adjudicated after the referee pass, not as originally claimed. `file:line` anchors are
reproduced from the source documents; none were independently re-opened by the author of this
compilation beyond the items also touched directly by this session's own file edits (noted inline).

### CRITICAL

**K1 — The kernel's own drift REPELS from `2/π` only on a measure-zero slice; a whole band of bonds
is PINNED there with no wall needed.** (doctrine CRITICAL-2 / kernel-adjacent; kernel-verify:
"CONFIRMED, and genuinely new.") `certs/clr_repulsion/repel_cert.py:46` hardcodes alignment `c =
cos(Δφ) = 1` (`drive = lambda K: R0(K) - 2.0*K/r_star`) while `CLR.lean:25-31` carries `c` as a free
variable and `CLR.lean:13` / `ERRATA_2026-07-09.md` E11 assert "provably repels" with no `c`-qualifier.
Recomputed independently by the doctrine-referee: at `K_BKT`, `r*=6.92`, the drift changes sign at
`c* = 2·K_BKT/(r*·R₀(K_BKT)) ≈ 0.606836`; the SCHA-existence prefactor `(r/2)c > 2` gives a THIRD
boundary at `c ≈ 0.578`, so there are **three regimes, not two**: `c < 0.578` → collapse toward 0;
`0.578 < c < 0.607` → stable fixed point **strictly below** `2/π`; `c > 0.607` → repelled to a well
**above** `2/π`. Bonds near `c ≈ 0.607` have their unique fixed point **exactly at `2/π`, with no
constraint wall required.** Caveat carried by both finder and referee: `c` is dynamical
(`CLR.lean:25` holds it fixed "constant in K"), so this is a quenched-`c` slice picture, and `c*`-
alignment is measure-zero absent an independent selection mechanism — this does **not** rescue
"the mind sits at 2/π." Named fix (kernel-verify): sweep `(c, r)` jointly, since `r*=6.92` is *also* a
frozen import. **This session built that sweep**: `certs/clr_repulsion/repel_cert_cr_sweep.py`
(new file, `repel_cert.py` untouched) confirms the three-regime structure at `r ∈ {4.0, 6.92, 10.0}`,
reproduces `repel_cert.py`'s `c=1` slice exactly (drift `+0.119208`, slope `+0.142782` at `K_BKT`), and
both-way-tests reachability of every regime boundary (COLLAPSE↔non-collapse at `c=4/r`, PINNED↔REPELLED
at `c=c*(r)`) — see §5 and the script's own docstring for the closed-form derivation. **Action UPDATE
(same day):** `CLR.lean:13` was restated to the `c=1`-slice scope with the full three-regime structure
in commit `3dbc1f9` (gate green). **Still open**: the E11 restatement in ERRATA, and the KKT-exclusion
in `EDGE_LAW_PINNING §4` (`f′≠0` fails at `c=c*`) — both need the same scoping.

**K2 — The wall that pins the doctrine's operating point to `2/π` is circular and has no identified
physical carrier.** (doctrine CRITICAL-1; referee: "CONFIRMED on disk, novelty qualified.") The
constraint `g(K) = K − 2/π ≤ 0` gets its location from `τ* := R₀(K_BKT)`, which `EDGE_LAW_PINNING
§3:105-107` itself calls "IMPORTED for the identification of τ* with the Kosterlitz value." The
constrained program `(P)` is labeled `Status: DESIGN` (`UNIFIED_FUNCTIONAL_CONSTRAINED_2026-07-02.md:3`).
And the sector question is open against measurement: "the living bulk runs at `K_bulk ≈ 1.60 > 2/π` — a
global per-bond ceiling `K ≤ 2/π` is CONTRADICTED" (`EDGE_LAW_PINNING §6.4:223-227`); which sector
carries the ceiling is UNIFIED-G2, FRONTIER. `VACUUM_AS_COMPUTATION_2026-07-07.md:42-44` already
concedes: "every rig that 'lands on 2/π' does so against a wall **hard-coded at 2/π**." Tier:
**HYPOTHESIS**. K1 above additionally undercuts `§6.4`'s own defense of robustness against G2 — that
defense needs only `f′≠0` "in whatever sector carries the wall," which the referee notes is *asserted*,
not shown, once K1's `c*`-slice is on the table.

**K3 — Registry tier inflation on the two flagship engine-side positives (B_succ crossover, U-gate
`r=0.986`).** (positives CRITICAL-2 / SERIOUS-3; pipeline S2; referee: CONFIRMED both.)
`research_registry/CURRENT_STATE.md:59` U-gate bullet, verbatim: *"Pearson r = +0.986-0.990 across all
runs (n=8 per run), confirming the signal tracks decoding helpfulness with **essentially no information
loss**."* `n=8` are checkpoints **within** single training trajectories where both `U.mean` and `Δ`
drift monotonically with training time — a shared-trend correlation with no detrending, no permutation
null, no cross-run pooling. The BKT-threshold family passes in exactly **one** run (`apr20`) after the
ad-hoc alternative failed (`apr19`) — a 1-vs-1 comparison where the family was selected after seeing
the failure (referee softener: `apr18`, U-FREEZE-only, also "passes," so the gate *lineage* has two
passing runs — but the BKT both-threshold config is 1-for-1, so the charge stands as scoped).
`CURRENT_STATE.md:60` B_succ crossover: single run (`apr10_per_entry_v3`), Δ monotone over **six**
checkpoints, max effect `−0.0177` nats, no error bars, no seed replication; mechanism is the "observed-
token rule" — the same unigram-cache confound as EXP-103 (below), uncontrolled; the registry's own text
marks "100K eval is the definitive test" as `HYPOTHESIS` and **no recorded 100K verdict exists anywhere**
— the definitive test appears never to have been run. **This session appended the bracketed
`[RE-TIERED 2026-07-09 ...]` annotation to both entries** (`research_registry/CURRENT_STATE.md:59-60`,
original text kept intact per the historical-record rule).

**K4 — EXP-103's "−46% PPL, backprop-off" is the single most dangerous still-trusted result in the
program.** (positives CRITICAL-1; referee: "CONFIRMED IN SUBSTANCE, one sub-part OVERSTATED.") Five
defects on disk: (a) eval contamination — teacher-forced PPL on the **training** stream
(`103_living_mind_harness.py:283-288`, `split="train"`, no held-out split), measured on the same batch
L1 just ingested (`backprop_fadeout.py:277-300`: `l1.step(current batch)` → B_succ bias → PPL); (b) no
Copy-C control (frozen weights, no CLR, no A9′) and no matched-compute backprop-on arm — exactly two
arms exist (journal `2026-03-27-backprop-fadeout-living-mind.md:95-98`); (c) statistic selection —
endpoints 218.1 vs 218.9 (0.4% apart, `:107,:113`) vs the reported late-quarter means 206.3 vs 306.8
(`:108,:114`), the gap-maximizing statistic; (d) baseline incoherence — fadeout baseline 385.9
(`:103`) vs the same checkpoint's training PPL ~86 (`:92`), a 4.5× unexplained discrepancy the −46%
headline divides through; (e) `n=1`, 0 seeds, loss capped at `exp(20)` (`:300`), never replicated in
Rust (`l0_clr.rs:16-17`: "plateaus at F1≈0.025"). **Referee correction**: the addendum's specific
mechanism attribution (K_patch vs. B_succ-unigram) cannot be pinned to the exact code version that
produced −46% — the run's git history is squashed into one commit (`b4877e5a`) and the addendum
(`:252`) claims K_patch injection while the surviving script explicitly says "No K_patch injection —
only store + B_succ retrieval" (`:320`); `l0_clr.rs` attributes the number to yet a third script
(`sparse_clr.py`). **The contamination CLASS (same-batch adaptation before teacher-forced scoring on
the training stream) holds regardless of which script produced the number — that defect is
irrecoverable and does not depend on resolving the attribution.** This number is cited in shipped Rust
source as the pathway's justification (`l0_clr.rs:11-19`), carried in `STATE.md:89` as "the one end-
to-end positive," and starred in auto-memory as the EP result's ancestor.

**K5 — The E1 coherence gate, sold as an operative runtime guarantee, has never once fired PASS on any
measured non-toy learning state.** (kernel CRITICAL-2; referee: "CONFIRMED, one trim.")
`GroundedLaplacian.lean:377-387` (`kuramoto_coherent_critical_strict`) requires `K_ij·cos(θi−θj) ≥ 0` on
every F-incident pair plus positive-path grounding; its own docstring: "what is NOT claimed anywhere:
that the dynamics reaches such a point" (`:374-376`). On the frustrated mixed-sign EP toy the gate
"skips **6/6 (100%)**" (`LIVING_MIND_ARCHITECTURE:1535`, `:3262`, `:3596`) — every EP update in the
measured regime ran ungated, while the front matter (`:170`) sells "certified settling depth, gated."
Referee trim: the universal "never once, anywhere" phrasing is an unfalsifiable negative over the whole
corpus; the operative-guarantee point and the 100%-skip record on the cited rigs are fully CONFIRMED.

**K6 — The 316KB `LIVING_MIND_ARCHITECTURE_2026-07-06.md` is dangerously stale and was still being read
as current state.** (kernel SERIOUS-5; referee: CONFIRMED, one extra anchor found.) Header claims "95
nodes (94 proven, 1 assumed)" (`:6,:131,:273`) vs. today's 166; "twelve negative-verdict rows" (`:45-46`)
vs. the now-closed 9× routing matrix plus W2-STANDS and READOUT-LEARNED-LINEAR-CEILING, both absent from
the document entirely; `:3993` calls the renormalized `2/π` "measured fact at the transition," superseded
by ERRATA E3 (`JUMP-CONSISTENT-WITH-2/π`, free point estimate `g_∞=0.504≈1/2`); the routing roadmap
(`:2276-2306`) promotes the U(1) static gauge as "the right first cut," "cannot chaos" — GAUGE-FAILS
(`f28eb39`) later froze NEGATIVE, and a reader following the doc's own decision tree today walks into a
frozen negative. Referee's extra find: exec-table row 6 (`:118`) duplicates the stale W2 claim in the
doc's most-read table. **This session prepended the STALE-AS-OF-2026-07-07 banner** (see header above);
the body is unedited per the historical-record rule.

### SERIOUS

**S1 — The paper's abstract claims the CARRIED, operational two-settle EP rule under the CERTIFIED
node's name.** (kernel CRITICAL-1; referee: CONFIRMED.) `LIVING_MIND_ARCHITECTURE:22-26,162-170`: "That
contrast *is* the exact gradient... machine-certified in Lean... (`finiteTempEP`, `FiniteTempEP.lean:
206`)." The theorem (`:206-211`) proves a derivative identity between **Gibbs-ensemble thermal
averages** for arbitrary finite `ι`, one scalar `K`; its own header names three boundaries the abstract
drops — the two-settled-*states* (not ensembles) reading is "carried, not proven here" (`:47-49,:203-
204`); the finite-nudge contrast has `O(λ)` one-sided bias, exact only as `λ→0` (`:196-201`); "the Gibbs
ensemble is taken as the settled state by hypothesis (LT-18 grounds it)" and GAP-3 (free-phase
convergence) is "untouched by this file" (`:51-53`). Folded into K6's banner and into
`PASSIVE_KERNEL_PREREG` §B(a)'s conditional-tiering (this session).

**S2 — `PASSIVE_KERNEL_PREREG`'s "a feedforward map provably cannot enforce joint consistency" cites no
existing theorem.** (kernel SERIOUS-3; referee: CONFIRMED.) `PASSIVE_KERNEL_PREREG_2026-07-09.md:110-
114` dresses a heuristic capacity argument in kernel citations (`BindingRelaxation.lean:164,:148`) that
are about the SETTLE's own mathematics, not about feedforward maps; universal-approximation results cut
the other way at unconstrained size. **Corrected this session**: `docs/PASSIVE_KERNEL_PREREG_2026-07-
09.md` §B(b) strikes "provably" and reclassifies the claim `HEURISTIC`; §B(a) additionally tiers
`BindingRelaxation.lean:164` CONDITIONAL on the unproven `hflow` and `:148` CONDITIONAL on
`StrictMonoGradOn` (never global) — both already correctly flagged elsewhere in the program
(`BINDING_VS_SEPARATION:52-53`, `CONTRACTION_BUDGET:68`) but un-flagged in this prereg's own §9/§6.2
tables.

**S3 — "ω-drive is EP-illegal / phase-clamp restores EP" is derived prose wearing kernel citations, and
the certified EP node never even uses boundedness.** (kernel SERIOUS-4; referee: CONFIRMED, one
nuance.) The ω-tilt indictment lives only in `Zeeman.lean:6-10,67-68` (header/docstring prose); no
theorem states the tilt is unbounded below or that the driven system lacks a Gibbs state.
`finiteTempEP` (`FiniteTempEP.lean:206`) has **no boundedness hypothesis at all** — on a finite
ensemble any `u` yields a Gibbs mean, so "Periodicity ⇒ bounded ⇒ Gibbs ⇒ EP applies" (`Zeeman.lean:
210-211`) attaches a continuum-carry argument to a theorem that doesn't need it. `Mouth.lean:25-27`
states the caveat honestly ("`finiteTempEP` covers the static gradient identity, no more"); the Zeeman
node titles (`:234,:246`, "trained by the SAME two-phase contrast") do not. Referee nuance: boundedness
IS load-bearing for the *continuum* Gibbs measure the physics needs (the linear tilt is multivalued on
the torus) — the fork has real content, just not kernel-certified content.

**S4 — The mouth's input is plausibly a drive echo — a skip connection around the substrate.**
(pipeline SERIOUS-1; referee: "CONFIRMED as mechanism, OVERSTATED on magnitude.") `theta_prev` is
snapshotted at step entry (`parallel.rs:4496-4501`) AFTER `organism.rs:272-274` writes `omega`, so
`last_phase_delta ≈ |dt_total·ω_i + coupling + noise|`; drive term ≤ 0.63 rad, noise ≈ 0.14 rad. Referee
correction: with `z=4` and `K~O(1)`, coupling drift over 0.1 time-units can reach ~0.4 rad — comparable
to, not dominated-by, the drive term, so "largely a deterministic rescaling of the current token's hash"
is not established as stated. The zero-input control **already exists**
(`READOUT_ENGINE_2026-07-08.md:143-151`, `zero_phase_input`, `living_mind.rs:138-155`) — it just was not
run for the B_succ crossover run; the fix is "run the existing control," not "build one."

**S5 — Every settle-based verdict describes a converged `T=0` regime the deployed engine never
runs.** (pipeline CRITICAL-2; referee: CONFIRMED, with one scope caveat.) `parallel.rs:1291` (`substeps
= 2`), `:1348-1349` (`dt: 0.05`), `kuramoto.rs:39` (noise `D=0.1` default) — 0.1 time-units of noisy
Euler-Maruyama per token. Foundation rigs settle to convergence at `T=0`
(`w2_intervention.py:118,153-157`, `n_iter=40`). Referee caveat the finder missed:
`train_metal.rs:~6150` documents an L1-substep multiplier — "Recommended 10-50 for canonical mind
dynamics" — so the claim is exact only for the **legacy default** (`substeps=1`), not for any run using
the recommended setting. The proposed fix (a streaming-settle arm added to the w2/passive rigs) stands
regardless.

**S6 — The `EP BEAT true gradient` reading of EP-parity does not survive; the direction-parity core
does.** (positives SERIOUS-4; referee: CONFIRMED.) `ep_parity_results.json`: `cos_sim_sym` 0.99986-
0.99988 at `beta≤0.03`, crosscheck rel-err 3.6% — parity is solid. But `0.281` vs `0.937` final cost is
an endpoint of an 800-epoch nonconvex descent at **one seed** (`seed=0`), shared LR chosen "for the
smooth-descent regime for the EXACT arm" (`ep_parity.rs:56`, verbatim) — basin luck, not EP superiority.
Unsurfaced in any prior summary: `coherence_gate: pass 0 of 6, skip_rate 1` — the E1 certificate never
fired once; `pass_implies_pd` is vacuously true yet counted as a passing verdict.

**S7 — `WORLD_I`'s +0.092 was refuted on disk 2026-06-23, and the refutation never propagated to the
program's flagship judgment document.** (positives SERIOUS-5; referee: "CONFIRMED AND UNDERSTATED.")
`HANDOFF_2026-06-23.md:130-132`: synonym-mode corpus (0 shared content tokens) → top-1 **0.000**, MRR
0.003, cos-gap **−0.006** (vs +0.110 surface-shared); verbatim: "WORLD_I's +0.092 was shared-token
overlap, not meaning." The referee found the **worse** instance the finder missed:
`foundation/docs/HANDOFF_JUDGMENT_2026-07-06.md:135-139` — the START-HERE flagship handoff, written
**13 days after** the refutation — calls WORLD_I "the un-refuted lead, tiered as a MEASURED lead" and
"the one measured move left," directly contradicting the 06-23 result, and in tension with its own
`§6.1` line 248 (`0cae979 L0-RAW-ONLY`: "the WORLD_I manifold key did not transfer cross-context") **in
the same document**. **This session appended a dated correction to the end of
`HANDOFF_JUDGMENT_2026-07-06.md`** (§2 item 6 marked WITHDRAWN, §6.1's reading affirmed as the one to
inherit); the memory file `reference_l0_manifold_world_i_2026_06_20.md` still carries zero refutation
markers and needs the same treatment outside this repo's scope.

**S8 — Five of the nine "in-medium routing" negatives ran the task above the substrate's own certified
capacity, but the wall is at most co-determining, not the sole cause.** (negatives CRITICAL-1; referee:
"OVERSTATED (facts confirmed, inference pre-rebutted on disk).") `routing_check.py:72` (`R_BINDINGS=8`)
on `L_INT_VERDICT=10` ⇒ `N=100`; the program's own scout
(`ROUTING_SCOUT_I0SOFTMAX_2026-07-06.md:143-145`): classical capacity `α_c≈0.038` ⇒ `P_max≈3.8` patterns
≪ `R=8`, needing `N≥211`. `flash_routing.py` fixed this (`L=15, N=225`), but `compositional_k_routing.py:
80` and `active_exploration_routing.py:100-101` re-import `L_INT_VERDICT=10 ⇒ N=100` **verbatim**
(grep for "capacity" in either file = **0**). Referee correction: the finder buried the scout's own
adjacent "Synthesis (the honest capacity verdict)" — ROUTING-FAILS is **over-determined**: nothing
writes the 8 bindings anywhere retrievable regardless of capacity, and the static table `24×8=192 > N=100`
with per-context-random mapping means "routing needs DYNAMIC binding, not more static capacity"; plus an
**existing at-capacity in-medium null** already on disk (`DG_KEY_ENCODER_PREREG:25-27`: fixed-K `0.145`
vs chance `0.125` at capacity-compliant `N=225`). Corrected statement: `compositional_k_routing.py` and
`active_exploration_routing.py` **must** be re-scoped "measured over classical capacity, unacknowledged"
— that specific charge stands — but the low-cost `R=3` re-run the finder proposes has a low prior of
reversing the verdict given the no-write mechanism and the existing `N=225` null.

**S9 — Binding-by-relaxation's "uncited symmetric control" is not uncited, and its favorable reading is
wrong-object.** (negatives CRITICAL-3; referee: "PARTLY REFUTED.") `binding_by_relaxation_results.json`:
`J_by_op = {critical: 0.556, ordered: 0.074, disordered: 0.958}`. The finder's claim that "nobody cites"
this is refuted: `SWEEP_A6_METHODOLOGY_2026-07-09.md:51` already cites these exact numbers and flags
binding SUSPECT on their basis. The finder's stronger claim ("the medium-free relaxation DOES the
reframed operation at 0.958 — the constraint-fusion primitive works") is **refuted by per-seed data the
finder did not open**: at disordered, joint relaxation does **not** beat sequential —
seed-101 G1: `J_joint_relax 0.9125` vs `J_sequential 1.000` (`JOINT_LIFT = −0.0875`). The `0.958` reflects
the task being **trivial at weak medium** (chance-shuffled floors up to `0.675`), not fusion working.
The operation of interest (joint lift over sequential) is positive **only at critical**.

**S10 — RESONANCE-FAILS is double-scoped (illegal channel + over-capacity) and is the weakest token in
the corpus.** (negatives SERIOUS-4; referee: CONFIRMED.) Injected via `settle_omega`
(`RESONANCE_ROUTING_PREREG:13,:377,§9~:506-508`, breaks E1/FiniteTempEP premises); also ran at `R=8,
N=100` — capacity-confounded on top of channel-confounded. Its mechanism finding (coupling fights the
address; lock `1.00` pre-gate → `~0.08-0.12` in-grid) is worth keeping; the routing conclusion is not.

**S11 — ACTIVE-EXPLORATION's anti-chaos gate did not exclude the regime it needed; the exploration
OPERATOR was contractive by construction.** (negatives SERIOUS-5; referee: "OVERSTATED.")
`active_exploration_routing_results.json`: `ftle_crit=−0.985`, `non_chaotic:true`, all arms at chance
(`0.125/0.130/0.128`), `N=100` over capacity. Referee correction: the gate (`FTLE≤0.02`) does not
exclude marginal dynamics; the rig's own comment (`:255`) concedes "FTLE <= 0 by construction near
minima" — gradient-descent-plus-noise is contractive by construction, a design flaw in the operator, not
a gate exclusion. Additional negative-side datum the finder's table omits: the `memory_only` control
(`0.1565`) **beat every active exploration arm**.

**S12 — Criticality WAS present on the routing rigs, so the "never tested at criticality" excuse (valid
for passive-kernel) cannot be extended to the routing matrix.** (negatives SERIOUS-6; referee:
CONFIRMED, caveat noted.) `active_exploration_routing_results.json` phase certificate at `K=0.9`:
`r≈0.599-0.613`, `τ_e` 10.9-52.7, `marginal:true`, 3/3 seeds. Caveat: a finite-size marginality
certificate at `N=100` is not thermodynamic criticality, but the point that routing negatives cannot be
waved off the way passive-kernel's never-critical `N0` can (`SWEEP_RECONCILIATION` D2) stands.

**S13 — T1 is recorded as a near-negative while containing the corpus's only relaxational-ruler
positive, suppressed by a metric-shape trap the program had already catalogued once.** (negatives
SERIOUS-7; referee: CONFIRMED, one nuance.) `question_drive_dual_anchor_results.json`:
`paraphrase_plv_star_mean = 0.9420` (min `0.930`) vs. `G1_driveonly_max_plv_star = 0.8015` — a real,
gate-checked lift, but scored FAIL because the frozen `lock_frac` threshold (`≥0.75`) read `0.25`. This
recurrence of "scoring relaxation with a transport ruler" (`HANDOFF_JUDGMENT §6.4`) is exactly the trap
the program had named once already. Nuance: the `σ=0.6` token is `PARTIAL/AMBIGUOUS`, not a bare FAIL
(`σ=0.8` is the separately-tiered `EXACT-MATCH-ONLY`).

### MODERATE / NOTE (kept for completeness; folded corrections only)

- **`KuramotoFlowGlobal.lean` "converges to PLMs" is a subset-⊆ claim sold as convergence** — nonemptiness
  of the ω-limit set is not proven on the non-compact cover; an escaping trajectory satisfies the theorem
  vacuously (kernel MODERATE-6; referee CONFIRMED).
- **The cancellation lemma's honest kernel scope (silent on RESONANCE/GAUGE) is now being re-inflated in
  prose** — `GENERATION_AS_ROLLING_RELAXATION_2026-07-08.md:130-136` re-runs the "one cause explains the
  nine" move E5 already corrected (kernel MODERATE-7; referee "CONFIRMED AND STRENGTHENED" — missed item:
  `STATE.md:121-122` already rules this out explicitly, so the generation doc is a **live contradiction**
  with the active ledger, not merely a restatement risk).
- **A phantom decl-reference (`kuramoto_prune_grad_free`) was on disk** at `Growth.lean:38`; no such
  theorem exists (grep = header line only); E6's prescribed reword had not been applied (kernel
  MODERATE-8; referee CONFIRMED core, sub-claim about E6's history unverifiable in-session).
  **RESOLVED same day: commit `3dbc1f9` replaced the phantom reference with an explicit E6-erratum
  remark (the gradient statement is the UNPROVEN differentiated consequence of `kuramoto_prune_free`).**
- **EDGE_LAW's §5(d.3) borrows mind-side credibility for an α claim, tagged `[DERIVED]` while its
  antecedent is FRONTIER** — mitigated by `VACUUM_AS_COMPUTATION`'s own honest re-tier, which is the
  controlling statement (doctrine MODERATE; referee CONFIRMED with mitigation).
- **GROWTH-HELPS(coarse) survives at exactly its current tier, no higher** — 2 quanta on a 0.0625-
  quantized ruler is the resolution-gate's own knife-edge (`k>1` demanded, `k=2` delivered); "gain
  generalizes" is separately dead (E2, the FALSE-commit tolerance loosening) (positives MODERATE-7;
  referee did not dispute).
- **WINDING-ADDRESS is an adjudicated negative whose "blocked" status in some task-brief layers is
  stale** — full carry-sweep ran (`WINDING_ADDRESS_PREREG_2026-07-07.md`), NO-SEPARATION-WINDOW at every
  carry, already correctly listed as negative #8 in `HANDOFF_JUDGMENT:250` — the staleness is localized
  to the task-brief/ledger layer, not universal (positives MODERATE-8; referee CONFIRMED with temper).
- **Helicity's frozen finite-size token stands only inside a generous tolerance** — `JUMP_G_TOL=0.05`
  (~8% of `2/π`) certifies consistency, not the value; `DRESSED_MS_2026-07-08.md:63` already consumes
  `K_R(T_c-)=0.668` downstream as if it were exact — a tolerance-passed number propagating uncritically
  (positives NOTE-9 / doctrine (a); no referee dispute).
- **EDGE_MEMORY_V2 is the cleanest surviving result in the program, with scope caveats** — frozen prereg
  pre-launch, fresh seeds, bidirectional calibration battery passed, contiguous ≥3-beta plateau at 3/3
  seeds; scope: quenched frozen-K XY lattice under external imprint, not the living CLR substrate, whose
  own learning rule provably repels from the critical point (positives NOTE-10; referee spot-checked
  consistent, disclosed not fully re-auditing internals).
- **Flash key permutation-invariance is a deployment choice, not a construction fact** —
  `flash.rs:17-28`'s canonical fingerprint also carries `2·seq_len` per-position `(sinθ,cosθ)`; the
  histogram-only variant was adopted for Metal reduction-order drift (`0.10-0.47` across forwards, LM-17)
  (pipeline NOTE-1; referee "OVERSTATED").
- **The negatives corpus is narrower than "~19 independent tokens"** — largely one rig family importing
  one task/code/torus; an independent adjudicated core is closer to ~8 tokens (negatives CRITICAL-2;
  referee: the ~8 count is "finder arithmetic, plausible but not a disk fact" — treat as an estimate, not
  a verified count).

---

## §2 THE HARD NEGATIVE CORE (survives ruler, input, endpoint, scale, and selection — after every
correction above)

Six items, adjudicated by the negatives lane and unchallenged by any referee pass:

1. **The settle is a lossy contraction of decodable identity.** `W2-STANDS` (`4412682`) +
   `07a8704`: supervised decode `0.986→0.575` (−0.41, 3/3 seeds), unsupervised `0.814→0.053` (~15×),
   both rulers, adjudicated controls already in the frozen JSON.
2. **An untrained random drive→medium wire does not import addressable identity at any settle depth.**
   `SETTLE-TIMECOURSE` (`38d8d39`): capacity-compliant (`L=15`), supervised, anchor `acc 1.000 / d′10.85`
   at the drive, chance in the reservoir at every depth including `d=0` (not washout — the wire itself).
3. **Meaning-blind input maps make separation unwinnable in principle.** golden hash `0.118` vs. M-1
   similarity-preserving map `0.538/0.575` (`encoding.rs:3-4,20-23` — pure function of `token_id`).
4. **Within energy descent, non-reciprocal `K` cannot route — only the symmetric part enters `−∇H`.**
   Machine-checked: `antisym_dsum_symm_zero` (`Cancellation.lean:53`), `kuramotoGrad_eq_symPart`
   (`:178`) — graph-independent, unconditional. (Scope, per E5/S-MODERATE above: this post-dicts ONE
   routing failure and is silent on RESONANCE/GAUGE — it does not "explain the nine.")
5. **The ω drive channel is theorem-uncovered and empirically destroys what the clamp preserves.**
   `organism.rs:272-274` injects the drive as a natural frequency; `drive_maps` smoke: clamp `0.4375`
   vs. ω `0.1875` (both drive-ceiling `1.0`) — SMOKE, single seed, adjudication VOID, but the only datum
   that exists (S3/pipeline).
6. **Relaxation beats sequential, medium-generically, at criticality (not at disordered or ordered).**
   Correctly-scoped after S9's correction: binding's `J_by_op` shows the joint-vs-sequential lift is
   positive **only at critical** (`CRIT_PEAK` reported `−0.4025` relative to the disordered/ordered
   *raw* scores, but the disordered arm's own `JOINT_LIFT` is **negative**, `−0.0875` at seed-101 — so
   "critical is where fusion pays" survives even though "weak medium already solves it" does not).

**The routing matrix proper** (9× NEGATIVE/VOID, `STATE.md:78`, `7560544`…`ddc61a5`) sits downstream of
this core and is separately scoped by S8/S10/S11/S12 above: five of nine tokens ran over classical
capacity (co-determining, per the scout's own over-determination synthesis, not sole cause);
RESONANCE-FAILS is additionally channel-confounded; ACTIVE-EXPLORATION's null result reflects a
contractive-by-construction operator, not a validated absence-of-chaos regime; and criticality WAS
present on these rigs (so "never at criticality" cannot excuse them the way it excuses passive-kernel).
None of these scope corrections reverse a single token — they narrow what each token is entitled to
claim.

**Sharpest statement of what the hard core forbids** (negatives brief, unchallenged): an architecture
may not (a) store addressable symbols in `θ` and expect survival through continued coupled evolution at
loads at/above `α_c≈0.038·N`; (b) key or read identity from the post-settle state — the settle strictly
contracts it; (c) route via the antisymmetric part of `K` inside energy descent; (d) drive through `ω`;
(e) feed a meaning-blind hash. **It forbids nothing about drive-anchored keys, K-resident addresses,
weak-medium constraint fusion, rehearsal, or scheduled coupling** — see §4.

---

## §3 SURVIVING POSITIVES (after every referee correction)

| result | tier after audit | scope |
|---|---|---|
| **EP direction-parity (V1)** | SURVIVES | `cos_sim_sym ≥ 0.9998` at `β≤0.03`, crosscheck `3.6%` rel err — real; the "EP BEAT exact gradient" reading (S6) does NOT survive (`n=1`, shared LR tuned for the exact arm's basin, coherence gate never fired) |
| **EDGE_MEMORY_V2 (Column A)** | SURVIVES-ADVERSARIAL | scale-free QLRO memory, frozen prereg, calibrated instrument, fresh seeds, 3/3-seed plateau; scoped to a quenched frozen-K lattice, not the living/learning CLR substrate |
| **Memory window at bare `β≈1.12` (`EDGE_MEMORY_V2` Column A)** | MEASURED (window) | the *renormalized* `2/π` reading (Column B) is `SUGGESTED, NOT certified` pending the v3 helicity re-measure |
| **GROWTH-HELPS(coarse)** | SURVIVES-WITH-CAVEATS, no higher | 2 quanta on a 0.0625 ruler — the resolution gate's knife-edge; "generalizes" separately dead (E2) |
| **Helicity `CONSISTENT-WITH-2/π`** | SURVIVES, physics-sector only | tolerance-passed (`JUMP_G_TOL=0.05`), not exact; a downstream consumer (`DRESSED_MS:63`) already treats it as if exact — watch item |
| **Learning is anti-critical (`T3_FISHER_DISAMBIGUATION`)** | EMPIRICAL-ANCHORED (toy) | `I(D)` monotone decreasing across the entire accessible band, no interior bump, `G1 PASS`; toy `N=20`, one instance, direction robust under both projection choices |
| **Binding's positive (`J_by_op`)** | SUSPECT, and now WRONG-OBJECT-corrected | joint-vs-sequential lift is positive only at critical (S9); the "weak medium already solves it" reading is refuted by seed-level `JOINT_LIFT` data; zero random-medium null still exists |
| **T1's relaxational PLV lift** | SUSPECT, ruler-suppressed | real, gate-checked lift (`0.942` vs. drive-only ceiling `0.8015`) that the frozen lock-fraction ruler cannot see (S13) — a live candidate for a re-scored rig, not yet an adjudicated positive |
| **T2 back-pressure (`TRAJECTORY-SHAPE-BOUND`)** | clean, self-scoped | does not speak to a non-settling, continually-unfolding trajectory (its own prereg's disclaimer) |
| **DG-FAILS / SETTLE-TIMECOURSE supervised upper bound** | solid negative, within scope | settled-state features only; superseded in localization by settle-timecourse's depth scan |

**What does NOT survive**: EXP-103's `−46%` (K4), WORLD_I's `+0.092` (S7), U-gate's `r=0.986`
"essentially no information loss" reading and B_succ's crossover at its current tier (K3), WINDING at
`0.31` as anything but an adjudicated negative, "EP beats the exact gradient" (S6), "a feedforward map
provably cannot..." (S2), and "the settle organizes"/"criticality is the wrong operating point" (both
already dead per `STATE.md`'s nine-corrections list, reaffirmed here).

---

## §4 THE TWO SURVIVING FRAMINGS — and the aesthetic-prior warning

Two cross-cutting reframings emerged independently from separate lanes (doctrine and negatives) and
converge on the same structural idea: **the program has been testing for a mind that SITS at one
operating point / uses one mechanism, when nothing on disk requires that, and no rig has ever tested the
alternative.**

**F-SCHEDULE — the doctrine is a window/schedule, not a point.** (doctrine synthesis §"SYNTHESIS,"
negatives F3.) Every sub-claim's own measured optimum sits somewhere other than a single shared `2/π`:
memory's marginal window is at **bare** `β≈1.12` (not renormalized `2/π`, pending v3); learning is
**anti-hot-edge**, cold at the K-side Fisher-max claim (which itself has zero positive corpus tokens —
`LEARNING_THERMODYNAMICS:100-102`) and monotone-decreasing on the D-side (`T3`); separation wants the
**ordered** phase (`w2_separation_diagnosis: S3_optimum_is_edge = false`); the architecture's own A9′
noise cycle is *already* a `β_th` schedule (`BAND_INTERSECTION §4.1:209-217`: "Gradient learning cold,
escape hot"). No frozen token, no kernel node, and no cert requires a mind to *sit* at `2/π`; the
falsifier currently pre-registered (`SWEEP_RECONCILIATION §6`, N-A..N-E) still tests "optimum near
2/π" — i.e., the one-point framing — and both doctrine-referee and negatives-brief flag the same gap:
**a phase-multiplexed schedule arm (time-varying `K_int(t)`: write@weak → retain@QLRO → separate@stiff)
is missing from the falsifier and should be added**, not substituted for it.

**F-COMPOSE — the corpus's ignored positives are exactly the complement of its hard negatives, and no
rig has ever composed them.** (negatives F4, "the corpus's own unarticulated framing.") The hard core
(§2) forbids storing/reading identity in/from `θ` at capacity, routing via antisymmetric `K`, driving
through `ω`, and feeding a meaning-blind hash. Every one of the program's under-used positives lives in
the complement: K-overlay routing at ID-ceiling `1.000` (FLASH, `5293052`), drive-side learned identity
at `0.986`/`d′10.85` (W2/settle-timecourse anchors), learnable in-distribution keys (`0.91`,
grown-encoder), weak-medium constraint fusion (now correctly scoped, per S9, to the critical band). **No
rig has ever run the composed, unblocked path**: M-1 input map → drive-side learned key → fast K-overlay
write (clamp channel, sub-capacity `R`) → joint relaxation, scored relaxationally. If that composition
fails, it would be the program's first genuine architecture-level negative; nothing measured so far
forbids it.

**THE AESTHETIC-PRIOR WARNING (mandatory context for both framings).** `STATE.md`'s own methodology
section records: *"EVERY aesthetically compelling inference that was tested turned out WRONG"* — nine
corrections in one day, six the orchestrator's own, including "criticality-is-beautiful → the-mind-
lives-there" (contradicted) and "the-settle-organizes" (refuted: it contracts, `0.986→0.575`). F-SCHEDULE
and F-COMPOSE are, by construction, elegant unifying stories that explain why every prior negative
"doesn't really count." **That is precisely the shape of every reframe that has previously died on
contact with a symmetric control** (`ERRATA` E5's "the cancellation lemma explains the nine," E8's
"criticality is the wrong operating point" — both explicitly named and killed). Both framings are
therefore entered here as **HYPOTHESIS, not findings**, and neither may be promoted without: (1) a
pre-registered, both-way-token prereg, git-committed clean, before any scoring run; (2) a symmetric
selection budget across every arm (PRIME DIRECTIVE); (3) the schedule/composition arm being the thing
under test, not the frame used to interpret an already-run result. The campaign (§5) is the place these
get tested, not asserted.

---

## §5 THE CAMPAIGN — workstreams now running or queued

Six items, drawn from `foundation/STATE.md`'s own ranked NEXT ACTIONS plus this audit's HYGIENE pass;
this is the complete list of concretely-specified next work visible on disk as of this session (no
workstream is asserted here beyond what `STATE.md` or this audit's own output specifies).

1. **HYGIENE (this workstream).** Documentation truth-maintenance for the audit itself: STALE banner on
   `LIVING_MIND_ARCHITECTURE`, post-verdict erratum on `PASSIVE_KERNEL_PREREG` (conditional-tiering +
   HEURISTIC reclassification), dated correction on `HANDOFF_JUDGMENT` (WORLD_I withdrawal), re-tier
   annotations on `research_registry/CURRENT_STATE.md` (B_succ, U-gate), the alignment-resolved `(c,r)`
   repel sweep (`certs/clr_repulsion/repel_cert_cr_sweep.py`), and this document. Complete as of this
   session; the repel sweep is new K1 evidence feeding item 2 below.

2. **P0 — THE FALSIFIER.** Symmetric nested-CV sweep on a 2D-XY FSS lattice, both `N0`'s medium coupling
   AND `N3`'s `ρ` swept at matched selection budget (`SWEEP_RECONCILIATION §6`). **This audit's addition**
   (F-SCHEDULE, §4): the falsifier as currently specified (N-A..N-E) still tests "optimum near `2/π`" —
   a phase-multiplexed schedule arm should be added before the falsifier is trusted to have tested the
   doctrine's strongest surviving form. K1's `(c,r)` sweep is a directly relevant new input: the repel
   claim it would otherwise lean on is now known to be a `c=1`-slice statement, not flow-wide.

3. **P0 — give binding its random-medium null.** `binding_by_relaxation.py` has exactly two arms; add the
   reservoir/random-medium arm the passive-kernel trial already specifies (`N3`). **This audit's
   correction to the target (S9)**: the object to score is `JOINT_LIFT` (joint-relax minus sequential),
   not the raw joint-satisfaction rate — the raw rate is high at disordered because the task is trivial
   there (chance-shuffled floors up to `0.675`), not because weak-medium fusion works.

4. **P1 — commit referee transcripts + abort logs as first-class artifacts** (ERRATA E7: ~21 referee
   invocations, 100% PASS, zero FATAL kills — a referee that never fails is ritual, not constraint). A
   referee that cannot return FATAL must be re-prompted until it can.

5. **P1 — port the EP-clean phase-clamp channel to the engine**, retiring the EP-illegal `ω`-drive at
   `organism.rs:272`. The clamp channel is the only proven-bounded, EP-clean ear (`Zeeman.lean`); the
   ω-tilt's boundedness has no theorem either way (S3) and empirically destroys separation the clamp
   keeps (`0.1875` vs `0.4375` smoke).

6. **P1 — the physics-sector keystones** (separate program, untouched by any mind-side finding above):
   `z=4` dynamical selection (structural floors proven; realizability a named hypothesis) and the
   `2/π` bare↔dressed / `d=3` closure (the last links: `[H-STIFF]` HYPOTHESIS, and the v3 helicity
   re-measure that K3/§3's memory-window entry is waiting on).

**Not yet a workstream, flagged as a cheap candidate addition**: a sub-capacity (`R=3`, `N=225`,
`α≈0.013`) re-run of `routing_check` to close S8's residual uncertainty about how much of the routing
wall is capacity vs. mechanism — cheap, but the scout's own over-determination synthesis and the
existing `N=225` fixed-K null (`0.145` vs chance `0.125`) already give this a low prior of reversing any
verdict.

---

*Zero retractions of the underlying measured record in this document — every frozen token named above
still holds its number. What changed, across all ten source documents and the edits this session made
from them: labels, tier claims, one prose-vs-theorem gap (K1/S2/S3), one stale document banner (K6),
one withdrawn "un-refuted lead" (S7), two re-tiered registry entries (K3), and one new piece of
first-class evidence (K1's `(c,r)` sweep). The discipline held: every claim in this document traces to a
`file:line` a finder or referee opened this session, and every correction is appended or bannered, never
silently rewritten, per the historical-record rule.*
