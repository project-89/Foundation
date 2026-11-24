# What the Resonant Organism Has Shown

*Last updated: 2026-11-24 (through `DESIGN 11.360`).*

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

---

## 4. Recent Key Development Findings (No Claim Yet)

- **Late reward `L0` repaired screen (`11.354–11.355`):** Seed `107` at 32-back (pacemaker 64, cycle `"exact"`): 15 new runs—2 new as-built paths (`B`: 5 total, mean `0.990`), 6 paths of `measure_first` + computed `keep_recall` (`FK`: mean `0.985`), 6 paths of non-physical `peek` control + `keep_recall` (`PK`: mean `0.979`), plus 1 full-life bit-identity twin. All 12 changed-order lives were valid and within `0.02` of as-built. *Only `L0` has been screened; `L1–L4` have never run.*
- **Mute homes (`11.356–11.360`):**
  - *Empirical (post hoc, stored records only, no new run, not yet reviewed by a second reader, `11.359`):* across 1,156 stored homes, a 2-unit home's relative key angle $\delta$ is spread evenly around the circle, so ~1% fall within $|\delta - \pi| \lesssim 0.0316\text{ rad}$ and cancel their monopole bell strike even when lit at full power.
  - *Formal (`11.360`, Lean `SpineOrganismBridge.lean`, reviewed by Opus 5.5):* proves the exact algebraic identity `w₀ + w₁ = 0 ↔ cartesianEnergy (pairBond 1) w = registerPower w / 2`.
- **Honest physics downgrades (`11.257`, `11.260`, `11.261`):** 3D diamond lattice at $K = 2/\pi$ is disordered (*"close as a number, not as a derivation"*, `11.257`); free-phase CLR runs do not self-tune to $2/\pi$; March gauge-skyrmion mass `330` was refuted by the no-kick thermal floor (`332`, `11.260`).

---

## 5. Open Organism Problems

- **Mute homes (`11.356–11.360`):** ~1% of 2-unit homes cancel their monopole bell channel.
- **Joining `write_keys="none"` + pacemaker + `one_turn`:** verified separately (with `one_turn` non-fresh), not yet tested together.
- **Late reward (`L0–L4`, `11.350`):** `L0` (with computed `keep_recall`) awaits a fresh-seed test; `L1–L4` are unrun.
- **Depth law (`11.344`):** 32→64 cost detected (with `C64f` previously read), 64→128 indistinguishable from flat, 256-back 6-band hand-off missed.
- **Composition (`G2`):** `0.00–0.03` (isolated registers share no factored rule structure).
- **Capacity late in a life (`R6_life`), multi-hop unfolding & self-sustained circulation (`RESONANT_ORGANISM.md` Tests 4–5).**
- **Matched external baselines:** head-to-head reward-only continual-learning benchmarks against standard recurrent/classical baselines are owed.

---

## 6. Machine-Checked Lean 4 Proof Library

As of `DESIGN 11.360` (2026-11-24), `Foundation/` contains **414 `.lean` files**
and **1,884 registered nodes** (`1,883` kernel-proven, `1` `.assumed` definition
`K_BKT = 2/π` in `Rung1_EM_2D/Critical.lean`; zero `sorry`; all 1,883 proven
nodes use only Lean's standard three axioms; rung-clean; root-flag checked).
Authoritative machine status lives in
[`generated/registry.yaml`](../../../generated/registry.yaml); a prose guide
lives in [`docs/LEAN_ATLAS_2026-11-07.md`](../../../docs/LEAN_ATLAS_2026-11-07.md).

Root-class breakdown: `144` `spine`, `267` `rooted`, `102` `controller`, `39`
`scaffold`, `1,025` `mathematics`, `307` `unrooted`.

Highlights directly backing the organism and its parent physics:
- **`MotherSpine.lean` (9 `.rooted` nodes, `11.360`):** Proves identity and
  specialization bridges from `MotherPrimitive.motherEnergy` to both the $d=1$
  twisted $U(1)$ phase/organism energy and the $d=2$ curved $SU(2)$
  frame/quaternion energy, plus the complex Hermitian Stuart–Landau +
  inhibition gradient law.
- **`SpineOrganismBridge.lean` (11 `.rooted` nodes, `11.360`):** Bridges
  `DrivenLighting`, `SoftCeilingBank`, and `SettledLattice` onto `Spine*`, and
  proves the mute-home monopole-blindness identity via `SpineGauge.cartesianEnergy`.
- **Organism mechanism modules (in the build):** `DrivenLighting`,
  `FeedforwardScreen`, `GapClearance`, `HebbianTrace`, `AdlerRelaxation`,
  `RaceCrossing`, `TraceMaturity`, `RaceFamiliarity`, `ConfidenceGate`,
  `ConfidenceSurpriseGate`, `LeakySurpriseGate`, `SoftCeilingBank`,
  `ContextGain`, `ModeDamping`, `BellTransport`, `BandHandoff`, `BandWindow`,
  `KeyWear`, `WinnerPower`, `AnswerHomeostasis`, `SelfWritingRing`,
  `FiniteNudge`, `OneCapitalTrade`, `DressedDrag`, `ConservingLearning`, and
  `PowerLawTraceBank`.
