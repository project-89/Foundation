## R2 verdict: **REVISE: 0 Blockers / 1 Major / 6 Minors**. Not `APPROVE_WITH_SCOPING` yet.

The revision handles every R1 finding: `B1` and `B2` are fully withdrawn, `M1`–`M5` are adopted, and the 1,024× Walden arithmetic is now exact. But the revision added one new claim to the spec. It asserts a sub-nJ energy figure for a new "Architecture B", calls it proof, and the addendum lists it as having survived referee verification. Neither referee saw it, and the number leaves out a cost. Fixing it only means changing wording in two unlocked files, and I'd expect to approve on a check of that diff.

| Rung | R2 assessment |
|---|---|
| Rust core + parity | `APPROVE_WITH_SCOPING` (`M5` resolved; one wording minor, m2-R2) |
| PI-A | Resolved: withdrawn, 0 credit |
| PI-B | Resolved: withdrawn, kept only as a stability soak |
| ANALOG-A + spec | **REVISE** (M1-R2) |

### Verified live (holds)
- **Lock:** `--verify-lock` gives `verified: true, 23/23` with lock SHA `a8ceb85a…`. Recomputing all 23 hashes independently also gives 23/23.
- **Diff since `8acb0b424`:** exactly 4 paths. The spec is modified (M), and `REPORT_ADDENDUM.md` plus the 2 reviews are added (A). No Commit-2 receipt was touched.
- **`REPORT.md`:** left unchanged, with the addendum superseding it. This is the same pattern d444 and d445 use.
- **`B1` and `B2`:** zero credit for both. The quoted numbers trace to the R1 reviews: 1.05×/0.84×, and 19.11/2.70 = 7.08× and 54.86/7.85 = 6.99× slower.
- **Soak statistics match `results_d449.json`:** amplitude 1.1754, Gershgorin 0.7698, h̄ 0.1547, 5 vault round-trips on each seed, and 142,855 ticks/s, which is correctly labelled a mixed-workload rate.
- **Majors:**
  - `M1`: all three cannot-fail gates are withdrawn.
  - `M2`: the ANALOG-A Wilcoxon credit is withdrawn, and the `root_id` confound is disclosed and dropped from pass decisions.
  - `M3(a)`: β is now labelled theory only, not swept.
  - `M3(b)`: the ~10⁵× comparison is gone.
  - `M3(c)`: the boundary between pairwise K_ij emulation and the core's mean-field inhibition is stated.
  - `M4`: the energy figure that mixed Apple Silicon timing with Pi TDP is withdrawn.
  - `M5`: the only independent byte test is now correctly given as Q=I.
- **Neon M1 arithmetic is exact:**
  - 20.48–102.4 pJ per conversion.
  - 51.2–256 nJ per phase, and 102.4–512 nJ per ±β pair.
  - Architecture A total is 51.23–256.11 nJ.
- **Spec tables:** all 69 cells in §3.1–3.3 match `analog_sweep.json` to 4 decimal places. The 8-bit ADC cell at N=100 is 0.998003, so "> 0.998" holds, though narrowly.
- **Other spec numbers check out:** the 6.136 mrad LSB, σ_settle = 10.61 mrad, the β* formula, the envelope cosines 0.9977/0.9966, the cliff value 0.5178, and ANALOG-2 at 0.3260 → 0.0302 against 0.3261.

### Major
**M1-R2 (new in the revision): Architecture B's sub-nJ figure is presented as proof and as a verified deliverable.**
- **Where it appears:**
  - Spec `:100` reads "**Proves on-die analog correlation is mandatory for sub-nJ EP!**"
  - Addendum §3 item 4 lists "on-die analog correlation (50–190 pJ)" under "What Cleanly Survives Dual-Family Live Verification."
  - Architecture B did not exist in R1. Neon's M1 said the earlier sub-nJ total was invalid.
