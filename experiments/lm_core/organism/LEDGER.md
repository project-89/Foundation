# The Ledger: What the Physics Does, and What Is Still Computed

*Last updated: 2026-11-24 (through `DESIGN 11.360`).*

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
| **4 — Composition & self-sustained circulation** (`G2`, multi-hop, Tests 4–5) | Not earned (`G2` `0.00–0.03`) | No | Shared factored rule organ; multi-hop autonomous circulation. |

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
