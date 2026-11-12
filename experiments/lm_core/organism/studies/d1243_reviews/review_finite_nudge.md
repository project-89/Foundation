# Review of `FiniteNudge.lean` (DESIGN 11.241), 2026-11-11

Reviewer: an independent worker, working alone. Read-only on every repository. No organism dynamics were run. The literature was not searched.

Files under review:

- Lean: `/Users/parzival/workspace/foundation-lean-integrate2/Foundation/Rung0_Substrate/FiniteNudge.lean` (625 lines, commit b87cb5696, unchanged at worktree HEAD b73683e05, imported by `Foundation.lean:376`)
- Lab record: `experiments/lm_core/nursery_gate_v0/v15/DESIGN.md` lines 27820-27918 (entry 11.241)
- Atlas row: `docs/LEAN_ATLAS_2026-11-07.md` line 1177
- Page text: `/Users/parzival/workspace/foundation-runs/page_2026-11-11/src/04d_ep.html` (lines 5-26)

Scratch work (my own files only): `/Users/parzival/workspace/foundation-runs/workers_2026-11-11/review_finite_nudge/`

- `Scratch.lean`: compiled against the built library with `lake env lean`, with no errors. It contains `#print axioms` for 11 headline theorems, a proof that the ascent hypothesis can be satisfied, the n = 0 degeneracy, the evenness of the bracket in n, and an abstract proof that the ascent step works for any gradient pair.
- `checks.py` and `checks_out.txt`: exact-sum numeric checks on small random state sets.
- `page_toy.py` and `page_toy_out.txt`: a recomputation of two numbers from the page's 3-unit toy.

## 1. Verdict

The mathematics is correct. I re-derived every main identity on paper (section 2) and checked each one numerically to 1e-8 or better. Lean builds every statement with standard axioms only (`propext`, `Classical.choice`, `Quot.sound`) for all 11 theorems I printed. No theorem is vacuous. No theorem assumes its conclusion.

The content is thinner than the prose suggests:

- The ascent theorems (`finite_nudge_ascent`, `one_ascent`) are the one-line gradient-flow identity. The scratch file proves the same step for any function C and any w with dC/dt = Σ K'_b w_b; nothing about Gibbs states is used there. The substantive fact is that the centred write is a gradient field at every nudge (`nudgeCapital_path_hasDerivAt`). That fact is Hellmann-Feynman applied at two pulls, then divided by 2n.
- "One function" is linear superposition. The μ-weighted sum of two gradient writes is the gradient of the μ-weighted sum of their two potentials. Any two gradient rules combine this way.
- The finite-nudge bias has not disappeared; it has moved into the objective. C_n differs from ⟨R⟩₀ − cost by β²κ₃(R)n²/6 + O(n⁴), where κ₃ is the third cumulant of R in the silent state. At large n the reward part of C_n flattens out: it tends to the K-independent midrange (max R + min R)/2, and the reward part of the write falls like 1/n. "At any size of nudge" is true as stated, but the thing being climbed changes with n and at large n carries almost no reward signal.
- The entropy ledger is Clausius' equality on a quasi-static path. `heatOut` is the standard quasi-static heat under energy = −u, with the correct sign. The ledger contains no second-law inequality: in this setting total entropy production is exactly zero.

The overstatements I found are listed in section 5. Two are factually wrong as written:

1. The atlas row's "growing every bond in proportion never raises entropy" leaves out "with the world silent". A counterexample is in section 5.
2. The docstring of `write_eq_centeredEPContrast` maps the canon's "minus" phase to the pull toward the reward. That contradicts the canon's own instantiation when loss = −reward. The Lean identity is `rfl` and so holds whatever the labels; only the prose mapping is off.

## 2. Re-derivation on paper

Setting: a finite state set; u_i(K, λ) = Σ_b K_b a_b(i) + λ R_i; Z = Σ_i e^{βu_i}; Φ = β⁻¹ log Z (`FiniteNudge.lean:80-81`). β ≠ 0 is needed only so that 1/β cancels.

