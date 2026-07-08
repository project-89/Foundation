# ACTIVE-EXPLORATION / ENERGY-DECODING ROUTING — PRE-REGISTRATION (2026-07-08)

**BUILD + SMOKE pre-registration.** The verdict grid is GATED: `active_exploration_routing.py` refuses
`--run` until THIS file is git-committed clean (house idiom: `routing_check.py:prereg_committed`,
`resonance_routing.py:791`). Nothing here is a verdict; the smoke proves machinery + the passive-at-chance
control + the anti-smuggling guard + the energy-decoder unit test + the both-way adjudicator only.

**Label discipline (house style, mandatory — never round a tier up):** `STANDARD-lit` · `DERIVED`
(algebra from our substrate definitions) · `EMPIRICAL` (a measured in-tree number) · `DESIGN-CHOICE` ·
`HYPOTHESIS` · `CONJECTURE-ours` · `REFUTED-BY-ANALYSIS`. **A rhyme is not a theorem. A NULL is a
result.** Both-way falsifiers are frozen before any run.

This is slate #4 of the routing ideation swarm (`docs/ROUTING_IDEATION_SWARM_2026-07-08.md`): the only
cited mechanism with a MEASURED in-tree routing-flavored POSITIVE (Exp-121 active exploration lifted
Place-QA 0%→40%; Exp-151 energy-based decode balancing phase+K at α≈0.15).

---

## §0 THE THESIS, AND WHY THIS IS A DIFFERENT KIND OF ROUTING TEST

