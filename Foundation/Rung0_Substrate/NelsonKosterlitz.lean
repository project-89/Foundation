/-
Rung 0 (substrate) — THE CONDITIONAL NELSON–KOSTERLITZ JUMP (kernel).

The first machine-checked statement of the Nelson–Kosterlitz (NK) universal-jump argument:
`K_R(T_c⁻) = 2/π` (equivalently `η(T_c⁻) = 1/4`) as a CONDITIONAL theorem, with every physics
assumption a NAMED HYPOTHESIS carrying the STRUCTURE the physics asserts — never the VALUE.

This EXTENDS the single-vortex marginality kernel (`VortexMarginality.lean`) and rides the
McBryan–Spencer character bound (`McBryanSpencer.lean`). It does **NOT** prove the jump: the jump VALUE
`2/π`/`1/4` is derived from the marginality kernel PLUS the named identifications; the honest ceiling is
a **conditional kernel + a named research direction (what the field must still prove) + numerics**.
"Jump proven" is FORBIDDEN — the value `2/π` stays IMPORTED (Kosterlitz), and the two identification
hypotheses (H2, H4) plus the unbinding-at-`F=0` characterization (item-4 Link B → the `F=0` point) are
exactly the residue the field owes (`docs/ITEM4_RIGOROUS_STATUS_2026-07-07.md §4,§7` [V-JUMP]).

THE ARGUMENT (stated first, then scoped). Four links; only the two identifications and the sign-change
characterization are hypotheses here — the coefficients `π`, `2` of the `F`-form are DERIVED in-tree
(`two_over_pi_balance`, `vortex_marginality`), and the value that emerges (`2/π`, `1/4`) is nowhere
assumed:

  (H1) the low-T phase has power-law two-point decay with exponent `η(T)` — PINNED (re-tiered):
       McBryan–Spencer upper bound (`mcbryan_spencer_two_point_bound`, KERNEL-conditional) + Fröhlich–
       Spencer lower bound (IMPORTED-THEOREM), see `docs/ITEM4_RIGOROUS_STATUS_2026-07-07.md §2.1–2.2`.
       *H1 is the ambient character; it is not a hypothesis of the theorems below — it says the object
       `η(T)` the identification H2 speaks about is a genuine QLRO exponent.*

  (H2) the spin-wave/dressing identification `η(T) = 1/(2π · K_R(T))` with `K_R` the RENORMALIZED
       stiffness — **HYPOTHESIS** (the spin-wave calculation; named `hident`). We do NOT assume any
       value of `η` or `K_R`; only the STRUCTURE of the identification. (`paper.tex` part ii;
       `qlro_amplitude` supplies the Gaussian half.)

  (H3) the transition point is where the single-vortex free energy changes sign:
       `F = (πK_R − 2)·ln(R/a)`, unbinding at `F = 0` — the KERNEL `F`-form
       (`two_over_pi_balance` + `vortex_marginality`, coefficients DERIVED in-tree). Entered as the
       structural condition `vortexFreeEnergy (K_R) R a = 0` (or its left-limit `→ 0`); **no `2/π`**.

  (H4) `K_R(T)` is monotone / right-continuous approaching `T_c` — **HYPOTHESIS** (named `hlim`). Its
       structural output — the left limit `K_R(T_c⁻)` EXISTS and equals `Kc` (a FREE real) — is taken
       as `Tendsto KR (𝓝[<] Tc) (𝓝 Kc)` (what monotone-&-bounded supplies via monotone convergence).

