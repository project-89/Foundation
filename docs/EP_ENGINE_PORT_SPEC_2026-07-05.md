# EP ENGINE PORT SPEC — the nudged-phase into the Rust living lattice (2026-07-05)

*Phase-1 SPEC + gap-map. Reads the actual engine learning path; writes NO code this pass. Executes
the "step 3 — the Rust engine port" of `EP_GAP_LEDGER_2026-07-03.md` Appendix B/C, GATED on the
carry verdict (`EP_VEHICLE_VERDICT_2026-07-04.md` — EP computes the exact equilibrium gradient,
cos = 1.0; it underperforms BPTT only on cross-block temporal carry, which is OUTSIDE the
equilibrium theorem). This document maps where the nudged phase inserts into the engine, where each
of the five guards wires, and how far the certified physics carries. Every `file:line` below was
read this session against the working tree; the engine was NOT modified.*

**Tier taxonomy (used on every claim):**
- **PROVEN-KERNEL** — Lean-certified (blessed-three axioms).
- **PROVEN-PAPER** — paper-level theorem, hypotheses named.
- **MEASURED** — numerically measured; scale stated (all EP numbers are TOY scale, N=20, P=175).
- **DERIVED** — algebraic/textbook consequence, citation given.
- **DESIGN** — an engineering decision this spec makes for the port (not a physics claim).
- **SPEC** — a normative requirement on the port ("the port MUST…").
- **FRONTIER** — open, named, not claimed.

**The week's certified physics that migrates (one paragraph).** EP spatial credit on the Kuramoto
pair-energy is EXACT: `∂C*/∂W_ij = lim_{β→0}(1/β)[cos(θ_i−θ_j)|_free − cos(θ_i−θ_j)|_nudged]`, i.e.
contrastive-Hebbian on phase alignment (`EP_KURAMOTO_2026-07-02.md` §2.2, §2.4; finite-T face
kernel-certified `FiniteTempEP.lean`, `EP_GAP_LEDGER_2026-07-03.md:47`; toy vehicle cos = 1.0 to 10
digits, `EP_VEHICLE_VERDICT_2026-07-04.md` §2). It ships with HARD rules: **symmetric ±β nudge
MANDATORY** (one-sided is DESTROYED at truncated settling, cos 0.006; `EP_BOUNDS_2026-07-03.md`
§1.5); **measurement ONLY in the cold A9′ phases** (CONSOLIDATE/ANNEAL map inside the EP-viability
band, the NOISE phase D≈1.5 maps OUTSIDE it — `BAND_INTERSECTION_2026-07-04.md` VERDICT); a
**coherence gate** before every measurement (O(E) sign + BFS grounding certificate of E1;
`coherence_gate.py`, `E1_DISCHARGE_2026-07-04.md`); a **certified settle depth** `N*(μ,τ,β)` or the
Fiedler-deflated fast settle (`EP_BOUNDS_2026-07-03.md` §1.3; `fast_settle.py`); and the
**k_eff reciprocity guard** (α_inter<1 desymmetrizes the FORCE while stored K stays symmetric —
`EP_GAP_LEDGER_2026-07-03.md` Appendix A). The port's job is to install this on L1 (the symmetric,
always-on substrate; L0 stays frozen and directed — Gap-1 decision (b), `EP_GAP_LEDGER:23-46`).

---

## 0. Executive map — feasibility and the one-line insertion

**Feasibility: HIGH for the mechanism, GATED for the payoff.** [DESIGN]

The engine ALREADY runs the free phase every step (`parallel.rs:4523`), already has the exact nudge
force wired as the canonical additive drive `β·sin(θ*−θ)` (`parallel.rs:5043`), already stores the
contrastive readout `cos(Δθ)` per edge (`parallel.rs:5185`, `cos_delta_cache`), and already owns the
A9′ cold-phase flag per node (`parallel.rs:4473`, `a9_phases[i]`) and the Fiedler μ
(`spectral.rs:465`). The nudged phase is NOT a new subsystem — it is: **a second (and third) short
settle of the SAME dynamics with the drive pointed at the target, a snapshot of the same
`cos_delta_cache` at each equilibrium, and a K-update that reads the CONTRAST instead of the
free-phase-only advantage.** What is genuinely new: (i) a settle-to-tolerance loop (today the free
phase is a fixed 4–50-substep budget, never settled), (ii) the ±β nudged settles with state
save/restore, (iii) the contrastive K-writer, (iv) the four guards (a/c/d/e) that are not yet in
code, and (v) an ω-freeze window (the engine has natural frequencies; the theorem needs ω=0).

```
engine step() today (parallel.rs:4359):
  … 0a drive-mix → 0 cluster → 1 k_eff cache → 2 A9′ noise → 3 noise → 4 FREE settle …
  … 5 fused_ih_clr_shannon  ⟵ K-UPDATE = FREE-PHASE-ONLY CLR (the missing-nudge half of EP)
  … 6 spectral → 7 reconsolidation

EP window (NEW), inserted between step-4 (free settle) and step-5 (K-update), fired only when
the node's A9′ phase ∈ {CONSOLIDATE, ANNEAL} and a target is present:
  [GUARD a] gate on A9′ cold phase          ─ a9_phases[i] read (parallel.rs:4473 pattern)
  [GUARD e] N* from μ_min (Fiedler)          ─ spectral.rs:465 λ₂ → N*  (EP_BOUNDS §1.3)
  free-settle to tol (ω=0)  → snapshot cos_free[e]      ⟵ reuse cos_delta_cache pass
  [GUARD d] coherence gate at cos_free       ─ O(E) sign + BFS  (coherence_gate.py)
  drive_target ← target;  +β settle (ω=0)   → snapshot cos_plus[e]     ⟵ drive at parallel.rs:5043
  restore θ;               −β settle (ω=0)   → snapshot cos_minus[e]
  restore θ
  [GUARD b] SYMMETRIC contrast: ΔW_e = (cos_plus[e] − cos_minus[e]) / 2β
  [GUARD c] k_eff reciprocity assert (α_inter==1 ∧ gauge none ∧ ¬k_succ)  (EP_GAP_LEDGER App A)
  K-update:  k_fast[e] += −η · ΔW_e   (replaces / augments the free-phase CLR term)
```

