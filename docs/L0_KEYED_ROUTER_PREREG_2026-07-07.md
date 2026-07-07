# L0/DRIVE-KEYED FLASH OVERLAY — CROSS-CONTEXT ROUTING PRE-TEST — PRE-REGISTRATION (2026-07-07)

**BUILD + SMOKE pre-registration.** The verdict grid is GATED: `l0_keyed_router.py` (to be built)
refuses `--run` until THIS file is git-committed clean (house idiom: `flash_routing.py:531
prereg_committed`, reused verbatim). Nothing here is a verdict; the smoke proves machinery + the
anti-triviality guard (extended to genuine cross-context invariance) + the **cross-context `d′`-and-acc
deliverable, two L0 key sources against three reference lines** only. No lake, no run — theory + spec.

**Label discipline (house style, mandatory — never round a tier up):** `STANDARD-lit` · `DERIVED` ·
`DERIVED-STANDARD` · `EMPIRICAL` (a measured in-tree number) · `DESIGN-CHOICE` · `HYPOTHESIS` ·
`CONJECTURE-ours` · `REFUTED-BY-ANALYSIS`. **A rhyme is not a theorem. A NULL is a result.** Both-way
falsifiers are frozen before any run.

---

## §0 WHERE THIS SITS — THE ROUTING ARC CLOSED TO AN ARCHITECTURE; THIS TESTS ITS LOAD-BEARING CLAIM

Six frozen routing verdicts converge on one architecture: **route on L0 (the input/drive), not L1 (the
coupled reservoir).**

| # | verdict | token | commit | what it fixed |
|---|---|---|---|---|
| 1 | fixed-K in-medium | `ROUTING-FAILS` | `7560544` | precise structure in the equilibrium energy is scrambled by the collective settle. |
| 2 | resonance/frequency | `RESONANCE-FAILS` | `9d34617` | frequency addresses do not survive the medium. |
| 3 | gauge/phase-offset | `GAUGE-FAILS` | `f28eb39` | phase-offset addresses do not survive the medium. The S2 cancellation theorem ⇒ routing must be a fast NON-gradient OVERLAY, not in the energy. |
| 4 | Flash overlay | `FLASH-ROUTES-BUT-TRIVIAL` | `5293052` | the **WIRE WORKS** — a dedicated content-addressable overlay routes perfectly given clean keys (**ID-ceiling `acc = 1.000`**); the raw substrate **L1 fingerprint** can't key it (`acc ≈ 0.088 < chance`, `d′ ≈ 1.0`). |
| 5 | DG key-encoder | `DG-FAILS-INFO-ABSENT` | `062cd39` | even the **supervised** LDA upper bound can't lift `d′` off ~1.0 or `acc` off chance **when reading the fully-settled L1 fingerprint**. The invariant key is not recoverable *at the L1 readout*. |
| 6 | settle-timecourse | `MIXED` (winner `RAW`) | `38d8d39` | the confound **breaks cleanly**: the discriminative key is **robustly present and routable AT THE INPUT/DRIVE (L0)** — the **RAW-DRIVE anchor** routes `acc = 1.000`, `d′ = 10.85`, even under injected `σ_in = 0.30` input noise — but is **ABSENT from the reservoir at every settle depth** (RAW & FP both ≤ chance, faintly building not decaying). NOT washout, NOT primarily fingerprint. The **L0→L1 (drive→reservoir) coupling** does not transfer content-discrimination into L1. |

**The architecture the six converge on (the hippocampal wiring / the WORLD_I fix).** The lattice **L1**
is a superb **MEMORY + EP-learning** medium (proven) but **cannot content-address itself** (verdicts
1–6). Content-**routing** must be a dedicated **Flash overlay keyed on the INPUT/DRIVE (L0)** — where
routing WORKS (anchor `1.000`, robust to noise) — with the reservoir as the store. This mirrors the
entorhinal input keying the hippocampal store (not the recurrent CA3 reservoir) and the WORLD_I
diagnosis: *key on L0's manifold position, not the L1 histogram*
(`reference_l0_manifold_world_i_2026-06-20`; `lattice_engine/src/bin/l0_manifold_paraphrase.rs`).

