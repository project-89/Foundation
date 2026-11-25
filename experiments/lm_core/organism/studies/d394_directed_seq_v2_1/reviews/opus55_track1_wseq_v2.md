# Adversarial audit: track1_wseq_v2 (directed_seq_v2)

This is a static audit of the four pasted files only. I ran nothing and could not open other files. The imported read-only modules (`body.py`, `pacemaker.py`, `keys.py`, `substrate.py`) and `diag_seed101.py` were not in the packet, so they are **not audited**. The packet has no Lean source, so there was nothing to check there. Line numbers are my counts from the pasted text (±2). Elsewhere I cite the code's own `# 0a`…`# 8` section tags and function names.

## Verdict: **PASS-WITH-REPAIRS (dev pilot only, not promotable)**

I checked every REPORT table against the matching `results.json` key, and they agree. The core in-sample result holds on its own terms. Directed complex STDP plus the dwell gate produces ordered replay that the mouth can read correctly, and `zero`, `sym_norm` and `shuffled` fail. But one mechanism is undisclosed and carries the learning, one latent gating bug is present, and four claims are overclaimed.

---

## MUST-FIX

**M1. Undisclosed trace freeze (`bell_hold`). All W_seq and W_ctx learning depends on it.**
- Where: `_seq_steps_v2` §`# 0d`: `if not bell_hold:`. Bells freeze in race, recall, EP+ and EP− (`present_cue`, `ep_measure`: `bell_hold=True`).
- From the end of A's tune window to the start of B's tune window, the real elapsed time is recall 2.5 + EP 8.0 + gap 0.6 + race 2.5 = **13.6 tu**. Only the 0.6 tu gap runs unheld, so 95.6% of that interval is frozen.
- With γ_f = 0.75, a physically decaying trace would be |F_A| ≈ 0.89·e^(−10.2) ≈ 3e-5. That is far below `fast_floor` = 0.12, so pre = 0 and STDP learns nothing.
- The slow bell has the same problem. From P's tune to B's tune is 28.7 tu, giving s_P ≈ 0.8·e^(−0.14·28.7) ≈ 0.014, below `slow_floor` = 0.05. W_ctx would learn nothing.
- REPORT §2 writes dF/dt and ds/dt as continuous equations and never mentions the hold.
- Net effect: encoding runs on a clock about 13× compressed relative to replay. Fix one of two ways. Either (a) disclose this and derive the hold from Φ_pm in one physical schedule, or (b) show learning with traces decaying in physical time.

**M2. Gate fallback bug, and the gate measurement misses windows.**
- Code, ≈L207–216: `if pm_gate_mode == 1 and pm_active: … else: g_roll = 1.0 if seq_scale > 0.0 else 0.0`.
- Both carving re-race windows in `present_cue` call `run_window(cfg.race_steps, …, seq_scale=s_scale, pm_active=False, pm_gate_mode=1)`, so **g_roll = 1.0** there. In those windows W_seq push is live (×22), fatigue charges, and inhibition is depressed.
- Those windows pass no `power_every`, so they never reach `max_gate_seen`.
- The claim "gate exact 0.0 across every encode/EP step" is therefore not measured.
- On the Test 1 seeds the bug was inert (`end_to_end_C_max_diff_vs_zero = 0.0`). Tests 2–4 have no W=0 twin, so there it is unchecked.
- Fix: set g_roll = 0 when the pacemaker is inactive. Record every window, and count how often the carving branch fires.

**M3. "Real physical Pacemaker phase-gating" is a scripted clock, not a closed gap.**
- `set_pacemaker_phase(0.05)` teleports the clock at every `present_cue`. `free_roll` resets it to π − 195·turn. The clock is paused (`pm_active=False`) during carving.
- The free-roll windows never reach the point where the gate closes. Test 4 runs 1650 steps and ends at Φ ≈ 5.71 rad, while the gate stays on until ≈ 2π − 0.305 = 5.98. During free roll the gate therefore behaves as a delayed step function.
- The other mode switches are per-call flags, not pacemaker-derived: sensory decoupling, mouth reciprocity off, the 2.4× mouth gain, `bell_hold`, and the plasticity enable.
- Caveat §4.5 partly admits this, yet the Executive Summary says the gap is "closed". Reword the Summary.
- The bit-exact Test 1 result is a code-path identity: `eff_seq_scale = 0` means the §`# 2b` branch is skipped. Label it as an implementation invariant, not a physics result.

