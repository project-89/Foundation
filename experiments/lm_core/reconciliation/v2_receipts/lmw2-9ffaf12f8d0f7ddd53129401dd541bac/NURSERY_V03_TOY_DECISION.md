# NURSERY_ORGANISM_V03_GATE_M1 toy Decision — native shared-matrix learner clears R2/R3 in the Hermitian bodies, fails R4 in all six; development evidence accepted at claim ceiling, no rung

Accept as correct, reproducible development evidence — creditless beyond the frozen claim ceiling — the
registered run of Work `lmw2-9ffaf12f8d0f7ddd53129401dd541bac` (display `NURSERY_ORGANISM_V03_GATE_M1`),
binding WorkSpec `d235a031d92a19766229505e95da7562d31a2a9c118839f083c9275980e6f7b2` (command
`RUN_NURSERY_ORGANISM_V03_GATE_M1`, primary hypothesis LMHYP-0009, relation `test`, "A persistent organism
can learn B without erasing A"; secondary LMHYP-0031, relation `instrument only`; claim ceiling
`nursery-organism-v03-m1` / max_rung 0: "Development evidence only... no growth, capability,
substrate-advantage, NPD-capacity, Hermitian-advantage, or physical-law claim"), Candidate
`0abd18304a1586d1d4626cda272caebdea0965346540acac5035b2431ca77537` (work_spec_sha256 matches, parent commit
`b11d7201...`, `clean_main_seal.is_clean: true`, three added files only), and PASS software Review
`3d18492be8874f412385a680e54678d25610c71aef1e89633c9b28802fa33b08` (target matches the Candidate, 9/10
attacks resisted outright, one attack — `R3_CHECKPOINT_RESTART` — resisted for the restart mechanism itself
but yielding one P2 punch, no P1). Disposition: **complete**. This toy Decision changes no hypothesis state
and grants no rung, capability, growth, substrate-advantage, Hermitian-advantage, NPD-capacity, scientific,
or registry credit; it only accepts the run as a valid, reproducible development-evidence record at the
stated ceiling.

## Independently verified

I recomputed every field below directly from the committed `result.json` (seed-averaged and per-seed, 90
rows: 6 bodies x 5 seeds x {native, frozen, shuffled}), not from the Review's prose, and cross-checked
custody: WorkSpec `d235a031...` <-> Candidate `0abd1830...` (`work_spec_sha256` match) <-> Review
`3d18492b...` (`target_sha256`/`work_spec_sha256` match); `content_inventory` blob hashes for `result.json`,
`timing.json`, and the operational receipt all verified against the worktree; receipt shows `exit_code: 0`,
`passed: true`.

**Per-body verdict table (seed means; chance = 0.25):**

| body | A_pre | A | B | A_after_B | gain | margin_A | margin_B | R2 (5/5) | R3 (5/5) | R4 (5/5) |
|---|---|---|---|---|---|---|---|---|---|---|
| flat-real | 0.257 | 0.688 | 0.675 | 0.332 | 0.431 | 0.425 | 0.369 | 2/5 → **false** | true | **false** |
| flat-herm | 0.257 | 0.801 | 0.812 | 0.347 | 0.544 | 0.494 | 0.476 | **true** | true | **false** |
| dense-real | 0.219 | 0.625 | 0.606 | 0.375 | 0.406 | 0.365 | 0.343 | 0/5 → **false** | true | **false** |
| dense-herm | 0.225 | 0.778 | 0.701 | 0.403 | 0.553 | 0.467 | 0.367 | **true** | true | **false** |
| modular-real | 0.240 | 0.732 | 0.686 | 0.383 | 0.492 | 0.467 | 0.407 | 3/5 → **false** | true | **false** |
| modular-herm | 0.219 | 0.835 | 0.793 | 0.422 | 0.615 | 0.525 | 0.472 | **true** | true | **false** |

R2 (A ≥ 0.70 and A beats max(frozen,shuffled) by ≥ 0.20, all 5 seeds) passes cleanly in all three Hermitian
bodies and fails in all three real bodies (real bodies pass only 0/5–3/5 seeds individually — never all 5).
R3 (≥ 90% of gain retained through delay + real process restart, byte-identical restart) passes all 5 seeds
in every one of the 6 bodies. **R4 (B meets R2's full criterion and A keeps ≥ 80% of its gain) fails every
seed in every body, with zero exceptions** (30/30 native rows): `A_after_B` (0.33–0.42) collapses to roughly
chance-plus-a-little in every body, nowhere close to the ≥ 80%-of-gain bar, regardless of whether A itself
was learned well (Hermitian bodies) or only marginally (real bodies).

**Controls sit near chance, verified bit-for-bit / numerically, not asserted:** `frozen` role's `A_after_A`
equals `A_pre` with **0 mismatches across all 30 frozen rows** (genuinely inert, not merely low-scoring).
`shuffled` role's `A_after_A` and `B_after_B` stay in a ~0.15–0.38 band around chance (0.25) across all 6
bodies x 5 seeds, no systematic drift above chance in either statistic — outcome-mismatched EP training does
not "accidentally" teach anything usable.

**R3 restart facts, verified directly:** across all 30 native rows, `A_after_delay == A_after_A` with 0
mismatches; `A_restart_process == A_after_A` and `A_restart_inproc == A_after_A` with 0 mismatches each;
`restart_answers_exact` and `restart_semantic_ok` are both `true` in all 30/30 rows. The restart itself (a
genuine separate-process `subprocess.run` reading a serialized checkpoint) is a real, non-vacuous test — a
serialization bug would break at least one of the two distinct comparisons it makes.

## The P2 punch (`R3_DELAY_INERT_TO_SUBSTRATE`) — independently confirmed and how it is handled

I re-derived the review's finding rather than trusting it: in this substrate, no `learner.episode()` call
runs during the 2000-step idle delay (`langevin()` only evolves θ, which is discarded on the next query
redraw), and `evaluate()`'s RNG is keyed only to the fixed `EVAL_SEED`, never to delay length or content.
There is consequently no mechanism in this architecture by which idle/resting dynamics could erode or
perturb the learned coupling `C` — the persistent state is exactly `{C, mask, RNG state, body/phys params}`,
and none of it is touched by delay. This is confirmed by the identity `A_after_delay == A_after_A` holding
to machine precision in every one of the 30 native rows.

**Consequence for this Decision:** R3's pass is accepted here as evidence of checkpoint-serialization and
process-restart fidelity only. It is **not** accepted, and is not being credited, as evidence of "retention
through time" against any process that could perturb the substrate while idle — no such process is exercised
by this milestone's delay step, because none exists in this substrate outside of an EP learning episode. Any
future work item that wants to treat R3 as rung-credit-bearing evidence of temporal retention must first
either give the substrate a real idle-decay/consolidation mechanism that the delay would actually exercise, or
relabel R3 (in `GATE_SCOPED_v0.md` and `gate.py`'s docstring) as testing restart fidelity rather than temporal
retention. This Decision does not perform that relabeling; it only declines to read more into R3's pass than
the punch supports.

## Observational capital / NPD / meta-oscillator readouts — what they show and do not show

**NPD.** Canonical NPD (the vendored, hash-verified `canon_metrics.py`, unmodified dials) is exactly 0.0 in
every checkpoint from the first training block (`A_16`) through the end of B and the post-delay checkpoint,
in all 6 bodies and all 5 seeds, with no exception — independently confirmed by scanning every row. I also
checked, and want to record precisely rather than repeat the Review's blanket phrasing: at three isolated
**pre-training** points — `pre` (flat-real seed 2, flat-herm seed 2, modular-real seed 3) and one
`after_R1` (modular-real seed 1) — the *resting-state* (no-cue) NPD reading is transiently nonzero (0.25 or
0.5, `NPD_max`=2), before the EP learner has run a single training episode. This is a byproduct of the random
initial phase draw settling into incidental synchrony, not of learning, and it fully disappears the moment
training begins; it does not qualify as, and this Decision grants no credit toward, an NPD-capacity or
structural-learning claim. Nothing in the claim ceiling or this Decision rests on NPD being uniformly zero
pre-training — only that it stays zero throughout the part of the run that is actually learning, which holds
without exception.

**Coherence capital (C, rho) and its factors.** Trajectories are body-dependent, not a uniform "capital rises
with learning" story: in the flat and dense bodies, `C` and `rho` both rise monotonically from `pre` through
`A_96` (and further, mostly, through `B_96`). In the modular bodies, both **fall** from `pre` to `A_96` to
`B_96` (e.g. modular-herm `C`: 0.422 → 0.312 → 0.277) — the seeded intra-module coupling erodes under the
learning rule's weight-decay term even as task accuracy (A, B) improves, consistent with DESIGN.md's
qualitative note. This is reported as observation only; no growth or substrate-advantage claim is made or
credited from either direction of trend.

**Meta-oscillator readout.** In modular bodies, `group_lock` starts near 0.995–0.996 (from the seeded
structure, before any learning) and stays high throughout; `meta_pas` falls from roughly 0.75–0.87 pre to
roughly 0.5–0.63 after B — modules stay internally locked but grow less synchronized with each other as
learning proceeds. This is a declared non-canon instrument, reported observationally; it establishes nothing
about capability or substrate advantage.

## What this Decision establishes / does not

**Establishes:** the registered command ran exactly as specified against the frozen v0.2 carrier plus the
declared v0.3 additions, and produced the committed `result.json` reproducibly (the Review's independent
partial rerun, different worker count and body subset, matched every field of the matching rows exactly,
including the full `capital` dict and `final_checkpoint_sha256`). Every R2/R3/R4 verdict is arithmetically
correct against `gate.py`'s frozen formulas, and both prior (v0.2-review-flagged) gaps — gain measured over
the organism's own baseline, and R4's B-criterion including R2's full margin — are verified fixed in this
`gate.py`. The Hermitian EP update and its exact real-case reduction are numerically and mathematically
correct; fairness/leakage controls hold (no arm sees cue identity, shared noise/order across roles, controls
grow from identical initial bodies); the operating point was chosen by a pre-committed, independently
reproducible dev-only pilot (seeds 101–102) that never touches the registered seeds 1–5; the vendored
instrument is byte-identical to canon and used only for reporting, with no feedback path into learning; and
the claim as stated (development evidence only, max_rung 0) is fully supported by, and not exceeded anywhere
in, the accompanying documentation.

**Does not establish:** any growth, capability, substrate-advantage, NPD-capacity, Hermitian-advantage, or
physical-law claim (none is asserted). It does not establish that the native shared-matrix learner can learn
B while keeping A — R4 fails in every seed of every one of the 6 bodies, so on this evidence the primary
hypothesis LMHYP-0009's affirmative case is not supported at milestone 1 in any body; this Decision changes
no hypothesis state and draws no scientific conclusion from that failure either — it is recorded strictly as
what the numbers show, at claim ceiling only. It does not establish that this substrate retains a memory
against any process that perturbs it while idle (see the P2 punch above) — only that it survives a
serialize/kill/restart cycle. It does not establish an NPD-capacity or Hermitian-advantage result from the
observational capital/meta-oscillator readouts (see above). It grants no rung closure: rung closure is
reserved for a fresh reviewer replay under credit-bearing registration, which this is not.

## Permitted next / not permitted

**Permitted:** citing this Decision as the accepted development-evidence growth-curve-table entry for
organism v0.3 milestone 1 (all 6 bodies, native/frozen/shuffled) at claim ceiling `nursery-organism-v03-m1`;
citing the R4-fails-everywhere numbers and the NPD/capital/meta-oscillator observations above as development
evidence in future scoping, exactly as stated and bounded here; running a successor organism version (e.g.
one with a real idle-decay/consolidation mechanism, or a fast/slow two-timescale learner) against this same
frozen Gate as a new organism version, each producing its own Candidate, its own software review, and — if
credit is sought — its own Decision; reconciling `GATE_SCOPED_v0.md`/`gate.py`'s R3 wording per the P2 punch
before any future credit-bearing use of R3.

**Not permitted:** no rung is closed or granted by this Decision, for any body or seed, including the three
that pass R2 and all six that pass R3; no capability, growth, substrate-advantage, NPD-capacity, or
Hermitian-advantage claim beyond the ceiling statement; no change to LMHYP-0009's or LMHYP-0031's hypothesis
state or any scientific/registry credit; R3's pass is not to be cited, on its own, as evidence of retention
through idle time (only of checkpoint/restart fidelity) until the P2 punch is resolved; no rerun, correction,
or retry of this Candidate is authorized under this Decision — any successor requires its own registration
and lawful review lineage.
