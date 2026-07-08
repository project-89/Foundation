# THE CONDITIONAL NELSON–KOSTERLITZ JUMP — the NK argument as a machine-checked conditional theorem (2026-07-08)

**STATUS: DERIVATION + LEAN FORMALIZATION (uses lake; new kernel nodes in
`Foundation/Rung0_Substrate/NelsonKosterlitz.lean`; NO sorry; blessed-three axiom basis
`[propext, Classical.choice, Quot.sound]`; full build + gen_views green, 115 nodes).** This note states
the Nelson–Kosterlitz (NK) universal-jump argument — `K_R(T_c⁻) = 2/π`, equivalently `η(T_c⁻) = 1/4` — as
a **CONDITIONAL theorem** in Lean, with **every physics assumption a NAMED HYPOTHESIS carrying the
STRUCTURE the physics asserts, never the VALUE.** It does **NOT** prove the jump: the value `2/π`/`1/4`
follows from OUR marginality kernel PLUS the named identifications. The honest ceiling is a
**conditional kernel + a named research direction (what the field must still prove) + numerics**. "Jump
proven" is FORBIDDEN; `2/π` stays IMPORTED.

**What this DELIVERS (even as a partial result): the NK argument's exact dependency list, machine-
checked** — precisely which named identifications (H2, H4) plus the unbinding-at-`F=0` characterization
(item-4 Link B → the `F=0` point) the field must grant for the jump VALUE to follow from our kernel.

**Tier legend (never rounded up; a NULL is a result):**
**KERNEL** (Lean-certified, no sorry, blessed-three axioms) · **DERIVED** (composed here from labelled
in-tree inputs) · **IMPORTED-THEOREM** (a proven external result, model scope named) · **RIGOROUS-OPEN**
(no theorem exists anywhere; a named open conjecture) · **CARRIED / STANDARD** (a textbook 2D-XY / BKT
step used as-is) · **IMPORTED** (external value taken, not derived) · **NUMERIC** (numerically confirmed).

---

## 0. HEADLINE — what lands, capped at the evidence

> **The NK jump argument is now a machine-checked CONDITIONAL theorem: `H2 + H3 + H4 ⟹ K_R(T_c⁻) = 2/π
> AND η(T_c⁻) = 1/4`, with the three hypotheses carrying only STRUCTURE and the VALUE derived.** The
> real-analysis content — the sign-change point of `(πK − 2)` composed with the monotone left-limit — is
> elementary and RIDES the existing marginality kernel (`vortex_marginality`): limit uniqueness reduces
> the transition-limit condition to the SAME marginal condition `F(Kc) = 0`, and the uniqueness leg
> `F=0 ⟺ K=2/π` then forces the value. The exponent follows by reciprocal-continuity: `η = 1/(2π·K_R) →
> 1/(2π·(2/π)) = 1/4`.
>
> **This does NOT prove the jump.** The three hypotheses ARE the field's named-open residue
> (`docs/ITEM4_RIGOROUS_STATUS_2026-07-07.md §4,§7`): the spin-wave identification (H2), the monotone
> renormalized-stiffness limit (H4), and the identification of the ensemble unbinding with the single-
> vortex `F=0` point (H3 / item-4 Link B). The universal jump VALUE `2/π` has **NO theorem for any
> model** (RIGOROUS-OPEN, [V-JUMP]); this kernel shows exactly how little the field must add to OUR
> marginality kernel for the value to fall out — the identifications, not a new value.

**One line.** We hold three pieces nobody else has co-located — the `F`-form kernel
(`VortexMarginality.lean`), the McBryan–Spencer character machinery (`McBryanSpencer.lean`), and the L1
finite-size dressing decomposition (`L1_LEMMA_2026-07-05.md`) — and this note fuses the first with the
named identifications into the first machine-checked statement of the NK jump as a conditional theorem.

---

## 1. THE ARGUMENT — stated first, then scoped

The NK argument has four links. Only H2, H3, H4 are hypotheses of the theorems; H1 is the ambient
character (it says the object `η(T)` that H2 speaks about is a genuine QLRO exponent). The coefficients
`π`, `2` of the free-energy form are **DERIVED in-tree** (`two_over_pi_balance`,
`VortexMarginality.lean:264`), so `2/π` is nowhere assumed — it is the RATIO of two derived coefficients.

