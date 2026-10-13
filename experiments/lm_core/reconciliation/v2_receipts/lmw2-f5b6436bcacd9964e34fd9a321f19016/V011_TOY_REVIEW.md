# Independent software review: lmw2-f5b6436b (NURSERY_V011_GATE_FIRST_SENTENCE_R1_R4)

Referee: fresh-lm-core-software-referee. Checkout 1f55baf3 (read-only). Candidate 54f5470f.

## Verdict: PASS (with five P2 narrowings the Decision must carry)

The registered result stands: PRIMARY = R1 and R2 and R3 and R4 passes on all 5 fresh seeds as reported. I found no custody gap, arithmetic error, leakage or PREREG/analysis mismatch. The claim as written (Rung 0, this organism, W1, pooled 5-draw evaluation, single-machine restart) is supportable. The *unqualified* sentence "learns new things without destroying old ones" is not (P2-1).

## Attacks

**1. CUSTODY_REPRODUCIBILITY: resisted.**
- No code, config or PREREG diff from registration (02aad178 / af19670c / e7e81f09) to the run head; the candidate's `changed_paths` are artifacts plus one receipt.
- sha256 of result/analysis/gate.log/timing match the candidate inventory. The receipt environment hash matches.
- Seeds 61-65 appear in no earlier registered or dev artifact (dev 101-116 and 51-55; smoke 201).
- `analyze_v011.py` rerun on result.json reproduces analysis.json byte-for-byte (sha 0912dfc8...).
- Pinned-runtime reruns (3.12.11 / numpy 2.2.6, `PYTHONHASHSEED=0`):
  - candidate r1 + r3 suites, seed 61: every float identical to result.json (only the two PIDs differ), 441 s;
  - the ORIGINAL `gate_w1.suite_bandit` at per_cue 96 on candidate/native/61: 11 of 11 keys, `revision` included, are bit-identical to the registered draw-0 values (821 s).

**2. VERDICT_ARITHMETIC: resisted.** My own script (`verdict_arith.py`, no `analyze_*` import) reproduces every rung and token.
- Near thresholds: R4 seed 61 gain_kept 0.815 = (616-180)/(715-180) trials, 608 needed of 720 (margin 8); EVIDENCE_GATE +0.0537 against 0.05; chain seed 63 0.781 (+0.6 over controls); no-hop chained 0.115-0.292 on 5/5 seeds.

**3. PREREG_FIDELITY: resisted.**
- `analyze_v011.py` implements the pooling, the all-seed rule, the thresholds, the R3 controls (< 50%), the pid check, the R5 per-cue bound (< 0.25), the frozen control, R5_SLEEP, the token definitions and the arm and suite table.
- The replicated `suite_bandit` is equivalent to W1's:
  - same call order and training RNG streams; the extra draws use their own keys;
  - candidate/native/61 at per_cue 8: all 11 legacy keys of the replica and of `gate_w1.suite_bandit` are identical;
  - at per_cue 96 the original W1 suite matches the registered values (attack 1).
- Gap (P3-1): R1 and R3 use draw 0 only.

**4. R3_GENUINENESS: resisted.**
- The restart is a separate `python -I -B` process fed only a temp pickle (organism checkpoint bytes with RNG state, plus the protocol-5 learner pickle) and the seed. The learner chain touches only `world.action_codes`; cue ids reach a write-only log.
- Memory-locus probe (seed 61, per_cue 24, reduced budget):
  - full 0.979;
  - trained organism + FRESH learner 0.9375;
  - FRESH organism + trained learner 0.25 (chance).
  - So retention lives in the serialized oscillator state, not in the learner's digital store.

**5. CANDIDATE_IMPLEMENTATION_AND_GATING: exploited (descriptive, not outcome-changing).**
- Verified against the PREREG: C_tau = 6.1303 (config); eps floor alpha^(1/2) = 0.1; own-stimulus floor max(theta_new, theta_join(n)); commit-streak eps; identity-level prototype and stale retirement; hooks default-preserving.
- Inertness (seed 61, per_cue 8, 3 runs, all `cmp`-identical): the registered V010z4 gives the same output with and without the wrapper, and the dev-chain V010z4 equals the registered one.
- Ablations are single-mechanism (`hop_enabled`, `FAMILIAR_READ`, `MERGE_AT_COMMIT`, `_eliminated`, `ALPHA = 1`); no-hop and no-familiar-read train identically to the candidate, as they should.
- **Defect (P2-3):** the wrapper patches `learners_v010_dev.langevin` and `learners_w1.langevin` only.
  - EP write settles run `learners_2s.write` -> `learners_2s.langevin`, which is unpatched, so the other registers are NOT disconnected there.
  - A spy on a short run counted 118 write settles carrying the gate mark with no wrapper, against 282 gated (episode and respond).
  - PREREG item 5 and DESIGN D59d say "every engaged settle and write".

