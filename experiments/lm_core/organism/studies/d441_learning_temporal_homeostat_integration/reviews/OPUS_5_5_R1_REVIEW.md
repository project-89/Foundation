# R1 Live-Probing Adversarial Audit — Stage S10 (`d441_learning_temporal_homeostat_integration`)

## VERDICT: **REJECT** — **4 B / 6 M / 5 m**

Custody, hygiene and statistics are clean, and I reproduced them exactly. The confirmatory science is not. Four of the six primary rungs (LTH‑3, ‑4, ‑5, ‑6) pass only because of how the task or comparator was built; the live counterfactuals below remove those effects. LTH‑1 and LTH‑2 survive only as much smaller claims.

The study's **own preregistered verdict is also FAIL**: `results_d441.json` has `overall_pass=false`, and `REPORT.md:7` and `:129` show the hollow gate failing at `mut=0.0833`. The commit headline "6/6 Holm, 12/12 BH‑FDR" leaves that out.

All probes were run read‑only with the pinned interpreter. `git status` stays clean.

---

## 1. What I verified as sound (credit given)

| Check | Result |
|---|---|
| Lock | **16/16** SHA match against disk *and* the Commit‑1 blobs; `fresh_files_present_at_lock = []` |
| Commit 2 | Strictly additive: 4 files added, 0 modified |
| Reproducibility (Probe 10) | Live re‑run of fresh seed 44111 is **bit‑exact** with the sealed row, and `python3 == python3 -O` (sha `02757174…`) |
| AST scan (my own) | `d441_body.py` has **0** AST ranking or SVD calls, 0 asserts, 0 banned imports. The same holds for every executed file, including the 4 external FoldCore modules. The word "argmax" appears 33 times, but only in comments and docstrings (m4). |
| Statistics | My own 2^m Wilcoxon, Holm and BH reproduce every stored p and q exactly (Holm 1.14e‑5; BH q 1.91e‑6) |
| EP mathematics (Probe 1, 9a) | FD cosine: centered EP **0.99999999974**, mouth **0.99999999965**. Centered error scales as O(β²) and uncentered as O(β) (rel. err 0.004 vs 0.071 at β=0.1). This is genuine. |
| Hollow inhibition | Genuine (n−1) exclusion: `(Σ−hᵢ)/(n−1)` at `d441_body.py:1237-1242`. The `n_act==1` branch is the empty‑mean convention, not a hack, and it works at n_act=2 (Probe 4b: 1.00). |
| Vault (Probe 5) | Fresh Haar Q (‖Q−I‖=11.27, det=1): geometric error **2.7e‑15**, symbolic exact 100% |
| S12 halting (d440 B5 cure) | Independent RNG streams confirmed (Probe 9c) and `c_min=0.80` is fixed. The cure is real. |

---

## 2. BLOCKERS

### B1 — LTH‑3's advantage comes from oracle routing of distractors, and the "delayed credit" has no delay
- **Routing.** The CommitSlot arm gets its distractors injected only into `Q_in` (`d441_body.py:1338-1349`). Its `I_outer` block is a literal identity (`d441_body.py:295-299`).
- PassiveCarry instead has its distractors mixed directly into its 16‑D context channel (`d441_probes.py:913-917`, `982-986`, `1047-1051`).
- The "write gate" is just `if write_gate:` and is always called with `True` (`d441_body.py:1330-1336`). Nothing in the organism decides anything.
- **Probe 6:** when distractors arrive on the same channel as the context, CommitSlot scores **0.802 / 0.477** at L=16/32. PassiveCarry at ρ=1.0 scores **0.804 / 0.450**. The +0.26 margin disappears.
- **No delayed credit.** Traces are reset every episode (`d441_body.py:1326-1328`). One `g_sym` is computed at decision time and multiplied by an immediate reward (`d441_probes.py:952-962`), so γ never acts. This tests delayed *recall*, not delayed *credit*.
- **Fix:**
  - Present context and distractors through the same 64‑D ear.
  - Use an endogenous write gate (salience or novelty threshold).
  - Take the action at t=0 and deliver the reward at t=L, so trace decay actually matters.
  - Make the outer‑block invariance a theorem rather than an empirical gate (sketch, not compiled):
    ```lean
    theorem outer_fixed {d n : ℕ} (Q : Matrix (Fin n) (Fin n) ℝ) (v : Fin d ⊕ Fin n → ℝ) (i : Fin d) :
        (Matrix.fromBlocks (1 : Matrix (Fin d) (Fin d) ℝ) 0 0 Q).mulVec v (Sum.inl i) = v (Sum.inl i) := by
      simp [Matrix.fromBlocks_mulVec]
    ```

