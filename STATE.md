# STATE — Live Tracker (single source of truth for current work)

*Updated IN PLACE every session. Not a per-session handoff — this file IS the handoff. Keep it
tight (~150 lines); archive history, don't accrete it. Read AGENT.md first, then this.*

- **Last updated:** 2026-06-23
- **Updated by:** Claude (Opus 4.8) — **Theorem-L arc COMPLETE (Stages 1–3), genuine ascent law kernel-certified:
  gradient-flow descent + LaSalle core + `lasalle_gradientFlow_omegaLimit_subset_critical` (gradient flow ⇒
  ω-limit ⊆ {∇H=0} = phase-locked modes). Registry now 29 nodes; gate green.** Replaces the circular canon
  Thm 7.1 (which assumes `dC/dt≥0` as A10.2). Self-contained: `ϕ : Flow ℝ β`, so ω-limit invariance is
  DERIVED (no assumed hypothesis) — the earlier `isDefEq` "explosion" was just feeding a bare function where
  `Flow.isInvariant_omegaLimit` wants a `Flow` structure. EARLIER this session: **R₀(2/π) interval bound
  COMPLETE — the flagship cert→derived task DONE.** `Rung0_Substrate/R0Interval.lean`: Wallis theory + Taylor-remainder enclosures `I0_taylor_le`/`I1_taylor_le` + **`R0_two_div_pi_bound : R₀(2/π) ∈ (0.3031,0.3033)`** (gated registry node, rung 0, `#print axioms`=blessed three). Kills the 0.2975 erratum at the KERNEL level (not just the cert). **Registry 22→23 nodes; `bash ci/check.sh` green.** Built WITHOUT integral_tsum — finite Taylor + `Real.exp_bound` + Wallis (cleaner than the OPEN_DERIVATIONS plan). Prior: Rung-2 z=4 ladder (Bravais floor+saturation, codim-2, simplex-equiangularity — 22 gated nodes) + RUNG-MONOTONICITY gate LIVE; Foundation = intended PUBLIC repo; mission = rigorous re-derivation. Also: full adversarial re-audit (wf_59f95e64) = **SOUND AND HONEST**, one inherited-and-disclaimed upstream overclaim (LT-82 registry `claim_label: PROVED`, parent `research_registry/theorem_registry.yaml:1562-1564`).

---

## ⇄ SESSION PROTOCOL — read at start, run at end (do this every session)

**ON START:** read `AGENT.md` (load order), then this file top-to-bottom. Pick a task from
"Next actions" / open frontiers / errata. That is your whole onboarding — do not load the corpus.

**ON CLOSE (before you stop — not optional):**
1. **Update this file IN PLACE** — bump `Last updated`/`Updated by`; move done items out of
   "Next actions"; re-rank. STATE drifts the moment this is skipped.
