# Stage 2B (d415) Round-2 sign-off: CONDITIONAL_PASS

The verdict is CONDITIONAL_PASS. AQ1–AQ3 reject at Holm m = 4. The tests are statistically valid and now honestly scoped, and AQ4 is properly withdrawn. What remains is in the report text and the exploratory §10. None of it changes a confirmatory decision. One of these items is a substantive error in §10C, and one is a claimed fix (m3) that wasn't actually made.

**Limits of this audit.** This session had no file tools, so I could not open anything on disk, run anything, or write the plan file. Everything below is checked against the bundle you pasted. Nothing was modified. I also don't have the Round-1 memo here, so I matched each finding ID to how the Round-2 report tags it.

## What I checked independently

- **Closed-form algebra against cell means.** I re-derived the payoff formulas and compared them with the observed values:
  - AQ1 = 4p(q−½) − 0.4 predicts Cur +0.596 and Blind −0.972. Observed: +0.594 and −0.973.
  - Low-regime Cur predicted +0.196, observed +0.197.
  - AQ4 = 2.8p(q−½) + 0.4 predicts 1.794, observed 1.777.
  - Gate − Always_Probe in the low regime: 0.8 − 1.2p(q−½) ≥ 0.20 for every agent. Observed 0.210.
- **The C1 nulls are robust.** Cur and Blind use the same planner on paired draws, so the +0.40 null for AQ4 holds however a planning miss is scored.
- **Secondary identities hold exactly:**
  - 2.12075 = 1.6325 + 0.48825
  - 0.55275 = 0.3475 + 0.20525
  - 0.10495 = ½ × 0.2099
  - 0.7835 = ½ × 1.567
- **The deduplicated m = 9 BY recomputes** to 8.09e-6.
- **Internal consistency of the partial lifts:**
  - Mean Q_anti 3.80 = (18·4 + 2·2)/20.
  - Mean Δ 1.941 = (36 + 2√2)/20.
  - Boundary-aligned accuracy 0.90 at η = 0.85 is exactly the 18 seeds that lift on both channels.
  - Gauge-fixed z-trace −0.900 = 18 seeds at −1 plus 2 seeds at 0.

## Round-1 findings

| ID | Status | Note |
|---|---|---|
| **C1** | Resolved | AQ4 withdrawn; Holm m = 4 kept, which is conservative. §10A wording issue → N3 |
| **M1** | Resolved | Formulas match the data. Negative controls hit the analytic nulls: AQ1 −0.415 (null −0.40), AQ2 ≈ 0, AQ4 +0.386 / +0.400. Seed 701 only is fine given the analytic nulls |
| **M2** | Partly | Dummy-probe structure is disclosed, but the support it cites is overstated → N2 |
| **M3** | Resolved | Exact matrix action at evaluation is disclosed. The repair dropped the outer-loop disclosure → N4 |
| **M4** | Resolved (1 seed) | Held-out ε 4.3e-10, about the same as held-in; held-out Part A ID 1.000 |
| **M5** | Resolved | Any-channel and all-channel counts are now recomputed from `per_channel` |
| **M6** | Resolved | "Dimension vs. commutant" is the right framing, given there is no SO(8) arm to compare against |
| **M7** | **Partly** | → N1 |
| **M8** | Resolved | Part C is correctly reframed as a unit check |
| **M9** | Resolved; wording | The chain "0.891 < 0.915 < 0.923 > 0.917" leaves out cfg 2 (0.921). The honest reading is a flat profile from cfg −1 to cfg 2. The useful conclusion is that SO4's E_- accuracy is 0.78–0.85 at every learning rate, so its deficit is not a calibration artifact |
| **M10** | Resolved (text level) | `.olean` present, no `sorry`, declarations found. This is a text check, not a kernel check (recommendation 1 below) |
| **m1** | Resolved | The docstring says "m = 12"; the code and report use m = 9 |
| **m2, m4, m6, m11** | Resolved | m4: the archived copy's hash is now required to match the lock |
| **m3** | **Not resolved (regressed)** | The repair added about 30 hard-coded outcome numbers, including +1.3900, +0.3379, "~34%", the M9 chain, −1.038/−0.874, 18/20, "702, 705", 0/80,993, 0.493→0.0009 and +0.8775. The docstring and the comment "zero hard-coded outcome or config numbers" are therefore false. The values match the data today, except "~34%" and "rel ≤ 1.01e-3" (the actual maximum is 1.014e-3) |
| **m5, m7–m9, n1–n6** | Resolved or disclosed | |
| **m10, m12, n7, n8** | Can't confirm | Not tagged anywhere in the Round-2 report. Please give the mapping |
| **Checks 1–5** | Pass, as evidenced | No bare `assert`s; dev files mention fresh seeds only in docstrings (`dev_sweep` uses `DEV_SEEDS=[101,102]` and `proto` uses 101/42); seed-701 determinism holds under `-O0` and `-O1` (1962 fields, difference 0); 0 NaN/Inf in 32,675 floats; Lean declarations present. If the Round-1 list was different, tell me |

## New issues in Round 2