---

## 1. The engine learning path, as-read (where the halves already live)

**The main L1 step** is `HighPerfLattice::step` (`parallel.rs:4359`, `pub fn step(&mut self) ->
(f32,f32)`). Its ordered phases (all verified this session):

| # | phase | site | what it does |
|---|---|---|---|
| 0a | drive-mix ω_eff | `parallel.rs:4392` `apply_internal_drive` | ω_eff = α_l·ω_ext + α_r·d_r |
| 0 | k_eff cache (FUSED) | `parallel.rs:4445-4488` | builds `k_total_cache`, `k_eff_cache` (α_inter path 4471-4487), per-node K/cos means |
| 2 | A9′ → noise | `parallel.rs:4498` `a9_step_inline` | per-node D from `SpectralConstants`, phase machine |
| 3 | noise pre-gen | `parallel.rs:4508-4521` | batch RNG |
| 4 | **FREE settle** | `parallel.rs:4523` `kuramoto_with_pregenerated_noise` (body 4966-5098) | Euler–Maruyama substeps; drift `k_cache[e]·sin(θ_j−θ_i)` (5038/5074) + drives |
| 5 | **K-UPDATE** | `parallel.rs:4542` `fused_ih_clr_shannon` (body 5124-5276) | cos_delta_cache + I_H + c_elig + CLR dK + Shannon dK |
| 6 | spectral refresh | `parallel.rs:4551` | weighted Fiedler L_K, EMA v₂ |
| 7 | reconsolidation | `parallel.rs:4587-4604` | K_fast→K_slow ratchet, gated `c_elig>τ_PLM` |

**The K-update today IS the free-phase-only half of EP.** [PROVEN-PAPER — `EP_KURAMOTO` §2.5]
At `parallel.rs:5242`:

```
dk_clr = eta_clr * self.c_elig[e] * delta_ih − base_decay_effective
```

`c_elig[e]` is the EMA of `cos(θ_j−θ_i)` (`parallel.rs:5188`; `clr.rs:61,83-84`) — exactly the
"free-phase Gibbs half of the contrastive rule" with the coherence-ascent sign and no target
information. `EP_KURAMOTO` §2.5 names the three deltas between this and EP: (1) the nudged phase is
absent — "and with it, ALL task information"; (2) the sign is coherence-ascent not cost-descent; (3)
the R₀(K) gain marks the annealed object. **The port supplies delta (1); (2) and (3) follow from
the contrast form.** This is why the port is a small structural change, not a rewrite: the free half
runs; the machinery to read the contrast already exists; only the second settle and the sign are new.

**The nudge force already exists, verbatim.** [MEASURED — form-identity]
The EP nudge for cost `C = Σ_o(1−cos(θ_o−t_o))` is `−β·∂C/∂θ_o = β·sin(t_o−θ_o)`
(`EP_KURAMOTO` §4 item 2). The engine's drift loop already carries this exact term for the replay/
listen drives:

```
parallel.rs:5043   drift += drive_beta * (drive_target[i] − theta_i).sin();   // canonical attractor
parallel.rs:5052   drift += listen_beta * (listen_target[i] − theta_i).sin(); // §12.7 listen, same form
```

pointed at a snapshot target instead of the answer. **No new force channel is needed** — the port
sets `drive_target ← t_o` (the phase-coded target) and `drive_beta ← β`, then settles. The setters
already exist (`set_listen_target` `parallel.rs:2120`; the replay drive path
`parallel.rs:2626-2639`). [DESIGN: a dedicated `ep_nudge_target`/`ep_nudge_beta` buffer pair is
cleaner than overloading listen/replay, to keep the EP window's ±β state independent of the
always-on drives — see §6.]

**The contrastive readout already exists.** [MEASURED — instrument-identity]
`fused_ih_clr_shannon` Pass 1 writes `cos_delta_cache[e] = cos(θ_j−θ_i)` per edge
(`parallel.rs:5185`). EP needs `cos(Δθ)` at TWO (three) equilibria; the port snapshots this cache at
free/+β/−β. `EP_KURAMOTO` §4 item 5: "the contrastive CLR is a ~small diff on the existing trace
machinery, not a new subsystem."

**Symmetry of the K-writer is structural.** [DERIVED]
`cos` is even, so the two directed half-edges of an undirected bond see identical `cos_delta_cache`
(`graph.rs:67-77` stores each undirected edge twice; `parallel.rs:5185` computes cos on each). The
CLR dK is therefore symmetric BY CONSTRUCTION — the EP contrast inherits this. The break paths are
NOT in the K-writer; they are in the k_eff FORCE (Guard c, §3.c).

---

## 2. Where the nudged phase inserts (the new EP window)

[SPEC] The EP window is a new method — call it `ep_window()` — invoked from `step()` **between
phase 4 (free settle) and phase 5 (K-update)**, replacing (or gating out) the free-phase-only CLR dK
of `fused_ih_clr_shannon` on the steps/nodes where EP fires. Structure (no code — the normative shape):

