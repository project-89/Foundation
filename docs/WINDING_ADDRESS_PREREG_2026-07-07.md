# PRE-REGISTRATION — THE WINDING-ADDRESS PRE-TEST: can an INTEGER winding survive the coupled carry and content-address, where every CONTINUOUS address was smoothly erased? (2026-07-07)

---
> ## ⚠ AMENDMENT 2026-07-08 — CARRY-SWEEP SEPARATION FIX (referee-caught, blocking; the verdict gate has NEVER fired)
>
> This document is git-committed (`29c5e2b`) but the **verdict has NEVER run** (no `--run` output exists).
> A pre-fire amendment with full disclosure is therefore legal under standing practice — **the exact same
> move made for the resonance-routing gate** (commit `a90d643`, which amended its prereg BEFORE the gate
> opened and pinned the operating point from an exhibited `locking_sweep`). This amendment **adds §5b**
> (the carry-sweep separation diagnostic + table), **adds one both-way token** (`NO-SEPARATION-WINDOW`)
> to §5, and **pins the verdict carry**. Every other section (question §0, address §1, pipeline §2, guards
> §3, controls §4, grid + the other five tokens §5, gate + reuse §7) is UNCHANGED. `winding_address.py`
> is rebuilt to match (`carry_sweep()`, `--carry-sweep`, `adjudicate()` gains the token, smoke S7 checks it).
>
> **THE DEFECT (a pre-doomed-in-one-direction rig).** In smoke the **CONTINUOUS imprint control**
> (`CONT-IMPRINT`, the matched Gaussian-bump address, §4b) scored `acc = 1.000` — it **also survives** the
> gentle operating carry `N_SETTLE = 60`. But `WINDING-ROUTES` requires the winding arm to beat the
> continuous floor by `≥ WIND_MARGIN = 0.10` (§5). If the continuous address does not die at verdict scale,
> that condition is **structurally unwinnable** and the positive token **can never fire** — the exact defect
> class the resonance referee caught (a positive gated on an event the operator forbids by construction).
>
> **THE FIX (mechanism-existence-before-gate).** `--carry-sweep` sweeps the carry length `N_SETTLE` over the
> ladder `{60, 120, 200, 300, 400, 600}` (3 seeds), measuring — for BOTH address types — the address-retention
> **fidelity** (winding: rounded-differential-loop-sum match; continuous: fraction of the fresh
> `CONT_REF_CARRY=3`-step differential-mean-phase **amplitude** retained, a pure diffusion-decay ratio, **no
> tuned threshold**) AND the end-to-end retrieval **accuracy** (both arms, same `ca3` wire). The physics bet:
> the continuous bump **diffuses away smoothly** (fidelity decays with carry) while the integer winding is
> **topologically protected** (decays only by v/av annihilation or a core-hop — slower). The **separation
> window** = carries where the continuous bump has provably decayed (`cont_fid < CONT_DEAD = 0.50`) while the
> winding survives (`wind_fid ≥ SURV_FLOOR = 0.50`). The bump is **NOT retuned** (`CONT_AMP=1.2`, `CONT_SIG=2.0`
> UNCHANGED — it remains the strongest reasonable continuous address, per §4b; tuning it to die would rig the control).
>
> **THE RESULT (the deliverable — mean over 3 seeds, `L_INT=16`, `W=4`, `D_SEP=3`, `n_probe=24`, `n_ho=40`):**
>
> | carry `N_SETTLE` | winding fidelity | continuous fidelity | winding acc | continuous acc | acc margin | separated? |
> |---|---|---|---|---|---|---|
> | **60** | 0.917 | 0.808 | 0.342 | **1.000** | −0.658 | no |
> | 120 | 0.764 | 0.676 | 0.308 | 0.975 | −0.667 | no |
> | 200 | 0.528 | 0.557 | 0.233 | 0.933 | −0.700 | no |
> | 300 | 0.317 | 0.457 | 0.158 | 0.867 | −0.708 | no |
> | 400 | 0.229 | 0.382 | 0.125 | 0.808 | −0.683 | no |
> | 600 | 0.101 | 0.259 | 0.117 | 0.700 | −0.583 | no |
>
> **NO SEPARATION WINDOW EXISTS.** The winding fidelity decays **FASTER** than the continuous bump (they cross
> at `~carry 200`: `wind_fid 0.528 < cont_fid 0.557`), and the continuous retrieval accuracy **dominates the
> winding at every carry** (acc margin stays `≈ −0.6`, never approaching `+WIND_MARGIN`). At **no** carry
> length does the imprinted vortex outlast the smooth address. This is a **real physics finding, reportable**:
> at this operating point the imprinted v/av pair annihilates/hops out of the readout loop as fast as — indeed
> faster than — the Gaussian bump diffuses, so **topological protection buys nothing here**. (The winding's
> `d'` is high because the imprint is CLEANLY written; the failure is in the CARRY, not the write — see the
> kill-mode fractions, §4a.) `TOKEN = NO-SEPARATION-WINDOW` (written to `winding_address_carry_sweep.json`).
>
> **PINNED CONSTANTS.** Because no window exists, the verdict carry is **pinned at the native operating carry
> `N_SETTLE = 60`** (unchanged) — the winding's **highest-fidelity** point (`wind_fid = 0.917`) and `rc`'s own
> `run_to_query` operating point, i.e. the point **most generous to the topological bet**: if the winding
> cannot beat the continuous floor where it is strongest, it beats it nowhere. `CONT_DEAD = 0.50`,
> `CONT_ALIVE_CEIL = CHANCE + WIND_MARGIN = 0.225`, `CARRY_LADDER = {60,120,200,300,400,600}`,
> `CONT_REF_CARRY = 3`, `SWEEP_SEEDS = {101,102,103}`. The smoke re-runs AT the pinned carry (`N_SETTLE_SMOKE`
> raised `30 → 60`) — ALL PASS, six tokens reachable. The verdict is **no longer pre-doomed**: `NO-SEPARATION-WINDOW`
> is the pre-registered, disclosed **expected** outcome, while `WINDING-ROUTES` stays defined and fireable IF
> the full-scale (`N_TRAIN=4000`) physics surprises the bench-scale sweep. Projected verdict runtime ≈ 2.0 h.
---

