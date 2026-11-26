# Pre-lock audit: Mute-Home Part B (`bank_target = unit0_phasor`)

I worked only from the material you pasted. This session has no file-read tools and plan mode is on, so I changed nothing. Items marked **VERIFY** need a grep in `foundation-mute-home-partb`.

## Verdict

- **Committing the in-repo `bank_target` code: APPROVE-WITH-REPAIRS.** The evidence that the default (monopole) path is unchanged is strong. Seven small code repairs (C1–C7) make it safe to commit. Committing code that is off by default doesn't commit you to the prereg.
- **Locking the prereg and launching fresh seeds: HOLD (light redesign).** The analyzer has a bug where a NaN scores PASS. It also has several paths where a crashed or miswired candidate gets PASS or INCONCLUSIVE instead of FAIL. The bigger problem is that nobody has measured the design's power or its chance of meeting exposure. Rough numbers suggest an equivalent candidate would often be labelled FAIL, and about 1 run in 4 would end INCONCLUSIVE after about 330 CPU-h. All of this can be fixed with archived data and cheap runs. The only new full-scale run I suggest is one optional dev life.

## 1. What holds up

- **The default path is unchanged.**
  - Traces are byte-identical.
  - Pickle arrays are identical. The only difference is the 25-byte `bank_target` attribute.
  - An explicit `monopole` pickle has the same SHA as the default, and E6 on/off pickles share a SHA.
  - The kg16 and d32 P=2 prefixes match, and Gate seed 101 matches d1244 exactly.
  - The monopole branch is the parent expression verbatim, under the exact (non-fastmath) kernel. So identity at P=256 follows by construction, and the P=2 prefix check is enough.
- **A.4 training dynamics match Part A for all three laws.** State, bank, C, `amp_mean`, resource and filing stats are bit-identical to the Part A monkeypatch (max diff 0.0). This is the best evidence that the in-repo kernel implements the Part A math.
- **`PROBE_LOG_R0=1` is read-only.** It reads two complex scalars after `respond()`, uses no RNG and writes a separate file. The SHA match from smoke105 confirms it.
- **The statistical frame is right.** The all-must-pass (intersection-union) decision needs no multiplicity correction. A one-sided non-inferiority (NI) test is the right choice; TOST would only be needed to also claim "not better". The S9 no-switching rule is sound.

## 2. Code: patch and tests

- **C1 [MAJOR] The kernel silently falls back to power_ceiling.** The kernel's `else` branch maps any code other than 0 or 1 to `power_ceiling`. Use explicit `== 2` and raise otherwise; numba supports constant-message raises.
- **C2 [MAJOR] E2 is not tested end to end.** No test shows that these run under code 1:
  - eval copies and checkpoint `ev` copies
  - shuffled and frozen controls
  - the `read_cert` replay
  - Gate controls

  E9 only compares final training `bank_state`, and a difference in Δeval could come from training alone. Add a law-trace test:
  - Wrap `dynamics._run` to record `substrate_bank_target()` on every call.
  - Run a tiny `run_probe` with the cert on, plus a tiny Gate life and its controls.
  - Assert that every call in the unit0 arm used code 1.

  This also covers the gaps in Cohort 2 and D1.
