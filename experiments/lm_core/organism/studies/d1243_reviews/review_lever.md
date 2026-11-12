# Independent review: the key-write lever (DESIGN 11.233 preregistration, 11.237 read)

Reviewer: worker `review_lever`, 2026-11-11. Read-only. No organism, replay or simulation was run. Nothing under
`foundation-runs/d1235` was opened or listed. Literature not searched.

Abbreviations. "D" = `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/nursery_gate_v0/v15/DESIGN.md`.
"ST" = `/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/studies`.
"R33" = `/Users/parzival/workspace/foundation-runs/d1233`. "R15" = `/Users/parzival/workspace/foundation-runs/d1215`.
My scratch scripts and their outputs are in `/Users/parzival/workspace/foundation-runs/workers_2026-11-11/review_lever/`.
Each ran in under a minute on saved JSON/NPZ files.

## 0. Verdict in brief

- Every number in 11.237 that I checked matches the judge's output, and I recomputed the judge's output from the
  saved law, wear and key-step files myself. It reproduces to the printed digit (section 1).
- Every line was scored as preregistered. The judge was committed 17 s before the run started and has not changed.
  No run was dropped. Three small departures from the preregistration text are listed in section 2. None changes a
  verdict.
- On WEAR and ACCEPT, the controls and the side data rule out the trivial readings (section 3). Keys are still
  learned, by the trace. The accept-nothing searches end as familiar acceptances, not as hidden births. The bar and
  the maturity count are unchanged. The effect is large: a rate of 0.0003 of the law's at most on any lever home,
  against 0.6 to 1.9 as built.
- 11.237 slightly over-reads in two places. Its title says "learning is not lost", but the lines can only see losses
  of at least 0.08 / 0.03 / 0.03. And the link "wear causes the accept-nothing searches" is supported by 11.229 more
  than by these runs. 11.237 under-reads three things: the lever's +0.034 at 96 comes entirely from seed 106; the
  lever runs are much tighter late (sd 0.0065 against 0.021 at 256); and the lever gives a direct measure of the
  first-term coefficient of the wear law, about 1.27, not the fitted 1.01 (section 4).
- **The early floor (section 5, MEASURED from saved counters).** In the first stretch (to 24 per combination) the
  accept-nothing count is the same in both arms. About a third of it comes from recruitment (sibling) searches that
  find nothing; these are driven by target failures. The other two thirds are main-path misses, 7.7 a run under the
  lever and 8.1 as built. From the second stretch on the arms split: 2.5 against 6.1 main-path misses a run to 48
  (p ≈ 0.001), and 3.0 against 36.1 to 96. So the as-built "floor" through 96 that 11.233 called unexplained was
  already mostly wear from the second stretch. 11.237 dates the onset of wear "from about 96"; it is earlier. Under
  the lever, about 60% of the late residual comes from recruitment searches. The young-key hypothesis fits the
  main-path part but cannot be tested from the saved files: the training trace does not record acceptance.
- A confirmation design follows in section 6. It has fresh seeds at 32 back with both arms paired by seed, the lever
  at 64 back paired with the existing C64f runs, fresh K = 32 runs with both arms, and the Gate on development and
  fresh seeds. About 230 core-hours, roughly 31 h wall on 8 workers. A lean variant costs about 190 core-hours and
  about 25 h. The section gives the lines, thresholds, controls and the "do not adopt" outcomes.

## 1. Every number in 11.237 against the judge output

Sources: `R33/judge_lines.txt`, `R33/judge_lines.json` (all seven lines true), `R33/run_1233.log`, `R33/guard.txt`,
and my recomputation `review_lever/recheck.py` → `recheck_out.txt` (it reads `R33/runs/*.law.json`,
`R15/runs_ks/*.law.json`, `R33/wear/W_*.json` and `d1225/W_HZ32_*_t3.json` directly).

