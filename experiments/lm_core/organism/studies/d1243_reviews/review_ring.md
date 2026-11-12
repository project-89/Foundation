# Review: the self-writing ring (DESIGN 11.238 to 11.240, `SelfWritingRing.lean`, ring_2026-11-11)

Reviewer: an independent worker, 2026-11-11. I had read-only access. I ran no organism code. I wrote only inside
`/Users/parzival/workspace/foundation-runs/workers_2026-11-11/`. I did not search the literature, so nothing here is
a claim about novelty or prior art. One slip: during a read-only `git show` comparison I briefly wrote a temp file
to `/tmp` and deleted it straight away. Nothing was written inside any repository; `git status` is clean.

Sources, with line numbers:
- DESIGN: `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/nursery_gate_v0/v15/DESIGN.md`. Entry 11.238 is at lines 27621-27703, 11.239 at 27705-27752 and 11.240 at 27755-27818.
- Lean: `/Users/parzival/workspace/foundation-lean-integrate2/Foundation/Rung0_Substrate/SelfWritingRing.lean`, 707 lines, commit ce6d4af61. The olean was built 32 s after the source's last change.
- Runs: `/Users/parzival/workspace/foundation-runs/ring_2026-11-11/`, holding `ring_lib.py`, `ring_check.py`, `ring_fate.py`, `ring_posthoc.py` and the three `check_*.txt` outputs.
- My scratch checks are in `/Users/parzival/workspace/foundation-runs/workers_2026-11-11/review_ring/`:
  - `c1_closed_form.py/.txt`: identities and linear rates.
  - `c2_tiny_odes.py/.txt`: tiny ODEs with n ≤ 16, 67 s in total.
  - `c3_next_model.py/.txt` and `c3b_followup.py/.txt`: the general relation and the next model.
  - `c4_w1_predictions.py/.txt`: next-model predictions for small rings.
  - `Scratch.lean` and `Scratch_out.txt`: `#print axioms`.

Preregistration timing checks out:
- 11.238 was committed at 17:11:21 (023dceb9f).
- `ring_check.py` is stamped 17:12:09 and its output 17:12:22. `ring_fate.py` is 17:13:02 and its output 17:14:16.
- 11.238 and 11.239 have not been edited since they were committed. A diff against the commit versions shows trailing blank lines only.

## 1. Verdicts at a glance

| claim | where | status | note |
|---|---|---|---|
| dC/dt = η Σ(cos u_i − K_i/r)² + ½ Σ(f_i − f_{i−1})² | 11.238 item 1; Lean 85-113 | **PROVED** (Lean); re-derived; MEASURED (R1, plus my check at 200 random states, gap 1.6e-10) | Correct. "≥ 0" needs η ≥ 0, which is not stated in Lean but is immediate. |
| Flowing states: lag ψ, K = r cos ψ, rate ω + (r/2) sin 2ψ | item 2; Lean 142-172 | **PROVED** | Correct. The set of rest states is larger than the uniform ones: see §3.2. The record never mentions the non-uniform rest states. |
| Stable iff cos 2ψ > 0, i.e. 8\|q\| < n | item 6; Lean 297-348, 498-549 | Form sign **PROVED** both ways. Trajectory-level stability is DERIVED (Lyapunov plus LaSalle, my sketch in §3.3, not in Lean) and MEASURED (R3, R6). | Lean proves only "8\|q\| < n → cos 2ψ > 0", one direction. The "iff" holds only on the positive-bond branch \|ψ\| < π/2. The edge cos 2ψ = 0 is unstable to small finite kicks (§3.3, my measurement). |
| Slow-bond growth rate −η cos 2ψ /(r cos²ψ) | item 6 | DERIVED by me as well and MEASURED by me as η → 0 (0.001204 vs 0.001207) | It does not hold at the run's η = 0.5 (0.521 vs 1.207). The record qualifies it "with slow bonds", so this is no contradiction. |
| Trade p = 2c(r − 2c) | 11.240 new 1; Lean 554-573 | **PROVED** | Correct. It is p = (dc/dψ)², a special case of a general relation, which I derive in §3.4. |
| Across stable settled states, order and power trade | 11.239, 11.240 | **PROVED** for this ring. DERIVED by me for a whole class of rings (a no-go, §3.4). | The trade is structural. It is not a property of the Hebbian law. |
| Within one class, order and power rise together while bonds grow | item 7; 11.239 "What it means" | `corise` **PROVED**, but only as algebra at a fixed lag. MEASURED only on the exactly uniform family (R5), where the dynamics reduce to one scalar ODE. **Partly WRONG** as a statement about trajectories. | In my checks P fell on 213-539 steps in 3 of 9 perturbed starts that kept their class, and once overshot its settled value (§3.5). C never fell, as proved. |
| P = Σ f_i² is "power drawn", all of it dissipated; a two-way ring has P = 0 | item 3 | **ASSERTED** | It is defined only after choosing a mechanical embedding and a frame. The supplier is unmodelled, and ω is inert (§6). The Lean scope line 54 rightly calls P "a name for the flow's size". |
| "A memory held in the topology, not a loop that feeds itself" | 11.239 lines 27748-27750 | Second half supported (PROVED plus DERIVED). First half **overstated**. | The surviving flow is set by the bonds' sign pattern as well as the winding. Topology alone does not protect it (§6). |
| R1-R9 scoring | 11.239 table | Fair. The two "MISS as worded" calls are strict, not soft. | One generous summary sentence: "Items 1 to 8" are said to be supported by the numbers (§5). |

