# NURSERY_V07_TWO_SYSTEM Decision — organism v0.7 (segregated FAST registers + never-read archive + sleep-gated SLOW
consolidation) fails all four Gate rungs at the all-5-seeds bar (R2 2/5, R4 1/5, R5 1/5, R6 0/5); passes GEN_G1
5/5 (~0.73 held-out, well below v06-organ's ~0.95 and no-arbitration's ~0.90) and fails GEN_G2 0/5 (at chance);
CONSOLIDATION_EFFICACY_G1 passes 5/5 as a *relative* effect against matched no-replay/random-replay controls
only; BEATS_EQUAL_STORAGE_G1 fails narrowly (3/5, needs 4/5) and _G2 fails 0/5; ARCHIVE_DISCONNECTED passes 5/5
(code-reviewed and smoke-tested); GEN_G2_BEATS_DIGITAL's 5/5 pass is a below-chance-baseline artifact, not
generalization evidence; development evidence accepted at claim ceiling `nursery-v07-two-system` / max_rung 0;
no hypothesis state changes.

Accept as correct, reproducible development evidence — creditless beyond the frozen claim ceiling — the
registered run of Work `lmw2-4addaff42ff554008e40fcb3684bff3b` (display `NURSERY_V07_TWO_SYSTEM`), WorkSpec
`9d0df15c0a1573bac9e109a55d299412c2ce29c32c88abf12c7a0b4b16dc55e2` (command `RUN_NURSERY_V07_TWO_SYSTEM`,
primary hypothesis LMHYP-0012 relation `test`, secondary LMHYP-0009 and LMHYP-0010 relation `test`; claim
ceiling `nursery-v07-two-system` / max_rung 0: "Development evidence only: per-arm results of organism v0.7 and
its replay, arbitration and storage controls on world W1 at the frozen thresholds; any consolidation-efficacy or
generalization pass is bounded to this organism, this world's codes and these splits. No capability, growth,
substrate-advantage, retention-over-time, or physical-law claim"), Candidate
`9ab55bc62e5b6209b68bb03a9ac815e651469a65ae9e1033bcaab144a9b94349` (`work_spec_sha256` matches the WorkSpec's
own `object_sha256`; `clean_main_seal.is_clean: true`, `status_porcelain_bytes: 0`; four added files —
`analysis.json`, `result.json`, `timing.json`, `gate.log` — plus the operational receipt, all independently
re-hashed here against the live worktree at HEAD `23f67502` and matching `content_inventory` exactly), and
software Review `93e44fd559c997879ef8c400dac27f1b5e83d97bcdb2976f7777b9de6534eaee` (`target_sha256` matches the
Candidate's `object_sha256`, `work_spec_sha256` matches the WorkSpec's; verdict PASS; 7/9 attacks resisted, one
— `SCOPE_OVERCLAIM_AND_INTERPRETATION` — exploited yielding one **P1** punch (`P1-GEN_G2_ARTIFACT`), two **P2**
punches (`P2-R2_THIN_PRIOR`, `P2-G1_ABSOLUTE_CAVEAT`), two **P3** punches (`P3-BEATS_STORAGE_CLOSE`,
`P3-ARCHIVE_BYTE_ITEMIZATION`)). Disposition: **complete**. This Decision changes no hypothesis state and grants
no rung, capability, growth, substrate-advantage, retention-over-time, or physical-law credit; it accepts the run
as a valid, reproducible development-evidence record at the stated ceiling, with the review's P1/P2 narrowings
applied to how the record may be read and cited.

## Independently verified

I recomputed the facts below directly from the committed `analysis.json`/`result.json`/`PREREG_2S.md` and the
custody objects, not from the Review's prose. Custody binds end-to-end: the Candidate's `work_spec_sha256`, the
Review's `target_sha256`/`work_spec_sha256`, and the WorkSpec's own `object_sha256` field all cross-match
`9d0df15c...`/`9ab55bc6...` exactly. Independently re-hashed (`shasum -a 256`) all five custody-bound files at
the current checkout HEAD (`23f67502`, clean): `analysis.json` → `a357a68c...`, `result.json` → `a2c3b122...`,
`gate.log` → `9c300283...`, `timing.json` → `fd41f362...`, the operational receipt → `7219a0de...`, and the
Review report itself → `e369c960...` — every one matches the Candidate's `content_inventory[].sha256` and the
Review object's `evidence_sha256`/`report.sha256` fields exactly, with zero mismatches. `git merge-base
--is-ancestor 4166a6d4 HEAD` confirms the candidate's `prepublication_commit` is an ancestor of the current
checkout HEAD. Role separation holds: author `codex-retention-sensitivity-v12-author`, producer
`codex-retention-builder-v1-4`, software reviewer `fresh-lm-core-software-referee`, this Decision's actor
`fresh-lm-core-evidence-adjudicator` as decision_maker — four distinct actors, satisfying every
`required_separations` pair the WorkSpec declares (author↔software_reviewer, producer↔software_reviewer,
producer↔decision_maker, software_reviewer↔decision_maker).

**Token spot-check (recomputed by hand from `result.json`'s per-seed rows against `PREREG_2S.md`'s frozen
formulas, not merely re-read from `analysis.json`):**

- `CONSOLIDATION_EFFICACY_G1`, seed 1: candidate `G1_heldout` (`test_after`) = 0.75694 ≥ 0.40 floor, and
  ≥ max(no-replay, random-replay `G1_heldout`) + 0.15 = 0.45833 + 0.15 = 0.60833 → **true**, matching
  `analysis.json`. All 5 seeds hand-verified the same way → 5/5, matching `CONSOLIDATION_EFFICACY_G1_seeds: 5`.
- `BEATS_EQUAL_STORAGE_G1`: candidate `G1_heldout` vs `kv-equal-bytes G1_heldout` + 0.15, per seed: seed 1
  0.75694 ≥ 0.60417+0.15=0.75417 → true; seed 2 0.70139 ≥ 0.49306+0.15=0.64306 → true; seed 3 0.68056 <
  0.58333+0.15=0.73333 → false; seed 4 0.74306 < 0.60417+0.15=0.75417 → false; seed 5 0.78472 ≥
  0.61111+0.15=0.76111 → true. 3/5 → **false** (needs 4/5), matching `analysis.json`'s
  `BEATS_EQUAL_STORAGE_G1_seeds: 3`.
- `R2` (bandit learning, all-5-seeds): candidate per-seed R2 = false, false, true, true, false → 2/5 → **false**,
  matching `R2_all_seeds: false`.
- `GEN_G2_BEATS_DIGITAL`: candidate `G2_heldout` per seed (0.2847, 0.2569, 0.2778, 0.3333, 0.2083) each exceeds
  both `kv-equal-bytes G2_heldout` (0.0069, 0.0, 0.0069, 0.0069, 0.0139) and `reservoir G2_heldout` (0.0, 0.3333,
  0.0, 0.1667, 0.3333 — reservoir wins only on 2 of 5 seeds) by margin; 5/5 → **true**, matching `analysis.json`.
  But the candidate's own mean `G2_heldout` (0.2722) sits essentially at the 0.25 chance level, so this pass is
  driven by the digital arms' sub-chance scores, not by candidate generalization — see P1 below.

All four spot-checked tokens, plus `GEN_G1` (hand-verified for seed 1: 0.75694 ≥ 0.40 and ≥ max(frozen,
shuffled) + 0.15 = 0.3125 + 0.15 = 0.4625 → true), reproduce `analysis.json` exactly. No arithmetic or
custody discrepancy was found.

## Per-arm/per-rung verdict, candidate `v07-two-system` (seeds 1–5, native role unless noted)

| Criterion | Bar | Result | Detail |
|---|---|---|---|
| R2 (bandit) | 5/5 | **fail** (2/5) | thin 2-seed dev prior (`theta_new=0.5`) missed a near-collision address pair present in seeds 1, 5 (Review attack 3) |
| R4 (retention) | 5/5 | **fail** (1/5) | |
| R5 (revision) | 5/5 | **fail** (1/5) | |
| R6 (chaining) | 5/5 | **fail** (0/5) | |
| GEN_G1 | ≥4/5 | **pass** (5/5) | mean held-out 0.7333 — well below `v06-organ` (0.9458) and `no-arbitration` (0.900) |
| GEN_G2 | ≥4/5 | **fail** (0/5) | mean held-out 0.2722 ≈ chance (0.25) |
| CONSOLIDATION_EFFICACY_G1 | ≥4/5 | **pass** (5/5) | candidate ≥ 0.40 and ≥ max(no-replay, random-replay) + 0.15, every seed |
| CONSOLIDATION_EFFICACY_G2 | ≥4/5 | **fail** (0/5) | |
| BEATS_EQUAL_STORAGE_G1 | ≥4/5 | **fail** (3/5) | close miss, one seed short |
| BEATS_EQUAL_STORAGE_G2 | ≥4/5 | **fail** (0/5) | |
| ARCHIVE_DISCONNECTED | 5/5 | **pass** (5/5) | code-reviewed (`self.archive` never touched in `respond()`/action-selection) and smoke-tested, not only asserted |
| GEN_G2_BEATS_DIGITAL (non-headline) | ≥4/5 | **pass, narrowed** (5/5) | artifact of `kv-equal-bytes`/`reservoir` scoring below chance; not G2 generalization evidence (P1) |

## The five punches — how each is handled

1. **`P1-GEN_G2_ARTIFACT` (P1).** Independently confirmed above. `GEN_G2_BEATS_DIGITAL` passes 5/5 only because
   `kv-equal-bytes` (mean G2_heldout 0.0069) and `reservoir` (0.0333) score below the 0.25 chance level, while the
   candidate's own G2_heldout (mean 0.2722) is statistically indistinguishable from chance and its own `GEN_G2`
   token fails 0/5. This Decision adopts the Review's narrowing as governing: **`GEN_G2_BEATS_DIGITAL` must not be
   cited, on its own or without this narrowing sentence, as evidence of G2 (compositional/phase-addition)
   generalization or of a substrate advantage.** It documents only that the digital baselines anti-generalize on
   G2, not that the candidate generalizes.
2. **`P2-R2_THIN_PRIOR` (P2).** Confirmed: R2 fails 2/5 against a stated prior of P=0.8, the largest prior miss in
   the table. Root cause is a genuine, code-level property (a nearest-key addressing threshold frozen on an
   unrepresentatively easy 2-seed dev sample), not a harness or custody defect — independently corroborated by the
   Review's correlation analysis (`r=0.966` with `no-replay`, which shares the FAST subsystem; only `r=0.521` with
   `v06-organ`, flat on the same seeds) and by the clean-code cosine-similarity check (seeds 1, 5 exceed
   `theta_new=0.5` pre-noise; dev seeds 101–102 did not). Non-blocking; informs future `theta_new` calibration but
   does not reverse any pass/fail cell here.
3. **`P2-G1_ABSOLUTE_CAVEAT` (P2).** Confirmed and independently re-derived: `CONSOLIDATION_EFFICACY_G1` passing
   must be read as a *relative* result only — the candidate's absolute mean G1_heldout (0.7333) is well below
   `v06-organ` (0.9458) and `no-arbitration` (0.900). `PREREG_2S.md`'s own "descriptive expectations" predicted
   this in advance. **Any citation of the `CONSOLIDATION_EFFICACY_G1` pass must carry this caveat and must not be
   read as an unqualified "the two-system organism generalizes well" or "beats the simpler organ" claim.**
4. **`P3-BEATS_STORAGE_CLOSE` (P3).** Confirmed: `BEATS_EQUAL_STORAGE_G1` fails 3/5, one seed short of the 4/5
   bar — a close miss, not a defect. Non-blocking.
5. **`P3-ARCHIVE_BYTE_ITEMIZATION` (P3).** Confirmed: the archive's 264B/entry charge does not itemize the stored
   mask/register id separately. Not exploitable — it can only inflate the candidate's own charged footprint,
   which grows the `kv-equal-bytes` budget in the candidate's favor, never against it. Condition on future
   two-system registrations: itemize the derivation explicitly in `DESIGN.md`/prereg for audit clarity.

None of the five punches, singly or jointly, blocks acceptance or widens the claim ceiling; P1 and P2 narrow how
three specific cells (`GEN_G2_BEATS_DIGITAL`, R2, `CONSOLIDATION_EFFICACY_G1`) may be read and cited going
forward.

## Effect on LMHYP-0012 (primary), LMHYP-0009 and LMHYP-0010 (secondary), and LM-ARCHIVE-REPLAY

**LMHYP-0012** ("self-experienced episodes can consolidate without truth leakage," `state: open`,
`state_authority: reviewed_synthesis_only`, `claim_ceiling.max_rung: 3`). This run is directionally supportive of
the hypothesis's mechanism at rung 0 only: on G1, an archive of the organism's own surprising successes, replayed
in sleep under a cold-commit gate with no external answers or evaluator-defined storage, causally improved
held-out accuracy over matched no-replay and random-replay ablations on 5/5 seeds
(`CONSOLIDATION_EFFICACY_G1`), and the archive is genuinely disconnected from action-time behavior on every seed
(`ARCHIVE_DISCONNECTED`, code-reviewed, not only asserted) — so LMHYP-0012's own strongest falsifier ("replay
gains vanish... or archive ablation leaves behavior unchanged despite a claimed effect") did not fire here. But
this is one toy organism, one world, rung-0 development evidence, with the effect present only on G1 (not G2),
only relative to weak in-architecture controls (P2-G1_ABSOLUTE_CAVEAT: absolute performance is well below
simpler alternatives), with all four Gate rungs failing and `BEATS_EQUAL_STORAGE_G1` also failing. This is far
short of LMHYP-0012's own `max_rung: 3` ceiling and does not by itself constitute the kind of integrated,
synthesized result `state_authority: reviewed_synthesis_only` requires to move `state` off `open`. **LMHYP-0012
stays `open`.** This Decision records the result as one data point consistent with, but nowhere near sufficient
to close, LMHYP-0012's affirmative case; it neither refutes nor closes it.

**LMHYP-0009** ("a persistent organism can learn B without erasing A," secondary, relation `test` via R4). R4
fails at the all-5-seeds bar (1/5). This organism does not support LMHYP-0009's affirmative case on this
evidence. **LMHYP-0009 stays `open`**; this Decision changes no hypothesis state and draws no further conclusion
from the failure beyond recording it at claim ceiling.

**LMHYP-0010** ("one changed relation can be selectively revised," secondary, relation `test` via R5). R5 fails
at the all-5-seeds bar (1/5). This organism does not support LMHYP-0010's affirmative case on this evidence.
**LMHYP-0010 stays `open`**; no hypothesis state change.

**LM-ARCHIVE-REPLAY** (parent claim; `next_obligation`: "isolate replay efficacy with no-replay and random-replay
controls," `strongest_falsifier`: "...replay/no-replay/random-replay arms show no causal consolidation benefit").
This run directly executes that obligation and its falsifier did not fire for G1 (a causal consolidation benefit
was shown against both ablation controls), but did fire in substance for G2 (no benefit, at-chance) and the
candidate does not reliably beat an equal-storage exact store on G1 either. The claim's own scope note ("Foundation
has not established substrate reasoning, learned writes or replay efficacy") is unchanged by a single rung-0 toy
result; this Decision records the G1 finding as evidence toward, not fulfillment of, that obligation.

## What this Decision establishes / does not

**Establishes:** the registered command ran exactly as specified, on the claimed environment, over the claimed
seeds, with outputs reproducible byte-for-byte from `result.json` (per the Review's full reproduction and this
Decision's independent hash/ancestor verification and hand-derived token spot-checks, zero mismatches); on world
W1 at the frozen thresholds, organism v0.7 fails all four Gate rungs at the all-5-seeds bar; generalizes a
single-factor copy (GEN_G1, 5/5) at a level well below both `v06-organ` and `no-arbitration`; shows a real,
causal, relative consolidation benefit on G1 against matched no-replay/random-replay controls
(`CONSOLIDATION_EFFICACY_G1`, 5/5) while failing to reliably beat an equal-storage exact store on the same metric
(`BEATS_EQUAL_STORAGE_G1`, 3/5); shows no compositional (G2) generalization and no G2 consolidation benefit,
sitting at chance; keeps its archive genuinely disconnected from action-time behavior on every seed; and the
claim as stated (development evidence only, max_rung 0, bounded to this organism/world/codes/splits) is fully
supported by, and not exceeded anywhere in, the accompanying documentation.

**Does not establish:** any capability, growth, substrate-advantage (in either direction), retention-over-time,
or physical-law claim (none is asserted). It does not establish that the two-system organism generalizes
competitively with simpler alternatives in absolute terms on G1 — it does not, by a wide margin. It does not
establish any G2 generalization, and `GEN_G2_BEATS_DIGITAL`'s pass must not be read as such. It does not
establish that consolidation is reliable or robust — only one relative G1 metric passes; R2/R4/R5/R6 and both
G2 tokens all fail. It does not change the state of LMHYP-0012, LMHYP-0009, or LMHYP-0010, all of which remain
`open` under `reviewed_synthesis_only`.

## Permitted next / not permitted

**Permitted:** citing this Decision as the accepted development-evidence, per-arm/per-rung record for organism
v0.7 on W1 at claim ceiling `nursery-v07-two-system` (the GEN_G1 and `CONSOLIDATION_EFFICACY_G1`/
`ARCHIVE_DISCONNECTED` passes, the R2/R4/R5/R6/GEN_G2/`CONSOLIDATION_EFFICACY_G2`/`BEATS_EQUAL_STORAGE_*`
failures, and the P1/P2 narrowings, exactly as bounded here) in future scoping of LMHYP-0012, LMHYP-0009, or
LMHYP-0010; recalibrating `theta_new` against a larger, more representative dev-seed sample before the next
two-system registration (per P2-R2_THIN_PRIOR); running a successor organism version against a new W1-family
Candidate with its own software review and, if credit is sought, its own Decision.

**Not permitted:** no rung is closed or granted for any arm, seed, or token, including the candidate's GEN_G1 and
`CONSOLIDATION_EFFICACY_G1`/`ARCHIVE_DISCONNECTED` passes; no capability, growth, substrate-advantage (either
direction), retention-over-time, compositional-generalization, or physical-law claim beyond the ceiling
statement; no change to LMHYP-0012's, LMHYP-0009's, or LMHYP-0010's hypothesis state, claim ceiling, or any
scientific/registry credit toward any of the three; `GEN_G2_BEATS_DIGITAL`'s 5/5 pass is not to be cited, on its
own or without this Decision's narrowing sentence, as G2-generalization or substrate-advantage evidence;
`CONSOLIDATION_EFFICACY_G1`'s 5/5 pass is not to be cited without the absolute-performance caveat
(P2-G1_ABSOLUTE_CAVEAT); no rerun, correction, or retry of this Candidate is authorized under this Decision — any
successor requires its own registration (including a pre-registration `PRIOR_ART.md`) and lawful review lineage.
