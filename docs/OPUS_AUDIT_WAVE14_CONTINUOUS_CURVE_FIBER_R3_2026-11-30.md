# Wave 14 Audit R3: `ContinuousCurveFiberSymbolicTransport.lean` (HEAD f32fbbf64; remediation f0e86c0b0)

## Verdict: **PASS (0 P0, 0 P1, 3 P2)**

Every gate passes at 2566 nodes. Both R2 P1s and all five R2 P2s are fixed in the proved types, not only in the docstrings. The three remaining P2s are wording issues and don't block sign-off:
- **R3-P2-1:** the header and SCOPE say the target bias points "past `z_pos`". That direction is wrong when α < 0.
- **R3-P2-2:** Ex 3 calls `Q_rot` a "rotation", but `det Q_rot = 1` is not in the example type.
- **R3-P2-3:** the `f'_0(θ) < 0` conjunct sits behind a `0 < α` hypothesis it doesn't need.

The session was read-only. Nothing in the tree was changed.

---

## 1. Verification Status

| Gate | Result | Evidence |
|---|---|---|
| `sorry` / `admit` / custom `axiom` / `native_decide` / `implemented_by` / `unsafe` | ✅ 0 | The only grep hit is the docstring at L11 ("zero `sorry`") |
| `#print axioms` (all 5 theorems) | ✅ `[propext, Classical.choice, Quot.sound]` for each | `lake env lean --stdin` |
| Build | ✅ | `lake build --no-build Foundation`: "All targets up-to-date (8958 jobs)". The olean traces match the current source, so all 5 theorems and all 5 examples compile. |
| `registry.yaml` | ✅ | 2566 `- decl:` entries. A Python comparison shows all 5 in-file NodeMeta entries match the registry exactly (title, kind, root), each with `axiom_basis: [propext, Classical.choice, Quot.sound]` and `sorry: false`. `generated/` is git-clean against HEAD. |
| `./foundationctl check --strict` | ✅ | `PROGRAM CHECK PASS: 31 claims, 21 packets, 2542 events, 18 organs, 2566 Lean nodes` |
| `./foundationctl render --check` | ✅ | `PROGRAM VIEWS CURRENT` |
| `build_formal_declaration_map.py --check` | ✅ | `FORMAL DECLARATION MAP CURRENT: 2566 declarations` |
| `Foundation.lean` import | ✅ | L444 |
| Registry diff in R2→R3 | ✅ | Only 2 title lines changed (Thm 4, Thm 5), and both match the in-file NodeMeta |

GenViews itself was not run, because it rewrites `registry.yaml` and this session was read-only. The registry match and clean `generated/` tree stand in for it.

---

## 2. R2 Finding Disposition

| ID | Status | Evidence (current line numbers) |
|---|---|---|
| **R2-P1-A**: Thm 5 credited the midpoint cure to contrastive α > 0 | **CLOSED** | See the breakdown below this table. |
| **R2-P1-B**: 5 NonVacuity docstring claims not in the example types | **CLOSED** | All 5 are now conjuncts: Ex 2 SO(3) (L3949); Ex 3 `euclidNorm = 1` (L4020) and `= 19/8` (L4034–4035), with an orthogonal (c1) pair added (L4030–4033); Ex 4 fixing `m` (L4155); Ex 5 `−t = loheRHS` (L4318–4319). The full line-by-line audit in §4 finds no hard gaps. |
| R2-P2-1: target bias | **CLOSED** | `f' (arccos c) = −α·c·s` (L3669). Ex 5 also proves `HasDerivAt (E₁∘γ) (−12/25) (arccos 3/5)` on the real composite. SCOPE L231–234 discloses it. (New direction nit: R3-P2-1.) |
| R2-P2-2: `f'_0 < 0`, and `c² < α → 2c²−1−α < 0` | **CLOSED** | L3667–3668 and L3672. (Guard nit: R3-P2-3.) |
| R2-P2-3: Thm 3 docstring (b2), inner split | **CLOSED** | (b2) bullet at L2132–2138. The split `innerSlot h_L = contractiveSignal … + contractiveInterference …` is now a conjunct (L2207). |
| R2-P2-4: Thm 4 k per-pair maps | **CLOSED** | Title (L4439), docstring (L2599–2600) and SCOPE (L220–222) say "k affine maps each localized at its pair midpoint m_i" |
| R2-P2-5: Ex 4 "+4 each", Ex 5 "doubled" | **CLOSED** | Ex 4 pair 0 and pair 1 are both `= 4` (L4141–4144). Ex 5 has positive-only gap `8/25` (L4274), contrastive gap `16/25` (L4282), and widening (L4283–4284). The optional weakening of the `0 < c` hypothesis was not done (harmless). |

