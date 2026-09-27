# NURSERY_ORGANISM_V05_CHECKPOINT toy Decision — v0.5 organism fails R2 and R4 in every seed (5/5 R3, restart-fidelity only); Gate §5 arms show KV and the digital reservoir both solve W0's raw learning yet also fail R4; development evidence accepted at claim ceiling, no rung

Accept as correct, reproducible development evidence — creditless beyond the frozen claim ceiling — the
registered run of Work `lmw2-a2c0beb35478ee9a85147580ff3ffdb9` (display `NURSERY_ORGANISM_V05_CHECKPOINT`),
binding WorkSpec `38ff5d69a582a513b970bf4f09e744f729b7b2b35f3cf5fb6688d9985eb597bb` (command
`RUN_NURSERY_ORGANISM_V05_CHECKPOINT`, primary hypothesis LMHYP-0009, relation `test`; claim ceiling
`nursery-organism-v05-checkpoint` / max_rung 0: "Development evidence only: per-arm rung-by-rung results of
organism v0.5 and the Gate §5 comparison arms on W0 at the frozen thresholds; no capability, growth,
substrate-advantage, retention-over-time, or physical-law claim"), Candidate
`7244008f7dac72416c27cab1f96b104381505e9e7db1921ac1a9dbefa40abd18` (`work_spec_sha256` matches the WorkSpec's
own `object_sha256`; `clean_main_seal.is_clean: true`; exactly three added files — `result.json`,
`timing.json`, the operational receipt — independently re-hashed against the live worktree and matching
`content_inventory` exactly; the three-commit chain `79cc7ec7`→`f27ceed7`→`40865ced` each touches only its
own declared file, confirmed by `git show --stat`), and PASS software Review
`c48eff297a2f866638062a8386f2266902602143468bd8c5e0145f5196b8ef05` (`target_sha256` matches the Candidate's
`object_sha256`, `work_spec_sha256` matches the WorkSpec's; 8/9 attacks resisted outright, one —
`INTERPRETATION_RISKS` — exploited yielding three **P3** punches, no P1, no P2). Disposition: **complete**.
This toy Decision changes no hypothesis state and grants no rung, capability, growth, substrate-advantage,
retention-over-time, or scientific credit; it only accepts the run as a valid, reproducible
development-evidence record at the stated ceiling.

## Independently verified

I recomputed the facts below directly from the committed `result.json` (70 rows = 14 (arm,role)
combinations × 5 seeds) and `gate.py`'s own `verdicts()` code, not from the Review's prose: custody binds
end-to-end (work_spec ↔ candidate ↔ review digests all cross-match; all three JSON object files' declared
`object_sha256` matches their own filename; `result.json`/`timing.json`/receipt sha256 all independently
recomputed and matched); `verdicts()`'s literal formulas (`gain = A_after_A - A_pre`; `R2: A_after_A>=0.70
and margin>=0.20`; `R3: gain>0 and (A_restart_process-A_pre)>=0.9*gain and restart_answers_exact and
restart_semantic_ok`; `R4: B_after_B>=0.70 and margin_B>=0.20 and gain>0 and (A_after_B-A_pre)>=0.8*gain`)
match `GATE_SCOPED_v0.md` §3 exactly and match the stored `verdicts` block with zero mismatches on my own
re-derivation from the raw rows; the claim-ceiling statement is byte-identical across the WorkSpec, the
research manifest, and `DESIGN_CHECKPOINT.md`.

**Per-arm verdict table (seed means, native role unless noted; chance nominal 0.25, actual label split gives
a constant-answer floor of ≈0.33 — P3 punch, see below):**

| arm | scored against | A_pre | A (A_after_A) | B (B_after_B) | A_after_B | gain | mean gain_kept | R2 (5/5) | R3 (5/5) | R4 (5/5) |
|---|---|---|---|---|---|---|---|---|---|---|
| **v05-seg-crm (candidate)** | frozen/shuffled | 0.271 | 0.668 | 0.575 | 0.460 | 0.397 | 0.461 | 1/5 → **false** | **true** | 0/5 → **false** |
| v05-no-hold (control) | native only, no margin | 0.271 | 0.856 | 0.707 | 0.469 | 0.585 | 0.333 | n/a | **true** | n/a |
| v05-shared-read (control) | native only, no margin | 0.271 | 0.243 | 0.310 | 0.339 | −0.028 | n/a (gain≤0 in 4/5 seeds) | n/a | 1/5 → **false** | n/a |
| gaussian-twin (§5 arm) | frozen/shuffled | 0.267 | 0.271 | 0.269 | 0.283 | 0.004 | unstable (2/5 seeds gain<0) | 0/5 → **false** | 3/5 → **false** | 0/5 → **false** |
| kv-equal-bytes (§5 arm) | frozen/shuffled | 0.208 | 0.978 | 0.986 | 0.228 | 0.769 | ≈0.03 (near-zero/negative in 3/5) | **true** | n/a (kind≠osc) | 0/5 → **false** |
| reservoir (§5 arm, digital) | frozen/shuffled | 0.333 | 0.993 | 0.992 | 0.654 | 0.660 | 0.486 | **true** | n/a | 0/5 → **false** |

**Controls, verified bit-for-bit / numerically:** `frozen` role's `A_after_A == A_pre` with 0 mismatches
across all checked arms (v05-seg-crm, gaussian-twin, kv-equal-bytes, reservoir) and all 5 seeds — genuinely
inert, not merely low-scoring. `shuffled` role's `A_after_A`/`B_after_B` sit in a ≈0.15–0.45 band with no
systematic drift above the arm's own frozen baseline.

**R3 restart facts, verified directly:** across all 10 osc/native rows that carry a restart block
(v05-seg-crm and v05-shared-read, 5 seeds each), `A_after_A == A_after_delay == A_restart_inproc ==
A_restart_process` to machine precision, and `restart_answers_exact`/`restart_semantic_ok` are both `true`
in all 10/10. As in the prior v0.3 Decision's independently-confirmed finding, no `learner.episode()` call
runs during the idle delay in this substrate (only `C`, `mask`, and RNG state persist; phase state is
redrawn fresh on each query), so there is no mechanism by which idle dynamics could perturb the learned
state — R3's pass here is checkpoint/process-restart serialization fidelity only, exactly as `gate.py`'s
docstring, `GATE_SCOPED_v0.md`, and `DESIGN_CHECKPOINT.md` already and correctly state ("R3 tests restart
fidelity only, Decision 5399aaf3, P2 punch"). This is not rediscovered here as a new finding; it is confirmed
still to hold.

## What the Gate §5 comparison arms show and do not show

- **Gaussian-twin** (`gaussian=True, lam=0.0`) removes *both* the Landau bistability and the inter-register
  inhibition in one step, so it isolates "the whole oscillator organism vs. a generic quadratic
  (linear-Gaussian) energy field with the same learning rule," not bistability in isolation from inhibition.
  Mean gain is ≈0.004 (indistinguishable from noise) with net-negative gain in 2/5 seeds (1, 4) — a genuine
  learning collapse, not merely weak learning. This does **not** by itself tell you which oscillator
  ingredient (bistability vs. inhibition) is responsible for the candidate's gain: `v05-shared-read`
  (bistable, inhibition removed, `lam=0`) also fails to learn robustly (mean gain −0.028, negative in 4/5
  seeds), so the finer decomposition requires reading all three arms (`gaussian-twin`, `v05-shared-read`,
  `v05-seg-crm`) together, as the arm ladder is designed to be read — no substrate-advantage or
  substrate-disadvantage credit is drawn from the Gaussian-twin result alone, in either direction.
- **KV at equal bytes** (77 entries × 264 bytes = the organism's own 20,480 plastic bytes, `organism_plastic_bytes()`
  independently recomputed from `C`'s upper-triangular masked entries): FIFO-over-noisy-observations is the
  only non-oracle-compliant reading of "exact store at equal memory bytes" given `GATE_SCOPED_v0.md` §2b's
  ban on cue-identity (oracle) addressing. At capacity 77 against 576 A-presentations, the store is
  necessarily dominated by recent B-entries by the time A is retested, mechanically producing the observed
  `A_after_B` mean of 0.228 (range 0.174–0.292) — a structural consequence of the byte-equal constraint
  fairly applied, not a defect stacked against KV. KV clears R2 in all 5 seeds (raw exact-recall learning)
  but fails R4 in all 5 (it forgets A after learning B).
- **Reservoir** (fixed random projection + online softmax readout, digital, consuming only
  `observed(cue, mask)` — the same noisy/masked input the organism's EAR receives, never `cue_idx`): clears
  R2 in all 5 seeds with `A_after_A` 0.972–1.0, i.e. it learns W0's raw A-task faster and more completely
  than the organism — confirming, as `DESIGN_CHECKPOINT.md` itself anticipates ("W0 cannot tell a mind from
  a cache"), that W0's raw-learning criterion does not by itself discriminate the oscillator organism from a
  non-oscillator digital baseline. It nonetheless fails R4 in every seed via catastrophic interference in its
  shared linear softmax readout while learning B (e.g. seed 1: `B_after_B=0.993` clears 0.70+margin, but
  `A_after_B-A_pre=0.382 < 0.8×gain=0.528`) — a different failure mechanism than the candidate's, not the
  same one. "The reservoir beats the organism" is true for raw learning speed and false for cumulative
  retention, where both arms fail, for unrelated reasons. No substrate-advantage/disadvantage credit is
  drawn in either direction; the Gate's own §0 split ("can this organism grow" vs. "is the oscillator
  substrate better than alternatives") is preserved throughout the checked documents.
- **v05-no-hold** beats the candidate on raw A accuracy (mean 0.856 vs. 0.668) but keeps *less* of its gain
  after learning B (mean `gain_kept` 0.333 vs. the candidate's 0.461) — the intended HOLD-ablation trade
  (peak accuracy traded for partial retention), not the candidate "losing" to its own control. It has no
  frozen/shuffled controls and so no R2/R4 margin is computable for it; it is not a rung candidate.

## The three P3 punches — how each is handled

1. **`DEV_SEED_103_UNVERIFIED`.** Independently confirmed by grep: every checked-in dev-diagnostic script
   and `artifacts/dev_diagnostics/README.md` use only seeds 101–102; no seed-103 artifact exists anywhere in
   the tree, yet `DESIGN_CHECKPOINT.md`, `gate.py`'s docstring, and the research manifest's question text all
   assert "dev seeds 101–103." This does not touch the hygiene fact that actually matters for this
   Decision — registered seeds 1–5 are confirmed absent from every dev artifact regardless of whether the
   dev range was 101–102 or 101–103 (independently grepped, zero hits). Handled as non-blocking: accepted as
   stated; the "101–103" text should be corrected to "101–102," or seed-103 evidence archived, opportunistically
   and not as a condition of this Decision.
2. **`R3_DOCSTRING_OMITS_TWO_CONDITIONS`.** Confirmed by direct comparison of `gate.py`'s one-line R3 summary
   against `verdicts()`'s actual code (lines enforcing `gain>0` and `restart_semantic_ok` in addition to the
   0.90×gain and byte-identical conditions the docstring states). Both omitted conditions make R3 *stricter*
   than the one-liner implies, never looser, so no row could have passed R3 that should not have. Handled as
   non-blocking documentation-completeness only.
3. **`NOMINAL_CHANCE_FLOOR_VS_ACTUAL_LABEL_SPLIT`.** Confirmed: `world.py`'s rule gives a 2-2-1-1 label
   split rather than the flat 0.25 stated in `GATE_SCOPED_v0.md` §3, and the frozen reservoir's constant
   all-zero-readout scores exactly 0.333 on A, matching the true label fraction rather than nominal chance.
   Re-reading `verdicts()` directly confirms R2/R4 margins are computed against the arm's own *measured*
   frozen/shuffled rows, never against the literal 0.25 constant, so this cannot have altered any pass/fail
   outcome. Handled as an expository nicety in `GATE_SCOPED_v0.md`'s prose only.

None of the three P3 punches, singly or jointly, blocks acceptance or narrows the claim ceiling.

## What this Decision establishes / does not

**Establishes:** the registered command ran exactly as specified and produced the committed `result.json`
reproducibly (the Review's independent partial rerun, a different worker count and arm subset, matched every
field of the matching rows exactly); every R2/R3/R4 verdict is arithmetically correct against `gate.py`'s own
frozen formulas (independently re-derived here from the 70 raw rows, zero mismatches); only `v05-seg-crm`
carries `candidate:true`, and it fails R2 in 4/5 seeds and R4 in all 5/5 seeds; the Gate §5 comparison arms
(gaussian-twin, kv-equal-bytes, reservoir) and the canon controls (v05-no-hold, v05-shared-read) are honestly
implemented at equal information/memory footprint with no cue-identity leakage; frozen controls are
genuinely inert and shuffled controls sit near the arm's own measured chance band; R3's five-seed pass for
the candidate is checkpoint/process-restart serialization fidelity only, already correctly disclosed as such;
and the claim as stated (development evidence only, max_rung 0) is fully supported by, and not exceeded
anywhere in, the accompanying documentation.

**Does not establish:** any growth, capability, substrate-advantage (in either direction), retention-over-time,
or physical-law claim (none is asserted). It does not establish that the v0.5 organism can learn B while
keeping A at milestone-1 thresholds — R4 fails in every seed, so on this evidence the primary hypothesis
LMHYP-0009's affirmative case is not supported by this checkpoint in this body; this Decision changes no
hypothesis state and draws no scientific conclusion from that failure — it is recorded strictly as what the
numbers show, at claim ceiling only. It does not establish which oscillator ingredient (bistability vs.
inhibition) drives the gap to the Gaussian twin in isolation (requires reading the three-arm ladder jointly).
It does not establish that R3 demonstrates retention "through time" beyond checkpoint/restart fidelity. It
does not establish that W0 discriminates the oscillator organism from a digital cache or reservoir — the
opposite is shown (both non-organism arms solve W0's raw-learning criterion), which `DESIGN_CHECKPOINT.md`
itself frames as the expected, intended finding of this checkpoint, not a substrate-disadvantage result.

## Permitted next / not permitted

**Permitted:** citing this Decision as the accepted development-evidence checkpoint-table entry for organism
v0.5 (all six arms, all roles run) at claim ceiling `nursery-organism-v05-checkpoint`; citing the per-arm
R2/R3/R4 numbers and the comparison-arm findings above (Gaussian-twin collapse, KV's byte-capacity-driven
forgetting, the reservoir's raw-learning win paired with its own R4 failure) as development evidence in
future scoping, exactly as bounded here; running a successor organism version against this same frozen Gate
as a new Candidate with its own software review and, if credit is sought, its own Decision; correcting the
"101–103" and R3 one-liner documentation nits opportunistically; running the deferred §5 arms (backprop
upper bound, heat accounting) as their own future Candidates.

**Not permitted:** no rung is closed or granted for any arm or seed, including `v05-seg-crm`'s and
`v05-no-hold`'s 5/5 R3 passes and `kv-equal-bytes`'/`reservoir`'s 5/5 R2 passes; no capability, growth,
substrate-advantage (either direction), retention-over-time, or physical-law claim beyond the ceiling
statement; no change to LMHYP-0009's hypothesis state or any scientific/registry credit; R3's pass is not to
be cited, on its own, as evidence of retention through idle time (only of checkpoint/restart fidelity, already
disclosed); the Gaussian-twin result is not to be cited as isolating bistability from inhibition on its own;
"the reservoir/KV beat the organism" is not to be cited as a substrate-advantage or -disadvantage finding
about the candidate — both also fail R4; no rerun, correction, or retry of this Candidate is authorized under
this Decision — any successor requires its own registration and lawful review lineage.