## 2. The model as run

`ring_lib.py` lines 14-16 integrate (u, K) with du_i/dt = f_{i−1} − f_i and dK_i/dt = η(cos u_i − K_i/r). The settings are r = 2, η = 0.5 and RK4 with dt = 0.01. ω does not appear anywhere in the (u, K) system. It only adds a common rotation, so every result here is independent of ω, including C, P, stability and the class (see §6).

## 3. Re-derivations

### 3.1 The ascent

With b_i = K_i cos u_i − K_i²/(2r):

dC/dt = Σ [K̇_i (cos u_i − K_i/r) − K_i sin u_i u̇_i] = η Σ g_i² − Σ f_i (f_{i−1} − f_i), where g_i = cos u_i − K_i/r.

Cyclic summation by parts turns −Σ f_i (f_{i−1} − f_i) into +½ Σ (f_i − f_{i−1})². The claim is correct.

A structural reading the record does not state (DERIVED): ∂C/∂u_i = −f_i, so u̇ = (I − S)∇_u C, where S is the cyclic shift. The phase mobility I − S has a symmetric part (half the ring Laplacian), which climbs C, and an antisymmetric part, which circulates and does no work on C. Two consequences follow:
- At a flowing state ∇_u C = −f·1 lies in the kernel of I − S. The current f is the Lagrange multiplier of the conserved twist Θ = Σ u_i. By the envelope theorem, f = −dC*/dΘ.
- That is the root of the trade (§3.4).

Lean `capital_ascent` (lines 85-90) states:

```
theorem capital_ascent (ω η r : ℝ) (φ K : ℝ → ZMod n → ℝ) (t : ℝ)
    (hφ : ∀ i, HasDerivAt (fun s => φ s i) (ω + flow (K t) (φ t) i) t)
    (hK : ∀ i, HasDerivAt (fun s => K s i) (η * writeGap r (K t) (φ t) i) t) :
    HasDerivAt (fun s => capital r (K s) (φ s))
      (η * ∑ i, writeGap r (K t) (φ t) i ^ 2
        + 1 / 2 * ∑ i, (flow (K t) (φ t) i - flow (K t) (φ t) (i - 1)) ^ 2) t
```

This matches 11.238 item 1 exactly. The axioms are propext, Classical.choice and Quot.sound (my `Scratch_out.txt`). Lean has no separate "≥ 0" theorem. The clause "stops rising exactly when", which carries the rigid-rotation characterisation, is not in Lean, and 11.240 line 27804 admits this.