| 11.237 statement (D line) | judge / log / recompute | match |
|---|---|---|
| guard held 23:32:19; batch 8 runs done 15:57–16:28; "11.233 done" 16:50:42; ~17 h (27471–27477) | run_1233.log | yes (23:32:19 → 16:28:53 = 16.9 h) |
| K-C3 counts 8,448 / 8,721 / 9,224 / 10,463 / 9,542 / 8,468; 0 at writes, 0 outside (27483–27485) | judge_lines.txt lines 4–9 | yes |
| WEAR table: homes 16,16,16 / 15,14,14; hearings 8,272–33,923 and 8,283–25,310; clean 1.0000 (0.9999); rate +0.000 (27505–27506) | judge WEAR block | yes |
| as built: 0.8667 (0.7804), 0.8516 (0.7910); 0.8719 (0.8204), 0.8519 (0.7953); rates +1.001, +1.092, +0.896, +0.973; ranges 7,313–24,451 and 7,625–21,223 (27507–27508) | judge WEAR block | yes |
| ACCEPT table, all 70 cells (27519–27528) | judge ACCEPT block; recomputed | yes |
| accuracy table (27537–27544) and means 0.881/0.847, 0.989/0.975, 0.995/0.985 (27547) | judge LEARN block; recomputed 0.8806/0.8469, 0.9887/0.9753, 0.9952/0.9852 | yes |
| "about 1.1, 1.6 and 0.8 standard errors" (27548) | 1.06, 1.61, 0.81 | yes |
| sample sd at 96: 0.076 lever, 0.095 as built (27549) | 0.0762, 0.0948 | yes |
| HORIZON 0.998 / 0.996, least 0.992 (27494, 27550–27551) | judge HORIZON | yes |
| described table: slots, births, certified share, searches, tuning runs, writes (27557–27566) | judge "Described" block | yes |
| "between 18,416 and 32,337 searches end with neither" (27569) | searches minus tuning runs on the four HZ32 runs; equals the summed no_accept (32,337 on HZ32_105_t4) | yes |
| certified-share means 0.877 / 0.708, four matched pairs (27570–27573) | recomputed | yes |
| slots 69–88; one as-built run at 63 (27587–27589) | judge | yes |

No number in 11.237 disagrees with the judge's output or with my recomputation.

## 2. Was every line scored exactly as preregistered?

Preregistration: D 26926–27092 (lines at 27028–27038). Judge: `ST/d1233_keylever/judge_1233.py`. The judge is
byte-identical to the copy in snapshot `run-d8bfa76f1`. It was committed in d8bfa76f1 at 22:37:14; the driver
started at 22:37:31 (`git log`; `run_1233.log` line 1). The file has not changed since.

| line | prereg (D) | judge code | verdict on fidelity |
|---|---|---|---|
| WEAR | 27030–27031 | 81–84, 139–155: filler homes, n_eff ≥ 2000, median (r − 1.01/n)/n ≤ 0.25·2.572e-5, ≥ 5 of 6 | exact |
| ACCEPT | 27032 | 75–78, 156–167: stretch 384→512, ≤ 0.02, ≥ 5 of 6 | exact |
| LEARN | 27033–27034 | 168–181: 6 lever vs 10 as built (L32 t0–2, HZ32 t3, t4) at 96/160/256, tolerances 0.08/0.03/0.03 | exact |
| HORIZON | 27035 | 182–190 | exact |
| VALID | 27036 | 192–195 (`judge_1214.valid`: slots ≤ 120, nulls ≤ 0.35, contexts and fillers ≥ 0.95; `ST/d1213_law/judge_1214.py` 67–71) | exact |
| H-BOUND | 27036 | 196–204 | exact |
| PHYSICS | 27037 | 205–211 (`judge_c6s.py` exit status) | exact |
| guard | 27000–27005 | 54–72; guard.txt: 0.701 ≥ 0.517, 0.664 ≥ 0.408 | exact |

No run was dropped: all six lever runs and all ten as-built runs enter LEARN. Nothing was re-metricked.

Departures from the preregistration text (none changes a verdict):

1. **K-C2 tests less than 11.233 says it tests.** D 26993–26994 lists "the tuning window writes the same key under
   both". `check_write_keys.py` checks only A–E: one write, key rows untouched, mouth and own couplings equal, nothing
   outside the home (`ST/d1233_keylever/check_write_keys.py` 1–11, 58–64). It never calls `_tune`. The clause still
   holds by code reading. `write_keys` is read only at `organism.py` 4026 (and stored at 1750–1752), and `_tune`
   does not read it. But the control as run did not test it. 11.237 states K-C2 correctly (27481–27482), without
   the clause. 11.233 also says the couplings must be equal "to rounding"; the script checks bit for bit, which is
   stricter.
