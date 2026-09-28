# NURSERY_W1_BINDING_ORGAN toy Decision — v0.6 triadic binding organ passes R2 and GEN_G1 (5/5, ~0.92 held-out) but fails R4, R5 (1/5), R6, GEN_G2 (0/5, ~0.27 ≈ chance) and the ladder; GEN_G2_BEATS_DIGITAL's 4/5 pass is a below-chance-baseline artifact, not generalization; KV solves R2/R5/ladder at a ~12%-generous byte budget; development evidence accepted at claim ceiling, no rung

Accept as correct, reproducible development evidence — creditless beyond the frozen claim ceiling — the
registered run of Work `lmw2-79eac60e1c68b1f518725da03543cd61` (display `NURSERY_W1_BINDING_ORGAN`), binding
WorkSpec `d189d742a3ada6d11d2fb4f0c2e5a588de4cdcf2eb9301de7b1f22cb906f798f` (command
`RUN_NURSERY_W1_BINDING_ORGAN`, primary hypothesis LMHYP-0009 relation `test`, secondary LMHYP-0010 relation
`test`; claim ceiling `nursery-w1-binding-organ` / max_rung 0: "Development evidence only: per-arm results of
organism v0.6 and the comparison arms on world W1 at the frozen thresholds; any generalization pass is bounded
to this organ, this world's Fourier codes and these splits. No capability, growth, substrate-advantage,
retention-over-time, or physical-law claim"), Candidate
`1cf2682f0e5b11557e3f5df64ce7192905d39d7088c14492b2b22738f8edbd20` (`work_spec_sha256` matches the WorkSpec's
own `object_sha256`; `clean_main_seal.is_clean: true`; exactly five added files — `analysis.json`, `result.json`,
`timing.json`, `gate.log`, the operational receipt — independently re-hashed against the live worktree and
matching `content_inventory` exactly, git blobs included), and software Review
`a9a1f194e67fb00dc57819c0daee11513718e74f3e5cbbf68fb26c26de464b1a` (`target_sha256` matches the Candidate's
`object_sha256`, `work_spec_sha256` matches the WorkSpec's; object verdict PASS, report verdict
PASS-WITH-NARROWING; 7/9 attacks resisted outright, two — `ARM_FAIRNESS` and `INTERPRETATION_OF_G2` — exploited
yielding two **P2** punches (`ARM_FAIRNESS_BYTE_OVERCOUNT`, `GEN_G2_BEATS_DIGITAL_OVERREAD_RISK`) and two **P3**
punches (`PREREG_SEED103_UNEVIDENCED`, `PRIOR_ART_PREREG_TIMING`), no P1). Disposition: **complete**. This toy
Decision changes no hypothesis state and grants no rung, capability, growth, substrate-advantage,
retention-over-time, compositional-generalization, or physical-law credit; it only accepts the run as a valid,
reproducible development-evidence record at the stated ceiling, with the review's two P2 narrowings applied to
how the record may be read and cited.

## Independently verified

I recomputed the facts below directly from the committed `analysis.json`/`result.json`, `PREREG_W1.md`, and the
custody objects themselves, not from the Review's prose: custody binds end-to-end — the Candidate's
`work_spec_sha256`, the Review's `target_sha256`/`work_spec_sha256`, and the WorkSpec's own `object_sha256`
field all cross-match `d189d742...`/`1cf2682f...` exactly; every `content_inventory[].sha256` in the Candidate
object matches `shasum -a 256` on the live worktree file (`analysis.json` → `b0242f66...`, `result.json` →
`3f166111...`, both independently recomputed and matching), and `analysis.json`'s git blob
(`git ls-tree 238a8e8e`) matches `2f0c8d47...` as declared; `expected_environment_sha256` (WorkSpec) =
`actual_environment.sha256` (operational receipt) = `42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`,
exact match; the receipt shows `exit_code: 0`, `passed: true`, zero stderr bytes; the commit chain
`aee2d501`/`8c6de279` (world/organism/harness/PREREG) → `736d560d` (settle inventory) → `cbe43b00` (register) →
`de049b2a` (settle registration, `clean_main_seal.is_clean=true`, `status_porcelain_bytes=0`) → `238a8e8e`
(candidate: adds exactly the 5 declared artifact/receipt files) is linear and scope-clean, confirmed in `git log`
in that order. Role separation holds: author `codex-retention-sensitivity-v12-author`, producer
`codex-retention-builder-v1-4`, software reviewer `fresh-lm-core-software-referee`, this Decision's actor
`fresh-lm-core-evidence-adjudicator` as decision_maker — four distinct actors, satisfying every
`required_separations` pair the WorkSpec declares (author↔software_reviewer, producer↔software_reviewer,
producer↔decision_maker, software_reviewer↔decision_maker). Claim-ceiling text is byte-identical across the
research manifest, the WorkSpec, and `PREREG_W1.md`.

**Per-arm verdict table, independently re-derived from `analysis.json`'s per-seed rows (seeds 1–5, native role
unless noted; a Gate rung needs ALL 5 seeds, a generalization criterion needs ≥4/5):**

