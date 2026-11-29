# Independent Adversarial Audit (Round 1) — `claude-fable-5-2` (Zero-Truncation)

- **Model:** `claude-fable-5-2` (`--tools ""`, zero file/shell access)
- **Input Bundle:** `415,923` bytes (`406.2 KB`, 100% of locked source files + `REPORT.md` + `PREREG_LOCK.json` + compact 20-seed receipts)
- **Output Tokens:** `99456` (Thinking: `95025`)
- **Exact API Cost:** `$7.4627`
- **is_error:** `False`

---

# Stage 6 audit (`d422_causal_nonabelian_organism`): **PASS_WITH_NOTES**

The sealed result stands as a statement about the six preregistered contrasts: five confirmed, ST1 not confirmed, `overall_pass = false`. I found no (x,y) leak, no tunneling loophole and no statistical error. The notes limit what four of the five CONFIRMED labels can be cited for.

**Scope.** I worked only from the pasted text; this session has no file or shell tools.
- I did not re-run anything, re-hash the lock or the ten locked files, or check commit `e8108051a`.
- No plan file was written.
- Mechanism statements below come from reading the code, not from execution.

## 1. Statistics recomputed by hand

| Contrast | W− (ranked by hand) | Exact count | p | Report |
|---|---|---|---|---|
| ST1 | 60 | 2 × 51,017 = 102,034 | 0.097307 | matches (count agrees with the tabulated n=20 value; not enumerated) |
| ST2 | 24 | 2 × 751 = 1,502 | 0.001432 | matches (enumerated) |
| ST4 | 26 | 2 × 1,041 = 2,082 | 0.001986 | matches (enumerated) |
| ST3a, ST3b, ST5 | 0 | 2 | 1.907e-6 | matches |
| S3 / S4 / S8 | 16 / 3 / 1 | 338 / 10 / 4 | — | match |
| S2 (7 non-zero, ties) | — | 60/128 | 0.46875 | matches (enumerated) |
| S5 | 93 | not enumerated | 0.674 | consistent with normal approximation (~0.65) |
| DP unit check | 9.5 | 74/512 | 0.14453 | matches (enumerated) |

- **Holm:** all six adjusted values reproduce (1.1444e-5 three times, 0.0042973 for ST2 and ST4, 0.097307 for ST1).
- **BH:** all seven q-values reproduce.
- **Sign tests:** all five patterns reproduce (13/7, 15/5, 19/1, 16/4, 9/11).
- **Means and t-intervals:** means for ST1, ST4 and S5 and the intervals for ST1, ST2, ST4 and ST5 reproduce.
- **Not recomputed:** permutation p-values and bootstrap intervals.
- **ST1 sidedness:** one-sided p would be 0.0487. The lock specifies two-sided, so NOT_CONFIRMED is the correct call.

## 2. Mathematical checks

- **Bessel:** series and A&S 9.7.1 coefficients are correct for I0 and I1. At the κ = 26 switch the first omitted term is about 1e-16. Runtime κ peaks at 8.12, so only the unit check exercises the asymptotic branch.
- **EP gradcheck (`body_C`):** error ratios 3.9997 and 3.9998 are what a centred difference should give.
- **Lyapunov:** the step is at most 1.6/(8D + κmax), inside the descent bound for this convex quadratic. Zero violations is expected by theorem; the check is live.
- **BellTransport:** 4(e^(−rt) − e^(−2rt)) peaks at ln2/r with value exactly 1, so ages 3…384 are right. The normalisation is specific to ρ = 2.
- **SU(2):** αβ ends at Bloch (0, −1, 0) and βα at (1, 0, 0), separation √2. The commutator is −iσz, norm √2. The U(1) twin applies two z-rotations and ends in the same state.
- **ChiralRing:** the first-tick current is sin(π/4)·|p|² ≈ 0.82, settling near 0.92.
- **BudgetRule:** tangent projection with λ = Re⟨C,G⟩/(2‖C‖²) followed by renormalisation is correct.
- **R3 bytes:** raw `tobytes`/`frombuffer` is exact by construction.

