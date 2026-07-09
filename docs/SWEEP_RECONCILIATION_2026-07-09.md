# SWEEP RECONCILIATION — what the program actually knows

*2026-07-09 · reconciliation of the six stage audits (A1 assumptions · A2 drive/input · A3 operating-point ·
A4 EP/learning · A5 readout/mouth/binding · A6 methodology). Committed state: foundation HEAD `8ca17ed`,
kernel 166 nodes, gate green. Every load-bearing citation below was re-read on disk this session; no commit
message, doc, or orchestrator summary was trusted as evidence. This document does not average the audits —
where they disagree, the disagreement is surfaced and adjudicated.*

**Read this first (the one-paragraph verdict).** The mind-side arc has produced one genuinely decisive,
verified negative (a strength-swept random reservoir beats our pinned medium at the one joint-CSP task the
settle exists for, 3/3 seeds) and a cluster of honest nulls. But the *interpretation* attached to that
negative — "our physics is decorative / 2.25× worse than random / criticality is the wrong operating point"
— is **not** established: the "critical" arm it indicts was never at criticality, and its competitor was
optimized against the test set while it was pinned by doctrine. The single organizing cause of the whole
divergence set is **not a physics discovery about criticality**; it is a **methodology one — asymmetric
optimization of controls at toy scale**, and it manufactured the strongest *positive* (binding) and the
strongest *negative* (passive-kernel) by the same mechanism running in opposite directions. The Lean kernel
and the physics sector are untouched by this and survive on their own terms.

---

## 1. THE DIVERGENCE TABLE

Each row is a place where the six audits (or an audit and the committed brief) genuinely disagree. Ruling:
**REAL-FINDING** (survives disk check as stated), **ARTIFACT** (an interpretation/label the disk contradicts),
**OPEN** (disk neither confirms nor refutes; the test does not exist yet).

### D1 — "PHYSICS-DECORATIVE / our physics is 2.25× worse than random"
- **A1, A5:** take it at face value — a random reservoir beats our critical EP-trained lattice, so the
  Edge-Law/critical-operating-point doctrine points the wrong way.
- **A3:** rules the *interpretation* an unswept-medium-coupling-scale confound. N3's spectral radius ρ was
  **swept to its best held-out value**; N0 was **pinned at `K_CRIT`**. The comparison confounds medium
  *physics* with medium *strength*.
- **A6:** direction-robust, but the magnitude is inflated — N3 is **best-of-4** on the held-out set
  (selection-on-test).

**RULING — split: the FACT is REAL-FINDING; the strong INTERPRETATION is ARTIFACT.**
- REAL (verified `out_passive_kernel.log`, `passive_kernel_results.json`): J0=0.379, J1=0.126, J2=0.368,
  **J3=0.854**, chance=0.040, g=1.000, J3 wins all three seeds (0.863/0.837/0.863, ρ\*=0.6/0.9/0.6). The task
  is genuinely joint (g=1.000, greedy-unsolvable, raw drive cannot solve — the COMMON classification task
  VOIDED itself at raw-drive 1.000). The settle does real work (J0 0.379 ≫ J1 0.126). This is a valid
  **existence proof that our pinned operating point is not the optimum for this task.**
- ARTIFACT (verified `passive_kernel.py`): the report "physics is *worse than random*" is unproven. N3's ρ is
  chosen by `best_rho = max(n3_sweep, key=…J)` over grid `[0.6,0.9,1.1,1.3]` (:1682) while N0 is pinned at
  `K_CRIT=0.90` (:477). `constraint_subbonds` is the *same object* in every arm (:895–903) — only the medium
  differs — so the arms differ in medium **strength**, not only medium **physics**. Verdict: what survives is
  the narrow "a strength-tuned random medium beats our doctrine-pinned strong medium," **not** "our physics is
  decorative."

