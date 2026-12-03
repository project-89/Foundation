Warning: this sign-in can end at any time from now until 2026-12-06. Renewing it does not move that date. Run claude auth login now, or use claude setup-token for unattended jobs.
# Wave 25 R2 referee report: `a9ba168c5` vs R1 `c63776a15`

**Verdict: APPROVE (0B / 0S / 0m)**

Every R1 finding is resolved: my S1, S2 and m1–m9, plus the two Neon items in your brief. I found no new regressions. I changed nothing in the repository; all probes ran in `/tmp/w25r2/`.

File under audit: `wt-wave25-lean-laws/Foundation/Rung0_Substrate/ContinuousLanguageConservationAndEquivarianceLaws.lean` (line numbers below are "L"). The commit touches only this file and `generated/registry.yaml`.

## R1 closure verification

| ID | What R1 asked for | What R2 has | Status |
|---|---|---|---|
| **S1** | Thm 4(c) clauses (iii) and (iv) compare `routedAlign` against `staticAlign` for every orthogonal `R_bar`. Label the `rot45_2` case separately. | (iii) L2280–2291 covers every `R_bar` in O(2) for `M_rot2`: `g_routed = 2`, `g_static ≤ √2`, `g_static < g_routed`, plus the ODE, energy derivative, dissipation and limits. (iv) L2303–2314 covers `M_anti2` for any matrix `R_bar` (`staticAlign = 0`), which is broader than O(2). The `static_opt_symmetry_tie` is a separate conjunct (L2293–2301). The old per-regime frozen tie is gone. A probe with a reflection (det −1) compiles. | ✅ CLOSED |
| **S2** | A SCOPE paragraph disclosing scalar drive injection and margin→μ coupling. Non-empty `imports` in all 4 records and in the registry. | Spine coupling paragraph at L83–91. Non-empty `imports` at L2450, L2457, L2464 (2 entries), L2471. My script compared the Lean records to `registry.yaml`: title and imports match exactly for 4/4 nodes. This uses the field as `Meta.lean:58` defines it ("modelling correspondences"). | ✅ CLOSED |
| m1 | Thm 1(b) exports the `condContentMean` derivative and `0 < condContentVar` | L868 `HasDerivAt (condContentMean …) (condContentVar … β) β`; L870 `∀ β, 0 < condContentVar` (under the non-constant-energy hypothesis, where it holds). Probe instantiates both on the Fin 3 witness. | ✅ |
| m2 | Thm 1(a) exports non-collapse when `E c ≤ 0` | L851–852 `(∀ c ∈ Fᶜ, E c ≤ 0) → ∀ β ≥ 0, P_F ≤ Q_F(β)`. The proof bounds `Z_C ≤ P_C`, so the denominator is at most 1. Probe with `E = ![0,-1,0]` compiles. | ✅ |
| m3 | Thm 3(b) bound is strict: `< exp(−κ₊)` | L1763–1764 is strict and the `≤` duplicates are removed. | ✅ |
| m4 | Thm 3(a) states the `withinClassPoEDist` ratio identity explicitly | L1741–1750: the ratio equals `(p c_new / p c_tr)·exp(β ΔE)`, so `contentZ` and `P_C` cancel. Also `1 < ratio ↔ δ + (ℓ_tr − ℓ_slot) < βΔ`. | ✅ |
| m5 | Thm 3(c) exports the `radialRate` derivative and `twoOscMotherEnergy` | `HasDerivAt radialRate` at `rhoPlus` with negative slope (L1801–1804). Energy derivative on all 4 trajectories (L1786, L1793, L1834, L1842). ODE added for the unlifted and polarity trajectories. | ✅ |
| m6 | Unlifted and lifted regimes compete against the same `−ε` | Hypothesis `ℓ_slot ≤ −ε` (L1772); `g_tr = classLiftedLogScore (−ε) …`; exported `g_tr = g_tr_raw` (L1783). A probe with Λ=20, ε=1, ℓ_slot=−2, δ=1, β=2, Δ=3 shows the hypotheses can all hold together, with `μ_lift > 0` and `μ_unlift < 0`. | ✅ |
| m7 | Honest terminology | Header, section banners, docstrings and all 4 titles now say "logistic Z₂ gating", "O(D)-invariant readout of covariant `s•e_pol`", "coordinate-0 payload model for bit-packed rows", "floor-lifted margin clearance" and "zero log-ratio freeze". Thm 2 adds the explicit `s = 1 ∨ s = −1` sign equivalence (L1329–1331). | ✅ |
| m8 | Remove redundant conjuncts; export `frobInner Q R ≤ D` in Thm 4(a) | Ceiling with equality iff `R = Q` exported at L2209–2211 (probe compiles). Removed: Thm 1(a) `≤` duplicate, Thm 1(c) `F.Nonempty ∧ Fᶜ.Nonempty`, Thm 3(b) `≤` duplicates, and unused `frobInner` facts in the witness lemmas. | ✅ |
| m9 | Accurate split of direct vs proof-internal upstream symbols | L63–74 separates the symbols that appear in theorem statements from those used only in Section 0 helpers. I checked each entry against the code; all are accurate. | ✅ |
| Neon (Thm 3) | `radialRate` derivative and `twoOscMotherEnergy` | Same as m5. | ✅ |
| Neon (Thm 4) | `frobInner Q R ≤ D` | Same as m8. | ✅ |

