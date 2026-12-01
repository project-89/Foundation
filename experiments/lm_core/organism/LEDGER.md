# The Ledger: What the Physics Does, and What Is Still Computed

*Last updated: 2026-12-01 (through `DESIGN 11.412` / unified `2,612`-node Foundation `main`).*

The program's rule for this organism: the computer running it should handle
only input and output, keep a clock (or let a pacemaker oscillate), and send a
small number of global broadcasts that reach every unit alike—the way a
neuromodulator reaches a whole brain region. Any decision about one particular
memory must be made by the physics: the oscillators and their couplings.

The organism does not yet meet that rule completely. This ledger classifies
every mechanism in the package into three categories and tracks what is still
owed to the physics. Design references point to
[`experiments/lm_core/nursery_gate_v0/v15/DESIGN.md`](../nursery_gate_v0/v15/DESIGN.md).

- **PHYSICS:** the oscillators' own dynamics and local coupling laws.
- **BROADCAST:** one global signal, identical for every unit, addressed to no
  particular memory.
- **COMPUTED:** a per-memory decision made by the computer. Owed to the physics.

**The stage-closure rule (2026-10-27, `DESIGN 11.102`).** A roadmap stage is
**CLOSED** only when both hold:
1. its claims hold on fresh seeds (the stage is **EARNED**); and
2. every **primary** mechanism added or reused in a new role by that stage is
   **physics** or **broadcast** (verified by the physical audit `C6` with 0
   in-use mismatches, under the three confirmed readings of `11.109`: broadcasts
   count as physics; closure covers what a stage adds or reuses in a new role;
   context onset gain is physics with an onset hold).

---

## Stage Status Summary

