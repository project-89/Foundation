# DRIVE-MAPS PREREGISTRATION — which input map maximizes held-out separation, and is any PHYSICALLY FORCED?

*Foundation Build-phase prereg, 2026-07-08 · rig `experiments/ep_kuramoto/drive_maps.py` (OWN NEW file).
This document is **frozen BEFORE any scoring**: the arms, the controls, the ruler, the anti-PPL pre-cert,
and the five both-way verdict tokens with their numeric thresholds are all committed here. The verdict run
is **GATED** (`--confirm-verdict` AND this file git-committed-clean, mirroring
`mouth_lattice.py:1078-1082`) and the Build agent does **NOT** fire it — the orchestrator commits this
prereg and fires the grid. Every `file:line` below was opened on disk this session before being cited
(INTEGRITY SCAR discipline). No number is remembered; each is either produced by the algebra/rig or read
from a frozen token / kernel node at its cited line.*

**Tiers (never rounded up):** `PROVEN-KERNEL` [Lean, blessed-three `{propext, Classical.choice,
Quot.sound}`, no `sorry`] · `PROVEN-PAPER` · `DERIVED` [algebra] · `MEASURED` [this rig, seeded
deterministic] · `CARRIED` [frozen token / imported] · `HYPOTHESIS` [what the rig tests] · `REFUTED`.

**Inherits the standing errata (`docs/ERRATA_2026-07-09.md`, `c827103`).** W3 is RESOLVED-BY-CONCESSION and
SCOPED-TO-TOY (conditional on W2). W2 is NOT "the only wall"; the cancellation lemma reproduces
ROUTING-FAILS only and is silent on RESONANCE/GAUGE-FAILS. GROWTH placement is UNRESOLVED (quantization),
not null. Separation-optimal is DEEP-ORDERED, not the edge, **not `2/π`** — the canon constants
(`z=4`, `K_BKT`, `R₀=0.30320246`) appear in NO derivation here (anti-circularity).

---

## 0. THE QUESTION (rank-1 for the program)

`docs/W2_DIAGNOSIS_2026-07-08.md §7` localized W2 as **rank-1 INPUT-MAP-BOUND**: on the SAME substrate,
the golden-ratio hash gives held-out concept-decode `0.118 ≈ chance 0.125`, while a similarity-preserving
map (M-1) gives `0.538` (~4.3× chance); Δ = `+0.420`. The single most consequential lever is therefore the
**drive map** that turns meaning into a substrate drive. This rig puts the candidate maps on ONE bench:

- **Q1** — which map maximizes **held-out concept separation** on the same substrate and operating point?
- **Q2** — is a **PHYSICALLY-MOTIVATED** map (native to the coupled-oscillator substrate) as good as / better
  than the **HAND-DESIGNED** similarity-preserving anchor (M-1)? i.e. is the winning map **FORCED** by the
  physics, or merely a good hand choice?

The derived criterion (`docs/DRIVE_MAPS_2026-07-08.md`, the P-track theory note): for a coupled-oscillator
substrate **similarity IS co-entrainment** — a drive map is admissible iff `meaning → drive → settle` is an
approximate isometry into the settled-state metric (CEI). This rig is the empirical test of the ranked
slate that note produced.

---

## 1. THE SUBSTRATE (frozen; faithful to W2)

Self-contained frozen-amplitude XY/Kuramoto medium `H = −Σ K_ij cos(θ_i−θ_j)` — copied faithfully from
`experiments/ep_kuramoto/w2_separation_diagnosis.py:63-116` and cited there, with ONE physics addition (the
native ω channel). `N` oscillators partition into content `C`, distractor `D`, readout `R`, hidden `H`.
Two drive channels:

- **PHASE** (Dirichlet clamp): `S=C+D` clamped; free `F=R+H` descends the restricted XY energy — the
  binding atom, `Foundation/Rung0_Substrate/BindingRelaxation.lean:90` (`restrictedEnergy_hasGradientAt`),
  `:148` (`binding_unique_critical_of_strictMonoGrad`, leg iii conditional on the convex branch), `:164`
  (`kuramoto_binding_omegaLimit_subset_critical`). PROVEN-KERNEL.