### 3.2 Flowing states, and the rest states the record leaves out

The uniform states (lag ψ, K = r cos ψ, every f = (r/2) sin 2ψ, rate ω + (r/2) sin 2ψ) are correct. Lean `flowing_state` (142-153) and `flowing_solution` (157-172) prove them. `flowing_solution` covers twisted states with every sign +1 only. For half steps, the (u, K) rest follows from `flowing_state`, but no φ-level solution is stated.

Omission (DERIVED, MEASURED). The rest states are all states with K_i = r cos u_i and sin 2u_i equal for every i. So u_i ∈ {a, π/2 − a} (mod π), mixed in any proportion. The record calls the uniform states "the flowing states" and never mentions the mixed ones. My checks in `c2_tiny_odes.txt`, section A:
- The mixed states are exact rest states (|rhs| ≤ 2.2e-16).
- In the examples I tried they are saddles. For n = 16, q = 1 with 15 bonds at 19.29° and 1 at 70.71°, the top eigenvalue is +0.43.

There is also a general argument (DERIVED). The two lags in a mixed state have opposite signs of the reduced curvature c''(u) = −r cos 2u. So for n ≥ 3 the restricted second-order form always has a positive direction, which makes every non-edge mixed state unstable. This supports R8's finding that everything settles to uniform states, an argument the record does not give.

At the edge the uniform state is not isolated. For n = 8, q = 1, the states u = π/4 ± d (four bonds each way) are exact rest states with C = C* = 4 for every d (section A2). The description of R6 at n = 8 ("stayed at 45 degrees with a spread of 5e-7 still unrelaxed", 11.239 line 27719) is consistent with the ring sitting at one of these neighbouring rest states, since its last slope was 3.8e-26. It is not necessarily still relaxing.

### 3.3 Stability

**Per-bond form.** Re-derived: the second-order form of b at (ψ, r cos ψ) is −r cos²ψ x² − 2 sin ψ xy − y²/r = −(1/r)(y + r sin ψ x)² − r cos 2ψ x². This is negative definite iff cos 2ψ > 0 (with r > 0). Lean `bondForm_eq` (297-298) and `bondForm_neg_iff` (310-311) prove exactly this:

```
theorem bondForm_neg_iff {r : ℝ} (hr : 0 < r) (ψ : ℝ) :
    (∀ x y : ℝ, (x ≠ 0 ∨ y ≠ 0) → bondForm r ψ x y < 0) ↔ 0 < Real.cos (2 * ψ)
```

The constrained statement on Σx = 0 combines this with `unstable_witness` (529-530, n ≥ 2), which gives a positive direction when cos 2ψ < 0.

**From the form to trajectories (DERIVED; not in Lean, as 11.240 says at 27806):**
- The state space is compact in effect: u lives on a torus, and K is attracted into [−r, r].
- C is nondecreasing and bounded by nr/2 (`capital_le_crystal`, PROVED).
- So a strict constrained maximum of C is Lyapunov-stable, and by LaSalle it is asymptotically stable.
- When cos 2ψ < 0, points with C > C* exist arbitrarily close by. The state is isolated among rest states, so a trajectory starting at such a point cannot return. The state is therefore unstable.
- The argument is sound for cos 2ψ ≠ 0.

**Translation into windings.** cos 2ψ > 0 with \|ψ\| < π/2 is equivalent to 8\|q\| < n. Lean has only the forward direction (`self_written_stable_of_small_winding`, 344):

```
theorem self_written_stable_of_small_winding (q : ℤ) (h : 8 * |q| < n) : 0 < Real.cos (2 * lag n q)
```

