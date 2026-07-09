# PHYSICS QUEUE DESIGN — LT-97 & LT-62 (T4, 2026-07-08)

*Design for the two "EASY-MED, kernelizable-now" physics-queue items from `docs/REGISTER_TRIAGE_2026-07-08.md`
(queue rows #3 LT-97 and #4 LT-62). Prep-phase: no `lake` touched. Every file/line cited was read directly
(integrity scar). Kernel at 143, HEAD `234cf4e`.*

## 0. TL;DR — what the honest verification changed

| triage claim | verdict after reading the primary source | disposition |
|---|---|---|
| **LT-97** "Dirac velocity renorm (v_D²=1/3)", EASY-MED ~1d, exact algebra on Dirac.lean | **MISLABEL**: LT-97's critical velocity is **v_D²=1/2** (v_D=1/√2), *not* 1/3. Its one exact-algebra theorem is the **Peierls Exclusion** (δv_D^Peierls = 0), which IS clean 2×2 algebra on Dirac.lean. The "v_D²=1/3 no-go" is a **different** result — LT-101 + `journal/theory/2026-03-11-vD-no-go-theorem.md`. | **SPLIT into two nodes, both reachable** (§1, §2). Triage row #3's *label* demoted; its *cheapness* upheld — in fact two cheap nodes, not one. |
| **LT-62** "Weyl-denominator bifurcation", EASY-MED ~1d, "rides `turan`" | **PARTIAL DEMOTION**: the *only* part that rides `turan` is the **abelian** half (Thm 3.1, boundary-max), and that half is **already in the kernel** (`R0_div_id_strictAntiOn`, now unconditional via `scha_sharp`). The paper's actual thesis — the **SO(3) interior maximum** (Thm 3.2/4.1) — needs Bessel-**difference** ratios `a_l=e^K[I_l(2K)−I_{l+1}(2K)]` that are NOT in the kernel and do NOT ride `turan`. | **Node = the abelian boundary-max re-label + a g(0⁺)=1/2 limit** (§3). The novel SO(3) content is **MED-HARD, re-costed** as needing new Bessel-difference infrastructure. |

**Stale-literal / anti-circularity sweep (all three docs + entries):** no `0.2975`, no `R_crit`, no stale `τ_PLM=0.7`,
no bare `0.3`. The only `0.707`-adjacent number is the *legitimate* physics constant v_D=1/√2 (a velocity threshold,
not the R₀ literal). None of the three proposed nodes injects a derived VALUE into a hypothesis binder (they are
inequalities/identities; the sole numeric outputs — `1/3`, `1/2` — are *conclusions*, and the one numeric *input*
`Σw_j=4` is a normalization, not an imported result). Anti-circularity: **clean**.

---

## 1. NODE A1 — LT-97's genuine exact-algebra core: the **Peierls Velocity Exclusion** (δv_D^Peierls = 0)

### 1.1 What LT-97 actually says (verified)

`papers/current/lattice_theory/dirac_velocity_renormalization_theorem.md` (read in full):

- **Critical velocity is v_D = 1/√2, i.e. v_D² = 1/2** (line 10): `F₂/F₂^Coulomb = 1 − 2v_D² = −d`; the boundary
  g=2 sits at `1 − 2v_D² = 0`. The d-diamond has `v_D = √((d+1)/2) > 1 > 1/√2`, so g<2. **There is no `1/3` in
  LT-97.**
- The **single DERIVED-tier, exact-algebra** result is **Theorem 3.1 (Peierls Velocity Exclusion)**, ledger items
  570–572 marked `DERIVED`; everything about `δv_D>0`, "no fixed point", `C_v=0.297` is `HYPOTHESIS`/`EMP_SUPP`
  (ledger 574, 577). Registry `claim_label: EMPIRICALLY_SUPPORTED` (line 1959) — correctly *not* PROVED.

### 1.2 The exact algebra (done on paper, verified against the doc)

For any 2×2 complex `M = a·I + b·σx + c·σy + e·σz`, the Peierls operator is `M ↦ σx·M·σx + σy·M·σy`.
Using the conjugation table `σx σx σx = σx`, `σx σy σx = −σy`, `σx σz σx = −σz`, and the σy-analogues
`σy σx σy = −σx`, `σy σy σy = σy`, `σy σz σy = −σz` (and `σx I σx = σy I σy = I`):

```
σx M σx = a·I + b·σx − c·σy − e·σz
σy M σy = a·I − b·σx + c·σy − e·σz
--------------------------------------------
sum     = 2a·I + 0·σx + 0·σy − 2e·σz  =  2a·I − 2e·σz
```

So `Peierls(M) = v_D²·(2a·I − 2e·σz)`: **the σx- and σy-coefficients are annihilated exactly**. Since δv_D is read
from the σx-projection of dΣ/dp_x, `δv_D^Peierls = 0`. This reproduces the doc's line 40
`Peierls(M) = v_D²(2a₀I − 2a_zσ_z)` and line 128 asymmetry table (F₂←σ_z affected; δv_D←σ_x annihilated;
δm←I affected) — all three follow from this one identity.

### 1.3 Lean statement + skeleton (extends `Foundation/Rung2_Matter_3D/Dirac.lean`)

Dirac.lean already defines `σx := !![0,1;1,0]` (line 35), `σy := !![0,-I;I,0]` (line 36), and
`chiralΓ := !![1,0;0,-1]` (line 25) — which **is** σz. Add `def σz := chiralΓ` (or reuse `chiralΓ`). The node is the
exact clone-in-form of `pauli_anticomm_xy` (line 42) and `chiral_anticomm` (line 30): `ext; fin_cases; simp`.

```lean
/-- **LT-97 Thm 3.1 — Peierls Velocity Exclusion (exact algebra).** For any 2×2 matrix
`M = a•I + b•σx + c•σy + e•σz`, the Peierls conjugation sum annihilates the σx and σy content:
`σx·M·σx + σy·M·σy = (2a)•I − (2e)•σz`. Hence the σx-projection (from which δv_D is read) receives
ZERO Peierls contribution: δv_D^Peierls = 0. Contrast LT-95 F₂ (σz-projection): Peierls factor −(d+1). -/
theorem peierls_exclusion (a b c e : ℂ) :
    let M : Matrix (Fin 2) (Fin 2) ℂ := a • (1 : Matrix (Fin 2) (Fin 2) ℂ) + b • σx + c • σy + e • σz
    σx * M * σx + σy * M * σy = (2*a) • (1 : Matrix (Fin 2) (Fin 2) ℂ) - (2*e) • σz := by
  intro M
  simp only [M]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [σx, σy, σz, chiralΓ, Matrix.mul_apply, Matrix.add_apply, Matrix.sub_apply,
      Matrix.smul_apply, Matrix.one_apply, Fin.sum_univ_two] <;> ring
```

**mathlib lemmas:** `Matrix.mul_apply`, `Matrix.smul_apply`, `Matrix.one_apply`, `Fin.sum_univ_two`,
`Matrix.add_apply`, `Matrix.sub_apply`; closing complex-arith `ring`. All used already in Dirac.lean's two
proofs (same idiom, `ext … fin_cases … simp`). No new imports.

**Optional corollary (the "exclusion" as a coefficient read-off), to make δv_D^Peierls=0 explicit:**
project both sides onto σx via the trace pairing `(1/2)·tr(σx·—)`; RHS has `tr(σx·I)=0` and `tr(σx·σz)=0`, so the
σx-coefficient is 0. Cheap once `peierls_exclusion` lands; can be deferred.

### 1.4 Node record

```lean
def node_peierls_exclusion : NodeMeta :=
  { decl := ``peierls_exclusion, rung := 2, kind := .proven,
    title := "LT-97 Thm 3.1 Peierls Velocity Exclusion: σx·M·σx+σy·M·σy=2a·I−2e·σz annihilates σx/σy content (δv_D^Peierls=0). EXACT 2×2 Clifford algebra; the DERIVED core of LT-97 (the v_D>0 flow + C_v=0.297 stay EMP/HYP). Critical velocity is v_D²=1/2 NOT 1/3 (triage row #3 mislabel)",
    paper := "papers/current/lattice_theory/dirac_velocity_renormalization_theorem.md Thm 3.1 (ledger 570-572); LT-97" }
```

### 1.5 Reachability — **VERY HIGH (~2–4 h)**

Byte-for-byte the same proof shape as `pauli_anticomm_xy`/`chiral_anticomm`, only with scalar-smul terms (the
`ring` closer handles those). The single risk is `simp` not fully normalizing the `smul`/`sub` on concrete `!![…]`
entries — mitigated by the explicit `simp` set + `ring`. No dependency beyond Dirac.lean. **This is the cleanest
node in the whole physics queue** and should be done first.

---

## 2. NODE A2 — the **v_D² = 1/3 no-go** (the thing the triage *named* — actually LT-101 + the 2026-03-11 journal)

### 2.1 Provenance (verified — this is NOT LT-97)

`journal/theory/2026-03-11-vD-no-go-theorem.md` (read in full) §1/§3, cross-checked against registry **LT-101**
(`theorem_registry.yaml:2063`, notes: *"v_D^2 = 1/3 EXACTLY: lattice identity from |grad f|^2 = 1 on nodal line";
"Contraction factor 1 − 3·v_D^2 = 0: EXACTLY at threshold"*). The vertex correction here is
`F₂ = F₂^Coulomb·(1 − 3v_D²)` (a **different** contraction factor from LT-97's `1 − 2v_D²`), so the threshold is
`v_D² = 1/3`. LT-101 registry `claim_label: EMPIRICALLY_SUPPORTED`.

### 2.2 The no-go, split into the ALGEBRAIC core (kernelizable) and the GEOMETRIC input (carried)

Weights `w : Fin 4 → ℝ` = the four tetrahedral bond hoppings; normalization `Σ_j w_j = 4` (each `w_j=1` uniform).

- **Geometric identity (CARRIED — depends on Diamond.lean, not pure algebra):** at a nodal zero,
  `|∇f_eff|² = (1/4)·Σ_j w_j²` via the diamond dot-product `δ_j·δ_k = (3δ_jk − 1)/16` (journal §2), giving
  `v_D² = (Σ_j w_j²)/12`. **This is the honest frontier link** (the analogue of Dirac.lean's "does NOT derive α").
- **Algebraic no-go (KERNELIZABLE NOW):** *given* `v_D² = (Σ_j w_j²)/12` and `Σ_j w_j = 4`,

```
Σ_j (w_j − 1)²  =  Σ_j w_j² − 2·Σ_j w_j + 4  =  Σ_j w_j² − 4      (uses Σw_j = 4)
⇒  Σ_j w_j² = 4 + Σ_j (w_j − 1)²  ≥  4
⇒  v_D² = Σ_j w_j²/12 ≥ 4/12 = 1/3
⇒  1 − 3v_D² = 1 − Σ_j w_j²/4 = −(Σ_j (w_j−1)²)/4  ≤ 0,   with equality  iff  ∀j, w_j = 1.
```

This is the journal's `v_D² = (Σw²)/12 ≥ (Σw)²/48 = 1/3`, `1 − 3v_D² = −Var(w)/4 ≤ 0` (§3), where `Var(w)`
= the **unnormalized** deviation sum `Σ(w_j−1)²` (I checked: the normalized-variance reading fails; the deviation-sum
reading gives the exact `−(Σw_j²−4)/4 = 1 − Σw_j²/4` match). No Cauchy–Schwarz is even needed — the mean is pinned to
1 by the constraint, so it collapses to "sum of squares ≥ 0". **Easier than the triage's "Jensen/QM-AM" framing.**

### 2.3 Lean statement + skeleton (new rung-clean file `Foundation/Rung2_Matter_3D/VelocityNoGo.lean`, or append to Dirac.lean)

```lean
/-- **v_D²=1/3 no-go (LT-101 / 2026-03-11 journal), algebraic core.** For tetrahedral hopping weights
`w : Fin 4 → ℝ` with `Σ w = 4`, the lattice Dirac velocity `v_D² := (Σ w_j²)/12` satisfies `v_D² ≥ 1/3`,
equivalently `1 − 3·v_D² = −(Σ (w_j−1)²)/4 ≤ 0` — any anisotropy is diamagnetic (g<2). Equality (g=2, the
paramagnetic threshold) iff the weights are uniform. HONEST SCOPE: the identity v_D²=(Σw²)/12 is the CARRIED
geometric input (diamond δ_j·δ_k=(3δ_jk−1)/16 at a nodal zero); this node is the algebra ON that identity. -/
theorem vD_sq_ge_third (w : Fin 4 → ℝ) (hnorm : ∑ j, w j = 4) :
    (1 : ℝ)/3 ≤ (∑ j, (w j)^2) / 12 := by
  have hdev : ∑ j, (w j - 1)^2 = (∑ j, (w j)^2) - 4 := by
    have : ∑ j, (w j - 1)^2 = (∑ j, (w j)^2) - 2 * (∑ j, w j) + 4 := by
      simp [sub_sq, Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.mul_sum]
      ring   -- Fin.sum_univ_four expands both sides
    rw [this, hnorm]; ring
  have hnn : (0:ℝ) ≤ ∑ j, (w j - 1)^2 := Finset.sum_nonneg (fun j _ => sq_nonneg _)
  linarith [hdev, hnn]

/-- The contraction-factor form: `1 − 3·v_D² ≤ 0`, and `= 0` iff uniform (paramagnetic threshold). -/
theorem contraction_nonpos (w : Fin 4 → ℝ) (hnorm : ∑ j, w j = 4) :
    1 - 3 * ((∑ j, (w j)^2) / 12) ≤ 0 :=
  by have := vD_sq_ge_third w hnorm; linarith

theorem contraction_zero_iff_uniform (w : Fin 4 → ℝ) (hnorm : ∑ j, w j = 4) :
    1 - 3 * ((∑ j, (w j)^2) / 12) = 0 ↔ ∀ j, w j = 1 := by
  -- 1 − 3v_D² = −(Σ(w_j−1)²)/4; = 0 ↔ Σ(w_j−1)²=0 ↔ each (w_j−1)²=0 ↔ w_j=1
  sorry  -- SKELETON: rewrite to −(Σ(w_j−1)²)/4 via `hdev` above, then
         -- Finset.sum_eq_zero_iff_of_nonneg (fun j _ => sq_nonneg _), pow_eq_zero_iff, sub_eq_zero.
```

**mathlib lemmas:** `Fin.sum_univ_four`, `sub_sq`, `Finset.sum_add_distrib`, `Finset.sum_sub_distrib`,
`Finset.mul_sum`, `sq_nonneg`, `Finset.sum_nonneg`, `Finset.sum_eq_zero_iff_of_nonneg`, `pow_eq_zero_iff`,
`sub_eq_zero`; `linarith`/`ring`. All core. (The `sorry` above is a *skeleton marker for this design doc only* —
the delivered node must be `sorry`-free; the iff proof is a 5-line `sum_eq_zero_iff_of_nonneg` chase.)

### 2.4 Reachability — **HIGH (~3–5 h)**

Elementary finite-sum algebra over `Fin 4`; the only friction is driving `Fin.sum_univ_four`/`sub_sq` through
`simp`+`ring` for `hdev`, and the `sum_eq_zero_iff_of_nonneg` chase for the equality case. **Caveat:** the physics
weight of the node rests on the CARRIED geometric identity `v_D²=(Σw²)/12`; the node proves the *no-go given that
identity*, which is exactly the journal's logical structure. Cite it as LT-101 (not LT-97).

---

## 3. NODE B — LT-62: the abelian **boundary-maximum** half (the only part that rides `turan`)

### 3.1 What LT-62 says, and what `turan` actually buys (verified)

`papers/current/lattice_theory/weyl_denominator_bifurcation_origin.md` (read): the thesis is that
`g_G(K) = R_G(K)/K` has an **interior** max iff `G` is non-abelian (Weyl group non-trivial). Two halves:

- **Thm 3.1 (abelian, S¹):** `g_S¹(β) = I₁(β)/(β·I₀(β)) = R₀(β)/β` is **monotone decreasing**, `g(0⁺)=1/2`,
  `dg/dβ<0` ∀β>0 → **boundary max, no interior extremum → no bistability**.
- **Thm 3.2 / 4.1 (non-abelian, SO(3)):** `g_SO(3)(K) = a₁/a₀ · (1/K)` with **Bessel differences**
  `a_l = e^K[I_l(2K) − I_{l+1}(2K)]` has an **interior** max at K≈0.97 → bistability. **This is the paper's point.**

**The kernel's `R0` (Bessel.lean:27) is `I1 K / I0 K` — the von-Mises pure-Bessel ratio = the S¹/abelian
`R^{S¹}`.** And `R0_div_id_strictAntiOn` (ProjectedAscent.lean:332) proves `StrictAntiOn (fun K => R0 K / K)
(Ioi 0)` — now **unconditional**, because `scha_sharp` (BesselTuran.lean:316, riding `turan`) discharges its
`hsharp`. **So the kernel already proves LT-62 Thm 3.1's mathematical content** (`R₀/K` strictly decreasing =
boundary max). This is the ENTIRE "rides turan" content.

The SO(3) half (Thm 3.2/4.1) rides **nothing** currently in the kernel: it needs the Bessel-difference family
`a_l(K)=e^K[I_l(2K)−I_{l+1}(2K)]` and the sign-change of `d/dK(a₁/(K a₀))`. `turan` (`I₀I₂<I₁²`) is about the
same-argument von-Mises ratio, not the `2K`-argument difference ratio — **it does not transfer**.

### 3.2 The kernelizable node: make LT-62 Thm 3.1 explicit + the g(0⁺)=1/2 boundary value

Two deliverables, both riding existing kernel results:

```lean
/-- **LT-62 Thm 3.1 (abelian boundary max), (i) monotone half.** The abelian CLR ratio
`g_S¹(K) = R₀(K)/K` (kernel `R0 = I₁/I₀`, the von-Mises pure-Bessel ratio) is strictly decreasing on (0,∞):
it has NO interior maximum, only the boundary maximum at K→0⁺. Rides `scha_sharp` (⇒ unconditional
`R0_div_id_strictAntiOn`), which rides `turan`. This is the S¹ side of the Weyl-denominator dichotomy;
the SO(3) interior maximum (Thm 3.2) is NOT covered — it needs Bessel-difference ratios a_l=e^K[I_l(2K)−I_{l+1}(2K)]
that are not in the kernel. -/
theorem gS1_strictAnti : StrictAntiOn (fun K => R0 K / K) (Set.Ioi (0:ℝ)) :=
  R0_div_id_strictAntiOn scha_sharp

/-- **(ii) boundary value g_S¹(0⁺)=1/2.** `R₀(K)/K → 1/2` as `K→0⁺` (since `R₀(K)=I₁/I₀` with `R₀(0)=0`,
`R₀′(0)=1/2`). Together with (i) this pins the maximum AT the boundary with value 1/2 — LT-62 Thm 3.1's `g(0⁺)=1/2`. -/
theorem gS1_boundary_half :
    Filter.Tendsto (fun K => R0 K / K) (nhdsWithin 0 (Set.Ioi 0)) (nhds (1/2)) := by
  -- R0 0 = 0 (I1 0 = 0, I0 0 = 1); R0 has derivative 1/2 at 0 ⇒ (R0 K − R0 0)/(K − 0) → R0′(0) = 1/2.
  -- Route: hasDerivAt R0 (1/2) 0  via  (hasDerivAt_I1 0).div (hasDerivAt_I0 0) (I0_pos 0).ne'
  --   with I1 0 = 0, I0 0 = 1 ⇒ quotient-rule value = (I1′(0)·I0(0) − I1(0)·I0′(0))/I0(0)² = I1′(0).
  --   I1′(0) = (1/π)∫₀^π cos²θ = 1/2  (hasDerivAt_I1_second_moment 0, already in BesselDeriv).
  -- Then hasDerivAt.tendsto_slope + slope = (R0 K − 0)/(K − 0) = R0 K / K, restricted to Ioi 0.
  sorry  -- SKELETON ONLY (this design doc); deliverable must be sorry-free.
```

`gS1_strictAnti` is a **one-liner** (feed `scha_sharp` to the existing conditional theorem). `gS1_boundary_half`
is the only genuinely-new work: a derivative-at-0 / `tendsto_slope` argument. It needs `R0 0 = 0`
(`I1_zero`,`I0_zero`), `hasDerivAt R0 (1/2) 0` via the quotient rule on `hasDerivAt_I1_second_moment 0` (value
`I₁′(0)=½∫cos²=1/2`, present in BesselDeriv) and `hasDerivAt_I0 0`, then `HasDerivAt.tendsto_slope` /
`hasDerivAt_iff_tendsto_slope` with `slope (·) 0 K = R0 K / K`.

### 3.3 Node record

```lean
def node_gS1_boundary_max : NodeMeta :=
  { decl := ``gS1_strictAnti, rung := 0, kind := .proven,
    title := "LT-62 Thm 3.1 (abelian half): g_S¹(K)=R₀/K strictly decreasing (boundary max, g(0⁺)=1/2) ⇒ S¹ has NO interior max ⇒ no bistability. Rides scha_sharp/turan. HONEST: the SO(3) interior max (Thm 3.2/4.1, the paper's actual thesis) needs Bessel-difference ratios a_l=e^K[I_l(2K)−I_{l+1}(2K)] NOT in kernel — does NOT ride turan; re-costed MED-HARD",
    paper := "papers/current/lattice_theory/weyl_denominator_bifurcation_origin.md Thm 3.1; rides ProjectedAscent.lean R0_div_id_strictAntiOn + BesselTuran.lean scha_sharp; LT-62" }
```

### 3.4 Reachability + honest re-costing

- **`gS1_strictAnti` (LT-62 Thm 3.1 monotone half): VERY HIGH (~30 min)** — a one-line application; near-duplicate
  of the existing `R0_div_id_strictAntiOn`, its value is the *citation to LT-62* and closing the "abelian has no
  bistability" statement.
- **`gS1_boundary_half` (g(0⁺)=1/2): MODERATE (~0.5–1 d)** — a standard derivative-at-0 slope argument, all inputs
  present (`hasDerivAt_I1_second_moment`, `hasDerivAt_I0`, `I0_pos`, `I1_zero`, `I0_zero`), but the `tendsto_slope`
  plumbing at a one-sided limit is fiddlier than the algebra nodes.
- **LT-62's ACTUAL thesis (SO(3) interior max, Thm 3.2/4.1): re-costed MED-HARD, NOT reachable now.** Requires a
  new Bessel-difference family `a_l(K)=e^K[I_l(2K)−I_{l+1}(2K)]`, its ratio `a₁/a₀`, and a sign-change-of-derivative
  (interior critical point) argument. `turan` does **not** apply (wrong argument/structure). This is the **partial
  demotion** of triage row #4's "EASY-MED ~1d rides turan": the ride-turan part is already done; the new part is a
  separate infrastructure build.

---

## 4. Build order, discipline, and honest ledger

**Recommended order (cheapest-first, all rung-clean, `sorry`-free, blessed-three axioms only):**

1. **A1 `peierls_exclusion`** (Dirac.lean, ~2–4 h) — cleanest node in the queue; the genuine LT-97 exact-algebra core.
2. **A2 `vD_sq_ge_third` + `contraction_zero_iff_uniform`** (new `VelocityNoGo.lean` or Dirac.lean append, ~3–5 h) —
   the actually-named v_D²=1/3 no-go (cite **LT-101**, not LT-97; carry the geometric `v_D²=(Σw²)/12` identity as
   input honestly).
3. **B `gS1_strictAnti`** (ProjectedAscent.lean or new file, ~30 min) — one-liner; optionally `gS1_boundary_half`
   (~0.5–1 d) for the `g(0⁺)=1/2` value.

**Kernel delta:** +3 to +4 proven nodes (A1, A2×2, B), all Rung 0/2, all extend existing files or add one rung-clean
file. **Net honesty:** two triage entries corrected (LT-97 label; LT-62 cost) while *increasing* the migratable
count — the v_D²=1/3 no-go was misfiled but is even more reachable than the entry it was filed under.

**What stays FRONTIER (do not claim):** LT-97's `δv_D>0` flow / `C_v=0.297` / "no fixed point" (EMP/HYP); the
`v_D²=(Σw²)/12` geometric identity (needs Diamond.lean); LT-62's SO(3) interior maximum and the whole
Weyl-denominator criterion (needs Bessel-difference infrastructure). None of these are being migrated here — they
are named as carried, per the foundation honest-tier discipline.

**Discipline honored:** no `lake` run (prep phase; read-only), no `git add`/commit, blessed-three axiom target,
no `sorry` in deliverables (the two `sorry`s above are design-skeleton markers only), stale-literal + anti-circularity
sweeps clean (§0), every cited file:line read directly.
