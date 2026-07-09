# ARC REVIEW — the mind-side arc (2026-07-09)

An adversarial synthesis of six independent hostile audits of the ~2-day / ~50-commit mind-side
arc, at committed `HEAD = d17cbf1`. Read this as an outside referee's assessment of your own
program. It does not flatter. Where the arc is strong it says so with evidence; where it is weak it
says so without hedging. Every factual claim carries a `file:line` or `sha`, and the ten load-bearing
citations below were re-verified against disk by the synthesizer (not taken from any audit's word or
any commit message) per the standing integrity scar.

Scope note: the audits reviewed the **committed** state only. The working tree registry reads 143
nodes (a live workflow mid-flight); the committed registry reads 137. This review is of the 137-node
committed state. Audit A6 returned null (five audits, not six, carry weight).

---

## 1. WHAT GENUINELY HOLDS

Only what survived hostile audit is listed. This section is deliberately short.

**1.1 The Lean kernel is machine-checkable-clean — this is the strongest asset in the arc.**
`generated/registry.yaml` (HEAD) reads `node_count: 137`; every node carries `sorry: false`; the
axiom bases are `135` on the blessed three `{propext, Classical.choice, Quot.sound}`, `2` on the
cleaner subset `{propext, Quot.sound}`, and exactly `1` node is declared `assumed` (the K_BKT
input). No `axiom`, no `native_decide`, no `admit` in the growth/binding Lean. A1 verified the
committed registry titles reproduce the Lean `NodeMeta` records verbatim — it is a generated
reflection, not a hand-edited claim. The three theorems singled out for the growth commit hold at
their stated tiers: `localSpawnEnergy_ge` (`Growth.lean:112`) proves a **global** argmin over all
`x ∈ ℝ` (over-delivers vs the asked local min) and is tied to `Complex.arg` = the engine's
`atan2(Σsin, Σcos)` consensus; `differentiation_separates` (`Growth.lean:233`) is a genuine Lean
proof of strict positive-phase separation using `Complex.sin_arg`/`Complex.arg_nonneg_iff`, and it is
flagged **2-site-minimal** in the file header, node title, doc, and commit body. This substrate is
real and rare. (One MINOR defect, §4.4.)

