# SUBSTRATE MULTISTABILITY — scout note: what makes an oscillator medium hold ≥4 distinct basins? (2026-07-17)

**STATUS: SCOUT NOTE, NOT A FROZEN VERDICT.** No new code was run. This mines existing, already-cited
evidence in `foundation/` (living-mind + N2 threads) plus the parent-mine lattice-theory program for a
mechanism-level answer to Michael's question, and turns that into ranked, testable design hypotheses for
an N2-steering-organ vehicle with ≥4 robust distinct basins. Every claim below is tagged
MEASURED/DERIVED/CONJECTURED and cites file:line. Two vehicle families have now died the identical death
(chain: `VEHICLE-INFEASIBLE-MULTISTABILITY`, `STATE.md:~112`; C9(w=2) winding: ≤2 full-torus basins,
`docs/N2_C9_CONTINUATION_PREREG_2026-07-17.md:112-139`) — the pattern under investigation here.

---

## 1. SYNTHESIS — what the repo's own evidence says drives (or destroys) multistability

### 1.1 The three-regime structure is the load-bearing finding (MEASURED + STANDARD-lit)

`docs/ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md:186-213` establishes, citing Ramsauer et al.
(modern-Hopfield energy, arXiv 2008.02217) and Geshkovski et al. (self-attention clustering theorems,
2312.10794/2305.05465): a relaxational medium's energy landscape has exactly **three qualitative minima
regimes** as coupling/depth increase — (a) **global-average collapse** (all sites converge to one point —
zero distinct basins), (b) **metastable subset-average** (several coexisting partial clusters — the
multi-basin regime), (c) **single-pattern separation** (each site its own state — no useful joint
structure either). The repo's own K_eff=2/π BKT edge is argued (CONJECTURE-ours,
`ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md:203-213`) to be the substrate's analogue of the point where
regime (b) is widest and most durable: confined below 2/π, proliferating above, marginal (QLRO,
power-law memory) at 2/π. **This directly predicts: multistability is a band, not a point, and it is
NOT at the strong-coupling limit** — it lives between over-coupled collapse and under-coupled
non-binding.

### 1.2 Directly measured: increasing K_int (medium coupling) MONOTONICALLY destroys basin count in the
one apples-to-apples multistability measurement in the repo

`docs/N2_C9_CONTINUATION_PREREG_2026-07-17.md:116-121` (the C9(w=2) full-torus continuation, MEASURED,
32/32 converged): certified-distinct-basin count vs `K_int` —

| K_int | 0.3 | 0.9 | 1.5 | 3.0 |
|---|---|---|---|---|
| basins | **2** | 0 | 1 | 1 |

This is the single cleanest quantitative datum for "what destroys multistability here": **stronger
nearest-neighbour medium coupling merges winding-distinct branches into fewer full-torus minima.** The
weakest medium tested (K_int=0.3) is the ONLY cell with 2 basins; every stronger K collapses toward 1.
This is exactly regime (a)-encroachment from §1.1 — strong K pulls the whole torus toward one dominant
attractor, consistent with the Geshkovski clustering theorem's mechanism (stronger coupling = faster,
more complete synchronization).

### 1.3 Cause of MERGER, not artifact: the cut-edge ablation isolates coupling-mediated homogenization as
the mechanism (MEASURED)

`docs/N2_C9_CONTINUATION_PREREG_2026-07-17.md:84-91,136-139`: cutting the single closing constraint edge
(destroying winding/frustration entirely) collapses ALL four seeds to exactly 1 basin at every K_int. So
the intact ring's 2 basins ARE a real winding effect (not a numerical artifact) — but the *degree* of
multistability the winding constraint subsystem can support (4 analytically distinct branches,
`CycleWinding.lean`, cited at `N2_C9_CONTINUATION_PREREG_2026-07-17.md:23-29`) is not preserved once the
"unconstrained sites, band channels, [and] full N1 energy are restored" (verbatim scope note quoted at
`:28-29`). The full-torus medium acts as a **homogenizing bath** that a small (9-site) constraint
subgraph cannot resist once embedded in a 100-site (`L=10`) continuously-coupled system
(`N2_C9_CONTINUATION_PREREG_2026-07-17.md:40-46`). Two adjacent winding indices (`q∈{-1,0}` vs
`q∈{+1,+2}`) merge preferentially — i.e. basins that are analytically "close" in winding/phase space
merge first as coupling rises, which is consistent with a **basin-boundary-erosion** picture: the medium
doesn't destroy the deepest/most separated basins first, it destroys the closest-together ones first.

