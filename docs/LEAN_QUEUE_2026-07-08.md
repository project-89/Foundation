# LEAN QUEUE — the landing (2026-07-08 / built 2026-07-09)

*What landed from the T1–T4 designs, each node's tier, each conditional hypothesis BY NAME, and what
remains designed-not-landed. Every theorem below is machine-checked (blessed-three basis
`{propext, Classical.choice, Quot.sound}`, no `sorry`, rung-clean). Designs:
`docs/CONTRACTION_COROLLARY_DESIGN_2026-07-08.md` (T1, P1), `docs/MOUTH_LEAN_DESIGN_2026-07-08.md`
(T2/T3, P2), `docs/PHYSICS_QUEUE_DESIGN_2026-07-08.md` (T4, "P3").*

## Node count + gate

- **Before: 143. After: 159 (+16).**
- Final gate line (verbatim):
  `gen_views OK — 159 nodes; all `proven` nodes ⊆ allowlist, no sorry; rung-clean (no cross-rung leaks).`
- Files: `Foundation/Rung0_Substrate/BindingContraction.lean` (T1, new), `…/Mouth.lean` (T2+T3, new),
  `…/WeylDenominator.lean` (T4 Node B, new), `Foundation/Rung2_Matter_3D/DiracVelocity.lean` (T4 A1+A2,
  new); imports registered in `Foundation.lean`; `generated/registry.yaml` regenerated (orchestrator
  commits).
- Anti-circularity: no derived canon VALUE (`R₀`, `2/π`, `α`, `K_BKT`) appears in ANY hypothesis binder
  of any new node (grep-verified; the only `4` is a bond-count normalization `∑ w = 4`, the only numeric
  outputs `1/3`, `1/2`, `2·(h₁−h₂)` are CONCLUSIONS).

---

## T1 — THE CONTRACTION COROLLARY (`BindingContraction.lean`, Rung 0, +4 nodes)

The settle erases the free-sites' initial condition given uniqueness on `C`; plus the honest
clamp-distinctness half (a named witness — the unconditional form is FALSE).

| node | tier | conditional hypotheses (by name) |
|---|---|---|
| `binding_omegaLimit_indep_of_init` | **FREE composition, CONDITIONAL** | `hflow` (the CLAMPED Flow — the standing Stage-6 frontier), `hmono : StrictMonoGradOn (restrictedGrad g e₀ L) C`, and the INTO-C binders `hC₁ : y₁ ∈ C`, `hC₂ : y₂ ∈ C` (a basin/trapping condition, INDEPENDENT of `hflow`). `hbdd₁`,`hbdd₂` are AUTOMATIC on the real Kuramoto energy (`kuramoto_bddBelow`). Composes leg (ii) `binding_omegaLimit_subset_critical` + leg (iii) `binding_unique_critical_of_strictMonoGrad`. |
| `restrictedGrad_sub_offset` | **CHEAP** (`simp [map_sub]`) | none — an unconditional identity `gSB(y)−gSA(y) = L†(g(ιB y)−g(ιA y))` (the clamp-separation witness made explicit). |
| `fixedpoints_ne_of_nondegen` | **CONDITIONAL** (then 3-line pure logic) | the NON-DEGENERACY WITNESS `hnd : gSB yA ≠ 0` ("clamp B's free-projected force is nonzero at clamp A's fixed point" = the clamp couples to the free reservoir). |
| `clamps_separate_of_nondegen` | **CONDITIONAL** | same witness `hnd`; `hmonoB`, `hCA`, `hCB` carried only to NAME `yB` as the unique-in-`C` settled state (unused for the inequality). |

**REFUTED-BY-ANALYSIS (NOT landed as a theorem, correctly):** "distinct clamps ⇒ distinct fixed
points" UNCONDITIONALLY is FALSE — the decoupled clamp `H(x₁,x₂)=½x₂²` gives `gS(y)=y` independent of the
clamp value, so `clamp↦fixedpoint` is constant (design §2.1). This is why the clamp-distinctness half is
CONDITIONAL on the named witness and no unconditional separation theorem exists in the kernel.

**W2 guard (design §5, honored):** the corollary proves the reservoir is a function of the DRIVE alone
(free-state memory erased) — the machine-checkable framing of the SETTLE-TIMECOURSE null. It does NOT
say "the substrate cannot separate DRIVES" (a claim about `φ = clamp↦fixedpoint` injectivity/metric-
separability, left as the coupling-degeneracy FORK for measurement). Erasure (proven) ≠ drive-
inseparability (measured) — the same-value/wrong-object conflation is NOT made.

---