### B2 — LTH‑4's "endogenous" selector reads an engineered regime tag
- `bg_pressure = n_in_use/M_fast` (`d441_body.py:1104`). By construction it is exactly **0.25** in Cold and Hot and **0.75** in Critical (`d441_probes.py:1277`, `1299`, `1335`).
- The crowding gate thresholds, 0.38 and 0.56 (`d441_body.py:177-180`), sit between those two values. Occupancy is the only signal that separates Cold from Critical (Probe 7a).
- **Probe 7d** decouples occupancy from regime:

  | Case | Endogenous | Oracle | BestStatic |
  |---|---:|---:|---:|
  | Crowded Cold | **0.000** | 1.000 | 1.000 |
  | Uncrowded Critical | **0.500** | 1.000 | 1.000 |

- The claim of "zero oracle regime ID" is literally true, but the benchmark makes occupancy a one‑to‑one proxy for the regime.
- Credit: the familiarity‑margin cue does detect realistic, non‑orthogonal novel cues (`w_hot` ≈ 0.95).
- **Fix:** use a factorial design that crosses occupancy {0.25, 0.75} with regime {Cold, Crit, Hot}, and require the selector to beat the dev‑tuned static point in every cell.

### B3 — LTH‑5 does not cure d440 B3: the whole margin is FIFO eviction of Day 1
- The docstring claims "ZERO evictions even on non‑sleep arms" (`d441_probes.py:22-23`, `1506`). The code evicts: StayAwake uses a 72‑slot ring (`:1657`) and WriteThrough pops entries (`:1672-1673`).
- **Probe 8, per‑day accuracy:**
  - Day 1: Sleep 0.70; both baselines **0.000**, because Day 1 was evicted.
  - Days 2–3: **Sleep 0.698 = WriteThrough 0.698**, so offline prototype averaging adds zero recall on concepts that were kept.
- The `equal_total_capacity_72` gate only checks integers the harness hard‑codes itself (`d441_probes.py:1646`, `1665`, `1691`, `1717`, `1730`).
- The Sleep evaluation mounts only cold prototypes, dropping Day 4 (`:1634-1639`), while StayAwake still carries Day 4's 24 traces as competitors.
- The "active SO(64) wire across 3 nights" is inert. The sleep path never calls the wire, and the generators are only ever written at `d441_body.py:280` and `:1589-1590` (Probe 11).
- **Probe 8b:** a tuned greedy awake online merge (≤72 slots, no sleep) reaches **0.64** vs Sleep **0.69**. The honest sleep effect is about **+0.05**, not +0.20.
- **Fix:**
  - Use a no‑eviction budget, or score at equal retained concepts.
  - Add `AwakeOnlineMerge` and "Sleep without Gram step" arms.
  - Report per‑day accuracy.
  - Either remove the wire claims or actually transport during replay.

### B4 — LTH‑6's competitors are all strawmen, and the legality bounds do nothing causally
- The Unbounded arm is evaluated at `g_mouth=2.65`, which is 6.5× g* (`d441_probes.py:1845-1846`). Its Domain‑1 accuracy of 0.588 is measured before any learning.
- **Probe 9b:**

  | Arm | 3‑domain accuracy |
  |---|---:|
  | g=2.65, no learning at all | **0.261** |
  | Online legal arm (caps + decay, g=0.36) | 0.946 |
  | No caps, no decay, legal g=0.36 | **0.944** |
  | No caps, g* = 0.408 | **0.963** |

- So `AnswerHomeostasis` and `FillerLoop` contribute nothing to continual accuracy. The "back‑action capture" failure is purely the chosen gain.
- Frozen and PhaseShuffle are non‑learning nulls. The +0.528 effect means "learning beats not learning."
- **Fix:**
  - Run Unbounded at the legal g with caps removed.
  - Do a dose‑response over g ∈ {0.36, 0.5, 0.8, 1.2, 2.65} with caps on and off.
  - Add a delta‑rule readout baseline.

---

## 3. MAJORS