**R2-P1-A in detail:**
- **Sharp iff thresholds (L3629–3632):**
  - `E(z_pos) < E(m) ↔ 0 < 1 + α(1+2c)`
  - `E(m) < E(z_err) ↔ 0 < α + 1 + 2c`
- **α = 0 already orders the midpoint (L3633–3634):** `E⁺(z_pos) < E⁺(m) < E⁺(z_err)`.
- **Contrastive α > 0 widens all three gaps against α = 0 (L3636–3642):** the total gap and both midpoint margins.
- **Labels are consistent:** α = 0 is "curated positive-only" and α = −1 is "uncurated both-positive". A grep finds no stray use of "positive-only" for α = −1. This holds across the header (L146–164), SCOPE (L225–228), docstring (L3542–3562), statement comments (L3584, 3599, 3628) and NodeMeta title (L4445).

---

## 3. Adversarial Audit of New R3 Code and Arithmetic

**Thm 5 (b): midpoint thresholds.** Checked by hand:
- E(m) − E(z_pos) = ((α−1)(1+c) + 2 − 2αc²)/4 = (1−c)(1+α(1+2c))/4 ✅ (L3725)
- E(z_err) − E(m) = (2α − 2c² − (α−1)(1+c))/4 = (1−c)(α+1+2c)/4 ✅ (L3728)
- The iffs are proved in both directions. (→) is `linarith` then `nlinarith` using 1−c > 0. (←) is `positivity`. Not vacuous, because the hypotheses 0 < c < 1 are satisfiable.

**α = 0 ordering.** E⁺(z_pos) = −½, E⁺(m) = −(1+c)/4, E⁺(z_err) = −c²/2.
- −½ < −(1+c)/4 holds because c < 1 ✅
- −(1+c)/4 < −c²/2 holds because (1−c)(1+2c) > 0 ✅
- α = 0 has the global minimiser ±z_pos, so saying it "already removes the hallucination" is sound.

**Widening.** The increases over α = 0 are α(1−c²)/2, α(1−c)(1+2c)/4 and α(1−c)/4. All are > 0 when α > 0 ✅ (L3769–3777).

**`contrastive_part_b_geodesic` (L3386–3538):**
- γ(arccos c) = c·z_err + s·(1/s)(z_pos − c·z_err) = z_pos ✅
- Force on z_err: −tangProj = c(z_pos − c·z_err), and its dot with v_perp is c·s for every β ✅
- Interior, for θ ∈ (0, φ) with φ = arccos c < π/2 (since c > 0, via `arccos_lt_arccos`):
  - f'_0 = −cos(φ−θ)·sin(φ−θ), and both factors are > 0 because φ−θ ∈ (0, π/2). So f'_0 < 0 ✅
  - f'_α − f'_0 = −α·cosθ·sinθ < 0 ✅
- Target: f'(φ) = −(c² + s²)(−cs + sc) − αcs = −αcs ✅. The `ring` step closes it because the second factor is identically 0.
- `c² < α → 2c² − 1 − α < 0`: since c² < 1, 2c² − 1 < c² < α ✅

**Ex 3 additions:**
- Q_rot − 1 = [[−1/25, −7/25], [7/25, −1/25]], so frobSq = (1 + 49 + 49 + 1)/625 = 4/25 and √ = 2/5 ✅
- Q_rotᵀQ_rot = 1 (576 + 49 = 625) ✅. det = 1 is true but not proved (R3-P2-2).
- Part (c1) is invoked through `.2.2.2.2.1`, which is the Frobenius form, with Qhat = Q_rot and Q = 1. That gives the ≤ 3/2 bound.
- (3/2)³ − 1 = 19/8 ✅

**Ex 5 values (c = 3/5, s = 4/5, α = 1):**

