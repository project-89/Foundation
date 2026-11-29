# Stage 4B (`d419_resonant_maze_navigation`): Round 2 audit

**Basis.** This session had no shell or file access, so the audit is by reading and hand derivation only. I ran no code, recomputed no SHA-256, and could not inspect git or the files missing from the bundle (`results_d419.json`, `results_dev.json`, `seed_disjointness.json`, `web/`, the d414 adapter). Nothing was modified.

**Bottom line.** I found no blocking defect. The mathematics, the exact statistics, and the no-oracle and no-search claims survive independent derivation. R1's main finding stands; the addendum reports it honestly but leaves out the least favourable numbers. R1 missed a world-physics bug (a toxin knock-back can carry the agent through a wall), several structural facts that narrow the EP and MZ4 claims, and a hole left in the server hardening.

## 1. Mathematics and physics

| Item | Independent result |
|---|---|
| Field energy | `rhs` is exactly −∂E/∂ψ. The Hessian is D·L_g + diag(κ) with κ ≥ 0.065, so E is strictly convex. |
| Step bound | Gershgorin gives λ_max ≤ 8D + κ_max because g ≤ 1 everywhere. The step 1.6/(8D + κ_max) is below 2/λ_max, and with the non-negativity clamp each substep is a projected gradient step, which still descends. "0 violations in 3,152,280 substeps" is a theorem, useful only as a regression guard. "CFL" is a misnomer for the forward-Euler diffusion limit. |
| Positivity | Holds at baseline (0.18 × 4.065 = 0.73). It is lost only in toxin cores (κ > 8/3), where the clamp fires only if a cell exceeds about 17 times its neighbour mean. R1's log-spike hazard looks unreachable in practice. |
| Maximum principle | Steady ψ has no local maximum off a source. The docstring's "minima" is wrong (the addendum corrects it). The guarantee does not cover the transient field or the fatigue and toxin terms the controller follows. |
| Bessel (A&S 9.7.1) | Recurrences are correct for ν = 0 and ν = 1. Summing the neglected terms by hand at κ = 18.01 gives 5.33e-13, which predicts a log I₀ error of 5.29e-13 and a ratio error of 6.0e-14. The reported 5.294e-13 and 6.015e-14 are exactly the 13-term truncation tail. The "< 1e-13 for all κ" docstring is false for log I₀. |
| EP derivation | The nudge force, the chain rule through the demodulator, the sign of F = E + βℓ, and the Hermitian-pair factor all check. The two error ratios fit e(β) = aβ²(1 + cβ²): 3.9965 predicts 3.9991 for the next halving, and 3.9991 is reported. |

Points R1 did not make:

- **Production EP is less accurate than the gradcheck suggests.** The gradcheck relaxes to 1e-13. Production stops at 1e-6, while the nudge force is about 1e-4 to 3e-3, so production gradients carry roughly 0.03–1% relative error against the table's 0.003–0.05%.
- **The learned coupling is nearly invisible in the data.** The zero-coupling saturation amplitude solves 0.8a³ + 1.8a = 1.8 (a = 0.7850), giving κ = 4a/T = 19.625. The reported `max_ep_kappa` is 19.630, so learned coupling adds at most 0.04% to the motor phasor at its peak.
- **`max_ep_relax_res = 1.000e-06` reads as convergence.** A relaxation that hit its step cap would almost surely leave the maximum visibly above the tolerance. A count of cap hits would settle it.
- **The gradcheck never enters the κ > 18 branch.** Production does (up to 19.63); only the standalone ratio check covers it.

**What the mechanism is.**

- **Not wave diffraction.** ψ is real, non-negative and first-order in time, with no phase, interference or standing mode. The equation is screened Poisson, with decay length √(D/κ₀) ≈ 3.9 cells.
- **Exactly a planner.** The steady state satisfies ψ_u = e^(−q_u) Σ_v p_uv ψ_v + source, where p is the random walk on the conductance graph and q_u = log(1 + κ_u / (D Σ_v g_uv)). This is the linear Bellman equation of a linearly solvable MDP (Todorov), so ψ is its desirability function and climbing log ψ is its optimal policy. There is no search data structure, but it is optimal-control planning; physically it is a leaky resistor grid.
- **The whisker rule is an inverse sensor model.** It writes "occupied" at ray hits and "free" along clear rays, given exact pose. The whole stack is occupancy-grid mapping, harmonic-potential planning and reactive repulsion.
- **Fatigue is a leaky occupancy trace, not FHN.** FrozenMap (fatigue on, map off) never left the first baffle in 20/20 seeds, so fatigue alone does not back the agent out of a trap. S5's point estimates on goals and survival favour NoFatigue.
- **MZ4 routing is pre-wired.** Cue index k sets latch k, which places the source on `arm_beacons[k]`; exact arm coordinates are supplied. One bit is held and nothing is learned.