**M4. The boundedness claim tests nothing about the cycle.**
- `max_reg_rms_amp = sqrt(max(vstack([init_powers, pow_traj])))` is the **cue-clamped register norm at release**. It is identical across conditions:
  - Test 4, seed 101: `directed` 2.419236269780504, `scalar` …781083, `zero` …780825, `sym` …781182.
  - Per-rollout `max_amp` is 2.357 and 2.319 in all four of those conditions.
- It is also an L2 norm over 2 units ("rms" is a misnomer), compared against a per-unit rail (`AMP_MAX`) that §`# 5` enforces by clipping anyway.
- Fix: report the post-release maximum and the number of rail hits.

**M5. ">9× operating-band widening" compares different criteria.**
- With fatigue, the band is defined as register exact ≥ 96%.
- Without fatigue, register exact peaks at 76% (`"8.5"`), so on that criterion the band has zero width.
- On `reg_p4` ≥ 0.96, the no-fatigue band runs from 8.5 to 22, at least 13.5 units and open-ended.
- `seq_scale` units are also not comparable across conditions. The release gate multiplies drive by about 0.5 (a* ≈ 0.71 → rel ≈ 0.5).
- Remove the claim, or restate both bands as ratios on the same criterion.

---

## SHOULD-FIX

1. **The mouth-only metric is lenient.** Unlearned registers do not drive the mouth, so excursions into them are invisible. Examples:
   - Test 2, seed 101 `directed_complex` sample: reg `[A,B,C,D,r8]` gives mouth `[0,1,2,3]`, which counts as exact.
   - Test 4, seed 101 `zero`: `reg_hops` 0 but `mouth_hops` 2.

   This is why mouth exact (0.96) exceeds register exact (0.94). Add a joint register+mouth criterion.
2. **The `sym_norm` control under-drives each edge.** Frobenius renormalisation gives each of the 6 blocks 1.283/√6 = 0.524, or 0.707× the directed 0.741. That is about `seq_scale` 15.6, right at the knee (16 → 96/84%; 12 → 28%). Add a W + W^H control that keeps per-edge forward magnitude.
3. **Test 3's `sym_norm` is not symmetric.** It keeps the directed W_ctx (`P->B` 0.872, `Q->B` 0.0). Its hub-exit rate, 0.9639, is essentially equal to `directed_ctx`'s 0.9697. So branching is carried entirely by W_ctx, and the directed W_seq contributes forward progress only. Reframe the result, and add a variant with W_ctx symmetrised too.
4. **Pacemaker noise is not matched across conditions.** `pm_rng` is not passed, so the pacemaker channel draws from a stream that keeps advancing. `directed_complex` and `directed_complex_gain1` have identical hidden dynamics, because the mouth is one-way and sensory feedback is 0. Yet register exact differs per seed: 101 0.9 vs 1.0, 105 0.9 vs 0.8. That puts a per-seed noise floor of about ±10 points under every comparison.
5. **Hyperparameters were tuned for the treatment arm only.** `mouth_free_gain` 2.4, `MOUTH_COH_THRESH` 0.68 (the function default is 0.55), `seq_scale` and the fatigue parameters were all tuned for the directed arm; the controls inherit them. Sweep the mouth gain for both the complex and scalar arms. Sweep `hidden_from_mouth_scale` ∈ {0.1, 0.25, 0.5}. Sweep the coherence threshold.
6. **Run length is set to the chain's duration.** Test 2's 750 steps ≈ the summed mean dwells (≈ 7.5 tu). D's "dwell" of 2.30–2.64 is cut off by the window end, so "tightly stereotyped" is partly an artifact. Measure terminal hold over a long, fixed horizon.
7. **Test 4: cycling itself is not learned.** The `shuffled` organisms run clean reverse cycles (seeds 101, 104, 105 samples: `A,C,B,A,C,B…`). Sustained hopping comes from fatigue; training sets only the direction. The hop count is also capped by the window length.
8. **Mislabelled mechanism.** "Refractory fatigue" has no postsynaptic refractoriness; release *rises* with a_m. The docstring claim of "local re-entry suppression" is not implemented, and residual fatigue actually speeds re-entry.
9. **Anomaly, Test 3 seed 104.** `directed_ctx` `samples_p[0]` is **identical** to `zero` `samples_p[0]`: `[P,A,r10,Q]` with dwells `[2.68,1.06,2.36,0.08]`. `shuffled` is nearly identical. In that rollout W_seq had no effect for 6.5 tu. Log the integrated push for each hop, so each hop can be attributed to W_seq push or to spontaneous wandering.
10. **Statistics.** `np.std` uses ddof=0, and the effective n is 5 seeds, not 50 rollouts. Report seed-level confidence intervals.
11. **Test 1 recall is at ceiling (100% vs 100%), so it cannot detect anything.** The broken arm drops on only 2 of 5 seeds (0.844, 0.9375). Evaluate the broken-trained organism with gate mode 1 to separate training damage from successor intrusion at test time. Also add a leaky-gate sweep with a small non-zero floor ε, since the exact-zero clip is an idealisation.
12. **Run-script bug.** The sweep key `dmouth_exact` stores `dwell_mouth_prefix4`.
13. **Fatigue is not isolated on Test 3.** The claimed hub-skipping improvement from 19% to 1% is a v1→v2 comparison that changes several things at once. Ablate fatigue inside v2.
14. **Language.** "Closed and falsified", "eliminated", "clockwork" and "strictly bounded" do not fit a dev-pilot status.
15. **Read-only claim.** Check that `foundation-lean-integrate2` has no `__pycache__` or numba-cache writes from these imports.