- **OMEGA** (native channel): only `D` clamped; `C+R+H` free and evolve `θ̇_i = ω_i − ∇_i H` (Kuramoto
  natural frequency). This is what the ENGINE actually does — `organism.rs:267-273` injects the token drive
  as `self.l1.omega[i] = drive[i]`, and `kuramoto.rs` steps `let mut d = phase.omega[i]; // natural
  frequency`. CARRIED (engine, read on disk). Readout is taken in the **co-rotating frame** (subtract the
  circular mean of the free set) so the map is invariant to the global drift a constant ω-tilt induces.

Coupling `K = g·B`, `B` a fixed random symmetric bond structure; step `0.9/L` Gershgorin
(`w2_separation_diagnosis.py:91-93`). The substrate operating point `g0` is **DEEP-ORDERED** (fixed,
shared across all maps — `W2 §5`: separation lives deep-ordered, NOT the edge). Only each map's own drive
amplitude sweeps (§3).

**Semantics** (`w2_separation_diagnosis.py:151-166`): `C` concepts as well-separated unit-sphere centroids;
each surface token (synonym) = centroid + jitter (paraphrases co-locate).

---

## 2. THE ARMS (track P ranked slate — top-3 physical + the two anchors)

| arm | channel | code | role | rank |
|---|---|---|---|---|
| `golden_phase` | phase | golden-ratio hash of token id (`encoding.rs:19-23`) | **FLOOR anchor** — meaning-BLIND by design; must ≈ chance | — |
| `m1_phase` | phase | JL random projection `R^d→phases`, `wrap(g·P·m)` | **HAND-DESIGNED anchor** (== JL, `DRIVE_MAPS §3c` "the map that WON W2", 0.538); the target to match/beat | anchor |
| `omega_jl` | **omega** | the SAME `P`, injected as ω = `g·zscore(P·m)` | **PHYSICAL #1** — the engine's native channel; FORCED (engine already drives ω). `m1_phase` vs `omega_jl` isolates CHANNEL (identical code) | 1 |
| `population_phase` | phase | RBF place code, `wrap(g·exp(−‖m−cⱼ‖²/2σ²))` | **PHYSICAL #3** — graded field-overlap == similarity (metric code, not lookup) | 3 |
| `omega_golden` | omega | golden hash on the ω channel | **CHANNEL-ONLY control** — the native channel WITHOUT meaning must stay at chance | — |

**JL == M-1.** The JL random projection (track P #2) and the W2 M-1 anchor are the SAME map class
(`w2_separation_diagnosis.py:179` `simprep_map` IS a random projection); `m1_phase` serves as both. The
distinct physical contrasts the rig actually tests are **CHANNEL** (phase-clamp `m1_phase` vs native ω
`omega_jl`, identical `P`) and **CODE** (JL vs population overlap). TOPOLOGICAL/winding is REFUTED-BY-DESIGN
(`DRIVE_MAPS §3e`, `WINDING-NO-SEPARATION` `19149d3`) and is not implemented — a metric-destroying code
cannot be an admissible drive map, and the frozen token already retrodicts it.

---

## 3. OPERATING POINT — swept per map, SELECTED on train-internal validation (no test up-bias)

DRIVE_MAPS §2.5: each map must occupy the right point in the Arnold tongue — the "concept spread vs tongue
width" knob. A single fixed drive gain would predetermine the answer (a too-small ω gain sits deep
over-bound where separation dies, `DRIVE_MAPS §2.3`). So each arm is scored at its **best operating point
over a pre-committed knob grid**, and — decisively for the metric-scale discipline — the knob is
**SELECTED on a TRAIN-internal FIT→VAL split and the held-out number is reported on the DISJOINT TEST
split** (`score_arm`, `split_syn3`: fit 0.5 / val 0.25 / test 0.25). The sweep therefore **never selects on
the test labels** — this closes the selection-on-test up-bias (the sixth would-be metric-scale bite, after
PPL-blindness / eigengap-closure / cos-overlap-dilution / the n=8 artifact / the raw-Hungarian +0.167).

Pre-committed knob grids (verdict scale): `knobs_phase = [0.5, 1.0, 2.0]`,
`knobs_omega = [1.0, 3.0, 5.0, 8.0]`, `knobs_pop = [1.0, 3.0, 6.0]`. The substrate coupling `g0 = 3.0`
(deep-ordered) is fixed and shared — only the per-map drive amplitude sweeps, so the comparison across maps
is fair (same substrate, same operating regime).

