# THE NETWORK COMPOSITION THEOREM — GT's six-step minimum honest closure (2026-07-22)

**File:** `Foundation/Rung0_Substrate/NetworkComposition.lean` ·
**Branch:** `lean/network-composition-v2-2026-07-22` (worktree `wt-network-comp`, descendant of
`lean/network-composition-2026-07-22` @ `d52c4ee`, itself off the true-merged
`lean/nonabelian-repaired-2026-07-22` @ `7098943`).
**Build:** `lake build` GREEN (8509 jobs, warm-cache replay). **Zero sorries** in the node file
(the word appears once, in prose). **Axioms:** every one of the 20 declarations reduces to the
blessed three `[propext, Classical.choice, Quot.sound]` (table below).

GT certified the three local repairs (genuine-SU(2) transport, non-circular Lohe RHS, load-bearing
`hf`) but found the COMPOSITION GAP: the closure theorems quantified over ARBITRARY `z, g, t` — no
`motherEnergy`, no `K`, no connection `R`, no neighbors, no network sum. The `-2026-07-22` node
attached the tendons to the mother energy; **this `v2` descendant applies GT's two narrow hard stops
to that node** (§SIGN and §DOMAIN below).

---

## SIGN + DOMAIN repair (this v2 descendant, GT's two hard stops)

**SIGN (hard stop 1) — the ODE-RHS label pointed uphill; relabeled to the descent VELOCITY.**
The `-2026-07-22` node defined `networkLoheRHS := −(q_i·su2Proj(star q_i·Drive)) = −P(Drive)` and
proved `t = 2•networkLoheRHS` for the constrained gradient `t`. But the proved gradient is
`t = −2P(Drive)`, so the DESCENT direction is `q̇_i = −t = +2P(Drive)` — i.e. the object *named*
`networkLoheRHS` (an ODE right-hand side) equalled the *scaled gradient* and pointed UPHILL. GT's
two-site check (q₁=1, q₂=i) exhibits it. **Repair:** drop the leading minus and name the positive
projected-drive field,

  `networkLoheVelocity K r q i := q i * su2Proj (star (q i) * quatDrive K r q i)`   ( = `+P(Drive)` ),

with the physical headline stated as `−t = 2 • networkLoheVelocity` (`network_composition_descent`),
and the gradient headline correspondingly `t = −2 • networkLoheVelocity` (`network_composition`).
`loheRHS = −networkLoheVelocity` (`loheRHS_quatDrive_eq_neg_velocity`, rfl). Nothing internal
changed — the *identities* were always correct; only the physical label/sign is fixed so that the
named field points in the direction descent moves. The actual ordered-double-sum flow carries the
derived factor two shown in the headline.

*Two-site downhill check (verifying the fix).* Sites `{1,2}`, `q₁=1`, `q₂=i`, `K₁₁=K₂₂=0`,
`K₁₂=K₂₁=1`, `r≡1`
(reciprocal: `star 1 = 1`). Then `quatDrive₁ = i`, `networkLoheVelocity₁ = su2Proj(i) = i`, so
`q̇₁ = 2i` rotates `q₁=1` TOWARD `q₂=i`, RAISING the alignment `⟪q₁,q₂⟫` from 0 and LOWERING
`quatEnergy = −2⟪q₁,q₂⟫` — genuinely downhill. The old `networkLoheRHS₁ = −i` moved `q₁` toward `−i`,
away from `q₂`: uphill. (Recorded as a comment on the `networkLoheVelocity` def.)

