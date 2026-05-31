# Experiment Spec: K_bulk → 16/π² Finite-Size Scaling (Rust)

*The single experiment that moves `K_bulk → 16/π²` from EMPIRICAL-conditional toward DERIVED.
Specced 2026-05-31 against the actual Rust harness. Status: NOT YET RUN.*

Companion: `COHERENCE_FIRST_FOUNDATION.md` §8 (the honest current status of this claim).

---

## 0. Why this experiment, why now

`K_bulk → 16/π² = 1.6211` (= z·K_BKT² on the diamond) is the load-bearing empirical step under
α = 1/137.036. Verified current status (`COHERENCE_FIRST_FOUNDATION.md` §8): a real, ~1.5%-low,
tight-scatter tendency in the Kuramoto/PLM regime (24-run L=8 grid: 1.597 ± 0.009), algebraically
forced *given* vortex marginality, corroborated by a 0.2% independent r* spectral coincidence —
**but every saved run is `converged:false`, and L=10/L=12 were never converged** because the
Python implementation exhausted its 100k-step budget. The FSS extrapolation to 1.625 rests on
only two converged sizes (L=6, L=8).

**The Python era could not do L≥10. Rust can.** This is the experiment that was blocked by
compute, not by physics.

## 1. Decisive question + falsifier

> Under the living (Kuramoto + Shannon-CLR + persistent vortex) dynamics, does the **converged**
> bulk coupling `K_bulk(L)`, extrapolated to L→∞ with adequate sizes and seeds, bracket
> **16/π² = 1.6211**?

- **PASS** → converged K_bulk(∞) CI contains 1.6211 → promote the node EMPIRICAL-conditional →
  toward DERIVED (the dynamical pinning is real, not a finite-L artifact).
- **FAIL** → converged K_bulk(L) keeps rising monotonically past 1.621 once *truly* converged
  (the L=12 trend in the unconverged Python data) → the 16/π² landing is **refuted as the
  dynamical attractor** and survives only as the algebraic identity; the real attractor is the
  higher bulk well, pulled down only partially by the vortex. *This is a real, publishable
  outcome either way — do not run it hoping only for PASS.*

The binding methodological fix: **`converged` must actually flip `true`** (rel-change criterion
met), not "stopped at max_steps." Every prior artifact is `converged:false`; that is the single
thing this run must change.

## 2. The harness (already exists — verified)

`lattice_engine/src/bin/genesis.rs` is the engine. Verified it already provides:
- Kuramoto phase evolution (the LIVING dynamics, explicitly "not MC") + `shannon_clr_step`
  (bulk + Fiedler) + dead-bond pruning — the correct operating regime (`2026-04-05` journal).
- A convergence check: rel-change of `k_bulk` over the last 10 logged windows `< --tol` → sets
  `converged = true` and breaks.
- CLI: `--l --steps --seed --k_init --eta --lambda --vortex --tol --out`.
- `--lambda 0.16969 ≈ 1/5.893` default — already at the r* crossing (r = eta/lambda = 1/lambda
  at eta=1).

Backing modules (verified present): `clr.rs` (`r0`, `clr_step`, `fiedler_sensitivity`,
`shannon_clr_step`), `diamond.rs` (`DiamondGraph::cubic_3d`, `count_vortices`), `phase.rs`
(`init_phases`, `phase_grad`, `k_bulk`).

**Step 0 (unverified — do first):** `cargo build --release --bin genesis` actually compiles and
runs. If it does not, fixing the build is the first task; do not proceed on assumption.

## 3. What to add (a driver, NOT new physics)

A thin orchestrator `experiments/fss/run_kbulk_fss.sh` (or `.py` that shells out) that:
1. Sweeps the grid (below), one `genesis` process per (L, seed, lambda).
2. Parses each `--out` JSON for `{L, seed, lambda, k_bulk, converged, n_vortex, dead_frac, steps_used}`.
3. Aggregates per (L): mean ± SEM over seeds **at the per-L r\* crossing**, keeping only
   `converged:true` runs (report how many of N converged).