**M1 — LTH‑1's "Invariant #2 / 1/β blow‑up" is built in by the experimenter.**
- The overlay phase advances between the free, +β and −β settles (`d441_body.py:669`, `:690`; `d441_probes.py:437`, `:534`), changing Ω by 74% (Probe 1).
- With a *static* overlay (ε=0.92, the physically meaningful "wire left on"), error is flat at **0.102 for every β**, so there is no 1/β blow‑up.
- HomeostatDrift shifts α_h by 8.7% between the ±β phases (`d441_body.py:686-688`).
  - At the chosen drift of 0.48 the arm diverges to chance (0.18, MSE 12.5).
  - At drift 0.05 it scores 0.868, and a static overlay at 0.30 scores 0.869. HardOff scores 0.872 (Probe 2).
- What survives: **centered beats uncentered EP at the uncentered arm's best β/η: 0.872 vs 0.843**. That is real but small.
- **Fix:** re‑scope LTH‑1 as "centered vs uncentered EP." State the blow‑up as an algebraic lemma rather than a physical‑law gate:
  ```lean
  theorem phase_drift_bias (f : ℝ → ℝ) (Δ β : ℝ) (hβ : β ≠ 0) :
      ((f β + Δ) - f (-β)) / (2*β) = (f β - f (-β)) / (2*β) + Δ / (2*β) := by
    field_simp; ring
  ```

**M2 — LTH‑2's baselines are untuned and change more than one thing at once.**
- The Protected arm updates only `W_ear` and gets a gain boost of up to 1.8× (`d441_body.py:954-974`; `d441_probes.py:694-704`).
- The baselines update K, W, J and both biases at η=0.40 (`:717`, `:736`), and Replay gets a 12‑sample buffer (`:657`, `:662`).
- **Probe 3:**

  | Arm | Harmonic mean |
  |---|---:|
  | Protected (study) | 0.756 |
  | Naive EP, η=0.10 | **0.729** |
  | Replay, W only, full Stage‑A buffer | **0.763** (beats Protected) |
  | Unprotected, W only, no projection | 0.194 |

- The projection itself is real (last row), but the honest margin over a learning‑rate‑tuned naive arm is about **+0.03**, not +0.15.
- **Fix:** sweep η per arm on dev, match the set of updated parameters, and match replay memory in bytes.

**M3 — LTH‑4's `BestStatic` is not the grid winner, and the grid cannot be reproduced.**
- The values are hard‑coded (`d441_probes.py:191-194`) and no grid‑search code exists in the locked bundle.
- **Probe 7e:** a 168‑point grid built from the study's own operating‑point values, run on dev seeds at M=64, is won by **(0.5, 0.3, 1.25) = 0.722**. The locked point scores 0.667.
- Re‑scored on all 20 fresh seeds at M=256, that winner scores 0.790. The corrected LTH‑4 effect is **+0.207, not +0.330**.
- The exact 2/3 is the pattern (1, 1, 0). The locked point's recruit threshold h* = 0.734 can never recruit a hot probe with h=0. That is a property of this one point, not a ceiling on static operation (Probe 7b/7c: a static point reaches 0.794).
- **Fix:** lock the grid code and its output, and use the dev‑grid winner as the comparator.

**M4 — The hollow (d440 B1) gate is badly posed, and it failed on fresh.**
- In this body the self‑inclusive mutant still has a positive linear drive at n_act=1 (μ_recall = 0.6; `d441_body.py:219`, `:1244-1246`).
- **Probe 4:** the mutant recruits **0% / 16% / 87.5% / 100%** at 90 / 100 / 120 / 180 steps. 180 is the body's own `adaptive_t_max`.
- So "mutant == 0" only measures the 90‑step horizon. The fresh run's 0.0833 is this artifact showing through.
- **Fix:** score at the fixed point, or run the mutant in a regime where its drive is actually negative:
  ```lean
  theorem mutant_recruits (μ θ : ℝ) (h0 : 0 ≤ μ) (h : θ < μ) : θ < (Real.sqrt μ)^2 := by
    rw [Real.sq_sqrt h0]; exact h
  ```
  Also change the commit headline to lead with the preregistered FAIL.

**M5 — 8 of the 26 gates cannot fail by construction.**

