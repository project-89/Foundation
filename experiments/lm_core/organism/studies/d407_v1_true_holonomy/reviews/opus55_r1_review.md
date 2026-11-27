# Independent Adversarial Audit: `d407_v1_true_holonomy`

**Scope.** I ran no tools, as you asked. I recomputed every statistic by hand from the per-seed values in `results.json`. Anything that depends on per-seed JSON fields you didn't paste is marked **UNVERIFIED** and routed to the §5A list.

---

## 0. Verdict

**PASS-WITH-REPAIRS. A narrow Round-2 sign-off is required.**

- **The preregistered machinery ran correctly.** Every exact p-value, Holm adjustment, IUT, count and mean reproduces exactly. The mechanical verdicts stand: H1 FAIL, H2 PASS, H3 PASS, H4 FAIL, H5 PASS.
- **None of the three PASSes tests what its label says.**
  - H2 shows that the gate closes. It does not show that holonomy discriminates.
  - H3 is an arm-level retention result, inflated by floor effects.
  - H5 is a router effect. It is bit-for-bit identical in both M1'+M2' arms.
- **The phasor-holonomy term has no confirmatory support.** No endpoint isolates it. "True label-free holonomy" cannot be promoted as a validated detector.
- **Two items block sign-off:**
  - A1: the v1 repo HEAD moved between the lock and the report.
  - A2: the claim block must be rewritten.
- Everything else is post-hoc tabulation from existing JSON. No verdict needs a rerun.

---

## 1. Provenance & gates

| Gate | Audit | Residual risk / finding |
|---|---|---|
| G1 | **PASS.** Lock at 02:52:17Z; first start at 02:52:30Z (+13 s). Start times show two parallel workers (286–293 and 294–300). The `verify_prereg_lock_before_fresh` interlock is implemented correctly: it refuses on any script, N4, tree or dirty-tree mismatch. | The peeking scan only sees filenames that exist now. A deleted pre-lock run can't be detected (this is inherent to the design). |
| G2 | **PASS.** All four SHAs match across lock, manifest and live files. AST assert count is 0. I cross-checked all 14 endpoint thresholds in the lock JSON against the literals in `lock_prereg.py`, whose hash the runner checked before every seed. They are identical. | The lock's own SHA (`b0b0eee…`) first appears in the post-hoc manifest. Run JSONs embed the organ, runner and tree hashes, but not the lock, `lock_prereg.py` or `generate_report.py` hashes. |
| G3 | **PASS.** Max pre-stream slot is 13 (limit 32); uncapped saturation is 0. | — |
| G4 | **PASS\*.** **Finding:** the lock records HEAD `c5195049…`, but the report's `live_head` is `0b4a46d5…`. The `organism/` tree hash is unchanged, so the v1 core is intact. | (a) G4 never checks each run's `git_head` against the lock. (b) `ls-tree` covers only `organism/*.py` and the `fast_lattice` tree. Modules imported from outside `organism/`, and gitignored build artifacts in `fast_lattice`, are not covered. **Blocking item A1.** |
| G5 | **PASS.** Bank-0 cos 0.999996 (rel_err 0.0052 ≤ 0.01); Bank-1 zero-leak passes. | N4 proves v1 bit-identity at `I_op = 0`; it says nothing about whether M1' is correct. The shared-slot zero-leak test hand-wires the graph with `_graph_dirty=False`. It exercises routing and parameter isolation, but never runs `_rebuild_graph_cache`. |
| G6 | **PASS, but misnamed.** "Triggers" are routing events. In F1 and F3, all 1,440 routed presentations had `g_comp ≈ 3e-5`. | G6 certifies that routing is non-vacuous, not that the gate is. "v1 digest changed" is guaranteed by any learning at all. |
| `-O` | Identity holds by construction (zero asserts in the four scripts), but no `-O` run was ever executed. v1 core modules were not AST-scanned. | No effect on results (runs used optimize = 0). Drop the "bit-for-bit under `-O`" claim, or actually run it. |

---

## 2. Code audit