- **(H1) power-law two-point decay with exponent `η(T)` in the low-T phase.** *Tier:* **PINNED
  (re-tiered).** Upper bound = McBryan–Spencer (`mcbryan_spencer_two_point_bound`,
  `McBryanSpencer.lean:141`, KERNEL-conditional); lower bound = Fröhlich–Spencer 1981 (IMPORTED-THEOREM).
  See `docs/ITEM4_RIGOROUS_STATUS_2026-07-07.md §2.1–2.2`. *Not a hypothesis of §2's theorems — it is the
  character that makes `η(T)` a real exponent.*

- **(H2) the spin-wave / dressing identification `η(T) = 1/(2π·K_R(T))`**, with `K_R` the RENORMALIZED
  stiffness. *Tier:* **HYPOTHESIS** (the spin-wave calculation; named `hident`). **We assume the
  STRUCTURE of the identification, not any value of `η` or `K_R`.** (Gaussian half:
  `qlro_amplitude`, `VortexMarginality.lean:175`.)

- **(H3) the transition is where the single-vortex free energy changes sign:** `F = (πK_R − 2)·ln(R/a)`,
  unbinding at `F = 0`. *Tier:* **KERNEL `F`-form** (`vortex_marginality` + `two_over_pi_balance`,
  coefficients DERIVED). Entered as the structural condition `vortexFreeEnergy (K_R) R a = 0` (point) or
  its left-limit `→ 0` (limit). **No `2/π`.** This is item-4's Link B (ensemble unbinding = the
  single-vortex marginal point).

- **(H4) `K_R(T)` is monotone / right-continuous approaching `T_c`.** *Tier:* **HYPOTHESIS** (named
  `hlim`). Its structural output — the left limit `K_R(T_c⁻)` EXISTS and equals `Kc` (a **FREE real**) —
  is entered as `Tendsto KR (𝓝[<] Tc) (𝓝 Kc)`, exactly what monotone-&-bounded supplies via the
  monotone convergence theorem.

**The theorem (kernelizable core).** `H2 + H3 + H4 ⟹ K_R(T_c⁻) = 2/π AND η(T_c⁻) = 1/4`. The jump VALUE
follows from the marginality kernel + the named identifications; the real-analysis content (sign-change
of `(πK−2)` composed with the monotone limit) is elementary and rides `vortex_marginality`.

---

## 2. THE CONDITIONAL THEOREM — four kernel nodes (`NelsonKosterlitz.lean`, Rung 0)

Four `proven` nodes, blessed-three basis, no sorry. `KR`, `η`, `Kc` are free throughout — **no `2/π` and
no `1/4` in any hypothesis** (§3).

| node | statement | tier | rides |
|---|---|---|---|
| `nk_jump_value` (`:89`) | `F(K_R)=0` (H3) `∧` `η=1/(2π·K_R)` (H2) `⟹ K_R=2/π ∧ η=1/4` | **KERNEL (conditional)** | `vortex_marginality` uniqueness leg |
| `nk_stiffness_limit` (`:120`) | `F(K_R(T))→0` (H3-limit) `∧` `K_R(T)→Kc` (H4) `⟹ Kc=2/π` | **KERNEL (conditional)** | `vortex_marginality` + `tendsto_nhds_unique` |
| `nelson_kosterlitz_jump` (`:156`) | H3-limit `∧` H4 `∧` H2 `⟹ Kc=2/π ∧ η(T_c⁻)→1/4` | **KERNEL (conditional)** | `nk_stiffness_limit` |
| `nk_jump_from_above` (`:195`) | H4 `∧` confined-below-`T_c` (`F>0`) `⟹ 2/π ≤ Kc` | **KERNEL (conditional)** | `vortex_marginality` confined leg |