**The one thing the anchor DID NOT test — the wall that killed L1 (this build).** The RAW-DRIVE anchor
routed on **EXACT input keys under GAUSSIAN input noise**: the query drive is the **same** key code
`PHI_KEY[k_q]` as the stored key, jittered by `σ_in` (`settle_timecourse_key.py:146`). That is an
**exact-match-under-jitter** test, *same surface*. But the wall that killed the L1 fingerprint (verdicts
4–5, `DG-FAILS`/`FLASH-ROUTES-BUT-TRIVIAL`) was **CROSS-CONTEXT / PARAPHRASE invariance**: a query key
seen in a **different context** (surface differs, identity shared) must match its stored key —
*invariant-across-context yet discriminative-across-keys*. WORLD_I **measured** the L0 coupling
**manifold** holds paraphrase-invariant meaning (`+0.092 [+0.060,+0.124]`) where the histogram key does
not. So the open question this build tests:

> **Does the L0/DRIVE key survive genuine CROSS-CONTEXT invariance — or does it hit the same
> invariance-vs-discrimination wall that killed L1, one level up? And if it survives, is it the
> RAW-drive code (context-bound baseline) or the coupling-MANIFOLD position (the WORLD_I candidate)?**

`[EMPIRICAL, prior]` reference values carried into this pre-test (measured, frozen):
`RAW-DRIVE anchor (same-surface, σ_in=0.30)` `acc = 0.9997`, `d′ = 10.85` (`settle_timecourse_key_results.json` VERDICT);
`ID-ceiling` `acc = 1.000`; `L1-fingerprint floor` `acc ≈ 0.088` (DG, `062cd39`) / `0.016` (FP full-settle at criticality, timecourse), `d′ ≈ 1.0`; `fixed-K in-medium ≈ chance`.

---

## §1 THE CROSS-CONTEXT ROUTING TASK — THE GENUINE INVARIANCE TEST

> **A stored key and its query share IDENTITY but differ in SURFACE/CONTEXT. Retrieval must match by
> identity across surface variation — the discriminator the exact-match anchor never faced. A
> memory-only / exact-match control MUST FAIL, or the "cross-context" task is secretly exact-match and
> the whole test is void.**

### 1.1 THE PARAPHRASE DRIVE MODEL (frozen `[DESIGN-CHOICE]`)

The base task is **VERBATIM** `rc.make_context:173` (R distinct keys, R distinct bijective values,
interior query `{1..R-2}`, `target = value bound to the queried key`; §11 memory-control target =
fixed-lag position; distinct-value binding ⇒ every present-value/positional oracle is exactly chance).
The **only** task change is that the KEY-band **drive code** for each presentation now factorises into
**IDENTITY × CONTEXT/STYLE**, so the same identity can appear under different surfaces:

- each key **IDENTITY** `k ∈ {0..N_KEY_CLASSES−1}` (`N_KEY_CLASSES = 24`, `routing_check.py:69`) carries
  a latent identity vector `c_k ∈ ℝ^{d_id}` drawn once (fixed **code seed**);
- a bank of `P` **CONTEXT/STYLE** codes `{n_s ∈ ℝ^{d_st}}`, `s ∈ {0..P−1}`, drawn once (code seed),
  **SHARED across identities** (a style is a reusable register applicable to any identity — the
  paraphrase analogue: "formal vs casual" applies to any sentence);
- the KEY-band drive `φ(k,s)` presented for identity `k` in style `s` (into `KEY_SLC`, the 6-oscillator
  input band, `routing_check.py:246`) is

  `φ(k,s) = wrap( G_id · c_k  +  G_st · n_s  +  η )`,  `η ~ 𝒩(0, σ_in²)`,

  with FIXED embedding matrices `G_id ∈ ℝ^{N_KEY_OSC×d_id}`, `G_st ∈ ℝ^{N_KEY_OSC×d_st}` (code seed),
  `wrap → (−π,π]`. `PHI_VAL`/`QUERY_CODE` and the value band are **VERBATIM** (`routing_check.py:153-154`).

**Store vs query (the surface/context split).** In each context the R bindings are written with per-slot
write-styles `s_write(p)`; the query presents identity `k_q` under a **different** style
`s_query ≠ s_write(q)`. Thus stored key and query key share identity `k_q` (same `c_{k_q}`) but differ
in surface (different style component `G_st·n_s`). The exact-match anchor's query, by contrast, is the
**same** style + Gaussian jitter (`s_query = s_write`, `+η`).

**The genuine-invariance calibration (the paramount pin).** The style gain `‖G_st‖` is pinned by a
**DESIGN-CHOICE with an asserted target, not a free knob**: it is set so that on the **RAW drive
readout** the within-identity cross-style distance is **comparable to** the between-identity distance —
`raw d′ ∈ [0.9, 1.1]` (no usable margin), i.e. the paraphrase surface variation is **as large as** the
identity difference on the surface code. This is the operational meaning of "genuine paraphrase, not
jitter." It is **enforced downstream**, not trusted: the **exact-match control must fail** (§1.2, §6). If
the style is too weak the control passes and the run **aborts** (void); if too strong even the manifold
cannot recover identity and the honest token is `L0-RAW-ONLY`. Neither is tuned toward a foregone
conclusion — the control-failure gate and the both-way tokens (§5) make the calibration self-checking.

