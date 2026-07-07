# THE STATIC-GAUGE ROUTING EXPERIMENT — PRE-REGISTRATION (2026-07-06)

**Rig:** `experiments/ep_kuramoto/gauge_routing.py` (build + smoke committed; verdict GATED on this doc).
**Scout:** `docs/ROUTING_SCOUT_GAUGE_2026-07-06.md` (the design this instantiates).
**Predecessors this answers:** `ROUTING_EXPERIMENT_PREREG_2026-07-05.md` (ROUTING-FAILS, fixed-K) and
`RESONANCE_ROUTING_PREREG_2026-07-06.md` (RESONANCE-FAILS, the DRIVEN corner, commit `9d34617`).

**Honest-label vocabulary (house discipline):** STANDARD-lit / DERIVED-STANDARD / DERIVED / EMPIRICAL /
DESIGN-CHOICE / CONJECTURAL / HYPOTHESIS. **Never round up. A NULL is a result.** Both-way tokens
frozen in §7 BEFORE any verdict run. Every engine claim carries `file:line`.

**THE ONE-LINE THESIS.** In lattice gauge theory the link field sets parallel transport — HOW a value
moves from site j to site i is a DYNAMICAL field, not a fixed weight. Minimal coupling replaces the
bare phase difference by a gauge-covariant one, `H_A = −Σ_ij K_ij cos(θ_j − θ_i − A_ij)` with `A`
antisymmetric and **TIME-INDEPENDENT**. The address lives IN the coupling: binding writes gauge
offsets on the key→internal edges; the query configures the readout-path offsets to the query key's
pattern; matched traces add coherently (offset cancels), mismatched spread and cancel — **content
selection by INTERFERENCE, at EQUILIBRIUM, under gradient flow.** There is no frequency identity to
sustain against the coupling: the address is static and lives in the coupling itself, so *"the coupling
fights the address"* (the failure mode RESONANCE-FAILS died of) **cannot happen here**.

---

## §0 THE VERDICT THIS FIRES FROM — RESONANCE-FAILS, and why static gauge is the pre-scoped successor

**RESONANCE-FAILS (frozen, commit `9d34617`).** The DRIVEN (ω-address = time-linear gauge) corner does
not content-route on the critical substrate (freq_crit − fixed-ω baseline = −0.004; interaction
−0.001; FTLE clean so not chaos). **The diagnostic that outranks the token:** locking COLLAPSED
in-task — strong coupling pulls oscillators off their assigned frequencies toward collective modes, so
**frequency identity and collective coherence COMPETE.** The address needs weak coupling; the
binding/transport needs strong coupling; frequency-division routing dies in the squeeze.