| Arm | R2 (5/5) | R4 (5/5) | R5 (5/5) | R6 (5/5) | Ladder (A12∧A24, 5/5) | GEN_G1 (≥4/5) | GEN_G2 (≥4/5) | mean G1 held-out | mean G2 held-out |
|---|---|---|---|---|---|---|---|---|---|
| **v06-organ (candidate)** | **true** (5/5, mean A 0.9167) | **false** (0/5, mean A-after-B 0.3014) | **false** (1/5 — only seed 5) | **false** (0/5) | **false** (A12 0/5, A24 0/5) | **true** (5/5) | **false** (0/5) | 0.9153 (~0.92) | 0.2694 (~0.27, ≈ chance 0.25) |
| kv-equal-bytes | **true** (5/5, mean A 0.9958) | false (0/5) | **true** (5/5) | false (0/5) | **true** (A12 5/5, A24 5/5) | **true** (5/5) | false (0/5) | 0.5819 (~0.58) | 0.0083 (well below chance) |
| reservoir | false (4/5 — seed 2 fails, A=0.646<0.70) | false (0/5) | false (1/5) | false (0/5) | false (A12 0/5, A24 0/5) | **true** (5/5) | false (0/5) | 0.8375 (~0.84) | 0.0333 (well below chance) |
| v06-bind | — | — | — | false (0/5) | — | (not scored a rung; mean G1 heldout 0.8389) | (mean G2 heldout 0.2403) | 0.8389 | 0.2403 |
| v05-reward | — | — | — | false (0/5) | — | (mean G1 heldout 0.3264) | (mean G2 heldout 0.1639) | 0.3264 | 0.1639 |

**GEN_G2_BEATS_DIGITAL** (candidate's held-out G2 ≥ max(KV, reservoir held-out G2) + 0.15, same seed): passes
4/5 seeds (fails only seed 3, margin 0.0833 < 0.15). Independently confirmed this is arithmetic, not
generalization: it passes only because KV (mean 0.0083) and reservoir (mean 0.0333) sit **below chance**
(0.25) — a mechanistically understood artifact (`dev_w1/README.md` §4: Hebbian/lookup accumulation over a
partial 10-of-16 covering set is provably anti-correlated with the held-out complement) — while the candidate's
own G2 held-out (0.2694) sits at chance, not at the 0.40 threshold `GEN_G2` itself requires and fails. Per the
Review's recommended wording (adopted here as the governing reading of this cell): a `GEN_G2_BEATS_DIGITAL`
pass without a `GEN_G2` pass means only that the organism's near-chance held-out accuracy exceeds the digital
baselines' below-chance accuracy, and is not itself evidence of compositional generalization or of a
substrate advantage.

**KV byte budget, independently checked against the Review's finding:** `plastic_bytes()` counts 240 P-P/L-L
pairs (3,840 of the claimed 35,600 bytes, 10.8%) that are structurally always-zero and never written by
`RewardSegEP`. The strict figure is 31,760 bytes / 120 entries, not 134 — KV is run with a budget about 12%
more generous than a strict equal-bytes reading licenses. This inflation runs in KV's favor (more capacity),
so the candidate's relative capacity/revision losses against KV (R4's forgetting margin, R5's 1/5 vs. KV's
5/5) are, if anything, slightly **overstated against the organ**, never understated — the qualitative pattern
(KV solves R2/R5/ladder by raw capacity and fails R4 by FIFO eviction and G2 by lacking compositional
structure; the organ does the reverse) is not put in question by this correction.