THE THEOREM (the kernelizable core). `H2 + H3 + H4 ⟹ K_R(T_c⁻) = 2/π AND η(T_c⁻) = 1/4`:
the jump VALUE follows from the marginality kernel + the named identifications; the real-analysis
content — the sign-change point of `(πK − 2)` composed with the monotone limit — is elementary and
rides `vortex_marginality` (limit uniqueness reduces the limit condition to the SAME marginal
condition `F(Kc)=0`). Six nodes:

  • `nk_jump_value`         — POINT algebraic core: `F(K_R)=0` (H3) + `η=1/(2πK_R)` (H2) ⟹ `K_R=2/π ∧ η=1/4`
                              (rides the `vortex_marginality` uniqueness leg directly; no analysis).
  • `nk_stiffness_limit`    — the H4 monotone-LIMIT content: `F(K_R(T))→0` (H3-limit) + `K_R(T)→Kc` (H4)
                              ⟹ `Kc = 2/π` (limit uniqueness reduces to `F(Kc)=0`, then marginality).
  • `nelson_kosterlitz_jump`— the ASSEMBLED headline: H2 + H3(limit) + H4 ⟹ `Kc = 2/π ∧ η(T_c⁻) → 1/4`.
  • `nk_jump_from_above`    — the jump DIRECTION: H4 (left limit) + confined-below-`T_c` structure
                              (`F(K_R(T)) > 0`, i.e. bound pairs) ⟹ `2/π ≤ Kc` — the jump is approached
                              FROM ABOVE (the NK downward discontinuity), riding the confined leg.
  • `nk_jump_from_below`    — the MIRROR: the proliferating-leg one-sided bound. [B-SHARP] structural
                              (`F(K)<0 ⟹ K` in the exponential phase `{K<Kc}`) ⟹ `2/π ≤ Kc`, riding the
                              proliferating leg — the two-sided completion of `nk_jump_from_above`.
  • `nk_squeeze`            — THE SQUEEZE THEOREM (the two-sided pin): [A-SHARP] (`F>0 ⟹` QLRO) ∧
                              [B-SHARP] (`F<0 ⟹` exponential) ⟹ `Kc = 2/π`, two antisymmetric one-sided
                              bounds (confined leg `Kc≤2/π` + proliferating leg `2/π≤Kc`) via `le_antisymm`.
                              The hypotheses [A-SHARP]/[B-SHARP] are the field's RIGOROUS-OPEN sharp-up-to-
                              the-boundary extensions — the finest-grained [V-JUMP] residue
                              (`docs/H3_SQUEEZE_2026-07-08.md §5,§7`); NO value in any hypothesis.

ANTI-CIRCULARITY (paramount). NO hypothesis contains the VALUE `2/π` or `1/4`. Assuming `η(T_c)=1/4`
would ASSUME the jump; instead we assume the STRUCTURE — `η = 1/(2π·K_R)` (H2) and unbinding-at-`F=0`
(H3, with the `F`-coefficients DERIVED) — and DERIVE the value. The tokens `2 / π` and `1 / 4` appear
ONLY in conclusions and docstrings, never in a hypothesis (grep-assertable). The `2 * π` in H2 is the
spin-wave `2π` of the identification, not the value `2/π`.

HONEST STATUS: `proven` (all nodes kernel-certified, no sorry; axiom basis = blessed three). The
theorems are CONDITIONAL: their hypotheses are exactly the field's open residue (H2, H4, and
unbinding=transition [item-4 Link B → the `F=0` point], `docs/ITEM4_RESIDUAL_CONJECTURE_2026-07-07.md`
[V-JUMP]/[V-EXP]/[V-TRANSFER]). What is machine-checked is the NK argument's exact dependency list: the
jump VALUE follows from OUR kernel the moment those named identifications are granted. `2/π` stays
IMPORTED; the jump is NOT proven. Rides `vortex_marginality` (VortexMarginality.lean) and mathlib.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.VortexMarginality

namespace Foundation.Rung0
open Real Foundation.Meta Filter Topology

/-- **THE NK JUMP VALUE — the point algebraic core** (kernel). Given the single-vortex UNBINDING
condition (H3, structural: `vortexFreeEnergy K_R R a = 0` — the transition is where the free energy
`F = (πK_R − 2)·ln(R/a)` changes sign, coefficients `π`,`2` DERIVED in-tree by `two_over_pi_balance`)
and the spin-wave IDENTIFICATION (H2, structural: `η = 1/(2π·K_R)`), the renormalized stiffness and the
decay exponent take the Nelson–Kosterlitz universal values

  `K_R = 2/π`   AND   `η = 1/4`.