2. **Verify before you write** — every file you cite exists (`ls`/Read it); every number was run,
   not remembered (the program's lived failure mode — see Process note).
3. **Re-gate + commit** — run `bash ci/check.sh` (build · gen_views axiom gate · generated-pure ·
   certs must ALL pass); commit `generated/registry.yaml` if it changed. Message states verified
   vs claimed; end with the Co-Authored-By line.

*The axiom gate is now MACHINE-ENFORCED (`ci/check.sh`); a sorry'd `proven` node turns it red
(`ci/negative_test.sh`). The ON-CLOSE discipline is still self-reported until CI runs on a remote
(Next action #1).*

---

## Current focus — Theorem-L arc (the genuine ascent law)

**Theorem-L arc COMPLETE (Stages 1–3), 29 nodes, gate green — the genuine ascent law is kernel-certified.**
**Stage 1** (`Ascent.lean`): gradient-flow descent `φ̇=−∇H ⇒ d/dt H(φ)=−‖∇H‖²≤0`. **Stage 2** (`LaSalle.lean`):
LaSalle core on mathlib `Dynamics/OmegaLimit` — `tendsto_lyapunov_atInf` + `lasalle_const_on_omegaLimit`
(V≡c on the ω-limit, T2 cluster-point argument). **Stage 3** (`LaSalle.lean`):
`lasalle_gradientFlow_omegaLimit_subset_critical` — **gradient flow ⇒ ω-limit ⊆ {∇H=0} = phase-locked
modes** (on the invariant ω-limit H≡c ⇒ `d/dt H(ϕ s y)=0`, but Stage 1 gives `=−‖∇H(y)‖²` ⇒ `∇H(y)=0`).
This IS the program's "converges to PLMs", replacing the circular canon Thm 7.1. **No assumed
invariance/identity** — `ϕ : Flow ℝ β` (mathlib's bundled flow), so invariance is DERIVED via
`Flow.isInvariant_omegaLimit` and `ϕ 0 = id` is free (`Flow.map_zero`). (The earlier `isDefEq`
"explosion" was a type error in disguise: that lemma wants a `Flow` structure, not a bare function —
ω-limit invariance genuinely needs the flow composition law. Diagnosed by bisection: bare ϕ explodes
even at β=ℝ/200k; `ϕ : Flow` typechecks instantly.) **Remaining polish:** package the coherence
gradient flow as a concrete `Flow` (needs the ODE flow construction); the `I_φ↔−H` capital restatement
(editorial); instantiate H = the Kuramoto energy (show its flow IS −∇H).

## Older focus

**Founding done; now migrating the corpus into `foundation/` rung by rung, with the anti-drift
machine enforcing honesty.** Spine + methodology + the enforcement gate are in place, and the
Rung-0 substrate (primitives → capital → CLR) is kernel-certified. Near-term: keep climbing
(Rung-1/2 matter sector), host CI on a remote, extend the gate to numeric/empirical certs.

**Mission clarified (2026-06-20, user): this is a *rigorous re-derivation that closes gaps*, not
mere consolidation — honest labeling is the METHOD that exposes broken links, not a ceiling on
ambition.** AGENT §0.5 + VISION reconciled to say so. The two keystones (z=4 emergence, K_BKT
pinning) are now PRIMARY derivation targets, not frontier-to-leave. **ACTIVE:** z=4 graph
crystallization opened as a PRE-REGISTERED derivation cert (`docs/EXP_Z4_EMERGENCE_SPEC.md`,
local form) — design locked blind, canon-sourcing of the `I_φ`/`ρ`/PLV functional + candidate
geometries in flight.

## Last verified state (receipts — all `bash ci/check.sh` green)

- **The anti-drift machine is LIVE.** `Tools/GenViews.lean` scans the compiled env for `NodeMeta`,
  runs `collectAxioms`, GATES every `proven` node (basis ⊆ `AXIOM_ALLOWLIST.txt`, no `sorryAx` →
  else exit 1), emits `generated/registry.yaml` (22 nodes). Runs interpreted (`lake env lean
  --run`, no native mathlib compile). **Negative test PROVEN:** a sorry'd `proven` node →
  `GATE FAIL … axioms = [sorryAx]`, exit 1. `bash ci/check.sh` runs all gates. Not yet on GitHub
  Actions (no remote — Next #1).
- **RUNG-MONOTONICITY gate LIVE (2026-06-20).** `gen_views` now also walks each node's
  constant-dependency graph (`getUsedConstantsAsSet`, pruned at non-`Foundation` names) and exits 1
  on a *cross-rung leak* — a node transitively depending on a HIGHER-rung node. So the rung escalation
  grid is a **Lean-ENFORCED invariant, not honor-system.** Positive: 20 nodes rung-clean. **Negative
  test PROVEN** (`ci/rung_negative_test.sh`): a rung-0 node re-exporting the rung-2 `bravais_rank_bound`
  → `RUNG LEAK … (rung 2 > 0)`, exit 1. ARCHITECTURE §4 corrected (the enforcement is the gate, not
  the Lean compiler — an upward import compiles fine; the gate catches it).
- **Rung-0/1/2 substrate migrated, kernel-certified, NO axiom** (each `#print axioms` =
  `[propext, Classical.choice, Quot.sound]`, no `sorryAx`; 22 nodes in the gated registry) — the
  chain from the two primitives:
  - **Primitives** (oscillator φ∈S¹+a≥0, coupling K≥0) — `Rung0_Substrate/Primitives.lean`.
  - **Capital (LT-01)** `C=I_φ·ρ` def + both-required + product-rule + saturation — `Capital.lean`.
    *Scope held: this is the product ALGEBRA; the ascent law `dC/dt≥0` (Thm 7.1 / Theorem L) is
    PROVEN-CONDITIONAL on A1–A10 + LaSalle and is left FRONTIER, not claimed here.*
  - **Bessel from scratch** `I₀,I₁,R₀` (von Mises integrals) + `d/dK log I₀=R₀` (diff-under-integral)
    + `R₀′=1−R₀²−R₀/K` (`I₁′=I₀−I₁/K` by integration-by-parts) — `Bessel.lean`/`BesselDeriv.lean`.
  - **N-CLR-GRAD** bulk Shannon CLR `K̇=η[c·R₀−2K/r] = −∇_K V`, `V=η[−c·log I₀+K²/r]` — `CLR.lean`.
  - **N-CLR-FIEDLER** `Σ_i(g_i−⟨g⟩)=0` (structural channel can't move ⟨K⟩) — `Fiedler.lean`.
  - **K_BKT=2/π IMPORTED** label + `π·K_BKT=2` — `Rung1_EM_2D/Critical.lean`.
  - **Diamond simplex** (static tetrahedral geometry; NOT emergence) — `Rung2_Matter_3D/Diamond.lean`.
  - **Dirac sector (Rung 2)** — chiral grading `{Γ,H}=0` (LT-89, particle-hole symmetry, the
    Dirac/electron-as-vortex-line structure) + the Clifford `{σx,σy}=0`/`σx²=I` (LT-80, the g=2 root)
    — `Rung2_Matter_3D/Dirac.lean`.
  - **Bravais rank bound + saturation (Rung 2, NEW 2026-06-20, 4 nodes)** — `Rung2_Matter_3D/BravaisBound.lean`.
    FLOOR: `z ≥ d+1` for a bipartite 2-site lattice whose NN bonds span ℝ^d (`bravais_rank_bound`, LT-85
    Thm 2.1, via `finrank_vectorSpan_range_add_one_le`) + d=3 `z ≥ 4` (`diamond_z_ge_four`, LT-82 Thm 3.1).
    SATURATION: `bravais_bound_tight` (∃ d+1 vectors spanning ℝ^d, the corner simplex) + `diamond_tetrahedron_spans`
    (the (1,1,1)… tetrahedron spans ℝ³, via explicit `eᵢ=−¼(…)` combos). **So z=4 is kernel-certified as BOTH
    the exact minimum (z≥4) AND realized by the diamond (z=4); only the *dynamical selection* of the minimum
    stays FRONTIER (the open complexity free energy).**
  - **Codim-2 nodal theorem core (Rung 2, NEW 2026-06-20, 4 nodes)** — `Rung2_Matter_3D/CodimTwo.lean`.
    `codim_two_kernel`: a submersive ℂ-valued constraint (the structure factor's differential at a regular
    zero) has kernel/tangent dim **d−2** (rank-nullity + `finrank_ℝ ℂ = 2`) — *why band touchings are
    codim-2*. + the ladder `codim_two_dirac_points`/`_nodal_line`/`_nodal_surface` (d=2→0 POINTS, d=3→1 LINE,
    d=4→2 SURFACE — honeycomb-points → diamond-lines, the necessity half of the 2D→3D promotion). **GLOBAL
    `(d−2)`-MANIFOLD statement = MATHLIB GAP (FRONTIER/upstream):** regular-value theorem unformalized + no
    `Submanifold`/codim notion (local IFT core exists at `HasStrictFDerivAt.implicitToOpenPartialHomeomorph`).
  - **Simplex equiangularity (Rung 2, NEW 2026-06-20, 2 nodes)** — `Rung2_Matter_3D/Simplex.lean`
    (sub-namespace `…Simplex` to avoid `Diamond.lean` name clashes). `equiangular_zero_sum_inner`:
    equal-norm, equiangular, zero-sum d+1 vectors ⇒ **s + d·c = 0** (so c=−s/d) — the maximally-symmetric
    z=d+1 simplex, coordinate-free (from ‖∑δ‖²=0). + `diamond_equiangular`: the d=3 instance on the actual
    tetrahedron (s=3, c=−1 ⇒ 3+3(−1)=0), tying `Diamond.lean` to the general theorem. Generalizes the
    diamond's δᵢ·δⱼ=−1, |δ|²=3 to all d (LT-85 §2.1). *(gen_views `maxHeartbeats 0` to handle the heavier
    InnerProductSpace nodes.)*
- **Certs (standalone numpy+scipy, no engine dep):** `R₀(2/π)=0.30320246` (matches 1.7e-9, ≠0.2975 —
  the 0.2975 guard); bulk CLR REPELS from 2/π (`dK̇/dK=+0.143>0`, well at K≈2.72 ≫ 2/π); the **α
  read-out** `1/α_BKT=137.032` from R₀ (`R₀⁴·(π/4)^(1/√e+α/2π)`, the z=4 skeleton ~97%; −28.8 ppm —
  honest: imported 2/π + selected z=4, the measured 137.036 needs an open-coefficient VP step).
- **Honest-scope correction (per the verification critic):** the *Lean analytic chain* (Bessel →
  R₀′ → N-CLR-GRAD gradient-flow) is axiom-free; the **repulsion SIGN at 2/π is cert-verified
  (numeric), NOT a kernel theorem** — "axiom-free" applies to the analytic identities feeding it,
  not the repulsion conclusion. (In-file docs already say this; the fix is to the headline phrasing.)
- **Adversarial verification (workflow `wf_595fd645`):** all 8 node groups faithful / honest-scoped /
  no-overclaim / math-sound / axiom-clean (critic re-ran `#print axioms` independently). Minor notes
  addressed: the repulsion is robust for all `r>4.63` (not just `r*=6.92`); K_BKT `.assumed` is the
  closest honest NodeKind to IMPORTED.
- **Grounding / indices:** **`docs/MIGRATION_STRATEGY.md`** is the master plan — all 189 LTs
  classified by import mode (~48 lean / ~13 cert / ~96 empirical / ~25 frontier / 6 refuted) into
  an ordered Lean queue + buckets, with the **next-10 ready-now Lean shortlist**. Inventory:
  **`docs/LT_MAP.md`** (all 189, title/summary/label/status). The **open-gap ledger** is
  **`docs/OPEN_DERIVATIONS.md`** — every cert/label/conditional/frontier sorted by what it would take
  (kind-A formalization gap vs kind-B physics gap). Also `docs/MIGRATION_PLAN.md` (Rung-0 DAG) and
  `docs/LT_1_20_REVIEW.md`. Migrated: ~8 LTs (✓/◐) + 1 refuted, of 189 — **LT-82 deepened + LT-85
  added this session** (Bravais `z≥d+1` floor + saturation, codim-2 core, simplex-equiangularity;
  **+10 Rung-2 nodes, registry 12→22**). **⚠ LT_MAP.md migration-status column NOT yet updated for
  LT-82/85 — a roadmap follow-up for the next agent.**

## Next actions (ranked)

**▶ TOP PICKS for the next agent (2026-06-20 close):** (1) **registry-drift fixes** — LT-80/89
HYPOTHESIS→proven (chiral grading IS proven in our Lean), "LT-81" collision (2D-honeycomb selection
paper unregistered) — quick honesty win [item 6d] · (2) **LaSalle → mathlib** [item 7] — the
HIGH-VALUE patch: unlocks the ascent law Theorem L (the program's CENTRAL law `dC/dt≥0→PLMs`);
deliberate sub-project, NEVER axiomatize · (3) **R₀(2/π) interval bound** [item 1, P1 flagship] ·
(4) **CI-on-remote** [item 2, P0] · (5) **migrate-rung LT queue** (LT-02/LT-18…) [item 3] · (6) open
**Rung 3** (SO(3)/strong, green-field). **z=4 structural ladder (Bravais floor+saturation, codim-2
core, simplex-equiangularity) + the RUNG-MONOTONICITY gate = DONE this session — see "Last verified
state" above. Item 0 below is now HISTORICAL** (its "NEXT options" wording is stale: simplex + the
rung gate are DONE; the §4-overstates note is obsolete — §4 was corrected). Only the z=4 *dynamical*
keystones remain FRONTIER: the complexity free energy `F=E−T·S_complexity` (selection), K_BKT pinning,
and the codim-2 global manifold (mathlib gap).

0. **P0 — ACTIVE — z=4 keystone, the mission's primary derivation target. Reframed STRUCTURAL this
   session.** The variational route (does native capital maximize at z=4?) **degenerated**: the canon
   capital's `B_fb = 1−μ₂` is identically 0 on BIPARTITE graphs (the −1 random-walk eigenvalue → μ₂=1),
   so `ρ=C=0` across the whole (bipartite) candidate set — `certs/z4_capital/z4_capital_cert.py` runs
   and honestly reports `EXPERIMENT BLOCKED` (max C/N=2.3e-15). Pivoted to the **structural ladder**
   (honeycomb z=3 → diamond z=4 = the z=d+1 *simplex* family; full LT trail in `EXP_Z4_EMERGENCE_SPEC.md`
   SOURCING RESULT). **DONE this session: the FLOOR (`z≥d+1`/`z≥4`, LT-85 Thm 2.1 / LT-82 Thm 3.1) **AND SATURATION**
   (z=d+1 achievable + the diamond tetrahedron spans ℝ³) PROVEN in Lean — 4 kernel-clean nodes**
   (`Rung2_Matter_3D/BravaisBound.lean`: `bravais_rank_bound`, `diamond_z_ge_four`, `bravais_bound_tight`,
   `diamond_tetrahedron_spans`). **z=4 is now certified as the EXACT minimum AND realized by the diamond.**
   **DONE this session too: CODIM-2 CORE** (`Rung2_Matter_3D/CodimTwo.lean`, 4 nodes — `codim_two_kernel`
   + the point/line/surface ladder; the honeycomb-points → diamond-lines necessity, the 2D→3D forcing
   half). GLOBAL `(d−2)`-manifold = MATHLIB GAP (FRONTIER, regular-value theorem unformalized). The
   SELECTION of z = *exactly* d+1 stays FRONTIER = the open complexity free energy `F = E − T·S_complexity`
   (LT-82/85 OP2). **NEXT clean Lean options:** simplex-equiangularity (`δᵢ·δⱼ=−1/(d+1)`, general-d, quick) ·
   the **rung-monotonicity gate** in gen_views (makes the rung structure Lean-ENFORCED not honor-system —
   ARCHITECTURE §4 currently overstates "cross-rung leak fails to compile") · registry-drift fixes
   (LT-80/89 HYPOTHESIS→proven) · or open **Rung 3** (SO(3)/strong, green-field). The
   dimensional-reduction promotion (diamond = 3 stacked (111) honeycombs, LT-82/85 OP4/5) is the
   candidate route to make z=4 *forced* not selected. **Registry drift to fix:** LT-80/LT-89 tagged
   HYPOTHESIS despite 8/8 PASS (chiral grading is PROVEN in our Lean); "LT-81" collides (2D-honeycomb
   selection paper unregistered).

1. **✅ DONE (P0 flagship) — `R₀(2/π)` value derived in Lean (cert → kernel-certified bound) + α skeleton.**
   All 4 stages landed + gated (`Rung0_Substrate/R0Interval.lean`, registry **24 nodes**): Wallis theory
   (`W 0..W 12`, closed form `W(2j)=π·C(2j,j)/4ʲ`) → Taylor-remainder enclosures `I0_taylor_le`/`I1_taylor_le`
   (`Real.exp_bound` + Wallis, NO integral_tsum) → `R0_two_div_pi_bound : R₀(2/π)∈(0.3031,0.3033)` →
   **`inv_R0_pow4_skeleton : 1/R₀(2/π)⁴∈(118.1,118.6)`** (the α `R₀⁻⁴` skeleton, =118.32, ~97% of ln(1/α)).
   **The 0.2975 erratum is now a KERNEL theorem-violation.** **Remaining α follow-ons (cheap-ish):**
   full `1/α_BKT=137.032` (needs the `(4/π)^{1/√e+α/2π}` rpow/log/exp step — a separate interval task,
   NOT trivial), the LT-186 ratios (`K_cross=8/π²`, `R₀(K_cross)=3/8`), the Bessel roots `r_c=1.528`/`K*=0.97`
   (IVT + interval eval on R₀/R₀′). Tighten R₀ to 1e-7 with `pi_gt_d20`/`lt_d20` if wanted.
2. **P0 — Host CI on a remote.** Gates work locally (`ci/check.sh`, `ci/negative_test.sh`);
   remaining: register a `foundation/` remote (public/private + GitHub org = user's call), drop
   `ci/foundation-ci.yml` into `.github/workflows/`, confirm green + red-on-negative-test on a PR.
   This is the last step to make the discipline fully enforced (not self-reported).
3. **P1 — Migrate up the rungs (the core loop).** The whole corpus is now mapped/triaged →
   **`docs/MIGRATION_STRATEGY.md`** (the master plan). **Lean import queue, ready now (do in order):**
   **LT-02** (Lyapunov `dH/dt≤0`) · **LT-18** (Gibbs monotonicity `dE/dβ=−Var` — top pick) · LT-03
   (spectral thresholds) · LT-13 · LT-71 (Furry/Z₂) · LT-12 (Bloom/Doom) · LT-57 (entropy–spectrum,
   rides Bessel) · LT-04 (NPD Laplacian) · LT-07 · LT-80-extend. Then the Bessel/entropy ridge
   (LT-57–68), the Clifford/Dirac sector (LT-95/100/101), finite-group rep-theory (LT-87/109/116/118),
   the hard QFT back-half (LT-41–54, imported uniqueness). **Certs** (~13 headline constants: α done,
   G, Koide, m_p/m_e, noise law) are independent — knock out in parallel. Empirical bulk (~96) stays
   provenance; frontier (~25) honest-open; refuted (6) skip.
4. **P1 — Extend the gate to numeric/empirical nodes.** Wire `gen_views` Gate 4/5 to re-run certs
   keyed to `NodeMeta.cert`/`.script`, so the `R₀`/repulsion certs are CI-enforced as nodes (today
   `ci/check.sh` runs them but they aren't tied to ledger entries).
5. **P1 — `kbulk_fss.rs` + FSS run.** Spec `docs/EXP_KBULK_FSS_SPEC.md`; step-0: reproduce the Python
   `1.597` anchor @ L=6,8. Closes the empirical half of K_bulk→16/π² (EMPIRICAL-conditional, ~1.5%
   low, `converged:false` at L=8; spine §8).
6. **P2 — Errata long tail (author/user calls).** (a) `clr_bkt_soc` BODY prose still asserts the
   refuted thesis (~11 spots) — author reframe/retract (abstract is flagged). (b) corpus-wide "zero
   free parameters" in ~8 other papers (some about G — different input structure). (c) the "Diamond
   selection PROVED" labels (z=4 soft-selected). The 4-named-errata pass is committed (parent `66ad35b5`).
   (d) **NEW — 11 LT-1..20 registry drift flags** (`docs/LT_1_20_REVIEW.md`): LT-04/05/07/12/13/14/16/17
   PROVED→conditional · LT-06 PROVED→EMPIRICAL · LT-20 PROVED→status-map · LT-01 PROVED rounds up the
   ascent law. A registry-honesty pass, not done here.
7. **P2 — Upstream LaSalle to mathlib** → promotes Theorem L frontier → proven.

## Open frontiers (the two deepest — the program's keystones)

- **Graph crystallization.** Does z=4/d=3 *emerge* from the dynamics, or is it hand-fed? Every
  experiment (incl. `genesis.rs`) runs on a hard-coded diamond; z=4 is SOFT-SELECTED. Decisive
  experiment: CLR on an amorphous initial graph → does z→4 crystallize? (Conjecture S; spine §5,§9.)
  **→ LOCAL form now PRE-REGISTERED (`docs/EXP_Z4_EMERGENCE_SPEC.md`, 2026-06-20): does the
  equiangular tetrahedron strictly maximize native capital over the candidate coordinations?
  Canon-sourcing in flight. The global amorphous-graph form remains the harder, separate experiment.**
- **Criticality pinning.** Why does the vortex pin K at K_BKT=2/π? Bulk CLR provably repels;
  single-λ self-tuning is REFUTED. Open: derive the vortex free-energy cost from the Kosterlitz RG
  with the BKT value as a one-λ functional minimum — or confirm 2/π is irreducibly imported (spine §3,§8,§9).

## Recent decisions

- **Big next arc = close Theorem L (the ascent law) (2026-06-22, user) — but SCOPING FOUND THE CANON
  STATEMENT IS CIRCULAR (new finding, source-verified).** The canon "Theorem 7.1 (coherence ascent)"
  (`canon/v4_2026-02-14/01_coherence_capital_product_theorem.md:725-751`) does NOT derive `dC/dt≥0`:
  its proof line 740 reads *"Item (1) is exactly assumption (A10.2)"*, and A10.2 (line 720) literally
  assumes `I(t)=dC/dt ≥ δ₊`. So the "central law" bakes ascent into a hypothesis and the theorem is just
  Lebesgue bookkeeping of A10.1/2/3. **LaSalle is NOT used in 7.1** — the genuine Lyapunov content is the
  AUXILIARY Thm 7.2 (Lohe/Kuramoto consensus: `V=½Σ‖xᵢ−xⱼ‖²`, `dV/dt ≤ −2κλ₁(L_G)V`). This sharpens the
  standing LT-01 drift flag (PROVED rounds up the ascent law) with the exact mechanism. **REFRAME:** the
  arc should target the GENUINE Lyapunov-descent law, not the circular 7.1 —
  (1) **✅ DONE — Kuramoto/XY gradient-flow descent** `Rung0_Substrate/Ascent.lean`: `gradientFlow_hasDerivAt`
  (`φ̇=−∇H ⇒ d/dt H(φ)=−‖∇H‖²`) + `gradientFlow_descent` (`⇒ d/dt H(φ)≤0`), abstract on any real Hilbert
  space (`HasGradientAt`+`comp_hasDerivAt`+`toDual`), kernel-clean (blessed three), registry **26 nodes**.
  This is the honest core the circular 7.1 only ASSUMED; (2) **✅ DONE — LaSalle invariance principle (core)**
  `LaSalle.lean` built on mathlib `Dynamics/OmegaLimit` (`mem_omegaLimit_iff_frequently₂` + `MapClusterPt`
  + `tendsto_atTop_ciInf`; LaSalle/Lyapunov themselves ABSENT — upstreamable): `lasalle_const_on_omegaLimit`
  (V≡c on the ω-limit) + `tendsto_lyapunov_atInf`; with `isInvariant_omegaLimit` ⇒ ω-limit = invariant
  subset of `{V=c}`; (3) **✅ DONE — `lasalle_gradientFlow_omegaLimit_subset_critical`**: gradient flow ⇒
  ω-limit ⊆ {∇H=0} = phase-locked modes (the genuine "converges to PLMs"). Self-contained: `ϕ : Flow ℝ β`
  ⇒ invariance DERIVED + `ϕ 0 = id` free (no assumed hyp). Remaining polish: package the coherence gradient
  flow as a concrete `Flow`; the `I_φ↔−H` capital restatement (editorial); H = Kuramoto energy instance.

- **Mission is rigorous RE-DERIVATION, not mere consolidation (2026-06-20, user).** Closing
  derivation gaps IS the program; honest labeling is the method that exposes broken links, not a
  ceiling. The two keystones (z=4 emergence, K_BKT pinning) are PRIMARY targets, not frontier-to-leave.
  AGENT §0.5 + VISION wording reconciled. **Keystone work runs as PRE-REGISTRATION** — observable +
  verdict fixed blind before data, with adversarial verification substituting for human blind-approval
  (`EXP_Z4_EMERGENCE_SPEC.md` is the first). Memory: `feedback_foundation_is_rigorous_rederivation_2026_06_20`.
- **Foundation = the intended PUBLIC repository (2026-06-20, user).** Parent corpus stays private
  (messy / huge / commercial). Papers DO migrate in — but **rung-native** (one paper per rung, not
  per-LT), **gated on proof** (written only when the Lean/cert spine is substantial → exposition can
  never preempt verification), **mined not raw-imported** (rewritten to honest standard, claim-status
  labeled, node-cited), **Foundation = source of truth** (private draft archived/superseded). Old
  papers are a quarry; user not attached to them. ARCHITECTURE §5 rewritten + `papers/` added to §4.
  **Lean-first / papers-deferred until rungs mature** — write rung papers as public-grade checkpoints
  when a rung ripens; do NOT open a parallel paper track that distracts from the core Lean work.
- **Mathlib-only Lean spine** (no PhysLean hard dep — version clash; copy the idiom). Certs run
  outside Lean. **Rust is a research instrument, never a verification dependency.**
- **Four validation modes** (Lean / numeric cert / reproduced run / imported label) — most of the
  corpus isn't theorem-shaped. **Foundation migrates at HONEST status**, downgrading overclaims.
- **gen_views runs interpreted** (`lake env lean --run`), not as a native exe — the native exe needs
  the full mathlib C compile (16992 jobs); interpreted is seconds and is how CI invokes it.
- **Prove, don't axiomatize** (the Bessel call): when mathlib lacks something, BUILD it from the
  native definition rather than `axiom` around it — the von Mises integral IS R₀'s definition, and
  `I₀′=I₁` is a real diff-under-integral theorem.
- **Errata conventions:** calibrated downgrade (LT-214 → HYPOTHESIS not FALSIFIED — preserves the
  surviving K_bulk tendency); non-destructive correction-notes for source-paper prose; "zero free
  parameters" → "no FITTED parameters + 2 structural inputs"; a whole-corpus completeness sweep
  (the 4 errata had spread to ~10 sites; an adversarial critic caught the misses).

## Process note (carried for the next agent)

The founding session fabricated file citations 3+ times — each time the substance was roughly
right, which is exactly why it was dangerous; only `ls`/`test -f`/loading-the-file caught it.
**Rule: verify a file exists before citing it; read a source before attributing to it.** This is
the failure the whole program — and now the gen_views gate — exists to prevent.