**STATUS: EXPERIMENT PRE-REGISTRATION (no lake, no Lean node touched). This freezes — BEFORE any
verdict run — the winding-key configuration space, the imprint/carry/read/retrieve pipeline, the
survival + kill-mode measurement, the continuous-address A/B, the anti-triviality + anti-smuggling
guards, the both-way tokens, and the adjudicator thresholds for
`experiments/ep_kuramoto/winding_address.py`. The verdict run is GATED:
`winding_address.py --run` REFUSES to execute unless THIS file is git-committed CLEAN
(`prereg_committed()`, copied from `flash_routing.py:531` / `edge_memory_v2.py:1093`). The
orchestrator fires the verdict; this note + the code are the frozen contract.**

**Tiers (never rounded up; a NULL is a result):** **KERNEL** (Lean node, blessed-three axiom basis,
no sorry) · **PROVEN-PAPER** · **DERIVED** (composed from labelled inputs) · **STANDARD** (textbook) ·
**IMPORTED** (external/in-tree constant or result) · **EMPIRICAL** (measured here) · **DESIGN-CHOICE**
(a frozen rig parameter) · **HYPOTHESIS / FRONTIER** (open) · **SPECULATIVE-GROUNDED** (a pre-run
expectation reasoned from in-tree facts, explicitly NOT asserted — the verdict decides).

---

## 0. THE QUESTION (frozen)

> **Is an INTEGER winding configuration an address that the coupled medium CANNOT smoothly erase — one
> that survives the binding-stream carry and content-addresses the routing task through the unchanged
> Flash wire — where every CONTINUOUS address (fixed-K, resonance-frequency, gauge-offset,
> phase-offset, raw-drive) was smoothly erased and scored at chance?**

