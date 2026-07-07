# DENTATE-GYRUS KEY-ENCODER ROUTING PRE-TEST — PRE-REGISTRATION (2026-07-06)

**BUILD + SMOKE pre-registration.** The verdict grid is GATED: `dg_key_encoder.py` refuses `--run`
until THIS file is git-committed clean (house idiom: `routing_check.py:prereg_committed`,
`flash_routing.py:531`). Nothing here is a verdict; the smoke proves machinery + the anti-triviality
guard + the per-encoder **d′ separation deliverable** only.

**Label discipline (house style, mandatory — never round a tier up):** `STANDARD-lit` (cited,
web-verified) · `DERIVED` (algebra from a cited/standard result or our substrate definitions) ·
`DERIVED-STANDARD` · `EMPIRICAL` (a measured in-tree number) · `DESIGN-CHOICE` · `HYPOTHESIS` ·
`CONJECTURE-ours` · `REFUTED-BY-ANALYSIS`. **A rhyme is not a theorem. A NULL is a result.** Both-way
falsifiers are frozen before any run.

---

## §0 WHERE THIS SITS — THE FLASH VERDICT NAMED THE MISSING ORGAN

The Flash-overlay routing verdict is **frozen** (`FLASH-ROUTES-BUT-TRIVIAL`, commit `5293052`,
`docs/FLASH_ROUTING_PREREG_2026-07-06.md`, `flash_routing_results.json`, 3 seeds, gate `6f2b984`). It
established **two fixed reference lines** that bracket this entire pre-test:

| line | value (EMPIRICAL, `flash_routing_results.json`) | meaning |
|---|---|---|
| **ID-keyed CEILING** | `acc = 1.000` EVERY cell | the Flash **WIRE WORKS**: a dedicated content-addressable overlay, given clean keys, routes perfectly. The architecture (lattice = medium + Flash = wire) is SOUND. |
| **raw-fingerprint FLOOR** | `acc = 0.088` at criticality (< chance `0.125`, < fixed-K `0.145`; `g_flash = −0.057`); `d′ ≈ 1.00` every cell | the substrate's RAW readout fingerprints (histogram/PLM/winding/field, all families, all phases) do **NOT** separate keys across contexts: inter-key separation ≈ intra-key noise, **no usable margin**. |

**The diagnosis (`5293052` body, connecting WORLD_I + the LM-05 invariance tension, both PRIOR
findings).** Content-routing across different contexts needs a key that is **INVARIANT-across-context
yet DISCRIMINATIVE-across-keys**. LM-05's `1.000` was **SELF**-retrieval (same-state identity =
trivially invariant). Routing requires **cross-context** match, and the raw fingerprint discriminates
in-context but **collapses cross-context** (`d′ → 1`). This is exactly WORLD_I
(`reference_l0_manifold_world_i_2026-06-20`; `l0_manifold_paraphrase.rs`): the coupling **MANIFOLD**
holds paraphrase-invariant meaning (mean-pooled projection-free sep `+0.092 [+0.060,+0.124]`; rank-k
subspace: distinct facts orthogonal, paraphrases cos `0.6–0.72`) but the histogram **KEY discards it**.

**THE NAMED MISSING ORGAN (this build).** A learned/structured **PATTERN-SEPARATION KEY-ENCODER — the
dentate gyrus** — mapping substrate state → a context-invariant, separable key. The Flash verdict body
names it explicitly: *"a learned PATTERN-SEPARATION key-encoder (the dentate gyrus — expansion +
sparsification + orthogonalization; or the WORLD_I coupling-manifold-position key) mapping substrate
state → context-invariant separable key. That is the constructive next test."* (STANDARD-lit: DG
pattern separation via expansion + sparse coding is textbook hippocampal computation; corroborating,
not load-bearing.)

---

## §1 THE EXPERIMENT IS A CONTROLLED SWAP (this is the whole design)