### 2.1 Task-ID leakage: clean, with one side-effect caveat
- The organ uses only:
  - half-key slots and co-occurrence counts;
  - v1's chosen action;
  - the environment reward;
  - its own prediction.
- `world.rule` and `cue_codes` appear only in the world builders and in telemetry (`inspect_learned_tables`, `classify_action_grid_4x4`).
- **Caveat: telemetry is not read-only.** In `settled_edge_multi`, `_get_U` and `_get_R` lazily draw from `self.rng` for any bank other than 0.
  - `inspect_trigger_arbitration` runs on the live stream organism `o_s`.
  - `inspect_learned_tables` runs on `org_B` before it is forked.
- This is deterministic and leaks no labels, but telemetry can shift later bank initialisations. For d408, run all telemetry on pickled copies.

### 2.2 What M1' actually computes
The gate is

  `H_hol = cancel_min · phasor_hol_min · purity_min · live_fit_min`

where each term is a **bank-wide minimum**, and

  `g_hol = σ((H − 0.65)/0.08) · g_sep_hol`.

Before any of that, three hard early returns apply: `β1_topo < 2`, no mature edges, `β1_rew < 1`.

- **Thresholds.**
  - Opening the gate needs H ≥ 0.65, so the geometric mean of the four minima must be at least 0.898.
  - Sealing needs H ≥ 0.80, so that geometric mean must be at least 0.946.
- **`live_fit` starts out badly.**
  - `pair_ema_unbiased` is initialised to the first rewarded hit.
  - EP starts on a pair the moment it is routed, which is exactly when the operator is untrained on it. The first rewarded prediction is therefore likely a miss, so the EMA starts at 0.
  - At maturity (10 rewarded trials) that EMA is at most 1 − 0.85⁹ = 0.768. That one edge alone keeps the bank unsealable.
  - Three consecutive misses on any single edge give ≤ 0.614, which closes the **whole bank**.
  - This is a code-derived, plausible over-attenuation mechanism. It is not verified.
- **Cycle holonomy is implemented correctly.** `_find_bipartite_cycle_basis` builds a BFS tree, and parity alternation is consistent around even cycles. The `h_sq` orientation agrees with additive cancellation.
- **U(1) equivariance.** The drive is `K2·R·U` and the dynamics are phase-equivariant from zero init. So `o(u,v) = e^{i(φ_U(u)+φ_R(v))}·o₀` exactly. A bank whose training cycles really are flat must therefore generalise to test cells. That makes "sealed but G2 = 0" (§4) a genuine anomaly.
- **U5c is not "provably impossible" under the soft gate.**
  - The two plaquette phases differ by φ₁ − φ₂ = θ_{p2} − θ_{p3}.
  - So the phasor term is at most cos(Δ/2), where Δ is the angular gap between c_{p2} and c_{p3}.
  - The `g_sep` floor only requires Δ ≥ 0.8 rad. At that floor the phasor term can reach 0.92, and `g_hol` can reach about 0.97 if the other terms are near 1.
  - The impossibility theorem covers the exact predicate h₁ = h₂ = 1, not the implemented gate. The 0/360 result is empirical.

### 2.3 Which mechanism closes each benchmark (code trace)

| Benchmark | Topology | What closes it |
|---|---|---|
| U5 (6-cycle) | No C4, so no bank | Router. 0/540 factored. |
| U5_add6 | Same as U5 | Router. FN = 1.0 is a `plaquette_core` property that predates M1'. Calling it a "specificity trade-off" is mislabelled. |
| U5b | 7 edges, β1 = 2, 2 plaquettes | `cancel_min = 0`. Both plaquettes, [p0,p0;p0,p2] and [p0,p1;p3,p1], violate the row/column-equality cancellation check. |
| U5c | β1 = 2, `cancel = 1` | Phasor, purity or `live_fit`. **This is the only benchmark where the phasor term can matter.** |
| Set-A-Hard block (H2) | Pre-stream: K₂,₂, β1 = 1. Post-stream: likely β1 = 3. | Pre-stream: the structural early return. Post-stream: `cancel_min = 0`. |
| Set-A-Hard bridges | Degree 1 into the G2 core, so peeled | Router. 0/720 routed. |