## T2 — EP-ENERGY-GENERAL READOUT (`Mouth.lean`, Rung 0, +3 nodes)

P2 confirmed (and I re-verified by reading `FiniteTempEP.lean` in full) that `finiteTempEP` is genuinely
architecture-agnostic: arbitrary `[Fintype ι][Nonempty ι]`, arbitrary energy `u : ℝ → ι → ℝ`, NO cosine
baked in — the only real hypothesis is `hu` (differentiability in the trained coupling). So the readout
instantiation is licensed and landed.

| node | tier | conditional hypotheses (by name) |
|---|---|---|
| `mouthCouplingEP` | **FREE** (`= finiteTempEP` at `ι := JointCfg`) | `hu : ∀ c, HasDerivAt (fun J => u J c) (u' c) J₀` — the only real hypothesis, inherited from `finiteTempEP`. |
| `mouth_bond_hasDerivAt` | **CHEAP** (affine-derivative combinator) | none — discharges `hu` for an affine-in-`J` bond `u J c = u₀ c + (J−J₀)·w c`, `w`-agnostic (no cosine). |
| `mouthCouplingEP_affine` | **FREE** (`hu` auto-discharged) | none — composes `finiteTempEP` + `mouth_bond_hasDerivAt`; the readout bond is EP-trainable. |

**HONEST SCOPE (design T2.4, recorded in node titles):** FREE for the MAGNITUDE coupling at the
Gibbs-average level ONLY. The phase-offset `δ` is OUTSIDE EP (cancellation theorem / GAP 1); the two-phase
estimator's validity rides the OPEN GAP-3 trajectory question, which the multi-basin WTA layer SHARPENS.
"The Mouth is free" is not a claim of end-to-end free training — and is not made as one.

---

## T3 — WTA-IS-A-GRADIENT-SYSTEM, static/energy leg (`Mouth.lean`, Rung 0, +4 nodes)

The static/energy leg only. The DYNAMICAL "selects the right winner" leg is OPEN (rides the Flow/GAP-3
frontier) and is deliberately NOT claimed — see "what remains".

- **FREE (compile-checked `example`s, no new node):** the WTA energy (lateral inhibition = NEGATIVE
  couplings) is a bona-fide gradient system, bounded below — `kuramoto_hasGradientAt K_wta`,
  `kuramoto_bddBelow K_wta` cover it verbatim (`kuramotoEnergy` is defined for arbitrary real `K`). No
  new node manufactured for a pure re-instantiation.

| node | tier | notes |
|---|---|---|
| `wta_hess_det` | **PROVEN-KERNEL-trivial** (`ring`) | Hessian det at `(0,π)`: `(h₁+g)(g−h₂)−g² = g(h₁−h₂)−h₁h₂`. |
| `wta_clean_winner_iff` | **PROVEN-KERNEL-trivial** (`ring`+`linarith`) | the MARGIN LAW: `(0,π)` stable min (det>0) ⟺ `h₁h₂ < g·(h₁−h₂)`. STATIC only. |
| `wta_energy_gap` | **PROVEN-KERNEL-trivial** (`simp`+`ring`) | `E(π,0)−E(0,π) = 2·(h₁−h₂)` (basin depth = twice the margin). |
| `wta_nowinner_det` | **PROVEN-KERNEL-trivial** (`ring`) | no-winner (averaging) failure: `(h₁−g)(h₂−g)−g² = h₁h₂−g(h₁+h₂)`. |

All four have NO hypothesis binder beyond the free reals `h₁,h₂,g`. The margin law says the winner basin
EXISTS and is deepest; it does NOT say the settle reaches it — kept apart by construction.

---

## T4 — PHYSICS QUEUE (+5 nodes)

Landed against the on-disk "P3" design `docs/PHYSICS_QUEUE_DESIGN_2026-07-08.md` (the prompt marked P3
null, but the design artifact exists, is anti-circularity-swept, and rates these reachable). Both A1 and
A2 are the DERIVED exact-algebra CORE of their paper; the surrounding flow / `C_v=0.297` content stays
EMPIRICAL/HYPOTHESIS (carried, NOT recorded as nodes).

### A1 + A2 — `DiracVelocity.lean` (Rung 2, +4 nodes)

