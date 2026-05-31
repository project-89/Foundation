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

## 2. The harness — building blocks exist; NO Rust K_bulk-FSS binary exists yet (verified)

**Honest finding (the answer to "do we have Rust validation scripts?"): no.** The K_bulk-vs-r
convergence measurement was only ever done in **Python** (`papers/publication/.../scripts/
da1_spontaneous_vortex.py` + `kbulk_at_crossing.py`), which is exactly what capped it at L≤8.
The two Rust physics binaries are *different experiments*:
- `lattice_engine/src/bin/genesis.rs` — spontaneous **matter genesis** (Kuramoto + BKT-derived
  noise + frame MC + gauge MC + gauge CLR), measures M_sky / Wilson / dead-fraction. CLI today:
  `--l --seed --steps --kphi --gauge-every --fast`. It evolves `k_frame = k0·(cosΔφ·cos_dr)` and
  does **not** measure K_bulk-vs-r, has **no** convergence flag, **no** K_bulk JSON output.
- `lattice_engine/src/bin/proton_mass.rs` — proton mass via the D9 Kuramoto-bootstrap protocol.

So this run needs a **new Rust binary** (e.g. `lattice_engine/src/bin/kbulk_fss.rs`) that
composes the existing, verified primitives — `graph::DiamondGraph::cubic_3d`,
`kuramoto::KuramotoSolver`, `clr::ShannonCLR` (bulk + Fiedler), `spectral::*` (Fiedler λ₂/v₂),
`bessel::r0_fast` — into the **Python da1 co-evolution loop ported to Rust** (Kuramoto phase
step + Shannon-CLR K-step + dead-bond pruning + the convergence check from
`da1_spontaneous_vortex.py:261-269`, which uses `Δ⟨K_alive⟩ < tol`). The physics is already
implemented and unit-tested in `clr.rs`/`kuramoto.rs`/`spectral.rs`; the new bin is **plumbing,
not new physics** — but it is genuinely new code, not a flag added to genesis. Budget it as
~a day of Rust, then the L=10/12 runs that Python couldn't finish become tractable.

Backing modules (verified present, real names): `clr.rs` (`ShannonCLR`, eligibility/Fiedler
channels — `clr.rs.disabled` is a stale leftover, `clr.rs` is the active module per `lib.rs`),
`graph.rs` (`DiamondGraph::cubic_3d`), `bessel.rs` (`r0_fast`/`r0_f64`), `fields.rs`
(`PhaseField`, `CouplingField`), `kuramoto.rs` (`KuramotoSolver`), `spectral.rs` (Fiedler),
`topology.rs` (hex plaquettes, skyrmion/vortex charge). NB: `genesis.rs` currently computes
`i_phase`/`k_frame` inline and does **not** yet expose `--seed`-swept `k_bulk` JSON output, a
per-L convergence flag, or `--vortex`/`--tol`/`--out` — see §3 for the exact driver + small
flag-gated additions the run needs. (The CLI list in §2 describes the *target* interface to add,
not all of which exists today; `--l --seed --steps --kphi --gauge-every --fast` are what genesis
exposes now.)

**Step 0 (do first):** confirm `cargo build --release` on `lattice_engine` compiles, and that the
Python reference (`da1_spontaneous_vortex.py`) still runs at L=8 to reproduce the 1.597 anchor —
the Rust port must match the Python at L=6,8 *before* its L=10,12 numbers are trusted. Do not
proceed on assumption; the Rust result is only credible if it reproduces the Python where they
overlap.

## 3. What to build: a new `kbulk_fss` Rust bin + a thin orchestrator

**(A) New binary `lattice_engine/src/bin/kbulk_fss.rs`** — the Python da1 co-evolution loop
ported to Rust (the primitives all exist and are unit-tested; this is plumbing). It must:
- build `DiamondGraph::cubic_3d(L)`; seed a persistent vortex line (small-K + winding init, the
  `da1_spontaneous_vortex.py` protocol) — **assert the vortex survives** (`n_vortex ≥ 1` at the
  end; a dead vortex silently moves you to the wrong/trivial sector — the exact trap behind the
  false "overshoot to 2.1");
- co-evolve: `KuramotoSolver` phase step + `ShannonCLR` K-step (bulk + Fiedler via `spectral`)
  + dead-bond pruning, at coupling cost `λ = 1/r` for the chosen r;
- run a real **convergence check** (port `da1_spontaneous_vortex.py:261-269`: `Δ⟨K_alive⟩ < tol`
  over a window → set `converged=true` and break) so `converged` actually flips;
- emit JSON `{L, seed, r, k_bulk (mean over K>0.1), k_eq (mean over K>0.001, for contrast),
  converged, steps_used, n_vortex, dead_frac}`;
- CLI `--l --seed --r --eta --k-init --steps --tol --vortex --emit-a1 --out`.
- **`--emit-a1`** (optional): also emit the da₁ spectral weight per step so the da₁=0 crossing
  r* can be extracted *per L* — lets the run also test L-independence of r*=5.8927 beyond L=6,8
  (the second open item; the existing L=10 sweeps "detect no seam without it").

**(B) Orchestrator** `experiments/fss/run_kbulk_fss.{sh,py}` — sweep the grid (one `kbulk_fss`
process per (L, seed, r)), parse the JSONs, aggregate per-L mean ± SEM over **converged** runs
(report converged-fraction), extrapolate `K_bulk(L)→K_bulk(∞)` with a 1/L² fit + CI, report
whether the CI brackets 1.6211, write `out/fss_kbulk_summary.json` + a one-page report.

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
