# Audit Round 3 (final signoff): `d416_continuous_curiosity_probe`

## Verdict: **PASS WITH MINOR REVISIONS**

Every Round-2 item is resolved, and no confirmatory number moves. What's left is seven small wording and provenance-hygiene fixes. Two of them repeat, in a small way, the provenance problems this round was meant to close (m1, m2). None needs a re-audit; the coordinator can check each fix by hand. One condition sits outside the study: the study directory still has to be committed (see the end).

**Scope.** I worked only from the pasted files. I ran nothing, hashed nothing and edited nothing. The bundle minifies JSON: `PREREG_LOCK.json`, `dev_sweep_d416.json` and both disjointness files are written with `indent=2` but appear on one line. It also rounds floats (see `audit_extract.json`). So the stated byte sizes are display sizes, and I can't tie any pasted file to its SHA-256 digest. My checks are internal consistency and cross-references between files.

## What I verified independently

- **C1 / D1: I re-graded the dev gradchecks under the old rule.** I took all 48 logged dev checkpoint records in `dev_repro_summary.json` and graded them without `near_stationary` (relative pass or stationary pass only).
  - Exactly two fail: SO8 cfg 2 and cfg 3, at the E₊ final `R_tan` check. Six records carry `near_stationary=True`; the other four pass the relative test anyway.
  - That reproduces the locked `all_gc_pass` and `eligible` flags for all 12 arm × config rows.
  - This is the strongest available evidence that only the eligibility rule changed between the dev run and the lock.
  - The SO8 cfg 2 failure margin was tiny: rel 0.01507 against a limit of 0.015. The locked SO8 choice hinged on that 0.00007.
- **The new rule never decided a fresh gradcheck.** All 24 fresh Lie gradchecks in `audit_extract.json` have `near_stationary=false` on both blocks. A rule added after the dev run never decided any fresh pass/fail gate.
- **M1 / D2: the restoration is sound.** Round 2 saw `94f5199d…` in REPORT §8 while the file on disk was the overwritten 22:20:24 version. So the reference digest predates the overwrite and doesn't depend on the restoration. A restored file matching it is as good as the original, whatever method produced it.
- **M2: the artifact hashes are anchored.**
  - The diagnostics `_require` the hashes of `results_d416.json`, the replay and the restored artifact.
  - The replay hash is also stored inside `results_d416.json` (`d414_adapter_validation.replay_sha256`), so it is anchored twice.
  - The 8 lock hashes are identical across `PREREG_LOCK.json`, REPORT §8 and the diagnostics.
- **M3: the Part C numbers hold together.**
  - The proxy `(Q_anti − Q_comm)/4` reproduces from the §3 table in all six cells.
  - E₋/Sp2's Q_anti of 3.80 (not 4.0) fits the counts: in 2 of 20 seeds one channel maps z to +I. That gives z-trace −0.900, Q_anti (18·4 + 2·2)/20 = 3.80, and 18/20 all-channel faithful.
  - The obstruction argument is correct. Every non-trivial normal subgroup of an extraspecial group contains Z, so every real representation of E₋ below 8 dimensions sends z to I.
- **Arithmetic I re-ran:**
  - Both Bayes ceilings: q = Φ(0.8077) = 0.7904 and Φ(0.7615) = 0.7768.
  - The pooled 13/7 ceiling (0.7856, CC1 = 0.7925).
  - `CC3 = ½(0.85 − q)` whenever Always_Probe is the best fixed policy.
  - Deduplicated m = 7 BH/BY (H₇ = 2.5929).
  - The C2 shift of 0.012, which is 3 episodes at 4 points per flipped episode.
  - Constant q̂ = 0.72: gains of 0.88 and 0.22.
  - The SO4 bimodal count (9/20, 0.693–0.792) and its negative-E₊ count (5/20).
- **Antipode errors: two estimates, same conclusion.** If identification and planning errors are independent, the observed hits and polID give antipodal errors of about 0.12 (SO8) and 0.19 (SO4), against misses of 0.07 and 0.11. The addendum's `(1 − plan_acc) − miss` gives 0.142 and 0.275. Antipodal errors exceed misses under both methods.

## Round-2 status

| R2 item | Status |
|---|---|
| C1 | Resolved (D1). The re-grade above confirms the mechanism. |
| M1 | Resolved (D2). The wording needs fixing (m3). |
| M2 | Resolved for the artifacts. The lock manifest itself is not anchored (m1). |
| M3 | Resolved. The proxy needs a caveat (m5). |
| m1–m10 | Resolved. |

## Remaining minor revisions (none changes a number)

**m1. The lock manifest is never checked.**
- The diagnostics check the 8 locked files against `PREREG_LOCK.json`, but never check `PREREG_LOCK.json` itself.
- REPORT §8 records its hash (`8f0f82fa…`), and `results_d416.json` embeds the whole lock as `prereg_lock`.
- Add `_require(sha(PREREG_LOCK.json) == "8f0f82fa…")` and `_require(lock == res["prereg_lock"])`. Until then, the "8/8 verified" claim depends on a manifest nobody has checked.

**m2. The post-hoc disjointness file was overwritten again.**
- D2 and the diagnostics cite timestamp `22:34:19Z`. The pasted `reviews/seed_disjointness_posthoc.json` says `22:52:01Z`, 11 seconds after the diagnostics ran (`22:51:50Z`).
- The contents are otherwise the same: 4399/744, clean. But this is Round 2's M1 pattern again, in an unlocked location.
- Fix: write timestamped output files, or run the diagnostics last and `_require` the timestamp they cite.