Neon's m1–m4 (named in the commit message) were not itemized in your brief, so I didn't check them one by one. The full diff review found no open defects.

## Regression check (no new findings)

- **Thm 2 sign iff:** now restricted to s ∈ {±1}, but the retained `dot = s` conjunct (L1328) implies the old version for all s, so nothing is lost.
- **Thm 3(c):** the general `ℓ_tr` was dropped in favour of `−ε`, as m6 asked. The general `ℓ_tr` comparison still holds at the score level in Thm 3(a).
- **Thm 4(b):** the `M_anti2` clause lost its `IsOrthMat R_bar` hypothesis, which makes it more general.

## Non-blocking notes (not counted)

1. `hfloor_le` is computed but never used at L1872 and L1921. No warning fires; it's dead code.
2. Declaration names (`classLiftedLogPrior/Score` and the theorem name) still say "class_lifted" while the prose says "floor-lifted". These are stable identifiers, and the docstring at L1530 explains the meaning.
3. The new `modelling-bridge:` prefix sits alongside the existing `modelling correspondence:` (8 entries) and `modelling-correspondence:` (5) in the registry. The field is free-form, so this is only vocabulary drift.
4. A few conveniences can be derived from neighbouring conjuncts, such as Thm 1(b)/(c) `0 < classMass F r_norm` and Thm 4(b) `static < routed`. These were not what m8 targeted.

## Live command receipts

| Check | Result |
|---|---|
| `git status -s` (before, after) | 0 lines. Ignored files were also unchanged across the `foundationctl` run. HEAD is `a9ba168c5`. |
| Source file hash | `6622e784…127ef49`, identical to the committed copy |
| `git diff --stat c63776a15..a9ba168c5` | 2 files, +396 / −284 |
| `lake env lean <file>` | No output (0 warnings, 0 errors), EXIT=0, 56 s |
| `#print axioms` on a /tmp copy, all 4 theorems | `[propext, Classical.choice, Quot.sound]` for each; EXIT=0 |
| Grep for `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `opaque`, `implemented_by`, `extern`, `/Users/` | 0 matches |
| `PYTHONDONTWRITEBYTECODE=1 ./foundationctl check --strict` | `PROGRAM CHECK PASS: 31 claims, 21 packets, 2542 events, 18 organs, 2645 Lean nodes`; 0 WARN; EXIT=0 |
| Registry vs `NodeMeta` (my script) | 4/4 titles and imports match exactly; all `root: rooted`, `sorry: false`, same axiom basis |
| Non-vacuity probes (`/tmp/w25r2/probe2.lean`) | EXIT=0. The only warning is an unused simp argument in my own probe code. |

I tried to save a short summary to the plan file, but the permission classifier denied the write, so this report exists only in chat.