Nine in-medium content-routing mechanisms have now FAILED on the critical Kuramoto substrate. They
converge into two named walls (`HANDOFF_JUDGMENT_2026-07-06.md`; the swarm doc's DROPPED section):

| # | commit | mechanism | verdict |
|---|---|---|---|
| 1 | `7560544` | fixed-K in-medium content-routing | **ROUTING-FAILS** (interaction `+0.0148 ≪ 0.15`; `acc_critical_ridge 0.148` at `chance 0.125`) |
| 2 | `9d34617` | RESONANCE (frequency/CTC address) | **RESONANCE-FAILS** |
| 3 | `f28eb39` | STATIC GAUGE (phase-offset address) | **GAUGE-FAILS** — *the medium scrambles the phases* |
| 4 | `5293052` | FLASH fingerprint overlay | **FLASH-ROUTES-BUT-TRIVIAL** |
| 5 | `062cd39` | DG raw fingerprint | **DG-FAILS-INFO-ABSENT** |
| 6 | `0cae979` | L0 manifold key | **L0-RAW-ONLY** (needs a LEARNED invariant encoder) |
| 7 | `19149d3` | imprinted WINDING carry | **WINDING-NO-SEPARATION-WINDOW** |

- **Wall 1 — medium-scramble:** a coupled lattice is a superb diffusive MEMORY but any address stored as
  precise private structure *inside the collective dynamics* is erased by the same coupling that carries
  information.
- **Wall 2 — cross-context invariance:** untrained (and even supervised-upper-bound) readouts cannot
  recover an invariant key from the settled state across contexts, confirmed down to L0.

**The N3 verdict (the one this rig attacks):** `winding_readout_proto_results.json` / commit `9b9b6d9` —
**SUBSTRATE-NOT-READOUT.** On the fixed-K critical lattice the best structured readout (windings / PLM /
Fiedler) did *not* beat a flat MLP (0.155 vs 0.119, `Δ +0.036 ≪ 0.15`): *"the routing information is NOT
in the representation."* A better READOUT of a STATIC settle cannot recover it.

**The reframe this rig stages (HYPOTHESIS, NOT asserted) — the swarm's UNIFYING PRINCIPLE:** what
survives the coupling is a PROCESS continuously re-generated, never a stored value (survival-by-renewal).
N3 killed *"build a better readout of the static settle."* **Active exploration changes the DYNAMICS, not
the readout** — it attacks N3 from the correct side. The state does not settle into a scrambled fixed
point and get fingerprinted; it *actively explores* the landscape under a query-conditioned drive, and
routing (if it exists) is *where the driven exploration LANDS*.

**Why this is not a re-run of the nine FAILs.** None of them changed the query dynamics: all did
encode-now / settle / read-a-fingerprint. This replaces the passive query-settle with a finite-temperature
Langevin exploration and reads out by candidate **energy**, not by a stored address matched across
contexts. The candidate-vs-candidate energy comparison is an *internal ranking within one trial on the
same live substrate* — it never asks two context-derived representations to be equal (no wall-2 foothold).

---

## §1 THE SHARP QUESTION (design the experiment around THIS)

> **Does routing-by-MOTION succeed where the passive settle scored chance? I.e. on the UNCHANGED routing
> task, if we replace the passive query-settle with an ACTIVE exploration loop (a soft pull toward the
> QUERY key + exploration noise) and read out by candidate-value ENERGY, does the critical arm clear
> chance AND beat the passive baseline — with memory dissociated?**

The honest expectation is **it leans FAILS** (§6). The value-of-information is decisive either way: MOTION
is the one untested ingredient behind the N3 wall.

---

## §2 THE MECHANISM (the NEW ingredient)

The routing task, task generator, phase codes, reservoir topology, phase certificate, anti-cheat oracles,
attention ceiling and memory-only control are `routing_check.py` **VERBATIM** (imported read-only). The
ONLY new physics is the query resolution and the readout.

### §2.1 The active operator (`resolve_active`) — DERIVED / DESIGN-CHOICE

Stream the R bindings exactly as `routing_check.run_to_query` does (T=0 relaxation, key+value clamped per
binding, internal+output relaxed — `_stream_to_query`, bit-identical to rc, asserted in smoke S3). Then,
at the query, run for `N_ACTIVE` steps the finite-temperature Langevin flow

> **θ ← θ + dt·( −∇θ H_XY(θ) + d_q )  +  √(2 D dt)·ξ**, &nbsp; **d_q = β_q · sin(φ_kq − θ)** on the KEY band only,

where `H_XY` is the SAME coupling+anchor potential the passive baseline descends (`ev.grad_theta`,
β=0), `φ_kq = PHI_KEY[k_q]` is the **query key code (the question)**, the value INPUT band is held at
`QUERY_CODE` (the blank), and internal+output run free.

- **`d_q` is a soft PULL, not a clamp** (DESIGN-CHOICE): the passive baseline HARD-CLAMPS the query key
  (removes those DOF); the active drive lets the key band ring under coupling while being continuously
  re-pulled toward the question — the query is a DRIVE re-asserted every step, never a stored clamp
  (survival-by-renewal).
- **The map is a GRADIENT FLOW** (DERIVED): `d_q = −d/dθ[ β_q (1−cos(φ_kq−θ)) ]`, so the deterministic
  part is gradient descent on `H_XY + V_pin`. It is therefore **provably non-chaotic** near minima (the
  two-trajectory FTLE certificate §5, exhibited `−0.75` at criticality, is a formality here — unlike the
  free-running ω operator of `resonance_routing.py`). The noise D>0 SAMPLES basins the passive T=0 descent
  (D=0, hard clamp) cannot reach: **that sampling is the MOTION.**
- **Pinned operating point** (DESIGN-CHOICE, one point, like resonance's `OMEGA_SCALE=1.0`):
  `BETA_Q=0.30`, `D_ACTIVE=0.10`, `N_ACTIVE=200` (verdict) / `100` (smoke), `dt = _dt_guard(W)`.

### §2.2 The energy decoder (`energy_decode`) — DERIVED

Score each candidate value class *v* by the coupling INTERACTION energy of imposing its output code
`PSI_VAL[v]` on the OUTPUT band against the explored state's non-output nodes:

> **E_cross(v) = −Σ_{o∈OUT} [ cos(PSI_VAL[v]_o)·A_o + sin(PSI_VAL[v]_o)·B_o ]**, &nbsp; A=W[OUT]·c_rest, B=W[OUT]·s_rest,

with `c_rest/s_rest` zeroed on OUT (excludes output-self anchor and output-output self bonds). `pred =
argmin_v E_cross(v)` = *which value-basin the exploration sits in*. This is *"score candidate value-codes
by ENERGY, not by nearest-key"* (slate #4); `nearest_key_decode` (rc's cosine-cost readout) is reported
alongside as the contrast.

- **No state-independent per-candidate bias** (DERIVED, asserted in smoke S2): with the output band
  disconnected the scores are identically 0 — a class is chosen ONLY by coupling to the rest, never by a
  fixed self-term. A planted value-basin is recovered for all 8 classes (unit test).
- **The α K-field balance term of Exp-151 is ABSENT** (SCOPE, honest): this substrate has a FIXED W with
  no per-value K-field, so the K-field energy term has nothing to score → pure phase-energy (α→0). The
  compositional/trajectory-trained-K variant is a SEPARATE track (slate #3). Disclosed, not hidden.

---

## §3 ARMS (both share the reservoir + streaming; the ONLY difference is the query resolution = MOTION)

| arm | query resolution | readout | role |
|---|---|---|---|
| **ACTIVE** | `resolve_active` (soft query drive + noise, N_ACTIVE steps) | energy decode | the mechanism under test |
| **PASSIVE** | `resolve_passive` = `rc.run_to_query` VERBATIM (hard-clamp key + blank value + T=0 relax) | energy decode | the within-rig MOTION-off control; MUST reproduce ~chance |

Both run at 3 operating points (`K_DIS=0.30` disordered / `K_CRIT=0.90` critical / `K_ORD=3.00` ordered,
rc's frozen phases), 3 seeds `[101,102,103]`, `N_HO=2000` held-out contexts. The energy decode is
**UNSUPERVISED** (no EP/ridge training) → the SAME prediction scores BOTH the routing target and the
memory-control (fixed-lag) target; the §11 dissociation is free. Comparators: `rc.attention_baseline`
(content-router ceiling) + `rc.memory_only_control` (fading-memory ESN, must fail). The external anchor
for "passive is at chance" is the ROUTING-FAILS null itself; the within-rig passive arm re-exhibits it
with the energy readout.

---

## §4 ANTI-SMUGGLING + CONTROLS (the drive is the QUESTION, the decode is target-BLIND)

- **The drive uses ONLY the query key** (the question), NEVER the target value, `PHI_VAL`/`PSI_VAL` of the
  answer, or the query→value binding. Enforced structurally (`resolve_active`/`energy_decode` never index
  `ctx["target"]`) AND asserted (`anti_smuggling_check`, hard-gate at verdict run start): (i) `drive_code
  == PHI_KEY[k_q]` (a KEY code, not a value code); (ii) **TARGET-BLINDNESS** — scrambling `ctx["target"]`
  leaves BOTH the active and passive predictions BIT-IDENTICAL (the whole path is provably blind to the
  answer; `_ctx_seed` is a function of keys/vals/q only).
- **Candidate value codes enter ONLY the passive READOUT** — scanning the full codebook, exactly as
  nearest-key decode does. Driving toward candidate VALUE codes (the candidate-vs-candidate reranking
  variant) would smuggle the answer into the drive and is explicitly forbidden here.
- **Anti-cheat battery** (`rc.anticheat_battery`, hard-gate at run start): the four deterministic oracles
  at chance AND the memory-only control fails, else a positive is the memory result re-run → NO rows.

---

## §5 FROZEN BOTH-WAY TOKENS (thresholds PINNED before any run)

Primary = energy-decode ROUTING accuracy per phase, mean over seeds. Thresholds: `ABOVE_CHANCE=0.10`,
`MOTION_MARGIN=0.15`, `PEAK_MARGIN=0.15`, `APPROACH_GAP=0.15`, `BEAT_MEM_MARGIN=0.15`,
`MEM_MATCHED_MARGIN=chance+0.10=0.225`, `PARTIAL_DECAY=0.15`, `LYAP_CEIL=0.02`.

- **MOTION-FAILS** — `active_crit − chance < ABOVE_CHANCE` (active exploration at chance). ⇒ **motion per
  se is not the missing ingredient at this scale** (the honest expected outcome; extends Exp-107's null to
  active exploration + candidate energy-rerank). *A NULL is a result.*
- **MOTION-ROUTES** — active_crit clears chance AND beats the passive baseline by `MOTION_MARGIN` (MOTION
  is what lifts it, not a better readout of the same settle) AND peaks at criticality vs off-crit AND
  beats memory-only AND approaches the attention ceiling AND **dissociates memory** (interaction >
  `MEM_MATCHED_MARGIN`) AND sits **non-chaotic** (FTLE ≤ `LYAP_CEIL`) AND does not decay with range. ⇒
  *motion-decode routes generally; memory dissociated.*
- **PARTIAL** — above chance but not a clean, memory-dissociated, motion-driven route. The `partial_reason`
  field records which conjunct failed (`does_not_beat_passive_by_margin` / `not_peaked_at_criticality` /
  `does_not_beat_memory_only` / **`MEMORY-CONFOUND`** [interaction ≤ margin] / `chaotic` / `range_decay`).

**The interaction (§11 dissociation, memory held constant):** `[active_crit(routing) − offcrit(routing)]
− [active_crit(mem) − offcrit(mem)]`, `offcrit = max(ordered, disordered)`. A critical win that is the
same size on the fixed-lag memory-control task is the already-proven QLRO MEMORY, not routing →
MEMORY-CONFOUND (folded into PARTIAL).

The smoke (S7) fires all three tokens on synthetic outcomes: MOTION-ROUTES (motion lifts + dissociates),
MOTION-FAILS (active at chance), PARTIAL (memory-confound; and lifts-but-not-beating-passive).

---

## §6 THE HONEST PRIOR — this card LEANS FAILS, and says so plainly

`HYPOTHESIS` (prior MODERATE that it does *something* given the one in-tree positive; LOWER that it
generalizes to arbitrary routing). The strongest counter-evidence, stated not hidden:

> **Exp-106/107's own energy-based retrieval** (drive + settle, read the global coupling energy H) measured
> **33% == CHANCE** (margin −18.4) on 4 stored concepts, diagnosed *"the coupling energy is dominated by
> global phase alignment, not concept-specific structure."*

The energy decoder here is nearly the same operation. The ONE genuinely untested distinction is **MOTION**
— finite-T active exploration vs the passive T=0 settle — plus the candidate-vs-candidate *within-trial*
energy comparison (an internal ranking, no cross-context key). That is a real, untested distinction, **not
a reason to expect a different outcome by default.** The strongest objection restated: if the candidate
energies just track *"how driveable is this substrate in general"* rather than *"is candidate v the right
one,"* all candidates score alike and the ranking is uninformative — the Exp-107 failure mode. If this
lands MOTION-FAILS it is a **convergent data point** for the medium-is-memory-not-wire thesis, this time
for active exploration + aggregate energy readouts specifically.

---

## §7 SMOKE EVIDENCE (machinery only — NOT a verdict), RUNTIME, GATE

`active_exploration_routing.py --smoke` (2.1 s, **ALL PASS**, `..._results_smoke.json`):

- **S1 content-addressed** (rc VERBATIM): oracles `last=0.000 first=0.000 freq=0.131 prior=0.131` at
  chance; memory-only `ESN=0.160 EWMA=0.128 < 0.225` fails. PASS.
- **S2 energy decoder** works on synthetics: planted basin recovered for all 8 classes; no
  state-independent bias (disconnected output ⇒ scores identically 0). PASS.
- **S3 faithful reuse**: passive resolution == `rc.run_to_query`, `max|Δθ| = 0.00e+00` (bit-identical). PASS.
- **S4 anti-smuggling**: `drive == PHI_KEY[k_q]` (a key code, not a value code); target-blind (scramble
  `ctx["target"]` ⇒ prediction identical, active & passive). PASS.
- **S5 passive-at-chance + active runs**: passive route(E) `dis 0.075 / crit 0.075 / ord 0.125` — at
  chance every phase (EMPIRICAL, smoke sizes; `≤ chance+0.10`); active loop ran finite `dis 0.092 / crit
  0.133 / ord 0.117`. **Smoke sizes are not a verdict** (N_HO=120, N_ACTIVE=100). PASS.
- **S6 chaos + phase**: `r` ordering `dis 0.230 < crit 0.715 < ord 0.939`; active FTLE `dis −0.64 / crit
  −0.75 / ord −1.04` — **non-chaotic** (gradient flow, as derived). Reported; a verdict token, not a gate.
- **S7 adjudicator**: fires MOTION-ROUTES / MOTION-FAILS / PARTIAL(memory-confound) / PARTIAL correctly.
- **S8 runtime**: `sec/active-ctxrun(L=10) ≈ 6.6e−3`, `sec/passive ≈ 4.5e−3`; grid = 3 phases × 3 seeds ×
  2000 held-out × 2 arms = 36 000 context-runs + FTLE/phase certificates ⇒ **≈ 0.06 h** (unsupervised: no
  EP training loop). Well within budget.

**GATE.** `--run` refuses until THIS file is git-committed clean (verified: both `--run` and `--run
--confirm-verdict` currently exit *"prereg does not exist (not yet committed)"*). Verdict launch:

```
cd foundation/experiments/ep_kuramoto && python3 -u active_exploration_routing.py --run --confirm-verdict
```

**Do NOT fire.** This build gates on the orchestrator committing the prereg; the verdict is deferred.

---

## §8 SCOPE / WHAT A POSITIVE WOULD AND WOULD NOT SHOW

A MOTION-ROUTES here would show, for the FIRST time in the program, that **changing the query DYNAMICS
(not the readout)** recovers content-routing the static settle could not — a direct answer to N3 from the
dynamics side. It would NOT by itself resolve the α-chain physics, and it is at ONE pinned exploration
point (`BETA_Q=0.30, D=0.10, N_ACTIVE=200`); a positive would motivate a sweep (β_q × D × N_ACTIVE) as the
follow-up, exactly as resonance's locking sweep followed its mechanism-existence check. A MOTION-FAILS
closes slate #4 cheaply and adds a convergent data point to the survival-by-renewal / medium-not-wire
thesis. Either way the α K-field balance (Exp-151) remains untested here (fixed W, no per-value K-field) —
that is the compositional-K track's job (slate #3).