RIDES the uniqueness leg of `vortex_marginality` (`F=0 ↔ K=2/π`) for the value, then `η = 1/(2π·(2/π)) =
1/4`. **ANTI-CIRCULARITY:** neither hypothesis names `2/π` or `1/4` — the unbinding condition `F=0` and
the identification `η=1/(2πK_R)` are STRUCTURE (the physics asserts them); the values are DERIVED. This
is the honest form: it does NOT assume `η(T_c)=1/4` (which would assume the jump). `2/π` stays IMPORTED
(Kosterlitz); this exhibits it as the FORCED consequence of marginality + the identification. -/
theorem nk_jump_value {a R KR η : ℝ} (ha : 0 < a) (haR : a < R)
    (hunbind : vortexFreeEnergy KR R a = 0)
    (hident : η = 1 / (2 * π * KR)) :
    KR = 2 / π ∧ η = 1 / 4 := by
  have hπ : (0 : ℝ) < π := Real.pi_pos
  have hπ0 : (π : ℝ) ≠ 0 := ne_of_gt hπ
  -- the VALUE follows from the marginality kernel's uniqueness leg
  have hKc : KR = 2 / π := (vortex_marginality (K := KR) ha haR).2.2.2.mp hunbind
  refine ⟨hKc, ?_⟩
  -- η = 1/(2π·(2/π)) = 1/(2·2) = 1/4
  have hval : π * (2 / π) = 2 := by field_simp
  rw [hident, hKc, mul_assoc, hval]
  norm_num

/-- **THE NK STIFFNESS LIMIT — the monotone-limit real-analysis content** (kernel). Let `KR : ℝ → ℝ`
be the renormalized stiffness as a function of temperature. Given

  • **(H3, limit form)** the single-vortex free energy VANISHES approaching the transition from below,
    `vortexFreeEnergy (KR T) R a → 0` as `T → T_c⁻` (`hmarg`) — the ensemble UNBINDING / sign-change
    characterization of `T_c` (item-4 Link B; the `F`-form coefficients are DERIVED in-tree); and
  • **(H4)** the left limit EXISTS, `KR T → Kc` as `T → T_c⁻` (`hlim`) — the structural output of
    "`K_R` monotone & bounded approaching `T_c`" via the monotone convergence theorem (`Kc` a FREE
    real; no value assumed),

the left-limit stiffness is the Nelson–Kosterlitz value `K_R(T_c⁻) = Kc = 2/π`. PROOF: `K ↦
vortexFreeEnergy K R a` is continuous, so along `KR` its value tends to `vortexFreeEnergy Kc R a`; by
UNIQUENESS of the left limit (`𝓝[<] Tc` is `NeBot` on ℝ) this equals the assumed limit `0`, i.e. the
limit reduces to the SAME marginal condition `F(Kc) = 0` — and `vortex_marginality` gives `Kc = 2/π`.
This is the elementary "sign-change point of `(πK − 2)` composed with the monotone limit." **ANTI-
CIRCULARITY:** the hypotheses carry only the STRUCTURE (a vanishing-`F` limit + an existing limit);
`2/π` is nowhere assumed. Rides `vortex_marginality`. -/
theorem nk_stiffness_limit {a R Tc Kc : ℝ} (ha : 0 < a) (haR : a < R)
    (KR : ℝ → ℝ)
    (hmarg : Tendsto (fun T => vortexFreeEnergy (KR T) R a) (𝓝[<] Tc) (𝓝 0))
    (hlim : Tendsto KR (𝓝[<] Tc) (𝓝 Kc)) :
    Kc = 2 / π := by
  -- `vortexFreeEnergy (·) R a` is continuous in the stiffness
  have hcont : Continuous (fun K : ℝ => vortexFreeEnergy K R a) := by
    unfold vortexFreeEnergy
    fun_prop
  -- so along `KR` the free energy tends to `vortexFreeEnergy Kc R a`
  have hFtendsto : Tendsto (fun T => vortexFreeEnergy (KR T) R a)
      (𝓝[<] Tc) (𝓝 (vortexFreeEnergy Kc R a)) :=
    (hcont.tendsto Kc).comp hlim
  -- uniqueness of the left limit: the marginal-limit value IS `vortexFreeEnergy Kc R a`, so it is `0`
  have h0 : vortexFreeEnergy Kc R a = 0 :=
    (tendsto_nhds_unique hmarg hFtendsto).symm
  -- the limit condition reduced to the SAME marginal condition — apply the marginality kernel
  exact (vortex_marginality (K := Kc) ha haR).2.2.2.mp h0