1. ∂Φ/∂K_b = β⁻¹ Z⁻¹ Σ_i β a_b(i) e^{βu_i} = ⟨a_b⟩_{K,λ}, and ∂Φ/∂λ = ⟨R⟩_{K,λ}. This is Hellmann-Feynman (`gibbsFree_hasDerivAt` with its sign turned).
2. C_n(K) = [Φ(K,n) − Φ(K,−n)]/(2n) − Σ_b K_b²/(2r). By (1), ∂C_n/∂K_b = [⟨a_b⟩_{n} − ⟨a_b⟩_{−n}]/(2n) − K_b/r = write_b. No approximation in n is used.
3. Along K' = η·write, the chain rule gives dC_n/dt = Σ_b write_b · η write_b = η Σ_b write_b², which is ≥ 0 when η ≥ 0. This is pure gradient flow.
4. By the fundamental theorem of calculus in λ and (1), Φ(K,n) − Φ(K,−n) = ∫_{−n}^{n} ⟨R⟩_{K,l} dl. So the bracket is the mean of ⟨R⟩ over the swing.
5. Cumulant form (mine, not in the file). Φ(K,λ) = Φ(K,0) + β⁻¹Λ(βλ), where Λ(s) = log⟨e^{sR}⟩_{K,0}. So bracket = [Λ(βn) − Λ(−βn)]/(2βn) = κ₁ + κ₃(βn)²/6 + κ₅(βn)⁴/120 + ..., the odd cumulants of R under the silent Gibbs state.
   - Small n: C_n = ⟨R⟩₀ − cost + β²κ₃n²/6 + O(n⁴). Checked: at n = 0.05 the difference is −6.3660e-4 against a prediction of −6.3686e-4.
   - Large n with β > 0: Λ(βn)/(βn) → max R and −Λ(−βn)/(βn) → min R, so bracket → (max R + min R)/2, independent of K. The reward part of the write is O(1/n). Checked: |reward part| = 0.23, 0.034, 0.0036 and 0.00036 at n = 1, 10, 100 and 1000.