- **It leaves out the bond update.**
  - The emulated learning rule computes a full-precision contrast for each bond and requantizes it into the coupling DAC (`analog_emu.rs:530-531`).
  - Architecture B keeps "10-bit static DACs" for the couplings (spec `:97`).
  - Turning ~800 analog bond contrasts into DAC codes takes ~800 conversions per update. By the spec's own FoM, that is 16.4–81.9 nJ at 10 bits.
  - Even the original spec's "~1 pJ/bond" write cost, which the revision dropped, adds ~0.8 nJ. That brings each EP update to about 0.89–1.18 nJ.
- **d449 does not emulate Architecture B.**
  - `settle_phase_array` quantizes every oscillator phase through the ADC and computes the per-bond cosine digitally (`analog_emu.rs:243-255`). That is Architecture A.
  - The analog correlator's gain error, offset and linearity are never modelled.
  - The revised ANALOG-1 checklist also dropped the old requirement of "< 1% gain error" for the correlator.
- **It is mislabelled.** 50–190 pJ is Architecture B's whole-system total; the correlator row alone is 20–80 pJ.
- **Fix (wording only, no lock impact):**
  - Replace "Proves…" with something like: "Projection: per-sample 10-bit ADC readout cannot reach sub-nJ at 20–100 fJ/step. Architecture B's per-phase figure excludes the per-update bond readout and write-back, and d449 does not emulate it."
  - Either add a write-back row or state analog in-place updating as an open assumption.
  - Restore a correlator accuracy requirement in ANALOG-1/2.
  - In the addendum, move Architecture B out of "Survives Verification", or label it "post-R1 projection, not referee-verified".

### Minors
1. **Architecture B rounding.** The rows sum to 45–190 pJ, not ~50–190. "99.8% of budget" is really the worst-case floor (99.79%; the typical value is 99.95%), so write "≥ 99.8%".
2. **PayloadFiber preservation happens by construction.** `transport_under_so_d` copies `fiber_tag` and `invariant_fiber` straight across (`vault.rs:229-230`). Addendum §3.2 still lists "100% PayloadFiber discrete-ID preservation" as a result without saying so. The second half of my R1 m1 was not adopted.
3. **R1 m7 was reworded the wrong way.** The addendum says "continuous thresholds", but selection runs through hard thresholds: `p >= th` (`core.rs:711`) and the ReLU clamp `sq > 0.0` (`core.rs:490`). It should say "selection happens through hard thresholds; the purity scan is lexical only."
4. **Two ANALOG-2 limits are still undisclosed.** It trains and evaluates on the same 2 cues from the same φ₀ = 0.2 (`analog_emu.rs:493-506` vs `511-525`). It also tests only against the weakest null, fixed coupling. Neither addendum §2.2 nor spec §1 says so (Neon M2, third bullet; my R1 m5).
5. **Seed and verification wording.**
   - "≤ 6.44e-15 across 4 independent fresh seeds" includes 44999, which is outside the registered fresh range 44911–44930.
   - "Identical SHA-256 across all 4 tested seeds" should read "Rust and Python SHA-256 identical on each seed."
   - "Verified 25/25 Lean-4-to-silicon mapping": the declarations were verified; the silicon implications are design proposals.
6. **Inconsistent antisymmetric-mismatch bound.** Spec §2 says ≤ 1% and §5 says ≤ 0.5%. Neither is pinned by the sweep, which used a fixed 80/20 variance split, so at 10% total the antisymmetric part is ~4.5% and cos is still ≥ 0.9945. Pick one and label it a design margin.

**Nits:** the same 77,536 B appears as both "77.5 KB" and "75.7 KB" (kB vs KiB). "9 frozen JSON/receipt files" is actually 8 JSON files plus `REPORT.md`.

**Housekeeping:** I stayed read-only and ran Python with `-B`. I left no `__pycache__`, the study directory is clean, and the only ignored path is the authors' existing `living_mind_pi_rs/target/`. This session had no Write tool, so I couldn't create the plan file.
