# FLASH-OVERLAY ROUTING — PRE-REGISTRATION (2026-07-06)

**BUILD + SMOKE pre-registration.** The verdict grid is GATED: `flash_routing.py` refuses `--run`
until THIS file is git-committed clean (house idiom: `routing_check.py:prereg_committed`,
`gauge_routing.py:585`). Nothing here is a verdict; the smoke proves machinery + the anti-triviality
guard + the fingerprint-separation deliverable only.

**Label discipline (house style, mandatory — never round a tier up):** `STANDARD-lit` (cited,
web-verified) · `DERIVED` (algebra from a cited/standard result or our substrate definitions) ·
`DERIVED-STANDARD` · `EMPIRICAL` (a measured in-tree number) · `DESIGN-CHOICE` · `HYPOTHESIS` ·
`CONJECTURE-ours` · `REFUTED-BY-ANALYSIS`. **A rhyme is not a theorem. A NULL is a result.** Both-way
falsifiers are frozen before any run.

---

## §0 THE THESIS, AND WHY THIS IS A DIFFERENT KIND OF ROUTING TEST

Three routing mechanisms have now FAILED on the critical Kuramoto substrate, and they converge into a
thesis:

| # | commit | mechanism | verdict | the diagnostic |
|---|---|---|---|---|
| 1 | `7560544` | fixed-K in-medium content-routing | **ROUTING-FAILS** | interaction `+0.0148 ≪ 0.15`; `acc_critical_ridge 0.1482` at `chance 0.125`; `acc_attention 1.0` (`routing_check_results.json`) |
| 2 | `9d34617` | RESONANCE (frequency/CTC address) | **RESONANCE-FAILS** | locking COLLAPSED in-task (1.00→0.08); the coupling fights the frequency identity |
| 3 | `f28eb39` | STATIC GAUGE (phase-offset address) | **GAUGE-FAILS** | the exact analytic interference does not survive the coupled lattice; **THE MEDIUM SCRAMBLES THE PHASES** |

**The thesis (commit `f28eb39` body):** *the substrate is a superb MEMORY MEDIUM and a terrible WIRE.*
The S2 cancellation theorem (`ROUTING_SCOUT_FASTWEIGHT_2026-07-06.md §1.3`, DERIVED, proof shown) is
the reason: any address stored as precise structure *in the equilibrium coupling energy* acts only
through the **symmetric part of the coupling**, and the coupled medium mixes / scrambles the
antisymmetric address the routing needs. Routing must be a **fast NON-gradient overlay**, not in the
equilibrium energy.

**The architectural answer this build tests (HYPOTHESIS).** Stop trying to make the medium the wire.
Give routing a **dedicated content-addressable overlay** — the engine's **Flash KV layer** — and let
the lattice do only what it is *proven* to do: MEMORY (QLRO, `EDGE_MEMORY_V2` CONFIRMED) + EP learning
(`EP_VEHICLE_VERDICT` PASS). This mirrors the hippocampus (STANDARD-lit, corroborating not load-bearing):
**dentate-gyrus PATTERN SEPARATION** (orthogonalize keys before storage) + **CA3 PATTERN COMPLETION**
(attractor recall from a partial/noisy key).

**Why this is not a re-run of the three FAILs.** The three FAILs asked the *dynamics* to carry the
address. This asks whether the substrate's **memory readout** — the lossy L1 phase-pattern fingerprint
the lattice actually produces, the object that already content-addresses in LM-05 (self-retrieval
**1.000**, ARI 1.0; `LIVING_MIND_ARCHITECTURE_2026-07-06.md:3065-3073`) — can serve as the KEY of a
separate KV store. The lattice is not the wire; it is the **key generator** for a wire that lives
outside it.

---

## §1 THE SHARP QUESTION (design the experiment around THIS)

> **Does the SUBSTRATE FINGERPRINT — the lossy L1 phase-pattern the lattice actually produces for a key
> — content-address correctly under the routing task? I.e. does a query's fingerprint retrieve the
> value bound to the MATCHING key, when keys are stored as substrate patterns, with realistic
> fingerprint collisions/noise and capacity bounds?**

This is NOT "can a dict route" (it trivially can). It is the **hippocampal pattern-separation question**
made empirical on *our* substrate: are the fingerprints the lattice produces for distinct keys
**separable enough** (dentate-gyrus separation) that a noisy query fingerprint **completes to the right
one** (CA3 completion), against the collisions the coupled medium induces?