> **Reuse the PROVEN Flash wire — `flash_routing.py`'s `ca3_retrieve` completion + the entire
> task / anti-cheat A0 / §11 memory-dissociation / capacity pipeline — VERBATIM. Change ONLY the
> key-encoder. Measure whether `d′` climbs off the raw floor and whether the routing gap closes
> through the UNCHANGED wire.**

The two fixed reference lines (ID-ceiling `1.000`, raw-fp floor `0.088` / `d′≈1.0`) are **already
measured**. This pre-test asks **where the DG-encoded key lands between them**, per encoder family.
The controlled comparison is confound-free by construction: same reservoir, same settle budget, same
CA3 completion, same decode, same anti-cheat — **the only thing that changes is the map from the
settled phase `θ` to the Flash key**.

### 1.1 THE ANTI-TRIVIALITY GUARD (PARAMOUNT — enforced in code)

> **The DG key MUST be a function of the substrate STATE `θ` (a lossy readout of the settled L1 phase),
> and NEVER the ground-truth key ID `k_q`. A map keyed on the true ID trivially routes and proves
> NOTHING.**

The guard from the Flash rig is inherited **verbatim** (`flash_routing.py:376 anti_triviality_guard`)
and extended for the learned family:
1. **STRUCTURAL** — the encoder + `ca3_retrieve` signatures take **only `θ` / fingerprints**, never
   `ctx["keys"]` or an ID (asserted by signature inspection);
2. **INTRA-KEY NOISE `> 0`** — a fixed key class yields DIFFERENT keys in different reservoir contexts
   (a true ID would be constant);
3. **COLLISIONS EXIST** — some distinct-key pair sits closer than some same-key pair (not an injective
   ID map);
4. **key `≠` one-hot(ID)** (dimension / values differ);
5. **LEARNED-family extra guard** — the supervised encoder `W` is fit on a **DISJOINT** probe (seed
   disjoint from every measurement set) and is **fixed** at test; the encoder receives labels ONLY at
   FIT time and, at inference, is a pure function of `θ`. (Standard supervised learning: the label
   trains the map, never leaks into the test key.) Asserted in code (`assert_learned_disjoint`).

---

## §2 THE KEY-ENCODER FAMILIES (tiered — each a candidate for the missing organ)

Every family is a pure function of the settled phase `θ` and the fixed layout. The **base fingerprint**
is stated per family. `d(·,·)` = cosine distance; all keys L2-normalised.

### 2.1 (a) DG-PROXY — structured, UNLEARNED `[DESIGN-CHOICE; STANDARD-lit computation]`

The classic dentate-gyrus computation applied to the **substrate fingerprint that FAILED** (the raw
F3 PLM histogram, `wr.feat_plm_fingerprint`, the 0.088 floor): **EXPANSION → SPARSIFICATION →
(optional) BINARIZATION → orthogonalisation**.
- **expand:** `h = relu(R · b)`, `R` a FIXED random Gaussian projection to `M ≫ dim(b)` (deterministic,
  seed-pinned → pure function of `θ`);
- **sparsify:** k-winners-take-all — keep the top-`k` of `M`, zero the rest (`k/M ≈ 5%`, DG-like sparse
  code);
- **binarise (optional):** winners → 1;
- **orthogonalise:** the expand + kWTA already decorrelates near-collisions (the textbook DG effect);
  L2-normalise.

**The cheapest test:** does EXPAND + SPARSIFY **alone** lift `d′` off the ~1.0 floor by decorrelating
near-collisions, with **no learning**? `HYPOTHESIS`.

### 2.2 (b) MANIFOLD-KEY — the WORLD_I lead `[DESIGN-CHOICE; the WORLD_I readout, mirrored]`