**Linear rates (MEASURED, `c1_closed_form.txt`).** My own per-mode eigenvalues reproduce the script's numbers: n = 16 gives −0.17208, 0.00000 and +0.52112 for q = 1, 2, 3, and n = 5, 7, 8, 9 give +0.618, +0.116, 0.000 and −0.067. The slow-bond formula of item 6 is correct in its limit. At n = 16, q = 3 the full rate over the slow formula is 0.0995/0.1207 at η = 0.05 and 0.001204/0.001207 at η = 5e-4.

**A wording conflation in 11.239 line 27742.** The line says the stable range is "cos 2ψ > 0 when the bonds write themselves, against cos ψ > 0 when they are held". There are two different "held" controls:
- With the bonds held at their settled value r cos ψ (the R3 control), the linear gain is r cos²ψ ≥ 0. Every twist with cos ψ ≠ 0 is then linearly stable, including q = 5 and q = 7 on 16 units (c1 [4], [5]).
- cos ψ > 0 is the line for a fixed positive gain, which is `ChiralRing.twist_stable_of_small_winding`.

R3 sits at q = 3 with cos ψ > 0, so it cannot tell the two apart. The data do not contradict anything, but the sentence is inexact.

**The edge is unstable to small finite kicks (MEASURED; DERIVED in sketch).** At ψ = π/4 the quadratic form is degenerate. Along K = r cos u the reduced capital is Σ (r/4)(1 + cos 2u_i). On Σx = 0 it expands to C* + (r/3) Σ x_i³ + …, so C exceeds C* arbitrarily close to the edge state. Every nearby rest state has C = C* exactly, so C cannot return and the edge state is Lyapunov-unstable. My tiny runs (`c2_tiny_odes.txt`, section B) start n = 8, q = 1 at the edge with phase kicks of 0.05 and 0.2 that keep the winding, with C started both above and below C*. All four runs left by t = 3000 and settled at j = 1 with one negative bond (C 6.83, P 4.00). R4 and R6 (n = 8) used kicks of 1e-6. The escape is algebraic, with a time scale of order 1/kick, so their t = 2000 could not show it. Item 7's "nine units is the smallest" (with positive bonds) is consistent with this. Lean proves only the cases 9, 8 and 5 (lines 351-369), and 11.240 (27807) says so.

### 3.4 The trade, and a general no-go across settled states

**Check.** Per bond, c = (r/2) cos²ψ and p = (r cos ψ sin ψ)². Then 2c(r − 2c) = r cos²ψ · r sin²ψ = p. This is correct, and Lean `settled_trade` (554-556) proves it:

```
theorem settled_trade (r ψ : ℝ) :
    (r * Real.cos ψ * Real.sin ψ) ^ 2 = 2 * (r / 2 * Real.cos ψ ^ 2) * (r - 2 * (r / 2 * Real.cos ψ ^ 2))
```

The maximum at c = r/4 (ψ = π/4) and the stable branch c > r/4 (`stable_iff_capital_above_quarter`, 560) are also correct.

**General form (DERIVED by me; checked numerically; not in Lean).** Note that p = (dc/dψ)². This is not a coincidence. Take any ring in this class:
- a bond capital b(u, K) with ∂²_K b < 0;
- the write K̇_i = η ∂_K b;
- the pull f_i = −∂_u b(u_i, K_i);
- the phase law u̇_i = f_{i−1} − f_i.

Let c(u) = max_K b(u, K) be the reduced bond capital. Then:
1. dC/dt = η Σ(∂_K b)² + ½ Σ(f_i − f_{i−1})² ≥ 0, by the same summation by parts.
2. At a settled uniform state, f = −c'(ψ) by the envelope theorem, so p = c'(ψ)².
3. By a Schur complement, the constrained second-order form is negative definite iff c''(ψ) < 0, and has a positive direction iff c''(ψ) > 0 (for n ≥ 2).
4. Along the family of settled states, dp/dc = 2c'c''/c' = 2c''(ψ).

So on the stable branch dp/dc < 0 always, and p is stationary exactly at the stability edge. For the Hebbian bond, c'' = −r cos 2ψ and dp/dc = 2r − 8c, which is `settled_trade` differentiated. My scratch Lean checks this at line 18.