| Gate | Why it cannot fail |
|---|---|
| `lth3_i_outer_drift` | Identity block |
| `lth3_null_broadcast` | The symmetric part of any antisymmetric matrix is 0 (Probe 6b) |
| `lth3_mid_delay_ablation` | Zeroing the features makes `argmax` pick index 0, which is 25% chance (Probe 6) |
| `lth4_switching_drift` | Wire generators are never mutated (Probe 11) |
| `lth4_switching_recall_loss` | Recall never writes memory: 500 extreme‑temperature queries leave the memory hash unchanged (Probe 11) |
| `lth5_equal_capacity` | Checks hard‑coded integers |
| `lth5_active_wire` | The wire is never invoked during sleep |
| `vault_symbolic` | JSON passthrough: an import into the *wrong* frame still gives 100% symbolic fidelity (Probe 5b) |

- **Fix:** move these into a separate "construction invariants (proved or unit‑tested)" list and exclude them from the 26‑gate count.

**M6 — LTH‑3's secondary comparators are mislabeled or capped.**
- `OneStep_Elig_Null` runs the *identical* CommitSlot code for L=8/16/32 (`d441_probes.py:1168`).
- In the 2‑hop task it never updates W1 (`:1090-1092`), so W1 stays 0. `argmax` then always returns action 0, which caps accuracy at 25%. That is what S5 measures.
- The ρ grid {0.75…0.97} has its optimum on the boundary (the sweep rises monotonically from 0.537 to 0.682).
- `BPTT_Oracle` is a supervised oracle that uses the true labels, not backpropagation through time (`:938-948`, `:1085-1089`).

---

## 4. MINORS

- **m1.** The `AntisymXY_GlobalBroadcast_Null` arm's accuracies are hard‑coded (`d441_probes.py:1207-1215`). `REPORT.md:74` presents them as measured, without any note.
- **m2.** Two secondaries duplicate primaries on all 20 seeds: S4 ≡ the LTH‑2 primary and S9 ≡ the LTH‑5 primary. "12/12" is really 10 independent confirmations.
- **m3.** Sleep clustering uses the value channel (`d441_body.py:1423-1425`), and the true values are exactly orthogonal per concept (`d441_probes.py:1537`). That gives the clusterer a near‑oracle concept‑ID signal.
- **m4.** Several documentation claims are contradicted by the code:
  - "LITERAL ZERO argmax … ANYWHERE" (`d441_body.py:29-30`), although the word appears 33 times in comments.
  - "Verified dev‑optimal replay fraction" (`d441_probes.py:164`) and the "exhaustive 168‑point" grid (`d441_probes.py:191`) have no supporting code.
- **m5.** The S12 accuracy gain from adaptive halting over a fixed early cutoff (1.000 vs 0.894 on fresh) depends on the seed. On seed 44120 a fixed 41‑tick cutoff already scores 1.0. Report S12 as mechanistic, not confirmatory. Separately, the 2‑hop γ^16 trace decay is offset by a hand‑set 1.4× learning‑rate factor (`d441_probes.py:1064-1065`, `:1097`).

---

## 5. What survives, honestly scoped

| Rung | Claimed effect | Fair counterfactual | Status |
|---|---:|---:|---|
| LTH‑1 | +0.049 | Centered vs tuned uncentered ≈ **+0.03** | Narrow: about centering, not Invariant #2 |
| LTH‑2 | +0.152 | ≈ **+0.03** vs η‑tuned naive; **loses** to W‑only full‑buffer replay | Projection mechanism is real, but the claim fails |
| LTH‑3 | +0.261 | **≈ 0** without oracle routing | Rejected |
| LTH‑4 | +0.330 | +0.207 vs a real grid winner; **0.000 / 0.500** when occupancy is decoupled | Rejected |
| LTH‑5 | +0.202 | Days 2–3 **Δ = 0.000**; ≈ **+0.05** vs awake online merge | Rejected; d440 B3 not cured |
| LTH‑6 | +0.528 | Caps cause Δ ≈ 0 (0.946 vs 0.944) | Rejected as a legality claim |

**Confirmatory credit: 0/6.** The intact custody infrastructure, the EP gradient math, the hollow‑inhibition kernel, the vault geometry and the S12 halting cure are good parts to carry into a re‑designed S10.

I couldn't write a plan file or call `ExitPlanMode` (neither tool is available here), so the report is inline. No files in the worktree were modified.
