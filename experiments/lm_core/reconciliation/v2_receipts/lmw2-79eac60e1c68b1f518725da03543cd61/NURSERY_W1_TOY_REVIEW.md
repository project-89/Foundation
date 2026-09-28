# Independent software/results review — NURSERY_W1_BINDING_ORGAN (lmw2-79eac60e1c68b1f518725da03543cd61)

## Verdict: PASS-WITH-NARROWING

The registered command was correctly and reproducibly executed; custody, arithmetic, physics, fairness (mostly)
and leakage all hold up under attack. Two findings require the write-up's wording/measurement to be narrowed, not
the run to be rejected: (1) the KV baseline's "equal bytes" budget over-counts by ~11% because it includes
structural bonds that are provably always zero and never written; (2) `GEN_G2_BEATS_DIGITAL` passing while
`GEN_G2` itself fails at chance is easy to misread as a generalization result when it mechanistically reflects the
digital arms' own below-chance anti-generalization artifact. Neither defect touches custody, reproducibility, or
the correctness of the registered rungs' pass/fail calls.

## Binding and custody facts

- Candidate `1cf2682f...20`, WorkSpec `d189d742...8f`, receipt hash, and the four artifact files' git blobs all
  cross-check: every `content_inventory[].sha256` in `candidate/1cf2682f...json` matches the live file's `shasum
  -a 256` and the `git ls-tree` blob at commit `238a8e8e`. Commit chain `de049b2a` (clean parent, `clean_main_seal.
  is_clean=true`, `status_porcelain_bytes=0`) → `238a8e8e` (adds the 5 artifact/receipt files, nothing else) →
  `ab9cd90e` (publish Candidate) → `a017f5d7` (close execution) is linear and scope-clean.
- `expected_environment_sha256` (work_spec) = `actual_environment.sha256` (receipt) = `42fe4e9f...` — exact match.
- Claim-ceiling text ("Development evidence only... No capability, growth, substrate-advantage,
  retention-over-time, or physical-law claim") is verbatim-identical across the research manifest, the WorkSpec,
  and `PREREG_W1.md`.

## Attacks

### 1. CUSTODY_REPRODUCIBILITY — resisted
All artifact hashes bind (see above). Re-running `analyze_w1.py` against the **official** `result.json` in a
pinned-interpreter scratch copy reproduces `analysis.json` **byte-for-byte** (full diff, not a sample). A partial
gate rerun (`gate_w1.py --seeds 1 --arms kv-equal-bytes reservoir --workers 4`, all three roles) reproduced all 6
official rows exactly. A second, expensive partial rerun of the **candidate's own** row
(`--arms v06-organ --roles frozen --seeds 1`, ~480s) also reproduced the official row exactly. `smoke_w1.py`
passes clean in the scratch copy (see attack 3).

### 2. VERDICT_ARITHMETIC — resisted
`analyze_w1.py`'s R2/R4/R5/R6/GEN_G1/GEN_G2/GEN_G2_BEATS_DIGITAL/ladder logic was read line-by-line against
`PREREG_W1.md`'s prose criteria and against `GATE_SCOPED_v0.md`'s frozen §3 defaults (0.70/0.20 for R2, 0.80×gain
for R4, the 4-part R5 check including the frozen-control non-revision requirement, 0.50/+0.15 for R6, 0.40/+0.15
and the ≥4-of-5-seed rule for GEN, +0.15 same-seed for BEATS_DIGITAL) — all match the code exactly, including the
"ALL seeds must pass" gate-rung rule vs. the "≥4/5" generalization rule. Because the full byte-exact reproduction
in attack 1 exercises this code against every row of the official result, this is a full check, not a spot check.

### 3. PHYSICS_LEARNING_CORRECTNESS — resisted
Ran `smoke_w1.py` myself in the scratch copy: v0.6 without the organ equals v0.5's Langevin update to **0.0**
(bit-exact) over 300 steps; the vectorized triadic drift matches `-2 dH_T/d(conj w)` by finite difference to
1.1e-8; a single triad locks `theta_j+theta_k+arg(T)` on its output (phase concentration 0.99); W1's action codes
are MOUTH-orthogonal; the v0.6 checkpoint (with T) round-trips byte-exactly. `learners_w1.py`'s write path was
cross-read against its own docstring: T updates only on success (`s=+1` in `write()`, never in `depress()`),
using the triple-moment EP contrast; heterosynaptic pruning is exactly the described per-output soft threshold
`kappa_T * mean_p|T_ip|`; failure depression multiplies both `C[H,L]` and `C[L,H]` by the identical real factor
`(1-rho)`, so it is provably bond-symmetric (Hermiticity-preserving) — a legal, if not separately Lean-certified,
update, and the docstring is honest that it is "declared, not derived." The commit/reopen gate ("success closes a
committed register; mismatch reopens it") matches the code exactly and is independently the exact rule
`ContinualAssociationControls.lean:80,84,925` formalizes per the prior-art sweep (attack 9). I additionally
ran my own diagnostic (short training loop + rest-state sampling) comparing the candidate's body
(`n_hidden=2, mu_h=-5, init_ph=0`) against the full v0.6 body: mean `|C[H,:]|` is 0.0001 for the candidate config
vs. 0.0726 for the control (>500×), and resting `|w_H|` is ~3× smaller — the register pathway is empirically, not
just structurally, silenced.

### 4. ARM_FAIRNESS — partially exploited (P2)
KVReward and ReservoirReward both read the cue through the identical `observed(cue, mask)` transform the organism
receives — no privileged access. Frozen/shuffled/native roles of the same arm+seed are grown from an **identical**
structure seed (`[seed, 101]`); only the RNG stream for dynamics/role differs — a fair, matched-initial-body
control. KVReward's Beta(1,1) posterior-mean scoring (untried action scores 0.5) is a standard, non-oracular
exploration rule.

However: `plastic_bytes()` (`gate_w1.py:71-76`) counts every `mask`-true upper-triangular pair as "the candidate's
memory," including 120 P-P and 120 L-L pairs. I verified directly (scratch script) that for the `v06-organ` body
these 240 pairs are **exactly zero at initialization** (their `touch` mask requires an H-adjacent index, which
P-P/L-L pairs never have) and are **never written** by `RewardSegEP.write()`/`.depress()` (whose write-mask `W`
only ever touches bonds incident to the hidden register). That is 3,840 of the claimed 35,600 bytes (10.8%) that
can never carry information. Excluding them, the candidate's actually-plastic budget is 31,760 bytes → 120 KV
entries, not 134 — KV is being given ~12% more capacity than a strict reading of "equal plastic bytes" licenses.
This likely does not flip KV's qualitative pattern (it already dominates R2/R5/ladder at 134 entries and fails R4
by eviction and G2 by lacking compositional structure, not by running out of slots), but it is a real,
previously-undocumented inflation of the "equal-bytes" premise.

### 5. LEAKAGE — resisted
`train()`/`suite_bandit`/`suite_factor` pass every learner only a `reward_fn` closure (`world.reward(c,a)` — a
bool) or, for the shuffled role, an independent Bernoulli(0.25) draw from a dedicated RNG; no arm's `episode()`
ever receives `world.rule` or the cue's identity. `evaluate()` builds `truth` from `world.rule` only on the
harness side, for scoring, never passing it to `learner.respond()`. `observe()` (R6 phase A') reveals the
consequence pattern `o(x)` — a documented, sanctioned per-site clamp of an *observed outcome*, not the rewarded
*action* or *rule* — and the chained test `x -> a(o(x))` is never itself trained.

### 6. DEV_SEED_HYGIENE — resisted, with two corrections to the brief
Every dev script and log in `artifacts/dev_w1/` (`p1`-`p7`, `iso_a`-`iso_f`, `w1_baseline_dev.py`, `w1_ceiling.py`,
`w1_triad_*.py`) uses only seeds 101 and 102; none touches 1-5. However: (a) I could **not** confirm the brief's
premise that "the harness smoke used seed 103" — `smoke_w1.py` contains no literal 103 anywhere; its only overlap
with the registered range is `Organism.grow(body, [1, 101], [1], ...)`, using integer `1` as a seed-sequence
component. This produces no task-performance metric (it's a gradient/orthogonality/checkpoint-roundtrip check),
is not invoked by `run_w1.py`, and could not have informed any hyperparameter choice — not a hygiene violation.
(b) `PREREG_W1.md` and the manifest both state design choices were "fixed on dev seeds 101-**103**," but no
script, log, or result file anywhere in `artifacts/dev_w1/` shows seed 103 ever being used — only 101/102 appear.
Minor documentation imprecision (P3), not a defect of the registered run.

### 7. INTERPRETATION_OF_G2 — exploited (P2, drives the narrowing verdict)
Confirmed the numbers: `v06-organ` mean G2 held-out = 0.2694 (chance = 0.25); `GEN_G2` fails on 0/5 seeds (needs
≥0.40). `GEN_G2_BEATS_DIGITAL` passes on 4/5 seeds only because KV (mean 0.0083) and reservoir (mean 0.0333) sit
**well below chance** — a mechanistically understood artifact, not noise: `dev_w1/README.md` §4 shows Hebbian/
lookup accumulation over a partial (10-of-16) covering set is provably anti-correlated with the held-out
complement, i.e. systematically pushed below chance. So "beats digital" is arithmetically correct but demonstrates
that the organ *escapes a specific anti-generalization pathology* of the digital baselines on this exact covering
design — not that it achieved useful compositional generalization, which its own `GEN_G2` FAIL already forecloses.
`PREREG_W1.md`'s claim-ceiling template ("would support only... answered held-out combinations above chance and
above its controls") describes what a `GEN_G1`/`GEN_G2` pass would mean but says nothing about what a
`GEN_G2_BEATS_DIGITAL`-only pass means, leaving room to over-read it as a generalization or substrate-advantage
result.
**Recommended wording** (for the claim ceiling / any results write-up): "A `GEN_G2_BEATS_DIGITAL` pass without a
`GEN_G2` pass means only that the organism's near-chance held-out accuracy exceeds the digital baselines'
below-chance accuracy — an anti-generalization artifact of their partial-set accumulation on this task, not a
generic weakness — and is not itself evidence of compositional generalization or of a substrate advantage."

### 8. SCOPE_OVERCLAIM and PRIOR_MATCH — resisted
Claim-ceiling text is identical across manifest/WorkSpec/PREREG (see above); every source docstring stays inside
toy/development-evidence framing (e.g. the organ's energy term is explicitly "declared, not derived"). The stated
prior in `PREREG_W1.md` matches outcomes closely: R2 PASS ✓ (dev 0.965 vs. actual `R2_all_seeds=true`, mean A
0.9167); R4 FAIL ✓ (dev A-after-B 0.29 vs. actual mean 0.3014, `R4_all_seeds=false`); R5 FAIL ✓ (dev "one seed of
two" vs. actual 1/5 seeds passing — only seed 5 — `R5_all_seeds=false`); R6 FAIL ✓; GEN_G1 PASS ✓ (dev 0.93-0.94
vs. actual mean 0.9153, 5/5 seeds); GEN_G2 "uncertain, predicted FAIL" ✓ (actual 0/5 seeds); KV/reservoir G2
below-chance ✓ (actual means 0.0083 / 0.0333); KV R4-fail-by-eviction ✓. Additionally, as directed: KV passes
`R5_all_seeds`, `A12_R2_all_seeds` and `A24_R2_all_seeds` while the organ fails all three (confirmed directly in
`analysis.json`), and the reservoir reaches mean `G1_heldout` 0.8375 (~0.84) — consistent with `world1.py`'s own
comment that G1 (a single-factor copy) partially yields to nearest-neighbour-style recall, so `GEN_G1` is a weaker
organ/digital discriminator than `GEN_G2`. None of this is overclaimed anywhere in the frozen documents; a
well-calibrated prior is itself a point in the run's favor.

### 9. PRIOR_ART_COVERAGE — resisted; process gap correctly recorded, not this run's defect
`PRIOR_ART_W1_POSTREG.md` is a genuinely thorough, self-critical post-hoc sweep (four modalities, explicit
scope-searched/not-covered tables, "0 refuted, 7 narrowed" self-corrections, and its own completeness critique
naming exactly the two files this task also names). I read both flagged-but-unopened files directly:
- `DelayedSuccessorEligibility.lean`: a toy discrete (Bool-cue, single-address "bank") formalization of
  **bounded delayed-eligibility** credit assignment (a token/lifetime construction proven to reduce to the same
  one-shot write when `delay < lifetime`, and to a no-write when expired), explicitly self-labeled "SH-04b
  PREPARATORY ONLY... No reward-only temporal credit... claimed," and it reaffirms the NullBroadcast
  antisymmetric-scalar no-go under an aged trace. This is about *temporal* (delayed-reward-on-the-same-action)
  credit assignment on a single address, not R6's *representational/compositional chaining* question (train
  x→o, o→a separately; test x→a, untrained) — a different problem on a structurally simpler substrate. **It does
  not decide or change R6.**
- `RewardCreditAlignment.lean`: on the same toy substrate, proves an idealized differentiable relaxation's
  zero-point derivative matches the causal forward-score expectation (explicitly declared a diagnostic, *not* a
  gradient certificate replacing the actual EP update), and separately proves the actual reward-gated EP write is
  nonzero and produces bond-symmetric ("reciprocal") deltas. This **confirms**, generically, the same
  reward-gates-a-symmetric-contrast legality pattern `RewardSegEP.write()` already implements and that
  `NullBroadcast`/`ContinualAssociationControls` already license (already cited in `learners_w1.py`) — it is
  confirmatory, not novel, and does not decide or change R4/R5/R6 or the reward rule.
**Classification: neither file rises to P1 or P2** — both are tangential/confirmatory on a materially different
(discrete, single-address) substrate. This closes the sweep's own completeness critique without changing the
verdict. The absence of a `PRIOR_ART.md` at registration time is, per the task's framing, correctly attributable
to the pipeline rule (`RESEARCH_AGENT_GUIDE.md` step 1b) having been adopted after this work registered — a
process-timing note, not a defect of this run.

## What the evidence establishes / does not

**Establishes:** the registered command ran exactly as claimed, on the claimed environment, over the claimed
seeds, and its outputs are exactly reproducible from the raw result data; the frozen rung/generalization criteria
are implemented correctly; the organ's physics (Wirtinger gradient, phase-sum lock, pruning, gating) matches its
own documentation; no arm leaks the rule or rewarded action; the comparison arms are not systematically privileged
(modulo the ~11% KV byte overcount); the claim ceiling is honestly scoped and the stated prior was largely
vindicated.

**Does not establish:** that "the candidate's plastic bytes" figure is a strictly fair equal-memory comparison
(it is generous to KV by ~12%); that `GEN_G2_BEATS_DIGITAL` passing is evidence of compositional generalization
(it is evidence only of escaping a specific baseline pathology); anything about capability, growth,
substrate-advantage, retention-over-time, or physical law, per the claim's own ceiling — this review found no
grounds to widen that ceiling in either direction.

## Recommendation

PASS-WITH-NARROWING. Keep the rung/generalization pass-fail table as reported (it is correct and reproducible).
Before this result is cited or the claim is used downstream: (1) add the recommended narrowing sentence for
`GEN_G2_BEATS_DIGITAL` to the claim ceiling or any results write-up; (2) either recompute `plastic_bytes()` over
only H-incident bonds plus T (120 entries) as a robustness check on KV's rungs, or explicitly document that the
current 134-entry figure includes 240 structurally-inert, always-zero pairs; (3) correct "dev seeds 101-103" to
"101-102" (or supply the missing seed-103 evidence) in `PREREG_W1.md`/the manifest.
