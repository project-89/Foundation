# Wave 14 Audit R2: `ContinuousCurveFiberSymbolicTransport.lean` (HEAD ea89844d4; remediation 2ca3c0c63)

## Verdict: **REMEDIATE (0 P0, 2 P1, 5 P2)**

The Lean is sound and every gate passes. Every item R1 listed under P1-1 and P1-2 is fixed. All nine R1 P2s are closed.

The verdict stays at REMEDIATE for two reasons, both about labelling rather than soundness:
- **R2-P1-A:** the new Thm 5 "midpoint-hallucination cure" is credited to contrastive α > 0. The file's own algebra shows the cure already holds at α = 0, the positive-only case. This is the same kind of misattribution as R1 P1-1.
- **R2-P1-B:** some NonVacuity docstrings still state facts that their example types don't prove. That leaves P1-3 only partially closed. All 13 items R1 listed are fixed, but 5 hard gaps remain: 4 R1 missed and 1 the remediation added.

Both fixes are small (about 30–45 minutes, mostly docstrings plus one-line conjuncts).

---

## 1. Verification Status

| Gate | Result | Evidence |
|---|---|---|
| `sorry` / `admit` / custom `axiom` / `native_decide` / `implemented_by` | ✅ 0 | grep finds one match only, the docstring at L11 |
| `#print axioms` (all 5 theorems) | ✅ `[propext, Classical.choice, Quot.sound]` | `lake env lean --stdin` |
| Build | ✅ | `lake build --no-build Foundation` reports "All targets up-to-date (8958 jobs)". The olean traces match the current source, so all examples compile. |
| GenViews / registry | ✅ (by proxy) | `registry.yaml` has 2566 `decl:` entries. All 5 Wave 14 entries match the in-file NodeMeta byte-for-byte (title, root, kind) and have `axiom_basis = [propext, Classical.choice, Quot.sound]` and `sorry: false`. `generated/` is git-clean. GenViews itself was not run because it rewrites `registry.yaml` and this session is read-only. |
| `./foundationctl check --strict` | ✅ | `PROGRAM CHECK PASS … 2566 Lean nodes` |
| `./foundationctl render --check` | ✅ | `PROGRAM VIEWS CURRENT` |
| `build_formal_declaration_map.py --check` | ✅ | `CURRENT: 2566 declarations` |
| `Foundation.lean` import | ✅ | L444 |

The working tree was unchanged afterwards. The only untracked file is `docs/OPUS_AUDIT_WAVE14_CONTINUOUS_CURVE_FIBER_R2_2026-11-30.md`, which currently holds just a stray CLI sign-in warning line and should be overwritten with this report.

---

## 2. R1 Finding Disposition