Key = the coupling-**MANIFOLD POSITION**, not the surface histogram. WORLD_I established the
invariant-meaning-bearing readout as the **mean-pooled continuous manifold coordinate / rank-k
coupling-manifold subspace** (`l0_manifold_paraphrase.rs`: `v_mean` mean-pooled + rank-k). The
substrate analogue of the coupling manifold is the phase state projected onto the **coupling-derived
coordinates** = the low non-trivial graph-Laplacian (Fiedler / soft) eigenmodes:
`z = ⟨e^{iθ_int}, u_m⟩` for the `M` lowest modes `u_m` (`wr._torus_laplacian_low_evecs`,
`spectral.rs:47 compute_fiedler`); key = `[Re z, Im z]`, optionally **rank-k** truncated and
mean-centred. This is a **continuous** coupling-coordinate readout — NOT a histogram — testing the
WORLD_I unified diagnosis that the invariance problem is a **WRONG-READOUT problem** (manifold, not
histogram). `HYPOTHESIS`.

### 2.3 (c) LEARNED-SEPARATION — the supervised UPPER BOUND `[DESIGN-CHOICE; the crucial "is the info even THERE"]`

A tiny **learned** linear separation map fit to pull same-key fingerprints together and push
different-key apart — multiclass Fisher LDA on the base fingerprint (`b = wr.feat_plm_fingerprint`)
over a **disjoint** labelled probe (many key classes × many reservoir contexts): maximise
between-class over within-class scatter, `W = top eigenvectors of S_w^{-1} S_b`; key = `W · b`,
L2-normalised. This is the **supervised ceiling** on what a learnable DG could extract from THIS
fingerprint: **is the context-invariant, key-discriminative information EVEN THERE to be separated?**
If even this cannot lift `d′` off the floor, the invariant information is **not in the substrate state**
(the deepest negative). Anti-triviality: `W` is fit on a disjoint seed, fixed at test, and the
encoder never sees the test ID (§1.1.5). `HYPOTHESIS`.

---

## §3 THE PRIMARY METRIC = d′, AND ROUTING ACCURACY THROUGH THE UNCHANGED WIRE

Per encoder family, reusing `flash_routing.py:328 pattern_separation` VERBATIM (only the encoder is
swapped):
- **inter-key separation** `S = mean_{a≠b} d(key(k_a), key(k_b))` (distinct key classes);
- **intra-key noise** `Nz = mean_a d(key(k_a|ctx₁), key(k_a|ctx₂))` (same key, different context — the
  cross-context invariance axis);
- **`d′ = S / Nz`** (the PRIMARY metric, the KEY deliverable) and the **CA3 retrieval margin**
  `m = cos(query, matched) − max_{p≠matched} cos(query, p)`, `frac(m>0)` = the completion ceiling
  (routing acc ≤ this, by construction);
- **routing accuracy** through the UNCHANGED wire (`flash_routing.py:234 eval_flash_arm`,
  `ca3_retrieve` completion), routing + memory-control (§11 dissociation).

**The controlled comparison (the deliverable table):**

| reference / family | `d′` | routing acc | status |
|---|---|---|---|
| **raw-fp FLOOR** (F3 PLM, measured) | `≈ 1.00` | `0.088` | fixed line (below chance) |
| **(a) DG-PROXY** | OPEN | OPEN | measured |
| **(b) MANIFOLD-KEY** | OPEN | OPEN | measured |
| **(c) LEARNED-SEPARATION** | OPEN | OPEN | supervised upper bound |
| **ID CEILING** (measured) | `∞` | `1.000` | fixed line |

**The anti-triviality guard STILL holds:** every DG key is a function of the substrate STATE `θ`,
never the ground-truth ID (asserted in code, §1.1). `EMPIRICAL` reference lines are reproduced in the
smoke (raw-fp floor + ID-ceiling) as controls.

---

## §4 FROZEN BOTH-WAY TOKENS (decided BEFORE any run)