The phasor term is the component that justifies the name "true holonomy". Its only diagnostic is U5c, and there the comparator flipped in just 2/15 seeds. With only 2 non-tied seeds, the smallest achievable p is 1/4. It has **zero confirmatory support**.

### 2.4 M2': what sealing does and doesn't do
- **It works when it applies.**
  - With G2's bank sealed, the u0 row of `G2_B_shared` goes to a new bank. u0 sits in both L₀ and L_k, but v′_j is only in R_k, so the pair routes to bank k with bank-scoped U_k.
  - For `SetA_bridge2`, the G2-side endpoints have open-degree 1, so they are peeled and the bridge cues are never routed.
- **Sealing is topological only.** `ep_update` never checks `bank_settled`. A settled bank stays fully plastic in W, C, U, R and in its pair statistics.
- **M2' depends on M1'.** Sealing requires M1' to certify the bank (H ≥ 0.8), so M2' protection inherits M1''s poor sensitivity. An unsealed bank merges exactly as d403 does.

**Latent defects:**
- **D1. CB mode switch (H4).** The runner resets `_open_claimed` and rebuilds, but does not clear `bank_edges[0]`. In `single` mode that set aggregated every plaquetted component, and `prev_open_edge_to_bank` then folds all of them into bank 0 — the exact merge M2' is meant to prevent. The trigger buckets (mixed = SetA = 0) suggest it didn't bite during the streams; it is unchecked for the switch itself.
- **D2.** β1 = |E| − |V| + 1 assumes each bank holds one connected component.
- **D3.** In `single` readout the metric cache is keyed by bank, not component. Baseline H_hol telemetry can therefore be stale across components (telemetry only).
- **D4.** The "distinct banks" metric counts `isdisjoint(∅, X)` as distinct.
- **D5. Comparator fidelity is untested.** The "d403" arm is a re-implementation inside this file and also inherits the `β1_topo ≥ 2` early return. It was never replayed against d403's archived numbers.

---

## 3. H2: is F3 > F4 unconfounded?

**Narrowly, yes.** Under `fixed`, `J = 1.6·g_comp`, and `g_v1 ≡ g_coh ≡ g_mat ≡ 1`. F3 and F4 differ only in `g_comp`.

**Scientifically, no:**
1. **A null gate gives the same result.**
   - F3 had mean `g_comp` 3e-5, J 5e-5, 0/1,440 flips, and a gap of exactly 0.
   - F3 cannot be told apart from "operator off". A constant `g_comp = 0` would reproduce H2a exactly.
   - What H2a measures is the harm of an ungated J = 1.6 operator: F4's gap is −0.260, with 476 flips hurting and 114 helping.
2. **The thing that closes it is not the phasor term.**
   - *Pre-stream:* the block is K₂,₂ with β1 = 1, so the gate early-returns before any content check.
   - *Post-stream:* stream cues 2–7 add the edges (A0,st1), (st1,A0), (A1,st2), (st2,A1), (st1,st1) and (st2,st2). That gives |E| = 10, |V| = 8, β1_topo = 3 and two new C4s.
   - The stream edges get at most ~9 routed updates, so they stay immature. The mature set is just the block, with β1_rew = 1. The gate then closes on `cancel_min = 0` for [p0,p0;p0,p2].
   - Both paths log `cancel_min = 0.0`, and `beta1_topo` isn't aggregated, so existing telemetry can't separate them. Either way, it's structural or cancellation, never phasor.
3. **The "Hard" part never ran.** Bridge cues 0 and 1 were routed 0/720 times in every cell. The effective test is a 4-cue block that violates cancellation.
4. **M1' adds nothing over the arbitration it was meant to supplement.**
   - F1 and F3 have **identical per-seed accuracies in 15/15 seeds**, so H2b duplicates H2a and the IUT is degenerate.
   - F1 vs F2: Δ = +0.0014, 1/1/13, p = 2/4.
   - The `full_local` bundle alone already closes the operator (mean `g_v1` 0.050, J 0.065). F2 > F4 even has the smaller p (3/32768).