| ID | Status | Evidence (current line numbers) |
|---|---|---|
| **P1-1** Thm 5 "trap" / descent attribution | **CLOSED** (the remediation added a new misattribution, R2-P1-A) | "trap"/"drives" are gone from the title (L4270), header (L146–170) and docstring (L3366–3394). α = 0 is made explicit: `contrastiveEnergy 0 = posOnlyEnergy` and `HasDerivAt (posOnly ∘ γ) (−c·s) 0` (L3416–3417). The α-independent force `c·s` is proved for every α and equals the α = 0 value (L3463–3465, `hforce_dot_any` L3609). The endpoint slope `f' 0 = −c s` holds for every α (L3474). SCOPE now says that `z_err` is not a critical point (L219). |
| **P1-2** Thm 3 like-for-like cure | **CLOSED** | `factoredContractiveRecurrence` (L1784–1791) is exactly the recurrence R1 requested. (b2) (L2182–2203) has the same hypotheses as (a): `0<α<1`, orthogonal `R_in`, `‖u_in‖ ≤ M`. It proves for **every** L: `outerSlot h_L = outerSlot h₀`, the inner slot equals `contractiveRecurrence` (via the slot lemma at L2030–2040, proved by induction), Part (a)'s signal and interference laws for the inner slot, the margins, and the `motherEnergy` outer bond `= −⟨p_out, outerSlot h₀⟩`. Title (L4258) and header (L98–106) point to it. No loophole or vacuity: Ex 3 instantiates it at `M = 1`. (Informational: the outer-slot conjuncts hold for any α, `R_in`, `u_in`. The protection comes from the assumed `I_outer` block, which SCOPE L204–206 discloses.) |
| **P1-3** NonVacuity docstrings vs types | **PARTIAL** | All 13 R1-listed items are now in the example types: Ex 1 `dEff < 25/8` and `dTotal = dEff = 2`; Ex 2 unit norm, `1/√2`, `√2`; Ex 3 word `[true,false]`; Ex 4 `+4`, `+8`, a3/a4; Ex 5 `16/25`, `−12/25`, `−32/25`, `−16/25`. Five hard residual gaps remain (see §4 and R2-P1-B). |
| P2-1 zero bleed by definition | CLOSED | SCOPE L200–201; title says "by construction" (L4252) |
| P2-2 antipodal sharpness witness | CLOSED | Ex 2 conjunct `emaRaw (1/2) u₁ (fun _ => −u₁) 1 = 0` (L3839); SCOPE L194–195 |
| P2-3 Thm 2 normalized deflection | CLOSED | `…/‖b_raw‖` in the title (L4252), header L59 and docstring L1161 |
| P2-4 thin `.rooted` (Thm 3) | CLOSED (accepted) | SCOPE L207–208 |
| P2-5 Thm 5 unequal rootings / non-unitary `J` | CLOSED | SCOPE L224–229 |
| P2-6 Thm 3(c) SCOPE overclaim | CLOSED | L209–211 now says only that `Qhat` orthogonality is necessary and that attainment is not claimed |
| P2-7 "exact L_max", missing preconditions | CLOSED | "guaranteed finite horizon … (for 0 < M, 0 < ‖h₀‖)" (L4258, L81, L2114) |
| P2-8 Thm 4 corollaries | CLOSED | Swap iff (L2594). Floor `(1−1/k)·Σ‖a−b‖² + 4Σ(m·q)² ≤ residual` (L2617–2621). Attainment at `q* = d₀/√s` (L2622–2631). The comment at L2643 is fixed. |
| P2-9 Goldilocks α = 1, conditional curvature, `M ≤ n` | CLOSED | L3457–3458; title "(< 0 iff 2c²−1 < α)"; Thm 1 L680 with proof L751–756 |

---

## 3. Adversarial Audit of New R2 Code, with Hand-Checked Arithmetic

**Helpers**
- `unit_cos_sin_arc` (L3150): ‖cos θ·u + sin θ·v‖² = cos² + sin² = 1 for orthonormal u, v. ✅
- `sphereMidpoint` (L2990) and `sphereMidpoint_props` (L3161):
  - ‖z_pos + z_err‖² = 2(1+c), so `m` is a unit vector. ✅
  - z_pos·m = (1+c)/√(2(1+c)) = √((1+c)/2). ✅
  - E_α(m) = −¼(1+c) + (α/4)(1+c) = ((α−1)/4)(1+c). ✅
  - Hypothesis `0 < c` is stronger than needed (`−1 < c` suffices). Harmless.
- `contrastive_part_a` (L3210):
  - At α = −1: E(z_pos) = E(z_err) = −(1+c²)/2. ✅
  - E(m) − E(z_pos) = −(1+c)/2 + (1+c²)/2 = −c(1−c)/2 < 0. ✅
  - At α = −1, J = z_pos z_posᵀ + z_err z_errᵀ and its top eigenvector is exactly `m`, so the hallucination is a genuine global minimiser.
- `contrastive_part_b_transverse` (L3313):
  - g(θ) = ((α−c²)/2)cos²θ, g′(0) = 0, g″(0) = c² − α. ✅
  - The iff is proved in both directions. The (→) direction uses θ = π/2. ✅

**Thm 1, `M ≤ n`:** `dTotal/dEff ≤ dTotal/1 ≤ n`, because `dEff ≥ 1`. ✅

**Thm 3 (b2):**
- `blockDiag 1 (α•R)·concat(o, i) + concat(0, u) = concat(o, αRi + u)` (via `Matrix.smul_mulVec`, L2040). ✅
- Not vacuous: M < 0 makes the hypothesis unsatisfiable, but Ex 3 uses M = 1. ✅
- The theorem docstring was not updated (R2-P2-3).

