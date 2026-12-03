Warning: this sign-in can end at any time from now until 2026-12-06. Renewing it does not move that date. Run claude auth login now, or use claude setup-token for unattended jobs.
# Wave 25 referee report: `ContinuousLanguageConservationAndEquivarianceLaws.lean` (c63776a15)

## Verdict: **REVISE**: 0 Blockers / 2 Substantive / 9 minor

The Lean proofs are sound. All four theorems compile from source with no warnings, depend only on `[propext, Classical.choice, Quot.sound]`, and contain no `sorry`. Their hypotheses can all be met, the registry entries are consistent, and the strict check passes. Revision is needed because two of the claims say more than the Lean types prove.

## Substantive issues (S)

**S1. In Theorem 4(c), the drives labelled "routed" come from a static operator.**
Lines 15–19, 49–53, 138–140, 2179–2208, and the end of the registry title.
- In clause (iii), the drives are `g_r1 = ⟨M₀,M₀⟩ = 2` and `g_r2 = ⟨M₁,M₀⟩ = 0`. That is how the single static operator `I` (which is `M_rot2 0`) scores on each regime (probe P1). Real routing would use `M₁` for regime 1, giving `(⟨M₀,M₀⟩,⟨M₁,M₁⟩) = (2,2)`. That is a tie, and it freezes exactly like R_45 does (P2).
- The static `I` that produces the "routed" `(2,0)` actually scores worse than R_45 on the Weld‑2 objective: `staticAlign I = 1 < √2` (P3).
- In clause (iv), the static comparator `rot90_2` is hand-picked. In the antipodal case every `R_bar` is equally optimal (`staticAlign ≡ 0`). That set includes `I`, which gives the same `(2,−2)` pair that is labelled "routed" (P4).
- The Lean statements are true. But the reading "context-routed operators dissipate while the static optimum freezes" (docstring, SCOPE, comments, title) is not what they show.
- **Fix:** rename `q_routed`, rewrite the narrative, or replace these clauses with a real routed-versus-static drive.

**S2. The link to the upstream Spine is only scalar drive injection, so "ROOTED DIRECTLY" (said 4 times) overstates it.**
Lines 1–53, 183–213, 1315–1323, 1435–1436, 1699–1738, 2156–2165.
- Every `loheRHS` and `slCanonFlow` conjunct is a generic upstream fact applied to scalar inputs. The language laws only supply two reals, and only their order matters. The same dissipation holds for any reals `b < a` (P5).
- Theorem 2(c)'s "equality of trajectories, vector fields and energy across O(D) transfers" is just equal inputs giving equal outputs (`rw [hg1, hg2]`).
- Theorem 3(c) uses the score margin as the Stuart–Landau parameter `μ`. That is a modelling choice, yet `imports: []` is left empty. The earlier PathHazard wave declared a similar model import.
- The `.rooted` gate (`Tools/GenViews.lean:238-267`) only checks whether a spine object is mentioned somewhere, so it cannot catch this.
- The upstream objects are genuinely used, not re-proved, and appear in each type at L854, L1321, L1711 and L2160. The issue is how the depth of the link is described.
- **Fix:** add a SCOPE line saying the Spine coupling is drive injection, and declare the score→drive and margin→μ choices in `imports`.

## Minor issues (m)
- **m1** (L85, L2342): "via d⟨E⟩/dβ = Var_β[E]". The derivative is only in the private lemma at L616; the theorem itself only states strict monotonicity.
- **m2** (L80–81): "If E c ≤ 0 for every c, collapse does not occur" is stated as a result but never proved.
- **m3** (L120): SCOPE claims a strict `< exp(−κ₊)` when P_N ≤ P_A, but part (b) at L1690–1691 only proves `≤`. The registry title correctly says `<=`.
- **m4** (L117): "probability-ratio identity inside a within-class normalized PoE". L1673–1676 is a plain ratio of unnormalized weights at the floor; `withinClassPoEDist` never appears.
- **m5** (L44–46, L1719–1722): "linearly stable" is stated only as the number `−2ρ₊√(4μs) < 0`. The derivative statement that gives it meaning is proved at L303–305 but not included in the theorem.
- **m6** (L1699–1709): the unlifted prior `−ε` and the lifted prior `ℓ_tr` of the train collocation are independent parameters. P7 accepts ε = 1 with ℓ_tr = 5, so "the same token under both regimes" is not enforced.
- **m7** (names that say more than definitions do):
  - "Z₂ polarity conservation": nothing is conserved; it is a logistic gate.
  - "covariant Z₂ polarity readout": it is `s‖e‖²`, which is invariant rather than covariant, and `s` can be any real, not just ±1 (P9).
  - "bit-packed": this is just reading coordinate 0.
  - "Λ-independent clearance": true by the definition of `max`; the proof is `linarith`.
  - Theorem 1(c) function-token freeze: `log(p/p) = 0` by definition.
- **m8** (redundant conjuncts):
  - `≤` copies of strict bounds at L805–807, L1689 and L1695.
  - `F.Nonempty ∧ Fᶜ.Nonempty` at L845.
  - "universal non-negativity" (L131 and the title) only holds given the assumed per-regime domination at L2120–2122.
- **m9**: the inventory at L54–63 leaves out `twoOscAmp1` and `twoOscAmp2`, which are unfolded at L242–243. L41–44 lists lemmas used only inside proofs as "direct appearance" in Theorem 3's type.
- **Note (not counted):** the upstream call at L209 pins every universe to `.{0,…,0}`, so it will break if the upstream signature changes.

## Edge cases checked, no defect found
- **k = 0:** `contextCov` is 0, `M = λI`, and the theorem still holds.
- **det Q = −1:** `IsOrthMat` allows reflections, consistent with the O(D) claims. The witnesses are proved to have det = +1.
- **Negative β:** Theorem 1(a) and 1(b) hold for every real β. Part (c) requires β > 0.
- **Zero probabilities:** excluded by `IsPosSimplex` / `0 < P_N, P_A`, as SCOPE says.
- **Degenerate dimensions:** D = 0 or K = 0 make the hypotheses impossible to meet, which is harmless.
- **Denominators:** the denominators of `Z`, `polZ` and `spdSenseAlign` are proved positive wherever they are used.

## Live receipts
| Check | Result |
|---|---|
| `git status --porcelain` before and after | 0 lines; HEAD `c63776a15` |
| `#print axioms` on the 4 theorems plus upstream `autonomous_freeroll…` | `[propext, Classical.choice, Quot.sound]` for each |
| Fresh `lake env lean` on the module source (no `-o`) | EXIT 0, no warnings, 28 s |
| Grep for sorry, admit, axiom, native_decide, unsafe, implemented_by, partial def, extern, opaque, maxHeartbeats, linter-off | 0 hits |
| Probes P1–P10 via `lean --stdin` | All EXIT 0. P6 and P10 show Theorem 3(c)'s hypotheses can be met; P8 does the same for Theorem 4(c)(i). |
| `PYTHONDONTWRITEBYTECODE=1 ./foundationctl check --strict` | PASS: 31 claims, 21 packets, 2542 events, 18 organs, 2645 Lean nodes |
| `registry.yaml` diff | +4 nodes, count 2641→2645, sorted correctly, allowed axioms only, `sorry: false`, titles match the source |
| `Foundation.lean` diff | One added import line |

**Not run:** `lake exe gen_views`, because it writes into `generated/`. That the `.rooted` gate passes is inferred from `loheRHS` appearing directly in each theorem type. The plan file wasn't saved because the Write tool is disabled in this session; this report is the full output.