### D2 — "N0 is our *critical* lattice"
- **A1, A5:** treat N0 as sitting at criticality (the doctrine's operating point).
- **A3:** N0 is **not** at criticality. `medium_bonds` (:624) is an **all-positive heterogeneous ferromagnetic**
  torus at K_int=0.90; W2 §5 shows a ferromagnetic base orders (r≈0.999) — deep in the **ordered** phase. The
  `K_CRIT=0.90` label is inherited verbatim from `routing_check.py:83`, a **different (input→reservoir)
  substrate**.

**RULING — ARTIFACT (a label error).** Verified: `medium_bonds` builds all-positive ferromagnetic weights;
the `K_CRIT` label's provenance comment cites a different rig (:477). This is the program's own
SAME-VALUE-WRONG-OBJECT failure mode. **Consequence: the passive-kernel does not test "criticality for
computation" at all — it tests one deep-ordered, doctrine-pinned point mislabeled "critical."** This is the
load-bearing correction that reframes D1.

### D3 — Is the BKT critical band the right operating point for a mind?
- **A1:** the Edge Law, as a *mind-operating doctrine*, is CONTRADICTED and was never tested before this week.
- **W2 §5 (committed):** "the separation-optimal operating point is **DEEP ORDERED / STIFF, NOT the marginal
  edge**" (:175); separation is monotone-increasing in coupling; "**No BKT / 2/π test**" exists at this scale
  (:253).
- **A3:** N0 isn't at criticality anyway, and its strong *shared* field actively hurts.

**RULING — OPEN, leaning "not the marginal edge."** Two independent rigs (W2, passive-kernel) agree the
*marginal edge* is not the computational optimum — that much is a REAL-FINDING. But *where* the optimum sits is
genuinely unresolved and rig-dependent, and the two rigs are reconcilable, not contradictory: W2 §5 finds
stiffer-is-better **because each input's clamp differs, so the consensus the free sites reach IS the
input-specific imprint** (:175ff); passive-kernel's medium is a **shared, input-independent** ferromagnetic
field, so its stiffness imposes a *competing* consensus that fights the constraints. One law covers both:
**input-driven stiffness helps; a strong input-independent shared field hurts.** No disordered→critical→ordered
sweep with a 2/π comparison exists at this scale (W2 §5 states this as an honest open). The kernel's edge-*locus*
theorem (registry:59) is untouched — it says *where* the edge sits, never that a mind should live there.

### D4 — Binding-by-relaxation: real positive or refuted?
- **Committed brief:** "the arc's only positive" (AMBIGUOUS; J=0.556 vs chance 0.123, +0.133 over a fair
  sequential router).
- **A5, A6:** SUSPECT. The passive-kernel IS this task plus the missing random-medium null, and the lattice
  **lost** to a generic reservoir.

**RULING — the joint-lift is REAL; the lattice-ATTRIBUTION is ARTIFACT.** Verified: `binding_by_relaxation.py`
has arms `arm_joint_relax` (:479), `arm_sequential` (:487), and `shuffle_instance` (:538) — the shuffle is of
the **task instance**, not the medium; **zero** occurrences of `reservoir`/`random_med`/`medium_bonds`. So
there is no medium-generic null. When one is added (passive-kernel), a generic medium does the joint CSP
better. What survives: "**relaxation > sequential**" (medium-generic), not "**our lattice binds**." FLAG SUSPECT.

### D5 — Does the ω-drive's EP-illegality invalidate the verdicts?
- **A2:** No — the *entire verdict corpus* runs on the EP-clean phase-CLAMP/Zeeman channel; the EP-illegal
  ω-channel appears only in (i) the deployed engine and (ii) the RESONANCE-routing FAIL. But the deployed
  engine *is* ω-illegal, and a smoke datum shows the ω-settle destroys separation the drive holds.
- **A4:** the EP theorems are conditional (IF the settled state is Gibbs); the ω-tilt is unbounded-below and is
  *not* covered by any theorem — only by prose.

**RULING — REAL-FINDING, scoped; NOT the cause of the negatives.** Verified: `organism.rs:272`
(`self.l1.omega[i] = drive[i]`) injects the drive as a natural frequency; `kuramoto.rs:89`
(`d = phase.omega[i] // natural frequency`) confirms it enters as an ω-tilt. `drive_maps_results_smoke.json`:
`omega_jl` held-out 0.1875 (below chance 0.25) vs `m1_phase` (clamp) held-out 0.4375 — **same drive-ceiling
1.0**, so both channels *carry* the info, but the ω-settle discards the separation the clamp-settle keeps. This
is SMOKE (unfired, magnitudes not promoted), so it is a real *liability of the deployed engine*, not an
explanation of W2 or passive-kernel (which use the clean clamp). Independent residual.

### D6 — Bookkeeping integrity (node count, DOF)
- **A5:** STATE.md's "122 nodes" is stale; the committed brief's "36/36/36/36 DOF" is wrong.

**RULING — ARTIFACT (both confirmed).** `registry.yaml` `node_count: 166` (STATE.md header says "registry
(122 nodes)" — STALE). All 12 headroom `mouth_dof` entries in `passive_kernel_results.json` = **35** ((2·B_BAND
+1)·M = (2·3+1)·5 = 35; B_BAND=3 :474, M_VALUES=5 :473) — the brief's "36" is wrong. Non-substantive, but the
brief itself carries errors: it reinforces "verify against disk," not "trust the brief."

