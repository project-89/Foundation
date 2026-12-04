# Wave 26 R3 audit (dual-family, read-only): `exp/wave26-factual-oscillator-laws` @ `1230c18cd`

## 1. Verdict

**APPROVE: 0B / 0S / 0m.** The single remaining R2 minor (`m1`) is closed, the O1/O2 wording now matches the formal statements, there are no regressions, and every kernel and tool check passed live.

## 2. R2 `m1` closure evidence

**Scope:** HEAD is `1230c18cd`, the working tree is clean, and the R2→R3 diff is exactly `+13/-6` in one file, as stated.

**The statement now has the missing conjuncts (L1832–1840).** The Turn-2 recovery branch (`Q₂ < Q_crit`) carries the same 6 conjuncts as the Turn-1 and Turn-2 persistence branches:
1. `g_n2 < g_v2`
2. the `loheRHS` ODE: `∀ τ, HasDerivAt q₂ (loheRHS …)`
3. the energy derivative: `HasDerivAt (twoOscMotherEnergyW26 …) (-‖loheRHS‖²)`
4. strict dissipation: `-‖loheRHS‖² < 0`
5. `re → 1`
6. `imI → 0`

**The proof (L2034–2035) uses the right fields in the right direction.** It is `⟨hg2_gt, hpack2.ode, hpack2.energy_deriv, hpack2.gt_diss hg2_gt, hpack2.gt_re_lim hg2_gt, hpack2.gt_im_lim hg2_gt⟩`.
- `twoOsc_core_w26 … g_v2 g_n2` sets `g₁ = g_v2` and `g₂ = g_n2`.
- So `gt_diss : g₂ < g₁ → …` takes `g_n2 < g_v2` exactly. The `gt_*` vs `lt_*` choice is correct for the recovery regime.

**The branch is not vacuous:**
- Theorem 4(c) already witnesses the premise with `λ=1/4, κ=1, d=1`, giving `Q₂ = 1/4 < Q_crit = 1/2`.
- I also ran a probe through stdin only (nothing written to the repo). It instantiates part (b1) at those parameters, fires the recovery branch, destructures exactly 6 conjuncts and applies `hdiss 0`. Result: EXIT 0, `NONVACUITY_PROBE_OK`.

**O1 (Theorem 5 header) is accurate.**
- The convex-weighted `loheRHS` coupling is in Part 5(c).
- `empMean`'s `-σ²/k` comes from 5(b)(ii), which states `x_bar = weightedMean (1/k)` and has a `2 ≤ k` strict-beating clause.
- `k ≥ 2` is exactly what 5(c)'s `w i < 1` needs at `w ≡ 1/k`.

**O2 (Theorem 4 b3 scope) is accurate.**
- `slCompField` is a signed real field, so "phase 0/π invariant subspace" is right.
- The Spine identity is stated with `ha : ∀ i, 0 ≤ a i` through `realSpineState`, so "holds on the nonnegative orthant" matches the formal hypothesis.

**No regressions.** This is a leaf module: only `Foundation.lean` imports it, and nothing outside the file uses Theorem 4. Changing the statement from 3 to 6 conjuncts therefore cannot break anything downstream.

## 2b. Live kernel and tool results

| Check | Result |
|---|---|
| `lake env lean <file>` (fresh) | **EXIT 0**, empty output: **0 errors, 0 warnings** (22 s) |
| `#print axioms`, all 5 theorems | each `[propext, Classical.choice, Quot.sound]` |
| `collectAxioms` vs. the 3-axiom allowlist | nothing outside it on any of the 5 |
| `ci.type.getUsedConstants` | **0 `_private.`** and 0 forbidden (`sorryAx`, `ofReduceBool`, `ofReduceNat`, `trustCompiler`) in types; 0 forbidden in proof values; all 5 are `thmInfo`; **`ALL_5_OK=true`** |
| Spine roots in theorem types | T1, T2, T3, T5 contain `loheRHS`; T4 contains `loheRHS`, `slCanonFlow`, `inhForce` and `inhEnergy` |
| Forbidden-token grep (file and `+` diff lines) | no matches for `sorry`, `admit`, `native_decide`, `axiom`, `opaque`, `implemented_by`, `extern`, `unsafe`, `partial` or `decide`; the only `set_option` is the linter one |
| `PYTHONDONTWRITEBYTECODE=1 ./foundationctl check --strict` | **EXIT 0**, 0 WARN, 0 FAIL: `PROGRAM CHECK PASS: 31 claims, 21 packets, 2542 events, 18 organs, 2650 Lean nodes` |
| Mutation check after all runs | `git status --short` empty, HEAD still `1230c18cd` |

The stdin audits fed in the R3 source text plus the audit commands, so they elaborate directly from the R3 source and don't rely on the existing `.olean`.

My first audit `#eval` failed on a type-inference bug in my own snippet, not in the R3 source. I fixed it and reran, and the rerun is the passing result above.

What was not run: I did not run interpreted `GenViews` (forbidden) and did not do a whole-repo `lake build`. The stdin audit repeats GenViews' axiom-allowlist and private-constant checks for these 5 theorems. Scratch logs went to `/tmp/w26r3_*.out`, outside both protected trees; nothing was written in the worktree or in `foundation/`.

## 3. Merge readiness for `Foundation/main`

**Ready to merge.** Opus closes at R3 with **APPROVE (0B/0S/0m)**: all 19 R1 findings and R2 `m1` are resolved, with live checks behind each point.

Neon's R2 APPROVE was given at `2badfd858`. The R3 change after it only adds conjuncts to one already-approved branch and edits docstring wording. If your merge protocol requires both reviewers to approve the exact merge commit, Neon should re-confirm at `1230c18cd` first. From this audit, nothing blocks the merge.

One cosmetic note, not counted in the tally: the Theorem 4 `NodeMeta` title string still says "real 3-mode amplitude **manifold**", while the header now says "invariant subspace". Both are mathematically correct.
