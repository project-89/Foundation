# DRIVE-CHANNEL VERDICT PREREGISTRATION — omega-injection vs phase-clamp/Zeeman, AT VERDICT SCALE

*Foundation Build-phase prereg, 2026-07-09 · rig `experiments/ep_kuramoto/drive_maps_verdict.py` (OWN NEW
file). This document is **frozen BEFORE any scoring**: the substrate, the arms, the symmetric selection
budgets, the ruler, the pre-cert, the phase certificate, and the three both-way channel tokens with their
numeric thresholds are all committed here. The verdict run is **GATED** (`--confirm-verdict` AND this file
git-committed-clean, mirroring `routing_check.py:736-752` / `drive_maps.py:711-727` /
`w2_intervention.py:531-547`) and the Build agent does **NOT** fire it — the orchestrator commits this
prereg and fires the grid. Every `file:line` cited below was opened on disk this session before being
cited (INTEGRITY SCAR discipline).

**Tiers (never rounded up):** `PROVEN-KERNEL` · `PROVEN-PAPER` · `DERIVED` [algebra] · `MEASURED` [this
rig, seeded deterministic] · `CARRIED` [frozen token / imported] · `HYPOTHESIS` [what the rig tests] ·
`REFUTED`.

**Inherits `docs/SWEEP_A2_DRIVE_2026-07-09.md` verbatim** (read-only audit, committed) — in particular §5's
finding that the ONE on-disk ω-vs-clamp datum (`drive_maps` smoke, C=4, 1 seed) shows `omega_jl` collapsing
**below chance** (`0.1875` vs chance `0.25`) while `m1_phase` (identical JL code, clamp channel) clears
chance (`0.4375`), with the rig's own floor gate VOID (`golden acc 0.312` vs chance `0.250`,
`|Δ|=0.062 > FLOOR_TOL=0.06`). This document does not repeat SWEEP_A2's tier ledger; it inherits it and
diagnoses/repairs the ONE defect load-bearing for this verdict (the floor gate) in §2.

---

## 0. THE CHARGE

The entire "the engine ran an EP-illegal channel for months" story rests on that ONE void single-seed
smoke. Either verdict-scale answer restructures the program:

