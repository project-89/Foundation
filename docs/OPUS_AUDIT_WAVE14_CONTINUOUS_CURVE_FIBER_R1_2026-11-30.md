# Wave 14 Audit R1: `ContinuousCurveFiberSymbolicTransport.lean` (6b79db949 / 6fa43f922)

## Verdict: **REMEDIATE (0 P0, 3 P1, 9 P2)**

The Lean is sound; nothing needs fixing at the soundness level. The three P1s are about what the titles and docstrings claim, and about one comparison that isn't like-for-like:

- **Soundness:** no `sorry`, `admit`, custom `axiom`, `native_decide` or `implemented_by`.
- **Vacuity:** every theorem's hypotheses can be met, shown either by a NonVacuity example or by a constructive part of the theorem itself.
- **Definitions:** none assume their conclusion circularly, and I found no sign or normalization bugs.
- **Hand-checked values:** `dEff = 40/13`; the Sherman–Morrison scores `1/(ε₀+T)` and `1/(ε₀+T) + T(1−c²)/(ε₀(ε₀+T))`; `γ(arccos c) = z_pos`; the descent alignment `c·s`; `f''(0) = 2c²−1−α`; the transverse energy `((α−c²)/2)cos²θ`; and the Householder identity.
- **Registration:** `Foundation.lean` and `registry.yaml` are clean (5 entries, flags match the in-file NodeMeta).

---

## P0: Critical / Soundness / Vacuity / False Claim
None.

## P1: Major

**P1-1 · Theorem 5: the positive-only "trap" claim is contradicted by the module's own theorem, and first-order descent is credited to the wrong term.**
- **Positive-only training does not get stuck at `z_err`.** With α = 0, `contrastiveEnergy` is exactly `posOnlyEnergy`. Plugging α = 0 into `contrastive_trajectory_basin_separation.2.1` therefore proves that the positive-only energy *strictly decreases* along the geodesic leaving `z_err` toward `z_pos`: `f'(0) = −c√(1−c²) < 0`. So when 0 < c < 1, `z_err` is not a critical point and the flow leaves it. Part (a) only proves transverse stability (`g''(0) = +c²`).
- **The first-order descent is the same for every α.** Both `f'(0)` (line 2971) and the descent-force alignment `c·s` (line 2964) don't depend on α, because `z_err · v_perp = 0` cancels the contrastive term.
- **The wording claims otherwise.** The NodeMeta title (line 3579) says "positive-only coupling **traps** z_err" and "contrastive coupling … **drives** strict first-order geodesic descent". The header (lines 130–145) and the theorem docstring repeat this.
- **What actually depends on α:** the energy gap, the sign of E(z_err), the transverse curvature `c²−α`, the global transverse-repeller iff, and the geodesic curvature `2c²−1−α`.
- **Gap against the motivating failure mode:** as formalized, positive-only training has no obstruction at `z_err`.

**P1-2 · Theorem 3: the obstruction in (a) and the cure in (b) use different dynamics.**
- Part (a) studies `h_{t+1} = α R_t h_t + u_t` with contraction α < 1 and interference `‖u_t‖ ≤ M`.
- Part (b) (lines 2071–2105) has no contraction and no interference term. `innerSlotLift Q = blockDiagMat 1 Q` (line 1732), so zero outer attenuation follows directly from the identity outer block.
- No statement shows that slot factoring protects the outer slot *when α < 1 and interference are present*, yet that is the cure the title and header claim.

**P1-3 · All five NonVacuity docstrings claim results their examples don't check.**

| Example | Claimed in the docstring but not in the example's statement |
|---|---|
| Thm 1 | `dEff < 25/8`; "`dTotal = dEff = 2`" (only `dTotal = dEff` is proved) |
| Thm 2 | unit norm on the arc; normalized deflection `1/√2`; the entire SO(3) `√2` fiber-lift separation bullet |
| Thm 3 | "inner slot evolves isometrically"; the docstring's word is `[false, true]` but the code uses `[true, false]` |
| Thm 4 | "+4 each / +8 ensemble" (only strict `<` is proved); the 1/4-of-1/2 Bessel ceiling (part a3 is never used) |
| Thm 5 | doubled gap `16/25`; slope `−12/25`; curvature `−32/25`; transverse curvature `−16/25` |

The numbers are correct by hand, but the docstrings present them as kernel-checked.

## P2: Minor / Polish

1. **Thm 2, zero bleed:** `liftedBundleTraj` (lines 978–986) defines the base as `emaBaseCurve` regardless of the fiber, so "zero bleed" holds by definition. SCOPE should say so.
2. **Thm 2, "sharp antipodal-avoidance boundary"** (line 44) and the SCOPE claim (lines 169–170) have no Lean witness. At `b₀ = −u`, `λ = 1/2`, `t = 1`, `emaRaw` is 0, so a one-line example would cover it.
3. **Thm 2 title:** the normalized deflection is `(1−lam)√(1−c²)/‖b_raw‖`, not `(1−lam)√(1−c²)`.
4. **Thm 3 `.rooted` flag: honest but thin.** It matches the Wave 13 precedent and SCOPE discloses it, so it's acceptable.
   - The MotherPrimitive part is just `−⟨p, M v⟩` (via the existing bilinear identity) combined with outer-slot invariance.
   - The GenViews gate passes only because `procrustesBondCoupling : Coupling (Fin 2)` reaches the `Coupling` primitive. `motherEnergy` itself is not on the gate's list of spine-rooted objects.
   - Parts (a) and (c) are pure mathematics.