1. **Fire condition** [SPEC]: EP fires this step iff (i) a phase-coded target `t_o` is present for
   the output set O this step, AND (ii) Guard a passes (the measured node set is in a cold A9′
   phase). Otherwise the step runs UNCHANGED (free-phase CLR), so the port is a strict superset of
   today's behavior — `ep_enabled=false` is bit-identical to the current engine. [DESIGN: default OFF,
   backward-compatible, mirrors every A9/CLR flag in `a9.rs`/`clr.rs`.]

2. **ω-freeze** [SPEC — see §4 item 3]: snapshot `omega` → zero it for the settle window → restore
   after. The engine already snapshots ω into `omega_external` (`parallel.rs:2344`); the EP window
   adds a zero-and-restore around the three settles. This is the minimal surgery `EP_KURAMOTO` §4
   item 3 prescribes.

3. **Free settle to tolerance (ω=0)** [SPEC]: run the existing substep loop
   (`kuramoto_with_pregenerated_noise`, `parallel.rs:4966`) with noise OFF and drive OFF, to a
   convergence criterion `‖drift‖_∞ < tol` OR the certified `N*` (Guard e), instead of the fixed
   substep budget. Warm-started from the running state → short. Snapshot `cos_free[e]` from the
   `cos_delta_cache` pass. `EP_KURAMOTO` §4 item 1; deterministic-probe discipline
   (`no_backprop_theorems.md:264-266`).

4. **Coherence gate at the free equilibrium** [SPEC — Guard d, §3.d]: if it FAILS, SKIP-UPDATE-AND-
   COUNT (no K change this window; increment a skip counter), exactly the `coherence_gate.py` wiring
   plan (`coherence_gate.py:262-283`).

5. **+β and −β nudged settles (ω=0)** [SPEC — Guard b MANDATORY]: set the nudge drive to the target,
   settle from the free endpoint (warm → very short), snapshot `cos_plus[e]`; restore θ; settle at
   −β, snapshot `cos_minus[e]`; restore θ. State to save/restore: the active theta buffer
   (`theta_a`/`theta_b` + `flip`, `parallel.rs:541-542,2256`). K fields are untouched by settles.

6. **Contrast + K-update** [SPEC]: `ΔW_e = (cos_plus[e] − cos_minus[e]) / (2β)`; apply
   `k_fast[e] += −η·ΔW_e` via the existing `apply_dk_fast` (`fields.rs:234`, NaN-guarded, clamped
   `[k_min,k_max]`). The EP gradient descends the cost; the free-phase CLR term is replaced (not
   summed) on EP-firing edges to avoid double-driving. [DESIGN: whether Shannon-CLR's structural push
   still runs alongside EP is an EXPERIMENT knob, not a derivation — `EP_KURAMOTO` §4 item 6 style.]

**Why between 4 and 5 (not elsewhere):** the free `cos_delta_cache` must be read at the SETTLED free
state, and the K-update must see the contrast; both nudged settles branch FROM the free endpoint
(branch-continuation hypothesis E3, `EP_KURAMOTO:140-143`). Placing the window here reuses the free
settle the engine already ran, so the marginal cost is the two short nudged settles (`EP_KURAMOTO`
§2.6: "the marginal cost of EP over running the substrate at all is one extra short warm-started
nudged settle").

---

## 3. The five guards — where each wires

### (a) A9′ PHASE GATE — EP measures only in CONSOLIDATE/ANNEAL

**Wire:** read `self.a9_phases[i]` (already maintained per node, `parallel.rs:628`, `1221`, and read
at `parallel.rs:4473`). EP fires the measurement only on nodes whose phase ∈ {`A9Phase::Consolidate`,
`A9Phase::Anneal`} (`a9.rs:18-29`). [SPEC]

**Why (the physics):** the band-intersection check is DECISIVE — the A9′ NOISE phase runs D≈1.5
which maps OUTSIDE the EP-viability band (EP training fails the pre-registered criterion at the
NOISE-mapped temperature), while CONSOLIDATE (D=0/`d_low`) and ANNEAL (D→`d_low`) map far inside it.
`BAND_INTERSECTION_2026-07-04.md` VERDICT: "PHASE-RESOLVED NESTING — gradient learning cold, escape
hot; the architecture already implements the resolution." [MEASURED, toy units + DERIVED unit
conversion]. This is not an option — measuring EP in NOISE would read a hot, non-equilibrium state
that violates the deterministic-settle premise.

**Owner:** `a9.rs` owns the phase state machine (`step_with_local_pas`, `a9.rs:310`; CONSOLIDATE
D=`d_low` at `a9.rs:365`, NOISE at `a9.rs:390-397`, ANNEAL ramp at `a9.rs:405-419`). The EP window
READS the phase; it does not modify the machine. Note the A9′ cycle is per-node and staggered
(`a9.rs:222 stagger_init_phases`) — so on any given step only a subset of nodes are cold. [SPEC: EP
measures the sub-lattice in cold phase; the output set O should be pinned to cold nodes, or the
window waits for a globally-cold cadence. Which of the two is an EXPERIMENT choice — the honest open
is whether enough of O is cold simultaneously; see §4 item 8.]

**Status:** BUILD (the flag read is trivial; the O-node cold-cadence policy is DESIGN).

### (b) SYMMETRIC NUDGING — both signs, mandatory

**Wire:** the EP window runs BOTH the +β and −β settles (§2 step 5) and forms the symmetric contrast
`(cos_plus − cos_minus)/2β`. [SPEC — NON-NEGOTIABLE]