**The thesis (commit `f28eb39` body; `FLASH_ROUTING_PREREG_2026-07-06.md §THE-THREE-FAILS`).** Five
routing verdicts — ROUTING-FAILS (fixed-K), RESONANCE-FAILS (frequency), GAUGE-FAILS (phase-offset),
plus the two phase-offset variants — all reduce to the same statement: **the coupled medium smoothly
erases any address stored as a CONTINUOUS structure in the collective dynamics.** The substrate is a
superb MEMORY MEDIUM and a terrible WIRE for a continuous address. Every one of those keys was a point
in a continuous space, and the settling dynamics is a smooth flow — a smooth flow can smoothly deform
any continuous address into any other, so the address is not protected.

**The integer loophole (the bet).** A winding number is a **homotopy class** (`topology.rs:1-16`,
skyrmion π₃ / Wilson-loop holonomy). A smooth flow **cannot** change a homotopy class: to erase an
imprinted +1 vortex the field must **tear its core** — which on the 2D-XY lattice means a
**vortex/antivortex annihilation** or a **core hop out of the readout loop**, both **non-smooth**
events with their own (finite) rate. So the integer winding is the one candidate address the smooth
carry cannot *smoothly* erase. Whether it survives *long enough* at the operating point — against the
substrate's own **equilibrium vortex density** (`EDGE_MEMORY_V2_VERDICT_2026-07-05.md`;
`edge_memory_v2.py` injects equilibrium vortices) — is an **OPEN, measurable** question. This rig does
not assert survival; it **measures** it with a pre-committed both-way adjudicator.

**Why now (`context 2026-07-07`).** Winding was only ever READ **passively** in the routing program
(`winding_readout_proto.feat_winding`, family `F4_wind`, `d'≈0` — there were **no vortices present to
read**). It was **never WRITTEN as a key.** The imprint machinery exists
(`l1_direct_check.imprint_vortex_pair`, `l1_direct_check.py:200`; `edge_memory_v2` equilibrium-vortex
injection). This rig is the first to **write an integer winding as the routing address.**

**Scope discipline.** This is a **bench pre-test**, not a Lean node and not a closure of the routing
frontier. A positive token is **numerical evidence** that a topologically-protected address exists at
bench scale; a negative token is a **real physics finding** about vortex lifetimes at criticality. NPD
(nested-PLM-depth) hierarchical addressing (`context §THE-ROUTING-CONNECTION`) is a **separate**
frontier — this rig runs on a **flat** (NPD≈1) internal torus and makes **no** NPD claim.

---

## 1. THE ADDRESS — a winding configuration (frozen objects, each NAMED and tiered)

**The pre-registered loop sites.** `W = 4` plaquette-loop sites are frozen at fixed positions on the
internal torus (verdict `L_INT = 16` ⇒ quadrant centres `A = {(4,4),(4,12),(12,4),(12,12)}`; smoke
`L_INT = 12` ⇒ `{(3,3),(3,9),(9,3),(9,9)}`). Each site `w` owns a small **readout loop**: the
boundary of the `(2·R_READ+1)²`-plaquette box centred on `A_w` (`R_READ = 1`). By Stokes on the
lattice, the loop sum around the box boundary equals the **net enclosed winding** — this is the
`topology.rs`-style loop sum (`winding_readout_proto._plaquette_winding_field`, `winding_readout_proto.py:135`,
which cites `topology.rs:29`/`:340`).

**The winding KEY.** An integer vector `q ∈ {-1, 0, +1}^W` — the per-site charge the address carries.
`3^W = 81 ≥ N_KEY_CLASSES = 24`, so a frozen greedy max-Hamming **codebook** `book: keyclass → q`
(seed `89`, the house `CODE_SEED`) assigns each of the 24 key classes a distinct winding config. This
is the winding analog of `PHI_KEY[keyclass]` (the input-drive code the failed arms used); the codebook
is the DRIVE, never the readout.

**Torus-legality by construction (no net-winding constraint).** Each active site imprints a **net-zero
v/av PAIR**: `+q_w` vortex at `A_w`, `−q_w` antivortex at the partner `B_w = A_w + (D_SEP, 0)`
(`D_SEP = 3` verdict / `2` smoke). Total winding on the torus is **always 0** regardless of the key
(each pair is neutral), so **every** `q ∈ {-1,0,+1}^W` is a legal imprint — no sum-zero constraint on
the codebook. The readout box encloses **only** `A_w` (with `B_w` at `D_SEP > R_READ` outside it), so
the box loop-sum reads `+q_w` for an intact pair, `0` for an annihilated pair.