**Stated prior (dev seeds 101–102, `PREREG_W1.md`) vs. actual — matched on every listed criterion:** R2 PASS ✓
(dev 0.965 vs. actual mean A 0.9167, 5/5); R4 FAIL ✓ (dev A-after-B 0.29 vs. actual mean 0.3014, 0/5); R5 FAIL
✓ (dev "one seed of two" vs. actual 1/5); R6 FAIL ✓ (0/5); GEN_G1 PASS ✓ (dev 0.93–0.94 vs. actual 0.9153,
5/5); GEN_G2 "uncertain, predicted FAIL" ✓ (actual 0/5, mean 0.2694); KV/reservoir G2 below chance ✓ (actual
0.0083 / 0.0333); KV fails R4 by eviction ✓. A well-calibrated prior, honestly stated in advance of the
registered run.

## The four punches — how each is handled

1. **`ARM_FAIRNESS_BYTE_OVERCOUNT` (P2).** Independently confirmed above (12% KV overcount). Non-blocking:
   it does not reverse any pass/fail cell and runs against, not for, the candidate. Condition on future W1/
   successor runs: recompute `plastic_bytes()` over only H-incident bonds plus T (120 entries / 31,760 bytes)
   as the strict "equal plastic bytes" figure, or explicitly document that the 134-entry figure includes 240
   structurally-inert, always-zero pairs, before this comparison is used as a fairness argument in either
   direction.
2. **`GEN_G2_BEATS_DIGITAL_OVERREAD_RISK` (P2).** Independently confirmed above; this is the narrowing this
   Decision applies as governing (see the GEN_G2_BEATS_DIGITAL cell). Condition: any future citation of a
   `GEN_G2_BEATS_DIGITAL`-only pass must carry the Review's exact narrowing sentence; it may not be cited as
   compositional-generalization or substrate-advantage evidence.
3. **`PREREG_SEED103_UNEVIDENCED` (P3).** Confirmed: `PREREG_W1.md` and the manifest state design choices were
   fixed on "dev seeds 101–103," but no script, log, or result file in `artifacts/dev_w1/` shows seed 103 ever
   used — only 101 and 102 appear anywhere. Non-blocking; does not touch the registered seeds 1–5 hygiene fact
   that matters for this Decision (dev seeds, whichever exact set, are confirmed disjoint from registered
   seeds). Condition: correct "101–103" to "101–102" in `PREREG_W1.md`/the manifest, or archive seed-103
   evidence, before the next W1-family registration.
4. **`PRIOR_ART_PREREG_TIMING` (P3).** Confirmed: no `PRIOR_ART.md` existed at registration because the
   pipeline rule requiring one postdates this work. The post-hoc sweep (`PRIOR_ART_W1_POSTREG.md`, outside
   this Candidate, read for context only) is thorough and self-critical; its two flagged-but-unopened files
   (`DelayedSuccessorEligibility.lean` — toy single-address delayed-eligibility credit assignment, a different,
   simpler problem than R6's representational chaining, and self-labeled preparatory-only; `RewardCreditAlignment.lean`
   — a confirmatory diagnostic of the same reward-gated symmetric-contrast legality pattern `RewardSegEP`
   already implements) were independently read here via the Review and neither decides nor changes R4/R5/R6 or
   the reward rule. Condition on all future W1-family registrations: a `PRIOR_ART.md` sweep must be completed
   and attached **before** registration, per the now-adopted pipeline rule; this run is grandfathered because
   the rule postdates it.