## 3. Findings

### BLOCKING
None against the sealed verdict.

### MINOR NOTES

**ST4**
1. **The primary contrast measures memory versus amnesia, not the full stack.**
   - The Wiped arm is a brand-new organism every life.
   - S5 shows that removing the causal bridge and surprise gate changes nothing (+0.29, 9/0/11).
   - Seeds 42228 and 42230 never open the door in any of five lives, and 42228 still "wins" by +3.19.
   - The relocation target is an open corner cell, so Key→Door is not needed in lives 4–5.
   - Cite ST4 only as "byte-restored memory beats a blank slate".
2. **Metric names mislead.** `lives24_score` covers lives 2–5 and `life4_reloc_goal` covers lives 4–5. "Goals: 1.45" is out of four lives.
3. **R3 is an in-process rebuild.** The runtime check compares 3 of 19 arrays, and `exposure` and `bank_is_periodic` are not persisted. Restart is never compared with a no-restart run.

**ST5**

4. **The scrambled control is misinformation, not a neutral control.**
   - Valence sign sits in Re and the key flag in Im against a fixed reference, so a random phase turns a true message into a false one.
   - Scrambled scores −3.57, which is 3.94 below Silent.
   - The scramble itself is amplitude-preserving and Haar-uniform, as claimed.
   - Quote S8 (+4.61, 19/0/1) as the transfer effect, not +8.55.
5. **The S7 sever invariance cannot fail.** Nobody speaks to the Veteran (its ear wave is all zeros) and `mouth_broadcast` is a pure readout. The two arms execute identical arithmetic.
6. **"Zero weight copying" holds only literally.**
   - Listeners are fresh and no matrix is copied.
   - The broadcast is a tanh-squashed readout of `C_causal_bank` and per-bank means of `body_C`.
   - Channel-to-bank wiring is fixed on both ends and the bank permutation is shared.
   - The score cannot separate key/goal transfer from nutrient/toxin valence transfer.

**ST3a / ST3b**

7. **Both contrasts are algebraic consequences of the design.** Twenty seeds are near-replicates, and the p-values sit at the floor without adding evidence.
   - ST3a: the U(1) twin cannot represent order. One update of about 1.7 against T = 0.25 locks it to one side, so it scores exactly 6/12 and the difference is +1.2000 ± 0.0002.
   - ST3b: Gate − Detour is 0.4 × 8/16 = 0.2 plus tick savings.
   - Any order-preserving register would pass. This shows non-commutativity is sufficient, not necessary.
8. **`q_hat` only takes the values 0 and about 1.** `w_z` is never trained, so no phase boundary is tested. "Held-out" means new noise on the same two stimuli.
9. **The Y-fork disclosure is present but understated.**
   - I verified in code that the schedule is identical across arms and that plasticity is frozen.
   - `_maybe_step_portal_labyrinth` hard-codes arena waypoints (0.53, 0.535, 0.75, 0.83, ±0.30) and bank indices 0 and 3.
   - `begin_new_portal_trial` is an external task flag.

**ST2**

10. **Detection is endogenous, but the engine carries task priors.**
    - `bank_is_periodic` is set only from scent persistence or shock, never by the harness.
    - The shock window (−0.32, −0.05) brackets the −0.22 premature cost and excludes the −0.36 toxin.
    - The curiosity schedule assumes two patches (2.40, then 0.04).
    - Periods 34 and 102 sit on the octave ladder; the band 3/4 crossover is at 33.3 ticks.
    - ST2 runs with its own config (`n_sheets=1`, causal off).