I tested it on a non-Hebbian bond, b = K(cos u + 0.3 cos 2u) − K²/(2r) − K⁴/12 (`c3_next_model.txt`, `c3b_followup.txt`):
- p = c'² holds to 2.5e-8.
- The sign of the top eigenvalue matches the sign of c'' at 30 of 30 lags.
- dp/dc = 2c'' holds to 1.2e-4.
- dp/dc < 0 on all 13 stable lags.

Consequence: "more stored order means less flow on the stable branch", together with "power is largest at the edge", is forced by the one-capital structure. The particular write law has nothing to do with it. Any model that is to close the loop across settled states has to break this structure. One way is a write that climbs a function different from the one whose phase slope sets the pull. Another is bonds that are not separable, for example coupled through a shared resource. A third is to target states that are not stationary. Literature not searched.

### 3.5 "Within one class, order and power rise together while bonds grow"

`corise` (469-471) is a per-bond inequality at a fixed lag:

```
theorem corise {r : ℝ} (hr : 0 < r) {ψ K₁ K₂ : ℝ} (h0 : 0 ≤ K₁) (h12 : K₁ ≤ K₂) (h2 : K₂ ≤ r * Real.cos ψ) :
    K₁ * Real.cos ψ - K₁ ^ 2 / (2 * r) ≤ K₂ * Real.cos ψ - K₂ ^ 2 / (2 * r) ∧
      (K₁ * Real.sin ψ) ^ 2 ≤ (K₂ * Real.sin ψ) ^ 2
```

It contains no time and no dynamics. Its docstring ("as the bonds grow … on the way to their settled size") is a reading of it.

R5 tests the exactly uniform family. There u never moves (all f equal), so the system is the single ODE K̇ = η(cos ψ − K/r), and C and P are monotone in K for trivial reasons.

My tiny check (`c2_tiny_odes.txt`, section C) starts n = 16 from a q = 1 twist plus Gaussian phase noise, with bonds at zero:
- C never fell, as the theorem requires.
- In 6 of 9 starts both C and P rose monotonically.
- In 3 of 9 starts that kept their class (j = 1 → 1), P fell on 539, 480 and 213 steps of 0.01. In one of them P peaked at 2.3497 at t = 8, above its settled 2.3431.
- In random-phase starts (section D) P fell on thousands of steps, and five of eight runs ended at P = 0. Those runs changed class, so they fall outside the claim.

So the sentence in 11.239 at 27745 ("Within one class, bonds growing from zero raise stored order and power drawn together") generalises from a reduced family. As a statement about trajectories it is **wrong in general**. It is true at a fixed lag (PROVED algebra) and for small perturbations most of the time (MEASURED, 6 of 9).

## 4. The Lean file as stated

All 26 node records exist (577-705). The headline theorems use only the standard axioms (my `#print axioms` on nine of them). Remarks:
- **Trivial identities dressed as results.**
  - `flow_stability_budget` (230-231) is sin² + cos² = 1 after cancelling r.
  - `power_edge` (450-452) is \|sin\| ≤ 1.
  - `first_order_cancels` (278) is −f Σx = 0.
  - They are true, and the node records mark the first two `.mathematics`, which is honest. "One budget" and "the self-writing form of `circulation_stability_circle`" are readings of a Pythagorean identity.
- **Node-title overreach.** `node_nine_units_flow`'s title (654) says "…; eight sit on the edge; five shed it". The decl `nine_units_flow` proves only the nine-unit part. `eight_units_edge` and `five_units_shed` exist (359, 366) but have no node records.
- **Docstring claims beyond the statement.**
  - `second_capital_ascent`'s docstring (495-497) says a deviation with positive second-order capital "is never brought back to zero". That follows for η ≥ 0 by integrating the identity, but it is not proved.
  - `bondForm_neg_iff`'s docstring (307-309) says "holds its flow up to a lag of an eighth of a turn", which is a trajectory reading.
  - 11.240 lists both as not proven (27806), so the record is honest. The docstrings are looser.