### 1.1 THE ANTI-TRIVIALITY GUARD (PARAMOUNT — stated loudly, enforced in code)

> **The Flash KEY MUST be the substrate-derived fingerprint — a lossy function of the settled L1 phase
> state θ — and NEVER the ground-truth key ID `k_q`. A dict keyed on the true ID trivially routes and
> proves NOTHING.**

The mechanism must survive fingerprint **noise** (same key, different context → different fingerprint)
and **near-collisions** (different keys → fingerprints that can be closer than two instances of the same
key). **That survival IS the pattern-separation question.** The known prior against it is real and
in-tree: LM-05's 64-bin histogram fingerprint has **discrimination but NOT invariance** — paraphrases
are no more similar than distinct facts (`lm_05_paraphrase_invariance.rs`, REFUTED for invariance;
`LIVING_MIND_ARCHITECTURE_2026-07-06.md:3070-3073`). Whether *discrimination without invariance* is
enough for THIS task (where keys are exact codes, not paraphrases, but the reservoir context injects
noise) is exactly the open measurement.

**Code enforcement (asserted in smoke, §6):**
1. the substrate-fingerprint retrieval pipeline receives **only θ** (the settled phase) — never
   `ctx["keys"]` (structurally enforced by function signatures);
2. the fingerprint of a fixed key class is **context-VARYING** (intra-key noise `> 0`) — a true ID
   would be constant; a zero-noise fingerprint would be flagged as an ID in disguise;
3. **collisions exist** — the min inter-key fingerprint distance is not trivially separated (some
   distinct-key pairs are closer than some same-key pairs), so retrieval genuinely depends on
   separation, not on an injective ID map;
4. the **ID-keyed arm is explicitly labelled the TRIVIAL CEILING** (positive control), never the
   headline; the headline is the substrate-fingerprint arm.

---

## §2 THE MECHANISM, PRECISE + TIERED

### 2.1 The overlay (the ONE new object; everything else reused verbatim)

A **per-context (episodic) Flash KV store** `Flash = {(key_fp_p → value_p)}`, written during binding
and read at query. It is a **fast, non-gradient overlay** (no EP, no energy term) — exactly the S2
theorem's mandate (`ROUTING_SCOUT_FASTWEIGHT §1.3`: routing must NOT live in the equilibrium energy).
The lattice provides the fingerprints; Flash does the retrieval. `DESIGN-CHOICE` (episodic scope = one
context = one hippocampal episode; the R coexisting bindings are the R Flash entries).

**BINDING (write), per binding `p = 0..R-1`:** stream the R (key,value) pairs into the reservoir,
carrying state (rc.run_to_query idiom, VERBATIM drive codes). For the KEY of binding `p`, settle the
reservoir with **key_p driven and the value slot BLANKED** (`QUERY_CODE`, exactly the query condition)
from the carried context state, giving `θ_p`; write
&nbsp;&nbsp;`key_fp_p = fingerprint(θ_p)`&nbsp;&nbsp;→&nbsp;&nbsp;`value_p`.
Blanking the value at write MATCHES the query's value-blank (§2.3), so the only write↔query difference
for the matched key is the **reservoir context** (which bindings preceded) — isolating the
pattern-separation question from a value-drive confound. `DESIGN-CHOICE` (primary); the value-present
write is carried as a secondary diagnostic to size the confound.

**QUERY (read):** after all R bindings, clamp the query key + blank value, settle → `θ_query`;
&nbsp;&nbsp;`query_fp = fingerprint(θ_query)`; **CA3 completion** = retrieve the value of the stored
entry whose key fingerprint is NEAREST `query_fp` (cosine similarity), OR a softmax-weighted
combination `β_flash`-sharpened; decode the retrieved value → compare to target. `DERIVED` (this is one
modern-Hopfield / attention read over the R stored keys, `ROUTING_SCOUT_I0SOFTMAX §1.1`, with the KEYS
being the substrate fingerprints).

### 2.2 Where PATTERN SEPARATION enters (measured, first-class — the KEY deliverable)

Separation is a **property of the fingerprint map**, measured directly (not inferred from routing):
- **inter-key separation** `S = mean_{a≠b} d(fp(key_a), fp(key_b))` over distinct key classes;
- **intra-key noise** `Nz = mean_a d(fp(key_a | ctx_1), fp(key_a | ctx_2))` (same key, different
  context — the LM-05 invariance axis, the noise the query must survive);