### D7 — How wide is the strawman-null flaw?
- **A6:** exactly ONE *other* live positive shares the flaw directly (binding); but *some* flaw down-tiered
  every re-audited favourable token (5/5).
- **A5:** agrees binding is the direct repeat.

**RULING — REAL-FINDING; narrow as a *mechanism*, broad as a *class*.** The direct strawman-null repeat is
binding (one token). But the *class* — hobbled/absent nulls, selection-on-test, unequal-capacity concessions,
wrong-object "critical" labels — recurs across positives. Verified by the commit trail: the first passive-kernel
run (`3f4aedf`) "passed smoke" with **all three nulls strawmen** (J3=0.075, a reservoir null with no constraint
bonds); de-strawmanned (`1932a1f`→`8ca17ed`) it **flipped** to PHYSICS-DECORATIVE. The methodology is
self-refereed at the *instrument* level (gradcheck 1.7e-11, six-token self-test) but not the *procedure* level.

---

## 2. THE ROOT-CAUSE RULING

**Are the divergences one cause or independent? Committed answer: not one physics cause. There is a dominant
methodology cause that ties the largest cluster, plus two genuinely independent residuals. The scariest reading
— "criticality kills the gradient and the separation" — is NOT supported.**

### Ranked

**#1 (DOMINANT) — ASYMMETRIC OPTIMIZATION OF CONTROLS at toy scale ("who gets swept").**
Both the strongest positive and the strongest negative are products of the *same* degree of freedom: which
arm's operating point was optimized against the held-out set.
- The positives were manufactured by hobbled/absent nulls: the first passive-kernel run (J3 off an
  empty-medium null), binding (no random-medium null).
- The flagship negative was manufactured by the *mirror*: N3's ρ swept to best-of-4 on the test set while N0
  was pinned at a mislabeled `K_CRIT=0.90`.
- **Evidence:** `passive_kernel.py:1682` (`best_rho = max … J`), `:477` (`K_CRIT` pinned, provenance a different
  substrate), binding's missing arm (grep = 0), the `3f4aedf→8ca17ed` flip.
- **Falsifier:** a passive-kernel re-run where **both** N0's medium coupling and N3's ρ are swept on a
  **nested-CV** grid at **matched selection budget**. If the structured lattice still loses across seeds, the
  negative is a REAL physics finding and this hypothesis is falsified. If they tie, artifact confirmed.

**#2 — TOY SCALE (N≈20–200; no critical point available).** W2 §5 states plainly that an all-to-all random
graph "has no clean BKT critical point," so the *central doctrine* (operate at 2/π) is **untestable on the very
rigs used to challenge it**. Every quantitative positive AND negative is toy-scoped; only the Lean nodes and the
wall *directions* generalize. This is a real independent limiter, and it is *upstream* of #1: toy scale is *why*
the operating point cannot be principled-ly located, which forces the asymmetric-sweep workaround.