2. **K-C3 is weaker as evidence than its place in the list suggests.** By K-C2 the write cannot touch the sensory
   block, so "0 at a learning write" only confirms that the switch is live in the pickled organism. "Tuning-window
   changes > 0" is satisfied trivially: on KL32_105_t3 it is 8,448, one per presentation
   (`R33/ks/KL32_105_t3.keystep.log`). "0 outside both" is measured in a pass after P 512, where births almost never
   happen. `_split_search` does copy keys outside both methods (`organism.py` 3528, 3558–3565), but `split_inherit` is
   false in this arm and no `context_splits` counter appears. K-C3 is a correct switch check. It is not independent
   evidence about where wear comes from.
3. **One LEARN tolerance was widened before the run** (0.02 → 0.03 at 256), after the author had seen as-built
   numbers. This is disclosed at D 27046–27048. I recomputed the pooled within-seed sd that the tolerances rest on:
   0.0619 / 0.0162 / 0.0241 against 0.062 / 0.016 / 0.024 as written.

## 3. Do the controls rule out the trivial readings?

| trivial reading | evidence (saved files) | verdict |
|---|---|---|
| The lever stops key learning altogether, so nothing can wear. | K-C3 counts thousands of key changes at tuning windows. Births still happen: 138–172 against 122–182 as built (judge "Described"). Young target keys converge: clean 0.989–0.999 at 59–1,016 hearings; contexts 0.9993 (recheck_out.txt). Lever filler keys follow r·n ≈ constant, which is the running-mean term. | **Ruled out (MEASURED).** Keys are learned by the trace alone. |
| The tuning window does the work instead (more hearings, more cleaning). | Under the lever more searches are accepted, so filler homes get more hearings (max 33,923 against 24,451 on seed 105). But as built, more hearings would mean more wear (r ∝ n); and 1.27/8,000 against 1.27/7,000 is a negligible difference. | **Ruled out.** The extra hearings follow from the lever; they do not explain it. |
| Accept-nothing searches disappear for some unrelated reason, e.g. they turn into births or duplicates. | After 24 the lever's main-path novelty races produce no novelty births (born_novelty = 0 after the first stretch on all 16 runs). Late stretches show `familiar` ≈ presentations (e.g. 67,584–67,589 of 67,584) and slots within the as-built range (floor_out.txt). | **Ruled out (MEASURED).** The searches are accepted as familiar, by their own home. |
| The lever changes the bar or the maturity count. | `acceptance_bar` depends only on n_eff from `key_weight` (`filing.py` 175–198). The write never changes `key_weight` (11.227, D 26310–26311), and the bar constants (`filing.py` 77–79) are untouched. | **Ruled out by code.** |
| Accept-nothing falls because of something the write's key part does other than wear. | The intervention removes the write's key part, which is upstream of both wear and accept-nothing. Mediation through key match (r) rests on 11.229: own-memory misses sit a few hundredths below the bar, and part P's per-cue prediction from saved key match correlates 0.997 with the measured rate (D 26493–26503). The lever runs add no mediation test of their own. | **Not ruled out by these runs; well supported by 11.229 (DERIVED).** |
| The post-training state still hides accept-nothing searches. | In the six lever key-step passes after P 512 (6 × 8,448 presentations, replay stream [seed, 1225, 1]), one search accepted nothing, on a target cue; fillers had 0 of 47,616 (pass_noaccept_out.txt, from `R33/ks/*.hooked.npz`). As built, 11.229 counted 2,873 and 1,947 in the same kind of pass. | **MEASURED, consistent with ACCEPT.** |

One thing the controls do not cover. The lever also changes how many writes the mouth and answer couplings get late
in life: about 270k writes against about 240k as built. LEARN and HORIZON therefore measure the lever's total
effect, not a key-only effect. That is the right estimand for adoption, but 11.237's "nothing else changed"
(27598–27599) is true only of the code.

## 4. What 11.237 over-reads and under-reads

**Over-reads (mild)**

- The title "learning is not lost" (27469) is stronger than the body. The body is correct: "no loss of learning of
  the sizes named" (27606). The lines cannot see a loss below 0.08 at 96 or 0.03 at 160/256. At 96 the per-seed
  spread is large.