| node | tier | conditional hypotheses / honest scope |
|---|---|---|
| `peierls_exclusion` | **PROVEN-KERNEL** (exact 2×2 Clifford algebra) | binders `a,b,c,e : ℂ` abstract. `σx·M·σx+σy·M·σy = 2a·I−2e·σz` (δv_D^Peierls=0). NOTE recorded: LT-97's critical velocity is `v_D²=1/2`, NOT `1/3` (triage row #3 mis-cite of LT-101). |
| `vD_sq_ge_third` | **PROVEN-KERNEL** (sum-of-squares) | `hnorm : ∑ w = 4` (a NORMALIZATION, not a canon value). `v_D²=(∑w²)/12 ≥ 1/3`. The geometric identity `v_D²=(∑w²)/12` is the CARRIED input (Diamond `δ_j·δ_k=(3δ_jk−1)/16`); this node is the no-go ON it. |
| `contraction_nonpos` | **PROVEN-KERNEL** | `hnorm : ∑ w = 4`. `1−3v_D² ≤ 0` (diamagnetic, g≤2). Rides `vD_sq_ge_third`. |
| `contraction_zero_iff_uniform` | **PROVEN-KERNEL** | `hnorm : ∑ w = 4`. `1−3v_D²=0 ⟺ w_j=1 ∀j` (g=2 threshold IFF uniform). |

### Node B — `WeylDenominator.lean` (Rung 0, +1 node)

| node | tier | conditional hypotheses / honest scope |
|---|---|---|
| `gS1_strictAnti` | **PROVEN-KERNEL, UNCONDITIONAL** (`= R0_div_id_strictAntiOn scha_sharp`) | NO hypothesis binder. LT-62 Thm 3.1 abelian boundary max: `R₀(K)/K` strictly decreasing on `(0,∞)`. Made unconditional by discharging `hsharp` with `scha_sharp` (rides `turan`). |

---

## WHAT REMAINS — designed-not-landed, with the specific obstruction

1. **T1 §1.3 — `binding_settledState_indep_of_init` (settled STATE is a single point).** CHEAP-but-heavier
   upgrade of the free-state-erasure half from "any two limit points agree" to "the whole ω-limit is a
   well-defined init-independent singleton." **Obstruction:** it additionally needs ω-limit
   **nonemptiness** (`hne₁,hne₂`), which is NOT automatic on the non-compact phase space `F` (Kuramoto
   phases can drift on the ℝ-lift) — a genuine named hypothesis, not a triviality. Deferred to keep the
   landing clean (per "do not force it"); the pointwise/ω-limit erasure (§1.2) already carries the erasure
   content.

2. **T1/T3 — the CLAMPED `hflow` (Flow-from-vector-field for the restricted energy).** The full-energy
   Kuramoto flow is discharged (`KuramotoFlowGlobal.lean` — Picard–Lindelöf), but the restricted-field
   flow is a not-yet-written **CHEAP-DERIVED mirror** (the restricted field `gS = L†∘∇H∘ι` is `ContDiff`
   and bounded; the same construction applies). Until written, `binding_omegaLimit_indep_of_init` and the
   WTA settle-is-decode leg ride an explicit `hflow`. Not open math — un-written engineering.

3. **T3 — "the 2×2 IS the Hessian and det>0∧tr>0 ⇒ strict local min".** DERIVED (paper algebra done) /
   **MED to formalize** — a from-scratch positive-definite-Hessian ⇒ strict-local-min argument (reuse the
   `GroundedLaplacian.lean` `kuramoto_coherent_critical_strict` shape). The `ring` margin law is landed;
   the second-derivative-test bridge is not.

4. **T3 — WTA SELECTS THE RIGHT WINNER (the settle lands in the winner basin).** **OPEN** — rides the
   Flow frontier + the GAP-3 trajectory half. For large `g` BOTH `(0,π)` and `(π,0)` are stable
   (bistability), so WHICH the flow reaches is precisely "convergence-to-WHICH-attractor". The static
   margin law does NOT settle it; deliberately NOT claimed (no node).

5. **T4 — LT-62 SO(3) non-abelian interior maximum (the paper's actual thesis).** **MED-HARD, re-costed.**
   Needs the Bessel-DIFFERENCE family `a_l = e^K[I_l(2K) − I_{l+1}(2K)]` and the sign change of
   `d/dK(a₁/(K a₀))`. `turan` (`I₀I₂<I₁²`, same-argument) does NOT transfer to the `2K`-argument difference
   ratio — new Bessel-difference infrastructure required. Only the abelian half (`gS1_strictAnti`) landed.

6. **T4 A2 — the geometric identity `v_D² = (∑w²)/12`.** CARRIED (the honest frontier link to
   `Diamond.lean`, via the nodal-zero dot-product `δ_j·δ_k=(3δ_jk−1)/16`); the landed nodes prove the
   no-go GIVEN this identity, which is the journal's own logical structure. Deriving the identity in-kernel
   is a separate Diamond-sector obligation.