**#3 — TASK MISMATCH: largely a RED HERRING (already corrected).** The passive-kernel task is genuinely joint
CSP (g=1.000, greedy-unsolvable, verified), which is the *right* task for a constraint-satisfier — and the
COMMON *classification* task VOIDED itself (raw drive 1.000). The program already moved off the mismatched
task. Not the cause of the current negatives.

**#4 — ω-drive EP-illegality: genuinely INDEPENDENT, real, but NON-EXPLANATORY.** A liability of the deployed
engine (a real gap: the certified physics is the clamp channel, the vehicle is the ω channel), with smoke that
the ω-settle is actively worse. It does not explain W2 or passive-kernel (clean-channel rigs). Independent
residual to be closed on its own.

**#5 (REJECTED) — "criticality destroys the learning gradient / the separation."** Not supported. A3 shows N0
is not critical; the EP training moved (‖ΔK‖=0.274 on ‖K_init‖=19.156, loss 3.019→2.965, "improved=True", all
seeds). The gradient is not dead. Reject as root cause.

**Net:** the divergence set is dominated by #1 (methodology) fused with #2 (toy scale); #4 (ω) is an independent
real residual; #3 and #5 are not live. The "operating point is fundamentally wrong" reading is itself most
likely a #1+#2 artifact (see D2). **What would falsify the whole ranking:** the symmetric-sweep, nested-CV
re-run of §6. If a properly-swept structured lattice still loses to a properly-swept reservoir at matched budget
and multiple sizes, then #1 is wrong and the negative is a genuine physics result about the substrate.

---

## 3. WHAT WE ACTUALLY KNOW (verified; not padded)

1. **The Lean kernel is real and general.** 166 nodes, gate green, no `sorry`, blessed-three axioms. `finiteTempEP`
   (`FiniteTempEP.lean:206`) is an exact conditional theorem for arbitrary Fintype, arbitrary energy, arbitrary β,
   with the only substantive hypothesis being differentiability of the energy in the *parameter* K: **IF the
   settled state is Gibbs, THEN the two-phase contrast IS the exact loss gradient.** `clrDrift_eq_neg_grad_
   vonMisesPotential` (`CLR.lean:36`) proves the bulk CLR is a gradient flow. The CLR/EP unification (one score
   identity, two objectives: intrinsic coherence vs extrinsic loss) is real and structural.