5. **There is no selectivity control.**
   - No Latin-valid block was tested.
   - On valid second banks, M1' opens about 1/15 of the time: `G2B_disj` mean 0.071, `G2_B_shared` accuracy 0.277.
   - The only possible within-organism selectivity evidence is F3's `G2_test_acc_post_live`, which is in the JSON but not reported.
6. **Naming.** "g_v1 main effect" is actually the `full_local` bundle (`g_v1·g_coh·g_mat`).

---

## 4. H3: non-vacuity and floor effects

**Topology entry is non-vacuous.** d403 merged in 15/15 seeds (distinct banks 0/15), and the code trace confirms both worlds enter G2's 2-core in the full graph.

**The outcome depends on the baseline:**
- **Base B rarely learned G2.** G2_pre was exactly 0.000 in seeds 288, 289, 290, 294, 297 and 298, and about 0.17 in 291 and 295. In those seeds ΔG2 ≥ 0 is guaranteed, because there is nothing to lose.
- **The comparator had learned G2 in two of those seeds.** Its deltas were −0.42/−0.83 in 288 and −1.00/−0.77 in 298, and those seeds contribute pure floor-artifact wins.
- **The real signal is post-hoc and small.** On the six seeds where B's G2_pre ≥ 0.9 (286, 287, 292, 296, 299, 300):
  - B's Δ is 0 in 11 of 12 cases (one −1/144);
  - D's Δ is negative in 12/12;
  - H3a and H3b are each 6/0/0, exact p = 1/64.
  - This is n = 6 and not confirmatory. It still needs D's G2_pre on those seeds confirmed ≥ 0.9.
- **Stability came at the cost of plasticity.** `G2_B_shared` accuracy was 0.277 (chance 0.25) versus 0.396 for d403.
- **The distinct-bank count doesn't fit.** 12/15 distinct requires bank 0 to have been sealed in at least 12 seeds, yet only 6 learned G2. Given U(1) equivariance, either the gate later decertified (the seal latch persists) or the D4 loophole fired. This needs the A5 cross-tab.

---

## 5. Root causes of the H1 and H4 failures

### H1
**It fails on three independent counts:**
- Holm p = 0.326;
- G2_pre mean 0.451 < 0.55;
- `G2B_disj` mean 0.071 < 0.40.

**H1a could never have passed.** With only 5 non-tied seeds, its p is floored at 1/32. Sitting at Holm rank 4, that becomes 0.0625. Given the comparator's 5/15 fresh-seed base rate, H1a was underpowered by design.

**"H_hol over-attenuation" is directionally supported but not verified.**
- *Evidence for it:*
  - G2_pre is bimodal, at 0 or about 1.
  - A score of exactly 0.000 is the v1-only Latin-square signature: every held-out cell shares a row or column with a differently labelled training cell.
  - From its negative H3 deltas, the comparator's G2_pre was at least 0.80 in 286, 287, 288, 292, 293, 298, 299 and 300. B reached ≥ 0.9 in only 6 seeds.
  - The CB switch, on the same weights, dropped mean G2 from 0.472 to 0.310. This is within-organism evidence that the holonomy gate closes on working G2 banks.
- *Open questions:*
  - The baseline A4 also only reached 0.472, learning in a different set of seeds (it learned 288 and 293 where B didn't; B learned 292 and 296 where A4 didn't). Seed-level learning failure is common in both arms.
  - `purity_min` and `live_fit_min` are not logged. Only their product can be recovered, as H / (cancel·phasor).

**"0/1,260 spurious flips" breaks down badly:**
- 540 of those (U5) were never routed, so they are vacuous.
- Factored counts for U5b and U5c were not reported.
- Flips are only counted on factored presentations, so a flip count of 0 means nothing without the factored count beside it.

### H4
**It fails cleanly:**
- Holm p = 0.326;
- mean CB loss 0.166 > 0.05;
- the learned subset has a tie (287, both arms 0).