## 2. Integrity

- **Graph search:** none. I read every loop; the AST audit is lexical and could not prove this by itself.
- **Neural networks:** no library and no backprop. The 64-unit body, with trainable Hermitian couplings and reward-gated contrastive updates, is an energy-based network by the usual definition. "Zero AI/ML libraries" is true; the component is behaviourally inert here (section 3).
- **Wall leakage:** none. `observe()` touches walls only through ray casts, `step()` reads twelve observation fields, and `observe_consequence()` reads only the reward. The organism does get exact pose, exact goal coordinates through walls, and exact 8-beam ranges. It also hard-codes two world constants (the 0.020 wall-centreline offset and the 0.26 chemical range).
- **Lock:** the nine digests are internally consistent between the lock and `audit_extract.json`; I did not recompute them.
  - Lock to parity receipt is 59 s with a 24.3 s cohort inside, so lock and run were one chained pipeline.
  - The lock shows that the code that ran is the code that was hashed. It cannot show that no fresh-seed run came first.
  - `--single-seed` runs any fresh seed with no lock check, and the fresh-file scan covers only four filenames.
  - `prereg_lock_sha256` is written into the results only under `--verify-py-pyo`.
- **Seeds:** the base sets are disjoint, and so are the derived seeds (10s+k and 100s+40+t) between dev and fresh and across tasks.
- **d414:** git status at session start lists `d414…/web/css/observatory.css` and `web/js/app.js` as modified. d419 serves that directory under `/shared` and claims zero edits to d414. I could not attribute the changes.

## 3. Statistics and calibration

**Recomputed by hand, all matching:**

- All five means match.
- MZ2a Wilcoxon: W⁻ = 31.5, giving 2213 + 77 = 2290 one-sided and 4580 two-sided.
- MZ2b Wilcoxon: W⁻ = 29, giving 1739 − 86 = 1653 one-sided and 3306 two-sided.
- The three floors are at 2/2²⁰.
- Both sign tests, Holm and BH match. Holm is valid under the perfect MZ2a/MZ2b dependence.
- The DP unit check gives 74/512 (37 subsets enumerated).
- All 20 MZ1 terminal viabilities decompose exactly as 1.0 + 0.40 [+ 0.28] − 0.012·Act − 0.0025·Think with integer tick counts (Think 11–20). Twelve runs include a nutrient pickup.

**What each rung establishes:**

| Rung | Finding |
|---|---|
| MZ1 | An idle agent would pass it. Intact also beats the idle floor in 20/20 seeds (minimum 0.7315 against 0.55), post hoc. The navigation evidence is S1. |
| MZ2a/b | One contrast, and an idle agent would pass it. Against the idle floor (−0.90), Intact wins 11 and loses 9: W⁻ = 52, two-sided p ≈ 0.05 by hand, the weakest result in the study. Intact net viability is negative in 15/20 seeds. The evidence is S3, which is identical to S4. |
| MZ3 | The twin fork is fair: organism, RNG and world are deep-copied, counters are reset identically, and only the regrowth flag differs. It shows sensed map repair. In seeds 41916, 41919 and 41927 NoRegrowth also used the gap (13–19 captures), so Phase 1 had not sealed the gate there. |
| MZ4 | The ablation is clean, but the primary is affine in the error count: Δ = 0.75 × errors + c, with c between 0.07 and 0.21 in every seed. It would read 20/0/0 with zero errors. S8 is the real test. |

**MZ4's "exact chance" is forced.** 14 of 20 seeds score exactly 3/6 after the zero. Independent coin flips would give that about 6 times (P ≈ 4e-4), and the SD is 0.13 against 0.20 for a binomial. The ablated organism follows a per-seed side bias, and counterbalancing turns that into 0.500. The conclusion that the cue no longer controls choice holds.

**EP cannot affect MZ1 or MZ4 by construction.**

- Each MZ4 trial builds a fresh organism, and its only reward arrives on the tick the trial ends.
- About 380 of the 1,638 updates land on a terminating tick.
- Motor–hidden coupling is zero at birth, so 128 of 144 units are off the causal path to action until a first reward.

**Addendum completeness:**

| Topic | Honest | Missing |
|---|---|---|
| Idle floor | Yes; 0.55 and −0.90 are correct | Intact against the floor (20/20 in MZ1, 11/20 at p ≈ 0.05 in MZ2), and the 15/20 net-negative runs. `REPORT.md` still headlines 5/5 with no pointer to the addendum. The cited "§8" does not exist in `REPORT.md`. |
| MZ2b = MZ2a + 0.0025 | Yes; mechanism confirmed (1 Think + 96 Act) | S3 ≡ S4 for the same reason. |
| EP scope | Yes | The structural inertness above. "Couples the 64 body units" overstates it. |
| Display-only units | Yes, complete | Nothing. |
| MZ4 pre-wiring | Yes | The supplied arm coordinates, the forced 0.500, and the affine primary. |