**Anti-rig (the design must not pre-decide the answer).** `G_id`, `G_st`, `c_k`, `n_s` are drawn from a
**code seed DISJOINT from and independent of** the reservoir coupling seed (`make_reservoir:294`) and the
Fiedler basis (`_torus_laplacian_low_evecs:170`). The identity is therefore **not** embedded in the
basis the manifold key reads through — the manifold key can **genuinely fail** (it is not a rigged
projection onto a planted identity subspace). This is the structural guarantee that `L0-RAW-ONLY` is
reachable (§5).

### 1.2 THE MEMORY-ONLY / EXACT-MATCH CONTROL THAT MUST FAIL

Two "must-fail" controls gate every row:

1. **§11 memory-only recency control (VERBATIM `rc.memory_only_control:509` + `anticheat_battery:538`).**
   The four deterministic oracles (`oracle_accuracies:202`) at chance AND the ESN/EWMA memory-only
   reader FAILS routing. Certifies the base task is content-addressed, not recency-solvable. **A0 HARD
   GATE.**
2. **NEW — the cross-context EXACT-MATCH control (the genuine-invariance gate).** Nearest-cosine
   retrieval on the **raw drive code** (equivalently the ID-dict `eval_flash_id_arm:259` idiom applied to
   the *written* surface, not the identity) run on the **cross-context** query (`s_query ≠ s_write`)
   **MUST FAIL**: `acc < chance + ABOVE_CHANCE` (§6 `XCTX_CONTROL_MAX`). If it clears, the surface
   variation is too small — the task is secretly exact-match — and the run **aborts with no token**
   (void). This is the direct analogue of "memory-only must fail" for the invariance axis: *surface
   matching must not solve it; only identity matching can.*

The exact-match **anchor** (same-surface, `s_query = s_write + η`) is the **complementary reference**: it
**must ROUTE** (`acc ≥ ID_CEILING_MIN`, reproducing `1.000`), proving the wire + raw-drive key work when
surface is shared. Anchor routes (same surface) **and** exact-match control fails (cross-surface) together
certify: any cross-context failure is a **genuine invariance failure**, not a broken wire or a rigged task.

---

## §2 THE TWO L0 KEY SOURCES (the only variable — the KEY, read on the DRIVE/L0 side where info is present)

Both keys are read on the **L0/drive side** (`trajectory[0..d_L0]`, the input band and its coupling
image) — the side the anchor proved carries identity — **never** the fully-settled L1 reservoir (verdict
6: L1 has lost it at every depth). The **wire is VERBATIM**: `fr.ca3_retrieve:200` nearest-cosine
completion, `fr.eval_flash_arm:234` routing acc + margins, `fr.pattern_separation:328` `S/Nz/d′`,
`fr.run_context_flash:160` settle, §11 dissociation. **Only `fr.fingerprint` is rebound** (the module
global the wire resolves at call time — the `dg_key_encoder.py:219 use_encoder` /
`settle_timecourse_key.py:185 use_depth` idiom, VERBATIM). The depth read reuses the
`settle_timecourse_key.py:141 settle_n_depth` trajectory wrapper (records the step-trajectory, injects
`σ_in`, returns the byte-identical final state — VERIFIED transparent, `settle_timecourse` §S3).

### 2.1 (a) RAW-DRIVE key — the context-bound BASELINE `[DESIGN-CHOICE; = the anchor readout]`

`key = [cos φ, sin φ]` over the KEY band of `trajectory[0]` — **exactly** the RAW-DRIVE anchor readout
(`settle_timecourse_key.py:162 _raw_over(traj[0], KEY_IDX)`, `KEY_IDX = arange(0, N_KEY_OSC)`,
`:104`). This *is* the surface code. On the **same-surface** anchor it routes `1.000`; on the
**cross-context** task it carries the style component `G_st·n_s` entangled with identity, so it is
expected to be **context-bound** — the direct measurement of whether the raw drive survives paraphrase.
`HYPOTHESIS`: fails cross-context.

### 2.2 (b) L0 coupling-MANIFOLD position — the WORLD_I candidate `[DESIGN-CHOICE; the WORLD_I readout, mirrored]`