**"s286 unsealed Bank 0" is UNVERIFIED, and may be wrong.**
- Only one adversarial trigger touched G2 slots in the entire 64-rep adversarial study: both_G2 = 1, mixed = 0, SetA = 0, in every arm.
- If that one event is in s286, it explains both A4's 16/144 loss and CB's 143/144 collapse: a few misses passing through a bank-wide min-conjunction.
- Sealing would not have prevented it, because sealing never gates `ep_update`.

**Floor effects again.** The subset is selected on the baseline's pre-switch G2, but the switch itself zeroes G2 in about 2–3 seeds (mean −0.162). In those seeds a CB loss of 0 is guaranteed.

---

## 6. H5: what the trigger reduction actually measures

- **"Triggers" are routing counts only.** `triggers` is the `is_factored` count; no gate is involved.
- **CB and B5 are identical per seed.** Both show 5, 0, 0, 0, 15, 3, 0, … for a total of 23, because:
  - the standard streams do no EP;
  - the new-new stream topology is shared;
  - slot tables come from identical presentation noise.

  So H5a ≡ H5b, and the IUT is degenerate. A4 differs only in `router_mode`.
- **The 40.26× is a router effect.** It is the `per_slot → plaquette_core` change, replicated on fresh seeds at 64 reps. It cannot be attributed to M1' or M2'.
- **The residual triggers are clustered.** The 23 fall in three seeds, 15 of them in s290. The Poisson CI is descriptive only, as the report already says.
- **The drift check is weak.** It uses a signed mean against the pre-Set-A G2, and 6 seeds sit at G2 = 0, where they cannot drift down. Report mean |Δ| instead.
- **The M1'-specific number was never an endpoint.** That would be gate-open triggers (J_eff > ε) and flips on those 23. Both exist in `trigger_telemetry`.

---

## 7. Statistics recomputation

| Test | Integer diffs | +/−/0 | W⁺ | Recomputed exact p | Match |
|---|---|---|---|---|---|
| H1a: U5b, D − B | 11, 20, 21, 12, 16, plus 10 zeros | 5/0/10 | 15 | 1/32 | ✓ |
| H1b: G2 − 0.25 (×144) | +106, +108, −36, −36, −36, −10, +108, +26, −36, −12, +108, −36, −36, +108, +108 | 7/8/0 | 78 | **5340/32768**, by full generating-function count over doubled ranks {2, 4, 6, 13⁶, 20, 26⁵} | ✓ |
| H2a: F3 − F4 | −1, 22, 63, 24, 72, 22, 44, 23, 98, 22, 48, −5, 48, 22, 51 | 13/2/0 | 117 | 4/32768 | ✓ |
| H2b: F1 − F4 | Identical to H2a (F1 ≡ F3 per seed) | — | — | — | ✓ |
| F2 − F4 | As H2a, except 290: +63, 297: +1 | 14/1/0 | 118.5 | 3/32768 | ✓ |
| F1 − F2 | 290: +9; 297: −6 | 1/1/13 | 2 | 2/4 | ✓ |
| H3a: B − D | 143, 115, 61, 0, 0, 59, 72, 47, 0, −24, 24, −55, 144, 121, 96 | 10/2/3 | 72.5 | 11/4096 | ✓ |
| H3b: B − D | 117, 95, 141, 0, 21, −4, 120, 151, 0, 0, 97, 10, 118, 135, 135 | 11/1/3 | 77 | 2/4096 | ✓ |
| H4, learned subset | −127, 0, 48, 23, 96, 144 | 4/1/1 | 11 | 7/32 | ✓ |
| H4, all 15 | 8 non-zero diffs | 7/1/7 | 29 | 19/256 | ✓ |
| H5a and H5b | 15 positive diffs | 15/0/0 | 120 | 1/32768 | ✓ |