11. **`NoTimeCells` is a clean knock-out but a weak control.** Premature penalties are routed to the disabled learner and dropped. Its curiosity gain is 0.14 against 0.04 for Intact.
12. **`SingleTimescale_1Band` differs in at least four ways.** It shares weights and bias across both patches, uses raw rather than competed features, and has different bias clips and learning-rate multipliers. S3 cannot be attributed to "one timescale".

**Cross-cutting**

13. **Several invariants cannot fail.**
    - The `W_pol` and `w_time` gradcheck cosines compare two vectors both proportional to `feat`, so they test sign only.
    - Key reward is asserted zero before it is summed.
    - Hermiticity is imposed by assignment.
    - Chiral current takes no input (0.819863 in all 20 seeds).
    - The locked-door invariant never touches Organ 1 code.
    - The 261,534 observation checks are schema checks.
14. **Observation wording is looser than the channels.**
    - Landmark orientation carries absolute heading. The world docstring denies this; the report's wording is the accurate one.
    - `door_open` is global, not local.
    - Unique beacons sit on the start, key and goal cells.
    - Shock magnitudes identify event type, and engine thresholds decode them.
15. **Report text.**
    - "Idle-Floor Proof > 0.0" is false for two control arms (−0.2273, −3.5743).
    - The headline should keep `overall_pass = false` visible.
16. **The seal is self-attested.** The fresh-file scan covers four filenames, and the disjointness scan covers literal integers and seven JSON key names.

### OBSERVATIONS
- **Organ 1:** no Stage 6 contrast shows the causal bridge is necessary (ST1 failed, S2 and S5 null).
- **Dead state:** `sheet1_open_conf_*`, `C_grid_lm[1]`, `cued_sig` and `world_to_birth_frame` are never used.
- **ST2 engagement:** five seeds have zero wait ticks, and seed 42218 has one time-cell update.
- **Tuning:** three dev seeds sit against roughly 90 hyperparameters plus many in-code constants.

### Clean
- Only sanitized consequences reach the organism.
- The goal chamber is sealed for both motion and line of sight.
- Arms share world seeds.

## 4. Why ST1 was not confirmed

- **Power:** the effect is d_z = 0.38 (1.12 / 2.97), giving about 35% power at n = 20. Roughly 60 seeds would be needed for 80%.
- **The Key is not a bottleneck for the control.** Myopic captures 2.50 keys of 3 against 2.75 (S2: 13 ties, p = 0.47).
- **Ceiling in six seeds.** Intact solved every life there and Myopic matched it within 0.35 points.
- **Intact's own failures drive the losses.** Five of the seven losses are seeds where Intact failed at least one life. Seed 42227 never opened the door.
- **Code-level causes:**
  - The arms diverge at tick 1, because the init draw depends on `n_sheets`. Life-1 discovery luck is therefore unpaired noise.
  - Myopic keeps `W_seq` route replay, with beacons on the key and goal cells. Intact writes the leg into the Key to sheet 1's matrix, which is not read while the door is closed.
  - The score adds nutrient, toxin and speed terms unrelated to the hypothesis.

## 5. Why S5 was null

- **The effect is about zero** (d_z = 0.10, median −0.24), not merely underpowered.
- **Both arms share what the score rewards:** restored valences and atlas, four nutrients, four toxins.
- **The door rarely opens:** six seeds have at most 109 sheet-1 ticks across five lives.
- **After relocation the bridge misleads.** It sends Intact to the Key and an empty chamber first.
- **The surprise gate has costly side effects.**
  - Each opening zeroes `W_seq` for the sheet and cuts exposure to 22%.
  - There are about six openings per seed, where relocation explains one or two.
  - The two seeds with the most openings (18 and 10) are the two worst S5 seeds.
  - My hand-computed correlation is about −0.36, exploratory and not significant.
- **Double ablation:** two organs are removed at once, so neither could be isolated anyway.

Two checks need no re-run, because the fields are already in `results_d422.json`:
- Pre-relocation goals per ST4 arm (`lives24_goals − life4_reloc_goal`).
- Goals and keys per ST5 naive arm.