6. Hebbian part: ∂Φ(K,0)/∂K_b = ⟨a_b⟩₀. So `oneWrite` = ∂[Φ(K,0) + μ·bracket − cost]/∂K_b, by linearity.
7. Ledger. S = −Σ p log p = log Z − β⟨u⟩, so Φ = ⟨u⟩ + S/β. On a path where the state stays Gibbs, ṗ_i = β p_i(u'_i − ⟨u'⟩). Hence:
   - d⟨u⟩/dt = ⟨u'⟩ + Σ u_i ṗ_i = ⟨u'⟩ + β Cov(u, u')
   - dS/dt = −Σ ṗ_i (βu_i − log Z) = −β² Cov(u, u')
   - With E = −u, the heat into the system is Σ E_i ṗ_i = −β Cov(u, u'). So `heatOut` = β Cov(u, u') is the heat out, and dS/dt = β·(heat in), which is Clausius' equality.
   - With u' = c·u at λ = 0: dS/dt = −cβ² Var(u).

Every line matches the Lean statements. The numeric checks are in `checks_out.txt`:

| Check | Agreement |
|---|---|
| Finite-difference gradient of C_n vs write, at n = 1e-3, 0.3, 1, 5, 50 | ≤ 2e-8 |
| Simpson average of ⟨R⟩ vs bracket | 10 digits |
| Ledger formulas vs finite differences | 8 digits |
| Φ = ⟨u⟩ + S/β | 10 digits |

## 3. Each prose claim against the theorem as stated

Lean line numbers refer to `FiniteNudge.lean`. "Match" means the prose says no more than the statement.

| Prose claim (source) | Lean statement (quoted, abridged) | Match? |
|---|---|---|
| "along any path of bonds and pull, dΦ/dt = Σ_b K'_b ⟨a_b⟩ + lam' ⟨R⟩" (header 23-24; DESIGN table) | `Phi_path_hasDerivAt` 85-90: `HasDerivAt (fun s => Phi β a R (K s) (lam s)) (∑ b, K' b * gibbsMeanOf β (util …) (a b) + lam' * gibbsMeanOf β (util …) R) t`, with `hβ : β ≠ 0` | Yes |
| "The write is the exact slope of C_n … No smallness of n" (header 25-26; DESIGN 27848) | `nudgeCapital_path_hasDerivAt` 163-165: `HasDerivAt (fun s => nudgeCapital β a R n r (K s)) (∑ b, K' b * write β a R n r (K t) b) t`; no hypothesis on n or r | Yes. n = 0 is allowed and degenerate (section 4) |
| "if K̇_b = η·write_b then dC_n/dt = η Σ write_b², never negative for η ≥ 0" (header 27-28) | `finite_nudge_ascent` 178-180 (rate `η * ∑ b, write … ^ 2`); `finite_nudge_rate_nonneg` 187-188 (`0 ≤ η * ∑ b, write … ^ 2` given `0 ≤ η`) | Yes. Nonnegativity is a separate trivial lemma |
| "the same with a gain on each bond … nonnegative when no gain is negative" (header 28; docstring 191-192) | `finite_nudge_ascent_gains` 193-195 gives only the rate `∑ b, g b * write … ^ 2` | Rate yes. The nonnegativity for gains is stated in the docstring but not proved (trivial). The gains are evaluated pointwise at t, so a state-dependent mobility is covered too |
| "the write's first term is the canon's centeredEPContrast … its 'minus' phase is the pull toward the reward" (header 29-30; docstring 200-201) | `write_eq_centeredEPContrast` 202-205, proved by `rfl`, with `observedMinus :=` mean at pull `n` and `observedPlus :=` mean at `-n` | The identity is true by definition. The label is inconsistent with the canon's usage (section 5, item O8) |
| "[Φ(K,n) − Φ(K,−n)]/(2n) = (1/2n)∫_{−n}^{n}⟨R⟩_l dl" (header 31) | `bracket_eq_average_reward` 241-242: `bracket β a R n K = (∫ l in (-n)..n, gibbsMeanOf β (util a R K l) R) / (2 * n)` | Yes. Both sides are 0 at n = 0 |
| "The difference Φ(K,n) − Φ(K,−n) is the free capital one slow swing … delivers" (header 32; DESIGN 27860) | No theorem. It is the FTC identity above plus a reading | Interpretation only (O6) |
| "as n → 0 the bracket tends to ⟨R⟩, the write to β Cov(a_b, R) − K_b/r, and that limit is the exact slope of the limit capital" (header 33-35) | `bracket_tendsto_reward` 225-226, `write_tendsto` 250-252, `nudgeCapital_tendsto` 296-297, `rewardCapital_path_hasDerivAt` 304-307 (limits along `𝓝[≠] 0`) | Yes |
| "ONE FUNCTION: the write ⟨a_b⟩₀ + μ(…)/(2n) − K_b/r is the exact slope of Φ(K,0) + μ[…]/(2n) − cost, so that capital rises at η Σ write²" (header 36-39) | `oneCapital_path_hasDerivAt` 477-479, `one_ascent` 490-492 | The statements match. "ONE FUNCTION" overstates (O3) |
| "μ = 0 is the Hebbian law on free capital" (header 39) | `oneWrite_silent` 499-500: `oneWrite … 0 K b = gibbsMeanOf β (util a R K 0) (a b) - K b / r` | Yes, for decay K/r and constant mobility. The canon's Hebbian instance uses decay 2k/r (O10) |
| "Φ = ⟨u⟩ + S/β" (header 41) | `Phi_eq_held_add_entropy` 383-385 | Yes |
| "d⟨u⟩/dt = ⟨u'⟩ + heatOut and dS/dt = −β·heatOut, heatOut = β Cov(u, u')" (header 42-44) | `held_path_hasDerivAt` 332-334; `entropy_path_hasDerivAt` 360-362; `heatOut` 319 | Yes. These are stated for any path u(s), with the state assumed Gibbs at every s |
| "⟨u'⟩ is the rate of the free capital, so what is held rises by the free capital gained plus the heat sent out" (header 43-44) | No single theorem. It follows from `Phi_path_hasDerivAt` plus linearity (`gibbsMeanOf_sum`) for the util family, or from canon `gibbsFree_hasDerivAt` in general | Derived (trivially), not stated |
| "under any write at a fixed pull, dS/dt = −β² Σ K'_b Cov(u, a_b)" (header 45) | `entropy_bonds_hasDerivAt` 395-398 | Yes |
| "with the world silent, growing every bond in proportion (c ≥ 0) changes the entropy at −cβ²Var(u) ≤ 0" (header 46-47) | `entropy_scaling_hasDerivAt` 428-431 (at `util … 0`); `entropy_scaling_nonpos` 444-445 is an inequality on the expression | Yes. The atlas drops "world silent" (O1) |
| "The sign of the entropy rate along the learning write itself is NOT fixed" (header 53-54) | No theorem. I confirmed it numerically: 326 of 400 random instances rise, 74 fall (`checks_out.txt` item 7) | True as an honest disclaimer |
| DESIGN 27848 "No smallness of n is used" | As above | Yes |
| DESIGN 27867 "for exact settled averages it has no nudge error at all as the gradient of C_n" | Follows from `nudgeCapital_path_hasDerivAt`. The file has no theorem stating `centeredNudgeError … (∂C_n) = 0` | True, but the bias has moved into the objective (O2) |
| DESIGN 27881 "This is the founding law's form, I = dC/dt ≥ 0, as a theorem for one stated C in this idealised setting" | `one_ascent` | True, but non-discriminating: see section 4(a) |
| Atlas 1177 (whole row) | As above | Mostly accurate. One omission makes a sentence false (O1) |
| Page 04d_ep.html:21 "At any size of nudge the write is the exact slope of C, so C rises at the rate η times the sum of the squared writes" | `nudgeCapital_path_hasDerivAt`, `finite_nudge_ascent` | Yes for C = C_n. η ≥ 0 is not mentioned. C depends on n (O2) |
| Page 04d_ep.html:22 "The program's two laws as one" | `one_ascent` | Overstated (O3) |
| Page 04d_ep.html:18 "The first term of the middle lines is the organism's write formula" | No Lean statement. Compared with code instead | Same form only (O5) |
| Page 04d_ep.html:26 "In the small system above … bonds of 1.5 and 1.2 hold a state 1.54 nats below the entropy of the unformed one" | Not Lean | MEASURED by my recomputation: 1.5386 nats on the 48×48 grid at T = 0.5 (`page_toy_out.txt`) |
| Page 04d_ep.html:18 "the amber point is climbing it" | Not Lean (continuous-time theorem, discrete steps on the page) | On one path, 300 exact steps from (1, 0) with sign +1 and rate 1.0, the height never fell (−0.042 to 0.361). Not guaranteed for finite steps: on my random system one Euler step with η = 5 lowered C_n (`checks_out.txt` item 8) |

## 4. Vacuity, circularity, hypotheses and definitions

**(a) The ascent theorems and `one_ascent`.** They are not vacuous. The hypothesis `hK : ∀ b, HasDerivAt (fun s => K s b) (η * write … (K t) b) t` can be satisfied at every starting point: the straight line K0 + s·η·write(K0) meets it at s = 0, and `Scratch.lean` example 2 compiles this.

They are not circular, because the hypothesis is about the motion of K, not about C. They are, however, the generic gradient-flow identity. `Scratch.lean` example 5 proves the same conclusion for an abstract C and w with no Gibbs content. So the "law" I = dC/dt ≥ 0 here holds because C was built as the potential of the write.

As a statement about learning, it constrains a rule only through integrability: the write must be a gradient field. Any gradient rule satisfies the "founding law" for its own potential, and a rule that is not a gradient field has no such C. The informative theorems are therefore:

- `nudgeCapital_path_hasDerivAt`: the centred contrast of exact Gibbs averages is a gradient field at every n
- `bracket_eq_average_reward`: what that potential is

**(b) `bracket_eq_average_reward`.** This is FTC applied to `Phi_nudge_hasDerivAt`. Continuity of ⟨R⟩_l is obtained from its derivative, and the oriented interval handles n < 0. It is natural and correct.

**(c) The entropy statements and the name `heatOut`.** The identities are correct for any differentiable u(s), provided the state is taken as Gibbs at every s.

- The name is right under energy = −u. The heat into the system is Σ_i E_i ṗ_i = −β Cov(u, u'), so `heatOut = β * gibbsCov β u u u'` is the heat out, and `entropy_path_hasDerivAt` (dS/dt = −β·heatOut) is dS = δQ_in/T.
- This is Clausius' equality for a reversible path. It holds by construction once "heat" means Σ E dp on a Gibbs path. It carries no second-law content: if one adds the bath's entropy (which the file does not model), the total entropy change is exactly zero, not positive.
- `heatOut` is signed and can be negative.
- `entropy_scaling_nonpos` alone is a trivial inequality on an expression; it becomes a statement about entropy only together with `entropy_scaling_hasDerivAt`.

**(d) Degenerate parameters that the Lean allows.**

- **n = 0.** It is not excluded. With Lean's x/0 = 0, `bracket … 0 K = 0` and `write … 0 r K b = -(K b / r)` (`Scratch.lean` examples 3 and 4 compile). At n = 0 the "finite-nudge ascent" is cost decay alone. It is harmless but should be excluded in prose ("for every n ≠ 0").
- **β < 0.** It is allowed (`hβ : β ≠ 0`). The identities stay true, but the reading "temperature 1/β", "heat out" and "settled state" is then negative-temperature. `thermalCapital_le_equilibrium`, which the page cites for "the most that … can come to", needs T > 0.
- **r ≤ 0.** It is allowed. At r = 0 the cost is 0 by x/0 = 0. With r < 0 the "cost" rewards large bonds. The page uses r > 0 per bond.

**(e) Signs and factors.** Φ = −F with F the Helmholtz free energy at E = −u. The factors 2n in both the bracket and the write are the symmetric difference quotient. The β in `write_tendsto` (β Cov(a_b, R)) and in `heatOut` is correct. The cost slope is K/r for the cost K²/(2r). All are the natural choices.

**(f) Cost convention differs from the canon.**

- The canon's Hebbian instance (`thermal_joint_ascent_hebbian`, ThermalJointCoherenceAscent.lean:229-235) uses U(k) = k²/r with slope 2k/r. This file uses K²/(2r) with slope K/r. The same symbol r therefore means a factor of 2 apart.
- The page's toy uses a different r for each bond (ep_sim.js: `EP.COST = [12, 6]`). The Lean `nudgeCapital` has a single r. The extension is trivial but not stated.

## 5. Overstatements, with proposed corrected sentences

**O1. WRONG as written: the atlas row.** Atlas line 1177 says: "growing every bond in proportion never raises entropy". The Lean needs λ = 0 (`entropy_scaling_hasDerivAt` is stated at `util a R (K s) 0`).

Counterexample (`checks_out.txt` item 6): three states, a = (1, 0, −1), R = (−2, 0, 2), K = 1, λ = 1, β = 1. Under K' = K the entropy rises at +0.424. With λ = 0 it falls at −0.424. The page (line 26) and the DESIGN (line 27893) both keep "with the world silent".

Corrected: "with the world silent (λ = 0), growing every bond in proportion never raises entropy."

**O2. "At any size of nudge … exact slope" (Lean title line 4, DESIGN title 27820 and 27867, page 21).** True as stated, but it hides two things: C_n depends on n, and the nudge bias has moved into the objective.

Corrected: "For every nonzero nudge n, the write is the exact gradient of C_n, a capital that depends on n. The finite-nudge bias is not removed but moved into the objective: C_n = ⟨R⟩₀ − cost + β²κ₃(R)n²/6 + O(n⁴), with κ₃ the third cumulant of the reward in the silent state. As n grows, the reward part of C_n tends to the midrange (max R + min R)/2, which does not depend on the bonds, and the reward part of the write shrinks like 1/n."

The cumulant expansion and the large-n limit are DERIVED by me and checked numerically; they are not in Lean.

**O3. "ONE FUNCTION" / "ONE FUNCTION, ONE LAW" / "The program's two laws as one" (Lean 8-9, 36, 78, 488; node title 613; DESIGN 27872, 27902; page 22).** `oneCapital` is Φ evaluated at three pulls, combined with a free weight μ, plus a separate cost. The theorem is linearity of the derivative: any two gradient writes sum to the gradient of the summed potentials. Also, Lean line 78 names Φ itself "THE ONE FUNCTION", while the capitals are built from Φ and a separate cost.

Corrected: "The Hebbian write ⟨a_b⟩₀ − K_b/r and the reward write are each the exact gradient of a function built from Φ (Φ(K,0) and the bracket). Their μ-weighted sum, less one cost, is therefore the exact gradient of Φ(K,0) + μ·bracket − cost, and climbs it at η Σ write²."

**O4. "Both of the program's kinds of write climb one function of the bonds" (DESIGN 27902).** The program's actual writes are not the ones in this file:

- The organism's write uses finite-window samples, complex pair moments, projection and entry caps (`minimal_scaffold.py:205-226`).
- The canon's Hebbian law is the CLR with mobility ηR₀(k) and decay 2k/r.

Corrected: "Idealised versions of both kinds of write (exact Gibbs averages, constant mobility, cost K²/(2r)) climb one function of the bonds."

**O5. "The first term of the middle lines is the organism's write formula" (page 18).** The form matches: `minimal_scaffold.py:210` has `dM = (pair_moments(s_to) - pair_moments(s_aw)) / (2.0 * self.nu)`, and `living_scaffold.py:55` has the same. The direction also matches: "toward" = +ν, and the write is added to C. The quantities do not match. The organism averages complex pair moments over finite antithetic windows of a driven Langevin system, then projects and caps; the Lean uses exact Gibbs means of real agreements.

Corrected: "The first term has the same form as the organism's write, (agreement toward − agreement away)/(2n), with exact settled averages in place of the organism's finite-window samples."

**O6. "Φ(K,n) − Φ(K,−n) is the free capital one slow swing of the pull from −n to +n delivers to the settled state" (Lean 32; DESIGN 27860; page 26).** Lean proves only the FTC identity. On a quasi-static swing, a rise of Φ = −F is a fall of free energy, and it equals the work the settled state does on whatever moves the pull: W_on = ΔF = −ΔΦ. "Delivers to the state" invites the opposite reading.

Corrected: "Φ(K,n) − Φ(K,−n) = 2n × bracket is the rise in free capital (the fall in free energy) over one slow swing of the pull from −n to +n. On such a swing it equals the work the settled state does on whatever moves the pull."

The same remark applies to the DESIGN's "a relaxation quantity" (27913). In this quasi-static setting the state's own entropy production is zero. The whole rise of Φ along the write is the parametric work term, so the ascent is the bonds' gradient flow, not a relaxation of the state.

**O7. Page "Entropy's arrow" (line 26): "The proved ascent is a relaxation. The state grows more ordered, the heat goes out to the surroundings, and total entropy still rises".** This is accurate for the canon's non-quasi-static theorems that the page cites (`phase_capital_velocity`, `thermal_joint_dissipation`, where Tσ ≥ 0). It does not hold in FiniteNudge's setting:

- Total entropy production is zero there (the ledger is an equality).
- The state need not grow more ordered along the write. Entropy rose along the write in 326 of 400 random instances, and the page itself says later in the same item that the sign is not fixed.

Corrected: "In the canon's noisy setting the proved ascent includes a relaxation: total entropy rises (…). In the idealised setting of the finite-nudge file, where the state is settled at every instant, the ledger is an exact balance, and entropy along the learning write can go either way."

**O8. `write_eq_centeredEPContrast` docstring (Lean 29-30, 200-201): "'minus' is the pull toward the reward, 'plus' the pull away".** The canon's own instantiation (CenteredEPRefinesTwoSlotProtectedUpdate.lean:467-470) sets `equilibriumMinus := gibbsMeanOf β (u + nudge * loss)` and `equilibriumPlus := gibbsMeanOf β (u − nudge * loss)`, and descends the contrast toward the loss gradient. Taking loss L = −R:

- The canon's minus phase is the pull away from the reward.
- The canon's contrast is minus this file's first term.
- The canon descends it while this file ascends the write, so the updates agree.

The theorem is `rfl` and true under any labels; only the docstring's mapping is inconsistent.

Corrected docstring: "With the canon's loss taken as L = −R, the canon's minus phase (u + νL) is the pull away from the reward, and the write's first term equals −centeredEPContrast n ⟨a⟩_{away} ⟨a⟩_{toward}. The canon descends that contrast and this file ascends the write, so the two updates agree."

**O9. DESIGN 27898: "This is the exact form of the page's 'Entropy's arrow' arithmetic."** The page says "at least that much entropy has gone out as heat". "At least" is a second-law inequality for paths that are not quasi-static. The file proves only the equality on a quasi-static path.

Corrected: "The file gives the quasi-static half of that arithmetic: on a slow path, exactly that much entropy leaves as heat. The 'at least' for other paths is not in the file."

**O10. Page "Proved in Lean" item (line 20): "The ascent law for free capital under the Hebbian law, cold and with heat (`joint_coherence_ascent`, `thermal_joint_coherence_ascent`)".** Both cited theorems are the CLR law, k̇ = η[R₀(k)c − 2k/r] with mobility ηR₀(k) (JointCoherenceAscent.lean:222; ThermalJointCoherenceAscent.lean:198). The plain Hebbian-decay instance is `thermal_joint_ascent_hebbian` (ThermalJointCoherenceAscent.lean:229), and its decay is 2k/r against this file's K/r. The page's "With μ at zero it is the Hebbian law (`oneWrite_silent`)" therefore names the same law as the canon only up to the factor 2 in r.

Corrected: "… under the spine's CLR law (`joint_coherence_ascent`, `thermal_joint_coherence_ascent`) and under the Hebbian-decay law with heat (`thermal_joint_ascent_hebbian`, cost k²/r)."

**O11. Minor.**

- Page 18, "C is what the world's reward adds to the free capital". It is the free-capital difference between the pull toward and the pull away, per unit of pull. Corrected: "C is the expected reward averaged over every pull from −n to +n, which is the free capital gained per unit of pull over that swing, less the cost of holding the bonds."
- The page's I = dC/dt ≥ 0 needs η ≥ 0, which is unstated.
- Page 22 says "This C is a different quantity from the canon's product of alignment and richness". That is good. The opening sentence (page 5), "a form of that law that the learning rule obeys", should keep "idealised".

## 6. Relation to the existing library

| Canon statement | Relation | Assessment |
|---|---|---|
| `finiteTempEP` (FiniteTempEP.lean:206): ∂_K⟨L⟩_free = −∂_λ\|₀⟨∂_K u⟩_{u−λL} for one scalar parameter | `write_tendsto` and `rewardCapital_path_hasDerivAt` restate the vanishing-nudge content in the reward convention, for many bonds plus a cost. They are built from the same lemma (`gibbsLossGrad_hasDerivAt`), not from `finiteTempEP` | Duplication in the n → 0 limit, with no tension. The real addition is the exact identity at finite n (`nudgeCapital_path_hasDerivAt`) and the swing-average reading (`bracket_eq_average_reward`) |
| `centeredFiniteEP_decomposition` (EngineRuntimeBridge.lean:164): contrast = exactGradient + nudge error + settle error, for any nominated exactGradient | FiniteNudge in effect nominates ∂C_n instead of ∂⟨R⟩₀, which makes the nudge error zero. No Lean statement of `centeredNudgeError … = 0` for that choice exists in the file (NOT FOUND) | No tension, because the canon's decomposition is bookkeeping. The prose "no nudge error at all" is correct only as a relabelling of the target (O2) |
| `thermal_joint_coherence_ascent` (ThermalJointCoherenceAscent.lean:198) and `thermal_joint_ascent_hebbian` (229) | Same capital at the Gibbs law: `thermalCapital_eq_equilibrium_sub_negentropy` gives 𝒞_T(Gibbs) = T log Z − ΣU = Φ(K,0) − ΣU. Different dynamics: the canon uses a finite-rate master equation with no adiabatic assumption, while FiniteNudge assumes the state is settled at every instant. The canon theorem does not contain FiniteNudge's μ = 0 case: its `hq` forces q̇ to equal the master-equation velocity, which is 0 at the Gibbs law, while d/dt Gibbs(k(t)) ≠ 0 when k moves. The converse also fails | FiniteNudge's μ = 0 case is the quasi-static, constant-mobility counterpart, with a cost normalised a factor 2 differently. Small, not a duplicate, no contradiction. DESIGN 27904 "a separate theorem in a richer setting … not derived from this file" is accurate |
| GibbsMetric.lean helpers | `gibbsMeanOf_const_mul` (FiniteNudge 408) states the same thing as `gibbsMeanOf_smul` (GibbsMetric 71). `gibbsCov_sum` and `gibbsCov_const_mul` (second slot) mirror `gibbsCov_sum_left` and `gibbsCov_smul_left` (first slot). `mean_nudge_hasDerivAt` is an instance of `gibbsResponse_hasDerivAt` (GibbsMetric 168) | Minor duplicated helpers, because FiniteNudge does not import GibbsMetric. Housekeeping only |

Prior art: the literature was not searched. From memory only, and unverified: the structure "the contrast of two clamped or nudged Gibbs averages is the gradient of a difference of log-partition functions" is the classical contrastive-Hebbian and Boltzmann-machine fact, and symmetric nudging is standard in the equilibrium-propagation literature. The file and the DESIGN entry already say that a close form is probably known and claim no novelty. I found no reason to doubt that.

## 7. Not found or not checked

- No Lean statement that the gain-weighted rate Σ g_b write_b² is nonnegative for g_b ≥ 0. The docstring asserts it; it is trivial.
- No Lean statement of the combined ledger sentence d⟨u⟩/dt = dΦ/dt + heatOut as one theorem.
- No Lean statement that the nudge error vanishes against ∂C_n.
- No Lean statement for discrete steps. The page's toy and the organism take finite steps, and those are not covered.
- I did not check registry rendering or CI inclusion beyond these: the root import exists, the olean is built, and the registry has 23 FiniteNudge entries, matching DESIGN's "23 nodes".
- I did not verify the Rust probe's meaning of "minus"; I used the Lean canon's own instantiation (O8).