- **Holm ✓.** Sorted order is H5, H2, H3, H1, H4. Adjusted: 1.53e-4, 4.88e-4, 8.06e-3, 0.3259, and 0.3259 for H4 (by monotonicity).
- **Means ✓.**
  - H2a: 553/2160 = 0.2560.
  - H3a: B = 46/2160, D = −757/2160.
  - H4 learned subset: 327/864 vs 143/864.
  - H5: 903/15 = 60.2.
  - Rate ratio: 926/23 = 40.26.
- **The exact-test implementation is correct.** It uses doubled midranks, convolves the full 2ᵐ distribution, takes the ≥ tail, and drops zeros as preregistered.
- **Don't cite the t-CIs.** They are descriptive only and inappropriate for zero-inflated, bounded data.

---

## 8. Claim hygiene

- **Confirmatory and genuine (narrowly scoped):**
  - M1' closed on the Set-A-Hard block, removing the ungated operator's harm (H2).
  - The M1'+M2' arm retained G2 better than the comparator arm under shared-factor and double-bridge stress (H3, arm-level).
  - The plaquette-core router suppresses 64-rep routing triggers (H5).
- **Structural (true by code or topology, not by learning):**
  - U5 and U5_add6 results;
  - Set-A-Hard bridges never routed;
  - the pre-stream β1 = 1 early return;
  - H5's trigger counts;
  - F1 ≡ F3.
- **Arm-level or confounded:**
  - H1a and H3, where the arms differ in gate, readout and G2 training history;
  - the floor effects in H3 and H4;
  - the untested comparator fidelity.
- **Not established:**
  - "true holonomy" detection, i.e. the phasor term;
  - M1' selectivity or sensitivity;
  - provable U5c rejection;
  - interference protection by settled banks;
  - both claimed root causes ("over-attenuation" and "s286 unsealed").

---

## 9. Promotable Claim Block (restricted)

> **d407 (fresh seeds 286–300, n = 15; Holm m = 5; exact sign-flip p-values).**
>
> **C1 (H2, gate closure).** After Set-A-Hard training and a 512-trial live-v1 stream, with arbitration fixed (g_v1 = g_coh = g_mat = 1), the `plaquette_holonomy` gate held mean g_comp at 3×10⁻⁵ on all 1,440 routed block-cue presentations. Coupled accuracy equalled op-off accuracy (0.907). The ungated operator (J = 1.6) lowered it to 0.651 (13/2/0, p = 4/32768, Holm 4.9×10⁻⁴). *Scope:* the test was a 2×2 block that violates cancellation; no bridge cue was ever routed (0/720). By code trace, the gate closed through the cancellation or β1 checks, not the phasor term. M1' added nothing over full_local arbitration (Δ = +0.0014, p = 0.5; F1 and F3 accuracies identical in 15/15). This is not evidence of selectivity: on a valid disjoint second table the same gate opened in about 1/15 seeds (mean 0.071).
>
> **C2 (H3, arm-level retention).** The `plaquette_holonomy`+`settled_edge_multi` arm lost less G2 test accuracy than the in-file d403-style arm:
> - after `G2_B_shared`: +0.021 vs −0.350 (10/2/3, p = 11/4096);
> - after `SetA_bridge2`: +0.043 vs −0.483 (11/1/3, p = 2/4096);
> - IUT Holm p = 0.0081.
>
> *Scope:* the arms differ in gate, readout and G2 history. The M1'+M2' arm had G2_pre = 0 in 6/15 seeds, where no loss is possible. New-task accuracy was near chance (0.277). *Post-hoc, exploratory:* in the 6 seeds where that arm learned G2 (≥ 0.9), loss was 0 vs comparator loss in 6/6 for each test (p = 1/64 each).
>
> **C3 (H5, router).** On uncapped 256-cue × 64-rep standard streams, the plaquette-core router produced fewer routing triggers than the per-slot router in 15/15 seeds (23 vs 926 pooled; p = 1/32768; Holm 1.5×10⁻⁴). B5 adversarial G2 drift was +0.005. *Scope:* counts were identical in the common-base and end-to-end arms; the effect belongs to `router_mode`, not M1'/M2'.
>
> **C4 (negative results, promoted alongside).**
> - *H1 FAIL (Holm 0.326):* G2_pre 0.451, disjoint G2B 0.071, G2 > chance p = 0.163. The U5b reduction (0/360 vs 80/360; 5/0/10; raw p = 1/32) is not confirmed. U5 and U5_add6 were never routed.
> - *H4 FAIL (Holm 0.326):* learned subset 4/1/1, p = 7/32; mode-switched loss 0.166 > 0.05. Switching to M1'+M2' lowered pre-stream G2 from 0.472 to 0.310.
>
> **Not promotable:**
> - "true/label-free holonomy detector";
> - "provably impossible U5c rejected";
> - "unconfounded pure holonomy main effect";
> - "40× false-trigger reduction by M1'+M2'";
> - "settled banks protect against interference";
> - the U5_add6 "specificity trade-off";
> - both root-cause attributions.