- **Coverage.** `UniformAt` (117-118) handles signs well. The linearisation (`linFlow`, 487) is written for the all-plus state only; signed states follow by gauge, not by proof. Non-uniform rest states, the claim that an odd number of negative bonds cannot be removed, basins, and the edge are all absent, as 11.240 says (27804-27809).
- **Honest scope.** The scope block (49-55) is accurate. Its line 54 says `power` is "a name for the flow's size, not a thermodynamic work rate". That is the correct position, and it is stricter than 11.238 item 3 and the "captured work" and "intake" wording in 11.239 and 11.240.

## 5. The numbers, and fairness of the R1-R9 scoring

I re-derived or recomputed every value in `check_r1_r5.txt` and `check_r6_r9.txt` that I quote. C*, P*, the turn rates, the linear rates, the factor tan ψ/(r cos ψ) = 3.154 for the R3 control, and P = 4.2788 at 25.71° for n = 7 all match.

| check | scored | my view |
|---|---|---|
| R1 | HIT | Fair and the strongest test: 5.5e-5 against a 1e-3 band, and C never fell. |
| R2 | HIT | Fair but weak. Exact rest states stay exactly put in floating point (drift 0.0), and C*, P* and the turn rate are formula evaluations. |
| R3 (q = 1 decays, q = 3 grows within 5 %) | HIT | Fair: 0.504 against 0.521 is 3.2 %. The fit window is fixed in the script, which was written before the output. |
| R3 control | MISS as worded | Fair, even strict. The script perturbs K and then freezes it (`ring_check.py` 44-50), so the ring settles at an offset. The substance, that the ring does not grow when the bonds are held, holds. The post hoc run decays at −0.037 against a slowest linear rate of −0.022. |
| R4 | no expectation | "Fell slowly" is a finite-time observation. The edge is unstable to small finite kicks (§3.3), and the 1e-6 kick could not show that by t = 2000. |
| R5 | MISS as worded for C | Strict. The fall is 3.6e-15 rounding after convergence. The real weakness is that R5 tests only the reduced uniform family (§3.5), and the later summary leans on it more than it can bear. |
| R6 | HIT | Fair. On n = 8 the reading "still unrelaxed" is an interpretation (§3.2, §3.3). |
| R7 | HIT for 7, MISS for 5 | Fair. |
| R8 | HIT | Fair: every run ends at a uniform state, \|j\| ≤ 2 lies within ≤ 3, and j = 0 is the mode with 105 of 200. |
| R9 | MISS | Fair. |

No miss was softened. The one generous sentence is in "What the numbers support" (27740): "Items 1 to 8 … at these settings". The numbers do not test:
- item 3 (the reading of P, and P = 0 for a two-way ring);
- item 6's slow-bond rate (R3 used the full linearisation);
- item 7's within-class co-rise beyond the scalar reduction.

## 6. The headline reading and "power drawn"

**"Not a loop that feeds itself."** Supported. The write K̇ = η(cos u − K/r) contains neither f nor P, so this is true by construction. The trade across settled states is PROVED for this ring and, by §3.4, structural for the whole one-capital class. Half of the loop exists trivially: P = Σ K² sin² u rises with \|K\| at fixed lags. The other half, intake raising order, is absent by construction.

**"A memory held in the topology."** Overstated. Here is what is conserved and what carries the flow:
- In the lifted coordinates Σ u_i is conserved exactly (Σ u̇_i = 0). The winding q is conserved while no difference crosses an odd multiple of π.
- The flow, however, is set by the class j. For a settled state, j = 2q − Σ k_i, where k_i counts the half turns that bond i sits off the lag. Bonds that sit half a turn off carry negative K and no share of the flow.
- In all four shedding end states in the outputs, the count of negative bonds equals 2q − j exactly (`c1_closed_form.txt` [7]):
  - n = 5: q = 1, j = 0, 2 negative;
  - n = 7: q = 1, j = 1, 1 negative;
  - n = 16: q = 3, j = 1 with 5 negative, and j = 2 with 4 negative.