Several addendum figures come from the absent results file and are unverified: `duration_s`, `n_resolved`, `n_wc_zeroed`, the cut range, and the EP count.

## 4. Server

All three fixes are present and correct by reading:

- **Body limit:** the body is counted chunk by chunk and rejected with 413 past 8 MiB.
- **Host guard:** it covers HTTP through the middleware and WebSocket before accept.
- **WebSocket errors:** the parse and command stages both catch the four exception classes and keep the socket open.

Residual gaps:

- **`1e999` bypasses the non-finite guard.** The float parser returns inf without calling `parse_constant`. In `/api/replay/load` the adapter is swapped in before the frame is serialised, and that `json.dumps(allow_nan=False)` sits outside the `try`.
  - A replay with such a number in frame 0 returns 500 but stays active.
  - `/api/snapshot` then fails, and every new WebSocket dies on its initial frame.
  - Recovery needs a second clean POST or a restart.
- **Binary frames:** a binary WebSocket frame raises `KeyError` in `receive_text` and drops that connection.
- **Malformed Origin:** `http://[` makes `urlparse` raise, giving 500 instead of 403.
- **Message size:** the 1 MiB limit is checked after receipt; uvicorn's `ws_max_size` is not set.
- **Smaller items:** a replay frame can override `"type"`, `add_wall` has no cap, `splitlines()` splits on U+2028, and a non-loopback `--host` is not refused.
- **Tests:** nothing exercises the 413 path, WebSocket Host or Origin rejection, or the new exception classes.

## 5. Further defects R1 missed

**Toxin knock-back can tunnel through walls.** The knock-back is 0.08, but an agent touching a wall sits 0.074 from its centreline. A near-perpendicular push carries the centre past the line, and `_resolve_collisions` then ejects it on the far side.

- In the labyrinth each toxin sits 0.14 from a main wall, so a wall-hugging agent level with it (within ±0.027) is in capture range and is pushed straight at the wall.
- The far side is where the next waypoint lies.
- I cannot tell whether this occurred.
- The damage is bounded: the Intact toxin-hit median is 0, so at least 11 seeds are tunnel-free. S3 in the worst case is 11 wins and 9 ties, p = 2/2¹¹ ≈ 0.001.
- MZ1, MZ3 and MZ4 are unaffected.

**The smoke test is racy.** The standalone `observatory_verification.json` says `ucup_step` 26; the copy inside `audit_extract.json` says 36; both show UI step 36. `_send_cmd` returns the first snapshot it receives, and the paused loop broadcasts one every fourth tick, so a reply can be one command stale. The embedded copy is also stale relative to the post-hardening re-run.

---

FINAL VERDICT: PASS_WITH_NOTES

BLOCKING:
None. Item 1 below would become blocking for the MZ2 capture magnitudes if the crossing check finds any event.

NON-BLOCKING:
1. Toxin knock-back tunneling in MZ2. Check it with an unlocked diagnostic that flags any tick whose displacement crosses an active wall centreline. Fix the knock-back in the next protocol.
2. The addendum omits Intact against the idle floor (MZ2: 11/20, p ≈ 0.05; 15/20 net-negative). `REPORT.md` still headlines 5/5 with no pointer, and the "§8" reference is wrong.
3. The MZ4 primary is affine in error count with a positive offset. The post-ablation 0.500 is forced by side bias and counterbalancing. Exact arm coordinates are supplied. Cite S8.
4. EP cannot affect MZ1 or MZ4, and about 380 of 1,638 updates are terminal. Production tolerance leaves up to about 1% gradient error. Add an EP-off arm next time.
5. Naming: the field is a linearly solvable MDP desirability function on an occupancy grid, not a wave. Fatigue is not FHN and shows no function (FrozenMap escapes 0/20).
6. The lock and run were one chained 59 s pipeline. `--single-seed` is unguarded. The digests were not recomputed here. Commit the lock hash before the next fresh run.
7. Server: `1e999` replay poisoning, the binary-frame `KeyError`, the malformed-Origin 500, the unset `ws_max_size`, uncapped walls, and the `"type"` override.
8. `verify_observatory.py` pairs commands and replies by arrival order. The new fix paths are untested. The embedded verification record is stale.
9. Two d414 web files show as modified in git, against the "zero edits to d414" claim. Attribute them before promotion.
10. Bessel: the 13-term truncation gives 5.3e-13 just above κ = 18 and the docstring overstates accuracy. Extend the series or raise the switch point.
11. Minor: the "CFL" label, the hard-coded world constants in the organism, and the conditional write of `prereg_lock_sha256`.