- **C3 [MAJOR] E4 is not wired in.** No code in the patch calls `canonical_config_tag_dict`; only the test does. VERIFY where run/Gate config tags and output paths are computed. Make sure the two arms can't collide on tag, path or cache.
- **C4 [MAJOR] The guards vanish under `-O`.** Every E2/E5 guard in gate, run_probe and the analyzer is an `assert`, so `-O` or `PYTHONOPTIMIZE` removes them. Replace them with `raise`, or refuse to start when `sys.flags.optimize` is set.
- **C5 [VERIFY] The `_steps_fast` hunk is missing from the patch.** The E1 test passes only if `_steps_fast` wraps `_steps.py_func`. If it has its own body, the patch is incomplete.
- **C6 [MINOR] Substrate field placement.** The new field sits mid-dataclass, which shifts positional order; move it to the end. VERIFY there is no other `__post_init__` in the class, because a later definition would silently win. Add a direct `Substrate(bank_target="bogus")` test.
- **C7 [MINOR] `scale/event.py` and `scale/bench.py` hardcode monopole silently.** Make them raise if the organism's law isn't monopole.
- **Smaller code points:**
  - `compute_slot_target` sums only w0+w1, while the kernel sums every unit in the register. The reference is only correct when there are 2 units per register.
  - The "parent bit-equality" test compares a Python expression with itself. Real identity comes from the end-to-end runs, which is fine.
  - If |w0| is exactly 0, the target becomes 0, which is the monopole collapse again. That is measure-zero, and observed r0 is at least 0.42.
  - The legacy opt-in flag survives re-pickling. `gate.restart` refuses legacy pickles even when opted in.
  - E5 will now break other studies that load archived pickles. That is loud and intended; list the call sites.
  - `PROBE_CERT="0"` counts as true.
  - Tests should assert on error messages. The "senses" case in `test_e3` could pass on an unrelated ValueError.

## 3. Discrepancies in the identity and bridge results

- **D1 [BLOCKER] A.4 shows `all_equal: false` in all three arms.** `shuffled_equal` and `frozen_equal` are false, even for monopole against unmodified Part A.
  - Your brief says "bit-identity across all 3 arms". The JSON says trained state and eval match, but the controls do not.
  - New monopole equals the parent on smoke105 and kg16. So the likely cause is that Part A's dev harness computes the controls differently from `run_probe`.
  - Find the cause and record the actual values. If Part A's unit0 controls ran under monopole, Part A's dev null values were mislabelled.
- **D2 The JSON comparator must have an ignore-list.** `json_equal` is true for default against explicit monopole, even though `extra` should differ. Timings must be ignored too. Publish the ignore-list and confirm it doesn't hide eval, shuffled, frozen or stats.
- **D3 The candidate has never run on the Gate.** Every Gate result shown is monopole.
- **D4 Check the A.9 baseline.** The A.9 cert ran on a legacy pickle, so it must have used `allow_legacy_pickle=True`. Confirm that A32l_1303's config is the locked config.

## 4. S6: the 106-home open-loop swap

**What it shows.** The probe holds the trained body, keys, hidden trajectory, cue and noise fixed and swaps only the target law. `power_home` and r0 are identical across laws, so the bank doesn't feed back within one presentation.
- Under monopole, 67 of 106 isolated homes fall below 0.65, including 51 of 51 in the mute core. Under unit0, none do.
- This pins the collapse on the monopole target law. It also confirms the kernel works in place: under unit0 the slow bell tracks w0 (cos 0.998), and under power_ceiling it sits at phase 0 (cos 0.999).
- It shows the cancellation is real in stored hidden states: where the keys sit at δ ≈ π, |w0+w1| is much smaller than |w0|.

**Is it tautological?** Largely, yes. unit0 sets |target| = `bank_scale` by definition and the probe is open loop, so recovering ceiling amplitude is nearly guaranteed. S6 checks the implementation and the cause; it is not an efficacy test.

**Leakage.** I found none. Homes are selected by δ from the final monopole body and by presentation count. Reference homes are chosen blind to outcome, and noise streams are paired.

**What S6 cannot claim:**
- Closed-loop behaviour. Rescued bells now drive gain and the write gate on band homes, which changes learning.
- Anything about behaviour or read hygiene.
- That unit0's phase specifically matters. power_ceiling matches unit0 everywhere, so the claim is only "a target that cannot cancel is enough".
- That it holds in your scope. 70 of 106 homes are `write_keys='all'`, which is excluded, and depths are mixed. VERIFY whether the d1354 `PK*` lives used a pacemaker. In scope there are only 36 isolated and 23 natural homes.
- Independence. The 106 homes cluster in 81 lives and may overlap Part A's discovery lives, so the Clopper–Pearson bounds are optimistic.