**6. LEAKAGE_AND_ORACLES: resisted.**
- No `world.rule` or `.reward` access in any learner (the chain suite's A' phase hands the learner the revealed consequence by design). Frozen, shuffled and untrained controls sit at chance.
- Extra evaluation draws do not perturb training: the draw-0 keys are bit-identical to the draw-count-free original.
- Untrained organisms of different seeds give identical A_pre (0.2361), so the memory-reset control equals A_pre by construction (P2-4).

**7. ROBUSTNESS_INTERPRETATION: exploited.**
- Seed 61: A cue 3 falls 1.000 -> 0.233 pooled (draw 0: 0.167) during B learning, while R4 passes by 8 of 720 trials.
  - The bandit counters show 2 CUSUM reopens and 2 supersedes where only the revision's one is expected. This is the v0.10 Review P2-2 false-reopen failure the leg set out to fix.
  - The no-merge and no-elimination arms hold that cue at 0.98-0.99. The v0.10 arm held it at 0.96.
  - Seed 65 is also degraded: three A cues drop 0.09-0.14, B = 0.933, gain_kept 0.900.
- EVIDENCE_GATE_PROTECTS_RETENTION:
  - per-seed diffs +.061, +.099, +.146, +.007, -.045;
  - mean +0.0537, SE 0.034, 95% CI [-0.04, +0.15];
  - the token passes by 0.0037.
- Ablations of merge and elimination:
  - gain_kept -0.044 and -0.032 (the ablated arm retains better);
  - B +0.002 and +0.008.
  - Only familiar-read is shown to matter (B +0.151, gain_kept +0.152).
- G2 0.858 against v0.10's 0.879; A24 fails R2 on 2 of 5 seeds.

**8. GATE_CONTROL_COVERAGE (anything else): exploited.**
- GATE_SCOPED lists these must-fail controls: R2 answer-leak corruption; R4 carrier (A blocks) ablated; R3 maintenance-disabled.
- The first two were not run or disclosed; the third is disclosed and does not fail.
- R1 decodes the cue from an untrained organism, so frozen and shuffled ones would pass it too: body transmission, not adaptation.

## Punch list (full text in review_fields.json)

- **P2-1** R4 passes with A cue 3 destroyed at seed 61 (8-trial margin; false reopen recurs). No unqualified "without destroying old ones".
- **P2-2** EVIDENCE_GATE token passes by +0.0037 and is statistically indistinct; merge and elimination show no benefit. Credit only familiar-read.
- **P2-3** Gating covers wake and read settles, not EP writes. Correct the PREREG and DESIGN text. The result stands as the code ran.
- **P2-4** R3 is a persistence round-trip that cannot fail by decay; controls equal A_pre by construction; the maintenance control does not fail.
- **P2-5** R2 answer-leak and R4 carrier-ablation controls absent; R1 runs on an untrained organism. The sentence is earned for the operational PRIMARY only.
- **P3-1** R1 and R3 are single-draw. **P3-2** Selection optimism, 5/5 bound of 0.55, G2 and A24 caveats. **P3-3** Targeted review scope; one brief 3-process overlap.

No P1.

## Citable summary

On five fresh W1 seeds (61-65), the v0.11 organism passed PRIMARY = R1 and R2 and R3 and R4 on pooled 5-draw evaluation:
- cue information is decodable from the unclamped state (R1; an untrained-body check);
- A is learned (pooled 0.99; margin >= 0.67 over frozen and shuffled);
- a fresh-process restart from serialized organism + learner state keeps >= 100% of the post-learning gain (R3; controls at A_pre; maintenance-disabled also keeps it, so retention here is structural persistence, not maintenance);
- B is learned (pooled 0.93-0.99) while A keeps >= 80% of its gain (min 0.815, mean 0.936). One of six A cues was destroyed in seed 61 and several were degraded in seed 65.

The statement is bounded to this organism, W1's Fourier codes, <= 12 cues, one machine, and development-grade selection on dev seeds 101-116 and the spent seeds 51-55. It does not support any claim about the evidence gate, merge, elimination or gated writes. It carries no substrate-advantage, capacity or hardware claim. The Gate's literal sentence may be cited only as "the operational PRIMARY passed".