/-- **THE CONDITIONAL NELSON–KOSTERLITZ JUMP — the assembled headline** (kernel). Given

  • **(H3, limit)** `vortexFreeEnergy (KR T) R a → 0` as `T → T_c⁻` (unbinding / sign-change), `hmarg`;
  • **(H4)** `KR T → Kc` as `T → T_c⁻` (the existing left limit), `hlim`;
  • **(H2)** the spin-wave identification `η T = 1/(2π · KR T)` for all `T`, `hident`,

the renormalized stiffness and the decay exponent hit the Nelson–Kosterlitz universal values in the
left limit:

  `K_R(T_c⁻) = Kc = 2/π`   AND   `η(T_c⁻) → 1/4`.

PROOF: `nk_stiffness_limit` gives `Kc = 2/π` (rides it); then `η = 1/(2π·KR)` is continuous at `Kc`
(the denominator `2π·Kc = 4 ≠ 0`), so `η(T) → 1/(2π·Kc) = 1/4`. This is the machine-checked NK jump
argument: its hypotheses are EXACTLY the field's named-open identifications (H2, H4) plus the
unbinding-at-`F=0` characterization (item-4 Link B), and NOTHING in them is the value `2/π` or `1/4`.
**The jump is NOT proven — this is CONDITIONAL:** grant the structure, and the kernel forces the value.
`2/π` stays IMPORTED (`docs/ITEM4_RIGOROUS_STATUS_2026-07-07.md`). Rides `nk_stiffness_limit`. -/
theorem nelson_kosterlitz_jump {a R Tc Kc : ℝ} (ha : 0 < a) (haR : a < R)
    (KR η : ℝ → ℝ)
    (hmarg : Tendsto (fun T => vortexFreeEnergy (KR T) R a) (𝓝[<] Tc) (𝓝 0))
    (hlim : Tendsto KR (𝓝[<] Tc) (𝓝 Kc))
    (hident : ∀ T, η T = 1 / (2 * π * KR T)) :
    Kc = 2 / π ∧ Tendsto η (𝓝[<] Tc) (𝓝 (1 / 4)) := by
  have hπ : (0 : ℝ) < π := Real.pi_pos
  have hπ0 : (π : ℝ) ≠ 0 := ne_of_gt hπ
  -- the stiffness jump value (rides the monotone-limit node)
  have hKc : Kc = 2 / π := nk_stiffness_limit ha haR KR hmarg hlim
  refine ⟨hKc, ?_⟩
  -- the exponent limit: `η = 1/(2π·KR)` is continuous at `Kc`, and `1/(2π·Kc) = 1/4`
  have hval : π * (2 / π) = 2 := by field_simp
  have hval4 : 2 * π * Kc = 4 := by rw [hKc, mul_assoc, hval]; norm_num
  have hden_ne : (2 : ℝ) * π * Kc ≠ 0 := by rw [hval4]; norm_num
  have hg : ContinuousAt (fun K : ℝ => 2 * π * K) Kc :=
    (continuous_const.mul continuous_id).continuousAt
  have hcontη : ContinuousAt (fun K : ℝ => 1 / (2 * π * K)) Kc :=
    continuousAt_const.div hg hden_ne
  have hlimη : Tendsto (fun T => 1 / (2 * π * KR T)) (𝓝[<] Tc) (𝓝 (1 / (2 * π * Kc))) :=
    hcontη.tendsto.comp hlim
  have hη14 : (1 : ℝ) / (2 * π * Kc) = 1 / 4 := by rw [hval4]
  have hηeq : η = fun T => 1 / (2 * π * KR T) := funext hident
  rw [hηeq, ← hη14]
  exact hlimη

/-- **THE NK JUMP IS APPROACHED FROM ABOVE — the jump direction** (kernel). Given

  • **(H4)** the existing left limit `KR T → Kc` as `T → T_c⁻` (`hlim`); and
  • the **confined-below-`T_c` structure** `vortexFreeEnergy (KR T) R a > 0` for every `T < T_c`
    (`hconf`) — the bound-pair (CONFINED) regime `F > 0`, item-4's low-temperature side,