`key =` the **mean-pooled / rank-k Fiedler-projected coordinate of the DRIVE IMAGE**, mirroring
`l0_manifold_paraphrase.rs` (`v_mean` = mean over content positions; measured on rank-k PCA subspaces
`k ∈ {2,5,10}` + full) and reusing `dg_key_encoder.py:178 encode_manifold` VERBATIM at a shallow L0 depth:

`z = ⟨ e^{iθ(trajectory[d_L0])}, U_m ⟩` for the `M` lowest non-trivial torus-Laplacian (Fiedler/soft)
modes `U_m` (`wr._torus_laplacian_low_evecs:170`, `spectral.rs:47 compute_fiedler`); `key = [Re z, Im z]`,
**rank-k truncated + mean-centred** (`encode_manifold:178`, `MANIFOLD_MEAN_CENTER = True`).

**Where it is read (the honest, info-present, un-rigged choice).** The input→internal coupling is
**fully-connected random** (`_input_internal_pairs:269`; every input oscillator couples to every internal
node), so the drive imprints onto the **whole** reservoir coordinate in **one** hop. The manifold key is
therefore read over the **drive image** `int_idx` at the shallowest upstream depth `d_L0` where the drive
is present but the collective settle has not run (`d_L0` pinned §6; the timecourse "`t = small`" recovery
window) — the drive **lifted into the coupling coordinate**, read as a low-mode manifold position. The
Fiedler basis is the **reservoir's** (coupling seed `W`), **independent of** the identity-embedding basis
(code seed, §1.1 anti-rig): a fair, un-rigged readout that can genuinely fail.

**Why this is a NEW cell (not already refuted by verdict 6).** The timecourse read `feat_raw_theta`
(uncompressed `[cosθ,sinθ]` over the *whole* free reservoir) and `feat_plm_fingerprint` (histogram), on
the **same-surface** task — and both failed in the reservoir. It did **not** try a **mean-pooled, rank-k,
mean-centred Fiedler manifold coordinate** on **paraphrase variants**. The mean-pool + rank-k + centring
is the specific WORLD_I transform (a low-`d_eff` coupling-manifold projection that discards the
shared/nuisance suffix), untested here. `[HONEST SCOPE NOTE]` verdict 6's reservoir-null tilts the prior
toward `L0-RAW-ONLY`; the manifold coordinate is the one un-refuted lead and this is its stringent,
fair test. `HYPOTHESIS`: survives cross-context (WORLD_I confirmed one level up) **or** fails with the raw
key (wall fundamental) — both frozen §5.

Both keys are also reported at a small **depth ladder** `d ∈ {0, d_L0, mid, full}` (reusing the
`settle_timecourse` depth grid idiom) so the curve — not just the endpoint — separates "present at the
drive, lost by the lift" from "never present." Rank-k is swept `{full, 16, 8, 4, 2}` (WORLD_I `d_eff`);
the reported manifold cell is best-of-k with `2·k ≥ R` (capacity, §4).

---

## §3 THE REFERENCE LINES (fixed; three measured lines bracket the two L0 arms)

Per key source × the cross-context task, reusing `fr.pattern_separation:328` + `fr.eval_flash_arm:234`
VERBATIM. `d(·,·)` = cosine distance; `d′ = S/Nz` with `S = mean_{a≠b} d(key(k_a), key(k_b))` (distinct
identities) and `Nz = mean_a d(key(k_a|ctx₁,s₁), key(k_a|ctx₂,s₂))` (**same identity, different
context+style** — the cross-context invariance axis). The three fixed lines:

| line | value | role |
|---|---|---|
| **L1-fingerprint FLOOR** (DG, `062cd39`; FP full-settle) | `acc ≈ 0.088` (< chance `0.125`), `d′ ≈ 1.0` | the reservoir baseline the L0 key must beat (`BEAT_L1_MARGIN`, §6). Reproduced on the cross-context task as a control (expected still ≈ chance — L1 never had it). |
| **ID-CEILING** (`fr.eval_flash_id_arm:259`) | `acc = 1.000` | the WIRE works given clean keys; the overlay upper bound (encoder-independent). |
| **EXACT-MATCH ANCHOR** (same-surface, RAW-drive, `σ_in=0.30`) | `acc = 0.9997`, `d′ = 10.85` | proves the raw-drive key + wire route when surface is SHARED. The anchor the cross-context RAW arm is compared against (to show cross-context is genuinely harder). |
| **cross-context EXACT-MATCH CONTROL** (RAW-drive nearest-cosine on `s_query≠s_write`) | **MUST FAIL** `< chance+ABOVE_CHANCE` | §1.2 genuine-invariance VOID gate (not a reference the arm beats — a gate the *task* must pass). |