- The ring of five keeps its winding and has zero flow.

So the write moves twist out of distributed lag, which carries flow, into antiphase bonds, which carry none. The surviving flow is held jointly by the topology (q) and the bonds' sign pattern, which the K field writes and can rewrite, as R8 shows with 115 of 200 classes moving. Topology alone does not protect it; stability does (4\|j\| < n). A fairer sentence would be: "the flow that survives is the initial twist, less what the write parks in negative bonds; it is held by the winding and the bond signs together".

**Is "power drawn" well defined, and who supplies it?** Only after three choices that the model does not make:
- (a) An overdamped mechanical embedding with unit friction, so that φ̇ is velocity and f is force.
- (b) The frame turning at ω. In that frame the coupler on bond i delivers f_i·(φ̇_i − ω) = f_i² ≥ 0 at every instant, and friction dissipates all of it. So item 3's "all of it dissipated" holds under this embedding.
- (c) Attributing that power to the one-way coupler. The coupler pulls unit i with no reaction on unit i−1, so it is an active element. The power comes from outside the (φ, K) system, from a supplier that is not modelled.

ω is no supplier. It cancels out of the (u, K) dynamics entirely, and its "drive" ingredient does nothing to C, P, stability or the classes. In the lab frame, with ω read as a constant torque against unit friction:
- the coupler's work is Σ f_i(ω + f_i) = P + ωΣf_i;
- that depends on the frame and is negative at a flowing state when ω < −f (scratch Lean line 23 states the algebra);
- the drive's work is ωΣ(ω + f_i).

In the phase-reduction reading (limit-cycle oscillators) there is no energy variable at all. So P is a well-defined function of the state, and its identities are PROVED, but "power drawn", "captured work" and "intake" are ASSERTED readings. The Lean scope line 54 is the correct statement. Item 3's "a ring driven both ways has P = 0" is true if P is the sum of squared net pulls per unit, and false if it is the per-bond sum. It is ambiguous and not proved.

## 7. The cleanest next model: a current-fed write (W1)

**State equations.** The model nests the present ring at μ = 0:

    u_i = φ_{i−1} − φ_i,   f_i = K_i sin u_i
    dφ_i/dt = ω + f_i
    dK_i/dt = η (cos u_i − K_i/r) + μ f_i sin u_i            (μ ≥ 0;  m := μ r / η dimensionless)

**Reading.** μ f_i sin u_i = μ f_i²/K_i, so the feed adds μ f_i² to d(K_i²/2)/dt. That is, the bond banks in proportion to the power it delivers in the ω-frame (f_i·(φ̇_i − ω) = f_i²). The current now feeds the write. Equivalently, the write climbs C_m = C + (m/2r) P while the pulls still descend C. That breaks the one-capital structure of §3.4, which is exactly what evades the no-go. It also means C_m is not a Lyapunov function in general, so oscillations are possible.

**Closed forms (DERIVED by me; checked by eigenvalues, no dynamics; `c3_next_model.txt`, `c3b_followup.txt`, `c4_w1_predictions.txt`):**
- Settled uniform states: K* = r cos ψ /(1 − m sin²ψ), f* = K* sin ψ, P* = n f*².
- Uniform mode (bond runaway): stable iff m sin²ψ < 1.
- Ring modes with slow writes: the rate is −(η/(r cos²ψ))(cos 2ψ + m sin²ψ), so they are stable iff sin²ψ < 1/(2 − m). At η = 0.01 the eigenvalue boundary matches this for m = 0, 0.5, 0.9, 1.0 and 1.5: for example, 54.9° against 54.7° predicted at m = 0.5.
- Fast writes break this. At η = 0.5 with m ≥ 0.9 on a ring of 64, an oscillatory instability of the longest ring mode (k = 1, eigenvalue about 0.005 ± 0.21i) appears at 13-20°. This is a travelling write wave that the present ring cannot have.
- Across stable settled states the power always peaks at the stability edge again. The trade persists for m < 1: alignment K cos ψ and C_m fall as P rises. It flips for m > 1: alignment, C_m and P rise together, but K* diverges at sin²ψ = 1/m (K* = 58.9 at the last stable lag computed for m = 1.5).
- Small-ring predictions (linear) for a whole winding with positive bonds:
  - n = 7 (51.4°) sheds at m = 0 and is predicted to hold at m = 0.5 (rate −0.050 at η = 0.5).
  - n = 5 and n = 6 hold at m = 0.9 (rates −0.013 and −0.081).

