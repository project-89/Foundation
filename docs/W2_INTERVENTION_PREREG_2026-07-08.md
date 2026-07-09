# W2 INTERVENTION — PRE-REGISTRATION

*Foundation build note, 2026-07-08 · W2-track (own new files: `experiments/ep_kuramoto/w2_intervention.py`
+ this doc; no lake, no git write). This is a GATE: the rig is built, its both-way tokens are frozen
BELOW, the two-sided metric pre-cert is hard-gated FIRST at verdict scale, and the SMOKE is run and
reported verbatim — but the 3-seed verdict is **NOT fired**. Deterministic (numpy `default_rng` + scipy
`kmeans2`/Hungarian with fixed integer seeds only; NO raw `hash()`). Every internal citation was read on
disk this session before being cited (INTEGRITY SCAR discipline); every number in the SMOKE block is the
run's own output, not remembered.*

**Tiers (never rounded up):** PROVEN-KERNEL [Lean, blessed-three] · PROVEN-PAPER · DERIVED ·
MEASURED [this rig, seeded+deterministic] · CARRIED [frozen token / imported] · HYPOTHESIS · REFUTED.

---

## 0. What this rig tests, in one line

The W2 DIAGNOSIS (`docs/W2_DIAGNOSIS_2026-07-08.md:16-27`) localized the W2 wall as **MULTI-CAUSE, rank-1
INPUT-MAP-BOUND** and named the top-ranked intervention (`W2_DIAGNOSIS:231`): *"Replace the golden-ratio
hash with the M-1 similarity-preserving distributed input map."* **This rig tests that intervention
against honest anchors and pre-registers a two-sided verdict** — does swapping the input map lift
held-out concept SEPARATION at the settled readout above the standing DG-FAILS negative, on a
scale-robust ruler, beyond what matched capacity alone can buy?

---

## 1. The board this sits on (verified on disk this session)

- **W2 is the GATING wall.** `docs/READOUT_LEDGER_2026-07-08.md:99-105` separates three walls and
  assigns each a mechanism: **W1 dynamics** = the cancellation theorem (a *theorem*, `:103`); **W3
  decodability** = **RESOLVED-BY-CONCESSION, scoped-to-toy** — a learned-linear readout reads `0.979`
  (`:105`), but on a toy vehicle whose signal was *planted* (pre-settle decodability `1.000`), so W3's
  closure is **conditional on the substrate separating at all — which is W2** (`ERRATA_2026-07-09.md` §E5,
  `c827103`; the earlier "W3 CLOSED / W2 the only remaining wall" framing was down-tiered as a clean story
  that outran its evidence); **W2 representation** = the invariant key is not written into the settled L1
  state (`:104`), **measured, not the theorem**. The standing negative is `DG-FAILS-INFO-ABSENT`
  (`STATE.md:67`, frozen sha `062cd39`, `git cat-file`-verified this session): even a **supervised upper
  bound** reads only `d′≈1.0` / accuracy at chance.
- **The diagnosis's decisive numbers** (`W2_DIAGNOSIS:99-100,213`, produced by `w2_separation_diagnosis.py`,
  read on disk): under the golden hash the settled state decodes at `0.118 ≈ chance 0.125`; swap the M-1
  map onto the SAME substrate and held-out decode is `0.538` (~4.3× chance). Secondary causes are real but
  subordinate: CONTRACTION `G_emp≈0.05` (~18× compression, `W2_DIAGNOSIS:122-128`); the ORDERED phase is
  required and the optimum is **deep-stiff, not the marginal edge** (`W2_DIAGNOSIS:167-173`); CAPACITY is
  **meaning-gated** (`W2_DIAGNOSIS:196-205`, refining `GROWTH-HELPS-BUT-DOF-ONLY` `31d108c`).
- **The kernel frame** (line existence grep-verified this session): the substrate = the clamped relaxation
  of `H=−Σ K_ij cos(θ_i−θ_j)` (`Foundation/Rung0_Substrate/BindingRelaxation.lean:90`
  `restrictedEnergy_hasGradientAt`, `:148` `binding_unique_critical_of_strictMonoGrad`, `:164`
  `kuramoto_binding_omegaLimit_subset_critical`); the architecture-agnostic EP anchor
  (`FiniteTempEP.lean:206` `finiteTempEP`, general `u`, no cosine); `R0(2/π)=0.30320246`
  (`R0Interval.lean:253` `R0_two_div_pi_bound`). Nothing in THIS rig is Lean-blessed; it is **MEASURED**.

---

## 2. The intervention, the anchors, the controls (the five arms)