**The load-bearing chain is real.** `nk_jump_value` invokes the `vortex_marginality` uniqueness leg
(`F=0 ↔ K=2/π`) for the VALUE, then computes `η = 1/(2π·(2/π)) = 1/4`. `nk_stiffness_limit` proves that
`K ↦ vortexFreeEnergy K R a` is continuous, so along `KR` its value tends to `vortexFreeEnergy Kc R a`;
by uniqueness of the left limit (`𝓝[<] Tc` is `NeBot` on ℝ) this equals the assumed limit `0` — i.e. the
transition-limit condition **reduces to the SAME marginal condition** `F(Kc) = 0`, which
`vortex_marginality` sends to `Kc = 2/π`. `nelson_kosterlitz_jump` rides that for the stiffness and adds
reciprocal-continuity at `Kc` (`2π·Kc = 4 ≠ 0`) for the exponent. `nk_jump_from_above` pins the jump
DIRECTION: the confined structure `F > 0` forces `K > 2/π` (the converse of the confined leg), so the
limit is approached from above — the NK downward discontinuity.

### 2.1 Why this is the honest CONDITIONAL form (not a proof of the jump)

The theorems are **conditional**: their hypotheses are exactly the field's open residue. Granting the
named identifications (H2, H4) and the unbinding-at-`F=0` characterization (H3 / item-4 Link B), the
kernel FORCES the value. What is machine-checked is not "the jump is `2/π`" — it is **"IF the physics
asserts these identifications, THEN OUR kernel already forces `2/π` and `1/4`."** The value `2/π` stays
IMPORTED; the jump is not proven.

---

## 3. ANTI-CIRCULARITY — the hypotheses carry STRUCTURE, never the VALUE (grep-asserted)

The paramount trap: a hypothesis secretly containing the conclusion. Assuming `η(T_c)=1/4` would ASSUME
the jump; assuming `K_R(T_c)=2/π` would assume the value. **The honest form assumes the STRUCTURE** — the
identification `η = 1/(2π·K_R)` (H2) and unbinding-at-`F=0` (H3, with the `F`-coefficients DERIVED) — and
DERIVES the value. Machine-checkable guard:

> **The tokens `2 / π` and `1 / 4` appear ONLY in conclusions, proof bodies, and docstrings — NEVER in a
> hypothesis binder.** Verified by grep: every hypothesis binder `(hName : …)` was checked to be free of
> both tokens (empty match). The `2 * π` in H2 (`hident`) is the spin-wave `2π` of the identification,
> **not** the value `2/π` (which is `2 / π`).

The three items that DO carry values are all CONCLUSIONS: `KR = 2/π ∧ η = 1/4` (`nk_jump_value`),
`Kc = 2/π` (`nk_stiffness_limit`), `Kc = 2/π ∧ η → 1/4` (`nelson_kosterlitz_jump`), `2/π ≤ Kc`
(`nk_jump_from_above`). The value `2/π` is exhibited as the RATIO of the DERIVED coefficients (the
cross-section dimension `2` over the angular integral `π`, `two_over_pi_balance`), not posited in a
hypothesis.

---

## 4. THE HONEST DELIVERABLE — the NK argument's exact dependency list, machine-checked

What the field must still prove for the jump to follow from OUR kernel — the residue the conditional
theorem names, each with its tier (from `docs/ITEM4_RIGOROUS_STATUS_2026-07-07.md §7`,
`docs/ITEM4_RESIDUAL_CONJECTURE_2026-07-07.md §2`):

| the NK argument needs… | our hypothesis | tier / status | who owes it |
|---|---|---|---|
| **the `F`-form + `F=0 ⟺ K=2/π`** (single-vortex statics) | — (in the kernel) | **KERNEL / OURS** | owned (`vortex_marginality`) |
| **(H2) `η = 1/(2π·K_R)`** — the spin-wave / dressing identification | `hident` | **HYPOTHESIS** — the spin-wave calc; part of [V-EXP] (the exact QLRO exponent, RIGOROUS-OPEN) | the field |
| **(H3 / Link B) unbinding = the single-vortex `F=0` point** — ensemble transition sits AT the marginal coupling | `hmarg` / `hunbind` | **CARRIED / STANDARD** (item-4 Link B) | the field |
| **(H4) `K_R(T)` monotone approaching `T_c`** ⟹ the left limit exists | `hlim` | **HYPOTHESIS** — the renormalized-stiffness monotonicity; the renormalized `K_R`, not the bare `K_eff` (`ALPHA_2PI_ROLE_AUDIT_2026-07-05`); bridged in-program by the DERIVED-FORM L1 decomposition (`L1_LEMMA_2026-07-05.md`) | the field / [H-STIFF] |
| **the jump VALUE `2/π`** (`η(T_c)=1/4`) | — (the CONCLUSION) | **RIGOROUS-OPEN [V-JUMP]** — no theorem, any model; NUMERIC (Weber–Minnhagen 1988) | open everywhere |