2. **2/π is IMPORTED, not derived.** Exactly **one** node in the entire kernel is `kind: assumed` — `Foundation.
   Rung1.K_BKT` ("K_BKT = 2/π — IMPORTED Kosterlitz vortex-marginality value; NOT a CLR output," registry:878).
   The kernel proves only the edge *locus* (registry:59) and a *conditional* NK jump (registry:629, "the jump is
   NOT proven; 2/π stays IMPORTED"). The bulk CLR flow **provably repels** from 2/π (`CLR.lean:11–15`, N-CLR-REPEL).
   **No theorem says a mind should operate at 2/π.**
3. **Separation exists but is input-map-bound.** With the meaning-blind golden hash (`encoding.rs:4`, "maximally
   separates consecutive token IDs" — pure function of token_id), held-out decode is 0.118 ≈ chance; with a
   similarity-preserving map, 0.538 (Δ+0.420). Separation's *existence* is downstream of the drive.
4. **The settle contracts and degrades identity.** Held-out decode 0.986 (raw drive) → 0.575 (settled), every
   seed, mean −0.411 (`THE_BAR:20–31`); recovery 0.814 → 0.053. Separation is best DEEP-ORDERED/STIFF, not at the
   marginal edge (W2 §5:175); it dies in the disordered/glassy phase. **No 2/π test exists at this scale**
   (W2 §5:253).
5. **The flagship negative, as measured, is real; its interpretation is not.** J0=0.379 < J3=0.854 (3/3 seeds) on
   a genuinely-joint CSP is verified. It proves the *pinned* operating point is suboptimal. It does **not** prove
   "criticality is wrong" — N0 was never at criticality (D2) and N3 was best-of-4 (D1).
6. **The trade-off law is derived and consistent.** Binding × separation ≈ const (IFT on Hessian blocks); the
   passive-kernel is consistent with it (the same contraction that enables joint CSP collapses decodable identity).
7. **The deployed engine drives ω, which is EP-illegal.** `organism.rs:272` sets `omega[i]=drive[i]`; the tilt
   energy is unbounded-below and covered by no theorem (only the clamp/Zeeman ear is proven bounded-below +
   EP-clean). The certified verdicts avoid this by running on the clamp channel; smoke shows the ω-settle is worse
   (`drive_maps` smoke: 0.1875 vs 0.4375, both drive-ceiling 1.0).
8. **Two positives were manufactured by hobbled nulls, and de-strawmanning flipped one.** Commit trail
   `3f4aedf` (all three nulls strawmen, "verdict held") → `8ca17ed` (PHYSICS-DECORATIVE). Binding still lacks a
   random-medium null (grep = 0).
9. **The standing errata (E1–E5) are correct** (re-verified): GROWTH placement UNRESOLVED not null (3/3 seeds on
   the finer ruler); helicity CONSISTENT-WITH-2/π not "converges" (g_∞=0.504≈½, c_fit pinned at bound);
   multiband UNRESOLVED-BOTH-AT-FLOOR; W3 RESOLVED-BY-CONCESSION + scoped-to-toy; and a **false commit message**
   (`74746eb`: GEN_GAP_TOL loosened 0.04→0.0625 while claiming "everything else identical").

---

## 4. SUSPECT TOKENS (favourable results that may carry the strawman/absent-null flaw)

For each: the specific missing null.

| token | favourable claim | the specific missing null | status |
|---|---|---|---|
| **binding-by-relaxation** (AMBIGUOUS, +0.133 over sequential) | "our lattice binds jointly" | a **random-medium / generic-reservoir arm** (has only joint-relax, sequential, and a *task-instance* shuffle). passive-kernel supplies it → lattice loses. | DOWN-TIER to "relaxation>sequential, medium-generic" |
| **passive-kernel first run** (`3f4aedf`, "LATTICE-DOES-WORK") | "the settle beats the null" | the reservoir null had **no constraint bonds** (J3=0.075, empty-medium strawman). Already corrected; the exemplar of the class. | SUPERSEDED |
| **N0 "our critical lattice"** (used across the arc) | "computation at criticality" | the "critical" label is a **wrong-object substitution** (`K_CRIT=0.90` from `routing_check.py:83`, a different substrate; N0 is deep-ordered, r≈0.999). | RELABEL "pinned deep-ordered medium" |
| **READOUT-LEARNED-LINEAR-CEILING** (learned 0.979 vs forced 0.487) | "a learned linear readout suffices" | a **matched-capacity** forced-vs-learned control at equal DOF (the learned head carries DOF the forced controls lack — an unequal-capacity concession). Ceiling itself decays 0.979→0.721 with dependency length. | TOY-SCOPED; note the concession |
| **helicity JUMP-CONSISTENT-WITH-2/π** | (doctrine-favourable) 2/π supported | a **free (un-pinned) fit** — c_fit sat pinned at its −1 bound; only CI-inclusion survives, point estimate g_∞=0.504≈½. | already E3; keep flagged |
| **GROWTH-HELPS(coarse)** | "growth buys capacity" | a **finer-than-quantum ruler** — the "helps" half is exactly 2 quanta on a 0.0625-quantized ruler. | already E1; the "helps" half is coarse-marginal |

---

## 5. REQUIRED DOWN-TIERS (beyond the standing errata E1–E5)

- **DT-1 — "PHYSICS-DECORATIVE / physics 2.25× worse than random"** → *"at ONE doctrine-pinned deep-ordered
  operating point, our medium loses to a strength-swept random reservoir on joint CSP (3/3 seeds). NOT a test of
  criticality (N0 is deep-ordered, not critical); N3 is best-of-4 selection-on-test."* The strong claim is
  UNPROVEN. (Basis: D1, D2.)
- **DT-2 — "N0 = our critical EP-trained lattice"** → *"pinned deep-ordered (r≈0.999) ferromagnetic medium; the
  `K_CRIT` label is a wrong-object import."* (Basis: D2.)
- **DT-3 — binding "the arc's only positive"** → *"medium-generic relaxation>sequential; lattice-attribution
  refuted by the passive-kernel random-medium null."* SUSPECT. (Basis: D4.)
- **DT-4 — the J3 headline magnitude ("0.854 / 2.25×")** → report **selection-corrected** (best-of-4 on the test
  set) or as an upper bound, not a point estimate. (Basis: A6, `passive_kernel.py:1682`.)
- **DT-5 — bookkeeping** → STATE.md "122 nodes" is stale (disk 166); the committed brief's "36/36/36/36 DOF" is
  wrong (disk 35/35/35/35). (Basis: D6.)

---

## 6. THE SINGLE HIGHEST-LEVERAGE EXPERIMENT

**Build a 2D-XY lattice with finite-size scaling, and run the passive-kernel joint-CSP task on it with a
SYMMETRIC, nested-CV sweep of medium coupling K across the disordered→critical→ordered range, for BOTH the
structured-lattice arm and the random-reservoir arm, with the 2/π point marked.**

This is the experiment W2 §5 explicitly names as the missing piece ("it needs a 2D XY lattice + finite-size
scaling — stated as an open, not faked").

**Why it beats the alternatives.** It resolves the DOMINANT root cause (#1) *and* the KEYSTONE premise (the Edge
Law, A1's premise b) in one shot:
- The **symmetric sweep + nested CV** removes the exact degree of freedom (asymmetric control-optimization)
  that produced both the strawman positives and the "decorative" negative. That directly tests #1.
- The **2D-XY lattice with a real critical point** is the only substrate on which "does computation peak at/near
  2/π?" is even askable — a question that, per W2 §5, has **never been tested at any scale** despite being the
  program's single most load-bearing premise.
- A symmetric-sweep-only re-run (option A) leaves the Edge Law untested (an all-to-all graph has no critical
  point). A lattice-only build (option B) without the joint-CSP task and symmetric sweep says nothing about
  *computation* at criticality. Porting the clamp channel to the engine (option C) fixes a real but
  *non-explanatory* residual (ω) — lower leverage, because the verdicts already run on the clean channel.

**Its nulls (pre-registered, strong — the point is that no arm may be privileged):**
- **N-A (the killer):** the structured 2D-XY arm and the random-reservoir arm, **both** with medium coupling K
  swept over the *identical* grid, **both** selected by **nested CV** (inner fold picks K, outer fold scores), at
  **identical selection budget** (same number of K values, same folds). *No arm pinned by doctrine.* This is the
  mirror-fix for the flaw that produced the current verdict.
- **N-B:** a degree+weight-preserving **shuffle** of the structured lattice at each K (spectrum preserved,
  learned placement destroyed) — isolates "our physics" from "matched spectrum."
- **N-C:** the **raw-drive / no-settle** feedforward arm at every K — the ceiling-confound control; the settle
  must beat *not* settling for the medium to matter at all (the COMMON task voided precisely here).
- **N-D:** run **both** the meaning-blind golden hash **and** a similarity-preserving input map — separation's
  existence is input-map-bound (0.118 vs 0.538), so the sweep must be measured under a map that *can* carry
  meaning, or the whole curve sits at the input-map floor.
- **N-E (FSS):** repeat at ≥3 sizes (L=8,16,32) and test whether the computational optimum's K **moves toward
  2/π** as L grows. A result that survives at only one size is toy-scoped.

**Pre-registered failure conditions (make the experiment able to lose):**
- If the structured lattice's nested-CV best-K does **not** beat the random reservoir's nested-CV best-K at
  matched budget across seeds AND sizes → the "our physics does computational work" thesis is **FALSIFIED at
  substrate scale** (not merely decorative — actively no better than random).
- If the computational optimum sits far from 2/π and does **not** drift toward it with L → the Edge Law, as a
  mind-operating doctrine, is **FALSIFIED**, and 2/π remains a physics import with no computational mandate.
- If the lattice **wins** under this symmetric protocol → the current PHYSICS-DECORATIVE verdict is confirmed an
  artifact (DT-1), and the operating-point question reopens in the program's favour.

---

## 7. WHAT SURVIVES REGARDLESS (theorems + the physics sector)

Accurate, with scope — not consoling.

**The Lean kernel (166 nodes, gate green, no `sorry`, blessed-three axioms).** These are machine-checked and
generalize; they are *not* toy-scoped and *not* touched by any negative above:
- `finiteTempEP` (`FiniteTempEP.lean:206`) — exact, general, **conditional** (the settled state is Gibbs *by
  hypothesis*; GAP-3, free-phase convergence, is untouched, :51). **Honest scope: EP itself is Scellier–Bengio's
  (cited :48); the finite-T formalization and the CLR/EP unification are the contribution, not EP.**
- `clrDrift_eq_neg_grad_vonMisesPotential` (`CLR.lean:36`) — the bulk CLR is a gradient flow; honestly self-scoped
  (bulk only; the flow *repels* from the imported 2/π).
- Cancellation (−∇H reads only the symmetric part even for non-reciprocal K), Growth (consensus = global argmin),
  the edge-*locus* (registry:59), the conditional NK jump (registry:629). `BindingRelaxation`'s LaSalle result is
  **conditional** on an unproven flow hypothesis — flagged, not hidden.

**The wall directions generalize even though the magnitudes do not.** "Separation is input-map-bound," "the
settle contracts," "the marginal edge is not the separation optimum," "relaxation beats sequential" — these are
directional results stable across seeds; the *numbers* are toy-scoped.

**The physics sector (α, g−2, gravity) is a SEPARATE program and this sweep did not test it.** None of the six
audits touched it. Per canon, α=1/137.035999 (1.5 ppb), g=2.002319304355, G=6.674×10⁻¹¹ (6.7 ppm) are the
flagship independently-derived results, and the foundation re-derivation re-tiers them honestly (skeleton EXACT,
2/π decomposed, z=4 dynamical selection open). **The mind-side arc's negatives do NOT propagate to the physics
sector** — but the honest cross-link is that *both* rest on the **same imported 2/π** (registry:878). This sweep
does not validate the physics sector; it simply does not reach it. If the §6 FSS experiment ever *moved* the
computational 2/π, both programs would feel it — which is precisely why closing that import is the highest-value
target for the whole program, mind-side and physics-side alike.

---

*Citations verified on disk at HEAD `8ca17ed` this session: `out_passive_kernel.log` + `passive_kernel_results.
json` (J-values, DOF, ρ\*); `passive_kernel.py:477,624,645,895–903,1674–1682` (K_CRIT provenance, ferromagnetic
medium, constraint-bond identity, N3 selection-on-test); `registry.yaml:59,629,878` + `node_count`; `CLR.lean:11–15,36`;
`FiniteTempEP.lean:48,206`; `organism.rs:272`; `kuramoto.rs:89`; `encoding.rs:4,16`; `W2_DIAGNOSIS §5:175,253`
+ decode :95–100; `THE_BAR:20–35`; `binding_by_relaxation.py:479,487,538` (grep null = 0); `drive_maps_results_
smoke.json` (omega_jl vs m1_phase); `ERRATA_2026-07-09.md` E1–E5; commit trail `3f4aedf→1932a1f→8ca17ed`.*