| object | statement | tier | anchor |
|---|---|---|---|
| winding number = homotopy class π₃ / holonomy | a smooth flow cannot change it; core-tear required | **STANDARD** | `topology.rs:1-16`, `:29`, `:340` |
| plaquette loop-sum `w = (1/2π)Σ wrap(Δθ) ∈ {-1,0,1}` | the readout — a pure function of θ | **STANDARD** | `winding_readout_proto.py:135`; `l1_direct_check.winding_field:185` |
| oriented v/av pair imprint (atan2 harmonic profile) | writes exactly `+q` at `A`, `−q` at `B`, net 0 | **IMPORTED (adapted)** | `l1_direct_check.imprint_vortex_pair:200-215` (generalised to `W` oriented sites) |
| the routing task (R=8 bindings, 24 keys, 8 vals, interior query) | content-addressed recall; distinct vals ⇒ oracles at chance | **IMPORTED (VERBATIM)** | `routing_check.make_context:173` |
| the Flash wire `ca3_retrieve` (argmax cosine over stored keys) | nearest-winding-key completion; sees only fps + vals | **IMPORTED (VERBATIM)** | `flash_routing.ca3_retrieve:200` |
| equilibrium vortex density at K_CRIT | the substrate's own free vortices — the readout's noise floor | **IMPORTED** | `EDGE_MEMORY_V2_VERDICT_2026-07-05.md`; `edge_memory_v2.py` |
| `K_CRIT = 0.90` (QLRO edge), `K_DIS = 0.30`, `K_ORD = 3.00` | the three operating points | **IMPORTED (VERBATIM)** | `routing_check.py:83-85` |

---

## 2. THE PIPELINE (frozen) — WRITE · CARRY · READ · RETRIEVE

Sequential episodic store on a **carried** state (mirrors `flash_routing.run_context_flash:160`), the
ONLY change being that the KEY is written **topologically** (an imprinted winding) instead of driven
into the input oscillators and read as a continuous substrate fingerprint.

```
init      th = _fixed_init (the frozen EVAL_INIT_SEED init; identical for every context — no leak)
per binding p in 0..R-1:
  BASELINE  th_b   = settle_n(W, th,                     0, None, N_SETTLE)      # carry, NO imprint
  WRITE     th_i   = th + imprint_winding(book[key_p])   on int_idx              # superpose the pair field
  CARRY     th_i   = settle_n(W, th_i,                   0, None, N_SETTLE)      # the ERASING dynamics
  READ      q_p    = read_winding(th_i) - read_winding(th_b)                     # DIFFERENTIAL loop-sums
  store     (q_p -> val_p);   carry:  th = th_i.copy()
QUERY:
  th_b = settle_n(W, th, 0, None, N_SETTLE);   th_i = settle_n(W, th + imprint_winding(book[key_q]), ...)
  q_q  = read_winding(th_i) - read_winding(th_b)
  pred = ca3_retrieve(q_q, [q_0..q_{R-1}], [val_0..val_{R-1}])      # nearest stored winding-key -> value
```