---

## 4. THE RULER + THE THREE CONTROLS

**Ruler (SCALE-ROBUST — never a raw recovery).** HELD-OUT concept-decode accuracy: a ridge probe FIT on
TRAIN synonyms, SCORED on DISJOINT TEST synonyms (`w2_separation_diagnosis.py:252` `heldout_decode_acc`;
:279 `binary_dprime_heldout`). This is exactly the fixed two-sided ruler W2 built; it is NOT a
raw-Hungarian recovery (the W2 diagnosis caught a raw-Hungarian up-bias of `+0.167` at C=8 — this rig
avoids that family entirely). chance = `1/C`.

**Anti-PPL metric PRE-CERT (two-sided, HARD-GATED FIRST, at verdict scale).** `precert_ruler`
(`w2_separation_diagnosis.py:311-345`): the ruler must **DETECT** a planted concept signal that generalizes
across held-out synonyms (`acc ≥ chance+0.25` AND `d′ ≥ floor+1.0`) AND **REJECT** a private-null
(`|acc−chance| < 0.08`). Fail → **VOID** (UNCERTIFIED, abort before any scoring).

**Control (a) — SCRAMBLE per similarity-preserving map.** Same projection / same DOF, similarity
DESTROYED: each token gets a PRIVATE meaning vector (`private_meaning`), so synonyms no longer co-activate.
Isolates the MECHANISM (similarity preservation) from raw INPUT-CODE CAPACITY. A map whose win survives
scrambling is winning on capacity, not similarity — its win is void. The scramble is swept over the
IDENTICAL knob grid and reported at its own best (conservative).

**Control (b) — MATCHED-DOF across maps, asserted NUMERICALLY** (`assert_matched_dof`): every arm drives
`N_C` content dims and decodes `2·N_R` readout dims; every projection is `(N_C × d)`; every scramble reuses
the IDENTICAL projection object as its parent (checked by output equality on a shared private draw). A
failed assertion → **VOID**.

**Control (c) — DRIVE-SIDE CEILING.** Supervised held-out decode AT THE DRIVE ITSELF (the clamp phases for
the phase channel; the ω vector for the ω channel), before the settle. A map that fails at the readout is
attributed to the **MAP** (drive ceiling ≈ chance) vs the **SUBSTRATE** (drive ceiling clears chance but
settled readout ≈ chance).

---

## 5. THE FIVE FROZEN BOTH-WAY VERDICT TOKENS (adjudication frozen here; identical to `adjudicate()`)

Seed-mean held-out acc per arm. `chance = 1/C`. Frozen thresholds (module constants in `drive_maps.py`):
`CLEAR_MARGIN = 0.15` ("clears chance"), `TIE_BAND = 0.05` ("matches/ties"), `SCR_DROP = 0.08` (scramble
"drops to chance"), `SCR_BEAT = 0.10` ("beats own scramble"), `FLOOR_TOL = 0.06` (golden floor sane).
`PHYS = {omega_jl, population_phase}`, `phys_best = max`; `M-1 = m1_phase`; `sim = {m1, omega_jl,
population}`.

**Structural gates (→ VOID):** pre-cert PASS · adjudicator self-test PASS (both-way, §6) · matched-DOF OK ·
floor OK (`|acc_golden − chance| < 0.06`). Any fail ⇒ **VOID**.

Decision order (most-specific first):

