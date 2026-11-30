# What the Resonant Organism Has Shown

*Last updated: 2026-11-29 (through `DESIGN 11.397` / unified `2,551`-node Foundation `main`).*

This is a **selected ledger** of the claims supported on fresh seeds under
preregistration, registered non-fresh confirmations, preregistered tests that
failed, key development findings, and the current Lean 4 proof library. The
complete chronological record—including every exploratory screen and trace—is
[`experiments/lm_core/nursery_gate_v0/v15/DESIGN.md`](../nursery_gate_v0/v15/DESIGN.md).
Note that `program/claims/` tracks the broader Foundation control graph; the
Resonant Organism's claims live here and in `DESIGN.md`.

**Rules of this ledger:**
- **Supported claims (fresh seeds)** had predictions, bars, and matched nulls
  committed *before* any test job ran, and were judged once on seeds unused in
  that world/depth test. Where a seed block was carried sequentially across
  distinct tests (specifically seeds `1301–1308` across `11.231` → `11.263` →
  `11.264` → `11.279` → `11.297`), that reuse and ordering is explicitly
  disclosed on every affected row.
- **Registered non-fresh confirmations** had frozen expectations and judges, but
  reused previously read reference seeds or ran on development seeds; they are
  listed separately below and never counted as fresh-seed claims.
- **Development findings** come from development seeds or post-hoc analyses and
  are never promoted to claims.
- **Stage-closure rule (2026-10-27, `DESIGN 11.102`):** A roadmap stage is
  *earned* when its claims hold on fresh seeds, and *closed* only when every
  primary mechanism its claims depend on is oscillator physics or a global
  broadcast (audited in [`LEDGER.md`](LEDGER.md)).

---

## 1. Supported Claims (Fresh Seeds, Preregistered)

### Stage 1: Foundations, Scaling, Physical Selection & Fast Revision (`11.50–11.87`)

| DESIGN | Claim | Fresh Seeds | Artifacts |
|---|---|---|---|
| `11.50` | **One-hop routed beat (`R6`):** the organism carries a two-step chain (`x -> o -> a`) through its own trajectory via the routed beat, passing `R6` (`8/8` and `7/8`) with no loss elsewhere. | `241–256` | `d264_gate_routed_beat` |
| `11.53` (1 & 2) | **1,024-oscillator memory scale (with computed screen):** at 448 registers, learns 96 cues from reward alone (`0.965–0.989`; nulls `0.23–0.33`), survives kill-and-restart and a second set, and learns 384 cues (`0.970–0.983`, 390–398 registers carved). | `257–264` (`8/8`) | `d273_prereg` |
| `11.57` | **Unified organism on the Gate:** passes `R1`, `R2`, `R3`, `R4`, `A12` on both seed sets (`8/8`), and `R6` (`8/8` on `273–280`, `7/8` on `265–272`). | `265–280` | `d276_gate_unified` |
| `11.61` (`d282`) | **Physical selection replaces the screen at 1,024 oscillators:** with no computed ranking, 448 registers (width 64) learn 96 cues by reward alone at `0.942–0.990` (mean `0.974`; nulls `0.194–0.282`) using lit-only lateral inhibition plus two broadcast gates (decoupled gap and encoding feedback gate). | `281–288` (`8/8`) | `studies/d280_selection_scale/results/d282fresh` |
| `11.62` (`d283`) | **Keys learned by local physics:** at 448 registers with physical selection, a local Hebbian-trace law matches computed running-average keys on 96 cues (`0.923–0.989`, mean `0.970` vs `0.980`, mean diff `-0.010`, nulls `0.201–0.332`). | `289–296` (`8/8`) | `studies/d280_selection_scale/results/d283fresh` |
| `11.82` (`d304`) & `11.87` (`d308`) | **Physical evidence gate & fast revision:** the physical stack keeps `R1–R4` (`16/16`), relearns a changed rule within 40 trials (`14/16` in `d304`; `16/16` mean `1.000` with nudge 4 in `d308`), and passes `R5` (10-trial revision) on `15/16` with nudge 4 (claim line 14; controls `<= 0.375`; strictest all-seeds Gate reading missed by 1 seed, `324`). | `305–320`, `321–336` | `studies/d304_fresh`, `studies/d308_fresh` |

### Stage 2 & 2+: Context-Shaped Learning, Shared Context & Long-Range Sequences (`11.101–11.279`)