**m3. D2 wording.**
- "Temporarily overwriting … (from 21:31:49Z to 22:20:24Z)" reads as if the overwrite lasted for that interval. In fact the original was written at 21:31:49, the overwrite happened at 22:20:24, and the restoration time isn't given. State all three.
- "Recovered verbatim" can't be literally true if the Round-1 bundle minified JSON the way this one does. The bytes must have been re-serialized (`json.dumps(…, indent=2) + "\n"` reproduces the checker's output exactly). Say how it was done. Validity is unaffected.

**m4. D1 precision.**
- (a) "Every numeric … across all 72/72 dev bodies" overstates the comparison. The locked dev JSON stores per-body values only for unseen accuracy. Train accuracy is stored as per-config means, caps as totals, and the evaluation residual as a maximum. Say what was compared.
- (b) The time the rule was added is an inference. Spawned workers may have loaded the engine before 21:27:39. Write "after the dev workers loaded the engine, before the 21:31:50 lock".
- (c) Add two facts that close the item: the old-rule re-grade (computed in code) and "no fresh gradcheck relied on `near_stationary`".
- (d) "Handicapped SO8" should be "plausibly handicapped". On dev, cfg 1 → cfg 3 moved SO8's E₋ 1-hop accuracy only from 0.902 to 0.919.

**m5. Part C wording.**
- (a) `(Q_anti − Q_comm)/4` equals the z-odd share only for exact homomorphisms. Otherwise it is a heuristic corrected for non-commutation. It is reliable where Q_comm is small (E₋/Sp2 ≈ 0, E₊/SO8 0.008) and weak where it is large (E₊/Sp2 0.968, E₋/SO4 0.532, E₋/SO8 0.383). The addendum objects to `(1 − z_tr)/2` for exactly this reason; the same caveat applies to its replacement.
- (b) "z-blind geometries" includes SO8 on E₋, but SO8 *can* represent E₋ faithfully. Its z-blindness there is learned, not geometric, and CC4's interpretation depends on that distinction. Write "z-blind learned maps".
- (c) Some "identical" labels are structural and some only hold on these data.
  - Structural: the `/4` duplicates, and CC1/CC2 being equal across the two C2 variants.
  - Hold because the gate rates were exactly 1.000 and 0.000: "`= CC1` identically", "`= 2×CC3` identically", and CC3 in the "by construction" caption.
  - Label the second group "identical on these data".
- (d) Report the antipode estimate as a range across the two methods (0.12–0.14 for SO8, 0.19–0.27 for SO4).

**m6. Provenance of the new evidence files.**
- No file in the bundle names the producer of `reviews/dev_repro_summary.json`. `run_dev_repro_c1.py` writes `dev_repro_d416.json`, whose key is `gradcheck_logs`, not `gradcheck_logs_compact`.
- The diagnostics don't hash `dev_repro_d416.json`. Name the generator and hash the file.
- The cover note says "24 dev gradcheck blocks". There are 48 checkpoint records, which is 96 U/R blocks.

**m7. Code hygiene in `run_r1_diagnostics.py`.**
- The m8 bullet computes the shuffled q̂ as `nulls['Shuffled_CC1'] and …*0 + …*0 + np.mean(…)`. The value (0.5180) is correct, but the expression is obfuscated; replace it with the plain mean.
- The docstring's "zero hardcoded prose values" is untrue. For example, "+0.548", "0.924 → 0.980", "~0.45×", "0.0120" and "0.717" are literals. All of them are correct; compute them or reword the docstring.

## Outside the study: commit before promotion

Git status shows the whole d416 directory as untracked (`?? ./`). It also confirms the untracked `../d417_zmath_working_context_curiosity/`, which explains the +3 JSON / +1 PY in the post-hoc scan.

All the post-hoc evidence (the addendum, the diagnostics, the dev reproduction and the restored artifact) lives in mutable, uncommitted files. Two of them have already been overwritten once each. The coordinator should commit or back up the directory before the DESIGN promotion, and record the commit hash in the DESIGN entry.

## What the DESIGN entry may claim

- **CC1:** probing beats rushing, +0.723 (20/0/0). Random probing also beats rushing (+0.478), so the result specific to curiosity is SNR-guided versus matched-norm random probing: **+0.245, 20/0/0**.
- **CC2:** the SNR-weighted flow avoids the noisy ridge the dish was designed to punish: +0.787 (20/0/0).
- **CC3, narrowed:** q̂ fell inside (0.5875, 0.85) on 20/20 seeds.
  - This is not evidence of a phase boundary. A constant q̂ = 0.72 gate scores identically.
  - The dish noise ceiling forces "Low: probe < blind" everywhere.
- **CC4, narrowed:** SO8 fails less badly than SO4 on E₋ and succeeds on E₊. This is confounded by parameter count (70 vs 34 per symbol) and by D1.
- **Cleanest Part C result:** the Sp2 vs SO4 double dissociation, matched on parameters (34 vs 36) **and on learning rate** (both cfg 3, unaffected by D1). It gives +1.614 (20/0/0) on E₋ and +0.690 (18/2/0) on E₊, with the SO4 caveat that its dev accuracy was still rising at the top of the learning-rate grid.
- **Do not promote:** "unconfounded phase boundary", "N3 fixed", "menu-free" for Part C, or "harmonic" / "coupled-oscillator" for Parts A and B.

I didn't write this review to disk (planning mode); the coordinator can save it as `reviews/opus_r3_review.md`.