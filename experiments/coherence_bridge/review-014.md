# CB-014 Multi-Model Adversarial Review & Certification Ledger

- **Experiment:** `CB-014` (`protocol_version: 2.0.0`, namespace `0xCB140000`, strict two-phase execution, fixed `N = 16` independent confirmatory thermal-seed worlds)
- **Pre-Run Locked Commit:** `c97c9dd1e6e1c5bb4ab68481df17229c9d75fbe2` (`pre_run_bundle_sha256 = 624db2256f46fc39d21c8933972e102038fa47a139ed25826240361275a90cdf`, C99 source SHA-256 `518908579c5bf3c46ef45667dbfaffbc34edc71336b59025bdbe6dc3b865b2eb`, `clean_git_at_run = true`)
- **Confirmatory Archive Commit:** `78c7409def9697c61865d486e66b40e89ea89c86` (`summary.json` SHA-256 `d93b078505ee4adf8ae29466ebe69deff15ad7e79ebf976a1158965356328e98`; `72` new files only — 35 JSON + 35 `.sha256` sidecars + `run-014.log` + `result-014.md` — zero modifications to locked bundle, rehearsal archives, or historical `CB-001`–`CB-013B`)
- **Formal Lean 4 Companion Pin:** `GaplessSpin2LivingGravity.lean` (`cd456874134adf027271ae421776bacbc9e8ad07cfed29abb9c98c77a11f0db8`) compiles sorry-free (`-DwarningAsError=true`, `8/8` theorems, standard axioms `[propext, Classical.choice, Quot.sound]`, zero `sorryAx`, `1,256`-byte log SHA-256 `691c693357ec55bcba10e2edabcb87770ba6e23420241d29ee47cde50b4a575f`) against pinned Foundation worktree `wt-foundation-coherence-bridge-unified` (`HEAD = 91182a9608e71e4e5f6417e0141caaf6c70080bb`).
- **Certified Verdicts:** `G0_stage1 = true` (`12/12`), `G0_stage2 = true` (`10/10`), `stage2_executed = true`, **`V1_stage1_gapless_isotropic_spin2 = PASS`**, **`V2_stage2_living_spin2_control_and_backreaction = PASS`** (`6/6` unified Holm hypotheses, `19/19` subtests `16/16`, `p_raw = 1.52587890625e-5`, `p_holm = 9.1552734375e-5 < 0.05`).

---

## 1. Pre-Run Review History (Bounded 2-Round Multi-Model Audit)

| Round | Referee | Verdict | P0 / P1 / P2 | Thread Link |
|---|---|---|---|---|
| **Pre-Run R1** | `codex / gpt-6.3-astra [xhigh]` | **`NO-GO`** | `2 P0 / 5 P1 / 3 P2` | CB-014 Pre-Run R1 Astra Audit (archived audit thread) |
| **Pre-Run R1** | `claudeAgent / claude-opus-5-5 [xhigh]` | **`GO-WITH-REVISIONS`** | `0 P0 / 4 P1 / 8 P2` | CB-014 Pre-Run R1 Opus 5.5 Audit (archived audit thread) |
| **Pre-Run R2** | `codex / gpt-6.3-astra [xhigh]` | **`GO`** | `0 P0 / 0 P1 / 5 P2` | CB-014 Pre-Run R2 Astra Final Verification (archived audit thread) |
| **Pre-Run R2** | `claudeAgent / claude-opus-5-5 [xhigh]` | **`GO`** | `0 P0 / 0 P1 / 7 P2` | CB-014 Pre-Run R2 Opus 5.5 Final Verification (archived audit thread) |