**Why (the physics):** `EP_BOUNDS_2026-07-03.md` §1.5 MEASURED that one-sided nudging with an
unconverged free phase is DESTROYED (cos 0.006 at warm N=3; rel-err up to 15–97), because the
one-sided estimator carries the free-phase truncation error divided by β (`C_1s ~ ‖e₀‖/β`,
`EP_BOUNDS` §1.3). The symmetric estimator CANCELS the free-phase truncation error at first order
(`M₊^N − M₋^N = O(β·N·ρ^{N−1})`, `EP_BOUNDS:114-116`) — so on any truncated-settling rig (which the
engine is, by budget) symmetric is MANDATORY, not an accuracy nicety. This is the EP_BOUNDS mandate
and a HARD BUILD CONSTRAINT (`EP_GAP_LEDGER:238-240`).

**Cost note:** symmetric = two nudged settles/update. Both are warm-started from the free endpoint,
so short. Amortizations (continual-EP, every-k-token EP) are the known mitigations
(`EP_KURAMOTO` §2.6) — a later knob, not a Phase-1 requirement.

**Status:** BUILD (both settles + the /2β contrast).

### (c) k_eff RECIPROCITY GUARD — α_inter<1 desymmetrizes the FORCE

**Wire:** a config-gate assertion at EP-window entry + a periodic field invariant. Quote the ledger's
minimal-guard spec verbatim (`EP_GAP_LEDGER_2026-07-03.md:213-217`):

> **MINIMAL GUARD:** config gate `assert α_inter == 1.0 ∧ gauge.is_none() ∧ ¬k_succ.enabled()` +
> periodic field invariant `|k_total(e) − k_total(rev[e])| < ε` **and** `|k_eff_cache(e) −
> k_eff_cache(rev[e])| < ε` (the second catches the α_inter path; a `debug_assert` in the k_eff build
> loop at `parallel.rs:4487` localizes regressions).

**Why (the physics — the load-bearing subtle one):** stored K is symmetric in practice (all 7
deployed writers verified even, `EP_GAP_LEDGER:200-203`), but the FORCE the Kuramoto drift acts on is
`k_eff_cache[e]` per DIRECTED edge (`parallel.rs:5038`, `5074`), and the α_inter<1 structure-
preserving consolidate makes `k_eff_cache[e] ≠ k_eff_cache[rev[e]]` when only one endpoint is in
NOISE (`parallel.rs:4471-4487`): the code path

```
parallel.rs:4471-4479:
  let mut k_eff = if use_cluster_alpha {
      let src_in_noise = self.a9_phases[i] == A9Phase::Noise;
      let same_cluster = self.cluster_id[i] == self.cluster_id[j];
      if src_in_noise || same_cluster { kt } else { kt * alpha_inter }   // ⟵ asymmetric force
  } else { kt };
```

desymmetrizes the force while every stored-K check passes. Asymmetric force exits the energy-based
(gradient-flow) setting; EP-as-stated then only approximates the gradient with bias ∝ the asymmetry
(Scellier et al. 2018, arXiv:1808.04873, `EP_KURAMOTO:430-433`). The deployed default α_inter=1.0
makes this a NO-OP (`parallel.rs:4468` "Default (α=1) is a no-op: k_eff == k_total"), so the engine
is EP-eligible TODAY — but the guard MUST ship with the first EP run to prevent a config regression
(a run with α_inter<1) from silently biasing the gradient. `EP_GAP_LEDGER:222-224`:
DISCHARGED-WITH-OBLIGATION, "O(1) + O(E) checks, not research."

**Pieces in place:** the reverse-edge map already exists (`graph.rs:124 build_reverse_edge_map`) —
today used only in a unit test (`EP_GAP_LEDGER:198-199`); the guard makes it a periodic runtime
check.

**Status:** BUILD (config assert + O(E) periodic invariant using the existing reverse-edge map).

### (d) COHERENCE GATE — O(E) sign check + BFS grounding (E1 certificate)

**Wire:** port `coherence_gate.py::gate` (`coherence_gate.py:94-258`) into Rust as an O(V+E) pass at
the free equilibrium (§2 step 4). Two parts, both with engine pieces present:

1. **O(E) sign check** [SPEC]: for every free-incident edge, `w_ij = K_ij·cos(θ_i−θ_j) ≥ 0`
   (`coherence_gate.py:158-175`). The `cos(θ_i−θ_j)` is exactly `cos_delta_cache[e]`
   (`parallel.rs:5185`) at the free equilibrium; `K_ij` is `k_total_cache[e]` (`parallel.rs:4461`).
   The margin is `min_cos` vs `τ* = R₀(K_BKT) = 0.30320246` (`coherence_gate.py:74`,
   `spectral.rs:38` `TAU_PLM`) — a τ*-coherent bond passes with `|Δθ| ≤ 72.35° < 90°`.
2. **BFS grounding** [SPEC]: every connected component of the free subgraph must reach a
   clamped/anchored vertex through positive-w edges (`coherence_gate.py:193-235`). The traversal uses
   `graph.neighbors` (`graph.rs:97`); the clamp set is the input/output nodes O∪I (the phase-coded
   target nodes). One BFS over the free subgraph.

**Why (the physics):** this is the runtime discharge of E1 (the EP precondition, `EP_GAP_LEDGER`
Gap 3). The theorem `kuramoto_coherent_critical_strict` (`GroundedLaplacian.lean`, PROVEN-KERNEL,
`E1_DISCHARGE_2026-07-04.md`) says PASS ⇒ clamped Hessian POSITIVE DEFINITE ⇒ isolated nondegenerate
strict local min ⇒ E1 certified AT THIS MEASUREMENT. The finalization decision is WIRE-DON'T-PROVE
(`EP_GAP_LEDGER` Appendix C item 1): "check τ*-coherence before each EP measurement; skip the update
if it fails. Conditional-and-certified beats universal-and-unprovable." **On FAIL:
SKIP-UPDATE-AND-COUNT** (`coherence_gate.py:270-272`), report per-epoch skip rate. [SPEC]

