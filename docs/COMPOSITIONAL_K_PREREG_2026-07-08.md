# COMPOSITIONAL-K DOOR-STATUS CONTROL — PRE-REGISTRATION (2026-07-08)

*Slate #3 of the ROUTING IDEATION SWARM (`docs/ROUTING_IDEATION_SWARM_2026-07-08.md`). Rig:
`experiments/ep_kuramoto/compositional_k_routing.py`. Status at freeze: BUILD + SMOKE + GATE only —
the verdict grid is GATED (`--run` refuses until THIS file is committed clean). This rig does NOT
fire; it reports launch command + projected runtime.*

---

## §0 THE THESIS, AND THE ONE QUESTION THIS CONTROL ANSWERS

The in-medium routing matrix is COMPLETE and NEGATIVE: eight/nine frozen tokens
(`ROUTING-FAILS` fixed-K, `RESONANCE-FAILS`, `GAUGE-FAILS`, `FLASH` fp-raw, DG-encoder, `L0-RAW-ONLY`,
`L0-manifold-at-L1`, `NO-SEPARATION-WINDOW` winding, grown-encoder in flight). Every one held a precise
instantaneous representation that had to (a) survive transport through the coupled interior and (b) be
extracted as a context-invariant key — the survival-by-renewal principle says what survives the coupling
is a PROCESS continuously re-generated, never a stored value.

But there is a confound that no token has isolated: **all nine ran on a GENERIC coupling matrix** — a
uniform-critical 2D-XY torus (`K_int` on every bond) plus a per-seed RANDOM input projection
(`W_IN_SCALE=0.30`, i.i.d. Gaussian; `routing_check.py:294-314`). The medium had NO addressing
structure keyed to the task's symbol vocabulary. Meanwhile the pre-routing-harness arc measured a
POSITIVE: resonance_model **Exp-151** built a COMPOSITIONAL K-field — `K_total = K_base + K_pos + K_word`
(a per-word K-field plus positional structure) — and got semantic structure a uniform K did not
(POS_WORD gap **+0.080**). That positive was never run through the adversarial cross-context controls
that killed the nine.

**THE QUESTION (the ONLY thing this rig decides):** was `ROUTING-FAILS` a fact about the routing TASK
under the in-medium constraint, or a fact about the GENERIC/random K it happened to run on? I.e. is the
per-key/positional *addressing structure of the coupling itself* load-bearing for in-medium routing?

This is a **door-status control**, not a new routing mechanism. It re-runs the UNCHANGED `routing_check`
protocol on a COMPOSITIONAL K and compares to the generic-K baseline under the identical adjudicator.

---

## §1 THE MANIPULATION (the ONE thing that changes; everything else is verbatim)

The ONLY difference between the two arms is the reservoir coupling matrix `W`:

- **generic-K baseline**: `routing_check.make_reservoir(seed, K_int, L)` VERBATIM — random `W_in` +
  uniform torus `K_int`. This is the exact object the nine tokens ran on. It MUST reproduce
  `ROUTING-FAILS` (a hard pre-condition; §4).
- **compositional-K arm**: the SAME object, with an ADDITIVE compositional field
  `ΔK = K_pos + K_word` layered on top (so `K = K_base + K_pos + K_word`, faithful to Exp-151).
  Same seed ⇒ the random `W_in` and the trainable-readout init are BYTE-IDENTICAL; the torus base is
  the same `K_int`. The A/B is clean: any routing difference is attributable to `ΔK` alone.

### 1.1 The compositional field, precise (adapted to the routing task's identity/value bands)

Layout (`routing_check.py:69-86`): 6 KEY-band input osc (idx 0-5), 6 VALUE-band input osc (idx 6-11),
`L²` internal torus sites (idx 12..11+L²), 6 output osc. Torus site `s` ↔ grid `(r,c)=(s//L, s%L)`
(`edge_memory_v2.lattice_neighbors`, `:160`).