| DESIGN | Claim | Seeds & Reuse Disclosure | Artifacts |
|---|---|---|---|
| `11.101` (`d321`), `11.109` (`d330`), `11.114` (`d336`) | **Stage 2 earned and closed (2 and 8 contexts/cue):** context read at cue onset as a bounded gain (`g = 1/2`) from slow log-spaced bells; closed with 0 physical-audit mismatches at 2 contexts (`7/8 >= 0.85`, mean `0.949`) and re-closed at 8 contexts/cue (`8/8`, mean `0.982`, Gate `R1–R5` `8/8`). | Fresh: `361–368`, `377–384`, `385–392` | `studies/d321_context_fresh2`, `d329_hybrid`, `d335_home` |
| `11.127` (`d347`) | **Stage 2 re-closed at 32 contexts per cue (`FS4R`):** sibling search (`gain_split="sibling"`, `imprint="recruited"`, `sibling_recency=True`) achieves `8/8 >= 0.85` at `K = 32` (mean `0.917`, nulls `<= 0.266`, `<= 8` memories/target), `S8` `7/8`, Gate `R1–R4` `8/8`, `R5` `7/8`, physical audit `C6` 0 mismatches. | Fresh: `431–438` | `studies/d346_sibling/results347` |
| `11.138` (`d368`) | **Stage 2 re-closed + shared context transfer (`FS4RXOST`):** all three parts hold—**Part S** (`K = 32` `8/8`, range `0.850–0.973` with seed `467` right on the `0.850` line, mean `0.923`; `S8` `8/8`, mean `0.995`; Gate `R1–R5` `8/8`; `C6` 0 mismatches), **Part C** (repaired claim bells carry one cue's context classes to a new cue: held-out `0.802–0.969`, mean `0.903` vs `0.432` without; `other` mean `0.130`), **Part G** (many-cues transfer, distinct from composition `G2`: errors `316` vs `604`, ratio `0.524`; target 0 kept on `7/8`, line 7). *Explicitly not earned in `11.138`:* one-shot learning (first block `0.30–0.39`) and stable duplicate count (`7–9` memories/target). | Fresh: `461–468` (S), `471–478` (C), `481–488` (G) | `studies/d368_fresh` |
| `11.140` (`d370`) | **Sequence depth 2 earned (`F1`, pre-exact-kernel):** separates `A->B->C` from `X->B->C` (`8/8`, `0.96–1.00`, mean `0.984`; nulls `<= 0.29`; no-history learner `0.23–0.27`). *(Depth 4 missed its bar at `5/8`, see §3; note `11.140` ran before the `11.148` exact-kernel switch.)* | Fresh: `491–498` | `studies/d370_fresh` |
| `11.189` (`d385`) | **Long range closed at 16-back and 32-back (`FCX`, exact kernel):** with family credit, **Part H** holds at depths 2, 4, 6, 8 (`8/8` each, minima `0.92–0.97`); **Part L** holds at **16-back** full training budget (`8/8`, `0.85–0.93`, bar `>= 0.80`) and **32-back** quarter training budget (`7/8 >= 0.65`, range `0.51–0.90`, mean `~0.74`, `+0.128` mean over `XPSR`); **Part S** holds at `K = 32` (mean `0.992`), Gate `R1–R5` `8/8`, `C6` 0 mismatches. *Closure covers 16- and 32-back only.* | Fresh: `701–708` (S), `731–738` (H), `741–748` (L) | `studies/d385_fcx_claims` |
| `11.231` (`C64f`) | **64-back learned on fresh seeds:** `8/8` valid runs reach mean `0.852` (sd `0.109`, range `0.672–0.969`), passing `H-CONFIRM-fresh` (bar: mean `>= 0.72`, `>= 6/8` at `>= 0.65`). *(See §3 for `H-CONFIRM-dev` missing high at `0.916` and earlier unlaunched 64-back candidates `C64R`/`C64B`/`C64C`.)* | Fresh (first use of `1301–1308`): `1301–1308` | `DESIGN 11.231` |
| `11.263` (`11.244`) | **Key-write lever (`write_keys="none"`) confirmed:** leaving key rows untouched during the EP write reduces **Part A (32-back)** key wear to `0.0000–0.0002` of the wear law (`8/8`) and empty-acceptance searches to `0.0000–0.0002` (`8/8`), and holds all registered lines across Part B (64-back lever vs reused `C64f`), Part C (`K = 32`), and the Gate, with no accuracy loss (no accuracy gain claimed). Adopted as the standing research configuration (`11.268`; Python code default stays `"all"` for exact reproduction of older runs). | Part A (32-back, fresh for 32-back): `1301–1308`; Part B (64-back): lever fresh vs reused `C64f` `1301–1308`; Part C (`K = 32`, fresh): `1701–1704`; Gate: fresh `1801–1808` (plus dev `101–104`) | `studies/d1244_confirm` |
| `11.264` & `11.279` | **Depth-step measurements (32→64 and 64→128 back; depth law stays open):** on `1301–1308`, the 32→64 octave costs a factor `1.31` in training budget (`90% CI [1.07, 1.59]`, cost detected, `11.264`); **128-back** (`11.279`) holds every control and tier line (`LAW`, fresh-seed leg) with 64→128 factor `1.10` (`90% CI [0.96, 1.25]`—excludes the first law, does **not** separate the power law from zero cost; `11.344` notes a flat-cost cell would pass about half the time). | `1301–1308` (fresh at 128-back; **disclosure:** `11.264`'s lines in `11.249` were committed *after* `C64f` was read in `11.231`, so the 64-back half of 32→64 was already seen) | `d1244`, `studies/d1255_fresh128` |

### Stage 3: 64-Oscillator Pacemaker (`11.280`, `11.336`, `11.341`)

| DESIGN | Claim | Fresh Seeds & Caveats | Artifacts |
|---|---|---|---|
| `11.280` (`11.269`/`11.274`) | **Pacemaker `K = 32` retest holds (amended measure):** on 4 fresh seeds, the 64-oscillator pacemaker meets every control and all three lines at `K = 32` under the amended stray-filtering race measure (`11.274`, revised after a post-hoc trace of `11.267`'s failure) and also passes `11.215`'s unedited table (`3/4`). *Caveat: `11.256` as originally preregistered did not hold; adoption remains a PI ruling.* | Fresh: `1901–1904` | `DESIGN 11.269`, `11.280` |
| `11.336` & `11.341` | **64-oscillator pacemaker holds at 64-back (pre-lever `11.256` organism):** on 4 fresh seeds, the pacemaker stands at `+0.007` vs the exact cycle (`0.980` vs `0.973`, slots `67–85`, nulls `0.237–0.281`), holding key `HOLDS` (independent review `11.341`). **Caveats (`11.341`):** only 4 seeds; without one seed the paired mean drops to `+0.002` (1 eval trial = `0.0026`); the allowed bound permits `3.4%` errors vs exact's `2.7%` (~`1.24×`); `11.341` records a miss at checkpoint 120; lever (`write_keys="none"`) not joined; 128-back untested under pacemaker. | Fresh: `2301–2304` | `DESIGN 11.331`, `11.336`, `11.341` |

### Embodied Resonant Organism Frontier Stages 1A–6B (`d411–d423`, `DESIGN 11.381–11.393`)

*All studies below are self-contained pure-physics side studies (zero neural networks, zero `A*`/`BFS`/`Dijkstra`/queues, zero `pickle`, zero bare `assert`s) with pre-fresh cryptographic `PREREG_LOCK.json`, exact `2^20` DP Wilcoxon + Holm-Bonferroni correction, `python3 == python3 -O` parity, and multi-round zero-truncation independent `claude-opus-5-5` or `claude-fable-5-2` adversarial audits. They remain distinct from `program/claims/` formal promotion until separately submitted via scoped packets.*

| DESIGN | Study & Embodied Frontier Result (Audit-Calibrated) | Fresh Seeds | Artifacts |
|---|---|---|---|
| `11.381` (`d411_v4`) | **Delayed temporal credit (`TEMPORAL-1..3`, `TC1–TC5`):** centered `±β` Boltzmann EP + predictive `(M_SR, w_R)` confirms all `5/5` Holm rungs (Opus R2 PASS). | `641–660` (`n = 20`) | `studies/d411_delayed_temporal_credit_v4` |
| `11.382` (`d412`) | **Stage 1A harness removal (`HF1–HF4`):** shared-frame non-abelian `Sp(2)` vs `SO(4)` multi-hop composition (`15/15` exact `1.000` at `L = 8`) + bidirectional `E_plan` projective planning (Opus R2 PASS). | `521–535` (`n = 15`) | `studies/d412_harness_free_projective_planning` |
| `11.383` (`d413`) | **Stage 1B harness removal (`SG1–SG4`, `PARTIAL`):** zero-`-8`-gap sensory-onset pulse (`SG1 +64.0 pp`, `18/2/0`) + self-gated continuous-ODE delayed eligibility across distractors + silence (`SG2 +40.4 pp`, `SG3b +37.9 pp`, `20/0/0`). *Honest fail:* `SG4` missed on `1/20` unbuffered audit probe (`seed 371`; Opus R2 PASS). | `361–380` (`n = 20`) | `studies/d413_self_gated_ode_credit_context` |
| `11.384` (`d414`) | **Stage 2 Unified Resonant Amoeba & 3D Three.js Observatory (`6/6` rungs, `10/10` Holm contrasts):** closed-loop Petri-dish foraging (`WORLD-2`), non-abelian `E_-` planning (`THOUGHT-3`, `0` language channels), resonance-gated `Think/Wait` vs `Act` (`AGENCY-1`), continual novelty revaluation (`AGENCY-2`), closed-loop occlusion/flip (`AGENCY-3`, multi-factor caveats disclosed; `143/143` `py == pyO`, Opus R3 CLEAN SIGNOFF + Victory Audit). | `3001–3020` (`n = 20`) | `studies/d414_resonant_amoeba_observatory` |
| `11.385` (`d415`) | **Stage 2B Geometric Active Questioning (`3/3` valid `AQ1–AQ3`, `AQ4` withdrawn):** active questioning beats blind rushing (`+1.567`, `20/0/0`), max-`Q` beats random probes (`+1.322`, `20/0/0`), `Sp2_ch2` vs `SO4_ch4` polarity commutator viability (`+1.633`, `20/0/0`, reversing on `E_+` `+2.121` crossover). *Withdrawn:* `AQ4` due to `c_probe` null shift (Opus R3 PASS). | `701–720` (`n = 20`) | `studies/d415_active_questioning_curiosity` |
| `11.386` (`d416`) | **Stage 3A Menu-Free Continuous Curiosity & `SO(8)` Control (`CC1–CC4`, `4/4` Holm; `CC3`/`CC4` narrowed):** continuous SNR curiosity beats blind (`+0.723`, `20/0/0`) and bare-`Δ` under anisotropic noise (`+0.787`, `20/0/0`); self-calibrated gate (`CC3`, narrowed to dish Bayes ceiling) & 3-geometry `SO(8)` control (`CC4`, higher param count disclosed; Opus R3 PASS WITH MINOR). | `41611–41630` (`n = 20`) | `studies/d416_continuous_curiosity_probe` |
| `11.387` (`d417`) | **Stage 3B Real Wikidata `Z_math` Semantic Bridge (`ZM1`, `ZM2a/b`, `ZM3`, `4/4` Holm & Nadeau–Bengio):** noise-aware questioning (`+0.102`, `20/0/0`), bistable working-context latch across 3 real distractors (`+0.382`, `96.7%` ceiling, `20/0/0`), and 96-bond `U(1)` EP + 2-hop `Entity→Country→Language` selective revaluation (`+0.170`, `20/0/0`) directly on `Z_L3_fc_lohe_g10` (Opus R3 PASS WITH MINOR). | `41711–41730` (`n = 20`) | `studies/d417_zmath_working_context_curiosity` |
| `11.388` (`d418`) | **Stage 4 Tabula-Rasa Live-Learning Amoeba (`4/5` CONFIRMED, `L2` NOT_CONFIRMED):** online learning from `body_C = 0` (`L1a +5.40`, `20/0/0`; `L1b +4.96`, `19/0/1`, `93.4%` late precision), mid-life global polarity reversal (`L3 +6.55`, `20/0/0`), `2,000`-tick homeostasis (`L4 +6.55`, `17/0/3`; `κ > 18` Bessel defect caught by Opus R1, `0%` exposure on homeostatic arms, patched replay `+5.99` `18/0/2`). `L2` null (`-0.103`; Opus R2 PASS WITH MINOR). | `41811–41830` (`n = 20`) | `studies/d418_living_amoeba_learning` |
| `11.389` (`d419`) | **Stage 4B Pure-Physics Continuous 2D Maze Navigation (`5/5` CONFIRMED):** U-cup escape (`MZ1` `20/20` vs `0/20`), multi-turn labyrinth (`MZ2a/b` `3.95` vs `0.00` goals), Tolman dynamic shortcut regrowth (`MZ3` `7.0×` shorter paths, `20/0/0`), delayed-match T-maze (`MZ4` `120/120` vs `60/120`); `0 / 42,806` wall crossings verified (Opus R1 + Fable 5.2 R2 PASS WITH NOTES; Darkfield Observatory `18420`). | `41911–41930` (`n = 20`) | `studies/d419_resonant_maze_navigation` |
| `11.390` (`d420`) | **Stage 5A Zero-GPS Oscillator SLAM & Dual-Row Phase Bells (`5/5` CONFIRMED, pre-fresh git lock `e0f4ae882`):** multi-life mastery (`EG1a +4.78`, `17/0/3`), causal blank-slate EP (`EG1b +39.75`, `20/0/0`), Hermitian landmark anchoring (`EG2 +2.43`, `19/0/1`; pure in-trial drift reduction `p = 8.5e-4`), two-sheet multi-room atlas (`EG3 +1.91`, `17/1/2`), zero-GPS learned/reversed T-maze (`EG4 +0.266`, `20/0/0`, `S9` centering `+0.241` `20/0/0`; `0 / 143,423` wall crossings; Fable 5.2 PASS WITH NOTES; Observatory `18421`). | `42011–42030` (`n = 20`) | `studies/d420_egocentric_bells_maze` |
| `11.391` (`d421`) | **Stage 5B Complete Unified Rat-Maze Organism (`PARTIAL — 4/6 CONFIRMED`, pre-fresh git lock `4f7b5a332`):** `R3` zero-pickle byte kill-and-restart in 21-wall `6×6` maze (`C1 +3.53`, `13/0/7`), hidden relocation extinction (`C2 +2.65`, `12/6/2`, threshold-triggered patch disclosed), directed `W_seq` (`C4 +1.63`, `13/2/5`; duration-matched SLAM drift `2.07×` lower `20/0/0`), zero-shot bilinear `G2` composition (`C5 +0.238`, `77.9%` vs `54.2%`, `17/1/2`). `C3` (`-0.361`) and `C6` (`-0.275`, though `14.4×` capital conservation `S8` `19/0/1`) NOT_CONFIRMED; `0 / 261,982` wall crossings (Fable 5.2 PASS WITH NOTES; Observatory `18422`). | `42111–42130` (`n = 20`) | `studies/d421_complete_rat_maze_organism` |
| `11.392` (`d422`) | **Stage 6 Strategic Causal, Time-Cell, `SU(2)`, & Proto-Language Living Mind (`PARTIAL — 5/6 CONFIRMED`, pre-fresh git lock `e8108051a`):** endogenous `ρ=2.0` time cells (`ST2 +2.27`, `80.5%` vs `54.8%` eff `19/0/1`), `SU(2)` vs `U(1)` order-sensitive portals (`ST3a 100% vs 50%`, `20/0/0`), constant-cost spatial active questioning (`ST3b +0.215`, `20/0/0`), `7×7` 33-wall `R3` gauntlet (`ST4 +2.84`, `15/0/5`), `64 B` `MOUTH→EAR` transfer (`ST5 +8.55` vs scrambled `20/0/0`, `S8 +4.61` vs Silent `19/0/1`, `44.5×` toxin drop, `0.0` severing err). `ST1` NOT_CONFIRMED (`+1.12`, `p = 0.097`); `0 / 261,534` wall crossings (Fable 5.2 PASS WITH NOTES; Observatory `18423`). | `42211–42230` (`n = 20`) | `studies/d422_causal_nonabelian_organism` |
| `11.393` (`d423`) | **Stage 6B Generalized Multi-Floor Product-Graph Sequential Reasoning (`PASS 6/6` locked; honest Fable 5.2 calibrations, pre-fresh git lock `3bdd5f965`):** 4-wing starfish hub (`SQ1 +3.28`, `17/2/1`, `85.0%` vs `21.7%`), 3-floor `K=2` chain (`SQ2 +1.12`, `11/8/1`), cross-regime `W_seq` credit (`SQ5 +2.24`, `16/1/3`), order-dependent lock + `R3` (`SQ6` locked `+4.45` `20/0/0`, **deconfounded `max_floors=6` + sym `R3` `+3.624`, `20/0/0`, `p = 1.91e-6`**, `98.3%` vs `43.3%`). **Fable `N1` calibrations:** `SQ4` cites neutral `S4` vs `NoWSeq` (`+1.300`, `15/3/2`, `p = 0.00557`); `SQ3` downgraded from gain `88.0` (`+4.13`) to `d422`-matched `gain = 34.0` (`+3.55`, `14/6/0`, `p = 1.22e-4` at `eval=30`; `+0.374`, `p = 0.032` at `eval=50`; Phase-2 `none` ceiling `5.89`); `0 / 201,040` wall crossings, `0 / 5.93M` Lyapunov viol (Fable 5.2 PASS WITH NOTES; Observatory `18424`). | `42311–42330` (`n = 20`) | `studies/d423_causal_sequence_chaining` |
| `11.396` (`d424`) | **Stage 7 Embodied Coherence Capital & Noisy Multi-Floor Chaining (`PARTIAL — 3/6 CONFIRMED`, pre-fresh git lock `348be8388`):** **resolves `d421 C6`** via shared-pool cross-bank capital reallocation (`CC7-5 +4.424`, `19/0/1`, Holm `6.68e-5`, decoys `27 vs 99`), **resolves `d423 N2/N3`** via noisy local phase-resonator multi-floor chaining + symmetric `R3` (`CC7-6 +1.309`, `14/4/2`, Holm `0.00671`, clean single-factor), and `CC7-2` SNR doorway arbitration (`+8.86`, `20/0/0`, downgraded for `~14%` scent-blend confound `C1`). `CC7-1` missed primary (`+1.85`, Holm `0.316`, though `S1` path `-4.78` `q=0.003`), `CC7-3` scalar `I_t` null (`-0.149`), `CC7-4` ungated chiral capital collapsed (`+0.204`); `0 / 209,389` wall crossings, `0 / 7.22M` Lyap viol (Fable 5.2 `MAJOR_ISSUES` on attribution, `13` diagnostics archived). | `42441–42460` (`n = 20`) | `studies/d424_coherence_capital_strategies` |
| `11.397` (`d425`) | **Organ 4 Analytical `O(D)` Procrustes Gauge-Transport & Spherical Relaxation (`5/6 CONFIRMED` [`OG1–OG5`], `OG6` downgraded inconclusive, pre-fresh git lock `20705df75`):** **real held-out WikiText-2 `test` (`OG5`, `20/20` article-disjoint chunks):** `135.44` vs `144.27` PPL (`20/0/0`, Holm `1.14e-5`; `D12` single-factor ablation proves **`-16.91` PPL purely from analytical `R_w ∈ O(64)`** + `-1.14` PPL from nematic relaxation → `131.91` PPL, zero neural weights; honestly trails discrete `KN-Trigram 76.37`); `OG1` relative clauses (`89.4%` vs `21.5%`, `M3` DOF caveat), `OG2` depth-2/3 zero-shot (`65.7%` vs `8.3%`, `M2` span-deletion caveat), `OG3` bidirectional relaxation (`100%`, `0 / 839k` Lyap viol), `OG4` `< 0.26 ms` zero-drift online insertion (`100%`, `0.0` drift/forgetting). `OG6` Wikidata `Z_math` inconclusive (`p_NB = 0.089`, Ridge `0.580` beats `O(D)` `0.519` — proving many-to-one facts need contractive fiber projections; Fable 5.2 `PASS-WITH-REPAIRS`). | `42511–42530` (`n = 20`) | `studies/d425_organ4_procrustes_gauge_npd` |

---

## 2. Registered Non-Fresh & Development-Seed Confirmations (Not Fresh-Seed Claims)

| DESIGN | What Was Tested | Seeds & Scope | Outcome |
|---|---|---|---|
| `11.248` | Exact cycle bridge (`cycle="exact"`) vs as-built Stage-2 organism. | Dev seeds `101–104` (Gate), `105–106` (32-back, `K = 32`) | Every control and line held (`B-LEARN +0.022` at 96). |
| `11.346` | **`one_turn` at 64-back** (auxiliary windows folded inside one item's turn, pre-lever `11.256` organism). | **Reused** `11.331` seeds `2301–2304` (reference arm not rerun) | Every control and line held (`0.973` vs stored `0.980`, paired diff `-0.0065`, SE `0.0025`). Fresh side-by-side needed to resolve small cost; lever not joined. |
| `11.349` | **`one_turn` on the Gate** (`R1–R5`, pre-lever `11.256` organism). | **Development** Gate seeds `101–104` | `20/20` rung lines passed (`R1–R5` on `101–104`); no fresh Gate seeds run yet. |

---

## 3. Selected Preregistered & Registered Failures (Recorded as They Fell)

*Selection rule:* Includes **all** fresh-seed preregistered failures on the
Resonant Organism, plus key development launch-guard failures that stopped
planned fresh runs (`11.147`, `11.155(c)`, `11.159`, `11.191`, `11.201–11.207`),
and the registered Living Vacuum failures (`11.276`, `11.286`, `11.316–11.322`).

| DESIGN | What Was Tested / Claimed | What Fell | Seeds |
|---|---|---|---|
| `11.72` (`d294`) | Full physical stack keeps `R1–R4` at 448 registers. | `R4` `6/8` (needed 7): maturity counted hearings rather than learned answers (fixed by physical gate, `11.74`). | `297–304` (fresh) |
| `11.92` (`d313`) | Without heat, avoidance coupling explores and passes `R5`. | `R1–R5` passed `16/16`, but one preregistered null (`shuffled_A 0.465` vs `0.45` bar) failed; no claim made. | `337–352` (fresh) |
| `11.99` (`d319`) | First Stage 2 fresh test (context world). | `C1` failed (`5/8 >= 0.85`, mean `0.840`): traced to split cascades from a context-shrinkage defect on failures. | `353–360` (fresh) |
| `11.105` (`d325`) | First all-physical Stage 2 closure attempt. | `C3` failed (`P/Q 0.927` on one seed vs `0.95` line): additive context drive let target homes answer context cues (fixed by onset gain, `11.109`). | `369–376` (fresh) |
| `11.125` (`d353`) | First fresh test of claim bells (context transfer). | `C1, C2, C4, C5` held, but `C3` (no harm, `4/8`) and `C6` (Gate `R5 0/8`) failed due to a common claim chord (fixed by population centering, `11.128`/`11.138`). | `421–428` (fresh) |
| `11.132` (`d360`) | `FS4RX` Stage 2 re-closure + shared context. | `Part C` missed `C6` (`A after B` min `0.972` vs `0.98`); `Part S` missed `C4` (`A after B` `0.979` and `R3 7/8`). Resolved in `d368` (`11.138`). | `441–458` (fresh) |
| `11.140` (`d370`) | Sequence depth 4 (`F2`) on fresh seeds. | Missed `F2`: `5/8 >= 0.85` (needed 6; mean `0.860`). Later solved by family credit (`11.189`). | `491–498` (fresh) |
| `11.147`, `11.155(c)`, `11.159` | Development launch guards (`d379` G3, physical-gate B8, `d380` KEEP). | Each failed its development guard (`G3`, `B8`, `KEEP`), preventing `d380` from launching on fresh seeds until family credit + exact kernel (`d385`, `11.189`). | dev |
| `11.191`, `11.201–11.207` | Earlier 64-back attempts (`11.191` stage B; `C64R`, `C64B`, `C64C` reserved on seeds `811–818`). | `11.191` stage B failed in the 64-item world. `C64R` (`FCXP0KB 0.640` missed L1), `C64B` (`FCXPB1 0.595` failed BL1–BL3), and `C64C` (`FCXPB2 0.436` failed GD/RL1–RL3) **never launched** on fresh seeds `811–818`. | dev (`811–818` unrun) |
| `11.231` (`C64d`) | 64-back development-arm prediction interval. | `H-CONFIRM-dev` failed *high*: mean `0.916` landed above the committed upper bound (`0.899`), while `H-CONFIRM-fresh` held (`0.852`). | `105–106` (dev) |
| `11.267` (`11.256`) | First full 64-oscillator pacemaker test. | 6 of 7 lines held (`32-back`, `Gate 20/20` on dev `101–104`, controls), but `P-K32` failed the physics-gate race clause (`1/4` vs `3/4`) even though targets scored `1.000`. Retested under amended measure in `11.280`. | `1401–1404` (fresh) |
| `11.276` | **Living Vacuum — 2D hole test (fresh seeds):** does a learning lattice hold a vortex pair as long as its frozen twin? | **`HOLD` failed (`0/8`, as expected):** living arm lost its pair at steps `26,150–27,350`, while the frozen field held to the `60,000` horizon. The other 5 lines held. | `11–18` (fresh) |
| `11.286` | **Living Vacuum — 2D settled living runs (fresh seeds):** equilibrium match across 4 unseen `r`. | `27/27` settled alive runs matched fixed-lattice `K` within `0.21%`, **but `V-ALIVE` failed (`32/33`)**: `r = 8` at `0.98` of the fold, seed `11`. | fresh (`55` runs) |
| `11.297` (`11.270`) | 256-back rung (6 bands vs 7 bands on lever organism). | Controls, validity (`4/4` each arm), and 7-band lines held, **but three bold 6-band hand-off lines failed** (6-band share `0.0464`, above the hand-off model's ceiling). | `1301–1304` (reused) |
| `11.316`, `11.320`, `11.322` | **Living Vacuum — 1D conserving learning law** (kink drag, added inertia, top speed). | Development-only, with registered failures: `11.316` failed energy control `C-C1` (so reported as measured, not a finding) and `V-COV` (`3/4`); `11.320` passed `R-C1` (`1.6e-10`) and `M-AFTER` (`0.9995–0.9999`) but failed `R-SPEED` (`4/12`); `11.322` failed `T-SAME` (`3.29%` spread vs `1%` limit—push-radiation balance, not a Lorentz ceiling). | dev |
| `11.339` | First stream-twin comparison (`11.338`). | Failed on two lines due to a fault in its own comparison tool caught by review before completion; corrected comparison passed in `11.340` (`11.339`'s verdicts remain on record). | dev |
| `11.353` | First development look at `measure_first` (`L0` late reward). | 2 of 3 paths held level; 1 collapsed to chance (`F107_t2`, `0.266`), failing its cheap screen. Repaired with computed `keep_recall` (`11.354–11.355`). | `107` (dev) |
| `11.383` (`d413`) | Stage 1B `SG4` zero-onset-interference EP audit probe. | `19/20` seeds exact `0.0`, `1/20` (`seed 371`) jumped abruptly across cues without a gap (`rel_err = 6.50e-6 > 0`); study sealed `PARTIAL`. | `361–380` (fresh) |
| `11.385` (`d415`) | Stage 2B `AQ4` varying-cost active-questioning contrast. | **Withdrawn post-audit (`D1/C1`):** changing `c_probe` (`0.40` vs `0.80`) shifted the uninformed `q = 0.5` null to `+0.40 > 0`. | `701–720` (fresh) |
| `11.388` (`d418`) | Stage 4 `L2` moving-goal rim/curl escape net viability. | **`NOT_CONFIRMED` (`-0.103`, `9/1/10`, Holm `0.574`):** rim escape cut wall-sticking `4.62×` but exposed the amoeba to `+1.15` more interior Red hits. | `41811–41830` (fresh) |
| `11.391` (`d421`) | Stage 5B `C3` (noisy rat-maze SNR curiosity) & `C6` (`BudgetRule` endurance score). | Both **`NOT_CONFIRMED`** (`C3 -0.361`, `C6 -0.275`). `C6` conserved coupling capital `14.4×` (`S8 19/0/1`), but per-bank clips prevented cross-bank reallocation (proved formally in Wave 11 `EmbodiedCoherenceCapital.lean` Thm 6). | `42111–42130` (fresh) |
| `11.392` (`d422`) | Stage 6 `ST1` decoupled max-peak `Key → Door → Goal` causal subgoal. | **`NOT_CONFIRMED` (`+1.12`, `13/0/7`, Holm `0.097`):** led directly to Wave 10 `CausalSequenceChaining.lean` and Stage 6B (`d423`) coupled multi-floor product-graph relaxation. | `42211–42230` (fresh) |
| `11.393` (`d423`) | Stage 6B `SQ3` locked primary (`decoupled_portal_gain = 88.0`). | **Downgraded / caveated post-Fable `N1`:** `88.0` was `2.59×` higher than `d422`'s locked `34.0`. Directional advantage survives at `d422`-matched `gain = 34.0` (`+3.55` at `eval=30`, `+0.374` at `eval=50`), while a Phase-2 `none` arm (`5.89`) exposes `6/20`-seed residual coupled detours. | `42311–42330` (fresh) |
| `11.396` (`d424`) | Stage 7 `CC7-1` (habit pruning score), `CC7-3` (scalar `I_t`), `CC7-4` (ungated chiral modes), `CC7-2` (`C1` confound). | `CC7-1` underpowered (`+1.85`, Holm `0.316`; `S1` path `-4.78` sig); `CC7-3` genuine null (`-0.149` — non-directional scalar `I_t`); `CC7-4` null (`+0.204` — chiral capital starved to `0.043` in open space); `CC7-2` downgraded for `~14%` scent-blend confound (`D9/D10`); `C2` thermodynamic ledger retracted (`D3`). Targeted directly in Stage 7B (`d426`). | `42441–42460` (fresh) |
| `11.397` (`d425`) | Organ 4 `OG6` Wikidata `Z_math` rigid `O(D)` Procrustes vs TransE & `OG2`/`OG5` folding. | `OG6` downgraded to **inconclusive** (`p_NB = 0.089`, canonical `-0.018`, unconstrained Ridge `0.580` beats rigid `O(D)` `0.519` on many-to-one relations); `OG2` span-deleted rather than composing `R_super`; WT2 cosine lag-2 slightly hurt (`132.44` vs `131.91`). Targeted directly in Organ 4B (`d427`). | `42511–42530` (fresh) |

---

## 4. Recent Key Development Findings (No Claim Yet)

- **Late reward `L0` repaired screen (`11.354–11.355`):** Seed `107` at 32-back (pacemaker 64, cycle `"exact"`): 15 new runs—2 new as-built paths (`B`: 5 total, mean `0.990`), 6 paths of `measure_first` + computed `keep_recall` (`FK`: mean `0.985`), 6 paths of non-physical `peek` control + `keep_recall` (`PK`: mean `0.979`), plus 1 full-life bit-identity twin. All 12 changed-order lives were valid and within `0.02` of as-built. *Only `L0` has been screened; `L1–L4` have never run.*
- **Mute homes (`11.356–11.360`):**
  - *Empirical (post hoc, stored records only, no new run, not yet reviewed by a second reader, `11.359`):* across 1,156 stored homes, a 2-unit home's relative key angle $\delta$ is spread evenly around the circle, so ~1% fall within $|\delta - \pi| \lesssim 0.0316\text{ rad}$ and cancel their monopole bell strike even when lit at full power.
  - *Formal (`11.360`, Lean `SpineOrganismBridge.lean`, reviewed by Opus 5.5):* proves the exact algebraic identity `w₀ + w₁ = 0 ↔ cartesianEnergy (pairBond 1) w = registerPower w / 2`.
- **Honest physics downgrades (`11.257`, `11.260`, `11.261`):** 3D diamond lattice at $K = 2/\pi$ is disordered (*"close as a number, not as a derivation"*, `11.257`); free-phase CLR runs do not self-tune to $2/\pi$; March gauge-skyrmion mass `330` was refuted by the no-kick thermal floor (`332`, `11.260`).

---

## 5. Open Organism Problems & Stage 7 Frontier (`DESIGN 11.394`)

- **Habit fossilization & missing efficiency optimization (`d423` Observatory → Stage 7 `d424 CC7-1`):** additive `W_seq` reinforces obsolete routine prefixes after goal relocation; requires shared-pool Coherence Capital competition weighted by reward/energy efficiency (`Δreward/ΔE`) + idle decay.
- **Model-based (`ψ`) vs model-free habit (`W_seq`) arbitration & doorway blinding (`d424 CC7-2`):** active `W_seq` waypoints currently mute frontier curiosity `(1 - w_val)` past narrow doorways; requires free-energy / field-SNR arbitration.
- **Active Sherman–Morrison novelty `I_t` & emergent chiral strategies (`d424 CC7-3..CC7-5`):** coupling whiskers and live `I_t = log(1 + z_tᵀ S_t⁻¹ z_t)` into competing chiral sensorimotor modes (`ChiralRing` `±90°` wall-glide vs open sweep) under a binding shared `BudgetRule` capital pool (`Wave 11 Thm 6`).
- **Noisy / partial-observability regime sensing (`d423 N2` → `d424 CC7-6`):** replacing `d423`'s clean global `regime_sig` vector with local noisy regime cues filtered via phase-lock/bells.
- **Organ 4 Compositional Language Engine (Zero-NN Procrustes Gauge Transport + Recursive `NPD` Folding):** bridging embodied non-abelian transport (`d412`/`d415`/`d422`) and `Z_math` (`d417`) onto syntax/role binding over real corpora.
- **Classic nursery items still open:** joining `write_keys="none"` + pacemaker + `one_turn`, fresh-seed `L0–L4` late reward, depth scaling law (`11.344`), `R6_life` / Tests 4–5, and head-to-head external recurrent baselines.

---

## 6. Machine-Checked Lean 4 Proof Library

As of `DESIGN 11.397` (2026-11-29, unified `main`), `Foundation/` contains **461 `.lean` files**
and **2,551 registered nodes** (`2,550` kernel-proven, `1` `.assumed` definition
`K_BKT = 2/π` in `Rung1_EM_2D/Critical.lean`; **zero `sorry`**; all `2,550` proven
nodes use only Lean's standard three axioms `[propext, Classical.choice, Quot.sound]`;
rung-clean; root-flag checked; `yaml.safe_load` verified clean across all `2,551` nodes).
Authoritative machine status lives in
[`generated/registry.yaml`](../../../generated/registry.yaml); a prose guide
lives in [`docs/LEAN_ATLAS_2026-11-07.md`](../../../docs/LEAN_ATLAS_2026-11-07.md).

Root-class breakdown: `144` `spine`, `355` `rooted`, `102` `controller`, `39`
`scaffold`, `1,604` `mathematics`, `307` `unrooted`.

Highlights directly backing the unified organism, embodied cognition, and Platonic Zero-NN physics:
- **`MotherSpine.lean` & `SpineOrganismBridge.lean` (`11.360`):** Unified matrix-oscillator energy generating both twisted $U(1)$ organism dynamics and curved $SU(2)$ frames, plus the mute-home monopole-blindness identity.
- **Embodied Living Mind & Organ 4 Waves 7–12 (`12` new modules, `+120` nodes):** `BidirectionalPlanningLandscape`, `ActiveQuestioningAgency`, `ActiveQuestioningHorizon`, `SemanticManifoldBridge`, `SpinorPolarityDoubleCover`, `NonAbelianWorldViability`, `SpatialConductanceNavigation`, `HermitianLandmarkPhaseLock`, `CausalSubgoalAndTimeCells`, **`CausalSequenceChaining.lean`** (`8` theorems, `6` `.rooted`), **`EmbodiedCoherenceCapital.lean`** (`6` theorems, `4` `.rooted`), and Wave 12 **`ChiralStrategyAndGaugeComposition.lean`** (`6` theorems, `5` `.rooted` + `1` `.mathematics`, 3-round Fable 5.2 `PASS: 0 Blocking, 0 Substantive`: logistic habit-pruning extinction, SNR/Hill doorway preservation, `Spine` chiral wall-following invariance, `MotherSpine` SVD Procrustes `SO(D)` non-commutativity vs abelian `List.Perm` collapse, `NPD` associative clause folding, and gauge relaxation capital ascent).
- **Platonic / Zero-NN / Compression Spine (`27` new modules, `+470` nodes):** Modules `1–22` (`PlatonicProcrustes`, `UniversalCouplingManifold`, `ZeroNNFrontierTheorems`, `SpectralLoheNystromDuality`, `LivingMindZMathBridgeLaws`, `RingBufferRoPEKVShareLaws`, `IsotropySNRTradeoffLaws`, `CausalBurgShermanMorrison`, `FoldCoreVirtualMemoryLaws`, `MolecularFieldGeometry`, `DarbouxEnsembleGeometry`) + Crown Jewel **`CoherenceCapitalPlatonicLohe.lean`** (`19` theorems, `2` `.rooted`: $C = I_\phi \cdot \sqrt{\mathrm{PR}}$ exact Nyström self-tuning fixed point at $p = 1/2$, `SU(2)` quaternion Lohe ascent, `NPD = 0` sub-Fiedler collapse, $S^{D-1}$ spawn & differentiation, and sequential Sherman–Morrison thermodynamic ledger).