**Honest note (conservatism):** the gate is SUFFICIENT, not necessary — frustrated/mixed-sign
instances can be PD while failing the sign check (`coherence_gate.py:35-37`; the EP toy is exactly
such an instance). Documented fallback for a high skip rate: the O(F³) eigencheck at gate-FAIL
windows (`coherence_gate.py:279-280`). [SPEC: log the skip rate as a first-class metric — a high
rate is itself a finding about where the L1 substrate settles.]

**Status:** BUILD (Rust transcription of a ~160-line numpy module; the substrate quantities it reads
already exist in `cos_delta_cache`, `k_total_cache`, `graph`).

### (e) CERTIFIED DEPTH — N* from μ_min (Fiedler), or fast-settle deflation

**Wire:** the free/nudged settles run to a depth `N*(μ,τ,β)` computed from the clamped-Hessian
softest eigenvalue μ_min. [SPEC]

**Physics + pieces:** `EP_BOUNDS_2026-07-03.md` §1.3 PROVED `|EP_N − EP_∞| ≤ C·e^{−μτN}` with
`μ = λ_min(clamped Hessian)`; the certified depth is
`N* = ⌈ ln(C₀/ε) / (−ln(1 − τ·μ_min)) ⌉` (`fast_settle.py` docstring; `EP_BOUNDS:122,139`). The
clamped Hessian at a coherent free state IS the grounded weighted graph Laplacian
(`E1_DISCHARGE` §2, `GroundedLaplacian.lean`), so **μ_min is exactly its Fiedler eigenvalue λ₂** —
which the engine ALREADY computes: `compute_fiedler_weighted` (`spectral.rs:465`) with edge weights
`w_ij = K_ij·cos(Δθ)` (the coherence-gated effective weights, not raw K). τ is the settle step size.
[DESIGN: reuse the existing weighted-Fiedler machinery; feed it the effective weights at the free
equilibrium, not the bare `k_total` it feeds today at `parallel.rs:4552`.]

**The compute-wall escape (once track-A lands):** at the QLRO edge μ_min → 0 and N* EXPLODES
(critical_carry: N* ≈ 2413–2776, `fast_settle.py` docstring). The fix is FIELDER DEFLATION + certified
bounded-depth: project out the k softest modes (the Fiedler cluster), solve their subspace exactly
(k-dim Newton), settle the deflated complement at the HEALTHY rate λ_{k+1} ≫ λ₂, so a small fixed
`N_fix ≈ N*·λ₂/λ_{k+1}` suffices with a KNOWN bounded bias (`fast_settle.py`,
`FAST_SETTLE_PREREG_2026-07-05.md`). The engine already computes v₂ (`spectral.rs`), so deflation has
its dominant-mode input in place. [SPEC: Phase-1 port uses the plain N* from λ₂; the fast-settle
deflation is a staged upgrade gated on track-A (the Python fast_settle correctness gate) landing.]

**Status:** BUILD (N* from existing λ₂) + STAGED (deflation, after `fast_settle.py` certifies).

---

## 4. The 8-item gap map (EP_KURAMOTO §4, item-by-item against the week)

`EP_KURAMOTO_2026-07-02.md` §4 listed 8 concrete gaps between the engine's settling machinery and an
EP-capable nudged phase. Status now, with what the week's certified physics CLOSED, what the port
must BUILD, and what stays OPEN:

**Item 1 — A settle mode (run to tol / N*, noise off).**
CLOSED-BY-PHYSICS on the *criterion*: the certified depth `N*(μ,τ,β)` is DERIVED and the softest mode
is λ₂ of the grounded Laplacian (`EP_BOUNDS` §1.3; `E1_DISCHARGE`). BUILD in the port: the
settle-to-tol/N* loop (today `kuramoto_with_pregenerated_noise` runs a fixed 4-substep budget,
`kuramoto.rs:38`; the free phase is never settled). Reuses the existing substep loop with noise off
and the N* bound. Fast-settle deflation STAGED (Guard e). → **BUILD (criterion CLOSED).**

**Item 2 — The nudge port.**
CLOSED: the nudge `β·sin(t_o−θ_o)` is form-identical to the canonical drive already in the drift loop
(`parallel.rs:5043`; `EP_KURAMOTO:418-423`). The port sets the target/β and settles. → **CLOSED (no
new force channel); BUILD = wire a dedicated EP-nudge buffer + the ±β sequencing.**

**Item 3 — ω = 0 or common rotating frame during probe settles.**
OPEN-BUT-SCOPED (the honest physics delta). The engine seeds drift with `phase.omega[i]`
(`kuramoto.rs:89`; L1 drift `parallel.rs:5032,5068`); heterogeneous ω breaks the gradient-flow
structure outright (`EP_KURAMOTO` §2.3e — "a real physics delta, not bookkeeping"). The
ω-restored vehicle test CONFIRMS the danger: with ω≠0 the extra sector is CHAOTIC drift, not an
orderly limit cycle, and NO harmonic memory was found (`OMEGA_VEHICLE_TEST_2026-07-04.md` VERDICT:
harmonic-memory REFUTED, diagnosis-only PASS). **The port's ω=0-probe-discipline analog:** the EP
window snapshots `omega` (mechanism exists, `parallel.rs:2344`), zeros it for the three settles, and
restores it after — the **frozen-ω EP window** (§2 step 2). This is EXACT within the window; the honest
scope is that EP measures the ω=0 reduction of the substrate, and whether the ω=0 equilibrium is the
right operating point is item 8. → **OPEN (named); port ships the frozen-ω window as the discipline.**

