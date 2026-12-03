# d445 referee audit: **REJECT — 3B / 5M / 8m**

The bookkeeping is clean: lock, statistics, parity and dev-grid reproduction all hold up live. The physics claims don't survive counterfactual probes. Two of the three blockers are the d443 blockers in a new form: the salience shortcut moved from input norm to a pre-known subspace, and the SO(64) wire is still inert, now as an exact self-inverse. The worktree was clean before and after (`git status --porcelain --ignored` empty, HEAD `a5213a3a9`, no pycache).

## 1. Custody, lock, statistics, parity, dev grid: all pass
- **Lock:** `--verify-lock` gives 11/11 (`lock_sha256 48b249ed…`). Commit 1 has 12 dev/code files and 0 fresh; Commit 2 has exactly the 4 fresh files.
- **Code hygiene:** 0 bare asserts, 0 forbidden imports, 0 eigh/svd/qr/det in the body, 0 `argmax` strings in `d445_body.py`.
- **Statistics:** recomputed independently. Every contrast has p = 1.907e-6 (20/0/0), Holm 7.63e-6, BH q matches, t-CIs match, and there are 0 duplicate vectors.
- **Parity:** python3, python3 -O and the sealed pooled row all hash to `810fbefd…` on seed 44511.
- **Dev grid:** rerun reproduces `selection_sha256 c3cc159a9290…` exactly.

## Blockers
- **B1 — The C0 "endogenous" gate is a hard-wired oracle of where the cues live (CTH-1 and CTH-2).**
  - `protos = U_sens[:4]` and `p_a, p_b = U_sens[0], U_sens[1]`. That is the exact frame the resonator projects onto, and nothing in it is learned.
  - Cue projection onto `U_sens` is 0.93 (min 0.836); distractors are 0.375 (max 0.763), so the two are perfectly separable.
  - An un-gated `||U_sens x||^8`-weighted trace with no commit slot and no resonator (eta chosen on dev seeds) gets **0.9565 vs CommitSlot 0.9528** over n=20 fresh seeds, winning 14/20. Un-gated C0 amplitude weighting gets 0.9507.
  - With the cue subspace rotated away from `U_sens`, gate recall is 0.000. CTH-1 CommitSlot falls to **0.349, below TrueEMA's 0.726**, and CTH-2 GatedWire scores **0.2500 exactly**.
  - Under harder overlap CommitSlot falls behind the projection trace (0.673 vs 0.788) and then below TrueEMA (0.276 vs 0.490).
- **B2 — The CTH-4 SO(64) wire does nothing.**
  - The world's rotation is built from the body's own wire parameters, so `Q_in(t) − Q_env(t)` is exactly 0.0 and the corrected stream equals the raw stream to 5.3e-15.
  - Removing both the world rotation and the wire gives **bit-identical joint scores on 20/20 seeds** (0.9563).
  - WireFrozen just feeds in an experimenter-made rotation without undoing it. Law 2b and the wire clause of gate G7 are tautological.
- **B3 — The CTH-3 static impossibility comes from a Cold-only input gain.**
  - Cold streams are scaled to 0.28 while Critical and Hot streams are unit norm.
  - On a dense 576-point grid in the sealed setup the best static is 0.556 (M=64) / 0.639 (M=256), so impossibility holds there.
  - Make Cold unit-norm too, and a single static point scores **0.868 / 0.958**. The endogenous-minus-static margin becomes **−0.000 (M=64) and −0.111 (M=256)**.

## Majors
- **M1 — NormPow8 is bit-identical to TrueEMA.** At exact unit norm, `||x||^8 ≡ 1`, and both arms have the same locked hyperparameters. With a shared RNG they match in 15/15 cells; the sealed gap (+0.006 ± 0.068) is pure RNG noise. The "zero NormPow8 shortcut" receipt is a tautology.
- **M2 — `CommutingWire_I` gets no input at all.** Its ear input is always `z_work_init`, so it scores 0.2500 on 20/20 seeds. S3 (+0.724), Law 2a and the wire clause of G3 are tautological. The real test, `AbelianNonIdWire` (AB/BA 0.488 vs 0.9625), was left as an unregistered diagnostic.
- **M3 — CTH-3 "dynamical emergence" is overclaimed.**
  - R_probe gives the same regime call under uniform, synchronized, π/2 and bimodal initial phases (100% correct each). Changing amplitudes changes it by exactly 0.0.
  - `nov` is computed in closed form from the stimulus, with no dynamics.
  - A rule on the algebraic statistic `p_cons` with no oscillators reproduces the selector 100%.
  - Phase-swap robustness is therefore guaranteed by construction.