| Quantity | Value |
|---|---|
| E⁺(z_err) | −9/50 |
| Positive-only gap | 8/25 |
| Slope at 0 | −12/25 |
| Target slope | −1·(3/5)(4/5) = −12/25 |
| α = −1 midpoint drop | −(3/5)(2/5)/2 = −3/25 |
| E₁ at z_pos / z_err | ∓8/25 |
| Contrastive gap | 16/25 |
| Geodesic curvature | 18/25 − 2 = −32/25 |
| Transverse curvature | 9/25 − 1 = −16/25 |

All ✅.

**NodeMeta titles.** Thm 4 and Thm 5 match their statements. No overclaim: "(alpha > 0)" correctly scopes the widening and acceleration claims, and "already satisfied at alpha = 0" is proved.

No sign bugs, vacuous conjuncts or new soundness defects were found.

---

## 4. NonVacuity Docstring-vs-Type, Line by Line

| Ex | Docstring claim | In type? |
|---|---|---|
| 1 (L3859) | IsPosProb; `dEff = 40/13`; `< 25/8`; `dEff < dTotal`; `1 < M`; `M ≤ 10`; base `4/5`; fiber `1/5`; uniform `dEff = 2`, `dTotal = 2`, `dTotal = dEff`, `M = 1` | ✅ all literal (L3870–3881) |
| 1 | "`p_core = 2/5 > 1/40 = p_tail`" | setup prose (acceptable) |
| 2 (L3919) | unit norm at t = 1; `b₀·u < b₁·u`; antipodal `emaRaw … = 0`; raw deflection `1/2`; normalized `1/√2`; scores `1/5` and `1` | ✅ L3939–3948 |
| 2 | strict log jump; "`log(6/5) < log 2`" | ✅ L3946 (6/5 and 2 follow from the 1/5 and 1 conjuncts) |
| 2 | **SO(3)** | ✅ `∀ s, IsOrthogonal (Q s) ∧ (Q s).det = 1` (L3949), **newly closed** |
| 2 | separation `√2` | ✅ L3950–3952 |
| 3 (L3993) | signal `1/4`; interference `3/2` (`> 1/4` follows) | ✅ L4015–4016 |
| 3 | SO(3) rotations `gaugeRot12 3`, `gaugeRot01 3` | ✅ L4017 |
| 3 | outer slot preserved `![1,0]`; outer bond `−1` | ✅ L4018, L4021–4023 |
| 3 | inner slot isometric, **`euclidNorm = 1`** | ✅ L4019 and L4020, **newly closed** |
| 3 | (b2): outer stays `![1,0]`; bond `−1`; inner = `contractiveRecurrence` | ✅ L4024–4029 |
| 3 | `Q_rot` orthogonal; Frobenius step error `2/5` (`≤ 1/2` follows) | ✅ L4030–4031 |
| 3 | linear orthogonal cap `≤ 3/2` through (c1-Frobenius) | ✅ L4032–4033, proved via the Frobenius form, **newly closed** |
| 3 | blowup **`= 19/8`** `> 3/2` | ✅ L4034–4038, **newly closed** |
| 3 | "orthogonal **rotation** pair" | ⚠️ `IsOrthogonal` is proved; `det = 1` is not (R3-P2-2) |
| 4 (L4119) | `det = −1` | ✅ L4140 |
| 4 | **`+4` each** (both pairs); `+8` | ✅ L4141–4147, **newly closed** |
| 4 | ANY unit q: `≤ 1/4`, ratio `≤ 1/2`, residual `≥ 1` | ✅ L4148–4152 |
| 4 | attained `= 1/4` at `e_pol 0` | ✅ L4153 |
| 4 | "out of `1/2`", "Rank-2", shared midpoint | setup prose; the vectors are displayed and the swap conjuncts do not depend on these (acceptable) |
| 4 | IsOrthProjector; 4 swaps; ensemble residual 0 | ✅ L4154, L4156–4161 |
| 4 | **fixing `m`** | ✅ L4155, **newly closed** |
| 4 | neutral `m + 7·q_mid` preserved | ✅ L4162 |
| 5 (L4252) | `α = 1 ∈ (9/25, 25/9)`, c = 3/5, s = 4/5 | setup prose; follows from the displayed quaternions (acceptable) |
| 5 | α = 0: `E⁺(z_err) = −9/50` (`< 0` follows); slope `−12/25` | ✅ L4273, L4277 |
| 5 | positive-only gap `8/25` | ✅ L4274, **newly closed** |
| 5 | α = 0 midpoint ordering | ✅ L4275–4276 |
| 5 | α = −1: `−3/25` and strict | ✅ L4278–4279 |
| 5 | α = 1 Goldilocks: `−8/25 < 0 < 8/25` | ✅ L4280–4281, L4289–4290 |
| 5 | **doubled** gap `16/25 > 8/25` | ✅ 16/25 (L4282), 8/25 (L4274), strict widening (L4283–4284), **newly closed** |
| 5 | midpoint-margin amplification over α = 0 | ✅ L4285–4288 |
| 5 | endpoint slope `−12/25` at α = 1 | ✅ L4291–4292 |
| 5 | **target bias slope `−12/25` at `arccos(3/5)`** | ✅ L4293–4294, as `HasDerivAt` on the actual composite `E₁ ∘ γ`, **new** |
| 5 | interior `f'_1 < f'_0 < 0` on `(0, arccos 3/5)` | ✅ L4295–4302. These are bare trig formulas; Thm 5 ties them to `E∘γ`. Same standard accepted in R2. |
| 5 | geodesic curvature `−32/25`; transverse `−16/25` | ✅ L4303–4309 |
| 5 | strict global transverse repulsion | ✅ L4310–4312 |
| 5 | MotherPrimitive identity | ✅ L4313–4316 |
| 5 | `∃! t`; **`−t = loheRHS q (∇E)`**; coordinate match | ✅ L4317–4321, **`loheRHS` now included** |