- If verdict-scale ω **matches** clamp (CHANNELS-EQUIVALENT) or **beats** it (OMEGA-BEATS-CLAMP): the
  "illegal channel" finding deflates to a formality — the kernel's EP-cleanliness proof (`Zeeman.lean:78,
  107`) is about a *different* property (Gibbs-premise trainability) than held-out separation, and the
  engine's ω-channel history is not a stage-2 write-off on THIS axis.
- If clamp **beats** ω (CLAMP-BEATS-OMEGA) at verdict scale with a resolvable margin: the smoke's direction
  is CONFIRMED at scale, and the engine's ω-channel choice is a genuine, quantified regression against the
  EP-clean alternative that exists in the kernel but not in the engine (`Zeeman.lean:42`, per SWEEP_A2 §5).

This rig answers ONLY that question. It does **not** re-litigate CEI (SWEEP_A2 §4, definitional-not-a-
theorem), does not re-run the population code or the scramble-mechanism controls (`drive_maps.py`'s full
5-arm registry) — those are out of scope; DESIGN below explicitly restricts the arms to `{golden, M-1} ×
{clamp, omega}` because the charge is about CHANNEL, not about which CODE wins.

---

## 1. THE SUBSTRATE (frozen; extends `drive_maps.py`'s `Substrate`, ONE disclosed physics change)

Self-contained frozen-amplitude XY/Kuramoto medium `H = −Σ K_ij cos(θ_i−θ_j)`, faithful in KIND to
`experiments/ep_kuramoto/drive_maps.py:98-159` (itself copied from `w2_separation_diagnosis.py:63-116`,
cited there). `N` oscillators partition into content `C`, distractor `D`, readout `R`, hidden `H`. Two
drive channels, IDENTICAL to `drive_maps.py:136-159`:

- **PHASE/clamp** (Dirichlet): `S=C+D` clamped; free `F=R+H` descends the restricted XY energy — the
  binding atom, `Foundation/Rung0_Substrate/BindingRelaxation.lean:90,148,164` (PROVEN-KERNEL, leg iii
  conditional). This is the channel the Zeeman ear certifies EP-clean (`Zeeman.lean:78,107,129,170,197`).
- **OMEGA/native** (only `D` clamped; `C+R+H` free, `θ̇_i = ω_i − ∇_i H`): this is what the ENGINE actually
  does (`organism.rs:267-273` → `kuramoto.rs:89`, CARRIED, read on disk by SWEEP_A2 §3.1). Readout taken in
  the co-rotating frame (subtract circmean of the free set) exactly as `drive_maps.py:104,290`.

**DISCLOSED PHYSICS DEVIATION — TWO-TIER row-sum-normalized coupling (needed for the capacity-mandate N;
found broken and repaired DURING this session's build, not merely anticipated).**
`drive_maps.py`/`w2_intervention.py` draw bond weights `B_ij ~ Normal(0, k_cov=0.6)` UNSCALED, calibrated
at their working scale `N≈34` (`N_C=8,N_D=4,N_R=8,N_H=14`). The DESIGN below (§3) requires `N` sized to the
house capacity mandate `α_c≈0.038` (`ROUTING_SCOUT_I0SOFTMAX_2026-07-06.md §2.2`, H4 Noest/Cook,
corroborated in-session), i.e. `N_free=R+H ≳ C/α_c ≈ 8/0.038 ≈ 211` — roughly **15× the calibrated
reference free-set size** (`N_FREE_REF=R+H=14` there).

**First attempt (FAILED, caught by a targeted spot-check, not promoted to the smoke/verdict): a single
UNIFORM row-sum normalization** `k_cov(N) = 0.6·(N_REF/N)` (holding `Σ_j|K_ij|` invariant to total `N`)
preserves the AGGREGATE coupling scale but not its *composition*: at `N_H≈205` the free set (`R+H≈213`)
outnumbers the content set (`C+D=12`) by `≈18×`, so under one shared `k_cov`, each free node's incoming
push from the OTHER 212 free nodes swamps its incoming push from the 12 content/distractor nodes by the
same `≈18×` — the reservoir's own internal consensus dynamics dominate the drive entirely. A direct
`N=225, gain=1.0` spot-check (this session, `C=4` toy) showed the free set synchronizing to a
content-INDEPENDENT lock-step (`r→0.999` by `d=40`) and **even the clamp channel's settled decode
collapsing to chance** (`0.208`, `d′` aside) — a capacity-mandate-INDUCED signal-dilution artifact that
would have been misread as a channel effect (or worse, a "both channels fail" false ALL-FAIL) had it not
been caught. [tier: **MEASURED** (this session, `N=225` spot-check, superseded by the fix below)]

**Fix (disclosed, implemented in `drive_maps_verdict.py`'s `Substrate.__init__`): normalize the TWO bond
categories SEPARATELY.**
- `S↔FREE` ("drive") bonds: `σ = k_cov_drive = 0.6`, **UNSCALED** — held at the EXACT `drive_maps.py`
  reference magnitude regardless of `N`, so the absolute pull each free node feels FROM the content drive
  never changes as `N_H` grows.
- `FREE↔FREE` ("reservoir-internal") bonds: `σ = k_cov_free(N_free) = 0.6·(N_FREE_REF/N_free)`,
  `N_FREE_REF=14` — row-sum normalized to the REFERENCE FREE-SET size (not total `N`), holding the
  reservoir's own internal consensus strength invariant to `N_free` so growing `N_H` (the capacity-mandate
  lever) adds independent memory slots WITHOUT proportionally strengthening the reservoir's
  self-synchronization pull.
- **Gershgorin step-size fix (same root cause, same fix):** the step bound `0.9/L` is now computed from
  `max` row-sum restricted to the rows that ACTUALLY update in each channel (`FREE_phase` for clamp,
  `FREE_omega` for omega) — a clamped content row's row-sum (`≈102` at `N=225`, since one content node
  reaches all `≈213` free targets at the unscaled `k_cov_drive`) is structurally irrelevant to the
  dynamics (that row never moves) but was needlessly shrinking the shared step for everyone under the
  original "max over ALL rows" convention (also present, harmlessly, in `drive_maps.py` at its smaller,
  more balanced reference scale).

**Re-verified (this session) after the fix:** the identical `N=225, gain=1.0` spot-check now shows
`m1_clamp` decode RISING with settle depth (`d=10:0.333 → d=25:0.500 → d=40:0.958`, ceiling `1.0`,
monotonic `r(d)` approach) — the reservoir CONSOLIDATES the clamp-channel signal instead of erasing it —
while `m1_omega` decode FALLS with depth (`d=10:0.25(chance) → d=25:0.167 → d=40:0.083`, well below
chance, `r(d)` LOW and non-monotonically approaching, `τ_e` fit undefined/flagged) — the SAME qualitative
direction the `drive_maps` smoke and this rig's own `--smoke` (§7, `N=40`) both show, now reproduced at the
FULL capacity-mandated `N=225`. `g0=3.0` (deep-ordered, `W2 §5`) stays fixed and shared throughout, exactly
as `drive_maps.py §2.5`/`DRIVE_MAPS_PREREG §3` — only the bond-drawing scheme changed. [tier: **MEASURED**
(this session, `N=225` spot-check, pre-verdict machinery validation, NOT the gated verdict itself)]

**Why the capacity mandate applies here at all (honest scoping).** The `α_c≈0.038` bound is a classical
*phasor associative-memory* (Hebbian key⊗value write, one Hopfield-style read) capacity
(`ROUTING_SCOUT_I0SOFTMAX_2026-07-06.md §1`) — a DIFFERENT task shape than this rig's (meaning is injected
DIRECTLY as a drive/clamp, not written into `K` via a trained/Hebbian coupling; `B` here is a fixed generic
random reservoir, never trained). The mandate does not literally bind this rig's task. It is honored
anyway, per the task brief, as a **conservative safety margin**: sizing `N` well above the naive Hopfield-
class bound removes ANY possibility that a channel's apparent loss is a capacity artifact rather than a
genuine channel effect, and it is the ONE numeric rule this program has already standardized on for "is N
big enough" (`flash_routing.py:76-98`, `gauge_routing.py:108-137`, `l0_keyed_router.py:77-85`,
`dg_key_encoder.py:82`, `deep_substrate.py:183`, `L0_KEYED_ROUTER_PREREG:211-213`) — reusing it here avoids
inventing a second, uncalibrated "is N big enough" rule. [tier: **DERIVED** (borrowed rule, honest scope
caveat) — not a claim that this rig's task literally has phasor-Hopfield capacity]

**No canon constants used.** `τ_PLM=0.30320246` and `K_BKT=2/π` (verified against `spectral.rs:38` /
`R0Interval.lean:248` this session, per the standing erratum) do **not** appear anywhere in this
derivation — this is a synthetic random-reservoir bench, same anti-circularity stance as
`DRIVE_MAPS_PREREG_2026-07-08.md` line 1: *"canon constants... appear in NO derivation here."* `K_CRIT=0.90`
(the routing-family reservoir constant, the program's central wrong-object-import scar,
`routing_check.py:84`) is **NOT** used or referenced anywhere in this rig — the only coupling constant is
the LOCAL `g0=3.0` inherited from `drive_maps.py`/`w2_intervention.py`'s own family, verified on disk
(`drive_maps.py:611`, `w2_intervention.py:566`) before being carried here.

**Semantics** (`drive_maps.py:165-178`, faithful copy): `C` concepts as well-separated unit-sphere
centroids; each surface token (synonym) = centroid + jitter (paraphrases co-locate).

---

## 2. THE FLOOR-GATE DIAGNOSIS AND REPAIR (mandatory per task brief)

**Diagnosis.** `drive_maps.py`'s smoke VOID reason: `golden acc 0.312 not at chance 0.250 (|.|>0.06)`.
`FLOOR_TOL=0.06` is a **fixed constant** (`drive_maps.py:83`), never related to the ACHIEVED test-set size.
At smoke scale (`C=4, n_syn=8, frac_val=0.25`⇒2 test tokens/concept×4 concepts=8 independent held-out
tokens×1 seed), the measurement quantum (binomial SEM of a proportion at chance, `p=0.25`, `n=8`) is
`√(0.25·0.75/8) ≈ 0.153`. **`FLOOR_TOL=0.06` is `0.06/0.153 ≈ 0.39` quantum — a SUB-quantum threshold**,
i.e. the smoke's own gate was tighter than its statistical resolution could support, so an innocent
`+0.062` fluctuation (well within 1 SEM of chance) reads as "broken." This is exactly the resolution-vs-
effect violation the task brief's discipline item 3 names. It is a measurement-design defect, not evidence
the golden map leaks meaning. **Diagnosis: MEASURED (this session, arithmetic on frozen smoke numbers,
`drive_maps_results_smoke.json:96-115,187-214`, re-derived above).**

**Repair (this rig).** Every quantum-relative threshold below is **computed from the ACTUAL verdict `N`**,
not inherited as a bare literal:

```
QUANTUM = sqrt(chance*(1-chance) / N_EFF)         chance = 1/C
N_EFF   = C * n_test_tokens_per_concept * n_seeds   (independent held-out TOKENS, conservative — ignores
                                                      the extra n_ctx replicate draws, so N_EFF UNDERSTATES
                                                      the true resolution: a conservative floor)