**Item 4 — K symmetry enforced/verified.**
CLOSED-BY-AUDIT for the deployed config + BUILD the guard: stored K symmetric in practice, all 7
writers even (`EP_GAP_LEDGER` Appendix A); the FORCE asymmetry via α_inter<1 is the subtle break
(Guard c). → **CLOSED for default config; BUILD = the reciprocity assert + O(E) invariant (Guard c).**

**Item 5 — The measurement instrument.**
CLOSED: `cos(Δθ)` per edge is `cos_delta_cache[e]` (`parallel.rs:5185`); the c_elig EMA trace
(`clr.rs:83-84`) is the same quantity. BUILD = the free/+β/−β snapshot buffers and the contrast. →
**CLOSED (instrument exists); BUILD = 3 snapshot vecs + subtract.**

**Item 6 — Phase-coded targets.**
BUILD (an experiment, not a derivation — `EP_KURAMOTO:439-443`). Two routes: (i) encode the target
token through the existing token→phase drive (golden-ratio encoding, `kuramoto.rs:66-67`;
`encode_token_drive`) to get `t_o`; or (ii) define C in logit space and chain through the readout
Jacobian (one dense JVP through Mouth/projector). **Caveat (the chronic risk):** the deployed readout
is a 2-layer MLP on `last_phase_delta` that DISCARDS PLM/winding/cluster structure
(`LIVING_MIND_MASTER_HANDOFF.md:2186-2190`, §12.8) — route (ii) chains EP's cost through exactly that
thin wire, so a logit-space C inherits the §12.8 readout bottleneck. Route (i) (phase-space target)
sidesteps the readout entirely and is the cleaner Phase-1 choice. → **BUILD; DESIGN recommends
phase-space targets (route i) for Phase-1 to avoid the §12.8 readout confound.**

**Item 7 — Noise: anneal or go thermal.**
CLOSED-BY-PHYSICS (both routes certified): (a) D→0 probe settles — the frozen-ω/noise-off window
(item 3) — is the deterministic route; (b) the finite-temperature covariance form
`∇⟨C⟩ = +β_T·Cov[C, cosΔφ]` is KERNEL-CERTIFIED (`FiniteTempEP.lean`, `EP_GAP_LEDGER:47`) and
estimable from the same trajectory statistics the CLR already collects (no second settle). The
stochastic-estimator certification (LSI → mixing → certified thermal average) is the one NEW theorem
still open (`EP_GAP_LEDGER` Appendix C item 2). → **CLOSED for the deterministic route (port default);
thermal route CLOSED at the ensemble level, its finite-time estimator OPEN (Appendix C item 2).**

**Item 8 — Budget honesty / equilibria as operating points.**
OPEN (the deepest, named). Two settles/update changes the compute shape; C-EP and every-k-token EP
are the known mitigations (`EP_KURAMOTO` §2.6). And the deepest question — production runs the
substrate OFF equilibrium by design; whether its equilibria are even the right operating points — is
FRONTIER, and it is the SAME frontier as items 3/7's off-equilibrium content. The EP-vehicle verdict
sharpens it: EP computes the exact EQUILIBRIUM gradient (cos=1.0) but underperformed BPTT on the
cross-block temporal CARRY, which is DISCRETE/combinatorial (a basin flip), NOT a smooth equilibrium
gradient (`EP_VEHICLE_VERDICT` §3; `EP_GAP_LEDGER` step 6 redirect). → **OPEN (named); the port is
GATED on this being understood, NOT a naive "EP replaces backprop" bet — see §7.**

**Scoreboard:** CLOSED-by-physics or CLOSED-by-audit: items 1(criterion), 2, 4(config), 5, 7(det).
BUILD (engineering, pieces present): items 1(loop), 2(sequencing), 4(guard), 5(buffers), 6.
OPEN (named frontier): items 3 (ω), 7(finite-time thermal estimator), 8 (off-equilibrium operating
point / temporal carry).

---

## 5. The parity gate (frozen) — when the port is DONE

[SPEC — freeze this before the first port run, git-committed per the ledger's prereg discipline
`EP_GAP_LEDGER:256-258`.]

The port is DONE when **EP-on-engine reproduces the Python vehicle's physics on the identical task
and seeds** — i.e. the equilibrium theorem, re-run in Rust:

**PARITY-CONFIRMED requires ALL of:**
1. **Gradient cosine** [frozen ≥ 0.99]: on a small Rust L1 lattice with symmetric K, ω-frozen,
   noise-off, the EP contrast `(cos_plus−cos_minus)/2β` matches the finite-difference gradient of the
   settled cost (re-settle-per-perturbed-weight, δ=10⁻⁵) at `cos ≥ 0.99` as β→0 — the same test the
   toy PASSED at cos=1.0 to 10 digits (`EP_VEHICLE_VERDICT` §2; toy `EP_KURAMOTO` §3.1). This is the
   falsification path of `EP_KURAMOTO:457-461`: "if cos-sim does not approach 1 as β→0 there, the
   engine's settling violates one of (E1)–(E4)."
2. **Descent** [frozen]: on the same rig, EP training descends the task cost and the arm ordering
   holds — **EP ≈ exact ≫ zeroth-order** (random-sign control flat), matching the toy's −92.7% vs
   flat (`EP_KURAMOTO` §3.3) with the pre-registered separation factor `√(πP/2)` at the rig's P
   (`EP_BOUNDS` §2.4).