- "the wear is the cause of the accept-nothing searches at the horizon" (27600–27602) is a two-link claim. Link 1
  (write key part → wear) is MEASURED by intervention. Link 2 (wear → accept-nothing) is DERIVED: it combines the
  intervention with 11.229's passive mediation evidence. 11.237 says the second half "rests on these six runs against
  four", but the mechanism evidence really comes from 11.229. It is a fair reading, not a demonstrated mediation.
- "The least clean lever key, 0.9999, is what the law's first term alone gives ... (1.01 / 8,272)" (27510). The
  digits agree, but the coefficient does not (next bullet).

**Under-reads**

- **The first-term coefficient (MEASURED).** On lever filler homes the median of r·n is 1.257, 1.294, 1.249,
  1.271, 1.267 and 1.290 on the six organisms (range of single homes 0.96–1.81; recheck_out.txt). With no write,
  r = a/N exactly (`KeyWear.wearPower_no_write`), so a ≈ 1.27. That is about 25% above the wear law's fitted
  A = 1.01, and consistent with 11.230's measured window off-cue share 1.186 (D 26608). The lever runs are the
  cleanest measurement of a so far. The WEAR verdict is unaffected: the residual is ~0.26/n², under 2e-4 of ρ.
- **The per-seed split of LEARN.** At 96, seed 105 has the lever below as built (0.902 against 0.915). Seed 106 has
  it well above (0.859 against 0.779). The pooled +0.034 is entirely seed 106. At 160 and 256 the lever is at or
  above as built on both seeds (105: +0.003 / +0.003; 106: +0.024 / +0.018).
- **The late spread.** Lever within-seed sd is 0.0067 at 160 and 0.0065 at 256, against 0.0154 and 0.0210 as built
  (spread_out.txt). No lever run dips late; as built, HZ32_106_t3 falls to 0.927 at 256. This is described, n = 1;
  the late dip might be wear-linked.
- **Early learning.** At 48 the lever's mean is +0.072 over as built (0.554 against 0.482; within-seed sd 0.088, so
  about 1.6 SE). This is driven by seed 106 again: same-seed pairs at 48 are +0.013, −0.076, +0.125, +0.174. At 16
  back the guard runs sit at 0.701 and 0.664 against as-built path means of 0.677 and 0.544. Suggestive only.
  11.233 expected nothing before 160; this neither confirms nor refutes that.
- **No behavioural benefit at this horizon.** As built still holds 0.984–0.997 at 384/512 while 15–29% of its
  searches write nothing. So at 32 back to 512 the lever's measured benefit is mechanistic (no wear, no lost
  writes), not an accuracy gain. 11.237 says it "does not say the lever helps accuracy", which is correct. The case
  for adoption rests on extrapolating to continuous operation, which is an inference.
- **The timing of the as-built rise** (see section 5): it starts in the second stretch, not "from about 96"
  (27594).

## 5. The early accept-nothing floor: a passive decomposition

**What the saved files allow.** Each checkpoint in `*.law.json` stores the organism's counters. `no_accept` is
incremented only in `_finish_search` (`organism.py` 3612–3620). Two kinds of search reach it in this arm:

- the main search (`_race_decided_search`, 2949–3002: the first race, then a novelty race if the winner is in use
  and fails its bar);
- the recruitment search after a sibling failure (`_recruit`, 3397–3426, called at 2205). It calls the same search
  with the parent excluded, and counts `recruit_none` exactly when it accepts nothing (`recruit_guard` is unset and
  `guard_unlit` never appears).

Hence main-path no-accepts = `no_accept` − `recruit_none`, exactly. As a check, extra searches (searches −
presentations) equal recruits_new + recruits_existing + recruit_none, for example 52 = 10 + 36 + 6.

The training trace cannot say which searches failed. Its fifth column is a constant 1 (`ST/d1213_law/run_probe.py`
line 75), and the final pickles cannot be rewound. So the per-search identity of early failures (young key? which
cue?) is **not recoverable passively**.

**Result (review_lever/floor.py, spread.py; MEASURED).** Counts per run, summed over 6 lever runs and 10 as-built
runs:

| stretch (per combination) | main path, lever (per run) | main path, as built (per run) | conditional binomial p | recruitment path, lever / as built (per run) |
|---|---|---|---|---|
| 0–24 | 46 (7.67) | 81 (8.10) | 0.78 | 29 (4.83) / 40 (4.00) |
| 24–48 | 15 (2.50) | 61 (6.10) | 0.0012 | 25 (4.17) / 37 (3.70) |
| 48–96 | 18 (3.00) | 361 (36.1) | < 1e-4 | 52 (8.67) / 74 (7.40) |