| # | token | fires when (DETECT) | two-sided guard (REJECT) |
|---|---|---|---|
| 1 | **ALL-FAIL** | NO map clears chance (not even M-1) **AND** the M-1 drive ceiling DOES carry meaning (`ceil_m1 > chance+0.15`) → the substrate cannot use ANY input map (a HARD NEGATIVE that **OVERTURNS** the W2 input-map claim) | if no map clears AND drive ceiling ≈ chance ⇒ **VOID** (map/rig broken, not a substrate result) |
| 2 | **SIMILARITY-IS-ALL-THAT-MATTERS** | all sim maps clear chance **AND** all pairwise within `TIE` **AND** all three scrambles drop to chance → the mechanism is similarity; the physics/channel is decoration | the scrambles (same DOF, no similarity) must drop — else the tie is a capacity artifact |
| 3 | **PHYSICAL-MAP-WINS** | `phys_best` clears chance **AND** `phys_best ≥ M-1 − TIE` (matches/beats the hand-designed anchor) **AND** `phys_best` beats its own scramble by `> SCR_BEAT` (which drops) → the physical map is **FORCED**, not chosen | the scramble control: a physical win that survives scrambling is capacity, not a forced map |
| 4 | **HAND-DESIGN-STILL-BEST** | M-1 clears chance **AND** `phys_best` clears chance (beats golden) **AND** `phys_best < M-1 − TIE` → M-1 wins; physical maps beat golden but miss the hand-designed anchor | golden floor + scrambles pin the "beats golden" bar |
| 5 | **VOID** | any structural gate failed (pre-cert / self-test / matched-DOF / floor) | — |
| — | UNRESOLVED | leaderboard fits no token cleanly (residual bucket; not one of the five) | — |

**Rationale for the #2-before-#3 order.** SIMILARITY-IS-ALL is the stronger, more conservative reading and
consumes the "everything ties" case: if the native-ω physics buys nothing beyond generic
similarity-preservation, every sim map lands in one tie band and the physics is decoration. PHYSICAL-MAP-
WINS then fires only when the physical map matches/beats M-1 **without** the full all-sim-tie (e.g. it
strictly beats M-1, or population lags) — attributing the result to the specific physical map, not to
generic similarity. This makes #2 and #3 mutually exclusive and both falsifiable.

---

## 6. ADJUDICATOR SELF-TEST (both-way, planted leaderboards)

Before any real scoring, `adjudicator_selftest()` feeds the adjudicator seven PLANTED leaderboards — one
that should fire each of the five tokens plus two VOID variants (precert-fail, floor-fail, map-broken) —
and asserts it returns the intended verdict. A self-test fail ⇒ VOID (a frozen token that does not fire
both-way is not a usable token). This is the "referee that can return FATAL" the E7 methodology finding
demands, built as a hard gate.

---

## 7. DETERMINISM + THE GATE

- **Deterministic:** numpy `default_rng` only, NO raw `hash()`. Every projection, semantics, split, and
  nuisance draw is seeded. Seeds `[0,1,2]` at verdict scale.
- **The gate (mirror `mouth_lattice.py:1078-1082`):** `run_verdict()` requires `--run --confirm-verdict`
  AND `prereg_committed()` — this file git-tracked and clean — BEFORE launch. Without both, the rig
  refuses and exits. The Build agent does NOT fire the verdict; it built + smoked + gated.
- **Smoke:** `--smoke` runs pre-cert + self-test + matched-DOF + one tiny scoring pass (<2 min), NOT the
  verdict. Smoke magnitudes are machinery checks, explicitly not promoted.

---

## 8. TIER LEDGER + HONEST GAPS

| # | statement | tier | basis |
|---|---|---|---|
| 1 | settle `Φ:d↦y⋆` is a function of the drive alone (binding atom) | PROVEN-KERNEL (leg iii cond.) | `BindingRelaxation.lean:90,148,164` |
| 2 | engine drives ω (`omega[i]=drive[i]`; natural frequency) with a meaning-blind golden hash | CARRIED (engine) | `organism.rs:267-273`; `kuramoto.rs` (`d = phase.omega[i]`); `encoding.rs:19-23` |
| 3 | held-out ruler DETECTs planted-generalizes + REJECTs private-null (anti-PPL, verdict scale) | MEASURED (pre-cert) | `precert_ruler`; copied `w2_separation_diagnosis.py:311-345` |
| 4 | M-1 / JL separates on the SAME substrate (~0.538, ~4.3× chance) | MEASURED (frozen, W2) | `W2 §3`; `w2_separation_diagnosis.py:179` |
| 5 | golden hash is meaning-blind BY DESIGN (synonyms → uncorrelated code) | CARRIED / MEASURED | `encoding.rs:16-18`; `W2 §3` cos-gap `−0.056` |
| 6 | winding/topological code destroys the metric (no separation window) | MEASURED (frozen) | `WINDING-NO-SEPARATION` `19149d3`; `DRIVE_MAPS §3e` |
| 7 | ω-tilt has `H_FS=I` ⇒ CEI-2 automatic; the co-entrainment isometry criterion | DERIVED | `DRIVE_MAPS §2.3-2.4` |
| 8 | the ranked slate + all five §5 verdict tokens | **HYPOTHESIS** (rig GATED, NOT fired) | §2,§5 |