**Why static gauge is immune (the scout's collapse-axis finding, `ROUTING_SCOUT_GAUGE` §5).** Resonance
and static gauge are two corners of ONE axis — edge phase offset `A_ij`. Resonance is the time-linear,
curl-free, DRIVEN corner (`A_ij(t) = (ω_j − ω_i)·t`); static gauge is the time-INDEPENDENT,
curl-capable, EQUILIBRIUM corner. Static gauge occupies the corner resonance vacates — and it is the
corner that removes resonance's failure mode: the offsets are TIME-INDEPENDENT (no frequency to hold
against the coupling) and live IN the coupling operator itself. This was pre-registered as the
successor that fires the moment resonance reports its squeeze (`9d34617`: *"STATIC GAUGE fires next —
and this failure mode specifically STRENGTHENS it"*).

**Joint reframe both preregs adopt.** Memory = state on a fixed graph (CERTIFIED — QLRO, `EDGE_MEMORY_V2`).
**Routing = the graph/transport becoming a function of content.** The gauge connection makes *transport
itself* the new content-dependent degree of freedom, with `|K|` untouched.

---

## §1 THE MECHANISM — derived, tiered, and its structural edge over resonance

### 1.1 The Hermitian twist [DERIVED-STANDARD]

The substrate bond energy `H = −Σ K_ij cos(θ_j − θ_i)` becomes, under minimal coupling,

&nbsp;&nbsp;&nbsp;`H_A = −Σ K_ij cos(θ_j − θ_i − A_ij)` , &nbsp; `A_ji = −A_ij` (antisymmetric).

This is exactly the XY model in a vector potential (Josephson-junction array in a field;
Fazio–van der Zant, standard). Writing `z_i = e^{iθ_i}` and the twisted adjacency `Ŵ = K ⊙ e^{iA}`,
the force is `g_i = ∂H_A/∂θ_i = Σ_j W_ij sin(θ_i − θ_j − A_ij) = −Im(z̄_i (Ŵ z)_i)`, and **`Ŵ` is
Hermitian iff `K_ji = K_ij` (already true) and `A_ji = −A_ij`** (the engine's `em.rs::gauge_potential`
convention, asserted `A_ij + A_ji = 0` to `1e-5` at `lattice_engine/src/em.rs:405–413`). Hermitian
`Ŵ` ⇒ `H_A` is a **real potential** ⇒ the settle is **gradient flow** `θ̇ = −∇_θ H_A`.

### 1.2 The fast rule `A = f(state)` and the pure-gauge structure [DERIVED]

Each key class `k` carries a per-site address `α_k(s) = ADDR_SCALE·(Proj @ PHI_KEY[k])(s)` — the key's
own phase code (`routing_check.py:152`, the address the substrate already uses) broadcast to all sites
by a fixed random projection `Proj`. The gauge offset on directed edge `(i,j)` is the address gradient

&nbsp;&nbsp;&nbsp;`A_ij := α_k(i) − α_k(j)` &nbsp; (antisymmetric ⇒ Hermitian twist; and **curl-free**, `∮A = 0`).

- **Local & fast.** Depends only on the current event's key; recomputed once per stream event; NO
  learning, NO stored per-context weight.
- **Write/read as a difference.** Binding `k_p` imprints `α_{k_p}`; the query `k_q` reads under `α_{k_q}`.
  The offset a stored trace effectively sees is `α_{k_p} − α_{k_q}`: **ZERO for the matched key
  (constructive), key-dependent otherwise (mismatched spread + cancel).**
- **Pure-gauge guard (honest, `ROUTING_SCOUT_GAUGE` §1.2).** Because `A` is a gradient it is *exact*
  (`∮A = 0`): it can be gauged away by `θ_i → θ_i − α(i)`, so it does **not** change the energetics
  (criticality, order-parameter magnitude) — which is *why it cannot chaos the lattice*. Concretely,
  the twisted force in `θ` equals the untwisted force in the shifted frame `β = θ − α`, PLUS the onsite
  ANCHOR held in the LAB frame `θ` (rc/ev discipline). **The anchor breaks pure-gauge triviality so the
  offset actually SELECTS** (provides the reference frame the query's `α`-shift re-aligns against),
  rather than trivially gauging away. `ADDR_SCALE = 0 ⇒ A ≡ 0 ⇒ grad_theta_gauge == ev.grad_theta ==
  the fixed-K baseline` (asserted BIT-IDENTICAL to `rc.run_to_query`, smoke S3).

### 1.3 The structural edge — EP-clean + chaos-free are DERIVED, not hoped [DERIVED, kernel-tied]

Every EP theorem the substrate has is *about* a Hamiltonian and holds verbatim on `H_A` (the twist is a
fixed external parameter, not EP-learned): **FiniteTempEP** (Gap 2, kernel-certified `FiniteTempEP.lean`),
**Gap-1 reciprocity** (the antisymmetric `A` keeps the dressed force reciprocal), **CLR gradient-flow**
(`CLR.lean:36`, the dressed alignment is still a bond constant in `K`). And the settle descends a real
potential to a fixed point — **CHAOS IS IMPOSSIBLE by construction**: no drive, no persistent current,
no non-equilibrium 1-form. So this rig has **no FTLE / no locking machinery** (resonance needed both);
the certificate is **energy-monotone descent** (`energy_gauge` non-increasing every settle step,
asserted in smoke S5 and per-seed×phase in the verdict — the equilibrium analogue of resonance's chaos
guard). This is gauge's genuine structural advantage: its two hardest constraints are *derived*.

**Tier:** routing-works = **HYPOTHESIS** (the interference window may be empty on the lattice —
GAUGE-FAILS is a real pre-registered outcome). EP-clean + chaos-free = **DERIVED**.

---

## §2 THE INTERFERENCE TOY — mechanism LIVE + the SELECTOR CAPACITY CURVE (DONE, §4.1; not a verdict)

The analytic toy (numpy-only, `gauge_toy`) settles ONE output oscillator coupled to `R` clamped stores
(value phases `v_p`, edge offsets `α_p`), decode = nearest value phase to the coherent sum
`Σ_p e^{i(v_p + α_p − α_q)}`. **Result (smoke, 24 realizations):**

- **A ≡ 0 ⇒ value-mean ⇒ chance** (evenly-spaced values ⇒ resultant ≈ 0). **ROUTING-FAILS reproduced
  analytically.** ✓
- **Gauge-configured ⇒ v_q retrieval** at R=2 (acc = 1.000 across the whole spread window). **Mechanism
  LIVE.** ✓
- **Energy monotone** at every spread (the EP-clean certificate). ✓

**THE SHARP DELIVERABLE — the single-readout SELECTOR CAPACITY CURVE** (matched term magnitude 1; the
`R−1` mismatched terms sum to ≈ `√(R−1)` in a random direction ⇒ SNR ≈ `1/√(R−1)`):

| R | chance | best acc (over spread) | margin over chance | best spread | window nonempty |
|---|---|---|---|---|---|
| 2 | 0.500 | 1.000 | **+0.500** | 0.35 | yes |
| 3 | 0.333 | 0.764 | **+0.431** | 1.50 | yes |
| 4 | 0.250 | 0.552 | **+0.302** | 3.00 | yes |
| 5 | 0.200 | 0.442 | **+0.242** | 1.00 | yes |
| 6 | 0.167 | 0.333 | **+0.167** | 2.00 | yes |
| 8 | 0.125 | 0.224 | **+0.099** | 0.75 | **at the edge (< 0.10)** |

**Reading (this is a FINDING, `ROUTING_SCOUT_I0SOFTMAX` α_c ≈ 0.038 corroborated at the mechanism
level):** the single coherent-sum readout has classical phasor capacity — the window clears chance by a
margin that decays ~`1/√(R−1)`, comfortably nonempty for `R ≤ 6`, and **AT its capacity edge at the
task `R = 8` (+0.099)**. This is NOT `GAUGE-DEAD-AT-TOY` (which would require even the 2-key window to be
empty — the mechanism is fundamentally live); it QUANTIFIES the single-readout floor and sets the
prior for the lattice: **the lattice's DISTRIBUTED 225-site ridge readout has up to `√N_sites` more
potential SNR than the toy's single output — whether it extends the selector to `R = 8` is precisely
the open question the lattice pre-test (§3) answers.** The pre-committed escalation if the lattice
fails at `R = 8` is `R = 6` (§7, where the single-readout toy comfortably clears AND the task is still
valid + capacity-compliant).

---

## §3 THE LATTICE PRE-TEST — a `settle_gauge` drop-in on the frozen routing rig [DESIGN-CHOICE, frozen]

### 3.1 Reuse VERBATIM (import-and-rebind, NO fork)

- `rc = routing_check`: task generator + reservoir topology + phase certificate + ridge + attention
  baseline + memory-only control + the anti-cheat battery + the §11 2×2 memory-dissociation.
- `wr = winding_readout_proto`: the F0..F5/Fall feature grid + frozen-random MLP + torus Laplacian
  soft modes + `make_mem_ctrl_contexts`.
- `em = edge_memory_v2`: the finite-T QLRO instrument (operating-point PHASE certificate r/tau_e).
- `ev = ep_vehicle` (rc.ev): T=0 vehicle physics (`step_of`/`settle_n`/`grad_theta`); the gauge settle
  is `ev.settle_n` with the ONE twist below, on the `rc.patch_ev` layout.

### 3.2 THE ONE NEW INGREDIENT — `grad_theta_gauge` [DESIGN-CHOICE, PINNED]

`grad_theta_gauge(W, θ, α)` replaces `cos(θ_j−θ_i) → cos(θ_j−θ_i−A_ij)` in the bond force
(`ev.grad_theta:163` → the β-frame form `β = θ − α`, 2 matvecs, same cost), PLUS the onsite ANCHOR in
the LAB frame. `A` is computed once per stream event from the current key's address `α_k` (§1.2),
frozen during the settle. `run_to_query_gauge` threads `α` exactly where `rc.run_to_query:329` is
verbatim otherwise. **The A/B control is `ADDR_SCALE = 0` = literally the committed fixed-K
ROUTING-FAILS run** (asserted bit-identical, smoke S3) — the direct before/after with a known control,
the same design as resonance's fixed-ω A/B. `ADDR_SCALE` is the SWEPT selectivity axis (mirrors
resonance's `OMEGA_SCALE`); `ADDR_SCALE = 1.0` is the pinned operating point.

### 3.3 CAPACITY-COMPLIANCE (the S3 mandate, `ROUTING_SCOUT_I0SOFTMAX` §2.2) [frozen reasoning]

The mandate is `R ≤ floor(α_c · N_INT)` with the classical phasor capacity `α_c ≈ 0.038`, so a
GAUGE-FAILS is a clean SELECTOR null, not a capacity artifact. **The literal reading "N_INT=100 ⇒ R≤3"
is UNUSABLE and the pre-test surfaces WHY (a real finding):**

1. **R=3 is task-degenerate.** The interior query set `{1..R−2}` collapses to a single position
   (`rng.integers(1,2)={1}`), which turns content-routing into a FIXED-LAG positional read → the
   anti-cheat memory-only control SOLVES routing → the gate ABORTS. A valid content-addressed query
   needs `≥ 2` interior positions ⇒ `R ≥ 4`; the anti-cheat is only clean once the fixed-position
   reader's ceiling `1/(R−2)` sits below `chance + 0.10`, which needs `R ≥ 6` at these α_c/chance.
2. **Capacity (R small) and task-validity (R large) CONFLICT at N_INT = 100.**

**RESOLUTION (frozen): hold the task VERBATIM and satisfy capacity through the substrate scale — S3's
OWN arithmetic (`P_max = α_c·N ⇒ grow N`).** `R_BINDINGS = 8`, `N_VAL = 8`, all codes, the EXACT task
ROUTING-FAILS/RESONANCE-FAILS ran ⇒ **the A≡0 arm is the DIRECT numerical A/B against everything
measured before.** Substrate scale `N_INT = 225` (`L_INT = 15`) ⇒ `floor(0.038·225) = 8 ≥ R = 8`
(compliant; `N ≥ 8/0.038 ≈ 211`, S3's prescription). This keeps the SUBSTRATE capacity non-limiting.
The SELECTOR capacity (§2, single-readout `R_max = 6`) is the tighter, separately-tracked bound — the
lattice's distributed readout is the test. `L_INT` / `R` are flags; the canonical `N_INT = 100`
(capacity-OVER-subscribed) point is reachable but documented as capacity-confounded.

### 3.4 Arms, readout, dissociation [frozen]

- **Arms:** gauge (`ADDR_SCALE = 1.0`) and A≡0 (`ADDR_SCALE = 0`), each at 3 operating points
  `K_DIS/K_CRIT/K_ORD = 0.30/0.90/3.00` (`routing_check.py:83–85`), 3 seeds `[101,102,103]`.
- **Readout:** the `wr` winding feature grid (F0..F5/Fall) on the settled PHASE state ONLY; ridge per
  family; `best_structured = max over {F2,F3,F4,F5,Fall}`. **READOUT-BLINDNESS GUARD (paramount):** the
  features are a pure function of `θ` — permuting the key→address map leaves them BIT-IDENTICAL (smoke
  S4, the ω-blindness analogue).
- **2×2 dissociation (`routing_check §11` / `wr.make_mem_ctrl_contexts`):** every arm ALSO runs the
  position-addressed memory-control task; the pre-registered routing metric is the INTERACTION
  `[gauge adv routing] − [gauge adv memory-ctrl]`, `adv = crit − max(ord,dis)`. A critical win the same
  size on both tasks (interaction ≤ chance+0.10) is the already-proven QLRO memory (MEMORY-CONFOUND).

### 3.5 FROZEN CONSTANTS

```
L_INT_VERDICT = 15  (N_INT = 225)      N_SETTLE_VERDICT = 60      (equilibrium gradient-flow settle)
R_BINDINGS = 8   N_VAL = 8   CHANCE = 0.125    ADDR_SCALE = 1.0   ADDR_SEED = 89011
N_TRAIN = 4000   N_HO = 2000   SEEDS = [101,102,103]   KCUT=2  N_FIEDLER=16  FP_BINS=64  MEM_CTRL_LAG=4
K_DIS/K_CRIT/K_ORD = 0.30/0.90/3.00
ABOVE_CHANCE=0.10  GAUGE_MARGIN=0.10  PEAK_MARGIN=0.15  APPROACH_GAP=0.15  BEAT_MEM_MARGIN=0.15
PARTIAL_DECAY=0.15  MEM_MATCHED_MARGIN=CHANCE+0.10=0.225  ENERGY_MONOTONE_TOL=1e-6
```

---

## §4 FROZEN OBSERVABLES

- `g_gauge := gauge_crit(best_struct) − A≡0_crit(best_struct)` — the static-connection interaction
  (the fixed-K baseline subtracted; the direct A/B).
- `c/o/s` = gauge best-structured acc at critical/ordered/disordered; `base` = A≡0 best-struct at crit.
- `interaction` = the §3.4 memory-held-constant dissociation.
- `decay` = `acc(near dist) − acc(far dist)` at criticality (the range/capacity ceiling probe).
- `energy_monotone` = the equilibrium certificate (per seed × phase).

---

## §5 THE CONTROLS + GUARDS (hard-gate at verdict start; asserted in smoke)

1. **A0 anti-cheat (rc, VERBATIM):** recency/frequency oracles at chance AND memory-only ESN/EWMA fail
   on the routing target — else the verdict ABORTS (a positive would be the memory result re-run).
2. **A≡0 == fixed-K baseline:** `run_to_query_gauge(scale=0)` is BIT-IDENTICAL to `rc.run_to_query`
   (smoke S3) — the control is *literally* the committed ROUTING-FAILS run.
3. **READOUT-BLINDNESS:** phase-only features are address-permutation-invariant, BIT-IDENTICAL (smoke S4).
4. **ENERGY-MONOTONE certificate:** the gauge settle descends `H_A` (chaos impossible by construction;
   replaces resonance's FTLE guard). A non-monotone settle ⇒ `GAUGE-ENERGY-VOID` (a numerical
   step-size artifact, not physics).
5. **Phase certificate:** the `em` finite-T instrument confirms `r`-ordering `dis < crit < ord` and the
   critical arm marginal (the operating points land as forced).

---

## §7 THE FROZEN VERDICT RULE — both-way tokens (decided BEFORE any run)

`g_gauge = c − base`. Primary = best-structured ridge acc per phase. **NOTE (unlike resonance):
GAUGE-ROUTES-FLAT is a LEGITIMATE partial win** — the mechanism is equilibrium INTERFERENCE, not
criticality-dependent, so routing at all phases is a real (non-criticality) result, tokened honestly.

- **GAUGE-ROUTES-AT-CRITICALITY** — `c − chance ≥ 0.10` AND `c − max(o,s) ≥ 0.15` AND `g_gauge ≥ 0.10`
  (the connection MOVED it beyond fixed-K) AND `interaction > 0.225` (memory dissociated) AND
  `c − mem ≥ 0.15` AND `attn − c ≤ 0.15` AND energy-monotone. ⇒ *Content-routing has a NATIVE,
  EP-clean, drive-free physical solution: transport-as-connection. The reframe is realized in the
  gauge variable with |K| untouched. The distributed readout extended the selector to R = 8.*
- **GAUGE-ROUTES-FLAT** — routes (`c − chance ≥ 0.10` AND `g_gauge ≥ 0.10`) but NOT criticality-peaked
  (`c − max(o,s) < 0.15`). ⇒ *Legitimate equilibrium-interference win; not the criticality mechanism.*
- **GAUGE-FAILS** — `g_gauge ≤ 0` (the static connection does not move the margins beyond fixed-K) OR
  at-chance at every phase. ⇒ *The interference window is EMPTY on the lattice: the torus coupling
  smears the offsets before the readout, OR the distributed readout does not beat the single-readout
  phasor floor at R = 8. Escalate: (a) re-run at R = 6 (the §2 selector R_max, still task-valid +
  capacity-compliant at N_INT ≥ 169) before concluding substrate-irreducibility; then (b) normalized
  selection (break point 2 — softmax/`log I₀`) or learned-asymmetric-K / fast-weight.* A PURE
  SELECTIVITY null (gauge cannot chaos — distinct from resonance's stability null).
- **GAUGE-PARTIAL** — peaks + clears margins at crit but `decay ≥ 0.15` (acc far-range → chance). ⇒
  *Capacity/range ceiling of static-offset addressing.*
- **MEMORY-CONFOUND** — peaks + `g_gauge ≥ 0.10` but `interaction ≤ 0.225` (not dissociated). ⇒ *The
  already-proven QLRO memory re-run, not routing.*
- **GAUGE-ENERGY-VOID** — the settle energy was non-monotone (numerical guard; by construction chaos is
  impossible).

**The decisive A/B:** the A≡0 arm IS the direct comparison against everything measured before
(ROUTING-FAILS, the resonance fixed-ω baseline). `g_gauge` isolates whether ADDING the static Hermitian
connection — the corner resonance vacated — routes where the driven corner did not.

---

## §8 WHAT WOULD CHANGE EACH TOKEN (pre-committed reading)

- **ROUTES-AT-CRITICALITY** ⇒ the bench has its answer: transport-as-connection is the native routing
  mechanism; proceed to the curl/holonomy capacity extension (`ROUTING_SCOUT_GAUGE` §5.3) and to wiring
  the U(1) sector into the engine's default loop.
- **ROUTES-FLAT** ⇒ routing is real but criticality is not load-bearing for it (consistent with the
  equilibrium-interference derivation); the criticality claim moves to memory, not routing.
- **FAILS** ⇒ static-offset interference is insufficient on THIS substrate at R = 8; the pre-committed
  ladder is R = 6 → normalized selection → fast-weight (the S3/scout escalation).
- **PARTIAL** ⇒ range-limited; the address code needs more capacity (curl/flux sector) or larger N_INT.

---

## §9 SCOPE / NON-CLAIMS [honest]

This PRE-REGISTERS and does not run a verdict. Routing-works is HYPOTHESIS at the same tier as
resonance. **EP-clean + chaos-free are DERIVED** (the antisymmetric-`A` Hermitian-twist structure +
kernel-certified nodes) — the mechanism's genuine structural advantage, but "advantage on EP/stability"
is not "routes": gauge can be perfectly EP-clean and still return GAUGE-FAILS if the interference window
is empty. The §2 toy is analytic + exact but a *single-readout* instance; its capacity curve
(`R_max = 6`, edge at R = 8) is a finding, not a proof about the lattice — the lattice pre-test (§3)
is where the torus coupling's smearing AND the distributed-readout capacity are put at risk. The
curl-capable / SU(2) flux sector is CONJECTURAL and deferred (scalar-phase ⇒ V=I forced, break B3).
No git commit of the verdict rows until this doc is committed clean; every engine claim carries
`file:line`; nothing rounded up.

---

## §10 ANCHOR AUDIT (file:line)

| anchor | claim used | `file:line` | tier |
|---|---|---|---|
| U(1) antisymmetry (EP linchpin) | `A_ij + A_ji = 0` tested to 1e-5 | `lattice_engine/src/em.rs:405–413` | in-tree, tested |
| U(1) connection / flux | `A_ij = −(θ_j − θ_i)`, `∮A = −2πn` | `lattice_engine/src/em.rs:35–58` | in-tree, DERIVED-STANDARD |
| FiniteTempEP (survives on `H_A`) | `∂_K⟨L⟩ = −∂_λ⟨∂_K u⟩` | `FiniteTempEP.lean`; `EP_GAP_LEDGER` Gap 2 | KERNEL-CERTIFIED |
| von-Mises softmax anchor | `d/dK log I₀ = R₀` | `CLR.lean:26–47`; `Bessel.hasDerivAt_log_I0` | KERNEL-CERTIFIED |
| fixed-K ROUTING-FAILS | attention 1.000, substrate ~0 | `ROUTING_EXPERIMENT_PREREG_2026-07-05.md` §5 | in-tree, EMPIRICAL |
| RESONANCE-FAILS (the squeeze) | coupling fights the address; locking collapses in-task | commit `9d34617` | in-tree, EMPIRICAL |
| classical phasor capacity | `α_c ≈ 0.038` (continuous-phase assoc. memory) | `ROUTING_SCOUT_I0SOFTMAX_2026-07-06.md` §2.2 | DERIVED-STANDARD |
| the gauge design | Hermitian twist, pure-gauge guard, collapse axis | `ROUTING_SCOUT_GAUGE_2026-07-06.md` §1,§3,§5 | in-tree design |
| rig reuse surface | task/arms/settle/features/dissociation | `routing_check.py:83–85,173,329,343`; `winding_readout_proto.py` | in-tree |

---

## §11 GATE MECHANISM + LAUNCH

`gauge_routing.py` refuses `--run` until this doc is git-committed clean (`prereg_committed()`, the
`rc/wr` house idiom) AND the A0 anti-cheat passes at run start. Smoke (`python3 gauge_routing.py`) is
ALL PASS (toy mechanism-live + capacity curve, A≡0 bit-identical to fixed-K, readout-blind, energy
monotone all phases, 6 both-way tokens fire, ~28 s).

**Runtime projection:** ~0.74 h (equilibrium 60-step settle, N_INT = 225; gauge + A≡0 arms × 3 phases ×
3 seeds × 2 tasks) — well under resonance's 2.8 h (its 600-step free-run).

**VERDICT LAUNCH (gated):**
```
cd foundation/experiments/ep_kuramoto && python3 -u gauge_routing.py --run --confirm-verdict
```

## Status ledger
- **2026-07-06** — rig built + smoke ALL PASS; toy capacity curve delivered (selector R_max = 6, task
  R = 8 at the +0.099 edge); prereg frozen. Verdict NOT run (gated on this commit). Both-way tokens §7.