Lever, 256–512, summed over six runs: 64 no-accepts, of which 38 are recruitment and 26 main path.

**Reading.**

1. The first-stretch "floor" is the same in both arms. About a third of it (0.33–0.39) is recruitment searches that
   find nothing. They are driven by target failures in new contexts (sibling failures), so their rate per search
   falls as learning completes, in both arms. The other two thirds are main-path misses before all cues are well
   seated. The filler-key forecast cannot produce them: `forecast_lever.json` gives about 1e-6 for 0–24 in both
   conditions.
2. From 24–48 on, the as-built main path is already 2.4 times the lever's, and 12 times by 96. So the as-built
   share near 0.001 through 96 was not a constant floor. Once the recruitment third is removed, it is mostly early
   wear. At 48 a filler home has about 1,500 hearings, where ρn ≈ 0.04 already exceeds a/n ≈ 0.001 forty-fold. That
   matches the onset.
3. Under the lever the main path decays from 7.7 to about 3 a stretch and then to about 1 a stretch, while the
   stretches lengthen from 12.7k to 67.6k presentations. The recruitment path stays at a few per stretch. So the fall
   of the share from 0.001 to 0.0001 has three parts: (a) the main path decaying, consistent with a/n falling as
   homes age (the young-key hypothesis of 11.237 27591–27595); (b) recruitment failures thinning per search as
   targets are learned; (c) the denominators growing.