**Risk for Cohort 1's B1(i-OL) check:**
- The margin is thin because of how the reference is normalised. unit0's isolated minimum is 0.6736. Target homes sit at a median of 0.779 under unit0 and 0.755 under power_ceiling. That floor comes from the home's role, not from cancellation: target homes are normalised against reference homes that are mostly context homes.
- The in-scope minimum is 0.7392, so a fresh target home at 0.64 would FAIL B1 for a normalisation reason.
- Fix: normalise against reference homes of the same role, or use slow_rel relative to a power_ceiling probe of the same home. That probe is free, because it isn't a trained arm.
- S6 came from a different script than the frozen analyzer; its record fields differ. Rerun the frozen `open_loop_swap_life` on the in-scope S6 lives and confirm it reproduces the numbers. S6 took about 4 minutes.

## 5. B3 and `c6_other_lit_at_end_count`

- **Legitimacy.** The amendment is fine. It comes before the lock and rests on baseline data only. But it changes what B3 means: from "the candidate reads clean" to "no worse than a baseline that isn't clean". The prereg should say so.
- **Calibration.** The 0.020 margin sits just above one life's 1.51%, while archived baselines span 0–15.3%. There is no estimate of the spread of the paired difference. The two arms diverge early (bank difference already 15.4 at P=2), so pairing buys little, and σ_Δ ≈ √2 · σ_c6.
- **Power of one NI endpoint** at n=8, one-sided α=0.05, true Δ=0, margin 0.02 (rough normal approximation; the sign-flip test is a little weaker):

  | σ_Δ | 0.01 | 0.02 | 0.03 | 0.05 | 0.07 |
  |---|---|---|---|---|---|
  | Power | ~1.0 | ~0.8 | ~0.5 | ~0.2 | ~0.15 |

  This applies to every NI endpoint (B2, two in B3, two in B4). Five endpoints at 0.8 each, if independent, give a joint power of about 0.33.
- **When many lives tie at 0.** If seven lives tie exactly, shifting by the margin buys slack:
  - One life worse by 3pp gives p = 2/256 (PASS).
  - One life worse by 5pp gives p = 9/256 (PASS).
  - One life worse by 6–7pp gives p = 30/256 (FAIL).
  - Two lives each 3pp worse give p = 10/256 (PASS).

  So the test tolerates a single life up to about 5.5pp worse. Decide whether that is acceptable.
- **Small n.** The minimum p is 1/256 one-sided (2/256 two-sided), so α=0.05 is reachable at n=8. At n=5 the test passes only if every shifted value is positive, and at n≤4 it cannot pass. The analyzer silently drops seeds whose share is `None`, so B3's n can fall below the number of valid pairs.
- **Loopholes:**
  - A NaN scores PASS (see §6).
  - `bound.holds` is never checked, only `max_column`.
  - `share_certified`, the cert's headline metric (0.955 at baseline), is not tested at all.
  - The c6 count is reported without its denominator.
- **Fix.** Set each margin from the archived spread. Add a per-life cap, for example candidate c6 share ≤ 0.153, the archived maximum. Add an NI test on `share_certified`. Require B3's n to equal the number of valid pairs. Use the three-way rule in §7.

## 6. `analyze_partb.py`

- **A1 [BLOCKER] A NaN scores PASS.** In `exact_onesided_signflip_ni`, any NaN makes every `>=` false, so `ge=0`, `p=0` and `pass_primary` is True. A correct test can never give p=0, because the unflipped arrangement always counts. Gate leak or success ratios with a zero denominator could produce NaN. Treat any non-finite value as FAIL, assert `ge ≥ 1`, and use a relative tolerance.
- **A2 [BLOCKER] `discover_cohort1_pairs` can hide a candidate crash.**
  1. The last file wins for each (seed, arm), so P=2 dev files or stale files silently replace real ones.
  2. `except: continue`, together with requiring both arms, means a crashed candidate silently drops its seed. The result is INSUFFICIENT, not the FAIL the prereg promises. If extension seeds bring the count back to 8 or more, the crash becomes invisible.
  3. It uses every seed it finds, so n is not fixed.
  4. It never checks that the two arms differ only in `bank_target`, or that P, depth, K, `noise_tag`, commit, kernel and env match.
  5. `j["extra"].get` crashes when `extra` is null.

  Fix: iterate the locked seed list and require exactly one file per (seed, arm). Require the config difference to be exactly `{bank_target}`. Keep a provenance manifest. A missing candidate run where monopole is valid counts as FAIL.