1. **`K_base`** — uniform torus at `K_int` (VERBATIM baseline). The QLRO operating point.
2. **`K_pos`** — a ZERO-MEAN positional field on the torus bonds:
   `ΔW[gi,gj] = KPOS_AMP·K_int·½·(f(s_i)+f(s_j))`, `f(s)=cos(2π r/L)+cos(2π c/L)` (mean 0 over the
   torus). This is a genuine K-field on the MEDIUM (Exp-151's `K_pos`); being zero-mean it preserves
   the mean torus coupling EXACTLY `= K_int` ⇒ the phase certificate is unmoved (§4, asserted byte-exact).
3. **`K_word`** — per-vocabulary ADDRESSING added to the input→torus coupling, one component per band:
   - **identity band (keys)**: partition the torus into `N_KEY_CLASSES` spatial territories; site `s`
     gets a key anchor `a(s)`. Add `ΔW[o, s] = KWORD_AMP · cos(PHI_KEY[a(s)][o])` for each key-osc `o`.
     Site `s` resonates most coherently when the CLAMPED query key `k == a(s)` — a per-key address.
   - **value band (values)**: independently partition into `N_VAL_CLASSES` territories; site `s` gets a
     value anchor `b(s)`. Add `ΔW[o', s] = KWORD_AMP · cos(PHI_VAL[b(s)][o'])` for each value-osc `o'`.

`a(·)`, `b(·)`, and `f(·)` are pure functions of the geometry + a fixed `GEOM_SEED`. `PHI_KEY`,
`PHI_VAL` are the FROZEN vocabulary code tables (`routing_check.py:152-153`, seed `CODE_SEED`). None of
these is a function of any per-context binding — see §2.

### 1.2 The mechanism this tests (why it could reopen the door)

The compositional K gives the medium a fixed per-key/per-value ADDRESS manifold. When a `(key,value)`
pair streams, the key territory and value territory co-activate; the torus must transiently BIND them.
At the query, clamping the key re-drives its territory, which — if the streamed process left a renewing
imprint coupling the two territories — re-completes the bound value. This is exactly the survival-by-
renewal reading: the K provides the addressing scaffold; the streamed PROCESS carries the binding. A
uniform K has no scaffold, so the nine had to store an address as precise structure and failed. If the
scaffold is what was missing, the door reopens; if the wall is the per-context binding itself (which no
fixed K can encode), it stays closed.

---

## §2 ANTI-SMUGGLING (per-rig, PARAMOUNT — stated loudly, enforced in code)

**The K may know the VOCABULARY; it may NEVER know a per-context KEY→VALUE binding.** If the field
encoded "key k binds value v", it would route trivially and prove nothing. It structurally cannot: the
bindings are per-context i.i.d. random and `W` is fixed, so a fixed `W` cannot carry them. Enforced:

- **A-i (no-binding signature)**: `build_compositional_reservoir(seed, K_int, L)` takes NO context /
  binding argument. There is no code path from a binding into `W`.
- **A-ii (binding-invariance)**: building `W` twice, with two DISJOINT context corpora drawn between the
  builds, yields a BYTE-IDENTICAL `W` (it never consumed them). Asserted `np.array_equal`.
- **A-iii (band cross-independence)**: the identity-band term is a function of `PHI_KEY` ONLY and the
  value-band term of `PHI_VAL` ONLY — they are NEVER combined through a pairing. Asserted: permuting the
  value anchors leaves `key_addr` byte-identical, and permuting the key anchors leaves `val_addr`
  byte-identical. The K knows each vocabulary SEPARATELY; it holds no key↔value table.
- **A-iv (fake-binding null)**: a paranoid `_build_with_fake_binding(binding)` wrapper that WOULD accept a
  key→value table produces identical `W` for two DIFFERENT such tables — proving the real builder
  discards any binding handed to it.
- **A0 (task VERBATIM)**: `routing_check.anticheat_battery` runs unchanged — the four recency/frequency
  oracles at chance AND the memory-only ESN fails. The task is untouched; the manipulation is on `K`.

A `COMPOSITIONAL-K-ROUTES` verdict is admissible ONLY if A-i…A-iv and A0 all pass. Any breach ⇒
`CONTROL-VOID`.

---

## §3 THE ARMS (apples-to-apples; the protocol is `routing_check`, VERBATIM)

Both arms run the SAME frozen protocol — `routing_check.eval_substrate_arm` (3 op-points × both tasks ×
ridge+EP) and `routing_check.adjudicate_dissociation` (the §11 2×2 memory dissociation) — injected only
with the reservoir builder (the `patch_ev`/critical-carry rebind idiom; save/restore, `rc` unmodified on
disk):

| arm | reservoir | expectation |
|-----|-----------|-------------|
| generic-K (baseline) | `rc.make_reservoir` VERBATIM | reproduce `ROUTING-FAILS` (crit ≈ chance) |
| compositional-K | `build_compositional_reservoir` (`ΔK=K_pos+K_word`) | the test |
| attention / memory-only | `rc` VERBATIM | ceiling / anti-cheat floor (shared) |

Primary metric = EP-readout accuracy at criticality (the pre-registered native mechanism), read through
the identical `_adjudicate_one` / `_dissociation_token` tokens.

---

## §4 FROZEN BOTH-WAY TOKENS (decided BEFORE any run)

Two layers. The INNER token is `routing_check`'s own frozen dissociation verdict, computed VERBATIM on
each arm. The OUTER **door-status** token compares the two arms:

- **`CONTROL-VOID`** — the generic-K baseline did NOT reproduce `ROUTING-FAILS` (base token ≠
  `ROUTING-FAILS` or crit exceeds chance by ≥ `ABOVE_CHANCE`), OR any anti-smuggling assert (§2) failed.
  The control is meaningless; no door-status claim.
- **`COMPOSITIONAL-K-ROUTES`** — the door REOPENS: the compositional arm's INNER dissociation verdict is
  `ROUTING-AT-CRITICALITY` (which already requires above-chance + peaked-at-crit + approaches-attention +
  beats-memory + interaction-clears-margin), where the generic arm `ROUTING-FAILS`. Structure was
  load-bearing.
- **`DOOR-STAYS-CLOSED`** — the closure is airtight: the compositional arm's critical EP is still at
  chance (`crit − chance < ABOVE_CHANCE`) and its base token ∈ {`ROUTING-FAILS`, `ROUTING-FLAT`}. Generic
  K was not the issue; the wall is the in-medium constraint itself.
- **`PARTIAL`** — the compositional arm clears chance (`crit − chance ≥ ABOVE_CHANCE`) but does NOT meet
  the full `ROUTING-AT-CRITICALITY` bar (e.g. peaks but the memory dissociation fails →
  `MEMORY-CONFOUND`, or above-chance-but-flat). Structure was PARTLY load-bearing; report which conjunct
  failed.

Thresholds are `routing_check`'s frozen constants VERBATIM: `ABOVE_CHANCE = 0.10`,
`MEM_MATCHED_MARGIN = chance + 0.10 = 0.225`, `PEAK_MARGIN = APPROACH_GAP = BEAT_MEM_MARGIN = 0.15`,
`PARTIAL_DECAY = 0.15`, `chance = 0.125`. NO new magic numbers. Single-seed-removal robustness (the `rc`
leave-one-out) carries through the inner token; a flip is annotated.

**Recorded generic-K baseline (the numbers the baseline arm must reproduce)** —
`routing_check_results.json` §VERDICT: `crit_ep = 0.1332`, `ord_ep = 0.1262`, `dis_ep = 0.126`,
`interaction = +0.0148` (does not clear `0.225`), `DISSOCIATION_VERDICT = ROUTING-FAILS`, attention
`= 1.000`, memory-only `= 0.157`, chance `= 0.125`.

---

## §5 REUSE LEDGER (import-and-rebind, NO fork — file:line)

- `rc = routing_check` — task generator `make_context`/`make_contexts` (`:173`,`:194`); reservoir
  `make_reservoir` (`:294`) + `patch_ev` (`:274`); eval `eval_substrate_arm` (`:403`) / `run_to_query`
  (`:329`) / `ep_train_readout` (`:363`) / `eval_ep` (`:389`); comparators `attention_baseline`
  (`:458`) / `memory_only_control` (`:509`); gate `anticheat_battery` (`:538`); adjudicators
  `_adjudicate_one` (`:575`) / `_dissociation_token` (`:638`) / `adjudicate_dissociation` (`:651`);
  phase cert `operating_point_certificate` (`:444`). ALL VERBATIM.
- `ev = rc.ev` (`ep_vehicle`) — `settle_n` (`:174`) T=0 physics; auto-scaled `step_of` (`:158`) keeps the
  added couplings stable.
- `em = edge_memory_v2` — `lattice_neighbors` (`:160`) torus indexing; `run_generic` (`:267`) for the
  direct compositional-torus `r` sanity report; `run_lattice` (`:231`) via `rc.operating_point_certificate`.

The rig works in its OWN file; it imports the shared modules read-only and rebinds `rc.make_reservoir`
inside a save/restore context only for the duration of an arm eval. No shared module is edited on disk.

---

## §6 SMOKE BATTERY (machinery only — NOT the verdict; `compositional_k_routing.py` default)

1. **builds** — `build_compositional_reservoir` constructs at all 3 op-points; `ΔK=K_pos+K_word` is
   nonzero; torus MEAN coupling `== K_int` byte-exact (phase preserved); a direct `em.run_generic` r on
   the compositional torus stays in the same band as the uniform torus.
2. **anti-smuggling** — A-ii binding-invariance, A-iii band cross-independence, A-iv fake-binding null all
   pass; the compositional delta is provably a function of vocabulary+geometry only.
3. **baseline reproduces `ROUTING-FAILS`** — the generic-K arm through the VERBATIM dissociation returns
   `ROUTING-FAILS` with crit at chance (the recorded regime, §4).
4. **compositional arm runs** — the compositional-K arm runs mechanically through the identical protocol
   (both tasks, ridge+EP) and yields a well-formed inner token.
5. **door adjudicator fires BOTH WAYS** — on synthetic inner-verdict dicts the outer token returns
   `COMPOSITIONAL-K-ROUTES`, `DOOR-STAYS-CLOSED`, `PARTIAL`, and `CONTROL-VOID` on the correct scenarios.
6. **runtime projection** — micro-benchmark × the frozen verdict grid (two full arms) → projected hours.
7. **gate self-check** — reports whether THIS prereg is committed clean.

---

## §7 PINNED CONSTANTS

Task VERBATIM from `rc`: `N_KEY_CLASSES=24`, `N_VAL_CLASSES=8`, `chance=0.125`, `R_BINDINGS=8`,
`N_KEY_OSC=N_VAL_OSC=N_OUT=6`, `K_DIS=0.30`, `K_CRIT=0.90`, `K_ORD=3.00`, `L_INT_VERDICT=10`,
`N_SETTLE_VERDICT=60`, `N_TRAIN=4000`, `N_HO=2000`, `EP_EPOCHS=20`, `SEEDS=[101,102,103]`.

Compositional (this rig, FROZEN): `KPOS_AMP=0.15` (zero-mean torus field, fraction of `K_int`),
`KWORD_AMP=0.30` (per-vocabulary addressing amplitude, `= W_IN_SCALE`), `GEOM_SEED=8908`
(anchor/partition placement — geometry only, NEVER a binding). Adjudicator margins: `rc`'s, VERBATIM.

---

## §8 SCOPE / NON-CLAIMS

- This decides ONLY whether the generic/random K was the confound behind `ROUTING-FAILS`. A
  `COMPOSITIONAL-K-ROUTES` reopens the in-medium door; it does NOT by itself certify a deployable router
  (that needs the full grid + the winding/flash/L0 sibling comparisons).
- The compositional K is a fixed VOCABULARY scaffold; it holds no answer. Anti-smuggling (§2) is the load-
  bearing guarantee — a positive that fails any assert is `CONTROL-VOID`, never a routing claim.
- `DOOR-STAYS-CLOSED` strengthens the existing matrix (the closure survives the strongest coupling-
  structure objection); it does not add a new negative token to the routing ledger by itself.
- No LAKE interaction (the BKT workflow holds it). No git commits from the rig. The verdict is GATED on
  THIS file being committed clean AND the A0 battery passing at launch.