None of the four punches, singly or jointly, blocks acceptance or widens the claim ceiling; the two P2 punches
narrow how two specific cells (KV's byte budget, `GEN_G2_BEATS_DIGITAL`) may be read and cited going forward.

## What this Decision establishes / does not

**Establishes:** the registered command ran exactly as specified, on the claimed environment, over the claimed
seeds, and its outputs (`analysis.json`) are exactly reproducible from the raw `result.json` (per the Review's
full, non-sampled reproduction, and independently spot-checked here against the frozen `PREREG_W1.md` criteria
by hand-deriving the R2/R4/R5/R6/GEN cells above from the raw per-seed rows, zero mismatches); on world W1 at
the frozen thresholds, organism v0.6's binding organ alone learns bandit A cleanly (R2, 5/5) and generalizes a
single-factor copy (GEN_G1, 5/5, ~0.92 held-out) well above chance and above both digital controls; it fails to
retain A after learning B (R4, 0/5), fails selective revision in 4 of 5 seeds (R5, 1/5), fails action chaining
(R6, 0/5), fails the capacity ladder (0/5 at both sizes), and fails compositional (phase-addition) held-out
generalization (GEN_G2, 0/5, mean 0.2694 ≈ chance); the KV store solves R2/R5/the ladder by raw capacity (at a
budget about 12% more generous than strict equal-bytes) and fails R4 by FIFO eviction and G2 well below chance;
the reservoir reaches the highest single-factor generalization (G1 ~0.84) but fails R2 cleanly across all 5
seeds, R4, R5, R6, and G2; the `GEN_G2_BEATS_DIGITAL` pass (4/5) is arithmetically correct but is carried
entirely by the digital arms' own below-chance anti-generalization artifact, not by the organ achieving useful
compositional generalization, which its own `GEN_G2` failure already forecloses; the stated dev prior
(seeds 101–102) matched the registered outcome (seeds 1–5) on every listed criterion; and the claim as stated
(development evidence only, max_rung 0, per-arm/per-rung results on W1, generalization bounded to this organ/
world/codes/splits) is fully supported by, and not exceeded anywhere in, the accompanying documentation.

**Does not establish:** any capability, growth, substrate-advantage (in either direction), retention-over-time,
or physical-law claim (none is asserted). It does not establish that organism v0.6's binding organ can learn B
without erasing A at the frozen thresholds — R4 fails in every seed, so on this evidence LMHYP-0009's
affirmative case is not supported by this organ on W1; this Decision changes no hypothesis state and draws no
scientific conclusion from that failure — it is recorded strictly as what the numbers show, at claim ceiling
only. It does not establish selective revision (LMHYP-0010) — R5 passes in only 1 of 5 seeds, below the
all-seeds bar; LMHYP-0010's state is unchanged (`open`). It does not establish compositional generalization for
this organ: `GEN_G2` fails 0/5 at chance level, and `GEN_G2_BEATS_DIGITAL`'s pass is, per the Review's
narrowing adopted above, evidence only of escaping the digital baselines' own anti-generalization pathology on
this covering design, not of the organ generalizing usefully. It does not establish that KV's byte-equal
premise is strictly fair (it is about 12% generous to KV, which if anything understates rather than overstates
the organ's relative disadvantage). It does not license any generalization claim beyond this organ, this
world's Fourier codes, and these exact splits, per the claim's own ceiling.

## Permitted next / not permitted

**Permitted:** citing this Decision as the accepted development-evidence, per-arm/per-rung record for
organism v0.6's binding organ on W1 at claim ceiling `nursery-w1-binding-organ` (the R2/GEN_G1 passes, the
R4/R5/R6/ladder/GEN_G2 failures, the KV and reservoir comparison findings, and the `GEN_G2_BEATS_DIGITAL`
narrowing, exactly as bounded here) in future scoping of LMHYP-0009 or LMHYP-0010; recomputing `plastic_bytes()`
on the strict H-incident-plus-T basis (120 entries) as a robustness check before citing the KV comparison as a
fairness argument; running a successor organism version or a stricter R5 protocol (`NURSERY_GROWTH_GATE_V1.md`
already specifies one) against a new W1-family Candidate with its own software review and, if credit is
sought, its own Decision.

**Not permitted:** no rung is closed or granted for any arm or seed, including the candidate's R2/GEN_G1
passes and KV's R2/R5/ladder passes; no capability, growth, substrate-advantage (either direction),
retention-over-time, compositional-generalization, or physical-law claim beyond the ceiling statement; no
change to LMHYP-0009's or LMHYP-0010's hypothesis state, claim ceiling, or any scientific/registry credit
toward either statement; `GEN_G2_BEATS_DIGITAL`'s 4/5 pass is not to be cited, on its own or without the
Review's narrowing sentence, as compositional-generalization or substrate-advantage evidence; the 134-entry/
35,600-byte KV budget is not to be cited as a strict equal-plastic-bytes comparison without noting the ~12%
overcount; no rerun, correction, or retry of this Candidate is authorized under this Decision — any successor
requires its own registration (including a pre-registration `PRIOR_ART.md`) and lawful review lineage.