**Thm 4:**
- Exact swap iff: `R_q a − b = 2d − 2(m·q + d·q)q`.
  - (→) If this is 0, then d ∥ q, so m·q = 0 and (d·q)² = d·d.
  - (←) The Cauchy–Schwarz equality case with ‖q‖ = 1 gives d = (d·q)q. ✅
- Floor: from (a2), residual = Σ‖a−b‖² + 4Σ(m·q)² − 4Σ(d·q)². Bessel gives 4Σ(d·q)² ≤ 4s = (1/k)·4ks = (1/k)Σ‖a−b‖². ✅
- Attainment: ‖q*‖² = s/s = 1 and Σ(dᵢ·q*)² = s²/s = s, so the ratio is s/(ks) = 1/k. ✅
- k-domain cure (b2): each pair uses its **own** midpoint (`affineReflect (pairMidpoint aᵢ bᵢ) P`), so this is k affine maps, not one global involution (R2-P2-4).

**Thm 5:**

| Quantity | Hand value | Status |
|---|---|---|
| E_α(z_pos) | −(1−αc²)/2 | ✅ |
| E_α(z_err) | (α−c²)/2 | ✅ |
| Gap | ((1+α)/2)(1−c²) | ✅ |
| E(m) − E(z_pos) | (1−c)(1+α(1+2c))/4 (proved inline, L3549–3550) | ✅ |
| E(z_err) − E(m) | (1−c)(α+1+2c)/4 | ✅ |
| Geodesic γ | `z_pos·γ = cos(φ−θ)`, `z_err·γ = cos θ`, with φ = arccos c ∈ (0, π/2) | ✅ |
| f′_α − f′₀ | −α cos θ sin θ, which is < 0 on (0, φ) | ✅ |
| f″_α(0) | 2c² − 1 − α | ✅ |
| f′_α(φ) | **−α c s ≠ 0** (z_pos is not stationary; R2-P2-1) | ⚠️ |
| Goldilocks α = 1 | E₁(z_pos) = −(1−c²)/2 < 0 < (1−c²)/2 | ✅ |

`f′₀(θ) = −cos(φ−θ)·sin(φ−θ) < 0` on (0, φ). This is true, but the theorem never states it, even though "accelerates descent" presupposes it (R2-P2-2).

**Ex 5 values (c = 3/5, s = 4/5):**

| Claim | Arithmetic |
|---|---|
| E⁺(z_err) | −9/50 |
| Slope | −12/25 |
| α = −1 midpoint drop | −(3/5·2/5)/2 = −3/25 |
| E₁(z_pos) / E₁(z_err) | ∓8/25 |
| Gap | 16/25 |
| Geodesic curvature | 18/25 − 2 = −32/25 |
| Transverse curvature | 9/25 − 1 = −16/25 |

All ✅. Also hand-checked: Ex 1 `dEff = 1/(8/25 + 1/200) = 40/13`, cap `2/(16/25) = 25/8`; Ex 3 `(27/8 − 1) = 19/8`.

---

## 4. NonVacuity Docstring-vs-Type, Line by Line