- **A3 [BLOCKER] The verdict order masks harm.** "Exposure not met → INCONCLUSIVE" and "n<8 → INSUFFICIENT" are checked before B2/B3/B4 failures, so demonstrated harm is never labelled FAIL. Exposure should only gate the B1 efficacy check.
- **A4 [BLOCKER] Cohort 2 never verifies which law ran.** `analyze_cohort2_gate` reads the mode from the directory name only. It doesn't check a `bank_target` field or that the arms actually differ. Your notes say the Gate rungs barely respond to the bells. So if the unit0 arm silently ran as monopole, Δ≡0, both NI tests give p=1/256, and B4 passes. It also uses every valid seed rather than the first 8 in locked order.
- **A5 [MAJOR] Spec and code disagree:**
  - S2's "candidate fails on a discordant pair" rule is not implemented for Cohort 1.
  - The docstring says E11 checks c6==0; the code doesn't.
  - The B1(i-OL) text in the prereg omits that the probe also sets `write_gate=None` and zeroes `amp_mean`.
- **A6 [MAJOR] Home roles are classified by modal presentation count.** At d=32 a context home that also catches fillers turns into "filler" and drops out of the B1(i-CL) check. Classify context homes by which home wins at pos==0.
- **A7 [MINOR] Smaller analyzer points:**
  - The r0 safety check (B1(ii)) uses each home's mean r0. Observed r0 runs 0.42–0.62, so it can never fire. Report the minimum r0 and the fraction of lit presentations below 0.25, and check that the r0 file isn't empty.
  - A life with no non-band context homes fails S8 via NaN. That fails safe, but is rare.
- **A8 [MINOR] Freezing the analyzer:**
  - `NEW_REPO` is hardcoded, and the "frozen" script lives in `foundation-scratch`.
  - Commit the script with the lock.
  - At runtime, assert that HEAD equals the lock commit and the tree is clean.

## 7. Design: exposure, power, cost, staging

- **Exposure is the biggest design risk.**
  - If δ were uniform, about 2.0% of homes would fall in the band (0.0633/π).
  - With about 8 context homes per life, 8 candidate lives would yield about 1.3 band context homes.
  - That gives P(at least 2) ≈ 37% at n=8, so the extension is about 63% likely.
  - At n=16, P(at least 2) ≈ 73%. That means about 27% of runs end INCONCLUSIVE after about 330 CPU-h, and the expected cost is about 270 CPU-h.
  - A32l_1303 had one band home (a filler) and no band context home, which is consistent.
  - Replace my uniform assumption with the empirical rate from archived d32 `write_keys='none'` lives.
  - Fix: pre-specify a closed-loop probe that runs the isolated unit0 probe on every band home of the candidate-trained bodies, all roles. That gives roughly 3–5× more homes and still uses geometry learned in closed loop.
- **Power and operating characteristics.**
  - Mute homes are about 2% of homes, so the expected change in eval is near zero. B2 is purely a noise test.
  - Estimate the spread from archived lives with the same seed and different `noise_tag` at the locked config. The `_t0…_t5` names in S6 suggest these exist.
  - Do this for eval, c6, `no_filler`, `share_certified`, the S8 ratio, and P(null > 0.35) for S3.
  - Build a table of P(PASS | equivalent), P(PASS | Δ = −margin) and P(exposure met).
  - Lock only if the joint P(PASS | equivalent) is at least 0.8; otherwise use the three-way rule below.
- **Use a three-way rule.**
  - PASS: unchanged.
  - FAIL: any zero-tolerance B1 or S3 failure, a crash or NaN, or significant harm (one-sided upper bound on Δ below 0).
  - INCONCLUSIVE: non-inferiority not shown, with no harm shown.

  PASS stays as strict as now, so there is no inflation of false positives.