All arms run on the **IDENTICAL** substrate (same `N`, same reservoir, same bonds) at the **same
pre-registered operating point** `g_op = 3.0` (ordered/stiff — the diagnosis's intervention #2,
`W2_DIAGNOSIS:167-173,239`; ferromagnetic base ⇒ the free reservoir orders). Capacity is therefore matched
**by construction** between the anchor and the intervention; the two controls neutralize the two distinct
resources the M-1 map adds.

| arm | role | input map | read at |
|---|---|---|---|
| **golden** | **DG-FAILS ANCHOR** — the standing negative to beat | golden-ratio hash (`rolling_ep.py:156-163`) | settled readout |
| **m1** | **INTERVENTION** — the rank-1 fix under test | M-1 dense projection `R^d→phases` (similarity-preserving) | settled readout |
| **scramble** | **matched-CAPACITY control** — same projection DOF, mechanism removed | SAME `P`, applied to a per-token PRIVATIZED meaning (cross-synonym similarity destroyed) | settled readout |
| **scramble_grown** | **matched-DOF CAPACITY-MASQUERADE control** | scramble map **+ `N_extra` free reservoir DOF** (the growth lever, `31d108c`) | settled readout |
| **m1_drive** | **SUPERVISED CEILING / target** — what a trained probe achieves where the info provably lives | M-1 | the **DRIVE** (pre-settle; the `d′=10.85` analog, `READOUT_LEDGER:158`) |

**Why two controls (the growth lesson: capacity can masquerade as mechanism).** The M-1 map adds two
resources over the golden hash: (a) a dense `N_C×d` projection (input-code *capacity/expressivity*), and
(b) access to a continuous meaning vector. `scramble` matches **both** — same `P`, same continuous input —
but feeds a token-private vector, so the similarity-preservation **mechanism** is the only thing removed.
`scramble_grown` additionally hands the no-mechanism arm the historical masquerade resource —
**`+N_extra` reservoir DOF** (`GROWTH-HELPS-BUT-DOF-ONLY`, `31d108c`, `git cat-file`-verified: +0.125
held-out separation was capacity, not placement). The intervention must beat **both** on the primary ruler,
else the lift is capacity, not mechanism.

---

## 3. The ruler — SCALE-ROBUST eigvec-recovery (never cos-overlap)

**PRIMARY (the mandated scale-robust separation ruler).** Held-out **spectral-clustering RECOVERY** of the
`C`-concept partition — this is `deep_substrate.py:311` `_recovery_acc` (read on disk) generalized to
concept separation: z-score the settled readout features → median-σ Gaussian affinity → symmetric-
normalized Laplacian `L_sym = I − D^{-1/2} W D^{-1/2}` → the `C` lowest **eigenVECTORS** (numpy `eigh`,
deterministic) → NJW row-normalize → `kmeans2` → Hungarian match to the true concepts. It uses **no labels
to fit** (labels only set the post-hoc permutation), so it is a genuine held-out generalization read of the
settled *geometry*, and it is **capacity-immune** where a supervised probe is not — a trained probe can
stitch together many weak nuisance-correlated dimensions; unsupervised clustering cannot. Scored **only on
the disjoint TEST synonyms** the map's geometry was never selected on. Never a cos-overlap magnitude (the
dilution lesson; the diagnosis's own `−0.006/+0.039` drive cos-gap is *not* the verdict ruler).

**The smoke caught a real scale-sensitivity — chance-correction added by construction.** Raw Hungarian
recovery carries a finite-sample **up-bias**: the optimal permutation of a *random* clustering beats `1/C`.
The pre-cert's private-null measured this directly — at verdict scale (`C=8`) the raw-recovery null sat at
`0.292` vs chance `0.125` (**+0.167**), i.e. raw recovery is **not** a cleanly two-sided ruler (this would
have been a *fifth* scale-sensitivity bite, after PPL-blindness, eigengap-closure, cos-overlap dilution,
and the n=8 below-chance artifact). Fix, built in: report the **CHANCE-CORRECTED** recovery
`adj = clip((raw − floor)/(1 − floor), 0, 1)`, where `floor` is a per-call permutation-null estimated by
re-matching the *same* clustering against random label permutations. **`chance_adj = 0` at every scale.**
After correction the verdict-scale null falls to `0.095`; the pre-cert now passes two-sided (§4). This is
the guard doing exactly its job: refusing a ruler until it is certifiably two-sided.