4. Extrapolates `K_bulk(L) → K_bulk(∞)` with a power-law / 1/L² fit + CI; reports whether the CI
   brackets 1.6211.
5. Writes `out/fss_kbulk_summary.json` + a one-page report.

Two harness gaps the driver must cover (small `genesis.rs` additions, flag-gated, default-off):
- **`--emit-a1`**: also emit the da₁ spectral weight per step so the da₁=0 crossing r* can be
  extracted *per L* (the existing L=10 sweeps "detect no seam without it" — see the dig). This
  lets the run *also* test L-independence of r*=5.8927 beyond L=6,8 — the second open item.
- **persistent vortex**: confirm `--vortex` seeds a vortex *line* that persists in 3D (it should,
  per the d≥3 line-defect argument); if it annihilates, the run measures the wrong (trivial)
  sector — this is the exact trap that produced the false "overshoot to 2.1." Assert
  `n_vortex ≥ 1` at convergence; discard runs where the vortex died (and log how many).

## 4. The grid

| Param | Value | Rationale |
|---|---|---|
| **L** | 6, 8, 10, 12 (+ 16 if compute allows) | L=16 is the minimum to break the 2-point (L=6,8) extrapolation; paper Prediction 1 names L=16,24,48 |
| **seeds** | ≥ 8 per L | beats the ~0.006–0.009 seed scatter; clean per-L mean ± SEM |
| **lambda (r* grid)** | 1/5.891 … 1/5.894 (4 pts) ≈ 0.16966–0.16975 | the documented r* window; r = eta/lambda |
| **eta** | 1.0 | so r = 1/lambda directly |
| **k_init** | 0.01 | small-K so phases wind before coupling orders (the paper's protocol) |
| **vortex** | `--vortex` ON | the living-regime requires a persistent vortex (necessity is proven) |
| **steps** | up to **1e6**, early-exit on convergence | the theorem doc recommends ≥500k; L≥10 needs it. Convergence, not budget, ends the run |
| **tol** | 1e-6 over a 10k-step window | tight enough that `converged` means converged |

Total: ~5 L × 8 seeds × 4 lambda = ~160 runs. The L=10/12 ones are the expensive, never-before-done core.

## 5. Measurements

Per run: `k_bulk` (mean over K>0.1 bulk bonds — **NOT** `k_eq` over K>0.001, which is diluted by
dead bonds; this metric mismatch is the documented "0.83 ≠ 1.621" trap), `converged`, `n_vortex`,
`dead_frac`, `steps_used`.

Per L: converged K_bulk mean ± SEM; fraction converged; da₁=0 crossing r* (if `--emit-a1`).

Final: K_bulk(L→∞) fit + CI vs 1.6211; r*(L) flatness vs 5.8927.

## 6. Honesty gates (so this run does not become another overclaim)

- Report `converged_fraction` per L. If L=12 still won't converge even at 1e6 steps, **say so**
  and report it as bracket-not-converged — do not relabel.
- Keep the metric strictly `k_bulk` (K>0.1). State it explicitly in the output.
- Discard vortex-died runs and report the count — a dead vortex silently moves you to the wrong
  sector.
- The result is a *cert*, not a claim: it backs the `K_bulk→16/π²` ledger node at whatever level
  the data supports (PASS → toward derived; FAIL → refuted-as-attractor). Either is a finding.

## 7. Note for the executing agent

This closes the *empirical* half. The *mechanism* half — why the marginal vortex pins K to
exactly the BKT value (the f_v(K) Lyapunov derivation) — is a separate, harder open item
(`COHERENCE_FIRST_FOUNDATION.md` §3, §8). A clean FSS PASS makes the pinning real; it does not
by itself prove *why*. Both are needed for "DERIVED."