**The DIFFERENTIAL readout (frozen; the fair survival probe).** `read_winding(θ)` box-loop-sums are
computed on the imprint-carried state MINUS the same-carrier no-imprint baseline. This **isolates the
imprint-induced winding from the substrate's equilibrium vortex background** (measured: at `K_CRIT` the
raw box-read is swamped by ~8–80 free vortices; the differential reads the imprint cleanly — see §6
smoke). Both settles are pure functions of θ and the FIXED drive `book[key]`; **neither consults
`ctx["keys"]` or any id** (the anti-triviality guard's structural half, §3). The raw (absolute)
box-read is ALSO reported as the **background-confounded** secondary, connecting the null to
`edge_memory`'s equilibrium vortex density.

**Anti-smuggling note (the config is the DRIVE, not the readout).** `book[key]` determines the
imprint exactly as `PHI_KEY[key]` determined the failed arms' input drive. The object that gets MATCHED
by the wire is the **surviving read winding `q_p`** — if the carry annihilates the pair, `q_p → 0` and
retrieval fails. The readout measures **what survived**, never the config or the id. This is identical
in structure to `flash_routing`'s substrate-fp arm (`PHI_KEY[key]` drives, θ is read).

---

## 3. THE PARAMOUNT GUARDS (frozen; the referee hunts exactly these)

**3a. ANTI-TRIVIALITY (inherited VERBATIM from `flash_routing.anti_triviality_guard:376`).** The Flash
KEY is the substrate-derived winding `q(θ)`, NEVER the ground-truth id:
1. **STRUCTURAL:** `read_winding()` and `ca3_retrieve()` signatures take ONLY θ / winding-vectors /
   fixed geometry — never `ctx["keys"]` / `id` (asserted by `inspect` on arg names).
2. **INTRA-KEY NOISE > 0:** the SAME key class imprinted in DIFFERENT carried contexts reads back a
   DIFFERENT winding vector (survival varies with the carrier background) — a true id would be constant.
3. **COLLISIONS EXIST:** some distinct-key pair reads closer than some same-key pair (a lossy address,
   not an injective id map).
4. **q ≠ one-hot(id):** the winding vector has dimension `W = 4 ≠ N_KEY_CLASSES = 24` and ternary
   values. Any FAIL ⇒ the key is secretly an id and the experiment is VOID.

**3b. ANTI-SMUGGLING (rig-specific; the winding must be genuinely READ from θ).**
1. **READ-FROM-θ:** `read_winding` is `inspect`-checked to call `_plaquette_winding_field` (the loop
   sum) on `θ[int_idx]` and to receive NO argument carrying the imprinted config or key id.
2. **IMPRINT-WRITES-THE-WINDING (smoke S2):** on a CLEAN grid the loop-sum reads back the config
   EXACTLY (`read_winding(imprint(0, q)) == q`) — the write is verified to create the claimed winding.
3. **ID-CEILING IS A CONTROL, NOT THE HEADLINE:** the id-keyed arm (`flash_routing.eval_flash_id_arm`,
   a one-hot dict) is the TRIVIAL positive control proving the overlay/retrieval mechanism works; it is
   never the reported winding result.

---

## 4. THE PHYSICS CONTROLS (frozen)

**(a) SURVIVAL + KILL MODE (the central axis).** Imprint a random config on a query-carried state;
measure **winding-fidelity** `= mean_over_active_sites[ q_read == q_imprint ]` as a function of carry
time `t ∈ SURV_TS = {0, 10, 20, 40, 60, 120}` (verdict) / `{0, 5, 10, 20, 40}` (smoke). The honest kill
mode is classified per active site after the operating carry `N_SETTLE`:
- **INTACT** — `+`core within `R_READ` of `A_w` and differential sign correct;
- **ANNIHILATED** — no `+`core and no `−`core within the search radius near `A_w` (the pair met and
  vanished — the connection to `edge_memory`'s equilibrium vortex density: a background antivortex can
  also consume the imprinted `+`core);
- **HOPPED / DRIFTED** — `+`core present but moved `> R_READ` out of the readout loop;
- **FLIPPED** — differential sign wrong.
Fractions `{intact, annihilated, hopped, flipped}` are reported REGARDLESS of the token.

**(b) THE CONTINUOUS-ADDRESS A/B (the direct comparison).** TWO continuous floors:
- **CONT-FIXEDK (the failed raw-drive key; VERBATIM):** `flash_routing.eval_fixedk_baseline` — drive
  `PHI_KEY[key]` into the input oscillators, carry, read the continuous substrate fingerprint, ridge.
  This is the historical continuous floor (≈ chance = ROUTING-FAILS reproduced).
- **CONT-IMPRINT (matched A/B):** the SAME W-vector `q` imprinted as **smooth Gaussian phase bumps**
  (amplitude `∝ q_w`, NO winding) at the SAME sites, carried the SAME way, read as the **differential
  local mean phase** at each site, retrieved through the SAME `ca3_retrieve`. This isolates the ONLY
  difference — **topological vs continuous encoding** — holding information, geometry, carry, and wire
  fixed. (A smooth bump is not a defect: gradient flow spreads it; a vortex is pinned until it tears.)

**(c) CAPACITY (the vortex-interaction ceiling).** Sweep entries/context `R ∈ {3,4,6,8}` and, at fixed
`R`, the number of **active sites** per key; report winding `d'` (inter-key sep / intra-key noise) and
retrieval acc vs the vortex load. Locate the load at which co-imprinted pairs interact / cross-annihilate
(the topological analog of the phasor `α_c`; here the ceiling is a **vortex-density** ceiling, MEASURED,
not the phasor bound).

---

## 5. THE VERDICT GRID + BOTH-WAY TOKENS (frozen; NEVER round up)

**Grid.** 3 operating points `{disordered K=0.30, critical K=0.90, ordered K=3.00}` × 3 seeds
`{101,102,103}` × 2 tasks `{routing target, memory-control target_mem}` (§11 dissociation), each with
arms `{WINDING (primary), CONT-IMPRINT, CONT-FIXEDK, ID-CEILING}`. Plus the survival sweep, capacity
curve, anti-cheat A0, phase certificate, and the attention ceiling. `N_TRAIN=4000, N_HO=2000,
N_SETTLE=60, W=4, L_INT=16, D_SEP=3, R_READ=1`.

**Frozen margins.**
```
CHANCE            = 1/8 = 0.125          ABOVE_CHANCE  = 0.10   # winding_crit − chance to route at all
WIND_MARGIN       = 0.10                 # winding_crit − continuous_floor: the topological encoding MOVED it
BEAT_MEM_MARGIN   = 0.15                 # winding − memory-only
SURV_FLOOR        = 0.50                 # winding-fidelity at the operating carry N_SETTLE (survives)
SURV_SHORT        = 0.70                 # winding-fidelity at the SHORTEST carry (fast-register precond)
PARTIAL_DECAY     = 0.15                 # survival(short) − survival(long)  OR  acc(near) − acc(far)
DPRIME_MIN        = 1.0                  # winding-key separation precond
MEM_MATCHED_MARGIN= CHANCE + 0.10 = 0.225 # the §11 interaction must clear this (dissociation)
ID_CEILING_MIN    = 0.90                 # id-keyed trivial ceiling must clear or the MECHANISM is broken
ORACLE_TOL        = 0.03                 # anti-cheat chance tolerance (VERBATIM from rc)
```

**Both-way tokens (decided BEFORE any run; primary = WINDING arm acc at criticality on the routing
target).**

- **`WINDING-FAILS-MECHANISM`** — the id-keyed ceiling `< ID_CEILING_MIN`. The overlay/retrieval
  mechanism itself is broken; NOT a statement about winding. (Aborts the winding read.)
- **`WINDING-ROUTES`** — `winding_crit − chance ≥ ABOVE_CHANCE` **AND** `winding_crit − continuous_floor
  ≥ WIND_MARGIN` (beats BOTH the CONT-FIXEDK historical floor AND the matched CONT-IMPRINT) **AND**
  `winding_crit − mem ≥ BEAT_MEM_MARGIN` **AND** `survival(N_SETTLE) ≥ SURV_FLOOR` **AND** `d' ≥
  DPRIME_MIN` **AND** the §11 interaction clears `MEM_MATCHED_MARGIN` **AND** id-ceiling live.
  ⇒ **a topologically-protected routing address EXISTS at the operating point — the medium-scramble
  thesis has an integer loophole.**
- **`WINDING-DIES`** — `survival(N_SETTLE) < SURV_FLOOR` **AND** `winding_crit − continuous_floor <
  WIND_MARGIN` (the winding does not beat the continuous floor). ⇒ **topological protection is
  INSUFFICIENT at the operating point** — a real physics finding about vortex lifetimes at criticality;
  the reported kill-mode fractions + `edge_memory` equilibrium vortex density explain WHY.
- **`PARTIAL`** — `survival(SURV_TS[0]) ≥ SURV_SHORT` and above-chance short-horizon retrieval, but
  `survival(short) − survival(long) ≥ PARTIAL_DECAY` **OR** `acc(near) − acc(far) ≥ PARTIAL_DECAY`.
  ⇒ **a FAST-TIMESCALE register** — the winding is a protected address on short horizons and decays on
  long ones (a transient integer memory, not a durable wire).
- **`MEMORY-CONFOUND`** — would-be `WINDING-ROUTES` whose critical win does NOT survive the §11
  memory dissociation (interaction `≤ MEM_MATCHED_MARGIN`). The gain is memory, not content-routing.
- **`NO-SEPARATION-WINDOW`** *(added by AMENDMENT 2026-07-08; the referee-punch token)* — the CONTINUOUS
  control did NOT die at the operating carry (`continuous_floor ≥ CONT_ALIVE_CEIL = CHANCE + WIND_MARGIN =
  0.225`) **AND** the winding does not beat it (`winding_crit − continuous_floor < WIND_MARGIN`). ⇒ **there
  is no carry length at which the integer winding separates from the smooth address** — the winding dies as
  fast as (or faster than) the bump, so **topological protection buys nothing at this operating point**. A
  real physics finding about vortex lifetime vs. diffusive spreading at criticality, established BEFORE the
  gate by the §5b carry-sweep and confirmed at verdict scale. (Takes precedence over `WINDING-DIES`/`PARTIAL`
  when the continuous floor is still alive: the honest headline is the absent separation, not the winding's
  own decay curve.)

Aggregate rule: mean over seeds; then **single-seed-removal** re-adjudication — a token that flips
under dropping any one seed is annotated `(seed-removal flip: …)` (mirrors
`flash_routing.adjudicate` / `routing_check.adjudicate_dissociation`).

**§11 dissociation (referee-mandated, VERBATIM).** The routing claim rests on the **INTERACTION**
`[winding_crit − winding_offcrit](routing) − [winding_crit − winding_offcrit](memory-control)`, not the
main effect — the memory-control target is position-addressed and solvable by recency, so a winding
that "routes" equally on it is a memory confound.

### 5b. THE CARRY-SWEEP SEPARATION DIAGNOSTIC (added by AMENDMENT 2026-07-08 — mechanism-existence before the gate)

`python3 winding_address.py --carry-sweep` (NOT gated — a pre-verdict diagnostic, the analog of the
resonance `locking_sweep`, `a90d643`). For each carry `N_SETTLE ∈ CARRY_LADDER = {60,120,200,300,400,600}`
and each seed `∈ {101,102,103}` it measures, for BOTH the WINDING and the matched CONTINUOUS-IMPRINT address:
- **address-retention fidelity** — winding: `mean_active_sites[ round(differential loop-sum) == q ]`
  (self-normalised, tops at 1.0 fresh; a topological quantity unchanged until a core-tear); continuous:
  `mean_active_sites[ clip(|Δmean-phase(N)| / |Δmean-phase(CONT_REF_CARRY=3)|, 0, 1) ]` — the fraction of
  the FRESH bump amplitude that survives the carry, a **pure diffusion-decay ratio with no tuned threshold**;
- **end-to-end retrieval accuracy** — both arms through the SAME unchanged `ca3_retrieve` wire.

The **separation window** is the set of carries with `cont_fid < CONT_DEAD = 0.50` (the continuous bump has
provably diffused away) AND `wind_fid ≥ SURV_FLOOR = 0.50` (the winding still survives). The verdict carry is
pinned at the window CENTRE. **The continuous bump is NEVER retuned** (`CONT_AMP=1.2`, `CONT_SIG=2.0`
UNCHANGED per §4b) — it stays the strongest reasonable continuous address; tuning it to die faster would rig
the control. **Measured result: the window is EMPTY** (table in the AMENDMENT banner above) — the winding
fidelity decays faster than the bump and the continuous retrieval accuracy dominates at every carry ⇒
`TOKEN = NO-SEPARATION-WINDOW`, and the verdict carry stays at the native operating point `N_SETTLE = 60`
(winding's highest-fidelity, most-generous point). Emits `winding_address_carry_sweep.json`.

---

## 6. WHAT THE SMOKE CERTIFIES (machinery only — NOT the verdict)

`python3 winding_address.py` (default, numpy-only, tiny `L_INT=12`) asserts:
- **S1 content-addressed:** `rc` recency oracles at chance + memory-only ESN fails (VERBATIM A0).
- **S2 IMPRINT WRITES THE WINDING:** on a clean grid `read_winding(imprint(0, q)) == q` for random
  `q` (loop-sum reads back `±1`); total torus winding `= 0`.
- **S2b ANTI-TRIVIALITY + ANTI-SMUGGLING GUARDS:** structural (θ-only), intra-key noise > 0,
  collisions exist, `q ≠ one-hot(id)`, read-from-θ, id-ceiling-is-a-control.
- **S3 CARRY RUNS + SURVIVAL/KILL-MODE detector works:** winding-fidelity vs `t` is finite and
  monotone-ish; the kill-mode classifier returns fractions summing to 1; a real decay is observed
  (both-way reachable: fidelity high at short `t`, drops at long `t`).
- **S4 ARMS RUN:** id-ceiling ≈ 1.0 (trivial), WINDING arm measured, CONT-IMPRINT measured, CONT-FIXEDK
  ≈ chance (ROUTING-FAILS reproduced); winding end-to-end acc is finite and (at tiny scale) reachable
  above chance.
- **S5 CAPACITY CURVE** sane (`acc ≤ 1`); **S6 PHASE CERTIFICATE** `dis < crit < ord`.
- **S7 ADJUDICATOR** fires all frozen tokens on synthetic outcomes (WINDING-ROUTES / WINDING-DIES /
  PARTIAL / WINDING-FAILS-MECHANISM / MEMORY-CONFOUND / **NO-SEPARATION-WINDOW** reachable — six tokens
  since AMENDMENT 2026-07-08).
- **E RUNTIME PROJECTION** (micro-benchmark × frozen grid) + **GATE** self-check.

---

## 7. THE GATE + REUSE DISCIPLINE

**Gate.** `winding_address.py --run` calls `prereg_committed()` (copied from `flash_routing.py:531`)
and REFUSES unless `docs/WINDING_ADDRESS_PREREG_2026-07-07.md` is git-tracked and clean. The verdict is
frozen HERE; the orchestrator fires it.

**Reuse (import-and-rebind, NO fork of any physics).**
- `rc = routing_check` — task + anti-cheat A0 + §11 2×2 dissociation + attention + memory-only +
  reservoir/`patch_ev`/`run_to_query`/settle-carry. **VERBATIM.**
- `fr = flash_routing` — `ca3_retrieve` (the wire), `eval_flash_id_arm` (trivial ceiling),
  `eval_fixedk_baseline` (the failed raw-drive floor), `anti_triviality_guard` shape, gate idiom.
  **VERBATIM.**
- `wr = winding_readout_proto` — `_plaquette_winding_field` (the loop sum) + `_torus_laplacian_low_evecs`
  + `N_FIEDLER*` / `FP_BINS*`. **VERBATIM.** (The §11 memory-control uses `rc.make_context`'s DUAL target
  `target`/`target_mem` on the SAME streams — the referee-mandated matched control, `rc.eval_substrate_arm`
  idiom — so `make_mem_ctrl_contexts` is not needed.)
- `l1 = l1_direct_check` — `imprint_vortex_pair` / `winding_field` (`l1_direct_check.py:185,200`) — the
  atan2 harmonic v/av imprint, **adapted** to `W` oriented sites (`imprint_winding_config`) and cited.
- `ev = rc.ev = ep_vehicle` — the T=0 `settle_n` that carries and erases. **VERBATIM.**

The ONLY new objects are (i) `imprint_winding_config` (the `W`-site generalisation of the frozen
single-pair imprint), (ii) `read_winding_config` (the box-loop-sum differential readout), and (iii) the
kill-mode classifier. No physics function is forked.

---

*Frozen 2026-07-07; AMENDED 2026-07-08 (carry-sweep separation fix, §5b + `NO-SEPARATION-WINDOW` token,
pre-fire and disclosed — resonance precedent `a90d643`). Anti-triviality + anti-smuggling in code (smoke
S2/S2b). The verdict is GATED on this file being committed clean. A NULL (`WINDING-DIES` /
`NO-SEPARATION-WINDOW`) is a result — a measurement of vortex lifetime vs. diffusive spreading at
criticality, not a failure of the program.*