- **separation ratio** `d' = S / Nz` (a d-prime proxy) and, sharpest, the **CA3 retrieval margin**
  `m = cos(query_fp, matched_fp) − max_{p≠matched} cos(query_fp, fp_p)` per context: `m > 0` ⇔ the
  nearest stored key IS the matching one ⇔ completion succeeds *before* any decode.

`d(·,·)` = cosine distance on the fingerprint. `S > Nz` (d' > 1) and `m > 0` are the pattern-separation
preconditions; **routing accuracy can rise no higher than the fraction of contexts with `m > 0`**
(HYPOTHESIS — the completion ceiling; tested against measured accuracy). This is the answer to the
mandate's question *"can the substrate even produce separable keys?"* and it is cheap (smoke-computable).

### 2.3 Where CAPACITY bounds it

The R coexisting fingerprints in a context are R stored patterns retrieved by one associative read.
Classical (phasor / degree-2) associative capacity is `α_c ≈ 0.038` for continuous-phase patterns
(`ROUTING_SCOUT_I0SOFTMAX §2.2`, H4 Noest/Cook; `EMPIRICAL` in-session knee 0.038). But the KEY here is
NOT a raw phase pattern — it is a **histogram/summary fingerprint** of dimension `FP_BINS` (or the
winding/field family), so its capacity is set by the fingerprint's own separation geometry, which we
**measure** rather than assume. We therefore test capacity **honestly, two ways**:
- **capacity-compliant verdict point:** grow `N_INT` so `R ≤ floor(α_c · N_INT)` (`L_INT=15 ⇒ N=225 ⇒
  floor(0.038·225)=8 ≥ R=8`, per S3's own arithmetic `N ∝ R/α_c`), so a null is a SEPARATION null, not
  a capacity artifact (mirrors `gauge_routing.py` CAPACITY NOTE);
- **the capacity curve (diagnostic):** sweep R (entries/context) and N_INT; report the separation ratio
  `d'`, the completion ceiling (frac `m>0`), and end retrieval accuracy vs `α = R/N` — locate the knee.

---

## §3 THE ARMS (the apples-to-apples A/B with the three FAILs)

Same task, same reservoir, same settle budget, same fingerprint families — only the RETRIEVAL differs.

| arm | key | retrieval | role | prior |
|---|---|---|---|---|
| **FIXED-K (A≡0)** | — | in-medium ridge on the settled phase (rc/wr `best_structured`) | the mechanism that **FAILED** (ROUTING-FAILS anchor); the direct numerical A/B | ≈ chance |
| **FLASH-substrate-fp** | `fingerprint(θ)` (F3 LM-05 PLM histogram [primary]; F1 raw θ; F4 winding; best-of) | per-context CA3 nearest-fingerprint completion | **THE HEADLINE — the open measurement** | OPEN |
| **FLASH-ID (trivial)** | `one-hot(k_p)` (ground-truth ID) | per-context nearest-ID (a dict) | the **TRIVIAL CEILING** / positive control — proves the overlay mechanism itself works | ≈ 1.0 |
| **ATTENTION** | one-hot(k) induction head (rc.attention_baseline VERBATIM) | softmax over keys | the analytic content-router ceiling | ≈ 1.0 |
| **MEMORY-ONLY** | contractive ESN (rc.memory_only_control VERBATIM) | ridge | anti-cheat: fading memory must FAIL routing | ≈ chance |

The FIXED-K arm settles with `ev.settle_n` on `rc.make_reservoir` and reads with the `winding_readout_proto`
grid — i.e. it **IS** the committed ROUTING-FAILS / SUBSTRATE-NOT-READOUT mechanism, so its number is the
direct before-value. The three Flash arms retrieve from the **same** settled states (same physics), so the
comparison is confound-free: the ONLY thing that changes between FIXED-K and FLASH-substrate-fp is the
retrieval architecture (in-medium ridge vs dedicated overlay), and between FLASH-substrate-fp and FLASH-ID
is the KEY (substrate fingerprint vs ground-truth ID) — **that gap IS the anti-triviality axis.**

---

## §4 FROZEN BOTH-WAY TOKENS (decided BEFORE any run)

Primary observable = **substrate-fingerprint Flash accuracy** at criticality (best over fingerprint
families), on the routing target. Anchors: `chance = 0.125`; `acc_fixedK` (ROUTING-FAILS in-medium);
`acc_flash_id` (trivial ceiling); `attention ≈ 1.0`; `memory_only` (must fail); the §11 2×2 interaction.

- **FLASH-ROUTES** — `acc_flash_fp` clears the margin the in-medium mechanisms FAILED
  (`acc_flash_fp − chance ≥ ABOVE_CHANCE=0.10`), **beats the fixed-K baseline** by `FLASH_MARGIN=0.10`
  (`acc_flash_fp − acc_fixedK ≥ 0.10` — the overlay MOVED it), beats memory-only, is memory-DISSOCIATED
  (interaction `> chance+0.10`), **AND** the pattern-separation precondition holds (`d' > 1` and
  completion ceiling `frac(m>0) − chance ≥ ABOVE_CHANCE`) **AND does so on SUBSTRATE FINGERPRINTS, not
  IDs** (`acc_flash_fp ≥ acc_flash_id − TRIVIAL_GAP=0.15` OR `acc_flash_fp − acc_fixedK ≥ 0.10`). ⇒
  *the substrate's own lossy patterns content-address; the hippocampal overlay is a routing mechanism.*
- **FLASH-ROUTES-BUT-TRIVIAL** — the ID-keyed ceiling holds (`acc_flash_id ≥ ID_CEILING_MIN=0.90`) but
  the substrate-fingerprint arm does **not** move it (`acc_flash_fp − acc_fixedK < FLASH_MARGIN`, i.e.
  ≈ fixed-K or ≈ chance) AND the separation fails (`d' ≤ 1` or completion ceiling at chance). ⇒ *the
  honest negative: it's just a dict — the substrate cannot produce separable keys under this task; the
  LM-05 no-invariance prior generalizes.* (Highest-prior negative.)
- **FLASH-FAILS** — even the ID-keyed arm does not clear the ceiling (`acc_flash_id < ID_CEILING_MIN`)
  while attention ≈ 1.0. ⇒ *the overlay idea itself is wrong here — even a perfect content-address of
  the key does not put the value where the task can read it* (payload/decode failure), independent of
  the substrate.
- **FLASH-PARTIAL** — `acc_flash_fp` routes and clears the margins but `acc(d)` decays with
  query-to-binding distance (`≥ PARTIAL_DECAY=0.15`) OR retrieval collapses past `R_max` on the
  capacity curve. ⇒ *capacity-limited content-addressing along `α_c`; works to `R_max` then degrades.*
- **MEMORY-CONFOUND** — `acc_flash_fp` moves + peaks but is NOT memory-dissociated (interaction
  `≤ chance+0.10`). ⇒ *the already-proven QLRO memory re-run, not routing.*

**Anti-cheat HARD GATE (rc.anticheat_battery VERBATIM, before any row):** the four deterministic oracles
must be at chance AND the memory-only control must FAIL on routing; else NO rows.

---

## §5 REUSE LEDGER (import-and-rebind, NO fork — file:line)

| module | reused VERBATIM | file:line |
|---|---|---|
| `rc = routing_check` | task generator (`make_context:173`, distinct-value bijective binding + interior query), the anti-cheat A0 (`anticheat_battery:538`, oracles + memory-only-fails), the §11 2×2 memory-dissociation (`make_context` `target`/`target_mem`, `_interaction:630`, `_dissociation_token:638`), attention induction-head ceiling (`attention_baseline:458`), reservoir + drives (`make_reservoir:294`, `patch_ev:274`, `run_to_query:329`, `PHI_KEY/PHI_VAL/PSI_VAL/QUERY_CODE:152-155`, `decode_value:317`), operating points (`K_DIS/K_CRIT/K_ORD:83-85`) | as cited |
| `wr = winding_readout_proto` | the fingerprint families — **F3 = the LM-05 PLM fingerprint** (`feat_plm_fingerprint:123`, L2-normed 64-bin cos(Δθ) histogram, `flash.rs:136` shape, self-retrieval 1.000), F1 raw θ (`feat_raw_theta:106`), F4 winding (`feat_winding:149`), F2 field (`feat_phase_field_lowk:112`); ridge helpers (`ridge_acc_accd:211`); the memory-control task (`make_mem_ctrl_contexts:227`); the frozen grid constants | as cited |
| `ev = ep_vehicle` (via `rc.ev`) | the T=0 substrate settle machinery (`settle_n:174`, `step_of:158`, `grad_theta:163`) — the lattice that PRODUCES the fingerprints | as cited |
| `em = edge_memory_v2` | the finite-T QLRO instrument (`run_lattice:231`, `lambda_mem`, `lattice_neighbors:160`) — the operating-point PHASE certificate (r/τ_e) | as cited |

**The A/B is apples-to-apples with the three FAILs by construction:** the FIXED-K arm is
`rc.make_reservoir` + `ev.settle_n` + the `wr` readout grid — the exact ROUTING-FAILS / SUBSTRATE-NOT-READOUT
pipeline. The Flash arms retrieve from the identical settled phase states.

---

## §6 SMOKE BATTERY (machinery only — NOT the verdict; `flash_routing.py` default)

1. **[S1] task content-addressed** — rc oracles at chance + memory-only ESN fails (VERBATIM anti-cheat, R=8).
2. **[S2] THE ANTI-TRIVIALITY GUARD (in code):** assert `fingerprint` is a lossy function of θ, NOT the ID —
   (a) retrieval pipeline signature takes only θ; (b) intra-key noise `> 0` (context-varying); (c) collisions
   exist (some distinct-key pairs closer than some same-key pairs); (d) `query_fp ≠ one-hot(k_q)`. A FAIL here
   ABORTS the smoke (the whole experiment is void if the key is secretly the ID).
3. **[S3] PATTERN-SEPARATION DELIVERABLE (the KEY numbers):** compute `S`, `Nz`, `d'=S/Nz`, and the CA3
   retrieval margin distribution + completion ceiling `frac(m>0)` for each fingerprint family — reported
   whether or not routing works (this answers *"can the substrate produce separable keys?"* directly).
4. **[S4] retrieval runs:** ID-keyed Flash ≈ 1.0 (the trivial ceiling is LIVE — overlay mechanism works);
   substrate-fingerprint Flash measured; FIXED-K (A≡0) baseline ≈ chance (reproduces ROUTING-FAILS on the
   fixed-K substrate — the direct A/B anchor).
5. **[S5] capacity curve sane:** sweep R (and N_INT) — `d'` and end accuracy vs `α=R/N`, locate the knee;
   assert monotone-ish degradation (no spurious super-capacity).
6. **[S6] phase certificate:** the three operating points land dis < crit < ord (em instrument).
7. **[S7] interaction adjudicator** fires correctly on synthetic outcomes (routing-peak/mem-flat ⇒ ROUTES;
   same-both ⇒ MEMORY-CONFOUND; id-only ⇒ TRIVIAL; id-fails ⇒ FLASH-FAILS).
8. **[GATE]** `--run` refuses until THIS prereg is git-committed clean.

## §7 PINNED CONSTANTS

`CHANCE = 0.125` (`rc`), `R_BINDINGS = 8` (`rc`, VERBATIM), `ABOVE_CHANCE = 0.10`, `FLASH_MARGIN = 0.10`,
`BEAT_MEM_MARGIN = 0.15`, `MEM_MATCHED_MARGIN = chance+0.10`, `ID_CEILING_MIN = 0.90`, `TRIVIAL_GAP = 0.15`,
`PARTIAL_DECAY = 0.15`, `DPRIME_MIN = 1.0`, `PHASOR_ALPHA_C = 0.038`. Fingerprint families:
F3 (PLM histogram, primary) · F1 (raw θ) · F4 (winding) · F2 (field). Verdict scale `L_INT = 15`
(`N_INT = 225`, capacity-compliant `floor(0.038·225)=8 ≥ R=8`), `N_SETTLE = 60`, `FP_BINS = 64`,
`SEEDS = [101,102,103]`, `β_flash` softmax sharpness swept (argmax = `β→∞`). Smoke scale `L_INT = 6`,
`N_SETTLE = 30`, `FP_BINS = 32`.

## §8 SCOPE / NON-CLAIMS

A build + smoke pre-registration; it proves nothing. The hippocampal separation/completion framing is
`STANDARD-lit` (corroborating, not load-bearing). That the substrate fingerprint content-addresses the
routing task is `HYPOTHESIS`, gated §4, not run. The most likely negative is **FLASH-ROUTES-BUT-TRIVIAL**
— the LM-05 discrimination-without-invariance prior says the histogram fingerprint may separate distinct
keys but not survive the reservoir context noise, in which case only the ID-keyed dict routes and the
substrate cannot produce separable keys. That would be a clean, honest, in-tree-anchored negative — the
fourth routing FAIL, sharpening the thesis to *"the substrate is a memory medium AND its memory readout is
not a separable key generator for a routing overlay."* A FLASH-ROUTES would be the first positive of the
routing bench and would locate routing in a dedicated overlay keyed by the substrate's own memory.
