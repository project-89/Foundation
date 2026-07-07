# SETTLE-TIMECOURSE KEY-SEPARABILITY ROUTING PRE-TEST — PRE-REGISTRATION (2026-07-06)

**BUILD + SMOKE pre-registration.** The verdict grid is GATED: `settle_timecourse_key.py` refuses
`--run` until THIS file is git-committed clean (house idiom: `flash_routing.py:531 prereg_committed`,
reused verbatim). Nothing here is a verdict; the smoke proves machinery + the anti-triviality guard
(extended to every settle depth) + the **d′-and-acc-vs-settle-depth curve deliverable** only.

**Label discipline (house style, mandatory — never round a tier up):** `STANDARD-lit` · `DERIVED` ·
`DERIVED-STANDARD` · `EMPIRICAL` (a measured in-tree number) · `DESIGN-CHOICE` · `HYPOTHESIS` ·
`CONJECTURE-ours` · `REFUTED-BY-ANALYSIS`. **A rhyme is not a theorem. A NULL is a result.** Both-way
falsifiers are frozen before any run.

---

## §0 WHERE THIS SITS — THE RELOCATION THE DG VERDICT POINTED AT

Two frozen verdicts bracket this pre-test:

| verdict | token | commit | what it fixed |
|---|---|---|---|
| Flash overlay | `FLASH-ROUTES-BUT-TRIVIAL` | `5293052` | the **WIRE WORKS** (ID-keyed ceiling `acc=1.000`); the raw substrate fingerprint can't key it (`acc≈0.088`, `d′≈1.0`). |
| DG key-encoder | `DG-FAILS-INFO-ABSENT` | `062cd39` | even the **supervised** LDA upper bound can't lift `d′` off ~1.0 or `acc` off chance **when reading the FULLY-SETTLED L1 fingerprint**. The invariant key is not recoverable *at the L1 readout*. |

The DG body (`062cd39`) and the handoff (`docs/HANDOFF_JUDGMENT_2026-07-06.md §2 #6`) both relocate the
problem **UPSTREAM of the settle**, on independent evidence: **WORLD_I**
(`reference_l0_manifold_world_i_2026-06-20`; `l0_manifold_paraphrase.rs`) INDEPENDENTLY MEASURED that the
paraphrase-invariant discriminative meaning **IS PRESENT** in L0's coupling manifold / input
(mean-pooled projection-free sep `+0.092 [+0.060,+0.124]`) but is **DISCARDED by the L0→L1 wire/settle**.
The DG test's `MANIFOLD` family read an *L1* Fiedler manifold — **downstream** of that wire — so the
actual WORLD_I move (key **upstream**, before the settle washes it out) is **still untested**.

**THE HYPOTHESIS THIS RIG TESTS `[HYPOTHESIS]`.** The discriminative key-information is present in the
substrate **BEFORE the collective settle** and is **WASHED OUT BY the settle dynamics** — strong
critical coupling pulls oscillators into collective modes, erasing the per-key input structure (the
same *"the coupling that carries information is the coupling that erases identity"* physics that killed
routing/resonance/gauge — `HANDOFF §2 #1`). If so, reading the key **UPSTREAM (at shallow settle
depth)** recovers separability that the DG-tested **downstream (full-settle)** read lost.

**A SECOND CONFOUND THIS RIG MUST BREAK (the readout, not the substrate).** `DG-FAILS-INFO-ABSENT` was
an "info absent" verdict *scoped to the compressed **fingerprint** features* (`feat_plm_fingerprint`, a
lossy histogram). A lossy readout could itself be the true bottleneck — the substrate state might carry
a routable key that the *histogram compression* discards. So the timecourse runs **TWO key families at
every depth**: the **compressed FINGERPRINT** (`FP` = `feat_plm_fingerprint`, the DG-tested object) and a
**fingerprint-free RAW state** (`RAW` = full `[cos θ, sin θ]` over the *same* sites `int_idx ∪ out_idx`,
NO histogram/PLM/winding compression; `ca3_retrieve` is a nearest-cosine on the raw vector). `RAW` vs
`FP` at the **same** depth/sites isolates **how much the fingerprint itself discards** apart from the
settle washout. And `t = 0` is the natural **fingerprint-adequacy control**: at the clamped drive
(+injected input noise) the discriminative content is KNOWN present — measured `[EMPIRICAL, smoke]`
`RAW-DRIVE(t0)` routes `acc = 1.000`, `d′ = 10.6` at `σ_in = 0.30` (`0.658` at `σ_in = 0.8`). If `RAW`
routes where `FP` fails, the *readout* is the culprit, not the substrate.