3. **The leak certificate, re-run in Rust** [frozen]: the coherence-gate skip-rate and the
   E1 sign/grounding certificate re-run in-engine and behave as in the vehicle (gate margins logged
   next to the eigencheck, `coherence_gate.py:275-277`); no future token leaks into a past
   measurement (the vehicle's leak-check, `EP_GAP_LEDGER:232-234`).

**Not in the parity gate (explicitly):** language-scale learning, beating BPTT, and the temporal
carry — those are DOWNSTREAM of parity and belong to the §7 frontier. Parity is "the Rust port
computes the same exact equilibrium gradient the certified vehicle does," nothing more. [SPEC]

**Rig:** a small Rust `HighPerfLattice` (the `n ≤ 4096` sequential path, `parallel.rs:5065`) with
clamped input/output nodes, mirroring the toy's N=20 (6 in / 10 hidden / 4 out) protocol so the
numbers are directly comparable to `ep_toy_results.json`.

---

## 6. Diff surface estimate (honest)

[DESIGN — scale estimates, LOC-order, not a promise. "Risky" = where physics correctness (not just
compilation) is at stake.]

| area | files | LOC-scale | risk |
|---|---|---|---|
| **EP window method** `ep_window()` + `step()` hook + `ep_enabled` flag | `parallel.rs` | ~150–250 | MED — sequencing the three settles + save/restore θ correctly; must be bit-identical to today when OFF |
| **Settle-to-tol / N* loop** (noise-off, drive-off variant of the substep loop) | `parallel.rs` (near `kuramoto_with_pregenerated_noise:4966`) | ~60–120 | MED — convergence criterion + warm-start; getting `tol`/`N*` right is Guard e |
| **EP-nudge buffer + setter** (`ep_nudge_target`, `ep_nudge_beta`, ±β sequencing) | `parallel.rs` | ~40–80 | LOW — mirrors `set_listen_target:2120`; the force term already exists at `:5043` |
| **Contrast snapshot vecs** (`cos_free`, `cos_plus`, `cos_minus`) + contrastive K-writer | `parallel.rs` (near `fused_ih_clr_shannon:5124`) | ~50–100 | MED — the sign (−η·ΔW) and the replace-vs-augment-CLR decision are the physics |
| **Guard a** (A9′ cold-phase gate + O-node cold policy) | `parallel.rs` | ~20–40 | LOW–MED — the O-node cold-cadence policy is a DESIGN choice (§3.a) |
| **Guard b** (symmetric contrast) | folded into the K-writer | — | LOW (once both settles exist) — but MANDATORY, not optional |
| **Guard c** (reciprocity assert + O(E) invariant) | `parallel.rs` (config gate) + reuse `graph.rs:124` | ~40–70 | LOW — O(1) + O(E) checks, reverse-map exists |
| **Guard d** (coherence gate port) | new `coherence_gate.rs` (or in `spectral.rs`) | ~150–250 | MED–HIGH — faithful transcription of the O(E) sign + BFS; the τ* margin and anchor grounding must match `coherence_gate.py` semantics; regression-test against the Python module |
| **Guard e** (N* from λ₂; feed effective weights to `compute_fiedler_weighted`) | `parallel.rs` + `spectral.rs:465` (reuse) | ~30–60 | MED — effective weights `K·cosΔθ` at the free eq, not bare K |
| **ω-freeze window** (snapshot/zero/restore around settles) | `parallel.rs` | ~20–40 | LOW mechanically, but item-3 is the named FRONTIER — the discipline is exact, the *scope* is open |
| **Parity harness** (Rust rig + β-sweep vs finite-diff, mirror `ep_toy`) | new `bin/ep_parity.rs` | ~200–350 | MED — the DONE test; must reproduce toy numbers |
| **Flag plumbing + tests + telemetry** | `parallel.rs`, launcher, tests | ~150–300 | LOW–MED |

**Total order-of-magnitude:** ~900–1700 LOC of new/changed Rust, concentrated in `parallel.rs`, plus
one new `coherence_gate.rs` and one new `bin/ep_parity.rs`. No change to `a9.rs` (read-only),
`kuramoto.rs` (the reference solver; L1 uses the fused path), `clr.rs`/`fields.rs` (the K-writer
reuses `apply_dk_fast`, `consolidate` untouched). [DESIGN]

**The genuinely risky bits (physics, not compilation):**
1. **The contrast sign and the replace-vs-augment decision** — get `−η·(cos_plus−cos_minus)/2β`
   right, and decide whether the free-phase CLR term still fires on EP edges (double-driving hazard).
   Falsified immediately by the parity gate's cos test.
2. **The coherence-gate transcription** (Guard d) — the O(E) sign + BFS grounding + τ*/anchor
   semantics must match `coherence_gate.py` exactly; a wrong gate either lets in bad measurements
   (biased gradient) or skips everything (no learning). Regression-test bit-against the Python module.
3. **The effective-weight Fiedler for N*** (Guard e) — feeding bare `k_total` instead of
   `K·cosΔθ` gives the wrong μ_min and either under-settles (biased) or over-settles (wasted compute).
4. **ω-freeze completeness** — every settle in the window must run ω=0; a leaked ω term reintroduces
   the chaotic sector (`OMEGA_VEHICLE_TEST` VERDICT) and breaks the gradient structure.
5. **Bit-identical-when-OFF** — `ep_enabled=false` must reproduce today's engine exactly (the
   backward-compat discipline every A9/CLR flag already honors).

---

## 7. Honest scope — what this port does NOT buy, and the frontier it is gated on

[SPEC / FRONTIER — freeze-discipline, funder-facing and self-facing alike.]