**W1s.** Add a saturating cost, −η K_i³/(r K_s²), so that K stays bounded for m > 1.

**Supply variant (optional, answers "who supplies").** Make the coupler draw from a store S: Ṡ = σ − Σ f_i² − λS, with the pull scaled by S/(S + S₀). The intake is then a real budget σ, and "order raises intake" becomes a statement about how a fixed supply is shared.

**What would count as closing the loop.** Each point should be preregistered before any number is read.
- **L0, nesting.** At μ = 0 the 11.239 numbers come back exactly.
- **L1, causality of the feed.** The settled K* exceeds the μ = 0 value by 1/(1 − m sin²ψ). Knocking out the feed term returns K to r cos ψ at rate η/r.
- **L2, closure across settled states (the real test).** On one ring (fixed n), two stable settled states reached from generic starts with a nonzero basin share in an R8-type sweep, such that the one with more stored order also draws more power. Stored order must be measured by a quantity fixed in advance and independent of the model, such as Σ K_i cos u_i. C_m must not be used, because it contains P. W1 predicts this fails for m < 1 and holds for m > 1 with slow writes: a sharp, falsifiable threshold.
- **L2′, a weaker closure.** The feed lets the ring hold a flow that the passive write sheds, as in the n = 7 and n = 5 predictions above.
- **L3, loop gain.** The response of the settled P to small steps in m matches 1/(1 − m sin²ψ)².
- **L4, boundedness and the full stability map.** With saturation, the co-rising states stay bounded and stable at the η actually used. The fast-write oscillatory instability has to be mapped, not assumed away.

## 8. Misses and contradictions, plainly

1. Item 7 and 11.239 (27745): "within one class … rise together" is true at a fixed lag and on the scalar uniform family. As a trajectory statement it is **not general**: P was non-monotone in 3 of 9 perturbed starts that kept their class.
2. 11.239 (27740): "Items 1 to 8 … supported by the numbers" is too broad for items 3, 6 (the rate) and 7 (the co-rise).
3. 11.239 (27742): "against cos ψ > 0 when they are held" conflates bonds held at their settled value, where every twist is linearly stable, with a fixed positive gain.
4. 11.239 (27748-27749): "a memory held in the topology" is overstated. The surviving flow equals the winding less the twist parked in negative bonds, and the K field writes the latter.
5. 11.238 item 3: "power drawn … all of it dissipated" holds only under an added embedding and frame. The supplier is unmodelled and ω is inert. P = 0 for a two-way ring depends on how P is defined.
6. The record never mentions the non-uniform rest states (u_i ∈ {a, π/2 − a}). They are saddles in my examples, and for n ≥ 3 by a second-order argument. At the edge they form a family with C = C*, so the n = 8 "still unrelaxed" reading is not established.
7. The edge cos 2ψ = 0 is unstable to small finite kicks (n = 8, kicks of 0.05 and 0.2, 4 of 4 runs shed to j = 1). R4 and R6's 1e-6 kicks could not show this.
8. Lean: the title of `node_nine_units_flow` claims the eight- and five-unit results, which belong to theorems without node records. `flow_stability_budget` and `power_edge` are Pythagorean identities.
9. Not found: any Lean statement of trajectory stability, of basins, of the gauge parity claim, or of where a shedding ring stops (as 11.240 says).