5. **Thm 5's two rootings differ in weight.**
   - The BridgeLohe one is substantive: a unique S³ constrained gradient equal to `−loheRHS`.
   - The motherEnergy one (c1) is a pure polarization identity that holds for any `z`. It also passes a non-orthogonal `J_contrast` into `procrustesConn`, whose embedding is documented as unitary.
6. **Thm 3(c) SCOPE** says both Q and Qhat must be orthogonal, "shown sharp" by the `(1+ε)•1` example. That example has Q = 1, so it only shows Qhat must be orthogonal. Nothing shows the linear `Kε` growth is actually reached.
7. **Thm 3 title:** "exact finite depth horizon L_max" overstates it, since L_max is only shown to exist and isn't the minimum. Header (a) also leaves out the preconditions `0 < M` and `0 < ‖h₀‖`.
8. **Thm 4:** the corollaries that make the "obstruction" headline explicit are missing. The comment at line 2496 ("breaking the 1/k ceiling") doesn't match what part (b2) states. Each missing corollary is one line from (a1)–(a3):
   - an exact swap forces `m·q = 0`;
   - the ensemble residual is at least `(1−1/k)` times the original error;
   - the ceiling is reached at `q = d₁/√s`.
9. **Thm 5 side claims:**
   - The header's "Goldilocks window is nonempty and contains α = 1" is not a Lean conjunct.
   - The title states the curvature `2c²−1−α` as negative without condition; it is negative only when `α > 2c²−1`.
   - Thm 1 doesn't state `fiberMultiplier ≤ n` (optional).

---

## Scorecard

| | Definitions | Statement strength | Non-vacuity | Root flag | Scope/title honesty |
|---|---|---|---|---|---|
| **T1** `.mathematics` | ✅ | ✅ Strong: full inequality chain, 5 iff characterizations, general Pythagorean truncation, m→∞ divergence | ✅ (P1-3 docstring) | ✅ | ✅ |
| **T2** `.mathematics` | ⚠️ zero bleed by definition (P2-1) | ✅ (a), (b) strong; (c2) is a real SO(D_f) witness | ✅ (P1-3) | ✅ | ⚠️ P2-2, P2-3 |
| **T3** `.rooted` | ✅ | ⚠️ (b) is not tested under (a)'s dynamics (**P1-2**) | ✅ | ⚠️ thin but matches precedent | ⚠️ P2-6, P2-7 |
| **T4** `.mathematics` | ✅ | ✅ (corollaries implicit, P2-8) | ✅ (a3 not exercised) | ✅ | ✅ |
| **T5** `.rooted` | ✅ | ✅ math correct; ❌ "trap" narrative (**P1-1**) | ✅ | ✅ BridgeLohe substantive | ❌ P1-1 |

## Remediation checklist (needed for PASS)

1. **[P1-1]** Reword Thm 5(a) in the title, header and docstring. Say that `z_err` is a transverse attractor but not a critical point: positive-only descent leaves it toward `z_pos` at rate `c√(1−c²)`. Remove the claim that the contrastive term drives first-order descent.
2. **[P1-1]** Add a Lean statement that the descent alignment at `z_err` doesn't depend on α, and/or prove the α = 0 case explicitly.
3. **[P1-1, optional]** Either formalize a real positive-only obstruction, or state in SCOPE that (a) shows no dynamical trap.
4. **[P1-2]** Add a part (b′) to Thm 3 that uses the same dynamics as (a):
   - recurrence: `h_{t+1} = blockDiagMat 1 (α•R_t) *ᵥ h_t + concatVec 0 u_t`;
   - prove `outerSlot h_L = outerSlot h₀` for every L;
   - prove the inner slot satisfies the (a) bounds;
   - point the title and header to (b′) as the cure.
5. **[P1-3]** For each of the five examples, either add the claimed facts to the statement or trim the docstring. Priorities are Thm 2's `√2` separation, Thm 4's a3 ceiling, and Thm 5's curvature values. Also change `[false, true]` to `[true, false]`.
6. Then re-run the full gate suite: `lake build`, `#print axioms` for all five theorems, `GenViews`, `foundationctl check --strict`, `render --check`, and `build_formal_declaration_map.py --check`.

The P2 items aren't blocking. Most are docstring or SCOPE edits; P2-2 and P2-8 are one-line lemmas or examples.

---

This session was read-only (plan mode), so I didn't write the untracked, empty `docs/OPUS_AUDIT_WAVE14_CONTINUOUS_CURVE_FIBER_R1_2026-11-30.md`. The report is saved in the plan file `~/.claude/plans/you-are-an-adversarial-declarative-sparkle-of-5e4ac863-b826-4430-b488-b4df9e9540ca.md`, ready to copy there.