---

## §1 THE EXPERIMENT IS A CONTROLLED SWAP — THE ONLY VARIABLE IS *WHEN* THE KEY IS READ

> **Reuse the PROVEN wire — `flash_routing.py`'s `ca3_retrieve` completion + the entire
> task / anti-cheat A0 / §11 memory-dissociation pipeline, and `dg_key_encoder.py`'s harness — VERBATIM.
> Change ONLY the SETTLE DEPTH at which the reservoir fingerprint (the Flash key) is read. Measure `d′`
> and routing accuracy through the UNCHANGED wire at a sequence of depths `t = 0, small, mid, full`.**

The read function is the DG-tested object **verbatim** (`wr.feat_plm_fingerprint` over the free
reservoir `int_idx ∪ out_idx`, `flash_routing.py:128 fingerprint`/`winding_readout_proto.py:123`). The
**only** thing that changes is the settle depth `d` of the state it reads. At `d = N_SETTLE` (full) this
is **exactly** the DG-tested read — reproduced here as a fixed reference line (`d′≈1.0`, `acc≈0.09`).

**HOW THE DEPTH READ IS WIRED (no wire function is edited).** `ev.settle_n` (`ep_vehicle.py:174`) applies
`n` gradient steps; `settle_n(k)` is exactly the trajectory point after `k` steps and `settle_n(N)` is
the final state the wire uses. The rig wraps `ev.settle_n` to (i) **record the full step-trajectory**
and (ii) inject per-context input noise (§1.2), returning the **identical** final state — so the wire's
collective dynamics and its carried state are **byte-identical** to the proven pipeline. The rebound
`fr.fingerprint` then reads `trajectory[d]` instead of the final state, asserting
`trajectory[-1] == θ_passed` (the depth read is on the *same* relaxation the wire just ran). This
realises *"only WHEN the key is read changes"* precisely: the settle still runs to full; we read the key
off an earlier frame of the same collective relaxation. **VERIFIED (`EMPIRICAL`, smoke):** the
full-depth / no-injection read reproduces the unwrapped wire's accuracy bit-for-bit (`0.183 == 0.183`,
smoke L=6).

### 1.1 THE LAYOUT — WHERE THE KEY LIVES AT EACH DEPTH `[EMPIRICAL, honest]`

The input drive (the key code `PHI_KEY[k]`) is on the **clamped** input band `KEY_SLC`
(`routing_check.py:246`; `settle_n` masks `IN_IDX`, so the input is held fixed and never relaxes). The
fingerprint reads the **free reservoir** (`int_idx ∪ out_idx`), NOT the input band. Therefore, in this
substrate:
- **`d = 0`** (pre-relaxation) — the reservoir is the **carried** state; the freshly-clamped key has not
  yet propagated through the fixed input→internal weights. The near-injective drive **imprints over the
  first few settle steps** (`t = small`), so the *upstream recovery window is `t = small`*, not literally
  `d = 0`. (Measured at smoke L=6: the reservoir read's routing rises `0.000 → 0.208` across `d = 0 → 30`;
  the signal **builds**, it does not obviously wash — which is exactly why the null tokens below are
  reachable and the verdict scale L=15 is required to test the wash.)
- **`d = full`** — the collective QLRO mode dominates; the DG-tested washed floor (`d′≈1.0`).