**DOMAIN (hard stop 2) — the tangent theorem had no unit premise and no group conclusion.**
`networkLoheRHS_tangent_certified` concluded only `∈ su2TangentAt (toMatrixℂ q_i)`, a custom set that
`q_i = 0` satisfies (`toMatrixℂ 0 = 0 = 0·X`) without `toMatrixℂ q_i` being special-unitary — no unit
hypothesis, no group-membership conclusion. **Repair:** a genuine **SU(2)^N corollary**
`network_su2N_certified` whose hypotheses are ALL states unit (`∀ j, ‖q j‖ = 1`) AND all connection
elements unit (`∀ a b, ‖r a b‖ = 1`), and whose conclusion is a triple: the transported configuration
lives in `SU(2)^N`, the transported connection lives in `SU(2)^{N×N}`, and each site velocity is in
the tangent space at that site's SU(2) point. The single-site both-membership form
`networkLoheVelocity_su2_certified` (hyp `‖q_i‖=1`) returns state-membership AND tangency together —
NOT satisfiable at `0`, since `0 ∉ specialUnitaryGroup`. Both unit hypotheses are LOAD-BEARING (`hq`
drives the state memberships, `hr` the connection memberships) via
`normSq_one_of_norm_one → toMatrixℂ_mem_specialUnitaryGroup`; the bare
`networkLoheVelocity_tangent_certified` is kept as an (honestly unconditional) building block.

---

## 0. The paper derivation (done before elaboration)

### Sitewise derivative of the actual in-kernel double sum

`motherEnergy K R U = − ∑_i ∑_j K_ij · Re Tr(U_iᴴ R_ij U_j)` — FULL ordered double sum,
self-terms included (read off `MotherPrimitive.lean:71-73`). Perturb site `i`: `U_i → U_i + Δ`.
Summands containing `U_i`:

| family | summand | contribution to the linear term |
|---|---|---|
| outgoing `(i,k)`, `k≠i` | `−K_ik Re Tr((U_i+Δ)ᴴ R_ik U_k)` | `−K_ik ⟪R_ik U_k, Δ⟫_F` |
| incoming `(j,i)`, `j≠i` | `−K_ji Re Tr(U_jᴴ R_ji (U_i+Δ))` | `−K_ji ⟪R_jiᴴ U_j, Δ⟫_F` |
| self `(i,i)` (counted ONCE, quadratic) | `−K_ii Re Tr((U_i+Δ)ᴴ R_ii (U_i+Δ))` | `−K_ii ⟪R_ii U_i + R_iiᴴ U_i, Δ⟫_F` **+ exact remainder** `−K_ii Re Tr(Δᴴ R_ii Δ)` |