**1.2 The cancellation theorem (W1) is genuinely DERIVED and correct.** For
`H = −Σ A_ij cos(θ_i − θ_j)`, the synthesizer re-derived `∂H/∂θ_i = Σ_j (A_ij + A_ji) sin(θ_i − θ_j)`
by hand — the antisymmetric part `(A_ij − A_ji)/2` cancels identically. This matches
`docs/LIVING_MIND_ARCHITECTURE_2026-07-06.md:2209-2241` and `ROUTING_SCOUT_FASTWEIGHT_2026-07-06.md
§1.3`. It is a legitimate structural constraint: a directed association cannot **act** through a
cosine energy. Its scope is stated **honestly** in the body ("kills routing *in the energy*, not
passive read"; `CANDIDATE_SLATE:319`). All five audits checked this citation independently for
fabrication (the standing scar target) and all five found it faithful. **No fabrication was found
anywhere in the arc by any audit.**

**1.3 The honest NEGATIVE space is the arc's most credible product.** These are real, well-controlled
nulls, honestly labeled:
- **W2 / DG-FAILS** (the open separation wall): `dg_key_encoder_results.json` — LEARNED-family acc
  `0.109` < chance `0.125`, d′ ≈ `0.90–1.16` against an id-ceiling of `1.000`. The routing-separation
  wall is genuinely open, not spun as anything else.
- **grown-encoder = PARTIAL** (`ef9a11d`, `grown_encoder_results.json`): `trained_routes=True`,
  `anti_lookup_gap=0.766`, but `generalizes=False`, unseen×unseen cell acc `0.136` ≈ floor. The wall
  is correctly named INVARIANCE-GENERALIZATION, not learnability.
- **READOUT-LEARNED-LINEAR-CEILING** (`78863ea`, `readout_candidates_results.json`): at gap0 all three
  forced/physical candidates sit at `0.487` (chance/floor `0.508`, indistinguishable from the shuffle
  null), while learned-linear reaches ceiling `0.979`, Δ_nl `0.000`; gap2 → UNRESOLVED-INFO-ABSENT.
  A clean null on "is the readout physically forced." (But see §3.2 on how this is *framed*.)

**1.4 The disclosed corrections are honest and complete.** The n=8 "emergent 0.125 below chance /
coherent gauge twist" misreading was retracted in a dedicated, labeled CORRECTION at
`READOUT_DIAGNOSIS_2026-07-08.md:53-57` (§1.3) — it names the artifact (`0.125 = 1/8`, `ho_blocks=8`)
and explicitly withdraws the gauge-twist story with it. The superseded `0.825/0.70` baseline numbers
were disclosed as pre-`043ad39` comment values. This is exactly the integrity behavior the scar
demands, and it held.

**1.5 Two automated hard gates fired and changed outcomes** (this is load-bearing for §5, not §1's
science): the anti-PPL pre-cert caught the cos-overlap ruler failing its own positive control at
verdict scale (planted `0.400 < 0.60`) and blocked scoring; the rolling-EP informativeness gate
`(means["bptt"] − chance) >= 0.35` held the verdict at UNRESOLVED and is **byte-identical** between
the frozen rig `e9b33aa` and the freeze `043ad39` (`rolling_ep.py`, ~line 667/671) — the amendment
did not weaken it.

That is the whole list. Note what is **not** on it: no positive capacity result, no derived readout,
no routing/separation result above chance, no sharp value cert. The arc's genuine output is a clean
kernel of Kuramoto-energy facts, one correct structural no-go theorem, and a well-mapped negative
space.

---

## 2. THE BIGGEST RISK — the single claim most likely to be WRONG

**`GROWTH-HELPS-BUT-DOF-ONLY` (commit `31d108c`) — specifically the "PLACEMENT IS IRRELEVANT /
B−C = 0.000 exactly / neurogenesis-placement buys nothing" half — is the claim most likely wrong,
and it is contradicted by the rig's own retained diagnostic.**

This matters more than any other single claim because it is billed as *"the FIRST positive capacity
result of the whole mind-side arc."* It is the arc's only positive mind-side capacity token. If it
falls, the positive column is empty.

The scored ruler is `eigvec_recovery_pair`, quantized at `1/16 = 0.0625` per site. On that ruler the
per-seed placement margins are `dH_B (collision) = {0.0625, 0.125, 0.1875}` and
`dH_C (uniform) = {0.125, 0.125, 0.1875}`. The headline `B − C = 0.000` is a **median coincidence**:
at seed 101 uniform C actually **beats** collision B by a full quantum (`dH_B=0.0625 < dH_C=0.125`).
The rig's own retained finer diagnostic — `cos_overlap_dH_{B,C}_reported` — shows collision beating
uniform in **all three seeds**: `B − C = +0.00447, +0.00179, +0.00685`. So the finer instrument shows
a small but **consistent** placement signal in the direction the coarse ruler reports as zero. The
DOF-ONLY conclusion ("placement buys nothing detectable") is therefore not supported; the honest token
is "placement effect is below the eigvec ruler's resolution — UNRESOLVED, not NULL."

Why this is *fragile*, not merely mislabeled: **every margin in this rig equals exactly one eigvec
quantum** — `MARGIN_WALL = MARGIN_PLACE = GEN_GAP_TOL = 0.0625` (`growth_differentiation.py:123-125`).
The "growth helps" half clears the wall by 1–2 quanta at the median on a ruler whose resolution *is*
one quantum; seed 101 clears the wall by exactly one quantum and **fails** the generalization test
(its `gen_gap = 0.125 > 0.0625`). A result in which the effect size, the detection threshold, and the
ruler resolution are all the same number is the textbook shape of a coarse-ruler artifact — the
program's own most-repeated failure mode (METRIC SCALE-SENSITIVITY, bitten four times prior). Re-run on
a continuous separation metric or with more seeds, this token could collapse to "placement helps after
all" or "growth signal within noise." **The arc's single flagship positive is its most fragile claim.**

Three audits converge here from three angles: A2 (the DOF-ONLY conclusion is UNSUPPORTED — the
cos-overlap sub-quantum signal), A3 (the ruler *swap* that birthed the token, §5), and A4 (the
goalpost move that let it pass, §4.3).

---

## 3. WHAT A HOSTILE EXPERT ATTACKS FIRST

**3.1 The apparatus is self-refereed, and the one time a gate genuinely fired, the response was to
change the instrument until it passed.** Across the arc there are 21 "referee" mentions in commit
subjects; every one is `PASS`, `ACCEPT`, `ACCEPT-WITH-DISCLOSURE`, `ACCEPT-WITH-REVISION`,
`APPROVED`, `READY-TO-BUILD`, or "punches" (revisions requested, then fixed by the same author).
**Zero referees returned a FATAL kill in ~50 commits.** The `kill/reject/retract` strings in the log
are the *science* being killed (the dressed-MS bet, the CARRY), never a *rig* being killed by its
referee. The orchestrator writes the prereg, runs the rig, interprets the abort, authors the "referee
PASS" commit, and freezes the token; referee transcripts and abort logs are never committed. An
external reviewer calls this a narrator, not a referee. The sharpest instance: when the anti-PPL
pre-cert correctly aborted the cos-overlap ruler at verdict scale, the recovery was to **swap** to a
different (eigvec) ruler and recalibrate the margins (`74746eb`) — and that swap, unrefereed by any
committed transcript, converted a can't-score abort into the arc's first positive token. This is a
garden-of-forking-paths surface, and it is the first thing a hostile expert names — before any single
number.

**3.2 "Three walls, W3 CLOSED" reframes a refutation of the north-star as a win** (A5). The strategic
story says the readout wall W3 is "CLOSED by the learned-linear token." But the token literally reads
(`78863ea` commit body): *"There is NO physically-forced readout. The mouth must be LEARNED, not
derived."* The program's north-star — recorded in the arc itself as *"the mind speaks by a law"* vs
*"we engineered a mouth"* — is **refuted** by that result, not confirmed. Calling a concession
("we cannot derive the readout; we must fit it") a "closure" ("W3 is closed") is the most seductive
move in the strategic narrative. A hostile expert reads the taxonomy and notes it does not partition
either: RESONANCE-FAILS / GAUGE-FAILS are explicitly unowned residue folded under W1 "by topic though
the theorem is silent on them" (A5, ledger:211-215).

**3.3 Coarse rulers manufacture positive-sounding tokens out of instrument floors.** MULTIBAND
(`f2b1da0`) fires `BANDS-EQUIVALENT-TO-SITES` with `knee_MB = knee_SB = 1.0`, `ratio = 1.00`, both
"interior" — but both knees are pinned at the **grid floor** (`knee = 1`, `alpha_knee = 0.0023`,
near-nonfunctional memory: recover 1 pattern at P=1, cliff after). The interior guard `0 < knee < 64`
passes `knee = 1`, so a *both-arms-at-the-floor coincidence* reads as an *equivalence*. The
adjudicator's own docstring (per A2) flags both-knee=1 as BLIND → UNRESOLVED. A hostile expert asks
why "equivalent" was reported instead of "both at floor, can't tell."

---

## 4. REQUIRED RETRACTIONS + DOWN-TIERS

Ordered by severity. Each names the token/commit and the exact change.

**4.1 DOWN-TIER — helicity `JUMP-CONVERGES-TO-2/π` → `JUMP-CONSISTENT-WITH-2/π`** (SERIOUS).
Commit `ef9a11d`, token string. `helicity_v4_results.json`: point estimate `g_inf = 0.5044`
(≈ 1/2), target `2/π = 0.6366`; `c_fit = −0.99999…` (pinned at the −1 bound); `η(β_c) = 0.2726` vs
`0.25`. Only CI-inclusion survives (2/π sits inside a wide CI whose lower half also contains 1/2).
The word "CONVERGES" contradicts the commit's own gloss ("a CONSISTENT-WITH reading, not a sharp
pin"). Change the token string and any doc that says "converges." A2, A4, and the audit author's own
labeling all agree here — this is the most consensual down-tier in the arc. (Commit *prose* is honest;
the *token name* is the defect.)

**4.2 DOWN-TIER — `GROWTH-HELPS-BUT-DOF-ONLY`, the DOF-ONLY half** (SERIOUS). Commit `31d108c`.
Change "PLACEMENT IS IRRELEVANT … neurogenesis-placement buys nothing detectable" →
"placement effect is below the eigvec ruler's resolution; the finer cos-overlap diagnostic shows a
small consistent placement signal (B−C = +0.0045/+0.0018/+0.0068, 3/3 seeds) — **UNRESOLVED**, not
NULL." (See §2. The "growth helps" half should also be tiered as coarse-ruler-marginal, not clean.)

**4.3 DISCLOSE — `GEN_GAP_TOL` was loosened `0.04 → 0.0625`, undisclosed, under a "higher bar"
framing** (SERIOUS-disclosure). Commit `74746eb`. Verified: `growth_differentiation.py:120` at
`4835135` reads `GEN_GAP_TOL = 0.04`; at `74746eb:125` it reads `0.0625`. `GEN_GAP_TOL` is an **upper
bound** the generalization gap must stay under (`gap_ok = (gen_gap <= GEN_GAP_TOL)`,
`growth_differentiation.py:773`), so raising it is a **loosening**. The commit lists only
`MARGIN_WALL (0.03→0.0625)` and `MARGIN_PLACE (0.02→0.0625)` as changed, calls the recalibration
*"a higher bar, not a lowered one"* and says *"Everything else identical"* — both false for
`GEN_GAP_TOL`. The median `gen_gap = 0.0625` passes only under the new tolerance (fails under 0.04);
seed 101's `0.125` fails individually. Defensible on quantum grounds (a tolerance finer than the ruler
is meaningless), but the framing must be corrected and the change disclosed. This is a real goalpost
move under a "we raised the bar" banner. (A4's new catch.)

**4.4 FIX — phantom theorem name in `Growth.lean` header** (MINOR/COSMETIC). `Growth.lean:38` names a
third leg-(b) theorem `kuramoto_prune_grad_free` under "Consequences, all proved" — **no such theorem
or `NodeMeta` exists**; the actual nodes are `kuramoto_prune_energy` (`:187`) and
`kuramoto_prune_free` (`:208`). The Lean is *weaker* than its own docstring prose (the safe direction),
and the commit body + companion doc are honest about only two prune nodes. Remove or correct the name.
Not a false certification; a stale prose over-reach. (A1's one durable crack.)

**4.5 DOWN-TIER — MULTIBAND `BANDS-EQUIVALENT-TO-SITES` → UNRESOLVED-BOTH-AT-FLOOR** (MINOR). Commit
`f2b1da0`. Both arms pin at the knee-grid floor (`knee=1`, `alpha_knee=0.0023`); the interior guard
passes a floor value. Report the honest "both at floor, cannot distinguish" rather than an equivalence.
(A2. See §6 for the A2↔A3 tension on this token.)

**4.6 MINOR — de-stack the "FIRST … of the arc" superlatives.** `017a9e8` calls binding "the FIRST
positive-direction signal of the arc" (AMBIGUOUS); `31d108c` calls growth "the FIRST positive capacity
result of the whole mind-side arc." Both cannot be the first positive. Scope each precisely
("first positive-direction *binding* signal", "first *capacity* token to fire positive") or drop one.
(A4.)

Nothing in the arc requires a full RETRACT-to-zero: no result was fabricated, and no null was flipped
to a false positive. The corrections above are down-tiers and disclosures, not withdrawals.

---

## 5. IS THE DISCIPLINE LOAD-BEARING OR THEATER?

**Verdict: the automated hard gates are load-bearing; the referee-persona is theater; and the
dangerous seam is the recovery move after an abort, which is neither gated nor refereed.** The
discipline is *partially* load-bearing — not pure theater, but not the fully-independent machine it
presents itself as.

**Count of referee outcomes:** 21 referee mentions, 0 FATAL kills, 100% PASS/ACCEPT/ACCEPT-with-fixes
(§3.1). A referee that has never once killed a rig in ~50 commits carries no demonstrated power to
kill. That layer is theater.

**A case where the machine genuinely changed an outcome:** the anti-PPL pre-cert on the cos-overlap
ruler. At verdict scale the ruler failed its *own* positive control (planted separation `0.400 < 0.60`
threshold), the pre-cert fired, and scoring on that instrument was **blocked** — a demonstrably-blind
ruler was refused (`74746eb` documents "the abort"). Independently, the rolling-EP informativeness gate
held Q1 at UNRESOLVED with the gate byte-identical across the freeze (§1.5) — the vehicle-fix *declined
to force a pass*. These are automated, threshold-based, and they bit. That is real discipline.

**A case where it could be (and was) gamed:** the *same* pre-cert that correctly aborted the
cos-overlap ruler was followed by swapping the scored quantity to a different ruler
(`eigvec_recovery_pair`, static/settle-free) and recalibrating three margins — including the
undisclosed `GEN_GAP_TOL` loosening (§4.3) — after which the *first positive token of the arc* fired
(`31d108c`). The abort was auditable; the recovery was not. No referee transcript records what was
considered, and the "margins strictly WIDENED" framing hid that one of the three margins was loosened.
This is the concrete instantiation of the structural criticism: the machine can catch a blind
instrument and then, unrefereed, be steered to a passing one.

The honest summary: keep the automated gates (they work), and treat every *post-abort recovery* as the
highest-risk operation in the pipeline — because that is exactly where the one exploited hole lives.

---

## 6. THE HONEST STATE OF THE PROGRAM

**Is "close" the right word? No. "Honestly bounded" is.** After ~2 days and ~50 commits the mind-side
arc has: (a) zero robust positive capacity results — the single positive is coarse-ruler + goalpost-
loosened + contradicted by its own finer diagnostic (§2); (b) a readout that is *not* derivable and
must be learned, which **refutes** the "mind speaks by a law" north-star rather than closing a wall
(§3.2); (c) the routing/separation wall (W2) wide open at d′ ≈ 1.0 = chance (§1.3); (d) a value cert
(helicity 2/π) whose point estimate is 1/2 (§4.1). What genuinely exists is a clean machine-checked
kernel of Kuramoto-energy restatements (consensus = argmin; decoupled node = restriction; 2-site
separation), one correct no-go theorem (W1 cancellation), and a well-mapped, honestly-labeled negative
space. That is a real and creditable foundation — but it is a map of what does **not** yet work, not a
demonstration that the substrate computes mind.

**Where the audits agree, and where they diverge.** All five agree: **no fabrication**, the cancellation
citation is faithful, the n=8 correction is honest and complete. Three converge on the growth token as
the weak point (A2/A3/A4). Two converge on the helicity token name (A2/A4, plus the author). The one
real divergence to surface rather than average: **A1 vs A4** in tone. A1 (scoped to the Lean kernel)
concludes "PASS, nothing needs RETRACT or DOWN-TIER"; A4 (scoped to the empirical tokens/goalposts)
finds two SERIOUS overstatements. These do not contradict — they describe **two different reliability
regimes**. The machine-checked substrate is genuinely clean; the empirical adjudication layer is where
every overclaim lives. A reader who takes A1's "PASS" as the verdict on the *program* is misled: the
kernel proves Kuramoto facts, not mind. A smaller divergence: A3 counts MULTIBAND as a clean
double-null (the discipline held — the reported-only sign-law BANDS-HURT did not override the empirical
token), while A2 counts it as a coarse-ruler failure (both knees at floor → should be UNRESOLVED). Both
are right about different layers: the *discipline* held (no smuggling) **and** the *token* overreaches
(§4.5).

**What would falsify the whole edifice.** The central bet is that a critical coupled-oscillator lattice
can implement mind-like computation — memory, routing, generation. The arc's own results are the
falsification-in-progress: routing cancels in the energy (W1), separation fails (W2, d′≈1.0), the
readout is not forced (W3 negative), depth is neutral, bands ≡ sites (at floor), growth buys only DOF
(and marginally). The edifice is falsified if the next capacity axis also returns null or coarse-ruler,
because then the specified substrate demonstrably does not support the claimed computation. Concretely:
**the program is falsified for this architecture if no routing/separation result ever reaches d′
clearly > 1, generalizes to unseen×unseen, and survives a ruler finer than its own margins.** Nothing in
the arc has cleared that bar.

**The single highest-value next action.** Stop minting positive tokens on rulers quantized at the
margin scale. Re-run GROWTH-vs-WALL with (a) a *continuous* separation metric (not eigvec-quantized),
(b) ≥ 10 seeds, (c) the pre-registered `GEN_GAP_TOL = 0.04`, and (d) a committed referee transcript from
an agent empowered to return FATAL. If growth-helps survives that, it is the arc's first real positive;
if not, the positive column is honestly empty and the arc should say so. The cheapest structural fix,
runnable in parallel: **commit the referee transcripts and every abort log**, so the post-abort recovery
move — the one place the discipline was exploited — becomes visible in the record instead of only its
successful endpoint. And if the goal is to move the thesis rather than harden one token, attack W2 (the
open separation wall) directly: it is the load-bearing gate for the entire living-mind claim, and it is
currently sitting at chance.

---

*Verified against disk before writing (integrity scar): the W1 cancellation algebra
(`LIVING_MIND_ARCHITECTURE_2026-07-06.md:2209-2241`, re-derived by hand); the phantom theorem
(`Growth.lean:38` vs the real `:187`/`:208`); the growth token per-seed data and cos-overlap diagnostic
(`31d108c:growth_differentiation_results.json`); the `GEN_GAP_TOL` change (`4835135` vs `74746eb`,
`growth_differentiation.py:120/125`); the rolling-EP gate byte-identity (`e9b33aa` vs `043ad39`,
`rolling_ep.py`); the helicity fit values (`ef9a11d:helicity_v4_results.json`); the readout ceiling
(`78863ea:readout_candidates_results.json`); the kernel counts and axiom bases
(`HEAD:generated/registry.yaml`); the referee-outcome census (`git log`); and the n=8 correction
(`READOUT_DIAGNOSIS_2026-07-08.md:53-57`).*