### Genuine Scientific & Statistical Defects Caught in R1 & Closed in `v2.0.0` (Verified `GO` in R2)
1. **Curved ADM gauge breakdown (`94.2%` non-TT leakage & gauge-shift sign reversal; Astra P0-1, Opus P2-1):** Switched Stage 2 to the harmonic-gauge TT-projected curved spin-2 effective wave equation (`use_lichn = 1`) with entry staggered-Fourier `P_TT` filtering, eliminating incoming spatial gauge content on live thermal backgrounds (`4.16e-17` / `5.55e-17` at `dt = 0.04` / `0.005`) and bounding non-TT $L^2$ norm (`<= 9.333%` confirmatory vs. `15%` preregistered gate).
2. **Strict two-phase Stage 1 → Stage 2 execution & elimination of deterministic pseudo-replication (Astra P0-2, Opus P1-2):** Enforced strict two-phase execution in `spin2_gapless_study.py` so `stage99_stage1` + `stage1_block_*` are evaluated conservatively against the full `M = 6` family BEFORE any Stage 2 worker is spawned; moved former deterministic `H1b`/`H1c` checks into `G0_stage1`; locked unified Holm–Bonferroni family at `M = 6`; hard-forbade `--rehearsal-stage2-dryrun` in `--confirmatory` mode.
3. **Full-energy Skyrmion (`E0 + E2 + E4`) & zero-fitted-knob blind cloak (Astra P1-2, Opus P2-6):** Added all 12 site-local quartic `qcross4` terms to `relax_skyrmion_cb14` (`rel_err = 5.60e-14`), recalibrated `g_sky = 6.0`, and set $R_{\mathrm{cloak}} = R_{\mathrm{rms}}/\sqrt{3} = 1.88846$ automatically from the relaxed Skyrmion profile with zero fitted parameters.
4. **Operational light speeds, authentic `CB-010` comparator, paired frozen-$K$ controls & Lean Theorem 5/7 strengthening (Astra P1-1, P1-3, P1-4, P1-5; Opus P1-1, P1-3, P1-4):** Added 6-direction Lebedev-26 substrate light and matched Symanzik light measurements; added authentic quasistatic `F26` `CB-010` Jensen comparator (`-5.941e-5` vs `-1.73e-17` at `F'' = 0`) alongside unnormalized `A1` vs `2 A1` prescribed TT heating; added complete CRN-paired frozen-$K$ shell and `Z = 1` controls; upgraded Lean Theorem 5 (`gamma = -1/2` DeWitt uniqueness converse + explicit `gamma = 0` ghost eigenvector `transverseTrace kh`, eigenvalue $-\|\hat{k}\|^2 < 0$) and Theorem 7 (general nonzero 4-component TT positivity), with honest bookkeeping scope labels on Theorems 6 and 8.
5. **Rehearsal provenance preservation:** All 6 disjoint pre-run rehearsal directories (`cb-014-rehearsal`, `cb-014-rehearsal-v2`, `cb-014-rehearsal-r2-gated`, `cb-014-rehearsal-r2`, `cb-014-rehearsal-r2b-gated`, `cb-014-rehearsal-r2b`) remain preserved untouched in the repository.

---

## 2. Post-Run Certification History (Fresh-Instance Independent Audits + Bit-Exact Replay)

| Referee | Verdict | P0 / P1 / P2 | Bit-Exact Deterministic Replay & Independent Checks | Thread Link |
|---|---|---|---|---|
| `codex / gpt-6.3-astra [xhigh]` | **`PASS-WITH-NOTES`** | `0 P0 / 0 P1 / 5 P2` | Replayed `stage99_stage1` (`395f + 2i`), `stage99_stage2` (`50f + 3i`), `stage1_block_01` (`21f + 1i`), `stage2_block_01` (`78f + 9i`), `stage2_block_16` (`78f + 9i`) → **`622` floats + `24` ints (`646` values), `0` bit diffs, `0.0` max abs diff**; exhaustive 36-element `12³`-BZ impulse-response FFT check (`3.66235e-15`); independent 16-block outgoing TT-reprojection diagnostic; independent `12 + 10` G0, `19/19` subtest (`304/304` block outcomes), and `30/30` descriptive-mean recomputation; byte-identical Lean 4 recompilation (`691c6933...`) | CB-014 Post-Run Astra Certification (archived audit thread) |
| `claudeAgent / claude-opus-5-5 [xhigh]` | **`PASS-WITH-NOTES`** | `0 P0 / 0 P1 / 4 P2` | Replayed all 5 targets (`stage99_stage1`, `stage99_stage2`, `stage1_block_01`, `stage2_block_01`, `stage2_block_16`) from locked commit `c97c9dd1e` in isolated `/tmp` worktree → **`646` values, `0` diffs, `0.0` max abs diff**; verified `35/35` `.sha256` sidecars, `5/5` bundle digests, `72`-file add-only archive diff, zero home paths; independently recomputed all `12 + 10` integrity checks and `19/19` subtests (`max_p_holm_diff = 0.0`); byte-verified `lean-014.log` (`691c6933...`) | CB-014 Post-Run Opus 5.5 Certification (archived audit thread) |

### Supplementary Post-Run Outgoing TT-Reprojection Diagnostic (Astra, All 16 Confirmatory Blocks)
To audit the physical impact of the `<= 9.333%` non-TT $L^2$ fraction accumulated during Stage 2 harmonic-gauge evolution, Astra independently regenerated the four monitored living `gw+` backgrounds across all 16 confirmatory blocks, verified exact reproduction of archived deflections and non-TT maxima, and projected both outgoing fields and momenta back onto the exact TT subspace before recomputing zero-drive-subtracted deflection:

| Monitored Living `gw+` Arm | Mean Absolute Relative Shift | Maximum Shift Across 16 Blocks | Sign Reversals |
|---|---:|---:|---:|
| **Anti-bowl** | `0.164%` | `0.434%` | `0 / 16` |
| **Full-E Skyrmion bowl** | `3.282%` | `5.119%` | `0 / 16` |
| **Doubled TT heating (`2 A1`)** | `2.674%` | `4.130%` | `0 / 16` |

*(Leaves every registered integrity threshold and confirmatory PASS verdict untouched; replaces the earlier `<= 1%` narrative estimate in `result-014.md`.)*

---

## 3. Complete Non-Blocking P2 Disposition Ledger (All Closed in Final `result-014.md` & `review-014.md`)

- **Pre-Run R2 P2s (Astra 5 P2, Opus 7 P2):** All documented transparently in `result-014.md` §*Transparent Methodological Disclosures* (SC+FCC normalized sixth moment along `(1,1,1)/√3` is `17/135` vs. FCC-only `4/27`; Stage 1 6-dir ADM runs on Stage 99 `c_pred_ref` while per-block runs check axial `(1,0,0)` substrate speed `0.991947 ± 0.000008`; uniform `c_local = 1` check is algebraic; `(3,2,1)` finite-wavelength GW/substrate mismatch `8.744%` at `L=48`; `max_H` updates every Verlet step vs `max_M`/`dE` every 10th step + completion; block non-TT monitor tracks 4 living `+` runs; `G0_stage1` checks `light_dE_rel < 1e-4` and `G0_stage2` checks 10 booleans in 8 groups; `F''=0` CB-010 control is 64-phase quadrature; engine header retains historical divergence-form reference while Stage 2 runs exclusively `use_lichn = 1`; `H1a` `collapse_free` overlaps `G0_stage1`).
- **Post-Run Astra P2-1 (Outgoing TT-reprojection sensitivity):** Replaced the overstated `<= 1%` narrative estimate in `result-014.md` with Astra's full 16-block outgoing TT-reprojection table (`0.164%`/`0.434%` anti-bowl, `3.282%`/`5.119%` Skyrmion bowl, `2.674%`/`4.130%` doubled TT heating, `0/16` sign reversals).
- **Post-Run Astra P2-2 (Skyrmion response coupling scope):** Updated `result-014.md` lines 34 and 106 to state explicitly that both the surfing direction and the certified `1.463×` living displacement amplification are established specifically under the inherited `CB-011` coupling convention, while invariance under alternative quartic-coupled Hamiltonians was not tested and remains open.
- **Post-Run Astra P2-3 & Opus P2-1 (Between-world scatter wording):** Replaced the blanket `1%–2%` scatter phrase in `result-014.md` with the exact distinction: `1%–2%` CV on primary bending/surfing amplitudes vs. larger relative CV on smaller differential observables (`M_def_net_100_live` `6.7%`, `gw_ou_net_100` `6.5%`, `ds_ctr_A1_live` `10.5%`, cloak residuals `12.8%–14.2%`), all comfortably inside pass margins.
- **Post-Run Astra P2-4 & Opus P2-2 (Amplification range & cloaking wording):** Corrected `result-014.md` line 26 to `38%–62%` (`1.378×–1.617×`), separated `γ = 1.00` (`2.334×`, more than doubled) from `γ = 1.15` (`1.728×`, `+73%`), and separated blind-cloak suppression (`95.78%` living vs. `95.65%` frozen `gw+`) cleanly from the `38%–62%` living amplification list.
- **Post-Run Astra P2-5 (Table rounding & ratio aggregation convention):** Fixed living anti-bowl `gw×` SD to `0.00041` (`0.00041476`), fixed `A1` `light` ratio of ensemble means to `1.497×` (`1.497451×`), and labeled the Stage 2 table header explicitly as ratios of 16-world ensemble means.
- **Post-Run Opus P2-3 (Review ledger & full-BZ FFT provenance):** Archived this `review-014.md` ledger with both the R2 (`3.88e-15`) and independent post-run (`3.66235e-15`) full-`12³`-BZ 36-component impulse-response FFT receipts clearly distinguished from Stage 99's archived 6-direction C99 symbol receipt (`1.11e-14`).
- **Post-Run Opus P2-4 (Plain-English framing):** Explicitly stated in `result-014.md` plain-English boundaries that the 16 independent worlds share identical deterministic landscapes and differ strictly in their Philox thermal seeds, and surfaced the `(3,2,1)` finite-wavelength substrate light slowing (`8–9%` at `L=48`, converging toward the continuum on finer grids) right in the plain-English section.