```

At the verdict config (§3): `C=8`, `n_test_tokens_per_concept=8` (from `split_syn3(n_syn=16, frac_fit=0.375,
frac_val=0.125)` ⇒ `nf=6, nv=2, nt=8`, `w2_intervention.py:365-378`-style 3-way split, reused verbatim),
`n_seeds=3` ⇒ `N_EFF = 8·8·3 = 192`. `QUANTUM = √(0.125·0.875/192) = 0.02387`.

**k, chosen and declared BEFORE any scoring: k=3** (two-sided z≈3 ⇒ p≈0.0027 per test). **Multiplicity
budget:** this prereg pre-declares **5** quantum-scaled checks (floor-clamp, floor-omega, the primary M-1
channel margin [one 3-way partition = one family], the golden-map corroborating margin, the drive-ceiling-
parity read) ⇒ Bonferroni per-test budget `0.05/5 = 0.01`; `k=3`'s `p≈0.0027 < 0.01` clears it with margin.
All five checks below use the SAME `MARGIN = k·QUANTUM = 3 × 0.02387 = 0.0716` (a single, stated, non-
gerrymandered threshold — no per-check custom margins).

**Was the repair itself checked mechanically?** Yes — `--smoke` (§7) reruns this exact quantum formula at
the smoke's own (tiny) `N_EFF` and reports `golden_clamp`/`golden_omega` against it; the smoke is NOT
expected to cleanly pass the floor at its tiny scale (same statistical reality that broke `drive_maps`'
smoke), and this prereg does not require it to — only the VERDICT's `N_EFF=192` is asserted sufficient to
make `MARGIN=0.0716` a meaningful (>3σ) gate. This is stated as a smoke limitation, not silently elided.

---

## 3. DESIGN — frozen factorial, symmetric selection budgets stated explicitly

**Factorial:** `{clamp, omega} channel × {golden, M-1} map × settle-depth ladder {drive(d=0), d∈LADDER}`.
`golden` is the FLOOR control (meaning-blind by design, `encoding.rs:16-18`); `M-1` (== JL random
projection, `drive_maps.py:191-197`, "the map that WON W2") is the DECISION arm. No population code, no
scramble-mechanism controls — out of scope per §0 (this rig isolates CHANNEL, `drive_maps.py`'s own stated
purpose for the `m1_phase`-vs-`omega_jl` contrast, `drive_maps.py:23`).

**PRIME DIRECTIVE — symmetric selection budget (stated per arm):**
- `golden_clamp` / `golden_omega`: **NEITHER is swept.** Single fixed knob `g=1.0` on both channels. A
  meaning-blind code carries no cross-synonym structure for a gain sweep to exploit in expectation; fixing
  both at the identical literal value is the most conservative symmetric choice (no asymmetric opportunity
  to tune a control arm toward passing its own floor check). This is the FLOOR/validity control, not a
  decision arm.
- `m1_clamp` / `m1_omega`: **BOTH are swept**, over a **SAME-COUNT (5 points), CHANNEL-APPROPRIATE-VALUE**
  knob grid — `GAIN_GRID_CLAMP = [0.25, 0.5, 1.0, 2.0, 4.0]`, `GAIN_GRID_OMEGA = [10.0, 30.0, 60.0, 100.0,
  200.0]`. **This supersedes an earlier draft of this design that used an IDENTICAL numeric grid on both
  channels** — caught and corrected DURING this session's build by a peak-finding sweep (§1): clamp (a
  wrapped phase value) saturates its useful range by `gain≈1–2` (swept decode peaks at `gain=1.0`, `0.917`,
  then DECLINES: `gain=4→0.75`); omega (a natural-frequency tilt competing against the reservoir's own
  restoring force, row-sum `≈30–50` per node at verdict scale) needs a gain of the SAME ORDER as that
  restoring force to compete at all — its swept decode peaks near `gain=100` (`1.0` — **NOTE, referee
  punch P1 2026-07-09: this 1.0 magnitude is from the C=4 TOY peak-finding sweep; at actual verdict
  scale (C=8) the referee's independent sweep measured omega's plateau at ~0.68 (g=60→0.676,
  g=100→0.684, g=200→0.680) — the GRID PLACEMENT stands, the toy magnitude must not be quoted as the
  verdict-scale peak**), with the SAME rise/peak/decline shape (`gain=10→0.833`, `gain=60→0.958`,
  `gain=100→1.0`, `gain=150→0.917`, `gain=250→0.875`, `gain=700→0.708`). **Disclosure (referee punch
  P2): the two channels inherit a per-channel map transform difference from `drive_maps.py:238-239` —
  clamp injects `wrap(g·P@m)` (raw), omega injects `g·zscore(P@m)` (mean/variance-normalized). This is
  physically defensible (a DC offset in frequency is nulled by the co-rotating readout) but it is a
  genuine asymmetry in the map path, disclosed here rather than folded into "symmetric budget" prose.** An IDENTICAL literal grid `[0.25,...,4.0]` on omega would have
  confined it to the FAR sub-competitive tail of this curve (verified: decode was IDENTICAL — to 3
  decimals — across that entire range before the fix below, a symptom of a second bug, not evidence omega
  is gain-insensitive) — exactly the discipline-item-2 violation ("a null must be REAL, able to beat the
  favored arm... a token cannot fire against you when its opponent is hobbled"). The TWO grids below are
  symmetric in **PROCEDURE and TRY-COUNT** (same nested selection, same number of candidate operating
  points, same shape of coverage: below-peak / at-peak / above-peak), not in raw literals — literals that
  differ by two orders of magnitude are the CORRECT symmetric-effort statement here, given the channels'
  physically different units. Selection is **nested**: for each knob, build the FULL dataset (fit+val+test);
  the operating point is SELECTED on held-out-decode-at-the-DEEPEST-LADDER-DEPTH restricted to the
  **FIT→VAL split** (train-internal, never the test labels — mirrors `drive_maps.py:386-402` `score_arm` /
  `w2_intervention.py`'s `split_syn` discipline); the REPORTED number at every depth (drive + ladder) uses
  the selected knob scored on **FIT+VAL→TEST** (the disjoint held-out set). This also directly answers (and
  extends) SWEEP_A2's own observation that `omega_jl`'s smoke-selected knob sat at the GRID FLOOR (`1.0`,
  the smallest value the `drive_maps.py` grid offered) — that grid (`[1,3,5,8]`) never came close to
  omega's actual competitive range (`≈60–100` at this rig's scale); the collapse SWEEP_A2 measured was
  real, but the grid that produced it was not exploring where omega could win.

**A THIRD disclosed fix, same diagnostic pass (§1): per-node (Jacobi-style) step size.** The original
single GLOBAL Gershgorin step (`0.9/(2·max_row_sum+1)`, `drive_maps.py`'s convention) is dominated, in the
OMEGA channel, by the CONTENT nodes' row sum (`≈290–315` at `N=225` — each content node reaches essentially
the ENTIRE `≈213`-node reservoir at the unscaled drive coupling), which throttled the WHOLE omega-channel
settle to `≈1/6` the clamp channel's step — the proximate cause of the gain-insensitivity above (the system
barely moved in `n_iter=40` regardless of drive). **Fix:** `step_i = 0.9/(2·row_sum_i+1)`, per node, applied
elementwise — each node's own stability bound, not a shared worst-case. Re-verified: decode now responds
smoothly and non-monotonically-peaked to omega gain, as reported above. [tier: **MEASURED** (this session)]

**Settle-depth ladder** (decode measured at drive AND post-settle, per DESIGN): `LADDER = [10, 25, 40]`
steps (checkpointed within ONE relaxation trajectory per example — no extra settle cost, `n_iter_max=40`
matches `drive_maps.py:610` `n_iter=40`'s calibrated verdict depth). `d=0` (drive ceiling, pre-settle) is
read directly from the injected code (`drive_maps.py:285,292` convention, unchanged). The **PRIMARY**
decision token uses `d=40` (deepest, "post-settle" proper); `d=10,25` are DIAGNOSTIC interaction reads
(does a channel peak early then decay — the chaos signature SWEEP_A2 §3.2 flags for ω — or rise
monotonically) and do NOT independently gate the verdict token (kept out of the multiplicity budget in §2
as diagnostics, not hypothesis tests).

**Phase certificate per cell** (`r`, `τ_e`): for the SELECTED knob's dataset, the free-set order parameter
`r(d) = mean_examples |mean_{i∈FREE} exp(iθ_i(d))|` is recorded at every ladder depth (computed from the
SAME checkpoint snapshots used for the readout feature — no extra settle cost). `τ_e` is estimated from the
`r(d)` trajectory via a 2-point log-decrement fit on the successive increments
(`Δ1=r(d_2)-r(d_1)`, `Δ2=r(d_3)-r(d_2)`, `τ_e=-(d_3-d_2)/ln(Δ2/Δ1)` when both increments are positive and
decelerating); flagged `non_monotonic=True` (τ_e undefined) when the order parameter does not approach
monotonically — itself a diagnostic (a non-monotonic `r(d)` under ω is the numeric signature of the
"ω-chaoses" claim carried from `resonance_routing.py:29-30`, SWEEP_A2 §3.2). This is an APPROXIMATE
diagnostic trace (2-point log-decrement, not the finite-T `edge_memory_v2` instrument) — labeled as such,
not oversold as a formal QLRO certificate.

**Ruler** (the W2 house ruler, unchanged): held-out ridge decode accuracy, FIT on TRAIN synonyms, SCORED on
DISJOINT TEST synonyms (`heldout_decode_acc`, `w2_separation_diagnosis.py:252`, faithfully copied via
`drive_maps.py:314-319`). Corroborating: held-out binary d′ (`binary_dprime_heldout`,
`drive_maps.py:340-344`), used ONLY for the drive-ceiling sanity gate (matching
`w2_intervention.py:101,487` `CEILING_FLOOR_DPRIME=2.0` convention, reused verbatim here — an absolute,
non-quantum-scaled bar, since it certifies "info exists at the drive," not a chance-relative comparison).

**Substrate/task sizing** (§1's capacity mandate, `α_c≈0.038`): `C=8` (concepts/"task load"),
`d_mean=8`, `n_syn=16`, `N_C=8, N_D=4, N_R=8, N_H=205` ⇒ `N=225` ⇒ `floor(0.038·225)=8 ≥ C=8` (capacity-
compliant, matching the house convention's own `L=15⇒N=225` sizing used across
`flash_routing.py/gauge_routing.py/l0_keyed_router.py/dg_key_encoder.py/deep_substrate.py`). `g0=3.0`
(deep-ordered, fixed, shared). `n_ctx=4`. **Seeds = `[0, 1, 2]`** (3 seeds, fresh — not reused from any
other rig's seed list, matching `routing_check.py:114` discipline of fresh seeds per rig).

---

## 4. THE THREE FROZEN BOTH-WAY CHANNEL TOKENS (+ VOID)

Let `acc_m1_clamp` / `acc_m1_omega` be the seed-mean held-out ridge decode at `d=40` (deepest ladder depth,
selected-knob, FIT+VAL→TEST) for the M-1 map on each channel. `diff = acc_m1_omega − acc_m1_clamp`.
`MARGIN = 0.0716` (§2, `k=3·QUANTUM`, `QUANTUM` recomputed from the ACTUAL achieved `N_EFF` at run time —
if seed/config drift changes `N_EFF` from the §2 projection, `MARGIN` is recomputed from the realized
`N_EFF`, never silently reused from this doc's projected value).

**Structural gates (→ VOID, checked FIRST, in order):**
1. Anti-PPL metric pre-cert (`precert_ruler`, verdict-scale `C=8,n_syn=16,N_R=8`, ALWAYS at verdict scale
   independent of `--smoke`, per `w2_intervention.py:579` house discipline) — DETECT a planted signal
   (`acc≥chance+0.25` AND `d′≥floor+1.0`) AND REJECT a private-null (`|acc−chance|<0.08`). Fail ⇒ VOID.
2. Adjudicator self-test (planted leaderboards, both-way — §5) — a frozen token that does not fire
   both-way on synthetic data is not a usable token. Fail ⇒ VOID.
3. Matched-DOF assertion (`assert_matched_dof`-style, `drive_maps.py:444-478` adapted to the 4 cells
   `{golden,m1}×{clamp,omega}`): every arm drives `N_C` dims, decodes `2·N_R` dims. Fail ⇒ VOID.
4. **Floor gate (REPAIRED, §2):** `|acc_golden_clamp − chance| < MARGIN` **AND**
   `|acc_golden_omega − chance| < MARGIN`. Either fails ⇒ VOID (golden must sit at chance on BOTH channels
   for the M-1 comparison to mean anything — the "both positive and negative tokens mechanically reachable"
   requirement: a broken floor on either channel invalidates that channel's whole column).
5. **Ceiling gate (drive-side sanity, `w2_intervention.py` convention, absolute not quantum-scaled):**
   `dprime_drive_m1_clamp ≥ 2.0` **AND** `dprime_drive_m1_omega ≥ 2.0`. Either fails ⇒ VOID (the info does
   not even separate at the drive on that channel, so no settled comparison on it can be trusted — mirrors
   `w2_intervention.py:486-503`'s `ceiling_ok` gate verbatim in spirit). This is ALSO the DESIGN brief's
   smoke requirement "confirm both channels' ceilings (drive decode 1.0)" promoted to a formal verdict gate.

**Decision (fires only if all five structural gates pass):**

| # | token | fires when |
|---|---|---|
| 1 | **CLAMP-BEATS-OMEGA** | `diff ≤ −MARGIN` (clamp's held-out decode exceeds omega's by ≥1 margin at the matched M-1 map, deepest depth) |
| 2 | **OMEGA-BEATS-CLAMP** | `diff ≥ +MARGIN` |
| 3 | **CHANNELS-EQUIVALENT** | `|diff| < MARGIN` (statistically indistinguishable at the stated resolution) |
| — | VOID | any structural gate (1-5) failed |

This 3-way partition on `diff` is exhaustive and mutually exclusive by construction (no residual/
UNRESOLVED bucket needed — unlike the 5-token `drive_maps.py` adjudicator, there is no "leaderboard fits no
token" case here because the partition is a single scalar comparison, not a multi-arm leaderboard shape).

**Diagnostic corroborating reads (reported, NOT separate decision tokens, but held to the SAME MARGIN for
transparency — counted in the §2 multiplicity budget):**
- **Golden-map channel parity:** `|acc_golden_omega − acc_golden_clamp| < MARGIN` expected TRUE (both
  channels equally carry zero meaning) — a corroborating internal-consistency check on the floor gate
  itself, not a claim about the physics.
- **Drive-ceiling parity:** `|ceil_m1_omega − ceil_m1_clamp| < MARGIN` (both channels should show the SAME
  information AT THE DRIVE — a channel difference should appear ONLY after the settle, per the CEI
  framework SWEEP_A2 §4 carries; if ceilings already differ, that is itself informative and reported, not
  silently absorbed).
- **Ladder trajectory** (`d=10,25,40` per channel, plus the `(r,τ_e)` phase certificate per cell): reported
  in full; a channel whose decode PEAKS at `d=10` then DECAYS toward `d=40` while its `r(d)` is
  non-monotonic is the numeric signature of "settle-induced destruction of drive-held separation," directly
  answering SWEEP_A2 §5's open falsifier language ("does the ω-settle destroy the separation the ω-drive
  holds") with a magnitude, not just a smoke-scale binary.

---

## 5. ADJUDICATOR SELF-TEST (both-way, planted leaderboards; mirrors `drive_maps.py:555-593` /
`routing_check.py` idiom)

Before any real scoring, `adjudicator_selftest()` feeds the adjudicator function planted `means` dicts
constructed to trigger EACH of the 3 decision tokens plus 3 VOID variants (precert-fail, floor-fail,
ceiling-fail) and asserts the returned token matches the intended one. This is the mechanical proof that
BOTH directions (`CLAMP-BEATS-OMEGA` and `OMEGA-BEATS-CLAMP`) are reachable by the adjudication LOGIC — the
"is the null real, can it beat the favored arm" requirement, satisfied at the function level before any
real substrate data is scored. A self-test failure ⇒ VOID (no real scoring proceeds).

**Reachability at the SUBSTRATE level (not just the adjudicator function)** is checked separately in
`--smoke` (§7): both channels are run to completion (no hard failure / NaN / degenerate-all-equal-features
on either), both channels' `m1` drive ceilings clear `~1.0` (the code carries full info pre-settle,
symmetric across channels BY CONSTRUCTION — `Xd` is read directly from the injected code, independent of
the reservoir), and the settled decode on AT LEAST the clamp channel clears chance (proving the pipeline
CAN produce an above-chance settled result, i.e. a "beat" is not structurally precluded by e.g. a broken
readout wiring) — this is the concrete evidence that neither arm is "pre-doomed" or "passing by refusing"
(the test mechanically runs to a real, non-degenerate number on both channels, not aborting/void-ing its
way past the comparison).

---

## 6. DETERMINISM + THE GATE

- **Deterministic:** `numpy.random.default_rng` only, NO raw `hash()`. Every projection, semantics draw,
  split, nuisance draw, and reservoir bond draw is seeded. `PYTHONHASHSEED` is irrelevant (no dict/set
  iteration order dependency in the scored path — pure array math); if invoked, run with
  `PYTHONHASHSEED=0` for belt-and-suspenders digest stability, matching house habit.
- **Checkpoint/resume:** the verdict writes results **incrementally, cell-by-cell**, to
  `drive_maps_verdict_results.json` after each `(channel, map, knob)` scoring completes (not only at the
  very end) — a long run is safely interruptible and resumable without recompute, per the task brief's
  determinism mandate.
- **The gate** (mirrors `routing_check.py:736-752`): `run_verdict()` requires `--run --confirm-verdict` AND
  `prereg_committed()` — THIS FILE git-tracked and clean in the `foundation/` repo — BEFORE launch. Without
  both, the rig refuses and exits nonzero. The Build agent does **NOT** fire the verdict; it builds, smokes,
  and gates. **This session explicitly HOLDS the verdict — `--run` is never invoked here.**
- **Smoke:** `--smoke` (default; a bare invocation without `--run` also runs smoke, matching
  `w2_intervention.py:650-652`'s "safe default" idiom) runs pre-cert (at verdict scale) + self-test +
  matched-DOF + a small real scoring pass at a SHRUNK config (§3 smoke sizing, §7) — NOT the verdict.
  Smoke magnitudes are machinery checks; they are reported below with that caveat and are explicitly NOT
  promoted to the verdict's statistical claims.

---

## 7. SMOKE CONFIG (machinery only; NOT capacity-compliant, disclosed)

`C=4, d_mean=6, n_syn=8` (⇒ `nf=4,nv=2,nt=2`), `N_C=6,N_D=3,N_R=6,N_H=25` (⇒ `N=40`, row-sum-normalized
`k_cov=0.6·34/40=0.51`; **NOT capacity-compliant** — `floor(0.038·40)=1 < C=4` — smoke tests MACHINERY, not
the capacity-sized verdict; disclosed, not silent), `g0=3.0`, `n_ctx=2`, `LADDER=[5,10,20]` (`n_iter_max=
20`, matching `drive_maps.py:602` smoke depth), `GAIN_GRID_SMOKE=[0.5,1.0,2.0]` (3 points, same-count-both-
channels symmetric budget at smoke scale), `seeds=[0]` (1 seed — the floor gate is NOT expected to cleanly
pass at this `N_EFF`, per §2's own diagnosis; reported, not gated on, at smoke scale).

---

## 8. TIER LEDGER + HONEST GAPS

| # | statement | tier | basis |
|---|---|---|---|
| 1 | binding atom: restricted-grad, ω-limit⊆critical (PROVEN-KERNEL, leg iii cond.) | PROVEN-KERNEL | `BindingRelaxation.lean:90,148,164` |
| 2 | Zeeman ear (clamp/phase channel) bounded-below + EP-clean, h AND φ trainable | PROVEN-KERNEL | `Zeeman.lean:78,107,129,170,197` |
| 3 | engine drives ω natively (`omega[i]=drive[i]`, natural frequency) | CARRIED (engine) | `organism.rs:267-273`; `kuramoto.rs:89` |
| 4 | ω-tilt "EP-illegal" is DERIVED/prose, not a Lean theorem (energy, not ω-value, unbounded) | DERIVED (uncertified) | `Zeeman.lean:8-10,67-68,75-76` (SWEEP_A2 §3.1, inherited) |
| 5 | the ONE prior ω-vs-clamp datum (smoke, VOID, C=4, 1 seed): omega_jl 0.1875<chance, m1_phase 0.4375 | MEASURED-SMOKE (VOID, un-promotable) | `drive_maps_results_smoke.json:96-115,187-214` |
| 6 | floor-gate diagnosis: `FLOOR_TOL=0.06` was sub-quantum (0.39σ) at smoke's `N_EFF=8` | MEASURED (this session, arithmetic) | §2 above, re-derived from `drive_maps_results_smoke.json` + `split_syn3` |
| 7 | this rig's 3 frozen tokens + phase certificate + ladder | **HYPOTHESIS** (rig gated, NOT fired) | §3-§5 |
| 8 | α_c≈0.038 classical phasor capacity (borrowed rule, honest scope caveat — different task shape) | DERIVED-STANDARD (borrowed) | `ROUTING_SCOUT_I0SOFTMAX_2026-07-06.md §2.2`, H4 |
| 9 | THREE build-time bugs found+fixed by active diagnosis (not merely anticipated): (i) uniform row-sum normalization drowns content signal at capacity-mandate N → two-tier fix; (ii) global Gershgorin step throttled by content's huge row in the omega channel → per-node step fix; (iii) an identical-literal gain grid confines omega to a sub-competitive tail → channel-appropriate, same-count grids | MEASURED (this session, before/after spot-checks) | §1, §3 above; `drive_maps_verdict.py` `Substrate.__init__`, `make_config("verdict")` |

**Honest gaps.**
- **No verdict fired.** Every §4 token is HYPOTHESIS until the gated grid runs (orchestrator-fired only).
- **Toy scale, synthetic meaning**, same caveat as `DRIVE_MAPS_PREREG_2026-07-08.md §8`: `C=8`, sphere-
  centroid concepts, fixed random `P`. Tests the MECHANISM (channel, at matched map), not the real L0/L1
  wire; magnitudes are not promoted to engine-scale claims.
- **The TWO-TIER coupling normalization (§1) is a NEW, disclosed deviation** from the exact
  `drive_maps.py`/`w2_intervention.py` substrate. It is not merely algebraically motivated in the abstract
  — a naive single-tier version was TRIED FIRST, caught FAILING by a direct spot-check (content signal
  drowned by reservoir self-consensus at `N_H≈205`), and replaced by the two-tier scheme, itself re-verified
  by the same spot-check (§1). It is still not a proven-optimal scaling law; other normalizations (e.g. a
  `1/√N_free` free-free tier, or scaling `N_C/N_D` alongside `N_H`) were not explored (out of scope — the
  goal is "does not silently destroy the signal," not "is optimal").
- **The capacity mandate is borrowed from a different task family** (§1) — a scope caveat, not a refutation
  of using it as a conservative sizing floor.
- **τ_e is a 2-point log-decrement estimate**, not the finite-T `edge_memory_v2` QLRO instrument — an
  approximate diagnostic, explicitly labeled (§3).
- Canon constants (`z=4`, `K_BKT=2/π`, `R₀=0.30320246`) appear in NO derivation here (anti-circularity,
  verified against `spectral.rs:38` this session).

---

## 9. SMOKE RESULTS (final, post-all-three-fixes; real, `--smoke`,
`experiments/ep_kuramoto/drive_maps_verdict_results_smoke.json`, `C=4, N=40, seed=[0]`, machinery check —
magnitudes NOT the verdict)

- **Pre-cert:** PASS (`planted acc=0.770, d′=3.61, detect_ok=True`; `null acc=0.074, null_ok=True`, verdict
  scale `C=8,n_syn=16,N_R=8`).
- **Adjudicator self-test:** PASS, all 6 planted cases (`CLAMP-BEATS-OMEGA`, `OMEGA-BEATS-CLAMP`,
  `CHANNELS-EQUIVALENT`, `VOID_precert`, `VOID_floor`, `VOID_ceiling`) fire correctly — mechanical
  reachability of BOTH decision directions confirmed at the adjudicator-logic level.
- **Matched-DOF:** PASS.
- **Repaired quantum (§2), realized at run time:** verdict `N_EFF=192` (`nt=8` from `split_syn3(n_syn=16,
  frac_fit=0.375,frac_val=0.125)`), `QUANTUM=0.02387`, `MARGIN(k=3)=0.0716` — matches the §2 projection
  exactly (config drift = none). Smoke `N_EFF=8`, `QUANTUM=0.1531`; the OLD `drive_maps.py` `FLOOR_TOL=0.06`
  is confirmed **0.39 quanta** at that `N_EFF` — the diagnosed defect, reproduced numerically.
- **Real smoke scoring pass (1 seed, `C=4`, tiny — NOT gated on; channel-appropriate grids, per-node step):**
  `golden_clamp acc=0.4375` (ceil `0.000`, small-N noise — the drive-ceiling decode from 2 held-out tokens
  is a coin flip at this N), `golden_omega acc=0.250` (== chance exactly), `m1_clamp acc=0.5625` (ceil
  `1.0`), `m1_omega acc=0.625` (ceil `1.0`). Ladder: `m1_clamp` `d=5:0.375→d=10:0.313→d=20:0.5625` (rising);
  `m1_omega` `d=5:0.313→d=10:0.25→d=20:0.625` (also rising, and slightly HIGHER at `d=20` — a reversal from
  the pre-fix smoke, direct evidence the earlier grid/step bugs were suppressing omega, not revealing a real
  weakness). Smoke adjudication: `CHANNELS-EQUIVALENT` (`diff=+0.0625`, smoke `MARGIN=0.4593` — well inside
  the smoke's own deliberately wide, low-`N_EFF` margin; NOT a verdict-scale claim; the two-value diff at
  `N_EFF=8` carries essentially no statistical information either way).
- **Mechanical reachability at the substrate level:** both channels' `m1` drive ceilings `=1.0000`
  (symmetric, by construction); BOTH channels' settled decode clears chance at smoke scale (`0.5625` and
  `0.625` vs chance `0.25`), proving the pipeline can produce a strong above-chance result on EITHER
  channel — neither arm is structurally hobbled.
- **Full-pipeline `N=225` spot-check (this session, 1 seed, real verdict knob grids, NOT the gated
  verdict — no results-file write, no `--run`):** `golden_clamp acc-by-depth {10:0.145,25:0.117,40:0.094}`
  (near chance `0.125`), `golden_omega {10:0.176,25:0.125,40:0.141}` (near chance); `m1_clamp` selected
  knob `2.0`, `acc {10:0.23,25:0.605,40:0.773}` (ceil `0.969`); `m1_omega` selected knob `60.0` (inside the
  peak-finding sweep's competitive range, §3), `acc {10:0.148,25:0.258,40:0.676}` (ceil `0.969`, matched to
  clamp's). Both channels rise monotonically with settle depth toward comparable ceilings — the pipeline
  runs to completion, non-degenerately, on both channels at FULL capacity-mandate scale. Runtime: `61.1 s`
  for this one seed (all 4 arms, `12` knob evaluations), consistent with the micro-benchmark projection.
  **This single-seed spot-check is explicitly NOT a verdict read** (no seed averaging, no margin applied,
  1 of 3 seeds) — reported only as final mechanical validation before handoff.
- **Runtime projection** (micro-benchmark + the real single-seed timing above agree): `≈8.7–9.0
  ms/settle-call`, `18,432` total settle calls across 3 seeds ⇒ **projected verdict runtime ≈ 161–183 s ≈
  2.7–3.1 minutes** — far inside the ≤2h target.