Primary observable = per-family `d′` and routing accuracy at criticality (best-of family), against
the two fixed lines. Margins pinned §6. Anchors: raw-fp floor (`d′≈1.0`, acc `0.088`), ID-ceiling
(acc `1.000`), fixed-K in-medium (`≈chance`), the §11 2×2 interaction.

- **DG-ROUTES** — a DG family **lifts `d′` decisively** (`d′ − d′_floor ≥ DPRIME_LIFT=0.5` AND
  `d′ > DPRIME_MIN=1.0`) **AND closes the routing gap** (`acc − chance ≥ ABOVE_CHANCE=0.10` AND
  `acc − acc_floor ≥ ROUTE_LIFT=0.10` AND beats fixed-K) **AND memory-dissociated** (interaction
  `> chance+0.10`). ⇒ *the missing organ is FOUND — the language mechanism is complete:
  medium + learning + separation-encoder + wire.* (Which family wins — structured DG vs
  manifold-readout vs learned — is itself the finding.)
- **DG-LIFTS-SEPARATION-NOT-ROUTING** — some family lifts `d′` decisively but **no** family closes
  the routing gap (acc doesn't follow the separation). ⇒ *separation is NECESSARY but NOT SUFFICIENT
  — diagnose why (completion ceiling vs decode vs capacity).*
- **DG-FAILS-INFO-ABSENT** — even the **LEARNED-SEPARATION upper bound** cannot lift `d′` off the
  floor (`d′_learned − d′_floor < DPRIME_LIFT`) ⇒ *the context-invariant key-discriminative
  information is NOT in the substrate state at all* (the DEEPEST negative — the encoder would need a
  RICHER substrate input; the substrate does not compute context-invariant keys).
- **DG-PARTIAL** — a family routes + clears the margins but `acc(d)` decays with query-to-binding
  distance (`≥ PARTIAL_DECAY=0.15`) OR retrieval collapses past `R_max` on the capacity curve. ⇒
  *content-addressing works to `R_max` along `α_c`, then degrades.*

**Anti-cheat HARD GATE (`rc.anticheat_battery` VERBATIM, before any row):** the four deterministic
oracles at chance AND the memory-only control FAILS routing; else NO rows.

---

## §5 REUSE LEDGER (import-and-rebind, NO fork — the wire is VERBATIM; file:line)

| module | reused VERBATIM | file:line |
|---|---|---|
| `fr = flash_routing` | the ENTIRE wire: `ca3_retrieve:200` completion, `run_context_flash:160` (settle + KEY-probe), `eval_flash_arm:234` (routing acc + margins), `eval_flash_id_arm:259` (ID ceiling), `eval_fixedk_baseline:285` (fixed-K anchor), `pattern_separation:328` (S/Nz/d′), `anti_triviality_guard:376`, `adjudicate:442` shape, `capacity_curve:412`, the pinned margins `:110-118` | as cited |
| `rc = routing_check` (via `fr.rc`) | task (`make_context:173`), anti-cheat A0 (`anticheat_battery:538`), attention ceiling (`attention_baseline:458`), memory-only (`memory_only_control:509`), reservoir + drives (`make_reservoir:294`, `patch_ev:274`, `run_to_query:329`, `PHI_KEY/PHI_VAL/QUERY_CODE:152`), operating points (`OP_POINTS:86`), `N_KEY_CLASSES=24` | as cited |
| `wr = winding_readout_proto` (via `fr.wr`) | the base readouts — F3 PLM histogram (`feat_plm_fingerprint:123`, the 0.088-floor object DG-PROXY + LEARNED expand/separate), the Laplacian soft modes (`_torus_laplacian_low_evecs:170`, the MANIFOLD-KEY coupling coordinates), `make_mem_ctrl_contexts:227` | as cited |
| `ev = ep_vehicle` (via `fr.ev`) | the T=0 settle machinery (`settle_n:174`) that PRODUCES `θ` | as cited |

**The ONLY new code** is the three key-encoders (§2) and the DG adjudicator (§4). The encoder is
swapped into the wire by rebinding `fr.fingerprint` (a module-global the wire resolves at call time)
— NO wire function is edited.

---

## §6 SMOKE BATTERY (machinery only — NOT the verdict; `dg_key_encoder.py` default) + PINNED CONSTANTS

1. **[S1] task content-addressed** — `rc` oracles at chance + memory-only ESN fails (VERBATIM anti-cheat, R=8).
2. **[S2] ANTI-TRIVIALITY GUARD (in code, per DG family):** encoder sees only `θ`; intra-key noise `>0`;
   collisions exist; key `≠` one-hot(ID); LEARNED fit is disjoint + fixed (`assert_learned_disjoint`).
   A FAIL ABORTS (the key is secretly the ID ⇒ experiment void).
3. **[S3] d′ SEPARATION DELIVERABLE (the KEY numbers):** `S`, `Nz`, `d′`, completion ceiling `frac(m>0)`
   per DG family + the raw-fp floor (`d′≈1.0`) reproduced as the reference line. **Does ANY encoder lift
   `d′` above the raw ~1.0 floor?**
4. **[S4] routing arms RUN through the UNCHANGED wire:** each DG family's acc; raw-fp floor `≈0.088`
   and ID-ceiling `≈1.000` reproduce their known values; fixed-K `≈chance`.
5. **[S5] DG adjudicator** fires correctly on synthetic outcomes (lift+route+dissoc ⇒ DG-ROUTES;
   lift-no-route ⇒ DG-LIFTS-SEPARATION-NOT-ROUTING; learned-can't-lift ⇒ DG-FAILS-INFO-ABSENT;
   route+decay ⇒ DG-PARTIAL).
6. **[GATE]** `--run` refuses until THIS prereg is git-committed clean.

**PINNED CONSTANTS.** `CHANCE = 0.125`, `R_BINDINGS = 8` (VERBATIM `rc`). Margins:
`ABOVE_CHANCE = 0.10`, `ROUTE_LIFT = 0.10`, `DPRIME_MIN = 1.0`, `DPRIME_LIFT = 0.5` (min `d′` gain over
the ~1.0 floor to count as a DECISIVE lift), `MEM_MATCHED_MARGIN = chance+0.10`, `PARTIAL_DECAY = 0.15`,
`ID_CEILING_MIN = 0.90`. Encoders: DG-PROXY `M = 2048`, `kWTA k/M = 0.05`, `binarize = False`, seed
`4242` (fixed random `R`); MANIFOLD-KEY `M_modes = N_FIEDLER`, `rank_k = M_modes` (full; rank-k
truncation swept in verdict); LEARNED-SEPARATION LDA dim `= min(N_KEY_CLASSES−1, dim b)`, fit probe
seed `919191` (DISJOINT). Verdict scale (inherited from `fr`): `L_INT = 15` (`N_INT = 225`,
capacity-compliant `floor(0.038·225)=8 ≥ R=8`), `N_SETTLE = 60`, `FP_BINS = 64`, `SEEDS = [101,102,103]`.
Smoke scale: `L_INT = 6`, `N_SETTLE = 30`, `FP_BINS = 32`.

## §7 SCOPE / NON-CLAIMS

A build + smoke pre-registration; it proves nothing. The DG separation / completion framing is
`STANDARD-lit` (corroborating, not load-bearing). That any DG encoder lifts `d′` and closes the
routing gap is `HYPOTHESIS`, gated §4, not run. The LEARNED-SEPARATION family is the crucial
upper bound: it decides between "the info is there but the unlearned encoders miss it" (⇒ pursue a
learned DG) and "the info is not in the substrate state at all" (⇒ the encoder needs a richer
substrate input — DG-FAILS-INFO-ABSENT, the deepest negative). Which family wins — structured DG vs
manifold-readout vs learned — is itself the finding.