---

## VERIFIED CLEAN

- **No neural nets, autograd or backprop** in either file. Imports are numpy, numba, math and the organism modules only.
- **No step counter in the dynamics.** `t` is used only in `noise[t]`, `pm_noise[t]` and `(t+1) % record_every`.
- **STDP is label-free.** `seq_plasticity` is passed only in the `present_cue` tune window, with mouth coupling 0/0 and no `target`. EP targets enter only through `ep_measure`.
- **STDP is local.** Each j←i block (§`# 0c`) uses only `state[j]/√power_reg[j]`, `fast_vec[i]` and `power_above[j]`. The Frobenius cap is per block.
- **Free roll has no input or target.** `cue=None`, `sensory_hidden_scale=0`, `feedforward_gain=0`, so `drive` is 0 and the key sums are skipped.
- **No weights change during evaluation.** `free_roll` leaves all plasticity at 0.0 and runs no EP.
- **Common random numbers in the body-noise channel.** A fresh `erng` is created per condition (seed+85000, seed+95000, seed+99000).
- **Hermitian symmetrisation is correct.** `0.5*(W + conj(transpose(W,(2,3,0,1))))`.
- **End-to-end non-interference holds on the Test 1 seeds.** `end_to_end_C_max_diff_vs_zero = 0.0` for 5/5. This is real in-sample evidence that W_seq and W_ctx learning never perturbed the encode/EP path there.
- **Status labelling is honest.** All 5 dev seeds are reported per seed with nothing dropped, and both the header and the JSON `"status"` say dev pilot.

## Numbers vs JSON

All table values match `results.json`. Some claims in the text are **not in the JSON** and cannot be verified: r_free 0.851, r_clamped ≈ 1.70, |⟨v_j, W v_i⟩| ≈ 0.999, |C_within| > 0.15, "ep_lr > 1.3 not viable", the v1 figure of 19%, and W_ctx[P,B] = 0 (only the forward direction is stored).

The code comment says the encode/EP arc reaches "~2.69 rad", but the measured end phase is 2.878. That gap is phase diffusion of about 0.155 rad SD per window. The margin to gate onset is still about 0.43 rad.

---

## Sharpest falsifier: unfreeze the clock

Rerun Tests 2–4 with `bell_hold=False` in race, recall and EP, so the traces decay in physical time. Fix the M2 bug, and use fresh preregistered seeds.

Predictions from the code's own constants:
- **At γ_f = 0.75:** W_seq ≡ 0 and W_ctx ≡ 0. The chain collapses to the `zero` control (0%), and Test 3 drops to `ctx_off` (about 63%).
- **Admissible fast-trace band:** a physical trace must keep pre(A→B) > 0 at 13.6 tu while pre(A→C) = 0 at 28.7 tu. That requires γ_f ∈ (ln 7.4 / 28.7, ln 7.4 / 13.6) ≈ **(0.070, 0.147) /tu**.
- **Slow-bell limit:** context learning needs γ_s < ln 16 / 28.7 ≈ 0.097 /tu. The current value is 0.14.

If the results survive inside those bands, the learning genuinely works on physical-time traces. If they don't, v2's sequence learning depends on a protocol-level freeze.

No file was written or run in this session: plan mode was active and no file tools were available.