**The reduction this buys.** Before: "`2/π` is imported from BKT theory" — one black box over the value,
the form, and the transition. Now: the form is KERNEL, the value emerges from the kernel the moment the
three named identifications are granted, and each identification is a *specifically-named* open item
(H2 ⊂ [V-EXP], H3 = Link B CARRIED, H4 = renormalized-stiffness monotonicity / [H-STIFF]), not lore. The
conditional theorem is the machine-checked ledger of that reduction.

**What stays CARRIED / paper-level (not in this kernel):** the discrete-Green log-asymptotics giving the
explicit exponent `η = 1/(2πK)` (mathlib-gap, `MCBRYAN_SPENCER_LEAN_2026-07-07.md §5`); the transfer from
the cosine-XY object to the CLR-dressed codim-2 diamond substrate ([V-TRANSFER], CARRIED universality +
KERNEL codim-2 + DERIVED-FORM [H-STIFF]); and the first-principles derivation of the RG back-reaction
that would make H2/H4 theorems rather than hypotheses.

---

## 5. WHAT THIS MOVES (and what it deliberately does not)

- **Does** land the **first machine-checked statement of the NK jump argument** as a conditional theorem:
  the exact `H2+H3+H4 ⟹ (2/π, 1/4)` implication, with the value DERIVED and the hypotheses grep-verified
  to carry no value. Previously the NK jump lived entirely as IMPORTED lore + the isolated single-vortex
  `F`-form; this fuses the `F`-form kernel with the named identifications into one checked implication and
  exhibits the jump DIRECTION (from above).
- **Does NOT** relabel `2/π` (still IMPORTED) or close item-4. **"jump proven" stays FORBIDDEN.** The
  hypotheses ARE the open residue; a conditional theorem is not an unconditional one.
- **Precisely names** the residue as three identifications (H2, H4) + the `F=0`=transition
  characterization (H3 / Link B), each tiered — the machine-checked form of "what the field must prove."

---

## 6. STATUS LEDGER

| claim | tier | anchor |
|---|---|---|
| single-vortex `F=(πK−2)ln`, `F=0 ⟺ K=2/π` | **KERNEL** | `vortex_marginality` (`VortexMarginality.lean:69`) |
| `π`, `2` coefficients of the `F`-form derived | **KERNEL** | `two_over_pi_balance` (`VortexMarginality.lean:264`) |
| point core: `F(K_R)=0 ∧ η=1/(2πK_R) ⟹ K_R=2/π ∧ η=1/4` | **KERNEL (conditional)** | `nk_jump_value` (`NelsonKosterlitz.lean:89`) |
| monotone-limit: `F(K_R(T))→0 ∧ K_R(T)→Kc ⟹ Kc=2/π` | **KERNEL (conditional)** | `nk_stiffness_limit` (`NelsonKosterlitz.lean:120`) |
| assembled: `H2∧H3∧H4 ⟹ Kc=2/π ∧ η(T_c⁻)→1/4` | **KERNEL (conditional)** | `nelson_kosterlitz_jump` (`NelsonKosterlitz.lean:156`) |
| jump direction: confined `F>0 ⟹ 2/π ≤ Kc` (from above) | **KERNEL (conditional)** | `nk_jump_from_above` (`NelsonKosterlitz.lean:195`) |
| axiom basis of all four | **blessed three** `[propext, Classical.choice, Quot.sound]` | `#print axioms`, no sorryAx |
| anti-circularity (no value in any hypothesis) | **grep-asserted** | §3 |
| (H2) spin-wave identification `η=1/(2πK_R)` | **HYPOTHESIS** (⊂ [V-EXP], RIGOROUS-OPEN) | `hident`; `ITEM4_RIGOROUS_STATUS §7` |
| (H3) unbinding = single-vortex `F=0` point (Link B) | **CARRIED / STANDARD** | `hmarg`/`hunbind`; `MARGINALITY_TRANSITION_LOGIC_2026-07-07` |
| (H4) `K_R` monotone ⟹ left limit exists | **HYPOTHESIS** ([H-STIFF] / DERIVED-FORM L1) | `hlim`; `L1_LEMMA_2026-07-05.md` |
| the jump VALUE `2/π` (`η(T_c)=1/4`) | **RIGOROUS-OPEN [V-JUMP]** (NUMERIC-confirmed) | conclusion; `ITEM4_RIGOROUS_STATUS §4` |
| canon status of `2/π` | **unchanged: IMPORTED** | `paper.tex:49`; `STATE.md` |