**CORROBORATING (the DG-FAILS-comparable supervised axis).** Held-out supervised ridge **decode accuracy**
(chance-referenced — the exact analog of DG's `LEARNED-SEP` accuracy) + held-out binary Fisher `d′`. The
carried DG-FAILS `d′≈1.0` (`062cd39`) is the OFF-BENCH reference; **on this bench the wall = the golden
arm's decode ≈ chance**, reproduced live. The supervised axis confirms the geometry lift corresponds to a
trained probe now reading above chance; it does **not** replace the primary ruler (a supervised-only lift
is a W3-decodability effect, not a W2-separation win — see §7 the likely fork).

---

## 4. Metric pre-cert (HARD-GATED FIRST, at VERDICT scale, two-sided, BOTH rulers)

Runs **before any arm is scored**, always at verdict scale (`C=8`; the raw-recovery bias is itself
scale-dependent, so certifying at the tiny smoke scale would be meaningless). BOTH rulers must **DETECT** a
planted concept signal that *generalizes across held-out synonyms* (a shared per-concept readout mean) AND
**REJECT** a null of per-token-private codes with no cross-synonym structure (held-out generalization
impossible). Any gate fail ⇒ **VOID** (rulers uncertified, battery aborts).

| pre-cert (verdict scale, run this session) | planted — DETECT | null — REJECT | gate |
|---|---|---|---|
| eigvec-recovery (adj) | `0.539` (≥ 0.25) | `0.095` (< 0.10) | ✓ |
| supervised decode acc | `0.776` | `0.068` (\|·−0.125\|<0.08) | ✓ |
| supervised `d′` | `3.67` (≥ floor 0.48 + 1.0) | floor `0.48` | ✓ |
| | | | **PASS** |

---

## 5. FROZEN both-way tokens (pinned BEFORE the verdict fires)

Pinned margins (a priori; mirrored in `w2_intervention.py` module constants, `results.pinned_margins`):

| symbol | value | meaning |
|---|---|---|
| `RECOV_LIFT_MARGIN` | **0.15** | intervention adj-recovery must exceed the golden anchor's adj-recovery by ≥ this |
| `RECOV_CHANCE_MARGIN` | **0.15** | …AND exceed `chance_adj = 0` by ≥ this (a lift off the floor, absolute) |
| `SUP_DECODE_MARGIN` | **0.15** | supervised decode must exceed BOTH the golden anchor AND `chance=1/C` by ≥ this |
| `CTRL_MARGIN` | **0.10** | intervention adj-recovery must beat EACH capacity control by ≥ this |
| `CEILING_FLOOR_DPRIME` | **2.0** | the drive CEILING d′ must clear this, else the bench is broken ⇒ VOID |

Let `recov_lift_ok` = (`m1.recov ≥ golden.recov + 0.15` AND `m1.recov ≥ 0.15`);
`sup_lift_ok` = (`m1.decode ≥ golden.decode + 0.15` AND `m1.decode ≥ chance + 0.15`);
`lift_ok` = `recov_lift_ok AND sup_lift_ok`;
`ctrl_ok` = (`m1.recov ≥ scramble.recov + 0.10` AND `m1.recov ≥ scramble_grown.recov + 0.10`);
`ceiling_ok` = `m1_drive.dprime ≥ 2.0`. All on the **seed-mean** surface (3 seeds), the primary ruler
chance-corrected.

- **W2-BROKEN** ⟺ `lift_ok AND ctrl_ok AND ceiling_ok`. The intervention lifts held-out SEPARATION above
  the DG-FAILS anchor on the scale-robust eigvec-recovery ruler, a supervised probe corroborates
  (decode above chance and anchor), AND it beats **both** capacity controls. *Reading: the W2 wall was an
  INPUT wall — the M-1 map writes recoverable, context-invariant concept identity into the settled L1 state
  that the golden hash never could.*
- **W2-HELPS-BUT-CAPACITY-ONLY** ⟺ `lift_ok AND NOT ctrl_ok`. The intervention lifts above the anchor but a
  capacity control (matched projection DOF, or the same map with `+N_extra` reservoir DOF) reproduces it.
  *Reading: the lift is capacity/richer-code, not the similarity-preservation mechanism.*
- **W2-STANDS** ⟺ `ceiling_ok AND NOT lift_ok`. No robust lift above the DG-FAILS anchor on the scale-robust
  ruler. *Reading: the wall holds under the M-1 map.* (Sub-case flagged in the emitted `why`: if
  `sup_lift_ok` but `NOT recov_lift_ok`, a trained probe reads the settled readout — a **W3-decodability**
  effect — while the settle destroys the unsupervised-clusterable **geometry**, so the **W2 separation wall
  stands even though the info is linearly present**. This is the reconciliation of the diagnosis's
  supervised `0.538` with the S2 `~18×` contraction, on the stricter ruler.)
- **VOID** ⟺ pre-cert fails (either ruler) OR `NOT ceiling_ok` (the drive ceiling itself fails to separate,
  so no arm is trustworthy — the control is invalid).

Each token is falsifiable in both directions; none is the "hoped" outcome. **This is a GATE — the verdict
is not fired here.**

---

## 6. SMOKE (verbatim; machinery + the verdict-scale pre-cert gate only — NOT the verdict)

`python3 w2_intervention.py --smoke` — `C=4`, `N≈23`, `n_iter=20`, 1 seed. Runtime **0.1 s** (wall ~0.4 s).
Deterministic: a re-run reproduces `intervention_recovery = 0.027574686797301635` and the token bit-for-bit.
The smoke's arm numbers are **not** the verdict (tiny scale ⇒ the settle fully compresses); the CEILING
(drive) separating perfectly (`recovery 1.000, d′ 11.47`, `ceiling_ok=True`) confirms the bench is valid,
and the pre-cert (run at **verdict** scale even in smoke) PASSES two-sided.

```
==================================================================================================
W2-INTERVENTION RIG  (smoke=True, seeds=[0], C=4, chance=0.250, g_op=3.0 [ordered/stiff])
==================================================================================================

[PRE-CERT] two-sided guard on BOTH rulers @ VERDICT scale (planted-generalizes DETECTED + private-null REJECTED):
  planted:  recovery=0.539  d'=3.67  decode=0.776   (detect_ok=True)
  null:     recovery=0.095  d'_floor=0.48  decode=0.068  chance=0.125   (null_ok=True)
  => PRE-CERT PASS = True

[seed 0]  (g_op=3.0)
  DG-FAILS anchor  golden          recovery=0.012  d'=0.78  decode=0.250
  INTERVENTION    m1              recovery=0.028  d'=0.60  decode=0.250
  cap-ctrl (proj)  scramble        recovery=0.002  d'=0.50  decode=0.250
  cap-ctrl (grown) scramble_grown  recovery=0.111  d'=0.56  decode=0.250
  CEILING (drive)  m1_drive        recovery=1.000  d'=11.47  decode=1.000

==================================================================================================
SEED-MEAN SURFACE   (recovery = SCALE-ROBUST eigvec-recovery, PRIMARY;  d' = supervised held-out)
==================================================================================================
  arm               recovery   suphd-d    decode   note
  golden               0.012      0.78     0.250   DG-FAILS anchor (standing negative)
  m1                   0.028      0.60     0.250   INTERVENTION (M-1 sim-preserving)
  scramble             0.002      0.50     0.250   matched-capacity control (proj DOF, sim destroyed)
  scramble_grown       0.111      0.56     0.250   matched-DOF control (+reservoir capacity)
  m1_drive             1.000     11.47     1.000   supervised CEILING / target (drive)
  chance = 0.250   DG-FAILS carried d' = 1.0

VERDICT CHECKS:
  recov_lift_ok = False   sup_lift_ok = False   lift_ok = False
  beats_scramble = False  beats_grown = False   ctrl_ok = False   ceiling_ok = True

  >>> FROZEN TOKEN: W2-STANDS   (smoke scale — machinery only, not the verdict)
```

**Machinery sanity, single seed at VERDICT config** (`C=8, n_iter=40, g_op=3.0`; ~1 s; NOT the 3-seed
verdict, run only to confirm the ruler responds to the diagnosis-established effect and is not dead):
`golden` decode `0.068 ≈ chance` (DG-FAILS reproduced) · `m1` decode `0.745` (~6× chance — the diagnosis's
supervised lift reproduced and stronger at stiff `g`) · `m1_drive` ceiling `d′ 7.70`. **BUT** on the primary
scale-robust ruler `m1` adj-recovery is only `0.103` (vs golden `0.069`) and binary `d′ 0.52` — the settle
preserves a *linearly-decodable* concept direction while degrading the *unsupervised-clusterable geometry*.
The ruler is alive (it cleanly detects the ceiling at `0.899`); it is telling us the settled M-1 geometry
does not cluster by concept. **This previews the likely fork (§7); it is a preview, not the fired verdict.**

---

## 7. The likely fork the verdict will adjudicate (stated, not presupposed)

The machinery sanity suggests the honest outcome is **not** a clean W2-BROKEN. The divergence
— **supervised decode lifts strongly (`0.745`) while the scale-robust eigvec-recovery does not (`0.103`)** —
is exactly what the task's ruler-choice was built to expose: the diagnosis measured separation with a
*supervised* probe (`0.538`), which can exploit weak nuisance-correlated dimensions; the eigvec-recovery
ruler is capacity-immune and stricter. If the 3-seed verdict confirms the preview, the token is
**W2-STANDS with the flagged sub-case**: *the M-1 map moves the DECODABILITY axis (W3) but not the
SEPARATION geometry (W2)* — the settle's `~18×` contraction (`W2_DIAGNOSIS:122-128`, `G_emp≈0.05`) still
destroys the unsupervised-clusterable structure, so the W2 wall holds even though a trained probe reads the
readout. That would sharpen, not contradict, the diagnosis: the rank-1 INPUT fix is **necessary but not
sufficient** — it restores linear decodability but the *settle contraction* (rank-2) remains the barrier to
geometric separation, pointing the next build at reading **upstream of the settle** (the READOUT_LEDGER's
sharpest open, `:225-236`), not merely at the input map. The verdict may equally land **W2-BROKEN** if, at
`g_op=3.0` over 3 seeds, the geometry lift clears `0.15` and beats both controls. **Both are pinned,
both-way; the rig decides.**

---

## 8. Honest gaps (what this rig does NOT show)

- **Toy scale, synthetic meaning** (`C=8`, `N≈34`, sphere-centroid concepts, a *fixed random* M-1
  projection, not a learned/pretrained encoder). It tests the *mechanism* of the intervention, not the real
  L0/L1 wire; magnitudes are not promoted. The diagnosis's own falsifier stands
  (`W2_DIAGNOSIS:234-235`): a real M-1 wire (a frozen sentence-embedding → phase projection) must lift L1
  held-out separation on the real substrate, else W2 is not input-map-bound at L1.
- **The operating point `g_op=3.0` is pre-registered, not swept.** The diagnosis established stiffer-is-
  better for *supervised* decode; whether it is optimal for *unsupervised* eigvec-recovery is not assumed
  (stiffer coupling may over-contract the geometry). A single pre-registered `g` avoids a garden-of-forking-
  paths; a `g`-sweep would be a *separate* pre-registered rig, not a verdict knob here.
- **No BKT / `2/π` test.** The all-to-all graph has no critical point; the ordered/stiff regime is a phase,
  not a critical `K`. Whether the separation-optimal `K` extrapolates to `R0(2/π)=0.30320246`
  (`R0Interval.lean:253` `R0_two_div_pi_bound`) under FSS on a 2D XY lattice is untested (the diagnosis's standing S3 open).
- **Kernel status.** Nothing here is Lean-blessed; the cited kernel nodes frame the substrate. The rig is
  **MEASURED**.

---

*Provenance. Rig + results own new files under `experiments/ep_kuramoto/`. Read on disk this session before
citing: `docs/W2_DIAGNOSIS_2026-07-08.md`, `docs/READOUT_LEDGER_2026-07-08.md`, `STATE.md`,
`experiments/ep_kuramoto/w2_separation_diagnosis.py`, `experiments/ep_kuramoto/deep_substrate.py:280-323`
(the `_recovery_acc` eigvec-recovery ruler this rig generalizes), `experiments/ep_kuramoto/rolling_ep.py:63,156-163,197`.
Frozen shas `git cat-file`-verified this session: `062cd39` (DG-FAILS), `31d108c` (GROWTH-HELPS-BUT-DOF-ONLY),
`38d8d39` (settle-timecourse), `9b9b6d9` (SUBSTRATE-NOT-READOUT). Lean line-existence grep-verified:
`Foundation/Rung0_Substrate/BindingRelaxation.lean:90,148,164`, `.../FiniteTempEP.lean:206`,
`.../R0Interval.lean:253` (`R0_two_div_pi_bound`). HEAD at build time `234cf4e`.*

### Launch (GATED — the rig REFUSES to fire until this prereg is git-committed clean)

The verdict battery is behind a hard gate (`w2_intervention.py:main`, mirroring `mouth_lattice.py`): it
runs the SMOKE by default and fires the 3-seed verdict **only** with `--run --confirm-verdict` AND this
prereg git-tracked clean in the `foundation/` inner repo. A bare `python3 w2_intervention.py` runs the
smoke (safe default) — it can NOT silently fire the verdict.

```
cd experiments/ep_kuramoto
../../../.venv/bin/python3 w2_intervention.py --smoke                    # machinery + verdict-scale pre-cert gate; NOT the verdict
../../../.venv/bin/python3 w2_intervention.py --run --confirm-verdict    # GATED 3-seed verdict; refuses unless THIS prereg is committed clean; writes w2_intervention_results.json
```

Estimated runtime **< 30 s** (single-seed verdict config measured ~1 s; 3 seeds + pre-cert). The verdict
token is emitted to stdout and `results.verdict.token`. **Not fired in this build.**