**N1 (moderate): the §10C decomposition and its explanation are wrong as written.**
- The "pure ID gap" is exactly 4 × ΔpolID. It needs no model, because with oracle planning there are no misses. That number (+1.39) stands.
- The "pure planning gap" is bit-identical to `AQ3s_PlanAcc`. It is only valid if a planning miss scores 0.
- Under that same misses-score-0 model, the coupling term should be −4(1−p_SO4)(1−q_SO4) ≈ −4 × 0.344 × 0.348 ≈ −0.48. The report has −0.095.
- The roughly +0.38 difference means SO4 does worse than that model allows. The likely cause is planning misses landing on the toxin. Part B Blind on E_-/SO4 supports this: it is −0.874, against −p = −0.656 under the model.
- So the "~34%" sentence, which is just 1 − p_SO4, describes a mechanism that would give −0.48, not −0.095. And "+0.3379 under oracle ID" understates the planning component.
- Possible mechanism, untested: an obstructed body cannot tell g from zg, so its planning misses fall on the toxin. If so, the obstruction drives both the ID failure and the planning failure, and the two can't be cleanly separated.

**N2 (minor–moderate): AQ2's supporting evidence is overstated.**
- §10D does not "show" a max-Q advantage over random-informative probes. The difference is at most 2.5 percentage points, on seed 701 only, with no test.
- AdvNoise is a deterministic geometric step (Δ_anti = 2 > 1.7 > Δ_coset). It is learning-dependent, but it is not a behavioral result under realistic noise.
- `AQ2s_ID` is capped at about ⅓ by the 4:2 probe mix (observed 0.3315). It should carry the same M2 tag.
- The table says "see Scope §2", but the M2 qualification is actually in the executive-summary bullet.

**N3 (minor): §10A's low-regime result is forced.**
- At c = 0.6 and L = 0, Low Cur − Blind ≤ 0.5 − 0.6 = −0.10 for every possible agent, so "0/20" carries no information.
- The fixed-c interaction reduces to 3 × (toxin_blind − toxin_cur). That is the toxin-avoidance part of AQ1 and says nothing about a phase boundary.

**N4 (minor): the repair removed the old disclosure** that probes are chosen by an outer-loop argmax over a scripted 6-probe menu (4 dummy, 1 coset, 1 antipodal), and that planning is fixed at depth 2 over 4 generators. It should go back in, because the words "active questioning" and "curiosity" otherwise suggest more agency than there is.

**N5 (minor):** the locked `dev_sweep_d415.py` docstring says dev gradchecks cover `finite_beta_prod` and `ideal`. The code runs only `finite_beta_prod` (at sweep 50 and the final sweep, seed 101). Add this to the D2 list.

**N6 (minor):** `reviews/run_r1_diagnostics.py` is not in the bundle and not hashed in §9, so none of the §10 numbers can be audited.

**N7 (nits):**
- Change "exact equilibrium gradients" to "symmetric-β EP estimate, O(β²) bias". The finite-β rel errors are about 1e-4, against 1e-5 to 1e-7 for ideal.
- The viability crossover label says "both q_BY < 0.05", but the AQ3 side is a Holm p.
- The crossover label is duplicated inside the AQ3 bullet.
- Table 1B has no withdrawn marker on AQ4.
- `hi_gain_max` and `lo_gain_max` are computed and never used.

## Conditions for PASS

All of these are report or bundle changes. No rerun, no edits to locked files, and `results_d415.json` stays untouched.

1. Rewrite §10C and the AQ3 bullet according to N1. Keep "+1.39 ID gap under oracle planning" as the model-free headline. Label the planning term and the residual as dependent on the misses-score-0 model. Delete the "~34%" sentence. Ideally, add a table of Part B hit, toxin and miss rates per policy for E_-/SO4, taken from the stored results.
2. Make m3 true by deriving each number in code or checking each literal with `_require` against the computed value; or take the claim out. Also fix "m = 12" to 9 and add cfg 2 to the M9 chain.
3. Fix the wording in N2–N5.
4. Make the bundle complete:
   - Ship `run_r1_diagnostics.py` with its SHA-256, and show that it imports the locked engine and tasks.
   - Include the output of `--verify-determinism` for the repaired generator.
   - Confirm that the `report_sha256` in `provenance_check.log` matches the REPORT.md you ship.
   - If the study is under git, show that `results_d415.json` and the 5 locked files are unchanged since before Round 1.

If the regenerated REPORT.md meets these, I can sign PASS on it without another full round.

## Recommended, not required

1. Run `#print axioms` on the cited Lean declarations.
2. Disclose that `proto_dev_d415.py` ran Parts A, B and C on dev seed 101, so the task regimes were designed with sight of dev outcomes. That is legitimate, but it should be stated.
3. Mention the strengths in the report:
   - Each arm was effectively tuned on the cell where it loses. Sp2's E_- was saturated, so Sp2 was tuned on E_+; SO4's E_+ was saturated, so SO4 was tuned on E_-. That works against the crossover.
   - Within E_-, SO4 gets Part A ID 0.987 but Part B polarity-ID only 0.652.
   - Seeds 702 and 705 are exactly the two negative AdvNoise seeds and the two low Q-gap seeds. That fits the partial-lift mechanism.

## Final verdict: CONDITIONAL_PASS

- **AQ1 (+1.567, 20/0/0):** valid. It reflects the near-exact 1-hop transport the body learned.
- **AQ2 (+1.322, 20/0/0):** valid, with narrower scope. Some of it is structural (the dummy probes), and the rest comes from the learned transport.
- **AQ3 (+1.633, 20/0/0):** valid as an end-to-end architectural capacity gap. Together with the pre-registered E_+ reversal (+0.488, q_BY = 0.0014), it gives a significant crossover in opposite directions on E_- and E_+.
- **AQ4:** withdrawn. No confirmatory phase-boundary claim survives.