| Stage | Earned on fresh seeds? | Closed? | Computed primaries owed / open empirical walls |
|---|---|---|---|
| **1 — Clean physical baseline** (`R1–R5`, 1,024-oscillator selection, Hebbian keys, key-write lever) | Yes (`d282`, `d283`, `d304`, `d308` with 1 seed miss on strict `R5`; `11.263` lever) | No | *Computed primaries owed:* per-register acceptance-bar test; scalar evidence-gate variables; context-write addressing; legacy merging/eviction. |
| **2 — Context-shaped learning** (up to 32 contexts/cue + shared context transfer) | Yes (`d321`, `d330`, `d336`, `d347`, `d368`; one-shot learning and duplicate count unearned) | **Yes** (`d330` → re-closed `d336`, `d347`, `d368` with `FS4RXOST`, `C6` 0 mismatches) | None for Stage 2's added primaries (`imprint="recruited"` and `gain_split="sibling"` replaced the earlier `d321` key-copy split; see §1 and §3). |
| **2+ — Long-range sequence memory** (16-, 32-, 64-back; 128-back leg) | **16-back** full budget (`8/8 >= 0.85`) and **32-back** quarter budget (`7/8 >= 0.65`, mean `~0.74`, `d385`); **64-back** (`8/8`, mean `0.852` vs bar `>= 0.72`, `11.231`); **128-back** leg holds `LAW` (`64→128` factor `1.10`, `90% CI [0.96, 1.25]`, does not separate power law from flat cost, `11.279`). | **Long range closed at 16- and 32-back (`d385`, `11.189`)**; 64/128-back depth law open (`11.344`) | *Open empirical walls (not computed primaries):* depth scaling law (`11.344`), 256-back 6-band failure (`11.297`), post-hoc ~1% mute-home monopole cancellation (`11.358–11.360`). |
| **3 — Continuous timing & delayed reward** (pacemaker, `one_turn`, `L0–L4`) | Partial: pacemaker holds at `K = 32` under amended measure (`11.280`, after `11.267` failed) and at 64-back on 4 fresh seeds (`11.336`/`11.341`, with error-bound/seed caveats). *Non-fresh:* `one_turn` (`11.346`, `11.349`). *Dev only:* `L0` (`11.355`). | No | *Owed:* joining pacemaker + `write_keys="none"`; fresh-seed `one_turn` and Gate; replacing computed `keep_recall` for `L0–L4` (`11.350–11.355`). |
| **4 — Composition & self-sustained circulation** (`G2`, multi-hop, Tests 4–5) | Classic `v15` `G2` unearned (`0.00–0.03`); embodied bilinear `G2` earned in `d421 C5` (`77.9%` vs `54.2%`, `17/1/2`) and `L=8` non-abelian composition in `d412` (`15/15`) | No | Classic `organism.py` shared rule organ; Tests 4–5 autonomous circulation. |
| **Frontier 2–4B — Embodied Amoeba, Curiosity, `Z_math`, Live Learning & 2D Mazes** (`d414–d419`) | Yes (`d414` `6/6`, `d415` `3/3` valid / `AQ4` withdrawn, `d416` `4/4` narrowed, `d417` `4/4`, `d418` `4/5` / `L2` null, `d419` `5/5`) | Side studies | `d416` Parts A/B polynomial ridge; `d419` cue-to-arm routing in `MZ4`. |
| **Frontier 5A–6B — Zero-GPS SLAM, Rat-Maze Stack, Non-Abelian `SU(2)` / Proto-Language & Multi-Floor Chaining** (`d420–d423`) | Yes (`d420` `5/5`, `d421` `4/6` / `C3,C6` null, `d422` `5/6` / `ST1` null, `d423` `6/6` locked with Fable `N1` calibrations on `SQ3`/`SQ4` & deconfounded `SQ6` `20/0/0`) | Side studies | *Owed to physics (`d423` Fable audit):* global noise-free `regime_sig` (`N2`); `d421 C2` threshold surprise patch; uncoupled `ChiralRing` & passive capital (`N4`); `begin_new_life` / `_life_tick <= 1` episode hooks (`O2`); additive `W_seq` habit fossilization. |
| **Frontier 7 — Embodied Coherence Capital, Shared-Pool Competition & Noisy Regimes** (`d424`, `DESIGN 11.396`) | Partial (`3/6`: `CC7-5` shared-pool cross-bank reallocation resolves `d421 C6`, `CC7-6` noisy local phase-resonator chaining resolves `d423 N2/N3`, `CC7-2` SNR arbitration with `~14%` confound; `CC7-1/3/4` null) | Side study | *Owed in Stage 7B (`d426`):* directional novelty gradient `∇_x I_t`, whisker-contact eligibility gate for chiral wall-following, de-confounded `CC7-2` scent blend, calibrated thermodynamic ledger, Observatory `18425`. |
| **Frontier 7B — Logistic Habit Pruning, Zero-Confound Arbitration & Observatory `18425`** (`d426`, `DESIGN 11.398`) | Partial (`4/6`: `S7B-1` habit pruning `80/80 vs 41/80`, `S7B-2` zero-confound doorway arb `100% vs 0%`, `S7B-5` cross-bank reallocation, `S7B-6` noisy resonator chaining; `S7B-3/4` null) | Side study | *Owed in Stage 7C:* unblock `∇_ego I_t` in narrow corridors (`72.8%` contact-gate block), `2×2` `SNR × Hill` factorial, dynamic `ChiralRing` sign coupling, unbundled single-factor ablations. |
| **Frontier Organ 4 & 4B — Fiber-Bundle Zero-NN Compositional LM** (`d425`, `d427`, `DESIGN 11.397`, `11.399`) | Yes (`d427` **`6/6 CONFIRMED`**, `16/16` gates: WikiText-2 `71.97` vs `KN3 76.37` PPL `20/20`, Wikidata Fiber Bundle `p_NB = 0.025` / McNemar `3.35e-14`, DOF-matched `FB1`, composite `R_super` `FB2`, multi-slot CFL `FB3`, `< 0.48 ms` whitened `FB6`) | Side studies | *Closed in Organ 4C (`d429`):* scaled `2k → 38.4k` full vocab, curved `R_w(s)` beating `R = I` & static `R_w` inside `KN3`, unsupervised `R_super` on real WT2 long-range deps, joint `Base × Fiber`. |
| **Frontier 8 — Grand Procedural Labyrinth Gauntlet & Hardened Observatory `18426`** (`d428`, `DESIGN 11.401`) | Partial (`2/6` deconfounded [`GL4` dynamic `∇_ego I_t` `+9.13` vindicated vs `Frozen_P0` `+10.33`, `GL5` Tolman plasticity necessity `20/0/0`] + intra-life `10×10` SLAM drift cut `0.297→0.130` `p=9.54e-6` + matched-geom pinching `21.64%→3.77%` [`5.59%` 20-seed drifted]; **`GL3`/`GL6` confounded by respawn teleportation [`p=0.083/0.076`]**, `GL1`/`GL2` null, `ChiralRing` ties `const_α` `p=0.404`; Opus 5.5 + Neon xhigh `MAJOR_ISSUES`) | Side study | *Owed in Wave 14 / Stage 9:* drift-robust doorway margin & persisted false-scar trade-off proofs (`W14-C`), clean respawn pose-reset harness, dynamic bidirectional `ChiralRing` sign switching vs `const_α`, inter-life scar healing. |
| **Frontier Organ 4C — Full-Vocab (`V = 38,430`) Fiber-Bundle LM** (`d429`, `DESIGN 11.402`) | Partial / `MAJOR_ISSUES` (Opus 5.5 + Neon xhigh, withdrawing `opus-4-6` `PASS`): **`FV1` SURVIVES scope-calibrated** (beats upgraded 3-discount `MKN-3` `291.88→272.85` & `MKN-4` `285.30→267.40` `20/0/0`, `99.66%` in-vocab; `84.9%` static atlas smoothing, `KN3+Cache 204.81`); **`FV2`/`S3` curved `R_w(s)` REFUTED** (reverses `0/0/20` vs `lam=2.0` flat `Static R_w`), **`FV3` REFUTED** (`W_in` fiber mismatch, loses `0/0/20` to `sal_ema_w` & `u_a[t-1]`), **`FV6` REFUTED at full vocab** (`28.7×` whitening collapse in `38,494`-way retrieval), `FV4` constructive check, `FV5` fragile (`Base_Only >= FB`) | Side study | *Owed in Wave 14 / Organ 4D:* symmetric `G^{-1/2}` Mahalanobis full-vocab insertion (`W14-A`), finite-sample curvature SNR threshold (`W14-A`), typed `U_out`/`W_in` folding vs salient EMA (`W14-B`), non-degenerate non-zero-token joint `Base × Fiber` (`W14-B`). |
| **Frontier Organ 4D — Wave-14 Theorem-Guided Full-Vocab Repair** (`d430`, `DESIGN 11.405`) | Partial / Cross-Family Audited (`Opus 5.5 REJECT` + `Neon xhigh MAJOR_ISSUES`, `D1–D8` addendum): **`TG1` bulletproof survivor** (`SymMahalW` `0.4461` true `38,494`-way MRR, `0.046 ms` insert, `0.0` drift, beats all 15 baselines `19/0/1`–`20/0/0`); **`TG6` narrow survivor** (`20/0/0` orthogonal lift even atop Uni+Bi cache `159.74 → 154.42` PPL; linear mixture cures Gibbs-tilt regressions `15/0/5`); `TG4a` downgraded / `S7` withdrawn; `TG3` refuted; `TG2` null; `TG5` reversed `0/0/20`. | Side study | *Owed:* remove `scipy.stats.t` transitive import (closed in `d431`); move full-50K static LM core to `platonic-manifolds/zero_nn`; integrate symmetric `W = G^{-1/2}` into live Living Mind oscillators. |
| **Unified Living Mind Stage S0 — Coherence-Capital Body & 5-Probe Harness** (`d431`, `DESIGN 11.408`) | **EARNED (partial, scope-calibrated)** (Fresh live `Neon xhigh MAJOR_ISSUES: 1B/5M/4m` + full `n = 20` `D1–D7` addendum): **`S0-1` & `S0-5` bulletproof** (`0.9917` zero-`argmax` WTA holding to `45°` noise; `Probe E` bit-exact detached); `S0-2` scope-calibrated (`96.7%` `novelty_race` spare carving + bulletproof `R3`); `S0-6` narrow (`96.7%` frozen `zero_nn` mix + `3.3%` genuine `20/0/0` live `S0` osc); `S0-3` fragile (`-30.23 pp` tight `M=64` collapse); **`S0-4` (`B1`) RETRACTED as live oscillator retrieval** (`0.0` bypassed `C0`/`body.K`; `cc=False` lets symmetric `W = G^{-1/2}` win true live `C0` retrieval `p = 8.20e-5`). | **No (NOT `LEDGER`-closed)** | **`4` `COMPUTED` mechanisms in `d431_body.py`:** (1) `_clear_gap` hard noise reset (instead of decoupled gap decay), (2) Python Frobenius norm `h_bar` with 3 clamp constants, (3) `query_recall` `mean + 1.5*std` feedforward threshold + 2-pass retry (`0` firings in `S0-1/2/3/5`), (4) speculative 8-step backtracking `_cc_consolidate_lit_registers`. **Stage `S0B`/`S1` (`d432`) target:** replace asymmetric CC key repulsion with symmetric `W = G^{-1/2}` metric compatibility + active `I_outer ⊕ Q_in` commit slots on saturated `Probe B` (`M=12, n_steps=90`). |
| **Unified Living Mind Stage S0B + S1 — Symmetric Metric $W = G^{-1/2}$ & Commit Slots** (`d432`, `DESIGN 11.410`) | **Stage `S0B` EARNED (scope-calibrated); Stage `S1` BLOCKED (`B1`)** (Fresh live `Neon xhigh MAJOR_ISSUES: 1B/5M/4m` + full `n = 20` `D1–D7` addendum `b1046c3e8`): honest `strict_vs_anchors` Live `C0` beats step-matched `S0_AsymCC_90` (`+0.0566`, `20/0/0`) & `Unwhitened` (`+0.0273`, `19/0/1`); tight `M=64` cured to `0.9758` (`0.00` starved rares) by pure-physics `FixedBgHbar`; de-bundled live WT-2 `+0.002483` (`20/0/0`, `80%` `D10` budget confound); bulletproof detached `Probe E` (`0.9190`) & `45°` noise (`0.9830`). **`S1-3` (`B1`) retracted as single-task Fact-only proof** under oracle `cb` (and `80+0` beats `56+24` `16/0/4` on WT-2), while proving **Dual-Task (`Fact + Q_in`)** `0.6813` vs `0.4938–0.5000` (`20/0/0`). | **Substantially `LEDGER`-cleaned (`S0B`), NOT unqualified `0-COMPUTED`; `S1` BLOCKED (`B1`)** | Eliminated `_clear_gap` hard reset, Frobenius `||KᵀK||_F²`, `np.std` + 2-pass retry, and 8-step CC backtracking. **Qualified residual items:** per-trial discrete scalar EMA `_step_homeostatic_h_bar` (fixed via `FixedBgHbar` in `d433`), bank-full drive-law branch (`d432_body.py:502–521`), and offline causal train-only bath `eigh` `U_dom`. **Stage `S1B` + `S2` (`d433`) target:** fair dual-task `Probe B` with equal `commit_broadcast` + active metriplectic non-Abelian $SO(D)/SU(2)$ transport on `Probe C` (`L = 2, 4, 8`) + adaptive `loheRHS` settling time. |
| **Unified Living Mind Stage S1B + S2 — Fair Dual-Task, Non-Abelian Transport & Adaptive Settling** (`d433`, `DESIGN 11.411`) | **Stage `S1B` EARNED (CLOSES `d432 B1`!); Stage `S2` PARTIAL / SCOPE-CALIBRATED** (Fresh live `Neon xhigh MAJOR_ISSUES: 0B/3M/5m` + full `n = 20` `D1–D6` addendum `358db7f27`): **`S2-2` (`Probe B` Dual-Task) `0.6875` vs `0.4953–0.5188` (`20/0/0`, holds to `FP=25%`)**, **`S2-5` (`Probe D` `80+0`) beats `NoOsc` & all budget-matched `S0` variants across 20 chunks** (`D12` gauge null), **`S2-6` (`Probe E` + `45°` noise) bulletproof**; `S2-1` (`Probe C` `0.9896` vs `0.0000` zero-stack/zero-bypass) scoped to `SU(2)^{10}_tiled` + pre-parsed harness (general `O(64)` polar Procrustes rescues Haar `SO(64)` `0.0031 → 0.9896` in `D2`); `S2-4` Tight `M=64` `0.9773` bulletproof while sealed adaptive settling retracted (`87.2%` `h₁` confound, replaced by `D4` constant-`h₁ = 0.65` gap-monotonic receipt `20/0/0`); `S2-3` `Probe A` regression cured to `0.2900` by 1-line `UnconditionalBgHbar` in `D3`. | **Substantially `LEDGER`-cleaned (`14`-row audit); NOT fully `LEDGER`-closed** | **Qualified residual `COMPUTED`/harness items (`D1`):** per-trial discrete scalar EMA `FixedBgHbar` / `UnconditionalBgHbar`, `in_use_mask` threshold clamp, bank-full branch, offline causal bath `eigh`, analytical Procrustes `O(D)`/`SU(2)` dispatch `op_matrices[tid]`, external `z_work`/`u_depth` buffers, and pre-parsed `Probe C` clause loop. **Stage `S3` (`d434`) target:** Unified Space $\oplus$ Gauge Metriplectic ODE (Modules 25–26, live $\dot{\Omega}_a$), general `O(64)` polar Procrustes, unsupervised curvature-gated filler transparency (`discover_gauge_operators_from_stream`), `UnconditionalBgHbar` + `spare_recruit_mu = 0.90`, and `h₁`-matched adaptive settling! |
| **Unified Living Mind Stage S3 — Unified Metriplectic Self-Organizing Mind** (`d434`, `DESIGN 11.412`) | **Stage `S3` EARNED (SCOPE-QUALIFIED — ADDENDUM COMPLETE)** (Fresh live `Neon xhigh MAJOR_ISSUES: 0B/5M/5m` + full `n = 20` / `20`-chunk `D1–D6` addendum `6246dd719`, `6/6` Holm, `15/15` BH-FDR, `35/36` gates): **`S3-1`** ZERO-ORACLE raw-stream Haar `SO(64)` + `90%` fillers `1.0000` F1 & `1.0000` comp `L=2,4,8` (`sigma=5.0`, `theta_drift=1.6 rad`, `n_op=D=64`); **`S3-2`** ZERO-ORACLE Lag-128 Dual-Task `0.8438` (`+0.1953` `20/0/0`; beats `S1_M24` even at `trace_leak=0` `+0.1500` `p=7.63e-6`, `1.30×` synergy; synthetic warmup lexical trigger disclosed); **`S3-3`** Module 26 `20/20` chiral `su(2)` crystals (`|chi|=1.0`) + verifier-free `tau_s` `1.0000` vs `0.4437` (`0.7234 vs 0.3297` on `all_noisy`; `filter_transitions_by_equivariance` retired under `>50%` bias; det-bij-wrong blind spot `0.0656` mapped); **`S3-4`** `Probe A` parity with `S0_NoCC_90` (`p=0.571`, matched `+0.0271/+0.0369` `p<0.03`) + Tight `M=64` `0.9740` (Gate #30 `0.50` outlier seed `43428` tail); **`S3-5`** `94.1%` genuine two-oscillator rivalry (`|Δg1|=0`, `+2.5902` ticks `20/0/0`) + `Probe D` 8th WT-2 look (`94.2%` TW / `100.2%` chunk-mean lower `h_bar`, null `trace_leak` `p=0.948`); **`S3-6`** `Probe E` `0.8987` (`+8.80 pp` rescue over `d433`). | **NOT `LEDGER`-closed** (`15`-row superseding audit in `d434/REPORT_ADDENDUM.md` §8) | **`0` explicit/disguised `argmax` in runtime oscillator/learning/recall dynamics.** Qualified/computed items owed to physics: offline `_insertion_sort_floats` + largest-gap scan on scalar token scores (`discover_gauge_operators_from_stream`, `m1`), `UnconditionalBgHbar` scalar EMA (`M2` seed `43428` tail), `in_use_mask` `-12.0` clamp, two-phase/bank-full Python branches, `op_matrices[tid]` dict dispatch & external `z_work`/`u_depth` buffers, full-stream `op_flags` pre-pass & silent unseen-token filler default (`m4`), and shared-spine modular evaluation (`M3`). **Stage `S4` (`d435`) target:** true simultaneous end-to-end closed-loop coupling (`Om_dot_a` + `tau_s` + raw-stream `I_outer ⊕ Q_in`), cross-sector/grounded equivariance closing the det-bij-wrong blind spot, smooth `h_bar` curing Tight `M=64` outlier tails, null-variance discovery guard (`n_ops=0`), and fresh non-WT-2 corpus! |

---

## 1. Physics (Oscillator Dynamics & Local Coupling Laws)

| Mechanism | Where | Notes |
|---|---|---|
| Every unit's motion (Stuart–Landau drift, complex Hermitian couplings, noise, safety rail) | `dynamics.py` | Continuous trajectory never reset (`11.11`); complex directional-gradient identity proved in `MotherSpine.lean` (`11.360`). |
| Memory storage in couplings: keys (senses ↔ register) and answers (register ↔ mouth) | `body.py`, `keys.py`, `organism._write` | Relative phases only; invariant to global phase rotation. |
| Lit-only lateral inhibition between registers | `dynamics.py` | Only registers above the switching threshold inhibit (`11.51`). |
| Feedforward inhibition (`selection="physical"`) | `dynamics.py`, `substrate.py` | Global key-drive floor (`11.58`, `FeedforwardScreen.lean`). |
| Winner-take-all competition & equilibrium-propagation two-phase runs | `dynamics.py`, `organism._equilibrium_propagation` | Finite-nudge contrast (`FiniteNudge.lean`, `11.241`); inhibition held fixed during the two measurement runs. |
| Mouth phase readout & routed one-hop beat re-entry | `body.read_mouth`, `organism._routed_beat` | Phase-invariant action match; beat re-enters mouth residual onto senses (`11.50`). |
| Local Hebbian-trace keys (`tuning="hebbian"`) | `keys.py`, `organism._tune` | Local correlation accumulation + per-unit length norm (`11.62`, `HebbianTrace.lean`). |
| Key-write lever (`write_keys="none"`, standing config from `11.268`) | `organism._write` | Learning write acts on mouth and internal bonds only, leaving sensory key rows untouched outside the tuning window (`11.233`, `11.263`, `KeyWear.lean`). Python code default stays `"all"` so pre-`11.268` runs reproduce bit-for-bit. |
| Answer-column homeostasis bound (`H-BOUND`, ceiling 2) | `organism._write` | Prevents runaway answer norm across long lives (`AnswerHomeostasis.lean`). |
| Directional failure write & transient mouth avoidance coupling | `organism.weaken_answer`, `dynamics.py` (`mouth_from_mouth`) | Removes only the failed action's direction (`11.77`); Hermitian mode damping (`11.84`, `ModeDamping.lean`). |
| Slow log-spaced bell bank (`SoftCeilingBank`) | `dynamics.py`, `organism._grow_bank` | Six (or seven) log-spaced bells per slot reached through a lit-gated channel (`11.96`, `SoftCeilingBank.lean`, `SpineOrganismBridge.lean`). *Known failure mode:* 2-unit homes whose monopole sum cancels (`w₀ + w₁ = 0`, `11.358–11.360`). |
| Context onset gain (`g = 1/2`), sibling search (`gain_split="sibling"`, `imprint="recruited"`), pooled reading & family credit | `organism._gain_onset`, `organism.py`, `dynamics.py` | Bounded multiplicative gain preserving owner dominance (`ContextGain.lean`, `11.109`); in closed Stage 2 (`d330`, `d347`, `d368`, `d385`), sibling recruitment uses a novelty broadcast with the failing slot quenched and `imprint="recruited"` (the recruited spare learns its own key in its tuning window, with no parent key copy; audited by `C6`, `11.118`, `11.127`, `11.189`). |
| Repaired claim bells (population-centered shared context state) | `organism.py`, `dynamics.py` | Carries one cue's context classes to another cue without breaking `R5` (`11.128`, `11.138`). |
| 64-oscillator pacemaker (`pacemaker.py`, optional, off by default) | `pacemaker.py`, `organism.py` | Noisy oscillator cluster timing trial windows physically (`11.236`, `11.280`, `11.336`); `one_turn` folds auxiliary windows inside one pacemaker turn (`11.343–11.349`). |

---

## 2. Broadcast (Global Signals, Unaddressed to Any Single Memory)

| Mechanism | Where | Notes |
|---|---|---|
| Gap & decoupled/spectral gap (`gap="decoupled"` / `"spectral"`) | `organism._run_gap`, `substrate.sensory_hidden_scale` | Lowers excitability and disconnects sensory ↔ register couplings so every unit fades at any body size (`11.60`, `GapClearance.lean`). |
| Encoding mode & encoding feedback gate | `substrate.mouth_hidden_scale`, `sensory_feedback_scale` | Disconnects mouth during competition (`11.28`) and suppresses register → sensory echo (`11.61`), analogous to cholinergic encoding gating. |
| Plasticity tuning switch (`tuning="hebbian"`) | `substrate.plasticity`, `organism._tune` | Global gate on key plasticity; whichever register is lit learns (`11.62`). |
| Bank hold & onset eligibility tag | `substrate.bank_hold`, `organism._route` | Holds bells steady during EP measurement runs (`11.97`) and tags onset bell state until outcome (`11.100`). |
| Reward / surprise / exploration-heat / avoidance / novelty-quench switches | `organism.learn_from_reward`, `_mouth_heat`, `_mouth_avoidance` | Global scalar outcome and modulation broadcasts (`11.79–11.84`, `11.106`). |
| Trial phase timing (`cycle="exact"` or external clock when pacemaker is off) | `organism.py` | Replaced by the 64-oscillator pacemaker when enabled (`11.256`, `11.336`). |

---

## 3. Computed (Still Owed to the Physics)

| Mechanism | Where | Current Status / Planned Physical Form |
|---|---|---|
| Screen ranking (`selection="screen"`) | `organism._screened_search` | **Replaced at 1,024 oscillators** by `selection="physical"` (`11.61`); kept as code default only for twin-locked `v15` baseline reproduction. |
| Familiarity & acceptance-bar test | `organism._physical_search`, `filing.acceptance_bar` | `familiarity="race"` removes the reset loop (`11.64`, `RaceFamiliarity.lean`), but the winner's bar check is still evaluated in Python; planned form is a per-register consolidation threshold. |
| Evidence gate slow variables (confidence & surprise) | `organism._physical_evidence` | Mathematical law proved (`ConfidenceGate.lean`, `ConfidenceSurpriseGate.lean`), but currently updated as scalar numbers per trial rather than continuous oscillator ODEs. |
| Context-write & failure-depression address | `organism.learn_from_reward`, `_context_write` | Addressed to the answering register in Python (`write_target="lit"` verified in smoke tests, `11.65`; Stage-1 controller item, not a Stage-2 primary addition per `11.109`'s reading). |
| Legacy split key-copy (`_split_search` in pre-closure `d321`) | `organism._split_search` | **Retired in closed Stage 2 (`d330`, `d347`, `d368`, `d385`):** replaced by `imprint="recruited"` + novelty-quench recruitment (`11.106`, `11.118`). Retained in code only to reproduce `d321`. |
| Duplicate merging & stale eviction | `filing.merge_duplicates`, `filing.make_room` | Planned as sleep-phase consolidation and idle relaxation back toward birth (`11.54`, sections 2c–2d). Disabled in closed Stage 2 (`d330–d385`). |
| `keep_recall` snapshot for `measure_first` (`L0` late reward, optional) | `organism.py` | Holds recall-end home powers and clock across the pre-outcome rehearsal (`11.354–11.355`, development only); physical eligibility trace owed for `L1–L4`. |

---

## 4. Historical Audit Findings Preserved for Reference

The 2026-10-23 readable-rewrite findings (gap dependence on encoding mode,
legacy CUSUM collision refiling of own cues, answerless refiled keys, rare
beat-during-learning write suppression, partial undo, inhibition-driven rather
than bistable-latch competition, silent-register phase convention, and inherited
lateral/gap constants) plus the "KEPT FROM V15" bit-identity notes remain
documented in `DESIGN.md` (`11.11–11.57`) and in the inline comments of
`organism.py` and `filing.py`.

---

## 5. Active Confirmatory Preregistration Locks

### `d402_mute_home_partB` — Mute-Home `unit0_phasor` Bell-Readout Confirmatory Lock (2026-11-26)

- **Parent commit:** `7f5b28658` (verified zero diffs from `f7b67e93c` across `organism/*.py`, `scale/`, and dependency studies `d1213_law`, `d1215_homeostasis`, `d369_history`, `d378_long`, `d388_vocab`).
- **Pre-lock adversarial audits:** Opus 5.5 Rounds 1–3 archived in `studies/d402_mute_home_partB/reviews/opus55_mute_home_partb_prelock{,_v2,_v3}.md` (`APPROVE-TO-COMMIT`, `M1–M4` cleared, no Round 4 required).
- **Static & parity checks:** `N1` verified `grep -c "def __post_init__" experiments/lm_core/organism/substrate.py == 1` (single `Substrate(` call site `organism.py:1519`); `M2` Option A met across all 24 reference Gate lives (`min_margin = 4.23` pooled SDs `>= 4.0` SD -> `zero_tolerance` discordance locked); `M3` joint `decide()` OC verified (`n_mc = 4,000`, `rng_seed = 20261126`, `P(PASS|equiv) = 0.9708`, `P(FAIL|Δ=0) = 0.0293`, all boundary `P(PASS|Δ=-m) <= 0.0500`).
- **Frozen SHA-256 digests committed at lock:**
  - `studies/d402_mute_home_partB/joint_oc_decide.json`: `87c4ff7eb80a3e0eb98dbf98276d9055cfac300fefa462afe16854295fc84fb0`
  - `studies/d402_mute_home_partB/run_joint_oc.py`: `31bb085bb6ea7592e290bdb676fe160c845f1be0392cb68ca8208388682a0e8d`
  - `studies/d402_mute_home_partB/analyze_partb.py`: `ceced036e22ee166f33cfee8bf988017f53f2638563c3d0888a83d9c8aa1c71a`
  - `studies/d402_mute_home_partB/run_partb_launcher.py`: `7665f883cd4cf88b591320a8d43c1a1b3344c1027f1349c492ee437f9702eebc`
  - `studies/d402_mute_home_partB/test_analyze_partb.py`: `3ea9162f001ba6d273e667728d1ec1857ce7796e0d8ba32d4482abcbac0ad5ea`
  - `tests/test_bank_target.py`: `ef5ac934fb15b27f92a0f43e63ecab184789d201ad9d0e2a9b66572e5883bd71`

---

## 6. Embodied Frontier Mechanism Audit (`d414–d423`, `DESIGN 11.384–11.394`)

| Category | Embodied Frontier Mechanisms (`studies/d414..d423`) | Notes / Lean Grounding |
|---|---|---|
| **PHYSICS** | Screened-Poisson spatial conductance PDE (`gx, gy`, zero-bleed gradient stencil) + coupled `(K+1)`-floor product-graph diffusion (`gamma_portal`) | Exact CFL Lyapunov descent (`0 / 5.93M` violations in `d423`; `SpatialConductanceNavigation.lean`, `CausalSequenceChaining.lean`, `EmbodiedCoherenceCapital.lean`). |
| **PHYSICS** | Zero-`(x,y)`-GPS Oscillator SLAM (`z_hd`, `z_grid`) + Hermitian landmark phase-locking (`C_grid_lm`, `C_hd_lm`) | Continuous Stuart–Landau phase locking (`HermitianLandmarkPhaseLock.lean`, `EmbodiedCoherenceCapital.lean` Thm 2). |
| **PHYSICS** | Centered `±β` Boltzmann Equilibrium Propagation (`body_C`), directed complex STDP sequence memory (`W_seq[s]`) + local rank-1 surprise depression, `BellTransport` `ρ = 2.0` time cells, non-abelian `SU(2)`/`Sp(2)`/`SO(8)` transport, bilinear `G2` triad, and 8-node `ChiralRing` | `15`-term A&S 9.7.1 Bessel (`2.3e-16`), `cos = 1.0000000000` EP gradchecks, `BudgetRule.lean`, `CausalSubgoalAndTimeCells.lean`, `ChiralRing.lean`. |
| **BROADCAST** | Global scalar sanitized consequence (`outcome_shock`, `starved`), global novelty/curiosity modulation, `64 B` removable phase-coded `MOUTH → EAR` transfer (`d422 ST5`), and `R3` zero-pickle raw-byte state serialization | Zero-copy matrix isolation (`0.0` severing diff in `d422`; `0.0` byte round-trip error in `d421–d423`). |
| **COMPUTED (Owed to Physics)** | Clean global orthonormal `regime_sig` vector (`d423 N2`); threshold-triggered surprise erasure patch (`d421 C2 N1`); uncoupled free-running `ChiralRing` & passive per-bank capital clips (`d421 C6`, `d423 N4`); harness episode hooks (`begin_new_life`, `_life_tick <= 1`, `shock >= 0.48` terminal heuristic, `d423 O2`); flat additive `W_seq` without efficiency pruning | Targeted directly by **Stage 7 (`d424`, `DESIGN 11.394`)**: shared-pool `BudgetRule`/`CLR` capital competition (`Wave 11 Thm 6`), `ψ` vs `W_seq` arbitration, active Sherman–Morrison `I_t`, whisker-coupled chiral modes, and noisy local regime filtering (`CC7-1..CC7-6`). |