**The deliverable is the cross-context grid** (regardless of token): `(d′, acc)` for `{RAW-drive,
MANIFOLD}` × depth ladder × rank-k, against the three fixed lines and the void-gate control, mean over
seeds at criticality.

---

## §4 CAPACITY-COMPLIANCE (`R ≤ ⌊α_c·N⌋` — the S3 mandate)

Classical phasor capacity `α_c ≈ 0.038` (`ROUTING_SCOUT_I0SOFTMAX §2.2`; `flash_routing.py:98
PHASOR_ALPHA_C`) ⇒ store `R ≤ ⌊α_c·N_INT⌋`. **VERBATIM `fr`**: `L_INT = 15 ⇒ N_INT = 225 ⇒
⌊0.038·225⌋ = 8 ≥ R = 8`, so a null is a **routing** null, not a capacity artifact. Additional pins for
the two L0 keys:

- **RAW-drive** key dim `= 2·N_KEY_OSC = 12 ≥ R = 8` — compliant.
- **MANIFOLD** key dim `= 2·rank_k`; the reported cell requires `2·rank_k ≥ R = 8` ⇒ `rank_k ≥ 4`
  (the `k∈{2}` cells are reported as diagnostics only, flagged **capacity-limited**, never a headline
  route). Verdict uses `rank_k` sweep `{full, 16, 8, 4}` with `N_FIEDLER_VERDICT = 16` (`wr:68`) ⇒ max
  dim `32`.
- **The paraphrase axis does not consume store capacity**: the store still holds `R = 8` keys per context
  (one written style each); the query is a different style of one of them. `P` (style bank) and
  `N_KEY_CLASSES` set task richness, not store load.
- **GROW-N fallback (S3 mandate).** If the manifold key's mean-pool over-collapses (effective capacity
  below `R` at the compliant `rank_k`), grow `N_INT` (raise `L_INT`, keeping `⌊α_c·N_INT⌋ ≥ R`) rather
  than shrink `R` off the anchor's task — pinned as the S3-compliant escape, decided pre-run.

---

## §5 FROZEN BOTH-WAY TOKENS (decided BEFORE any run)

Primary observable = the cross-context grid `(d′, acc)` for `{RAW-drive, MANIFOLD}` at criticality (mean
over seeds), against the L1-floor / ID-ceiling / exact-match-anchor lines and the §11 interaction.
Margins §6. **VOID GATE first (no token if it trips):** (i) A0 anti-cheat battery PASS; (ii) exact-match
ANCHOR routes (`acc ≥ ID_CEILING_MIN` — the wire works, surface-shared); (iii) cross-context EXACT-MATCH
control FAILS (`acc < chance+ABOVE_CHANCE` — the task is genuine invariance). If (ii) or (iii) fails the
task/wire is mis-calibrated ⇒ **abort, no token**.

- **`L0-KEY-ROUTES-CROSS-CONTEXT`** — some L0 key (**headline MANIFOLD**; RAW reported) on the
  **cross-context** task: **lifts `d′`** (`d′_xctx − d′_L1floor ≥ DPRIME_LIFT = 0.5` AND
  `d′_xctx > DPRIME_MIN = 1.0`) **AND routes** (`acc − chance ≥ ABOVE_CHANCE = 0.10` AND
  `acc − L1floor_acc ≥ BEAT_L1_MARGIN = 0.10` AND `acc > fixedk_crit`) **AND memory-dissociated**
  (§11 interaction `> MEM_MATCHED_MARGIN = chance+0.10`), with the VOID gate passed.
  ⇒ *the architecture WORKS: content-routing lives at L0; lattice = memory. Report the winning source.*
  - **MANIFOLD wins** ⇒ **WORLD_I fix CONFIRMED one level up** — the mean-pooled coupling-manifold key
    is paraphrase-invariant AND discriminative; the language mechanism is in hand
    (**L0-manifold-keyed Flash + L1 memory**).
  - **only RAW wins** ⇒ the raw drive code itself carries a cross-context invariant (a *weaker* WORLD_I:
    the surface code is more invariant than exact-match; **flag** — the manifold transform was not
    needed, and re-examine whether the style calibration was genuinely surface-orthogonal).