**Result:** no hard gaps remain. The only soft item is the word "rotation" (R3-P2-2).

---

## 5. Remaining Findings

### P0
None.

### P1
None.

### P2 (non-blocking)

**R3-P2-1 · Target-bias direction is wrong for α < 0 (prose only, L174 and L233).**
- The header says "nonzero target bias **past z_pos** whenever α ≠ 0". SCOPE says the minimiser "shifts past z_pos away from z_err … whenever α ≠ 0".
- The proved slope is f'_α(arccos c) = −αcs.
  - For α > 0 the slope is negative, so the bias does point past z_pos. ✅
  - For α < 0 (allowed by the theorem, for example α ∈ (−1/(1+2c), 0)) the slope is positive, so the minimiser shifts back **toward** z_err.
- The "top eigenvector of `J_contrast`" claim is also unproved disclosure prose. That is fine as disclosure.
- The theorem docstring (L3572) and title don't state a direction, so they are correct.
- **Fix:** change "whenever α ≠ 0" to "past z_pos for α > 0, toward z_err for α < 0".

**R3-P2-2 · Ex 3 "orthogonal rotation pair": `Q_rot.det = 1` is not in the type (L4003).**
- The claim is true: det = (576 + 49)/625 = 1.
- Part (c1) only needs orthogonality, so nothing material depends on it.
- **Fix:** add the conjunct `Q_rot.det = 1` (`simp [Matrix.det_fin_two_of]; norm_num`), or change "rotation" to "orthogonal".

**R3-P2-3 · `f'_0(θ) < 0` sits behind an unnecessary `0 < α` hypothesis (L3667–3668, L3409–3410).**
- f'_0 does not depend on α, so the conjunct is correct but stronger than needed.
- A user can still get it at any α by instantiating the theorem at α = 1.
- **Optional fix:** split it into its own unguarded conjunct.

**Informational:** the `sphereMidpoint_props` hypothesis `0 < c` was not weakened to `−1 < c`. R2 marked this optional, and it is harmless.

---

## 6. Final Sign-Off

**PASS (0 P0, 0 P1, 3 P2).**
- The Lean is sound and uses only the standard axioms.
- Build, registry (2566 nodes, exact match), strict program check, view render and formal declaration map are all current.
- R2-P1-A is fixed. The sharp midpoint-ordering iff is proved, α = 0 is proved to order the midpoint already, contrastive α > 0 is proved to widen the total gap and both margins, and the α = 0 / α = −1 labels are consistent in every text location.
- R2-P1-B is fixed. All five R2 gaps are now literal conjuncts, and the full audit of Ex 1–5 found no new hard gaps.
- All five R2 P2s are fixed.

The three R3 P2s are wording-level and can be folded into a later wave. The untracked `docs/OPUS_AUDIT_WAVE14_CONTINUOUS_CURVE_FIBER_R3_2026-11-30.md` currently holds only a stray CLI sign-in warning (211 bytes). I didn't write to it because this session was read-only; paste this report into it to archive R3.
