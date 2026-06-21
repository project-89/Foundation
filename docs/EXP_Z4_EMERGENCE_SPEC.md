# Experiment Spec: Does z=4 maximize native coherence capital? (Conjecture S, local form)

*PRE-REGISTRATION. The first concrete attempt to move z=4 / the diamond from SOFT-SELECTED toward
DERIVED — the program's keystone **K1 (graph crystallization)**. Specced 2026-06-20.
**Status: NOT YET RUN.** The observable (§2) and the verdict rule (§6) are fixed BEFORE any
computation; that pre-commitment is the entire point — a keystone result is worth exactly what its
protocol's honesty is worth. A positive result obtained by choosing the observable after seeing the
data would be worthless, so the observable is chosen here, blind.*

---

## LOCKED (2026-06-20, before any data — pre-registration record)

Design choices fixed blind, per the user's delegation ("do what you think is best"):
- **§9.1 Operating K** — `K_BKT = 2/π` (per-bond), per the spine §9 framing.
- **§9.2 Realization** — extended periodic patch per geometry.
- **§9.3 Capital normalization** — `I_φ`/PLV primary + per-site `C` secondary; **PASS requires both to agree**.
- **§9.5 Strictness** — `Δ > 3σ_Δ` AND z=4 first in every seed.
- **§9.4 functional + §9.6 coordinates** — to be locked from the **canon** (read, not invented) in the
  sourcing pass now in flight. These are reference material (the instrument's spec), not experimental
  data, so fixing them after reading still precedes — and is blind to — any capital number.

**The one open spec question the sourcing must resolve (or name as a gap): the fair-comparison
normalization.** At fixed per-bond `K = K_BKT`, higher-z geometries receive more total coupling and
synchronize more easily, so raw `I_φ` is monotone in z and would trivially favor z=6/z=12. The
tetrahedron's specialness must be **geometric** (angular isotropy / Dirac-protection), not
coupling-count. Whether the canon frames the comparison at fixed per-bond `K`, fixed per-site total
coupling (`z·K` constant), or via a z-independent intensive capital is **the** determinant of the
result and must come from the canon before the run. If the canon does not pin it, that
under-determination is itself a reportable finding about the experiment's specification.

---

## SOURCING RESULT (2026-06-20 — canon-sourcing workflow `wf_e187d9f6`, all load-bearing claims re-verified first-hand)

The sourcing pass materially **re-poses** this experiment. Five verified findings:

1. **The functional + dynamics ARE sourced (good).** Native capital `C = I_φ·ρ`,
   `ρ = N_active·K̄·B_fb·(1+β·NPD)`, exists as standalone numpy:
   `coherence_lattice/metrics/canon_metrics.py` (verified: `compute_rho`, `compute_coherence_capital`,
   `compute_I_phase` = amplitude-weighted PAS). Living Kuramoto+Shannon-CLR dynamics:
   `papers/publication/clr_bkt_soc/clr_vortex_kbulk_cert.py:220-236` (verified; paper conv `R₀=I₁/I₀`).

2. **The naive experiment is a KNOWN TRAP (verified first-hand).** The canon's existing geometry
   comparison ranked lattices by **raw I_φ**, which is monotone-increasing in z — and **diamond z=4
   LOSES**: `3d_geometry_selection_theorem.md:253-256` (LT-82 §8) gives I_φ(dia)=0.905 < SC z=6=0.941
   < BCC z=8=0.956 at r=5. Energy is worse still (selects FCC z=12, LT-82 Thm 6.1 `:291`). So an
   experiment judged on **raw** I_φ or energy would *falsely refute* z=4 — it would rediscover the trap.

3. **The canon's OWN proposed z=4 selector is COMPLEXITY, not capital, and it is OPEN.** LT-82
   §7/§11 (`:243`,`:325`): *"diamond is selected by complexity, not energy"* — via vortex-loop
   cheapness (E_loop ∝ z) and NPD depth (sparser graph = deeper NPD; ratio 0.134 diamond vs 0.250 FCC).
   The deep z=4-selecting principle is the **OPEN** free energy `F = E − T·S_complexity`
   (`:305` "What is HYPOTHESIS"; `:336` Open Problem 2 — unsolved in 3 theorem docs).

4. **THE REFRAME (why the experiment is still worth running).** The full LT-01 capital `C = I_φ·ρ`
   carries `ρ`'s complexity terms — and **NPD is exactly the diamond-favoring measure** LT-82 names.
   So full capital is itself a *soft complexity selector*, intermediate between raw-I_φ (trapped) and
   the explicit complexity free energy (open). **The canon has NEVER measured full capital across
   geometries — only raw I_φ.** Whether full *intensive* capital reverses the raw-I_φ trap and ranks
   diamond first is **genuinely untested** — and is the real question. → diagnostic cert
   `certs/z4_capital/z4_capital_cert.py` (running 2026-06-20).

5. **REALIZABILITY GAP (a second spec finding).** The spine §9 **non-antipodal** candidate set is NOT
   uniformly space-filling: z=5 cone and the non-antipodal z=6 antiprism **do not tile ℝ³**, so the
   §9.2 "extended periodic patch" realization is ill-defined for them (only z=4 diamond / z=3
   honeycomb-plane / z=6 SC tile — and SC is antipodal, hence excluded by the spine's own constraint).
   The corpus pins exact coordinates for **z=4 only**; z=3/5/6/hyperhoneycomb are not in the corpus.
   Consequence: *"native capital as a function of bond geometry"* is well-posed for the lattice
   candidates but needs a finite-cluster (or Bethe-lattice) formulation for the non-antipodal-only set
   — a genuine re-specification, flagged here, not silently resolved.

**Net:** the keystone's local form is sharpened from *"does native capital pick z=4"* (under-determined,
trap-prone) to the precise, testable pair: **(A)** does the full complexity-bearing capital reverse the
raw-I_φ trap on the realizable control set (the cert now running)? and **(B)** can the non-antipodal set
be given a uniform finite-cluster realization so the spine §9 comparison is even well-posed? The naive
raw-I_φ/energy framing is retired; the canon's true selector is the open `F = E − T·S_complexity`, of
which full capital is the soft proxy this cert tests.

---

Companion: `COHERENCE_FIRST_FOUNDATION.md` §5 (Conjecture S), §9 (the never-run local experiment),
§7 (z=4 is hand-fed in 100% of experiments). Sibling spec: `EXP_KBULK_FSS_SPEC.md` (keystone K2's
empirical half).

---

## 0. Why this experiment, why now

z=4 (the diamond coordination, `z = d+1` in d=3) is the exponent that carries the α skeleton
(`1/V = R₀⁻⁴ = 118.32`, ~97% of `ln(1/α)`). Today it is **SOFT-SELECTED**: every experiment,
incl. `genesis.rs:90` (`DiamondGraph::cubic_3d`), hard-codes the diamond, and the spine (§5,§9)
shows every *selection* route fails — the simplex/Dirac argument forces only `z≥3` + no-antipodes
(LT-82 proves `z≥4`, a **lower bound**, not exactly 4), propagator-matching is circular, and the
metastable band has no z-selectivity. **Selection cannot do it; only emergence can.**

This is the **local, bounded form** of the emergence question. Not "does z=4 crystallize from an
amorphous graph" (the global form — harder, a separate spec), but: *given the candidate
coordinations, does coherence ascent's own quantity — coherence capital — single out z=4?* The
spine §9 calls this "the experiment the whole program has been walking past since 2024."

- A clean **PASS** is z=4's first emergence instance → it moves from the axiom column toward the
  theorem column, and the α skeleton stops resting on a hand-fed exponent.
- A clean **FAIL** is also a real finding → z=4 confirmed soft; Conjecture S needs a different
  mechanism. Publishable either way. **This run must not be run hoping only for PASS.**

## 1. The decisive claim + falsifier (pre-committed)

> At the living operating point (K tied to `K_BKT`, under Kuramoto phase flow + Shannon-CLR
> coupling evolution), does the **equiangular tetrahedron (z=4 simplex)** *strictly* maximize
> **native coherence capital** over the fixed candidate set of equal-length, ℝ³-spanning,
> non-antipodal bond geometries (§3)?

- **PASS** — `C(z=4)` strictly exceeds every competitor by the pre-set margin (§6), AND z=4 ranks
  first in every seed → emergence instance; promote toward an analytic/Lean derivation of z=4.
- **FAIL** — some `g ≠ 4` ties or beats z=4 (within the §6 margin) → z=4 SOFT-confirmed; record the
  winner and the gap; Conjecture S needs another selection mechanism.
- **AMBIGUOUS** — all geometries within noise, or the verdict depends on the normalization (§9.3)
  → inconclusive; report as such; needs a sharper observable / larger system. **Do NOT relabel as
  PASS.**

## 2. The trap, and the pre-committed observable

**The observable is native coherence capital — `C = I_φ·ρ`, and its factors `I_φ` / PLV — measured
on the substrate's own dynamics. NEVER energy. NEVER an imported fermion / Coulomb / propagator
criterion.**

This is the load-bearing pre-commitment, stated before any number exists:

- **Energy** minimization selects **FCC, z=12** — the wrong answer. If the experiment judged
  geometries on energy it would "disprove" z=4 trivially.
- An **imported fermion/Dirac** criterion only forces `z≥3` and is circular (it assumes the matter
  sector it's trying to explain).
- The program's whole claim is that z=4 is what *coherence ascent* selects — so the experiment must
  judge geometries on the quantity coherence ascent actually climbs (`C`), and nothing else.

Fixing this here is what lets a PASS mean *"z=4 emerges from the principle"* rather than *"I found
an observable that happens to like z=4."*

## 3. Candidate geometries (the fixed comparison set)

From spine §9. Each candidate is `z` equal-length bonds from a site, **ℝ³-spanning** and
**non-antipodal** (no bond paired with its negation — the Nelson–Kosterlitz/topological constraint):

| z | Geometry | Bond set |
|---|---|---|
| 3 | octant tripod | 3 spanning, mutually >90° bonds — **coords to LOCK in cert** |
| **4** | **regular tetrahedron / diamond simplex** | `(1,1,1),(1,−1,−1),(−1,1,−1),(−1,−1,1)` — **VERIFIED** (`Diamond.lean`: pairwise dot −1, \|δ\|²=3, zero centroid, angle arccos(−1/3)=109.47°) |
| 5 | non-antipodal cone | 5 bonds, no antipodal pair — **coords to LOCK** |
| 6 | trigonal antiprism | NOT the octahedron (octahedron has antipodal pairs → excluded by the constraint) — **coords to LOCK** |
| — | hyperhoneycomb | the 3D `z=3` line-node analogue — **coords to LOCK** |

**Honesty constraint:** only the z=4 simplex coordinates are given here (kernel-verified). The
z=3/5/6/hyperhoneycomb bond sets must be **locked into the cert from a cited canonical source, not
invented from memory** (§9.6). Any candidate failing {equal \|δ\|, spans ℝ³, non-antipodal} is out
of the comparison — and its exclusion is reported, so the set is never quietly trimmed to favor z=4.

## 4. The native-capital functional, and how it is measured

1. **Realize each geometry** as a small substrate with the given local coordination (default: an
   extended periodic patch, NOT a bare star — so `ρ` / structural richness is meaningful; §9.2).
2. **Run the living dynamics to convergence** at the operating K (§9.1): Kuramoto phase flow (A_φ)
   + Shannon-CLR bulk coupling evolution (A_K, the proven `−∇_K V` channel) [+ persistent vortex if
   the realization supports it].
3. **Extract the capital, INTENSIVELY.** `I_φ` = amplitude-weighted phase alignment (PAS/PLV);
   `ρ` = structural richness; `C = I_φ·ρ`. Report `C` **per-site / intensively**, so the comparison
   is NOT trivially won by higher-z geometries simply having more bonds. Report `I_φ`/PLV
   **separately** from `C` (since `ρ` scales with connectivity, an intensive connectivity-fair
   capital measure is itself a pre-commitment — §9.3).
4. **Use the substrate's canonical `I_φ`, `ρ`, PLV definitions** (cite the canon; do not improvise
   the functional — §9.4).

## 5. Seeds, convergence, averaging

- **≥ 8 seeds per geometry** (beats the documented ~0.006–0.009 seed scatter on K-bulk-class runs).
- **Real convergence check** (Δ over a sliding window < tol → set `converged=true` and stop), NOT
  "stopped at max_steps" — the methodological fix that distinguishes this from prior artifacts.
- Report **mean ± SEM per geometry over converged runs**, plus the **converged-fraction** per
  geometry. Discard degenerate runs (e.g. vortex died, if applicable) and **report the count**.

## 6. Verdict rule (pre-committed thresholds — fixed blind)

Let `Δ = C(z=4) − max_{g≠4} C(g)`, with combined standard error `σ_Δ`.

- **PASS** ⟺ `Δ > 3·σ_Δ` **AND** z=4 ranks first in **every** seed.
- **FAIL** ⟺ some `g ≠ 4` has `C(g) ≥ C(z=4) − 3·σ_Δ` (tie-or-better at 3σ).
- **AMBIGUOUS** ⟺ otherwise, OR the verdict flips under the §9.3 normalization choice.

The `3σ` margin, the per-seed-rank requirement, and the both-must-agree (`I_φ` and `C`) rule (§9.3)
are fixed **here**, before any data.

## 7. Mode, where it lands, path to a theorem

- **Mode:** standalone `numpy`/`scipy` cert (no engine dependency, per foundation rules) →
  `certs/z4_capital/` + a `NodeMeta` of kind `empirical` (Gate 5) or `frontier`.
- **A PASS is an EMPIRICAL emergence instance — not yet a theorem.** It does not, by itself, make
  z=4 `proven`. The path to PROVEN is an **analytic argument that `C[{δ}]` is strictly maximized at
  the equiangular simplex** (a variational / symmetry theorem — a candidate future Lean node). State
  this explicitly so a PASS is never over-read as "z=4 proved." The cert is the evidence that the
  analytic theorem is worth attempting; the theorem is the actual gap-closure.

## 8. Honesty gates (carried from the program discipline)

- **Pre-register** the observable (§2) + verdict (§6) before running — this doc, committed first.
- **Report ALL geometries' numbers** — never drop the losers; the full ranking is the result.
- **Native observable only** — no energy, no imported criterion (§2). If anyone wants the energy
  comparison too, it is a *separate* reported column labelled as the contrast, never the verdict.
- **Report converged-fraction**; an unconverged geometry is reported as such, not relabelled.
- **Normalization sensitivity** (§9.3): if the verdict depends on per-site vs intensive-PLV, that is
  **AMBIGUOUS**, reported loudly — not PASS.

## 9. Decisions for blind approval (lock these BEFORE the run — your call)

*You know the substrate; these are the knobs that must be fixed before I write/run the cert, so the
verdict stays pre-committed. My proposed defaults in brackets.*

1. **Operating K** — `K_BKT = 2/π` (marginality) vs the bulk operating point (`≈1.6`). [default:
   **K_BKT**, since spine §9 frames the experiment "at `K = K_BKT`"]
2. **Substrate realization per geometry** — extended periodic patch vs single star-cluster vs
   fixed-N random graph with imposed local coordination. [default: **extended periodic patch**]
3. **Capital normalization** — per-site `C`; or intensive PLV/`I_φ` primary with `C` secondary; how
   `ρ` is made connectivity-fair. [default: **`I_φ`/PLV primary + per-site `C` secondary; PASS
   requires both to agree**]
4. **Exact native functional** — lock `I_φ`, `ρ`, PLV to their canonical substrate definitions
   (which doc / which `ρ` form). [default: pull from the canonical capital definition cited in
   `Capital.lean`; confirm before run]
5. **Strictness threshold** — `3σ` + per-seed-rank (default) vs stricter.
6. **Candidate coordinates** — confirm the exact z=3 / z=5 / z=6 / hyperhoneycomb bond sets (z=4 is
   fixed & verified). [default: I source them, you confirm, before they enter the cert]

**Once §9 is locked, I write the cert and run it. The verdict criteria are already fixed, so the
result lands wherever the data puts it — PASS, FAIL, or AMBIGUOUS.**