4. The young-key hypothesis is still plausible but untested. It fits 11.237's thought and one more fact: the mature
   bar jumps from 0.401 to 0.583 at 8 trace-hearings (`filing.py` 77–79), and at 8 hearings a ≈ 1.27 gives
   clean ≈ 0.93. The one accept-nothing in the lever's post-training passes was a target cue (pass_noaccept_out.txt),
   which is where young homes keep being born through recruitment. A direct test needs a read-only per-search record
   during training (accepted flag, cue, winner's n_eff, match − bar). This is proposed as an optional instrument in
   section 6.
5. The same early comparison at 16 back (the guard runs against L16) shows no split by 48
   (review_lever/guard16_out.txt), as expected: fillers there are heard about once a trial, so wear is smaller early.

## 6. The confirmation (approved in 11.242, D 27928–27931): a design

**Scope.** As approved: fresh seeds at 32 back, one other depth, the stage-2 world at K = 32, and the Gate. Arm as
built: FCXP0KS on its own cycle. Lever: FCXP0KS + `"write_keys": "none"`. The bridge result (11.235) is unread
here. If the bridge holds and the program moves to FCXP0KSE, the lever on cycle "exact" remains untested and must
be stated as such.

**Templates.** Use these drivers as templates:

- `ST/d1233_keylever/run_1233.sh`: `probe()` 28–39; the lever config at 44; the batch loop 71–74; passive and K-C3
  stages 81–102.
- `ST/d1235_bridge/run_1235.sh`: `kworld()` 38–48; `gate_cj()` 49–55; `gate()` 56–64; config assertions 72–80.
- `ST/d1215_k32/run_probe.py` + `race_k32.py` + `judge_pg.py` (unchanged).
- `ST/d1213_law/run_probe.py`.
- `R15/run_1215c.sh` `run64()` lines 32–39, for 64 back at P_c = 120 with checkpoints 48,96 and the certificate.

**Seeds.** Checked unused as run names in `foundation-runs` (d1235 excluded from the search) and absent from DESIGN
as seeds: 1501–1506 (32 back), 1701–1704 (K = 32), 1801–1808 (Gate fresh). For 64 back: 1301–1308. These seeds
have been read as built (C64f) but never run with the lever; the as-built side is reused for a seed-paired
comparison. The preregistration should repeat the unused-seed check.

### 6.1 What is run

| part | arm | world | seeds | paths | budget | checkpoints | outputs |
|---|---|---|---|---|---|---|---|
| A | as built and lever | 32 back (vocab, 8 contexts, 2 targets, 128 regs) | 1501–1506 | tag 0, same for both arms | 256 per combination | 24, 48, 96, 160 | law, trace, certificate, final pickle |
| B | lever only (as built = C64f, existing) | 64 back | 1301–1308 | tag 0 (as C64f) | 120 (P_c) | 48, 96 | same |
| C | as built and lever | K = 32 (traced probe + `race_k32.py`) | 1701–1704 | 0 | 512 | none | json, pg, probe, pickle |
| D | as built and lever | the Gate: life, controls (+ `similar`, described, if the smoke shows it costs under 10 min a seed) | 101–104 (lever only; as built reused from `R15/gate_ks`) and 1801–1808 (both arms) | — | — | — | Gate records + scores |

Why 64 back is the other depth:

- The as-built accept-nothing share already reaches 0.026–0.063 in the 96–120 stretch (depths_out.txt), so ACCEPT
  has teeth inside the budget.
- Accuracy at 120 is not at ceiling (C64f 0.672–0.969), so a loss or a gain can show.
- It is the depth of the stage-2 grant.
- The as-built side already exists on 8 seeds, so pairing by seed removes the seed spread (sd 0.109) without new
  as-built runs.

At 16 back, by contrast, the share is only 0.006–0.018 at 256 and accuracy is at 0.99 from 160 on, which gives a
weak test.

### 6.2 Controls (the driver stops at the first that fails; lines are not read if one fails)

- **L-C0, configurations.** As in the bridge's python assertion: every lever configuration (probe, K-world, Gate)
  equals its as-built twin plus exactly `write_keys: "none"`, and the as-built ones hold no `write_keys` key. The
  configuration file must be byte-identical to `R15/fcxp0ks_r128.json`.
- **L-C1, the default is the ladder's code.** `same_run.py`: S_old (run-4d4a32cce) = S_new (new snapshot), 4 back,
  6 per combination, bit for bit.
- **L-C1D, the same at depth.** S64_old = S64_new: 64 back, 2 per combination, as built. This is cheap and ties the
  reuse of C64f at the depth it is used.
- **L-C1L, the lever is the lever of 11.233.** S_lever_old (run-d8bfa76f1) = S_lever_new, bit for bit. The
  pacemaker code of 11.236 entered `organism.py` after 11.233.
- **L-C1b, the switch does something.** S_lever_new differs from S_new in the couplings.
- **L-C2, static.** `check_write_keys.py` on the new snapshot. Recommended addition, preregistered as a code change
  before the run: from a fresh pair, one `_tune` call on identical states gives the same key rows under both
  settings. That is the clause 11.233 listed but did not test.
- **L-C3, the switch is live in trained organisms.** `key_step.py` (16 per combination) on KL32_1501 and KL64_1301,
  with `replay.py plain` + `compare` on KL32_1501: 0 key changes at a learning write and 0 outside both. State
  plainly in the prereg that this is a switch check, not evidence about wear.
- **L-C4, the lines have teeth on fresh seeds.** As built, part A: median wear rate ≥ 0.5 of the law's on ≥ 5 of 6
  (as built on development seeds: 0.90–1.09), and accept-nothing share over 160–256 ≥ 0.01 on ≥ 5 of 6 (as built on
  development seeds: 0.034–0.077). If L-C4 fails, WEAR and ACCEPT in part A are reported as "not testable on these
  seeds", not as passes.
- **L-C5, records.** Every lever output records `write_keys: "none"` (run JSON `extra`; K-world JSON; Gate
  records). Every as-built output records none.
- **Launch guard (about 15 min).** The lever on the Gate, seeds 101–104, life + controls: R1–R5 pass 20 of 20, as
  as built does (`R15/gate_ks_score.txt`). If not, stop and report: the lever breaks a standing rung. This replaces
  11.233's 16-back guard, because learning at 32 back is already shown on development seeds.

### 6.3 Lines (fixed in a judge committed before the run; nothing judged on a part; no run dropped)

Tolerances come from as-built spreads that are already read (spread_out.txt):

- 32 back, pooled within-seed sd over both arms on development seeds: 0.071 at 96, 0.0131 at 160, 0.0175 at 256.
  For a seed-paired difference with one run per arm, the sd is √2 times that; over 6 seeds the SE is 0.041, 0.0076
  and 0.0101.
- 64 back, within-seed sd (C64d, dof 4): 0.0885 at 96 and 0.0460 at 120. Paired over 8 seeds the SE is 0.044 and
  0.023.

Every accuracy comparison below is a mean over seeds. **No line compares accuracy on a single seed**, so the
3-paths-per-seed rule is not triggered. Where one-seed comparisons are wanted, see 6.6.

| line | asked | justification |
|---|---|---|
| A-WEAR | lever: median (r − 1.01/n)/n ≤ 0.25·2.572e-5 on filler homes with ≥ 2,000 hearings, on ≥ 5 of 6 | 11.233's line unchanged (no re-metric). Development lever max per home 0.0003 of the law's |
| A-ACCEPT | lever: share over 160–256 ≤ 0.005 on ≥ 5 of 6 | development lever 0.0000–0.0001; as built 0.034–0.077; the line sits 7× below the as-built minimum |
| A-LEARN | mean over 6 seeds of (lever − as built) ≥ −0.08 at 96, ≥ −0.025 at 160, ≥ −0.025 at 256 | 2.0 / 3.3 / 2.5 SE. False-fail chance if nothing changes: about 2.6% / < 0.1% / 0.7%. The 96 tolerance sees only gross losses (power about 50% for a true −0.08) |
| A-VALID, A-H-BOUND, A-PHYSICS | as in 11.233, at 256, on every lever run | standing lines |
| B-WEAR | as A-WEAR, on ≥ 7 of 8 | |
| B-ACCEPT | lever: share over 96–120 ≤ 0.005 on ≥ 7 of 8 | C64f as built 0.026–0.051 on all 8 |
| B-LEARN | mean over 1301–1308 of (lever − C64f) ≥ −0.06 at 120 and ≥ −0.10 at 96 | 2.6 / 2.3 SE. The path sd rests on dof 4; if the true path sd at 120 were 0.08, the false-fail chance at −0.06 would rise to about 7%. Say so in the prereg |
| B-VALID, B-H-BOUND, B-PHYSICS | at 120 on every lever run | standing lines |
| C-PG | `judge_pg.py` unchanged holds on the lever's four (VALID, PG-OUT, PG-CAP on 4 of 4, PG-RACE on ≥ 3 of 4) | the 11.215 PG |
| C-OUT | every lever run's target ≥ 0.95, and lever mean ≥ as-built mean − 0.02 over the four seeds | as built at K = 32: 0.994–1.000 on 8 runs (1401–1404, 105–108). An absolute per-run line plus a pooled comparison, so no one-seed accuracy comparison |
| D-GATE-DEV | (the launch guard) 20 of 20 on 101–104 | standing result |
| D-GATE-FRESH | on 1801–1808 the lever passes R1–R5 on ≥ (as built's total − 2) of 40 rung-seeds, and R5 (revision) on ≥ (as built's R5 count − 1) seeds | A judgment call, not data-derived: FCXP0KS has no fresh-seed Gate data. R5 is singled out because revision is where a write's key part could matter |
| PHYSICS-ALL | `judge_c6s.py` passes on all lever runs of A, B, C and on the lever's Gate lives | as 11.235 |

**Described, no line.** Every curve. Paired differences at 24 and 48 (watch the early-learning hint of section 4).
Per-seed differences. Late within-run spread. Slots, births, certified share. r·n of lever keys (the coefficient a;
expected 1.1–1.5). PG race bound, memories per target, family price. The Gate's `similar` part (A_kept, S_after_S):
near-copy cues are where a contrastive key signal, which the lever removes, could matter. If its mean S_after_S
over 12 seeds falls more than 0.10 below as built, report it as a flag for a dedicated test.

**Expectations to write before the run (mine; the author should write his own).** WEAR and ACCEPT hold on all
lever runs. A-LEARN holds with mean differences inside ±0.05 at 96 and ±0.02 at 160/256. B-LEARN holds, leaning
positive, with no number. C-PG holds with targets ≥ 0.99; the race bound is no call. Gate: 20 of 20 on development
seeds; no call on fresh seeds.

### 6.4 What would mean "do not adopt"

| outcome | meaning |
|---|---|
| any control fails (L-C0 to L-C5) | a set-up fault; nothing is judged; repair and rerun |
| launch guard fails (any rung on 101–104) | **do not adopt.** The lever breaks a standing rung. Find out which rung (R5 first) |
| A-LEARN fails at 160 or 256, or B-LEARN fails at 120 | **do not adopt.** The lever costs late learning on fresh seeds or at 64 back |
| A-LEARN or B-LEARN fails only at 96 | **do not adopt as default without a ruling.** Learning is slower early but catches up. Report and decide |
| C-PG fails on the lever while it holds as built, or C-OUT fails | **do not adopt.** It breaks the stage-2 world. If both arms fail PG-RACE on these seeds, report "PG not informative here" and compare the race bounds |
| D-GATE-FRESH fails | **do not adopt** until the failing rung is understood |
| WEAR or ACCEPT fails with L-C4 holding | the mechanism does not generalize: another wear source exists at that seed or depth. **Do not adopt**; find the source first (11.233's own rule, D 27075–27076) |
| VALID, H-BOUND or PHYSICS fails on a lever run | **do not adopt** until understood |
| everything holds | the lever has earned the standing lines. Adoption, and whether a write mask counts as physics under 11.102, are Michael's rulings. Every stage-2 claim stays "earned as built"; the depth law's fit was made as built |

### 6.5 Cost on 8 workers

Timings come from logs:

- 32 back to 256: 9.35–9.6 h (`R15/run_1215s.log`; `elapsed_run` of L32). Lever runs +1–2%, since d1233 shows
  KL32 at 16.7–16.9 h against HZ32_t4 at 16.4–16.6 h to 512.
- 64 back to 120: 10.1–11.4 h (`R15/run_1215c.log`).
- K = 32 to 512 with `race_k32`: 3.06–3.25 h (`R15/run_pg.log`).
- Gate: life about 221 s and controls about 100 s a seed (`R15/gate_ks.log`), counted as 2 workers.
- Key-step pass: about 20 min at 32 back (`R33/ks/*.keystep.log`); about 40 min expected at 64 back.

Greedy schedule (review_lever/schedule.py):

| variant | runs | core-hours | wall on 8 workers |
|---|---|---|---|
| **Recommended**: A on 6 fresh seeds (12 runs), B 8 runs, C 4 seeds × 2 arms, D | 33 jobs | about 231 | about 31–32 h, including smokes, guard, K-C3 tail and judging |
| Lean: A on 4 fresh seeds (8 runs), rest the same | 29 jobs | about 192 | about 25–26 h. Cost: A-LEARN's SE rises to 0.050 / 0.0093 / 0.0124, which makes 96 too weak to keep as a line (make it described) |

Disk: under 1 GB. It waits for the bridge (11.235) to free the workers (D 27929–27930).

### 6.6 Options and gaps

- **One-seed comparisons, if wanted.** Add the lever on development seeds 105 and 106 at 64 back on paths 0, 1, 2
  (6 runs, about 65 core-hours, +8 h). It is compared per seed against C64d's three paths a seed. That satisfies the
  3-paths rule and gives the first within-seed lever effect at 64 back.
- **The early-floor instrument** (optional, read-only). Behind an environment flag in `run_probe.py`, record per
  search: accepted, cue, winner, winner's n_eff, match − bar. Twin-check flag on against flag off bit for bit
  (`same_run.py`) before use. That would test the young-key reading of section 5.
- **Synergy with the law program.** Part A's as-built runs are the first 32-back fresh-seed data on FCXP0KS. Keep
  the ladder's checkpoints (24, 48, 96, 160, 256) so that they can serve the depth-law work.
- **Not tested by this design.** A life longer than 512 (the continuous-operation case); cycle "exact"; a world
  whose cues drift (under the lever, an old key's plasticity is the running mean's weight of about 1/n);
  `split_inherit` arms, where keys are copied outside both methods.

## 7. Files I wrote

All in `/Users/parzival/workspace/foundation-runs/workers_2026-11-11/review_lever/`:

- `recheck.py` → `recheck_out.txt` (judge recomputation, wear r·n, roles)
- `floor.py` → `floor_out.txt` (counter decomposition by stretch, all 16 runs)
- `spread.py` → `spread_out.txt` (spreads, paired differences, 64- and 16-back spreads, Poisson tests)
- `pass_noaccept.py` → `pass_noaccept_out.txt` (accept-nothing in the lever's post-training passes)
- `depths.py` → `depths_out.txt` (as built at 16, 24 and 64 back, K = 32)
- `guard16_out.txt`
- `schedule.py` → `schedule_out.txt`