---

## 10. Required §5A addendum (unlocked, labelled post-hoc; locked files untouched)

- **A1 [BLOCKING]. Clear the HEAD drift.**
  - List `git_head` and `sys_flags_optimize` for all 15 run JSONs.
  - Run `git diff --stat c5195049 0b4a46d5 -- experiments/` and confirm nothing the organ transitively imports changed.
  - Record any external anchor for `PREREG_LOCK.json` (commit time).
- **A2 [BLOCKING].** Adopt the §9 block. Rename "pure M1' holonomy main effect" to "comp-gate closure under fixed arbitration", and "g_v1 main effect" to "full_local bundle".
- **A3. H1 telemetry table, both arms, per seed.** For U5b and U5c: `heldout_factored_count`, mean `g_comp`, `H_hol`, `cancel_min`, `phasor_hol_min`, `g_sep_hol`. Settle whether anything other than cancellation ever closed U5c.
- **A4. G2 root-cause table, per seed.**
  - G2_pre for Base A, Base B and Base D;
  - Base B `world_H_hol`, `g_hol`, `cancel_min`, `phasor_hol_min`, `g_sep_hol`, `banks_settled[0]`;
  - the derived product purity×live_fit;
  - CB post-switch G2.
- **A5. H3 re-analysis.**
  - Restrict to seeds with G2_pre ≥ 0.9 in both arms.
  - Cross-tab against `banks_settled[0]` and the distinct-bank flag, with the empty-set loophole (D4) fixed.
  - Explain the 12/15 distinct-bank count.
- **A6. H4 root cause.**
  - Locate the single both_G2 adversarial trigger (seed, step) in each arm.
  - Report CB post-switch, 64-std and 64-adv G2, and `A4_M1M2prime_banks_settled`.
  - Test "unsealed bank" against "in-bank update + min-conjunction".
- **A7. Diagnostic replay (needed only before any M1' mechanism claim).**
  - First verify a bit-identical replay of one or two seeds.
  - Then log per-trigger `beta1_topo`, `beta1_rew`, `n_plaq_mature` and `cancel_min` for Set-A-Hard before and after the live stream.
  - Also log F3's G2 test-cue gate, to check within-organism selectivity.
- **A8. H5 gate-open quantities.** Report J_eff > ε trigger counts and flips for the CB and B5 streams (from `trigger_telemetry`).
- **A9. Comparator fidelity.** Replay the in-file comparator on d403's archived seeds. If it doesn't reproduce d403, relabel it "d403-like".
- **A10. Defect register for d408.** D1–D5 above, plus:
  - lazy-RNG side effects in telemetry;
  - sealing that doesn't protect in-bank parameters or statistics;
  - bank-global min aggregation (one edge can close a whole bank);
  - H1a and H4 being structurally underpowered.

  d408 needs positive controls: a Latin-valid 3×3 table on 7 edges and a Latin-valid Set-A block. It also needs per-factor ablations of H_hol and gate-open endpoints.

**Sign-off scope.** A narrow Round-2 sign-off on A1 and A2, with A3–A6 attached as exploratory tabulations, closes d407 as **PASS-WITH-REPAIRS**. Any claim that M1' detects holonomy, or is selective, needs a new preregistered study.