- **`L0-RAW-ONLY`** — the exact-match ANCHOR routes (same surface) but **NEITHER** L0 key routes
  cross-context (both fail the lift or `acc − chance < ABOVE_CHANCE`; `d′ ≈ 1`), with the cross-context
  control failing (task genuine). ⇒ *the invariance-vs-discrimination wall is **fundamental**, present
  even at L0: the drive code routes exact-match but neither the raw drive nor its coupling-manifold
  position survives paraphrase. Routing needs a **LEARNED invariant encoder** — a deeper open. The
  reservoir-null (verdict 6) extends to the input: L0 carries identity but not a **context-invariant**
  identity.* (Named for the anchor's raw-only, same-surface success.)
- **`PARTIAL`** — any L0 key **lifts `d′`** but does **not** close the routing gap; OR routes but `acc(d)`
  decays with query-to-binding distance (`≥ PARTIAL_DECAY = 0.15`) / is capacity-limited past `R_max`;
  OR the §11 interaction fails (moves but not dissociated — a `MEMORY-CONFOUND`); OR
  seed-inconsistent / rank-k-inconsistent. ⇒ *report the grid and the split honestly; no forced clean token.*

**Both-way reachability (traced — "can this rig emit its negative?").** `L0-KEY-ROUTES` is reachable iff
a manifold/raw key separates + routes cross-context above the L1 floor, dissociated, control failing.
`L0-RAW-ONLY` is reachable iff the same-surface anchor routes but both L0 keys collapse cross-context
with the control failing — **not mechanically foreclosed**, because the manifold basis is independent of
the identity basis (§1.1 anti-rig) so it is *not* rigged to pass. `PARTIAL` covers the middle. The a-priori
tilt (verdict 6 reservoir-null) is toward `L0-RAW-ONLY`, which is the correct guard against a
rigged-to-pass manifold; the manifold's fair shot (info-present drive image, un-rigged basis) is the
correct guard against a pre-doomed "wall is fundamental" verdict. No branch is forced.

---

## §6 THE ANTI-TRIVIALITY GUARD (PARAMOUNT — inherited VERBATIM + the cross-context clauses)

> **The L0 key is a lossy function of the INPUT STATE (drive / manifold), NEVER the ground-truth
> identity ID. Cross-context means GENUINE surface variation (`s_query ≠ s_write`), NEVER exact
> re-presentation.**

Inherited VERBATIM from `flash_routing.py:376 anti_triviality_guard`
(+ `settle_timecourse` per-depth extension), plus the cross-context clauses:

1. **STRUCTURAL** — the key readout (`fingerprint`) + `ca3_retrieve:200` signatures take **only `θ` /
   fingerprints**, never `ctx["keys"]`, the identity `k`, or the style `s` (asserted by signature
   inspection). The retrieval pipeline cannot consult the identity/style labels.
2. **INTRA-IDENTITY NOISE `Nz > 0`** at every read depth including `d = 0` — a fixed identity yields
   DIFFERENT keys in different context+style (a true ID would be constant); guaranteed by the paraphrase
   construction (`s_write ≠ s_query`) and `σ_in`.
3. **COLLISIONS EXIST** — some cross-identity pair sits closer than some within-identity-cross-style pair
   (a genuine lossy key, not an injective ID map).
4. **key `≠` one-hot(ID)** (dimension / values differ).
5. **NEW — GENUINE CROSS-CONTEXT (the load-bearing gate).** `s_query ≠ s_write` on every query
   (asserted); AND the **cross-context EXACT-MATCH control FAILS** (`acc < chance + ABOVE_CHANCE`, §1.2) —
   surface matching does not solve the task, only identity matching can. If it passes ⇒ the "paraphrase"
   is jitter ⇒ **VOID, abort**.
6. **NEW — ANTI-RIG.** The paraphrase transform (`G_id, G_st, c_k, n_s`) is drawn from a **code seed
   DISJOINT from and independent of** the reservoir coupling seed (`make_reservoir:294`) and the Fiedler
   basis (`_torus_laplacian_low_evecs:170`); the manifold key reads through the **coupling-derived** basis
   (seed-dependent), so it is not a projection onto a planted identity subspace and can genuinely fail
   (asserts the seeds are disjoint, `assert_codes_disjoint`, mirroring `assert_learned_disjoint:296`).
7. The L0 key is read on the **drive/input side** (`trajectory[0..d_L0]`, input band + its coupling
   image), a lossy function of the input STATE — never the fully-settled reservoir's ground-truth
   selection.

**Any FAIL ⇒ the key is secretly the ID or the task is secretly exact-match ⇒ the experiment is VOID.**

---

## §7 REUSE LEDGER (import-and-rebind, NO fork — the wire is VERBATIM; file:line)

| module | reused VERBATIM | file:line |
|---|---|---|
| `fr = flash_routing` | the ENTIRE wire: `ca3_retrieve:200` completion, `run_context_flash:160` (settle + KEY-probe), `eval_flash_arm:234` (routing acc + margins), `eval_flash_id_arm:259` (ID ceiling + the exact-match/surface control), `eval_fixedk_baseline:285` (fixed-K anchor), `pattern_separation:328` (`S/Nz/d′`), `anti_triviality_guard:376`, `capacity_curve:412`, the pinned margins `:110-118` | as cited |
| `dg = dg_key_encoder` | `encode_manifold:178` (the MANIFOLD key — `z=⟨e^{iθ},U⟩`, `[Re z,Im z]`, rank-k + mean-centre), `use_encoder:219` (rebind `fr.fingerprint`, restore on exit), `reference_lines:369` (L1-floor + ID-ceiling), `measure_family:387` shape, `assert_learned_disjoint:296` (the anti-rig idiom), `prereg_committed:454` gate | as cited |
| `st = settle_timecourse_key` | `settle_n_depth:141` (trajectory wrapper + `σ_in` inject, byte-identical final state — TRANSPARENT), `fingerprint_depth:167` / `use_depth:185` (depth read of `trajectory[d]`), `_raw_over:162` (the RAW-DRIVE key = the anchor readout), `measure_anchor:232` (the same-surface exact-match anchor), `INPUT_NOISE_SIGMA=0.30:106`, the depth-grid idiom `:100` | as cited |
| `rc = routing_check` | task (`make_context:173`, distinct-value bijective binding + interior query + §11 `target`/`target_mem`), A0 (`anticheat_battery:538`, oracles + memory-only-fails), attention ceiling (`attention_baseline:458`), memory-only (`memory_only_control:509`), reservoir + drives (`make_reservoir:294`, `patch_ev:274`, `PHI_KEY/PHI_VAL/QUERY_CODE:152-154`, `KEY_SLC:246`, `KEY_IDX`/`N_KEY_OSC=6:75`), `OP_POINTS:86`, `N_KEY_CLASSES=24:69`, `N_VAL_CLASSES=8:70`, `K_CRIT=0.90:84` | as cited |
| `wr = winding_readout_proto` | `feat_raw_theta:106` (RAW-drive + reservoir raw), `feat_plm_fingerprint:123` (the L1-floor fingerprint), `_torus_laplacian_low_evecs:170` (the Fiedler manifold basis), `feat_fiedler:186`, `make_mem_ctrl_contexts:227` (§11), `N_FIEDLER_VERDICT=16:68` | as cited |
| `ev = ep_vehicle` | `settle_n:174` / `grad_theta:163` / `step_of:158` — the trajectory the depth read frames; `FREE_IDX:52` / `IN_IDX:51` | as cited |

**The ONLY new code** is: the **paraphrase drive model** (`φ(k,s) = wrap(G_id·c_k + G_st·n_s + η)`, the
identity/style code bank, `s_write ≠ s_query` context sampler — a thin extension of `rc.make_context`),
the **cross-context exact-match control** (VOID gate), the composition **manifold-key-at-depth**
(`encode_manifold(trajectory[d_L0])` — rebinding `st.fingerprint_depth`'s dispatch to call
`dg.encode_manifold`), and the **cross-context adjudicator** (§5). **NO wire function is edited**;
`ca3_retrieve` is nearest-cosine on whichever L0 key vector the source produces.

---

## §8 SMOKE BATTERY (machinery only — NOT the verdict; `l0_keyed_router.py` default) + PINNED CONSTANTS

1. **[S1] task content-addressed** — `rc` oracles at chance + memory-only ESN fails (VERBATIM A0, R=8),
   run on the **paraphrase** drive (still content-addressed: distinct-value binding intact).
2. **[S2] ANTI-TRIVIALITY GUARD (in code):** structural (no id/style/keys in signatures); `Nz > 0`
   incl. `d=0`; collisions; key `≠` one-hot(ID); **`s_query ≠ s_write` asserted**; **cross-context
   exact-match control FAILS**; anti-rig seed-disjointness (`assert_codes_disjoint`). **A FAIL ABORTS.**
3. **[S3] reference lines reproduce:** L1-fingerprint floor (`≈ chance`, `d′≈1.0`) + ID-ceiling
   (`1.000`) + exact-match ANCHOR (same-surface, `≈1.000`, `d′≈10.85`); wrapper faithfulness
   (`FP-full == unwrapped wire`, `settle_timecourse` §S3 idiom).
4. **[S4] THE CROSS-CONTEXT DELIVERABLE (the KEY numbers):** `d′`, `acc`, `frac(m>0)` for **RAW-drive
   and MANIFOLD** on the cross-context task × depth ladder × rank-k, + the §11 interaction. **Does the
   manifold L0 key route cross-context where raw fails? Does either beat the L1 floor?**
5. **[S5] cross-context adjudicator** fires correctly on synthetic grids (manifold-lifts+routes+dissoc ⇒
   `L0-KEY-ROUTES-CROSS-CONTEXT`; anchor-routes + both-L0-collapse ⇒ `L0-RAW-ONLY`; lift-no-route/decay/
   not-dissoc ⇒ `PARTIAL`; control-passes ⇒ VOID/abort).
6. **[E] capacity + runtime projection** (`R ≤ ⌊α_c·N_INT⌋`; grow-N fallback stated).
7. **[GATE]** `--run` refuses until THIS prereg is git-committed clean.

**PINNED CONSTANTS.** `CHANCE = 0.125`, `R_BINDINGS = 8`, `N_KEY_CLASSES = 24`, `N_VAL_CLASSES = 8`,
`N_KEY_OSC = 6` (VERBATIM `rc`). Margins (VERBATIM `fr`/`dg`): `ABOVE_CHANCE = 0.10`,
`ROUTE_LIFT/BEAT_L1_MARGIN = 0.10`, `DPRIME_MIN = 1.0`, `DPRIME_LIFT = 0.5`,
`MEM_MATCHED_MARGIN = chance+0.10 = 0.225`, `PARTIAL_DECAY = 0.15`, `ID_CEILING_MIN = 0.90`.
NEW (cross-context): `σ_in = 0.30` rad `[DESIGN-CHOICE, VERBATIM `st`]` (same-style jitter);
style gain `‖G_st‖` `[DESIGN-CHOICE]` pinned so `raw d′ ∈ [0.9,1.1]` **and asserted via**
`XCTX_CONTROL_MAX = chance+ABOVE_CHANCE = 0.225` (the exact-match control must sit below this — the VOID
gate); `d_id = 3`, `d_st = 3` (identity/style latent dims; `d_id+d_st = N_KEY_OSC`); `P = 8` styles
`[DESIGN-CHOICE]`; shallow read depth `d_L0 = 2` (verdict; the timecourse upstream window), anchor at
`d = 0`; depth ladder `{0, 2, mid, full}`; `rank_k ∈ {full, 16, 8, 4}` (WORLD_I `d_eff`; `2·rank_k ≥ R`
for any headline cell); code seed `DISJOINT` from all measurement + reservoir seeds. Verdict scale
(VERBATIM `fr`): `L_INT = 15` (`N_INT = 225`, capacity-compliant `⌊0.038·225⌋ = 8 ≥ R = 8`),
`N_SETTLE = 60`, `FP_BINS = 64`, `SEEDS = [101,102,103]`, three operating points `{disordered, critical,
ordered}`. Smoke scale: `L_INT = 6`, `N_SETTLE = 30`, `FP_BINS = 32`.

## §9 SCOPE / NON-CLAIMS

A build + smoke pre-registration (theory + spec); it proves nothing — no lake, no run. The WORLD_I
manifold-invariance framing is `HYPOTHESIS` here (measured elsewhere on the LLM, `+0.092`; the substrate
analogue is untested). That the L0/drive key survives genuine cross-context invariance is `HYPOTHESIS`,
gated §5, not run. The **only** controlled variable is the **key source** (`{RAW-drive, MANIFOLD}` on the
L0/drive side) on a **genuinely cross-context** task; the wire, anti-cheat A0, and §11 dissociation are
reused VERBATIM. The two positive tokens are held apart on purpose: `L0-KEY-ROUTES-CROSS-CONTEXT` with
**MANIFOLD** winning is the WORLD_I confirmation (the language mechanism in hand); with **RAW** winning is
a weaker, flagged result. The negative `L0-RAW-ONLY` is the honest deep outcome (the invariance wall is
fundamental even at L0 ⇒ a learned invariant encoder is the next frontier) and is reachable by
construction (anti-rig §1.1/§6). The paramount discipline: the L0 key is a lossy function of the input
STATE, never the identity ID; cross-context is genuine surface variation (`s_query ≠ s_write`), enforced
by the exact-match control that MUST fail — the invariance analogue of "memory-only must fail." The
cross-context `(d′, acc)` grid across both key sources — which reads context-boundness and
manifold-invariance apart — is the KEY deliverable regardless of which token fires.