- **Calibrate the other thresholds.** The ±15% per-life S8 bound and the zero-tolerance S3 null bound need calibration from the same replicates.
- **Gate sample size.** The Gate is cheap: n=16–24 costs 4–6 CPU-h. Extend the freshness audit to 2617 and up.
- **Extension rule.** State explicitly that if the extension runs, all valid pairs enter all endpoints. n is then set by the blinded rule, which is fine.
- **Blinding.** The exposure-only output leaks only a band-home count, which reflects geometry, not efficacy. But the blinding is purely procedural.
  - Commit the exposure-only JSON, with its SHA in LEDGER, before running full mode.
  - Make full mode refuse to run without it.
  - Assert that full mode's monopole open-loop values equal the committed ones.
- **Env and launcher.**
  - `PROBE_REQUIRE_EXACT_KERNEL` is missing from the Cohort 1 env list, so E7 is off unless the launcher sets it.
  - The Gate has no E7 at all, and `SPARSE` / `NOISE_THREAD` are not enforced.
  - The prereg's `PROBE_FINAL_PKL=1` is a file path in the code. Taken literally, every parallel run would write a file named `1`. `read_cert` expects `<run>.final.pkl`.
  - Commit the launcher, check that the paths agree, and record the env in each run JSON.
- **Cost.** The arithmetic checks out: 37,019 s × 16 = 164.5 CPU-h, and 314.6 s × 24 = 2.1 CPU-h. P=2 timings varied by about ±10%, so budget about +25% for 8-way contention and thermals on one machine.
- **Staging:**
  1. Do the pre-lock repairs, the operating-characteristics table, the law-trace test, the S6 reproduction, and a unit0 Gate dev run on seed 101 (minutes).
  2. Strongly recommended: one full-scale unit0 dev life on seed 1303. It costs about 10 CPU-h (about 6% of the budget), and it would be the candidate's first run at P=256. Set the margins from monopole data before you look at it.
  3. Lock code, analyzer, launcher and prereg in a single commit.
  4. Run the Cohort 2 Gate first. If it fails, stop; stopping only for failure doesn't inflate false positives.
  5. Run the Cohort 1 primary block, then exposure-only, then the extension if needed, then the full unblinded analysis.

## 8. Required before lock

**Code**
- C1: explicit kernel branches that raise on unknown codes.
- C2: the law-trace test.
- C3: wire E4 in and rule out path or cache collisions.
- C4: replace guard asserts with raises.
- C5: verify `_steps_fast`.
- C6: move the field to the end and check `__post_init__`.
- C7: make `scale/event.py` and `scale/bench.py` refuse a non-monopole law.

**Analyzer**
- A1: NaN/inf counts as FAIL.
- A2: locked seeds, config parity, provenance, a missing candidate counts as FAIL, and the replacement/extension order is enforced.
- A3: fix the verdict order and adopt the three-way rule (or show the power).
- A4: Cohort 2 law check, distinctness check, and seed order.
- A5: implement S2's discordance rule or delete the text.
- A6: classify context homes by pos==0 winners.

**Design and prereg**
- An operating-characteristics table from archived replicates, with each margin justified.
- An exposure fix, or an empirical P(exposure met) of at least 0.8.
- B3 fixes: n equals the number of valid pairs, check `bound.holds`, a per-life cap, a test on `share_certified`, and denominators.
- Role-matched open-loop normalisation.

**Evidence and procedure**
- Find the cause of the A.4 control mismatch (D1) and publish the comparator's ignore-list (D2).
- Lock the env: E7 in the env list and in the Gate, the real pickle path, and the launcher committed.
- Commit the exposure-only JSON before unblinding.

## 9. What a PASS would let you claim

"In the standing configuration, a cancellation-free unit-0 phasor target removes slow-bell collapse on Hopf-mute homes. This is shown open loop on k homes and closed loop on m homes, reported with Clopper–Pearson upper bounds. Recall, read hygiene and Gate behaviour are non-inferior at margin 0.02."

It would not support:
- any superiority claim
- that unit0's phase matters, as opposed to power_ceiling
- anything outside the locked scope
- that mute homes matter for behaviour