Total linear coefficient = `∑_k K_ik R_ik U_k + ∑_j K_ji R_jiᴴ U_j` (both FULL sums — the
self-term's two slots are exactly its membership in both families). Under **symmetric K**
(`K_ji = K_ij`) and **reciprocal R** (`R_ji = R_ijᴴ ⇒ R_jiᴴ = R_ij`) the two sums COINCIDE:

> **∇_{U_i} H = −2 ∑_j K_ij R_ij U_j = −2 · motherDrive_i(U).**

The factor **2 is derived, not assumed**: the ordered double sum counts each undirected bond twice
and the sitewise derivative collects the incoming AND outgoing copy. (Had the kernel summed
unordered pairs once, the coefficient would be 1 — it doesn't; it sums ordered pairs, so it is 2.)

### The pull-back, and where every factor of two lives

`toMatrixℂ` is conformal with factor 2 (`frobReInner_toMatrixℂ`, `⟪φp,φq⟫_F = 2⟪p,q⟫_ℍ`), so
bond-by-bond the pulled-back energy is `H(φ∘q) = 2·quatEnergy K r q`. Duality: for any pullback
`f_ℍ = f_F ∘ φ`, `∇^ℍ f_ℍ = 2·φ⁻¹(∇^F f_F)`. For the pair (quatEnergy, motherEnergy) the
**energy ×2 and metric ×2 cancel exactly**: `φ(∇^ℍ_{q_i} quatEnergy) = ∇^F_{U_i} motherEnergy`
(`sitewise_gradient_transport`). Same flow, same clock — no time rescaling. Ledger of the twos:

| factor | origin | where it appears |
|---|---|---|
| 2 (network) | ordered double sum counts each bond twice | `t = −2 • networkLoheVelocity` (`network_composition`); descent `−t = 2 • networkLoheVelocity` |
| 2 (conformal) | `Tr I₂` in `frobReInner_toMatrixℂ` | cancels in `sitewise_gradient_transport`; SURVIVES only when the Frobenius-side energy is read in the quaternion metric |
| 4 = 2×2 | both at once | `t = −4 • networkLoheVelocity` (`network_composition_mother`); descent `−t = 4 • networkLoheVelocity` |

Sign bookkeeping (v2): the energy's own leading minus lives inside the gradient (`= −2·Drive`), so
the constrained gradient is `t = −2 • networkLoheVelocity` (`networkLoheVelocity = +P(Drive)`), and
the DESCENT (synchronizing) flow is `q̇_i = −t = +2 • networkLoheVelocity_i` — the Lohe velocity at
effective coupling `2K`, pointing downhill (§SIGN two-site check).

---

## 1. The six steps — status

**Step 1 — sitewise derivative of motherEnergy: CLOSED.**
- `motherEnergy_update_expansion` (matrix substrate, the ACTUAL in-kernel energy): exact
  first-variation identity
  `H(U + Δ·e_i) = H(U) − ⟪2 • motherDrive K R U i, Δ⟫_F − K_ii·⟪Δ, R_ii Δ⟫_F`
  under `hK : ∀ j, K i j = K j i` and `hR : ∀ j, R j i = (R i j)ᴴ` — factor 2 derived, self-term
  handled, exact quadratic remainder, pure trace algebra (zero topology, hence independent of the
  absent Frobenius `InnerProductSpace` instance).
- `hasGradientAt_quatEnergy_update` (quaternion substrate): a bona fide Mathlib
  `HasGradientAt (fun z => quatEnergy K r (Function.update q i z)) ((-(2:ℝ)) • quatDrive K r q i) (q i)`
  — remainder `O(‖h‖²) = o(‖h‖)` proven (`isBigO_of_le'` + little-o of `‖h‖²`).
- Honest note: on the MATRIX substrate the derivative is the exact-polynomial form, not a
  `HasGradientAt` — that is the one standing (pre-existing, named) obstruction: Mathlib has no
  `InnerProductSpace ℝ (Matrix (Fin d) (Fin d) ℂ)` with the Frobenius norm at this pin (default
  matrix norm = entrywise sup). Nothing new deferred by this node.

**Step 2 — pull through the quaternion–SU(2) equivalence: CLOSED.**
`motherEnergy_toMatrixℂ : motherEnergy K (toMatrixℂ∘r) (toMatrixℂ∘q) = 2 * quatEnergy K r q`
(bond-by-bond via `frobReInner_toMatrixℂ`; the pulled-back energy stated exactly) and
`motherDrive_toMatrixℂ : motherDrive (on the transported config) = toMatrixℂ (quatDrive)`.

**Step 3 — network Lohe VELOCITY in explicit K, r, q: CLOSED (v2 sign-repaired).**
`networkLoheVelocity K r q i := q_i · su2Proj( star q_i · ∑_j K_ij • (r_ij·q_j) )` ( = `+P(Drive)`,
the descent velocity `q̇_i`) — GT's exact prescription: the repaired independent (group + 𝔰𝔲(2))
form with the REAL network drive; no `tangentProj` token, no arbitrary `g`.
`loheRHS_quatDrive_eq_neg_velocity` records `loheRHS (q_i) (quatDrive) = −networkLoheVelocity` (rfl —
the content is in steps 1/5).

**Step 4 — metric normalization: CLOSED (resolved: the two ×2's cancel; no time rescaling).**
`sitewise_gradient_transport : toMatrixℂ((-(2:ℝ)) • quatDrive) = (-(2:ℝ)) • motherDrive` on the
transported configuration. In which metric is the flow the gradient flow: the flow is
simultaneously the Frobenius-metric gradient flow of `motherEnergy` AND the quaternion-metric
gradient flow of `quatEnergy`, with the SAME time parametrization — because pull-back doubles the
energy exactly as `toMatrixℂ` doubles the metric. The conformal ×2 survives only in the crossed
reading (Frobenius-side energy, quaternion metric): that is the explicit `4` of step 5′.

**Step 5 — THE COMPOSITION THEOREM: CLOSED.** Two forms, both consuming the sitewise gradient
(step 1), the transport (step 2), the metric resolution (step 4), the repaired
`loheRHS_eq_neg_tangentProj` instantiated at the network drive, the sphere-gradient uniqueness,
and the hf-load-bearing `IsConstrainedGradientFor` **with the actual energy function**:

```lean
theorem network_composition …
    (hK : ∀ j, K i j = K j i) (hr : ∀ j, r j i = star (r i j)) (hz : ‖q i‖ = 1)
    (ht : InnerProductSpace.IsConstrainedGradientFor
      (fun z => quatEnergy K r (Function.update q i z)) (q i) t) :
    t = (-(2:ℝ)) • networkLoheVelocity K r q i          -- descent: −t = 2 • networkLoheVelocity

theorem network_composition_mother …
    (ht : InnerProductSpace.IsConstrainedGradientFor
      (fun z => motherEnergy K (fun a b => Quaternion.toMatrixℂ (r a b))
        (fun j => Quaternion.toMatrixℂ (Function.update q i z j))) (q i) t) :
    t = (-(4:ℝ)) • networkLoheVelocity K r q i          -- descent: −t = 4 • networkLoheVelocity
```

The physical descent forms `network_composition_descent : −t = 2 • networkLoheVelocity K r q i` and
`network_composition_mother_descent : −t = 4 • networkLoheVelocity K r q i` state the flow directly.

Every hypothesis load-bearing: `hK`/`hr` merge the incoming/outgoing sums (drop either and the
gradient is not `−2·Drive`); `hz` feeds both the sphere-gradient uniqueness and the non-circular
`loheRHS` identity; `ht` is the constrained gradient OF THE ENERGY (its `fderiv` is consumed via
`hf.hasFDerivAt.fderiv` inside `isConstrainedGradientFor_eq_smul_loheRHS`).

**Step 6 — SU(2) membership + tangent certification: CLOSED.**
`su2TangentAt U := {A | ∃ X, Xᴴ = −X ∧ Tr X = 0 ∧ A = U·X}` (the `su(2)`-translate).
- `su2_membership_tangent_certified (hz : ⟪z,z⟫ = 1) (g)` — the TYPE certifies
  `toMatrixℂ z ∈ Matrix.specialUnitaryGroup (Fin 2) ℂ` **and**
  `toMatrixℂ (tangentProj z g) ∈ su2TangentAt (toMatrixℂ z)` (upgrading `toMatrixℂ_tangentProj`,
  whose type mentioned neither — GT's finding).
- `networkLoheVelocity_tangent_certified` — the network field has the algebraic `U·𝔰𝔲(2)` carrier
  form. This is unconditional and therefore is not, alone, a genuine SU(2)-tangent certificate;
  group membership is supplied by the conjunctions below.
- **`networkLoheVelocity_su2_certified (hq : ‖q_i‖ = 1)`** — BOTH memberships:
  `toMatrixℂ q_i ∈ specialUnitaryGroup (Fin 2) ℂ` AND velocity `∈ su2TangentAt (toMatrixℂ q_i)`; not
  satisfiable at `q_i = 0` (§DOMAIN).
- **`network_su2N_certified (hq : ∀ j, ‖q j‖ = 1) (hr : ∀ a b, ‖r a b‖ = 1)`** — the SU(2)^N
  corollary: `∀ j, toMatrixℂ(q j) ∈ SU(2)` AND `∀ a b, toMatrixℂ(r a b) ∈ SU(2)` AND
  `∀ i, toMatrixℂ(networkLoheVelocity_i) ∈ su2TangentAt(toMatrixℂ q_i)`. Both unit hyps load-bearing.
- `su2TangentAt_right_form` — the skew-Hermitian-TIMES-U characterization (`A = Y·U`,
  `Y = U X Uᴴ`), so both standard forms of `T_U SU(2)` are covered.
- Via `tangentProj_eq_mul_su2Proj`: the projected vector IS group-times-`su2Proj` (rearranged
  non-circular core identity), which is what makes the certification structural, not accidental.

**DEFERRED (unchanged, pre-existing, precisely named):** the Frobenius
`InnerProductSpace ℝ (Matrix (Fin d) (Fin d) ℂ)` instance absent from Mathlib at this pin. Its
only remaining consequence after this node: the matrix-substrate sitewise derivative is delivered
as the exact first-variation identity rather than a `HasGradientAt`, and the constrained-gradient
reading on the raw matrix sphere is reached through the (fully closed) quaternion route. **This
node defers nothing new.**

---

## 2. Grep-test evidence (the composition theorem is ABOUT the energy)

```
$ grep -n "motherEnergy\|quatEnergy\|K \|r \|Function.update" ← statement of network_composition_mother
    (ht : InnerProductSpace.IsConstrainedGradientFor
      (fun z => motherEnergy K (fun a b => Quaternion.toMatrixℂ (r a b))
        (fun j => Quaternion.toMatrixℂ (Function.update q i z j))) (q i) t) :
    t = (-(4:ℝ)) • networkLoheVelocity K r q i
```
`motherEnergy` ✓ (the actual in-kernel def), `K` ✓ (coupling matrix, with the symmetry hypothesis
`hK` consumed in the factor-2 derivation), `r` ✓ (the connection, reciprocity `hr` consumed),
neighboring states + network sum ✓ (`networkLoheVelocity` unfolds to
`q_i·su2Proj(star q_i · ∑_j K_ij • (r_ij·q_j))`). No arbitrary `g`; no single bond standing in
for the network; the single-bond `bondReTr_gradient = R·V` appears nowhere in the statement — the
drive is the proven sitewise sum.

## 3. Axiom table

All 21 declarations of the node: `[propext, Classical.choice, Quot.sound]` (verified with
`#print axioms`, no `sorryAx`): `quat_re_mul_comm`, `real_inner_quaternion_mul_left`,
`motherEnergy_update_expansion`, `motherEnergy_toMatrixℂ`, `motherDrive_toMatrixℂ`,
`quatEnergy_update_expansion`, `hasGradientAt_quatEnergy_update`, `loheRHS_quatDrive_eq_neg_velocity`,
`sitewise_gradient_transport`, `isConstrainedGradientFor_eq_smul_loheRHS`,
`network_composition`, `network_composition_descent`, `network_composition_mother`,
`network_composition_mother_descent`, `tangentProj_eq_mul_su2Proj`,
`su2_membership_tangent_certified`, `normSq_one_of_norm_one`,
`networkLoheVelocity_tangent_certified`, `networkLoheVelocity_su2_certified`,
`network_su2N_certified`, `su2TangentAt_right_form`.

(The v2 sign/domain-repaired or new declarations — `network_composition`,
`network_composition_descent`, `network_composition_mother`, `network_composition_mother_descent`,
`networkLoheVelocity_tangent_certified`, `networkLoheVelocity_su2_certified`,
`network_su2N_certified`, `normSq_one_of_norm_one`, `loheRHS_quatDrive_eq_neg_velocity` — were each
`#print axioms`-verified to the blessed three; recorded 2026-07-22 v2.)

## 4. Ledger repairs (GT's narrow list, done on this branch)

1. `docs/NONABELIAN_REPAIRED_2026-07-22.md` — stale `**HEAD:** d520bfc` corrected to `7098943`
   (the ledger commit; `d520bfc` is its content parent, both verified ancestors).
2. Same doc — the FALSE sentence claiming `specialUnitaryGroup` occurs in
   `toMatrixℂ_tangentProj`'s statement "via `frobTangentProj`" replaced with the honest statement
   (type mentions neither group nor tangency) + pointer to the step-6 certification that now
   supplies both.
3. `docs/BRIDGE_LOHE_2026-07-21.md` — all "copied in" custody language replaced with the
   true-merge ancestry facts (every consumed file is a genuine merge ancestor on
   `lean/nonabelian-repaired-2026-07-22`).

## 5. Bottom line

With this node the non-abelian rooting chain is, for the first time, END-TO-END about the energy:
in-kernel `motherEnergy` → derived sitewise factor-2 network gradient → conformal-2-resolved
transport through genuine `SU(2)` → independently-specified network Lohe VELOCITY → uniqueness-closed
constrained-gradient identity `t = −2•velocity` (resp. `−4•velocity`), physical descent flow
`q̇ = −t = 2•velocity` (resp. `4•velocity`) pointing downhill, with the velocity certified in
`T_U SU(2)` and — under unit states+connections — the whole configuration/connection certified in
genuine `SU(2)^N` (v2). The single standing deferral is the pre-existing missing Mathlib Frobenius
`InnerProductSpace` instance; it gates only the redundant raw-matrix restatement.