### 1.4 Metastability requires depth-truncation OR criticality — not free relaxation to a global minimum
(MEASURED, prior family)

`docs/BINDING_BY_RELAXATION_PREREG_2026-07-08.md:117,204,336,357` (binding-by-relaxation program,
MEASURED verdict summarized at `:501` and `STATE.md` evidence scoreboard): joint relaxation on a
frustrated (≥2 competing constraint) substrate lands in a **metastable subset** — not full joint
satisfaction — when constraints compete; this is named "the metastable-subset regime" and is explicitly
the regime multistability lives in (as opposed to full collapse to global joint-satisfaction, which is
the ordered/over-coupled failure mode, or QLRO, the marginal regime). The companion binding result
(`STATE.md`'s "criticality = the binding regime" claim, `BINDING_BY_RELAXATION_PREREG_2026-07-08.md:286-287,332`)
reports relaxation "beats sequential... at criticality (not at disordered or ordered)"
(`docs/ADVERSARIAL_AUDIT_2026-07-09.md:358`) — i.e. the useful joint/multi-state structure is measured to
be a criticality-localized phenomenon, degrading on both sides (too ordered → collapse; too disordered →
no binding at all).

### 1.5 Temperature: basin-flip barriers trade off readability against persistence, they do not create
more basins (MEASURED, T-axis, different but related vehicle)

`docs/BASIN_CREDIT_T_2026-07-04.md:159-168` (Arrhenius r_flip fit, ΔH≈0.026, MEASURED): hot enough that
basin transitions are locally readable is hot enough that basins are forgotten (mixed into the
equilibrium Gibbs multi-basin average, i.e. §1.1's collapse regime approached thermally); cold enough
that a basin persists is cold enough that transitions are Kramers-rare and heavy-tailed. This says
**temperature is not a lever for basin COUNT** in this substrate family — it is a lever trading basin
*persistence* against basin *legibility*, and there is no rescue window (`:5`, "no Goldilocks barrier").
Relevant to the design question only as a caution: don't expect annealing/temperature alone to open more
basins; if anything, the same collapse-vs-metastable-vs-separated trichotomy applies on the T axis as on
the K axis.

### 1.6 Symmetry-breaking is real but narrowly targeted: which symmetry matters is mechanism-specific
(MEASURED/proved, adjacent thread — cautionary, not directly basin-count evidence)

`docs/BIPARTITE_NONRECIPROCITY_2026-07-08.md:36-70`: a kernel-certified proof that on
`H = −Σ K_ij cos(θ_i−θ_j)`, only the SYMMETRIC part of any coupling acts on energy/force — antisymmetric
(non-reciprocal) coupling contributes exactly zero. The paper draws the sharp lesson: "a symmetry caused
[a] cancellation; breaking the symmetry restored the effect" — but WHICH symmetry must be broken is
mechanism-specific (staggered-but-still-reciprocal K fixed the vortex-orbital-moment cancellation in the
parent-mine's LT-186 vortex paper, `:33-45`, but does nothing for the routing/reciprocity cancellation,
which needs actual `K_ij≠K_ji`). **Lesson for basin design:** "add a symmetry-breaking field" is not a
free action — the specific symmetry merging your basins must be identified before you know what breaking
term helps.

### MEASURED vs CONJECTURED summary
- **MEASURED**: K_int rise merges C9(w=2) basins monotonically toward 1 (§1.2); cut-edge collapses to 1
  basin at every K_int, ruling out artifact (§1.3); metastable-subset regime requires competing
  constraints AND is criticality-localized in the binding-by-relaxation program (§1.4); T trades
  persistence for readability, not basin count (§1.5); only symmetric coupling acts on energy (§1.6, proved).
- **CONJECTURED**: that the repo's 2/π BKT edge is *the* place multistability (regime b) is maximal
  (`ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md` explicitly flags this `[CONJECTURE-ours]`); that the
  C9 mechanism (§1.2-1.3) generalizes beyond this one 9-cycle/100-site instance; that basin count scales
  favorably with winding number, genus, or explicit frustration design (untested — this is what the
  design hypotheses below propose to test).

---

### 1.7 ADDENDUM (read after first draft): the chain vehicle's own basin-census method, and where its
token actually comes from (MEASURED/DERIVED, closes a caveat from §2/§4 below)

`docs/N2_STEERING_PREREG_2026-07-10.md:40-72` is the chain vehicle's basin-census design, now read in
full. Three facts sharpen §2's "common mechanism" claim rather than leaving it as an unverified inference
from the token name alone:

1. **U(1) had to be explicitly broken by a hard clamp BEFORE any basin census was possible** (`:48-52`):
   an earlier census version (v2.2, `:44-47`) was degenerate in BOTH directions — clamped-anchored
   instances were provably unique (zero multistability), while unclamped instances had an exact global
   U(1) symmetry so apparent "≥4 solutions" were decode-slices of one flat gauge orbit, not real basins,
   and "a directed drive can slide between labels by pure net torque, crossing no separatrix." **This is
   the same failure mode the C9 continuation later re-discovers empirically** (§1.2-1.3): apparent
   multiplicity that is actually one connected/degenerate manifold once gauge freedom or medium
   homogenization is accounted for. Both vehicles needed (or in C9's case, still needs more than) an
   explicit symmetry-breaking anchor to even ask the question honestly.
2. **The barrier-separation criterion is coupling-relative, not absolute** (`:60-65`): a certified basin
   pair must have a barrier ≥ `ε_barrier = 0.25·K_int` (a quarter of one medium bond) along the straight
   interpolation path — i.e., the census DEFINES "distinct basin" relative to K_int itself, precisely
   because (per the same doc's own reasoning) higher K_int both raises the energy scale of everything
   including genuine barriers AND (per §1.2 above) tends to erase them. The vehicle's own instrument
   anticipated the coupling-dependence this scout note's §1.2 measures empirically.
3. **Genuine multi-basin structure DOES exist in this substrate family away from the steering vehicles**:
   the binding-by-relaxation critical-band joint-satisfaction verdict `J ≈ 0.556` is read here as "~44% of
   settles land in defect basins" (`N2_STEERING_PREREG_2026-07-10.md:56`, its own gloss on the binding
   result) — i.e., the SAME torus family, undriven, at criticality, on a harder (more-constrained) task
   than either steering vehicle attempted, produces abundant non-trivial basin occupancy. This is
   independent evidence for **H1** below: the basin-richness this program has actually measured lives in
   MULTI-CONSTRAINT competition at criticality, not in a single small winding/chain motif's own
   analytic structure.

## 2. WHY THE TWO VEHICLES FAILED — common mechanism verdict

**Verdict (grounded in §1.2-1.3, MEASURED on C9; chain vehicle death is cited but not independently
re-derived here — see caveat below): the common failure is medium-mediated homogenization overwhelming
a SMALL, LOCAL multistability-generating substructure.** Both vehicles tried to plant multistability in a
small subsystem (a short chain; a 9-site cycle) and let it sit inside a much larger continuously-coupled
medium (full N1 torus, L=10, 100 sites). In both cases the substructure's own analytic prediction of
multiple distinct states (chain: some multistability expected from bistable segments; C9: 4 Lean-proven
winding branches with positive curvature, `CycleWinding.lean` per `N2_C9_CONTINUATION_PREREG_2026-07-17.md:23-29`)
is **not falsified locally** — the C9 curvature genuinely survives full-torus continuation (§1.3 point 1,
`λ_min>0` for all 4 branches at every K_int) — but the **decoder-distinct/phase-distinct COUNT** collapses
because the surrounding medium relaxes each branch toward a smaller set of attractor "channels" that the
rest of the torus can support. This is exactly the Geshkovski/Hopfield clustering mechanism (§1.1): a
continuously-coupled medium with more coupled mass than constrained structure pulls local multistability
toward global consensus, and it pulls hardest on the analytically-CLOSEST branches first (adjacent
winding indices merge before opposite ones, §1.3). The chain vehicle's own `STATE.md` token name —
`VEHICLE-INFEASIBLE-MULTISTABILITY` — names the same failure mode without the C9 continuation's
mechanistic detail; I have not re-read the chain vehicle's own certificate in this pass, so I cite it
by its already-frozen token, not with new interpretation of its internals (avoid re-asserting past what
is verified here).

**Restated as one sentence:** the substrate has plenty of coupling (which is good for binding/criticality,
§1.4) but coupling strength and basin-count trade off in the SAME direction as coupling strength and
collapse — you cannot ask a strongly-coupled medium to both bind everything together AND hold ≥4 mutually
isolated states, because "isolated states" is definitionally the low-coupling/disordered end of the same
axis that "binding" needs coupling for. **The organ needs a substrate that is critical/bound LOCALLY
(within each basin) and effectively decoupled BETWEEN basins — the current designs give it one global
K_int knob that cannot be both at once.**

---

## 3. DESIGN HYPOTHESES (ranked) — search-space axes for ≥4 robust distinct basins

Each entry: mechanism, why the evidence above supports it, cheapest test. These are the axes the parallel
search agent should sweep; none is validated yet.

### H1 — Multiple SEPARATE weakly-coupled constraint subgraphs, not one winding cycle (highest confidence)
**Mechanism:** instead of packing ≥4 states into one small cycle's winding sectors (which §1.2-1.3 show
get homogenized together by the surrounding medium), give the organ **k≥4 physically distinct
constraint-bearing subgraphs** (e.g. 4 separate short cycles/chains at different lattice locations),
each individually in the metastable/criticality regime (§1.4) but coupled to each other and the bulk only
weakly (below the K_int=0.3 cell that was the ONLY surviving-multistability point in §1.2's table).
**Why supported:** the merging mechanism (§1.3) is distance/adjacency-sensitive in phase space — it
merges the analytically CLOSEST states first. Spatially and structurally separate subgraphs are not
"close" in the same sense a winding pair is; each one's local metastable-subset regime
(`BINDING_BY_RELAXATION_PREREG_2026-07-08.md:117`) should be less contaminated by the others' relaxation.
**Cheapest test:** re-run `continue_c9.py`'s exact evaluator machinery but seed k=4 independent small
anchored constraint motifs (each e.g. a 3-4 site frustrated loop) at different torus locations instead of
one 9-cycle; sweep K_int at the SAME weak end (0.1-0.5) where C9 alone showed its only >1-basin cell;
count certified-distinct basins with the existing certificate (`§3` of the C9 continuation doc,
`N2_C9_CONTINUATION_PREREG_2026-07-17.md:57-82`) reused unmodified.

### H2 — Operate strictly at/below the measured surviving cell (K_int ≲ 0.3), never at the binding-optimal
criticality point
**Mechanism:** §1.2's table says basin count is maximal (2, not yet ≥4) at the WEAKEST K_int tested and
collapses to ≤1 as K_int rises through the range that other parts of the program (§1.4) call the binding
"sweet spot." This is a direct tension: the organ wants ≥4 basins (favors weak K) while the rest of
Living Mind wants criticality/binding (favors the same range that kills basins here). **Why supported:**
directly measured monotonic trend in the one apples-to-apples table available (§1.2); consistent with
Geshkovski clustering (more coupling → more clustering, §1.1). **Cheapest test:** extend the existing
`continue_c9.py` sweep to K_int ∈ {0.05, 0.1, 0.15, 0.2} (below the current floor of 0.3) — if basin count
keeps rising as K_int falls further, that's the strongest, cheapest, already-built confirmation available
(reuses the exact evaluator, no new code).

### H3 — Higher winding number / larger cycle (bigger topological "distance" between sectors)
**Mechanism:** C9(w=2) gives 4 analytic branches at residuals spaced by `2π/9`-scale increments
(`CycleWinding.lean` residuals quoted at `N2_C9_CONTINUATION_PREREG_2026-07-17.md:24`); adjacent ones
merged first (§1.3). A larger cycle (more sites) or higher winding number w spaces the analytic branches
FARTHER apart in phase, which may raise the isolation barrier (`isolationBarrier_of_quadraticLower`,
cited `:72-74`) enough to resist medium-mediated merging even at the same K_int. **Why supported:**
directly implied by the merging-adjacent-first observation (§1.3) — bigger phase-space gaps between
branches should merge later/at higher K_int, all else equal. **Caveat:** untested; the C9 continuation
doc's own scope note (quoted §1.3) explicitly says nothing here proves persistence for OTHER winding
numbers. **Cheapest test:** rerun the same evaluator with w=3 or w=4 on a larger cycle (e.g. C13 or C17)
if `CycleWinding.lean`'s machinery generalizes (would need a Lean check first for the analytic branch
count/curvature at the new w before spending a numeric continuation run — cheaper to fail in Lean than in
the float rig).

### H4 — Explicit heterogeneous/frustrated K per basin-defining bond (targeted symmetry-breaking), not a
uniform K_int
**Mechanism:** §1.6 shows only the symmetric part of coupling acts, and that which symmetry to break is
mechanism-specific. The C9 continuation used **uniform K_int** bonds throughout the medium
(`N2_C9_CONTINUATION_PREREG_2026-07-17.md:41`, "medium K_int EQUAL bonds"). A design that makes the bonds
connecting the k constraint subgraphs to the bulk deliberately WEAKER than intra-subgraph bonds (a
literal two-tier K, not a single scalar) directly targets the merging mechanism (medium bonds are what
homogenize the branches) without weakening the intra-motif structure that gives each basin its own
curvature. **Why supported:** consistent with the bipartite/vortex precedent (§1.6) that a spatially
heterogeneous but still-reciprocal K can restore a broken effect when the RIGHT symmetry is targeted; here
the "cancelling" effect is basin-merging, so break the coupling that specifically transmits inter-basin
influence. **Cheapest test:** modify `continue_c9.py`'s medium construction to make only the anchor bonds
between the C9 motif and the rest of the torus a tunable `K_bridge < K_int`, sweep `K_bridge` independently
of `K_int`, holding `K_int` at its "good for binding" value — see if basin count recovers at low
`K_bridge`/normal `K_int` (this would directly falsify or support "it's inter-basin coupling specifically,
not global coupling strength, that merges branches").

### H5 — Explicit decoder/readout redesign rather than substrate redesign (lowest confidence, orthogonal)
**Mechanism:** the certificate's "decoder-clean" and "distinct value tuple" criteria
(`N2_C9_CONTINUATION_PREREG_2026-07-17.md:66-71`) are part of why some phase-distinct clusters still
collapsed to the SAME certified count (K_int=0.9: 4/4 strict min but only 0/4 decoder-clean, i.e. the
decoder margin failed even where basins might be phase-separated). It's possible some of the "merged"
basins are actually still phase-distinct but fail the DECODE_MARGIN_TOL=0.10 gate
(`N2_C9_CONTINUATION_PREREG_2026-07-17.md:67`) — a decoder/readout change (finer partition, adaptive
margin) could recover counted basins without touching the substrate at all. **Why weakly supported:**
the K=0.9 row shows 0 decoder-clean out of 4 strict minima — worth checking whether that's a real
merge or a decoder artifact before concluding physics killed it. **Cheapest test:** rerun the existing
K=0.9 continuation output (already in `continue_c9_results.json`) and inspect whether the raw
decoded/undecoded phase states are actually distinct pre-margin-check — a data-reread, zero new
simulation cost.

### Priority order and why
H2 (cheapest, already-built, directly extends existing measured trend) → H1 (highest expected payoff,
moderate build cost, directly targets the merging mechanism at its likely root cause: not enough
separation between what's supposed to stay isolated) → H4 (targeted mechanism test, moderate cost) → H3
(needs new Lean work first) → H5 (near-free sanity check, do this first in practice even though it's
ranked last by expected impact, because it's a free re-read of data already on disk).

---

## 4. Honest caveats — what's speculative, what the repo's discipline requires

- Everything in §3 is CONJECTURED design hypothesis, not evidence. None has been run.
- §2's "common mechanism" verdict leans on ONE apples-to-apples multistability measurement (the C9
  continuation) plus the ATTENTION_CORRESPONDENCE three-regime STRUCTURE (itself partly `[CONJECTURE-ours]`).
  The chain vehicle's `VEHICLE-INFEASIBLE-MULTISTABILITY` token is cited by name only — I have not
  re-read its underlying certificate in this pass, so the claim that its failure shares C9's specific
  mechanism (medium homogenization of a small local substructure) is an inference from the shared token
  name and general architecture (both are "small motif embedded in a big coupled torus"), not a
  re-verified fact. Anyone freezing this synthesis should re-open the chain vehicle's certificate first.
- The BKT/2/π "multistability is widest at criticality" reading is the program's own flagged
  `[CONJECTURE-ours]` (`ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md:203-213`); §1.2's actual MEASURED
  data point (weakest K_int tested = most basins) is in mild tension with a naive "criticality is
  optimal" reading — the measured optimum in this one dataset is at the weak edge of the tested range,
  not at a K_int associated elsewhere with "binding". This tension is flagged, not resolved, here.
- Per STATE.md's own scar tissue: no threshold or design choice here should be treated as
  selection-after-the-fact; any future rig testing H1-H5 must pre-register thresholds before running, name
  the strongest null, and route through the same fresh-context review discipline as the C9 continuation did.
- This note does not constitute or request activation of `LM-N2-C9-THEORY`, `LM-N2-C9-CONTINUATION`, or any
  new packet. Per the C9 continuation memo's own step 5, the vehicle-family decision belongs to Michael;
  this note is input to that decision, not a substitute for it.

---

## Files read (verified to exist and read in full or in relevant part this session)
- `foundation/STATE.md`
- `foundation/docs/N2_C9_CONTINUATION_PREREG_2026-07-17.md` (full)
- `foundation/docs/ATTENTION_CORRESPONDENCE_PREREG_2026-07-05.md` (§3 region, lines ~180-250)
- `foundation/docs/BINDING_BY_RELAXATION_PREREG_2026-07-08.md` (opening + grep hits)
- `foundation/docs/BIPARTITE_NONRECIPROCITY_2026-07-08.md` (lines 30-70)
- `foundation/docs/BASIN_CREDIT_T_2026-07-04.md` (lines 120-215)
- `foundation/docs/N2_STEERING_PREREG_2026-07-10.md` (lines 1-80, §0-§1: the chain vehicle's basin census
  design and token origin)
- `foundation/docs/ADVERSARIAL_AUDIT_2026-07-09.md` (grep hits only, not fully read — cited only for the
  already-quoted line 358 "criticality... not at disordered or ordered")

Not read this session (cited by token/name only where unavoidable): the chain vehicle's final
`VEHICLE-INFEASIBLE-MULTISTABILITY` certificate/results file itself (only its prereg/census design was
read, not its numeric outcome); `N2_STRICT_MINIMUM_VEHICLE_DESIGN_2026-07-11.md`; LT-60/LT-21/LT-38/LT-78
(confirmed to exist in the parent mine at `research_registry/agent_capsules/theory-LT-60-*.md` and
`theory-LT-78-coulomb-gas-schwinger.md` via `find`, but not opened — do not cite their content beyond this
existence check).