| Ex | Docstring claim | In type? |
|---|---|---|
| 1 (L3756) | IsPosProb, `40/13`, `<25/8`, `dEff<dTotal`, `1<M`, `M≤10`, `4/5`, `1/5`, uniform `dEff=2`, `dTotal=2`, `dTotal=dEff`, `M=1` | ✅ all literal |
| 1 | "`p_core = 2/5 > 1/40 = p_tail`" | setup prose (acceptable) |
| 2 (L3816) | unit norm at t=1; `b₀·u < b₁·u`; `emaRaw … = 0`; `1/2`; `1/√2`; `1/5`; `1`; strict log jump; `√2` | ✅ |
| 2 | "`log(6/5) < log 2`" | entailed by substitution (acceptable) |
| 2 | "Constructive **SO(3)**" (L3823) | ❌ `hc2 := (…).2` drops the `IsOrthogonal ∧ det = 1` conjunct (L3885) |
| 3 (L3889) | `1/4`; `3/2`; word `[true,false]`; outer `![1,0]`; bond `−1`; b2 outer `= h₀`, inner `= contractiveRecurrence`, bond `−1` | ✅ |
| 3 | "`3/2 > 1/4`" | entailed (acceptable) |
| 3 | "inner slot evolves isometrically (**`euclidNorm = 1`**)" (L3894) | ❌ the type only has `‖innerSlot(M_w v)‖ = ‖innerSlot v‖`. **This gap was added by the remediation.** |
| 3 | "`((3/2)^3 − 1) = **19/8** > 3/2`" (L3899) | ❌ only `3/2·‖h₀‖ < ‖…‖` is proved. "Linear orthogonal cap 3/2" is never exercised: (c1) isn't invoked and there is no orthogonal pair. |
| 4 (L3976) | det −1; `+4` (pair 0); `+8`; `≤1/4`; `≤1/2`; `≥1`; attained `=1/4` at `e_pol 0`; IsOrthProjector; 4 swaps; ensemble 0; `m + 7·q_mid` | ✅ |
| 4 | "`+4` **each**" | pair 1 only entailed from `8 − 4` (acceptable / optional) |
| 4 | "while **fixing m**" (L3985) | ❌ `affineReflect m P m = m` is absent; `hb1.2.2.1` is available |
| 5 (L4102) | `−9/50`; `−12/25` (α=0 and α=1); `−3/25` and strict; `∓8/25`; `16/25`; `8/25 < gap`; signs; midpoint cure; interior inequality; `−32/25`; `−16/25`; transverse repulsion; motherEnergy identity; `∃!`; coordinate match | ✅ |
| 5 | "**doubled** gap `16/25 > 8/25`" | numbers are literal, but "doubled relative to the positive-only gap" isn't (`hamp.1` is not exported) (minor) |
| 5 | "`loheRHS` constrained-gradient descent **identification**" (L4111–4112) | ❌ `−t = loheRHS q (∇E)` (`hc2.2.2.2.1`) is dropped. Nothing links the ∃!-gradient to `loheRHS`. |
| 5 | interior acceleration and curvatures | proved as bare trig formulas, not tied to `E ∘ γ` inside the example; the theorem ties them (acceptable) |

---

## 5. Remaining Findings

### P0
None.

### P1

**R2-P1-A · Thm 5 credits the midpoint-hallucination cure to contrastive coupling, but positive-only α = 0 already cures it.**

- **What is proved:**
  - L3549–3550: `E(m) − E(z_pos) = (1−c)(1+α(1+2c))/4`.
  - L3556–3557: `E(z_err) − E(m) = (1−c)(α+1+2c)/4`.
  - So `E(z_pos) < E(m) < E(z_err)` **iff `α > −1/(1+2c)`**, which includes α = 0 and some negative α. With the Ex 5 values, E₀(z_pos) = −½ < E₀(m) = −⅖ < E₀(z_err) = −9/50.
- **What the text claims:** that contrastive coupling cures it.
  - Title L4270: "…while uncurated positive-only coupling (alpha = −1) makes m_unit strictly beat z_pos; contrastive coupling … breaks midpoint hallucination … for all alpha > 0".
  - Header L153–161, docstring L3375–3383 and L3447 have the same framing.
  - "Positive-only" is used for two different α values: α = 0 (`posOnlyEnergy`) and α = −1 ("uncurated positive-only"). The obstruction-and-cure story only works by switching between them.
- **Fix:**
  1. Add the sharp conjuncts `E(z_pos) < E(m) ↔ 0 < 1 + α*(1+2c)` and `E(m) < E(z_err) ↔ 0 < α + 1 + 2*c`. These are one line each from the existing `hdiff`. Optionally add the α = 0 corollary.
  2. Reword the title, header and docstring: midpoint hallucination is an artefact of uncurated α = −1 reinforcement; any α > −1/(1+2c) removes it, including curated positive-only α = 0; contrastive α > 0 widens both margins.
  3. Rename the α = −1 regime "uncurated (both-positive) coupling", not "positive-only".

**R2-P1-B · P1-3 residual: five NonVacuity docstring claims are not in their example types.** Each fix below is one line.