**Honest gaps.**
- **No verdict fired.** Every §5 token is HYPOTHESIS until the gated grid runs. The only MEASURED anchors
  are W2's `0.118`/`0.538` and the frozen `WINDING-NO-SEPARATION`.
- **Toy scale, synthetic meaning** (`C=8`, `N≈34`, sphere-centroid concepts, fixed random `P`). This tests
  the MECHANISM (channel × code × similarity), not the real L0/L1 wire; magnitudes are not promoted. The
  central open falsifier remains whether the rank-1 input-map claim transfers to the engine's ω-channel at
  scale.
- **The ω channel here is a self-contained mean-field realization** (co-rotating readout, natural-frequency
  tilt); it is faithful to `organism.rs`/`kuramoto.rs` in KIND (drive = ω) but is not the engine itself.
- **The operating-point sweep is over the drive amplitude only**; the substrate coupling `g0` is fixed
  deep-ordered per `W2 §5`. A different `g0` regime is out of scope (and `W2` already showed disordered
  nearly kills separation).
- **CEI-2 / soft-mode alignment is a HYPOTHESIS** (`DRIVE_MAPS §2.4`), not tested by these five tokens; the
  ω arm's "CEI-2 automatic" claim (`H_FS=I`) is derived, not measured on the engine.
- Canon constants (`z=4`, `K_BKT`, `R₀=0.30320246`) appear in NO derivation here (anti-circularity).

---

## 9. PROVENANCE (every file:line opened this session)

| claim | tier | source (read this session) |
|---|---|---|
| binding atom: restricted-grad, unique-on-convex-branch, ω-limit⊆critical | PROVEN-KERNEL (leg iii cond.) | `Foundation/Rung0_Substrate/BindingRelaxation.lean:90,148,164` |
| `finiteTempEP` general `ι`, general `u`, NO cosine — trains any coupling differentiable in K | PROVEN-KERNEL | `FiniteTempEP.lean:206` |
| cancellation: only the symmetric part exerts force (`kuramotoGrad_eq_symPart`) | PROVEN-KERNEL | `Cancellation.lean:53` (`antisym_dsum_symm_zero`), `:178` |
| engine injects drive as ω natural frequency; golden hash meaning-blind | CARRIED (engine) | `lattice_engine/src/organism.rs:267-273`; `kuramoto.rs`; `encoding.rs:1-23` |
| substrate / ruler / anti-PPL pre-cert / maps copied faithfully | CARRIED (probe) | `experiments/ep_kuramoto/w2_separation_diagnosis.py:63-116,151-192,238-345` |
| W2 rank-1 input-map-bound; golden 0.118 vs M-1 0.538; deep-ordered optimum | MEASURED (frozen) | `docs/W2_DIAGNOSIS_2026-07-08.md §3,§5,§7` |
| CEI criterion; ω `H_FS=I` ⇒ CEI-2 automatic; the ranked slate | DERIVED | `docs/DRIVE_MAPS_2026-07-08.md §2,§3` |
| the verdict gate pattern (`--confirm-verdict` + prereg-committed-clean) | CARRIED (pattern) | `experiments/ep_kuramoto/mouth_lattice.py:865-882,1078-1083` |
| standing errata (W3 concession, GROWTH unresolved, not-2/π) | CARRIED | `docs/ERRATA_2026-07-09.md E1,E3,E5` |

*Discipline: no verdict fired; no lake; this file + `drive_maps.py` are NEW files owned by the Build agent.
No git write (orchestrator commits). Read-only files respected (`w2_intervention.py`, `mouth_lattice.py`,
`MOUTH_AS_LATTICE`, `MOUTH_LATTICE_PREREG`, `W2_INTERVENTION_PREREG`, `BIPARTITE_NONRECIPROCITY`,
`Cancellation.lean` — cited, not edited).*