the left-limit stiffness satisfies `2/π ≤ Kc`: the transition is approached FROM ABOVE — the Nelson–
Kosterlitz DOWNWARD discontinuity (`K_R` sits above `2/π` in the QLRO phase and drops through it). PROOF:
`F > 0` forces `K > 2/π` (the converse of the `vortex_marginality` confined leg: `(πK−2)·ln(R/a) > 0`
with `ln(R/a) > 0`), so eventually below `T_c` we have `2/π ≤ KR T`; `ge_of_tendsto` passes this to the
limit. **ANTI-CIRCULARITY:** the confined hypothesis is the STRUCTURE `F > 0` (not `K > 2/π`); the bound
`2/π ≤ Kc` is DERIVED. Combined with `nk_stiffness_limit` (`Kc = 2/π`) this pins the jump as a limit from
the confined side. Rides `vortex_marginality`'s confined regime. -/
theorem nk_jump_from_above {a R Tc Kc : ℝ} (ha : 0 < a) (haR : a < R)
    (KR : ℝ → ℝ)
    (hlim : Tendsto KR (𝓝[<] Tc) (𝓝 Kc))
    (hconf : ∀ T ∈ Set.Iio Tc, 0 < vortexFreeEnergy (KR T) R a) :
    2 / π ≤ Kc := by
  have hπ : (0 : ℝ) < π := Real.pi_pos
  have hc : 0 < Real.log (R / a) := Real.log_pos ((one_lt_div ha).mpr haR)
  -- confined structure `F > 0` ⟹ `K > 2/π` (converse of the marginality confined leg)
  have hconv : ∀ K : ℝ, 0 < vortexFreeEnergy K R a → 2 / π < K := by
    intro K hK
    simp only [vortexFreeEnergy] at hK
    have hcoef : 0 < π * K - 2 := (mul_pos_iff_of_pos_right hc).mp hK
    rw [div_lt_iff₀ hπ]
    linarith [hcoef, mul_comm π K]
  -- eventually below `T_c`: `2/π ≤ KR T`
  have hev : ∀ᶠ T in 𝓝[<] Tc, 2 / π ≤ KR T := by
    filter_upwards [self_mem_nhdsWithin] with T hT
    exact le_of_lt (hconv (KR T) (hconf T hT))
  exact ge_of_tendsto hlim hev

/-- **THE NK JUMP APPROACHED FROM BELOW — the proliferating-side mirror** (kernel). The two-sided
completion of `nk_jump_from_above`: where that node rides the CONFINED leg (`F>0`), this one rides the
PROLIFERATING leg (`F<0`) of `vortex_marginality`. Parametrize the phases by the renormalized stiffness
and let `Kc` be the single QLRO↔exponential phase boundary (Lammers 2022, no intermediate phase). Given

  • **[B-SHARP]** (structural, `hexp`): the proliferating region is inside the exponential phase
    `E = {K : K < Kc}` — `∀ K, vortexFreeEnergy K R a < 0 → K < Kc`,