Because the near-injective input code lives in the 6-oscillator `KEY_SLC` band (a histogram over 6
oscillators is a poor readout — measured `d′≈0.97`), the rig ALSO reports an explicit **UPSTREAM/L0
anchor line**: the raw drive read `[cos θ, sin θ]` over `KEY_SLC` of `trajectory[0]` (the clamped key
code + injected input noise — near-injective by construction, the L0 object WORLD_I measured). This
anchor establishes the **precondition** ("is a routable key present in the raw input at all, under
realistic noise?"). The washout is measured as the reservoir timecourse's failure to preserve it.

### 1.2 THE ANTI-TRIVIALITY GUARD (PARAMOUNT — enforced at EVERY depth)

> **The key at depth `d` MUST be a function of the substrate STATE `trajectory[d]`, NEVER the
> ground-truth key ID `k_q`. And `t = 0` must NOT be a trivial pass-through of a clean input code.**

Inherited verbatim from `flash_routing.py:376 anti_triviality_guard` and extended for the timecourse:
1. **STRUCTURAL** — the depth-fingerprint + `ca3_retrieve` signatures take **only `θ` / fingerprints**,
   never `ctx["keys"]`/an ID (asserted by signature inspection);
2. **INTRA-KEY NOISE `Nz(d) > 0` at EVERY depth** — a fixed key class yields DIFFERENT keys in different
   reservoir contexts (a true ID would be constant). Asserted per depth, **including `d = 0`**;
3. **COLLISIONS EXIST** — some distinct-key pair sits closer than some same-key pair (not injective);
4. **key `≠` one-hot(ID)** (dimension / values differ);
5. **`t = 0` IS NOT A CLEAN-CODE PASS-THROUGH** — per-context input noise `σ_in` (pinned §6) is injected
   into the clamped key drive on every clamp, so the same key in different contexts imprints DIFFERENT
   shallow-depth reads (`Nz(0) > 0`, asserted). Without this, a same-key/clean-code read would collapse
   `Nz → 0` (`d′ → ∞`) and *"pass"* trivially. `σ_in` is pinned so the **upstream anchor still routes**
   (info present upstream, the WORLD_I precondition); the rig REPORTS the anchor's routing so this is
   transparent, not tuned to a foregone conclusion.

---

## §2 THE 2-FAMILY × DEPTH GRID AND THE PRIMARY METRIC

Per **key family** `∈ {FP (compressed fingerprint), RAW (uncompressed state)}` × settle depth `d`,
reusing `flash_routing.py:328 pattern_separation` and `:234 eval_flash_arm` VERBATIM (only the read
family + depth are swapped):
- **FP** = `wr.feat_plm_fingerprint` over `int_idx ∪ out_idx` (the DG-tested lossy histogram);
- **RAW** = `wr.feat_raw_theta` = `[cos θ, sin θ]` over the SAME `int_idx ∪ out_idx`, uncompressed (the
  readout-lossiness discriminator; `ca3_retrieve` = nearest-cosine on the raw vector);
- **inter-key separation** `S(fam,d) = mean_{a≠b} d(key(k_a), key(k_b))`;
- **intra-key noise** `Nz(fam,d) = mean_a d(key(k_a|ctx₁), key(k_a|ctx₂))`;
- **`d′(fam,d) = S/Nz`** (the PRIMARY metric) + CA3 completion ceiling `frac(m>0)`;
- **routing accuracy `acc(fam,d)`** through the UNCHANGED wire, routing + memory-control (§11
  dissociation `interaction(fam,d)`).

**Depth grid** (absolute settle steps; spans `0 → N_SETTLE`): VERDICT `{0, 2, 4, 8, 16, 30, 45, 60}`
(`N_SETTLE = 60`); SMOKE `{0, 2, 4, 8, 15, 30}` (`N_SETTLE = 30`). Both endpoints fixed: `d = 0` (raw
pre-relaxation) and `d = N_SETTLE` (= the DG-tested full-settle floor, FP family).

**The deliverable is the 2-family × depth grid — the CURVE separates fingerprint-loss from
settle-washout regardless of token:**

| reference / family × depth | `d′` | routing acc | role |
|---|---|---|---|
| **RAW-DRIVE anchor** (`trajectory[0]`, `KEY_SLC`, +σ_in) | REPORTED (`≈10.6` smoke) | REPORTED (`≈1.0` smoke) | fingerprint-ADEQUACY / info-present control |
| **FP × `{0, early, mid, full}`** | OPEN | OPEN | compressed-fingerprint curve |
| **RAW × `{0, early, mid, full}`** | OPEN | OPEN | uncompressed-state curve |
| **FP × `full`** (= DG floor, verbatim read) | `≈1.0` | `≈0.09` | fixed line (below chance) |
| **ID CEILING** (measured) | `∞` | `1.000` | fixed line |

---

## §3 FROZEN BOTH-WAY TOKENS (decided BEFORE any run)

Primary observable = the 2-family grid `(d′(fam,d), acc(fam,d))` across settle depth at criticality
(mean over seeds), against the two fixed lines (FP full-settle DG floor; ID-ceiling) and the RAW-DRIVE
info-present anchor. Margins §6. "Upstream" = any depth strictly less than `N_SETTLE` (the recovery
window, physically `t = small…mid`). The tokens are evaluated for **both** families; the deep-limit
token is decided by whether the **RAW** (uncompressed) family recovers what **FP** discards.

**A — the settle-washout axis (evaluated for EACH family independently):**
- **KEY-SURVIVES-UPSTREAM(fam)** — some upstream depth `d* < N_SETTLE` **lifts `d′` decisively** above the
  full-settle floor (`d′(fam,d*) − d′(fam,full) ≥ DPRIME_LIFT = 0.5` AND `d′(fam,d*) > DPRIME_MIN = 1.0`)
  **AND closes the routing gap** (`acc(fam,d*) − chance ≥ ABOVE_CHANCE = 0.10` AND
  `acc(fam,d*) − acc(fam,full) ≥ ROUTE_LIFT = 0.10` AND beats fixed-K AND dissociated
  `interaction > chance+0.10`). ⇒ *the info IS present upstream and the settle washes it out — WORLD_I
  relocation CONFIRMED; the fix is to key on the pre-settle / L0 manifold; the routing arc closes to a
  constructive next build (an upstream-keyed encoder).*
- **SEPARABILITY-DECAYS-THROUGH-SETTLE(fam)** — `d′(fam,d)` (and/or `acc`) **degrades from an early/mid
  maximum toward the full-settle floor** (`d′_max_upstream − d′_full ≥ DECAY_MARGIN = 0.3`, non-increasing
  past its max within `MONO_TOL = 0.1`) but no upstream depth clears the full routing bar. ⇒ *graded
  confirmation: the settle demonstrably erodes separability; quantify the decay curve and where
  `acc(fam,d)` crosses the routable threshold (`chance + ABOVE_CHANCE`).*

**B — the deep-limit axis (the fingerprint-lossiness split — this is the NEW confound break):**
- **FINGERPRINT-INADEQUATE** — the **RAW** uncompressed family separates / routes where the **FP**
  compressed family does NOT, at the same depth (`RAW` clears `d′ > DPRIME_MIN` and/or
  `acc − chance ≥ ABOVE_CHANCE` at the RAW-DRIVE anchor and/or an early depth where FP sits at the floor;
  margin `RAW_OVER_FP = 0.3` in `d′` OR `0.10` in acc). ⇒ *the READOUT is the culprit — `DG-FAILS-INFO-
  ABSENT` was MIS-SCOPED to the histogram fingerprint; the routable key IS in the substrate state; the
  fix is a richer/less-lossy readout (or key on the raw manifold state), NOT more substrate.* (The
  `[EMPIRICAL, smoke]` direction already tilts here: `RAW` `d′` `> FP` `d′` at every depth, and the
  RAW-DRIVE anchor routes `1.000` while FP-full sits at the floor.)
- **INFO-ABSENT-EVEN-RAW** — even the **RAW** uncompressed state cannot separate / route: no RAW upstream
  depth lifts `d′` off the floor AND — **the load-bearing condition** — the **RAW-DRIVE anchor (the
  clamped drive + realistic `σ_in`, where content is PROVABLY present) itself fails to route**
  (`acc < chance + ABOVE_CHANCE`). ⇒ *the ONLY token that earns the "substrate limit" claim: the
  substrate genuinely cannot carry a routable content-key even uncompressed, even at the input.* (At the
  pinned `σ_in = 0.30` the anchor routes `1.000` in smoke, so this token does NOT fire on the smoke data —
  correctly; it is reserved for a genuine substrate limit and is reachable only if `RAW` collapses
  everywhere including the provably-present anchor.)

- **MIXED** — partial / non-monotone / seed-inconsistent / families disagree without a clean split;
  report the grid and the split honestly, no forced token.

**Anti-cheat HARD GATE (`rc.anticheat_battery` VERBATIM, before any row):** the four deterministic
oracles at chance AND the memory-only control FAILS routing; else NO rows.

**Both-way reachability (traced, per `HANDOFF §1` "can this rig emit its negative?").** KEY-SURVIVES is
reachable iff a shallow reservoir read separates+routes above the full floor. DECAYS is reachable if a
curve peaks then falls. FINGERPRINT-INADEQUATE is reachable and is the **measured smoke direction**
(RAW > FP, anchor routes). INFO-ABSENT-EVEN-RAW is reachable only if RAW collapses everywhere including
the provably-present anchor — it does NOT fire on the smoke data, which is the correct guard against a
pre-doomed "substrate limit" verdict. No branch is mechanically forced.

---

## §4 REUSE LEDGER (import-and-rebind, NO fork — the wire is VERBATIM; file:line)

| module | reused VERBATIM | file:line |
|---|---|---|
| `dg = dg_key_encoder` | the harness: `reference_lines:369` (DG floor + ID-ceiling), `measure_family` shape, `adjudicate` idiom, `project_runtime` idiom, `prereg_committed` gate | as cited |
| `fr = flash_routing` | the ENTIRE wire: `ca3_retrieve:200`, `run_context_flash:160`, `eval_flash_arm:234`, `eval_flash_id_arm:259`, `eval_fixedk_baseline:285`, `pattern_separation:328`, `anti_triviality_guard:376`, the pinned margins `:110-118`, `fingerprint:128` (the DG-tested read, restored at `d=full`) | as cited |
| `rc = routing_check` | task (`make_context:173`), A0 (`anticheat_battery:538`), attention (`attention_baseline`), memory-only (`memory_only_control`), reservoir/drives (`make_reservoir:294`, `patch_ev:274`, `PHI_KEY/QUERY_CODE:152`, `KEY_SLC:246`), `OP_POINTS`, `N_KEY_CLASSES=24` | as cited |
| `wr = winding_readout_proto` | `feat_plm_fingerprint:123` (the FP read), `feat_raw_theta:106` (the RAW uncompressed read + the upstream-anchor raw drive read), `make_mem_ctrl_contexts` | as cited |
| `ev = ep_vehicle` | `settle_n:174` / `grad_theta:163` / `step_of:158` — the trajectory the depth read frames | as cited |

**The ONLY new code** is: the `ev.settle_n` wrapper (records the step-trajectory + injects `σ_in`;
returns the identical final state), the depth-aware `fr.fingerprint` (dispatches `FP` = `feat_plm_
fingerprint(trajectory[d])`, `RAW` = `feat_raw_theta(trajectory[d])`, and the `RAW-DRIVE` anchor =
`feat_raw_theta(trajectory[0], KEY_SLC)`), the depth × family loop, and the timecourse adjudicator (§3).
NO wire function is edited; `ca3_retrieve` (the completion) is nearest-cosine on whichever key vector the
family produces.

---

## §5 SMOKE BATTERY (machinery only — NOT the verdict; `settle_timecourse_key.py` default)

1. **[S1] task content-addressed** — `rc` oracles at chance + memory-only ESN fails (VERBATIM, R=8).
2. **[S2] ANTI-TRIVIALITY GUARD at EVERY depth (in code):** structural (no id/keys in signatures);
   `Nz(d) > 0` per depth including `d = 0`; collisions; key `≠` one-hot(ID); injected `σ_in` makes `t=0`
   non-trivial. **A FAIL ABORTS.**
3. **[S3] WRAPPER FAITHFULNESS:** the FP full-depth / no-injection read reproduces the **unwrapped**
   wire's routing acc within tol (measured bit-exact `0.183 == 0.183`, smoke) AND the `FP × full` read
   reproduces the DG floor reference line.
4. **[S4] THE 2-FAMILY CURVE DELIVERABLE (the KEY numbers):** `d′`, `acc`, `frac(m>0)` for **FP and RAW**
   at every depth + the RAW-DRIVE info-present anchor + ID-ceiling. **Does any UPSTREAM depth lift
   `d′`/`acc` above the full floor? Does RAW recover what FP discards?**
5. **[S5] adjudicator** fires correctly on synthetic grids (upstream-lift+route ⇒ KEY-SURVIVES-UPSTREAM;
   peak-then-decay-no-route ⇒ SEPARABILITY-DECAYS-THROUGH-SETTLE; RAW-routes-where-FP-fails ⇒
   FINGERPRINT-INADEQUATE; RAW-collapses-incl-anchor ⇒ INFO-ABSENT-EVEN-RAW; families-disagree ⇒ MIXED).
6. **[GATE]** `--run` refuses until THIS prereg is git-committed clean.

**PINNED CONSTANTS.** `CHANCE = 0.125`, `R_BINDINGS = 8` (VERBATIM `rc`). Margins (VERBATIM `fr`/`dg`):
`ABOVE_CHANCE = 0.10`, `ROUTE_LIFT = 0.10`, `DPRIME_MIN = 1.0`, `DPRIME_LIFT = 0.5`,
`MEM_MATCHED_MARGIN = chance+0.10`, `PARTIAL_DECAY = 0.15`, `ID_CEILING_MIN = 0.90`. New (timecourse):
`DECAY_MARGIN = 0.3`, `MONO_TOL = 0.1`, `RAW_OVER_FP = 0.3` (d′) / `0.10` (acc) — the RAW-beats-FP margin
for FINGERPRINT-INADEQUATE; input noise `σ_in = 0.30` rad `[DESIGN-CHOICE]` (pinned so the RAW-DRIVE
anchor routes — the info-present precondition — reported in smoke at several `σ_in`). Key families
`{FP, RAW}`. Depth grid §2. Verdict scale
(VERBATIM `fr`): `L_INT = 15` (`N_INT = 225`, capacity-compliant `floor(0.038·225)=8 ≥ R=8`),
`N_SETTLE = 60`, `FP_BINS = 64`, `SEEDS = [101,102,103]`. Smoke: `L_INT = 6`, `N_SETTLE = 30`,
`FP_BINS = 32`.

## §6 SCOPE / NON-CLAIMS

A build + smoke pre-registration; it proves nothing. The washout framing is `HYPOTHESIS`; that any
upstream depth recovers routing is `HYPOTHESIS`, gated §3, not run. The controlled variables are the
**key family** `{FP, RAW}` and the **settle depth**; everything else is reused verbatim from the proven
pipeline. The two deep-limit tokens are held apart on purpose: `FINGERPRINT-INADEQUATE` (the RAW
uncompressed state carries the routable key that the histogram discards ⇒ readout problem, not
substrate) and `INFO-ABSENT-EVEN-RAW` (the ONLY token that earns a substrate-limit claim, reachable
only if RAW collapses even at the provably-present RAW-DRIVE anchor). The `[EMPIRICAL, smoke]` direction
already tilts toward `FINGERPRINT-INADEQUATE` (RAW `d′` > FP `d′` at every depth; anchor routes `1.000`);
the verdict scale decides. The 2-family × depth CURVE (`d′` and `acc`) — which reads fingerprint-loss and
settle-washout apart — is the KEY deliverable regardless of which token fires.