**One-line verdict.** The Nelson–Kosterlitz jump argument is now a machine-checked CONDITIONAL theorem —
`H2 (η=1/(2πK_R)) + H3 (unbinding at F=0) + H4 (monotone K_R limit) ⟹ K_R(T_c⁻)=2/π ∧ η(T_c⁻)=1/4` —
with the value DERIVED from OUR marginality kernel and every hypothesis carrying only STRUCTURE (grep-
verified: no `2/π`, no `1/4` in any hypothesis). The jump is **NOT proven**: the three hypotheses are the
field's precisely-named open residue ([V-JUMP]/[V-EXP], H-STIFF). `2/π` stays IMPORTED. What is delivered
is the NK argument's exact dependency list, kernel-certified.

---

*Sources — in-tree (read/built on disk 2026-07-08, lake-verified this session):*
`Foundation/Rung0_Substrate/NelsonKosterlitz.lean` (the four nodes: `nk_jump_value:89`,
`nk_stiffness_limit:120`, `nelson_kosterlitz_jump:156`, `nk_jump_from_above:195`; blessed-three basis,
no sorry, full build + gen_views green at 115 nodes) ·
`Foundation/Rung0_Substrate/VortexMarginality.lean:54` (`vortexFreeEnergy`), `:69` (`vortex_marginality`,
the `F=0 ⟺ K=2/π` uniqueness + confined legs it rides), `:264` (`two_over_pi_balance`, the DERIVED `π`,`2`
coefficients), `:175` (`qlro_amplitude`, the Gaussian half of H2) ·
`Foundation/Rung0_Substrate/McBryanSpencer.lean:141` (`mcbryan_spencer_two_point_bound`, H1 upper bound) ·
`docs/ITEM4_RIGOROUS_STATUS_2026-07-07.md` (the re-tier: Links B+C IMPORTED-THEOREM, the value NO-THEOREM
[V-JUMP], §4,§7) · `docs/ITEM4_RESIDUAL_CONJECTURE_2026-07-07.md` (Conjecture F1 RIGOROUS-OPEN; Bridge B) ·
`docs/MCBRYAN_SPENCER_LEAN_2026-07-07.md` (the character kernel + the CARRIED Green-asymptotics remainder) ·
`docs/L1_LEMMA_2026-07-05.md` (the DERIVED-FORM bare↔renormalized bridge for H4 / [H-STIFF]) ·
`docs/ALPHA_2PI_ROLE_AUDIT_2026-07-05.md` (renormalized `K_R` role; bare `β_c≈1.12 ≠ 2/π`) ·
`docs/HELICITY_V3_PREREG_2026-07-05.md` (Weber–Minnhagen FSS, jump-at-edge NUMERIC, `g_∞=0.668` vs
`2/π=0.637`).
*mathlib:* `vortex_marginality` uniqueness leg; `tendsto_nhds_unique` + `nhdsLT_neBot` (ℝ `NoMinOrder`);
`Continuous.tendsto`, `ContinuousAt.div`, `ge_of_tendsto`, `div_lt_iff₀`, `mul_pos_iff_of_pos_right`.
*STANDARD (non-rigorous, the value's origin):* Nelson & Kosterlitz, *PRL* **39**, 1201 (1977); Kosterlitz
& Thouless, *J. Phys. C* **6**, 1181 (1973). *IMPORTED (the jump value `2/π`): RIGOROUS-OPEN* (no theorem,
any model; NUMERIC Weber–Minnhagen 1988). `2/π` stays IMPORTED; "jump proven" FORBIDDEN; NO git commit
(orchestrator re-verifies Lean + commits + fires B3).*