- **M4 — Regime labels enter the selector.** The operating points are chosen by ranking regime-labelled dev scores (`-r[regime]`), and the (R, nov) → regime mapping is hand-coded. Endogenous equals OracleRegime in every cell of every seed, so "oracle capture 1.000" is selector accuracy, not a ceiling.
- **M5 — CTH-4 harness branches and a doomed static family.**
  - `_run_cth4_arm` has 7 `if/elif regime ==` branches, including 2 that plant amplitude 1.05 on the labelled oscillator. None are in the plasticity law.
  - Day-1 retention falls to 0.48 at T=0.05 and about 0.15 for T ≥ 0.1 at every h̄. Static Day-2 recall peaks at 0.479, and only where Day-1 is 0.139.
  - A dense 304-point grid gives max 0.4167, equal to the locked value and to the per-seed oracle static, so the CTH-4 margin and S6 are predetermined.
  - There is no open-loop schedule comparator.

## Minors
1. BestStatic_TH4 is the same point as AlwaysCritical (0.0, 0.64); the two arms are identical on every seed.
2. The full-episode BPTT reference is essentially a cue-tick gradient: 1.3% difference, cos 0.99992. Post-decision ticks contribute exactly 0.
3. The body's docstring says "ZERO order-statistic primitives", but it uses `np.max`/`np.min` 9 times.
4. S2 nearly duplicates the CTH-2 primary (r = 0.826 across seeds).
5. Day-2 writes never compete for capacity: 16 concepts go into 36 immature slots, and 15.4 mature.
6. The live `sys.setprofile` purity check covers only dev seed 44501 and never runs on a fresh seed.
7. The pure-credit advantage is a sample-efficiency effect: +0.417 shrinks to +0.216 with 4× training data. It survives, but should be scoped.
8. The `I_outer drift == 0` and selector-signature unit checks are guaranteed by construction (array copy, function signature) and carry no information.

## What survives (narrowed)
- **CTH-2 non-Abelian order sensitivity is real.** GatedWire scores 0.969 vs 0.715 for the Abelian wire, 0.519 for a gated leaky commutative memory, and 0.655 for a commutative two-slot memory.
- **Gated credit beats EMA credit**, including at 4× data.
- **TrueEMA is genuinely near-optimal** among un-weighted traces (extended eta 0.7335, normalized-gradient 0.7269).
- **Law 1 holds mechanically.** Thermal erosion is continuous in T, with no scripted drift in the plasticity law.
- **Day-2 scoring is genuine.** Never-seen random queries score 0.000 vs 0.912 for true concepts.
- **CTH-3 initial phases are genuinely uniform** (R_init 0.115 / 0.057).

## Gate honesty
None of the 8 empirical gates is clean:

| Gate | Problem |
|---|---|
| G1 | NormPow8 clause is tautological (M1) |
| G2 | Rests on the B1 oracle subspace |
| G3 | Wire clause is tautological (M2) |
| G4 | Driven by the B3 input-gain artifact |
| G5 | Oracle clause is selector accuracy; phase-swap clause holds by construction (M3, M4) |
| G6 | Driven by the B3 input-gain artifact |
| G7 | Wire clause is tautological (B2) |
| G8 | Static margin is structurally guaranteed (M5) |

The 15 unit checks all reproduce and belong in that category.

I tried to save this summary to the plan file, but the permission classifier denied the write, so this report is the only copy.

The background job that just stopped was only a polling loop waiting on the CTH-3 grid, and it hit its time limit. That grid had already finished, and its results are in the report: the sealed-setup grid and the equal-norm Cold counterfactual at both M=64 and M=256. I don't need to rerun anything, and the verdict stays **REJECT — 3B / 5M / 8m**.