the boundary satisfies `2/π ≤ Kc`. PROOF: the proliferating leg `K < 2/π → F(K) < 0` places every
`K < 2/π` in the proliferating region, so [B-SHARP] sends every such `K` below `Kc`; were `Kc < 2/π`,
instantiating at `K = Kc` gives `Kc < Kc`. **ANTI-CIRCULARITY:** `hexp` carries only the STRUCTURE
(`F < 0 ⟹` exponential decay), NEVER the value `2/π` — the value emerges from `vortex_marginality`.
**CONDITIONAL — the jump is NOT proven:** [B-SHARP] is the field's RIGOROUS-OPEN "sharp-up-to-the-
boundary" extension of Debye-screening / high-`T` XY exponential decay (`docs/H3_SQUEEZE_2026-07-08.md
§3,§5`). `2/π` stays IMPORTED. Rides `vortex_marginality`'s proliferating leg. -/
theorem nk_jump_from_below {a R Kc : ℝ} (ha : 0 < a) (haR : a < R)
    (hexp : ∀ K, vortexFreeEnergy K R a < 0 → K < Kc) :
    2 / π ≤ Kc := by
  by_contra h
  have hlt : Kc < 2 / π := not_le.mp h
  -- proliferating leg at K = Kc: Kc < 2/π ⟹ F(Kc) < 0
  have hF : vortexFreeEnergy Kc R a < 0 := (vortex_marginality (K := Kc) ha haR).2.1 hlt
  exact lt_irrefl Kc (hexp Kc hF)

/-- **THE SQUEEZE THEOREM — the two-sided pin** (kernel). Composing the two antisymmetric one-sided
bounds — the CONFINED-leg bound (the phase-boundary form of `nk_jump_from_above`) and the
PROLIFERATING-leg bound (`nk_jump_from_below`) — pinches the phase boundary to the marginal coupling.
Let `Kc` be the single QLRO↔exponential boundary (Lammers 2022). Given

  • **[A-SHARP]** (structural, `hqlro`): the confined region is inside the QLRO phase `Q = {K : Kc < K}`
    — `∀ K, 0 < vortexFreeEnergy K R a → Kc < K`; and
  • **[B-SHARP]** (structural, `hexp`): the proliferating region is inside the exponential phase
    `E = {K : K < Kc}` — `∀ K, vortexFreeEnergy K R a < 0 → K < Kc`,

the boundary is the Nelson–Kosterlitz marginal value `Kc = 2/π`. PROOF: [B-SHARP] gives `2/π ≤ Kc`
(`nk_jump_from_below`, the proliferating leg); [A-SHARP] gives `Kc ≤ 2/π` (the confined leg — were
`2/π < Kc`, then `Kc` sits in its own QLRO region by [A-SHARP], `Kc < Kc`); `le_antisymm`. **ANTI-
CIRCULARITY:** neither `hqlro` nor `hexp` names `2/π` or `1/4` — they carry only the phase CHARACTER
(`F > 0 ⟹` QLRO, `F < 0 ⟹` exponential); the value emerges from `vortex_marginality` (grep-assertable,
`docs/NK_CONDITIONAL_2026-07-08.md §3`). **CONDITIONAL — the jump is NOT proven:** [A-SHARP]/[B-SHARP]
are the field's RIGOROUS-OPEN "sharp-up-to-the-boundary" extensions (QLRO for every `K > 2/π`;
exponential decay for every `K < 2/π`) — the finest-grained residue of `[V-JUMP]`
(`docs/H3_SQUEEZE_2026-07-08.md §5,§7`). The squeeze re-expresses H3 as `[A-SHARP] ∧ [B-SHARP]`; it does
NOT close it. `2/π` stays IMPORTED. Rides `nk_jump_from_below` + `vortex_marginality` (both legs). -/
theorem nk_squeeze {a R Kc : ℝ} (ha : 0 < a) (haR : a < R)
    (hqlro : ∀ K, 0 < vortexFreeEnergy K R a → Kc < K)
    (hexp : ∀ K, vortexFreeEnergy K R a < 0 → K < Kc) :
    Kc = 2 / π := by
  -- proliferating leg (B-SHARP): 2/π ≤ Kc
  have hlo : 2 / π ≤ Kc := nk_jump_from_below ha haR hexp
  -- confined leg (A-SHARP): Kc ≤ 2/π
  have hhi : Kc ≤ 2 / π := by
    by_contra h
    have hgt : 2 / π < Kc := not_le.mp h
    have hF : 0 < vortexFreeEnergy Kc R a := (vortex_marginality (K := Kc) ha haR).1 hgt
    exact lt_irrefl Kc (hqlro Kc hF)
  exact le_antisymm hhi hlo

/-! ### Node records (conditional Nelson–Kosterlitz jump; Rung 0) -/

/-- THE NK JUMP VALUE node — the point algebraic core (marginality + identification ⟹ value). -/
def node_nk_jump_value : NodeMeta :=
  { decl := ``nk_jump_value, rung := 0, kind := .proven, root := .unrooted,
    title := "NK jump VALUE (point core): single-vortex unbinding F=(πK_R−2)ln(R/a)=0 (H3 structural) + spin-wave identification η=1/(2π·K_R) (H2 structural) ⟹ K_R=2/π AND η=1/4 — the Nelson–Kosterlitz universal values, DERIVED (not assumed) via the vortex_marginality uniqueness leg (F=0↔K=2/π) then η=1/(2π·(2/π))=1/4. ANTI-CIRCULARITY: neither hypothesis contains 2/π or 1/4 (assuming η=1/4 would assume the jump); the values are OUTPUTS. CONDITIONAL: the jump is NOT proven; 2/π stays IMPORTED; H2 is the field's named-open spin-wave identification. Rides vortex_marginality",
    paper := "papers/publication/coherence_lattice_alpha/paper.tex:753-773 (part ii, F-form + identification); foundation/docs/ITEM4_RIGOROUS_STATUS_2026-07-07.md §1,§4,§7 ([V-JUMP]); foundation/docs/ITEM4_RESIDUAL_CONJECTURE_2026-07-07.md §2A (Conjecture F1); rides VortexMarginality.lean vortex_marginality (uniqueness leg)" }

/-- THE NK STIFFNESS LIMIT node — the monotone-limit real-analysis (H4) ⟹ K_R(Tc⁻)=2/π. -/
def node_nk_stiffness_limit : NodeMeta :=
  { decl := ``nk_stiffness_limit, rung := 0, kind := .proven, root := .unrooted,
    title := "NK stiffness LIMIT (H4 monotone-limit content): F(KR T)→0 as T→Tc⁻ (H3-limit: unbinding/sign-change, item-4 Link B) + KR T→Kc (H4: the existing left limit, monotone-convergence output) ⟹ K_R(Tc⁻)=Kc=2/π — continuity of K↦F(K) + uniqueness of the left limit (𝓝[<]Tc NeBot on ℝ) reduce the limit to the SAME marginal condition F(Kc)=0, then vortex_marginality gives 2/π. The elementary 'sign-change of (πK−2) composed with the monotone limit'. ANTI-CIRCULARITY: hypotheses carry only STRUCTURE (vanishing-F limit + existing limit), no 2/π. CONDITIONAL; 2/π IMPORTED. Rides vortex_marginality",
    paper := "foundation/docs/ITEM4_RIGOROUS_STATUS_2026-07-07.md §1 (Links B+C); foundation/docs/ITEM4_RESIDUAL_CONJECTURE_2026-07-07.md §2A/§2B (Conjecture F1/O; the renormalized K_R the jump is about); mathlib tendsto_nhds_unique + nhdsLT_neBot; rides VortexMarginality.lean vortex_marginality" }

/-- THE ASSEMBLED NK JUMP node — H2+H3+H4 ⟹ Kc=2/π AND η(Tc⁻)→1/4 (the headline conditional theorem). -/
def node_nelson_kosterlitz_jump : NodeMeta :=
  { decl := ``nelson_kosterlitz_jump, rung := 0, kind := .proven, root := .unrooted,
    title := "conditional NELSON–KOSTERLITZ JUMP (assembled headline): H3-limit (F(KR T)→0, unbinding) + H4 (KR T→Kc, existing left limit) + H2 (η T=1/(2π·KR T), spin-wave identification) ⟹ K_R(Tc⁻)=Kc=2/π AND η(Tc⁻)→1/4 — the machine-checked NK jump argument as ONE conditional statement (rides nk_stiffness_limit for the stiffness; reciprocal-continuity at Kc, 2π·Kc=4≠0, for the exponent). The jump VALUE follows from OUR kernel the moment the named identifications (H2,H4) + the F=0 characterization (item-4 Link B) are granted. ANTI-CIRCULARITY: NO hypothesis contains 2/π or 1/4. CONDITIONAL — the jump is NOT proven; 2/π stays IMPORTED; H2/H4 are the field's named-open residue [V-JUMP]",
    paper := "foundation/docs/NK_CONDITIONAL_2026-07-08.md; foundation/docs/ITEM4_RIGOROUS_STATUS_2026-07-07.md §4,§7 ([V-JUMP] the universal jump has NO theorem, any model); foundation/docs/ITEM4_RESIDUAL_CONJECTURE_2026-07-07.md §2A (Conjecture F1, RIGOROUS-OPEN); rides nk_stiffness_limit + VortexMarginality.lean" }

/-- THE JUMP-FROM-ABOVE node — confined-below-Tc structure (F>0) ⟹ 2/π ≤ Kc (the jump direction). -/
def node_nk_jump_from_above : NodeMeta :=
  { decl := ``nk_jump_from_above, rung := 0, kind := .proven, root := .unrooted,
    title := "NK jump approached FROM ABOVE (direction): H4 (KR T→Kc) + confined-below-Tc structure (F(KR T)>0 for T<Tc, the bound-pair/QLRO side) ⟹ 2/π ≤ Kc — the transition is a limit from the confined side (the NK DOWNWARD discontinuity: K_R sits above 2/π in the QLRO phase, drops through it). F>0 ⟹ K>2/π (converse of the vortex_marginality confined leg: (πK−2)ln(R/a)>0, ln>0), then ge_of_tendsto. Combined with nk_stiffness_limit (Kc=2/π) pins the jump as a confined-side limit. ANTI-CIRCULARITY: the confined hypothesis is the STRUCTURE F>0, not K>2/π. Rides vortex_marginality's confined regime",
    paper := "foundation/docs/NK_CONDITIONAL_2026-07-08.md; papers/publication/coherence_lattice_alpha/paper.tex:753-759 (confined branch); foundation/docs/ITEM4_RIGOROUS_STATUS_2026-07-07.md §1 (Link B unbinding); mathlib ge_of_tendsto + div_lt_iff₀; rides VortexMarginality.lean vortex_marginality (confined leg)" }

/-- THE JUMP-FROM-BELOW node — proliferating-leg mirror ([B-SHARP]) ⟹ 2/π ≤ Kc (the pincer's lower bound). -/
def node_nk_jump_from_below : NodeMeta :=
  { decl := ``nk_jump_from_below, rung := 0, kind := .proven, root := .unrooted,
    title := "NK jump approached FROM BELOW (proliferating-side mirror of nk_jump_from_above): [B-SHARP] structural (F(K)<0 ⟹ K in the exponential phase {K<Kc}) ⟹ 2/π ≤ Kc — the two-sided completion riding the PROLIFERATING leg (K<2/π→F<0) instead of the confined leg; every K<2/π is proliferating hence <Kc, so Kc<2/π would give Kc<Kc. ANTI-CIRCULARITY: hexp carries only STRUCTURE (F<0 ⟹ exponential), NEVER the value 2/π (emerges from vortex_marginality). CONDITIONAL: the jump is NOT proven; [B-SHARP] is the field's RIGOROUS-OPEN sharp-up-to-boundary extension of Debye-screening/high-T XY exponential decay; 2/π stays IMPORTED. Rides vortex_marginality proliferating leg",
    paper := "foundation/docs/H3_SQUEEZE_2026-07-08.md §3,§5 ([B-SHARP], SIDE-B); foundation/docs/NK_CONDITIONAL_2026-07-08.md §3 (anti-circularity); mirror of nk_jump_from_above (NelsonKosterlitz.lean:195); rides VortexMarginality.lean vortex_marginality (proliferating leg)" }

/-- THE SQUEEZE THEOREM node — [A-SHARP] ∧ [B-SHARP] ⟹ Kc = 2/π (the two-sided pin). -/
def node_nk_squeeze : NodeMeta :=
  { decl := ``nk_squeeze, rung := 0, kind := .proven, root := .unrooted,
    title := "THE SQUEEZE THEOREM (two-sided pin): [A-SHARP] (F(K)>0 ⟹ K in QLRO {Kc<K}) ∧ [B-SHARP] (F(K)<0 ⟹ K in exponential {K<Kc}) ⟹ Kc=2/π — the phase boundary pinned to the marginal coupling by two antisymmetric one-sided bounds, the confined leg (Kc≤2/π, the phase-boundary form of nk_jump_from_above) and the proliferating leg (2/π≤Kc, nk_jump_from_below), composed by le_antisymm. ANTI-CIRCULARITY: neither hypothesis names 2/π or 1/4 — they carry only the phase CHARACTER (F-sign ⟹ decay class); the value emerges from vortex_marginality. CONDITIONAL — the jump is NOT proven: [A-SHARP]/[B-SHARP] are the field's RIGOROUS-OPEN sharp-up-to-boundary extensions (the finest-grained [V-JUMP] residue); the squeeze re-expresses H3, it does not close it; 2/π stays IMPORTED. Rides nk_jump_from_below + vortex_marginality (both legs)",
    paper := "foundation/docs/H3_SQUEEZE_2026-07-08.md §5 (THE SQUEEZE THEOREM), §7 ([A-SHARP]/[B-SHARP] residue); foundation/docs/NK_CONDITIONAL_2026-07-08.md §3; two-sided completion of nk_jump_from_above (NelsonKosterlitz.lean:195); rides nk_jump_from_below + VortexMarginality.lean vortex_marginality (both legs)" }

end Foundation.Rung0