1. **Parity ≠ language learning.** The port's DONE gate (§5) is "the Rust engine computes the exact
   equilibrium gradient the certified vehicle computes." That is a PROVEN-PAPER theorem re-run in
   Rust — NOT a claim that EP learns language, beats BPTT, or fixes the marginal task performance.
   Those are downstream and unproven. [MEASURED at toy scale only; engine-scale = FRONTIER.]

2. **The port is GATED on the temporal-carry question, not a naive backprop-replacement bet.**
   `EP_VEHICLE_VERDICT_2026-07-04.md`: EP computed the exact equilibrium gradient (cos=1.0) but
   UNDERPERFORMED BPTT (held-out 0.637 vs 0.720) because BPTT's edge is exact backprop-through-time on
   the recurrent CARRY — cross-block temporal credit that is DISCRETE (a basin flip, π₀-like), NOT a
   smooth equilibrium gradient (`EP_GAP_LEDGER` step 6 redirect; `TOPOLOGICAL_ELIGIBILITY_TRACE`).
   The engine port inherits this: EP-on-L1 will get the within-settle spatial credit EXACTLY and will
   NOT, by itself, get the cross-token temporal carry. The port is worth building because the spatial
   half is certified and load-bearing; it is NOT sold as "EP replaces backprop." [PROVEN-PAPER +
   MEASURED negative.]

3. **ω=0 is a reduction, not the substrate.** The frozen-ω window measures EP on the ω=0 gradient
   reduction; the ω≠0 sector is real but CHAOTIC (`OMEGA_VEHICLE_TEST` VERDICT — harmonic memory
   REFUTED). Whether the substrate's ω=0 equilibria are the right operating points (production runs it
   OFF equilibrium) is item-8 FRONTIER.

4. **The readout is the chronic killer, and it is DOWNSTREAM of this port.** §12.8
   (`LIVING_MIND_MASTER_HANDOFF.md:2186-2195`): the deployed readout is a 2-layer MLP on
   `last_phase_delta` that DISCARDS PLM/winding/holonomy structure; "richer readout" was proposed
   2026-06-01 and never built. EP changes HOW L1's K learns, not HOW L1's computation reaches
   behavior. If the readout stays thin, a perfectly-learned L1 still may not move the output (the
   §12.7 finding). **DESIGN consequence (§4 item 6): Phase-1 uses phase-space targets (route i), not
   logit-space C (route ii), precisely to keep the EP validation OFF the readout confound.** The
   readout fix and the EP port are orthogonal work items; neither closes the other. [HYPOTHESIS per
   the 2026-06-20 downgrade — do not lean on "readout is the bottleneck" as settled.]

5. **The standing carve-out.** All of this founds HOW the mind learns, not WHAT it means; meaning
   enters through the data the loss is computed against (`EP_GAP_LEDGER:140-142`).

---

## 8. Status ledger

| item | status | tier | primary cite |
|---|---|---|---|
| Free phase runs every step; K-update is the free-phase-only CLR half | CONFIRMED in-engine | MEASURED (code) | `parallel.rs:5242`, `EP_KURAMOTO` §2.5 |
| Nudge force `β·sin(t−θ)` = canonical drive, already wired | CLOSED | MEASURED (form-identity) | `parallel.rs:5043` |
| Contrastive readout `cos(Δθ)` per edge exists | CLOSED | MEASURED (code) | `parallel.rs:5185` |
| Guard a — A9′ cold-phase gate | BUILD (read `a9_phases`) | SPEC / MEASURED band | `parallel.rs:4473`, `BAND_INTERSECTION` |
| Guard b — symmetric ±β nudge | BUILD, MANDATORY | SPEC / MEASURED mandate | `EP_BOUNDS` §1.5 |
| Guard c — k_eff reciprocity | BUILD (assert + O(E) invariant) | SPEC / audited | `EP_GAP_LEDGER:213-217`, `parallel.rs:4471-4487` |
| Guard d — coherence gate (E1 cert) | BUILD (port `coherence_gate.py`) | SPEC / PROVEN-KERNEL cert | `coherence_gate.py`, `E1_DISCHARGE` |
| Guard e — certified depth N* from λ₂ | BUILD (reuse Fiedler) + STAGED deflation | SPEC / DERIVED | `EP_BOUNDS` §1.3, `spectral.rs:465`, `fast_settle.py` |
| Settle-to-tol / N* loop | BUILD | SPEC | `EP_KURAMOTO` §4.1, `kuramoto.rs:38` |
| ω-freeze window | BUILD (mechanism exists) + scope OPEN | SPEC / FRONTIER | `parallel.rs:2344`, `OMEGA_VEHICLE_TEST` |
| Phase-coded targets (route i recommended) | BUILD | SPEC / DESIGN | `EP_KURAMOTO:439-443`, §12.8 |
| Finite-time thermal estimator (item 7 route b) | OPEN theorem | FRONTIER | `EP_GAP_LEDGER` App C item 2 |
| Off-equilibrium operating point / temporal carry (item 8) | OPEN, port GATED on it | FRONTIER | `EP_VEHICLE_VERDICT` §3 |
| Parity gate (cos≥0.99, descent, leak cert) | frozen DONE-test | SPEC | this doc §5 |
| Language-scale EP; beat BPTT | NOT claimed | FRONTIER | §7 |
| Diff surface ~900–1700 LOC, concentrated in `parallel.rs` + 2 new files | estimate | DESIGN | this doc §6 |

*Discipline note: no code was written this pass; no git commits. Every `file:line` was read against
the working tree this session. All EP performance numbers are TOY scale (N=20, P=175); engine-scale
is FRONTIER by formula only. This spec is normative for the port build; it supersedes nothing —
`EP_GAP_LEDGER_2026-07-03.md` remains the inheritance document, and this file executes its "step 3"
under the carry gate.*