| Ex | Line | Unproved claim | Fix (add conjunct, or trim docstring) |
|---|---|---|---|
| 2 | L3823 | SO(3) | export `(… .2.2.2 2 3 _ _).1` (`∀ s, IsOrthogonal (Q s) ∧ (Q s).det = 1`) |
| 3 | L3894 | `euclidNorm = 1` | this gap was added by the remediation; add `euclidNorm (innerSlot (M_w *ᵥ v)) = 1` (`hb1…` plus `innerSlot_concat` and `norm_num`) |
| 3 | L3899 | `19/8`; "orthogonal cap 3/2" | export `‖…‖ = 19/8` via `hc2.2.1 3 h₀`, and either exercise (c1) on an orthogonal pair or drop "orthogonal cap" |
| 4 | L3985 | fixing m | add `affineReflect m P m = m` (`hb1.2.2.1`) |
| 5 | L4111 | `loheRHS` identification | add `∀ t, IsConstrainedGradientFor … q_err t → -t = loheRHS q_err (…)` (`hc2.2.2.2.1`) |

### P2

1. **R2-P2-1 · Thm 5: undisclosed target bias.**
   - For α ≠ 0 (with 0 < c < 1), `z_pos` is **not** a constrained critical point of `E_contrast`:
     - descent force at `z_pos` = −αc(z_err − c·z_pos) ≠ 0;
     - f′_α(arccos c) = −αcs < 0.
   - The spherical minimiser is the top eigenvector of `J_contrast`, not `z_pos`. For Ex 5 (c = 3/5, α = 1) it is (3, −1)/√10, 18.4° beyond `z_pos`, with E = −2/5 < E(z_pos) = −8/25.
   - The interior-acceleration conjunct stops at `arccos c` (L3476), and "basin gap" wording treats `z_pos` as the basin.
   - Fix: add a SCOPE sentence (L216–229), and optionally the conjunct `HasDerivAt f (−α*c*s) (arccos c)`.
2. **R2-P2-2 · Thm 5: "accelerates descent" presupposes `f′₀(θ) < 0` on (0, arccos c), which isn't stated.** It is true, since f′₀ = −½ sin 2(φ−θ). The header's "in particular < 0 whenever c² < α" (L169–170) is also not a conjunct.
   - Fix: add `f'_0 θ < 0` to L3476–3477, and `c^2 < α → 2c^2 − 1 − α < 0`.
3. **R2-P2-3 · Thm 3: the theorem docstring (L2108–2127) does not mention (b2).** It still labels (b1) as "(b)". The header and title were updated.
   - Fix: add a "(b2)" bullet. Optionally add the inner split `innerSlot h_L = contractiveSignal … + contractiveInterference …` to (b2) (L2190–2192) so the header's "satisfies the exact Part (a) laws" (L105–106) is self-contained.
4. **R2-P2-4 · Thm 4: the "constructively breaking the (1 − 1/k) floor to 0" title (L4264) and docstring item 2 (L2574–2578) omit that (b2) uses k per-pair-midpoint affine maps.** The floor is for one origin-anchored map. A single global map cures all k pairs only when the midpoints coincide (as in Ex 4). The header L139–141 does disclose this.
   - Fix: add "each localized at its pair midpoint m_i" to the title and docstring.
5. **R2-P2-5 · Minor docstring precision.**
   - Ex 5: "doubled" gap. Export `hamp.1` and `posOnly gap = 8/25`.
   - Ex 4: "+4 each". Add pair 1.
   - `sphereMidpoint_props` hypothesis `0 < c` can be weakened to `−1 < c` (optional).

---

## 6. Final Sign-Off

**REMEDIATE (0 P0, 2 P1, 5 P2).**

Soundness, axioms, build, registry/GenViews (by proxy), views and the formal map are all clean at 2566 nodes. The original R1 P1-1 and P1-2 defects and all nine R1 P2s are resolved, and P1-2's like-for-like recurrence is real and not vacuous.

For PASS:
1. Fix R2-P1-A: add the sharp midpoint iff and reattribute the cure in the title, header and docstring.
2. Fix R2-P1-B: add 5 one-line example conjuncts or trim the docstrings.
3. Re-run `lake build`, `#print axioms`, `lake env lean --run Tools/GenViews.lean` plus `git diff --exit-code generated/`, `foundationctl check --strict`, `render --check`, and `build_formal_declaration_map.py --check`.

The P2s are non-blocking. R2-P2-1 (target bias) is the most substantive scientifically and should at least get a SCOPE sentence.

## Next step once out of plan mode
Overwrite `docs/OPUS_AUDIT_WAVE14_CONTINUOUS_CURVE_FIBER_R2_2026-11-30.md` (it now holds only a stray CLI warning line) with this report.
