## Verdict: **REVISE** — (0B / 2S / 9m)

The build and trust boundary are clean, and nothing found makes a Lean statement false. The two substantive findings are both in Theorem 4(b3): the docs call a number an eigenvalue when it is twice the eigenvalue, and they claim "full 3D linear stability" that the Lean statement doesn't prove. The minors are hypotheses that are never used, one statement that is empty for some inputs, a private name inside a registered statement, and labels that say more than the proofs.

(Plan mode note: there was no Write or ExitPlanMode tool in this session, so the report is here and no plan file was written. No repository file was touched. The only files created are probe files in `/tmp`.)

---

### Live receipts

| # | Check | Result |
|---|---|---|
| R1 | `git rev-parse HEAD` / `git status --short` / `git diff main..HEAD --stat` | `78f7df66e…` on `exp/wave26-factual-oscillator-laws`; worktree clean; 3 files changed (+2206/−1): `Foundation.lean` +1 import, the module +2164, `generated/registry.yaml` ±42. Same footprint as Wave 25's lean commit `c63776a15`. |
| R2 | grep for forbidden tokens | Only hit is L163 `set_option linter.unusedVariables.analyzeTactics true`, which makes the linter stricter. No `sorry`/`admit`/`axiom`/`native_decide`/`unsafe`/`opaque`/`implemented_by`/`extern`/`maxHeartbeats`/`/Users/`/`linter.*false`. |
| R3 | `lake env lean Foundation/Rung0_Substrate/FactualCap….lean` | No output at all (0 errors, 0 warnings), `EXIT=0`, 54.6 s. |
| R4 | `#print axioms` on all 5 theorems via `--stdin` | All 5 report exactly `[propext, Classical.choice, Quot.sound]`. |
| R5 | `PYTHONDONTWRITEBYTECODE=1 ./foundationctl check --strict` | `PROGRAM CHECK PASS: 31 claims, 21 packets, 2542 events, 18 organs, 2650 Lean nodes`. I read `cmd_check` first: it only validates. |
| R6 | registry vs. source (`python3 -I` comparison) | `node_count: 2650` matches 2650 rows. All 5 rows' `title`, `imports` and `root` are byte-identical to the `NodeMeta` records at L2129–2162; `kind: proven`, `rung: 0`, and the axioms match R4. |
| R7 | Spine reachability (`getUsedConstants` on each theorem's type) | Each of the 5 types names `Foundation.Rung0.loheRHS` directly. Theorem 4 also names `SpineStuartLandau.slCanonFlow` and `SpineInhibition.inhEnergy`. All three are in `GenViews.spineRootedObjects` (L135–236), so the `.rooted` flags are real and don't depend on the known bare-`Coupling` loophole. |
| P | `/tmp/w26_probes.lean` (P1–P6) | Compiles with 0 errors. The individual probes are cited in the findings below. |

---

### Substantive

**S1 — Anti-symmetric "eigenvalue" is off by a factor of 2** (`reset_oneshot_c0_argmax_equivalence_vs_recurrent_oscillator_separation`, part b3)
- The scope docstring at L138–140 says the theorem exports "linear-stability **eigenvalues** along … anti-symmetric splitting (`-4 (1 - γ) μ / (1 + γ) < 0`)". L1544 and the registry title list the same value next to the radial `-2 μ`.
- What Lean proves at L1631–1635 is the derivative of the difference `F₀ − F₁` along `(δ, −δ, 0)`. That difference equals **2λ**, not λ.
- Probe P3 proves the actual eigenvector property. `HasDerivAt (δ ↦ F₀(r₀+δ, r₀−δ, 0)) (-2(1-γ)μ/(1+γ)) 0` holds, and so does `HasDerivAt (δ ↦ F₁(…)) (+2(1-γ)μ/(1+γ)) 0`. So the eigenvalue on `(1, −1, 0)` is **−2(1−γ)μ/(1+γ)**.
- The two numbers are also normalised differently. The radial `-2μ` is a single-component derivative, while the anti-symmetric value is a difference of two components.
- The witness at L1653 hard-codes `-(4/3)`, but the eigenvalue at (μ, γ) = (1, ½) is `-2/3`.
- The sign, and so the stability conclusion, is unaffected.

**S2 — "Full 3D linear stability" is claimed but not proved** (same theorem, L1627–1643)
- The claim appears in the header at L21 ("WITH FULL 3D LINEAR STABILITY"), in the theorem docstring at L1543–1545 ("exported 3D Jacobian `HasDerivAt` linear stability"), and in the registry title.
- What the statement actually gives is three scalar directional derivatives:
  1. Only component 0 along `(1, 1, 0)`. Components 1 and 2 along that direction are not stated.
  2. `F₀ − F₁` along `(1, −1, 0)`. Neither `F₀ + F₁` nor `F₂` along that direction is stated.
  3. `∂F₂/∂z` on the slice where the first two modes sit at the equilibrium.
- The off-block Jacobian entries are never proved: `∂F₀/∂z`, `∂F₁/∂z`, `∂F₂/∂x`, `∂F₂/∂y`. Without them you can't conclude that the Jacobian is block-diagonal or that these three directions are eigenvectors. There is no `fderiv` or Jacobian object and no statement about the spectrum.
- Probe P4 proves `HasDerivAt (z ↦ F₀(r₀, r₀, z)) 0 0` in a few lines, so this is quick to close.
- The scope note at L141 disclaims global convergence, but not this local gap.

### Minor

- **m1 — `1 ≤ p` is never used** (Thm 1(b), L501). The proof throws it away at L605 (`intro … p _ lam j₀`). The docstring reason at L102–103 ("avoiding degenerate `p = 0`") is attached to the wrong clause. Probe P1 proves `capPenalty 0 lam u V = 0` for **every** `u`, so the p = 0 degeneracy affects the off-episode bound clause (L507), where `p` is unrestricted and the bound becomes `0 ≤ 0`. Self-penalty is zero at every p.
- **m2 — Unused hypotheses and an unconnected Q₂ in (b1)** (Thm 4(b1), L1569–1570). The proof discards `0 < α_Q` and `dip_n < dip_v` at L1715 (`hκ _ hd hEnEv _ hflip`). Probe P2 shows the reversal with α_Q = −2 and dip_n > dip_v.
  - `hflip` (L1570) is the conclusion `g_v1 < g_n1` once `Q₁ = κd` is unfolded.
  - The leak rate λ never affects any score: `Q₁ = κ·d` doesn't depend on it.
  - The Q₂ facts at L1580 feed no score and no drive, so "recurrent persistent" has no Lean content in (b1).
- **m3 — Thm 5 is empty for k > D, and its labels exceed the Lean.** With σ ≠ 0 there are no k pairwise-orthogonal equal-energy noise vectors when k > D. Probe P5 proves this for D = 1, k = 2. The scope text at L147–151 doesn't disclose it. Separately:
  - "Coherence-weighted" doesn't match the unweighted `empMean` at L754–755.
  - "Variance" is used for a deterministic Pythagorean identity.
  - "Procrustes" is used for an arbitrary linear isometry; no optimisation step is formalised.
- **m4 — Private name inside a registered statement** (Thm 4, L1619): `let haStar := coActiveEq_nonneg μ_shared γ`. Probe P6 shows `_private.…coActiveEq_nonneg` among the constants the type uses. Downstream modules can't restate (b3) word for word. `reachesSpine` skips names without the `Foundation` prefix, which is harmless here only because `slCanonFlow` is also present.
- **m5 — Rotation invariance covers only the lag-0 comparison** (Thm 2(d), L893–898). Nothing defines `g_lead2_Q` or `q_lead2_Q`, but L839–840 and the registry title "(d) … exact O(D) trajectory invariance" read as covering both comparisons.
- **m6 — The junction "tie freeze" carries no information** (Thm 3(d), L1189–1196). `q_junc` compares `g_junc` against a literal 0. Since `g_junc = 0`, this is the generic `twoOscAmpQuat r₁ r₂ 0 0` equal-drive tie and says nothing about `u_junc`.
- **m7 — Thm 4(c) witness is unconnected** (L1652–1653). These are numeral identities, not instances of the `HasDerivAt` or drift clauses at (μ, γ, μ₃) = (1, ½, ½). L1653 also carries over the S1 error.
- **m8 — Docstring notation errors.** L10 and L833 write `(1/β)•(K_j − α•K_0)`. With `K_0 = α k_topic + β φ₀`, that expression equals `α(1−α)/β·k_topic + R^[j]φ₀ − αφ₀`, which is not `R^[j] φ₀` when α ≠ 0. The Lean anchors on `k_topic` (L745, L846), and the registry title gets it right. Also, "strictly O(D)-equivariant" (registry titles for Thm 1(b) and 3(a)) describes plain invariance.
- **m9 — Third private copy of the tie-freeze lemma.** `twoOsc_tie_freeze_w26` (L228) duplicates `_w24` (PathHazard L252) and `_w25` (ContinuousLanguage L254). It should become one shared public lemma. This also sits awkwardly with the header's "zero duplicate ODE re-proving" (L68).

### Not counted: clauses whose conclusion is a hypothesis after one rewrite

These are honestly scoped and correctly proved, but thin:
- Thm 1(a): sum of two inequalities.
- Thm 2(b): `< 1` is exactly the `⟨Rφ₀, φ₀⟩ < 1` hypothesis.
- Thm 3(b): the centered separation is `hpred`/`hnoun`.
- Thm 4(b1): `hflip`.
- The Wave-25 composition in Thm 1(b) works for any energy function `E`; the cap penalty plays no role in it.

### What R2 needs

1. Fix S1: either restate the eigenvalue as −2(1−γ)μ/(1+γ) with the component-wise `HasDerivAt` pair from P3, or call the −4 value the slope of the difference. Correct the witness at L1653.
2. Fix S2: add the missing off-block derivatives (P4 pattern) plus the component-1 and component-2 radial derivatives, or downgrade the "full 3D" wording.
3. Address m1–m9: drop or use the dead hypotheses, make `coActiveEq_nonneg` public or inline it, add the lead-2 rotation invariance, and disclose k ≤ D.

The probe file is in `/tmp`:
- `w26_probes.lean` — P1–P6, the findings probes
