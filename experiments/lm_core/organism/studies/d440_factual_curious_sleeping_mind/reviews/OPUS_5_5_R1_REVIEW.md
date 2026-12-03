**VERDICT: `REJECT`**

The engineering hygiene holds up: the lock is intact, there is literally no `argmax` in `d440_body.py`, serialization round-trips are exact, and no unlocked module is imported. But live probes knock out four of the six primary rungs, and the other two are overstated. The headline "6/6 Holm CONFIRMED" does not stand.

All checks were read-only, with the required environment variables. Exploratory probes ran on the WT-2 **validation** split with dev seeds, so the test set was never parsed again. Afterwards `git status --porcelain --ignored` was empty and no `__pycache__` was created.

## What holds up (Dimension 1 and parts of others)
- **Lock:** all 43 sha256 hashes in `PREREG_LOCK.json` match today's files. Commit `1e0fe1e1c` only adds 5 files (`REPORT.md`, `SPEECH_GALLERY.md`, `results_d440.json`, `audit_extract.json`, `artifacts/py_pyo_parity.json`) and changes nothing locked. The lock is stamped `06:19:04Z` and the results `06:42:29Z` (`wall_time_s = 1353`), so the order is consistent.
- **Imports:** every project module loaded at runtime (d425–d437, `clr_runtime`, `foldcore_archive`, `platonic_zero_nn`) is in the lock.
- **Body purity:** `d440_body.py` has no `argmax`/`sort`/`sorted`; only scalar `.max()` reductions.
- **Serialization:** `to_bytes`/`from_bytes` round-trips (R3 reboot) and vault round-trips are genuinely bit-exact.

## Blockers

**B1 — FCS-3: the primary baseline (AlwaysAssert) never retrieves anything.**
- **Code:** `d440_probes.py:1256-1258` queries AlwaysAssert with `familiarity_gate=False`. Each FCS-3 page has 1 content row, and `top_k_pages=1`. So recall mounts exactly one in-use register. The mean-field drive (`d440_body.py:1725-1728`, `mu = mu_recall − g_recall·mean_h`) then cancels its own input: net growth is 0.6, too small to reach `theta_lit` in 90 steps.
- **Probe (real data, seed 44001, val split):** AlwaysAssert had `n_lit = 0` and an empty lex dict on **18/18** items, including the 6 complete facts it has stored. A synthetic replica gave the same: `familiarity_gate=False → n_lit: [0]*12`, versus `[1]*12` with the gate on.
- **Consequence:** AlwaysAssert's utility reduces to scoring constants: (0·6 + 6·(−0.5) + 6·(−1))/18 = **−0.500**. The fresh run shows exactly −0.500000 on 8/20 seeds and everything lies in [−0.500, −0.4885].
- **Scoring:** OOD is scored without looking at the output (`:1365-1366`, `aa_ood_halluc.append(1.0); aa_util.append(-1.0)`). That alone supplies 0.667 of the +1.156 primary difference (58%).
- **Fix:** AlwaysAssert must use the identical recall path (`familiarity_gate=True`) and differ only in its action policy. Score its output, not its arm label. Add a "TrivialAbstain" baseline (abstain iff `n_lit == 0`). (Lean: L2.)

**B2 — FCS-3: the 3-regime gate result (100% accuracy, 0% OOD hallucination) is fixed by how the data was built, not produced by Stuart–Landau dynamics.**
- **OOD:**
  - **Construction:** OOD facts are pre-filtered so their cue cosine to every stored key is ≤ 0.58 (`d440_probes.py:1115`). The radar energy floor is 0.62 (`fcs3_radar_energy_floor`).
  - **Probe:** stored cues had max cosine **1.000** (the query *is* the stored key) and radar peaks 0.88–0.97. OOD cues had max cosine 0.29–0.50 and peaks 0.24–0.41.
  - **Where abstention happens:** every OOD item ends with `source = radar_abstained` at `foldcore_vault.py:1167` (`if ... e_peak < float(self.cfg.familiarity_energy_floor): return []`). That is before any body oscillator runs. The gate ODE is then called with constant zeros (`d440_body.py:2669`).
- **ASK vs ASSERT:** partial memories are stored with an exactly zeroed slot (`z_O=z0` at `:1177`, `z_S=z0` at `:1183`). That makes `g ∈ {0, 1}` (probe: `g_S, g_O = 1.0/0.0`). The gate's inputs therefore only ever sit at trivial corners.
- **The gate itself is hand-built decision logic:**
  - `has_hit` is a hard indicator (`d440_body.py:426`).
  - `if int(n_lit) > 1: ambig_gap = 1.0` (`:448`).
  - The tie-break is a 2-way argmax: `"ASK" if p_ask > p_assert else "ASSERT"` (`:480`).
  - `missing_role` is set by hard thresholds (`:486-493`).
  - On 20,000 random inputs, the 75-step ODE agreed with a static rule "drive ≥ 0.30" 88.9% of the time; the disagreements are near the threshold, never at the corners.
- **Fix:** sample OOD cues without the 0.58 filter and sweep the floor (report an ROC curve). Create partial memories by realistic corruption rather than exact zeroing. Include a TrivialAbstain/threshold baseline in the confirmatory family. (Lean: L2.)

**B3 — FCS-4: the sleep advantage comes entirely from capacity mismatch.**
- **Setup:** `StayAwake` gets 24 registers for 64 facts (`d440_probes.py:198`, "2.67x M_fast"). Sleep gets 24 hot registers plus about 48 cold pages, with 16 facts per day ≤ 24.
- **Probe (dev seeds 44001/44002):** I gave StayAwake **M_fast = 72** (24 + 48) with no sleep and no archive. Days 1–3 F1 was **bit-identical** to the sleep arm: 0.5088 vs 0.5088 and 0.3982 vs 0.3982. StayAwake at 24 registers scored 0.139 and 0.124.
- **Wire drift:** the "0.0 wire drift" receipt is vacuous. The FCS-4 bodies (`:1454-1456`) and the FCS-1 body (`:523`) have no wire, and `_snapshot_wire_live_om` returns `None` (`d440_body.py:2463`), so there is nothing to drift.
- **Fix:** compare at equal total trace budget (StayAwake 72, a write-through archive with no sleep, and sleep under a fixed cold-page budget). (Lean: L3.)

**B4 — FCS-5: `Severed_Matched` is not matched, and a trivial baseline beats LiveMind.**
- **Asymmetry:** LiveMind gets an extra lexical unigram mixture channel (`d440_probes.py:1714-1719`). Severed gets only the EMA tilt (`:1712`).
- **Replay check:** my replay reproduces the locked dev numbers exactly (Severed 5.4383, LiveMind 5.3423, averaged over 44001/44002).
- **Simple-cache result:** Severed plus a full-history IDF-weighted unigram cache — no archive, no oscillator, same λ = 0.028 — **beats LiveMind on 5/5 dev seeds**:

  | Seed | Gain over LiveMind (nats/token) |
  |---|---:|
  | 44001 | +0.0108 |
  | 44002 | +0.0123 |
  | 44003 | +0.0588 |
  | 44004 | +0.0387 |
  | 44005 | +0.0326 |
  | **Mean** | **+0.031** |

- **Argmax replacement:** replacing oscillator retrieval with an argmax-kNN lookup (same gate, same λ) gives 5.3343, slightly *better* than the oscillator's 5.3423.
- **EMA sweep:** a Severed decay sweep (0.78 → 0.98) only gets worse (5.438 → 5.461), so the reported 0.78 is the best EMA setting, but the missing cache channel is the problem.
- **Fix:** baselines must get equal access to the lexical channel (IDF cache, argmax-kNN episodic cache), with equal tuning budgets on dev.

**B5 — FCS-6: the primary contrast is a mathematical tautology.**
- **Why:** each query restores the same bytes and uses the same RNG stream (`_make_rng(seed, 6, 10000 + qi)`) for every `c_min` (`d440_probes.py:1988-1998`). Noise is pre-drawn (`d440_body.py:1175-1177`). The halting predicate `a1_cur >= r_lit and c12_cur >= c_min` held for `k_hold` steps (`:1241`) is nested in `c_min`.
- **Consequence:** `t_stop(c)` cannot decrease as `c` rises, for every query. "0/320 violations" and a positive tick shift (fresh range 6.5–14.1) are guaranteed by construction; this is a theorem, not a physical finding.
- **Fix:** remove it from the confirmatory family, or test a genuinely empirical quantity such as accuracy vs. ticks under independent noise. (Lean: L1.)

## Majors

**M1 — FCS-1 "true factuality" is a lexical copy channel, and the oscillator behaves like argmax.**
- **Retrieval:** the query is the stored key row 0 (`:551` `k_v = cue_vec if c_i == 0`, `:637`). Probe: cosine = 1.0, `n_lit = 1`, and the oscillator's lex dict **equals the argmax-cosine page's unpacked lex row 8/8**.
- **What the mouth gets:** integer token codes read straight from the trailer (`d440_body.py:2784-2792` mount, `:1338-1352` unpack).
- **The primary contrast is a channel ablation:** `:711` `"ONLY lex_roles=None"`.
- **Output quality:** precision 0.328, recall 0.079, F1 0.121. Gallery examples: *"Clayton edward is an era of baseball pitcher for the player."*, *"Edward had died in the league baseball draft dodgers"*.
- **Fix:** use noisy or paraphrased cues, add an Argmax/BM25 + same-voice baseline, report hallucination rate, and scope the claim to "lexical copy".

**M2 — FCS-2 baseline is degenerate and the scorer mirrors the generator.**
- **Baseline:** FlatBag gets identical rows for the SRO and ORS orders (`:950-954`). It scores **0.000 on every metric on all 20 seeds**.
- **Labels come from the probe:** the role-bound arm receives probe-swapped role tags (`:941-947`).
- **Scorer:** uses the same `split_clause_sro_tokens` and predicate lists (`d440_voice.py:1365-1370`) that set the generator's role phase (`:1600-1606`).
- **Ban measured as a result:** the "0% it was not until" figure is enforced by a hard ban (`:1748`, `EXPLETIVE_OPENERS` contains `"it"`, `:94`).
- **Gallery "passes":**
  - *"As a result of the queensland, the failed to qualify for the finals."*
  - *"The song was written and directed by jack and jill came in the united states."* — counted as a both-slot pass with no "ezra".
- **Fix:** use an independent parser or human annotation for scoring, and a non-degenerate comparator (an ordered list without a role tensor).

**M3 — The "ZERO templates" claim is false, and the question auditor is circular.**
- **Hard-coded frame:** position 0 must be a wh-word (`d440_voice.py:2524`); position 1 must be an inverted auxiliary (`:2526` `sorted(a.inv_q_aux_ids)`). Same frame in the FSA at `:1635-1690`.
- **Literal canned fallback:** `:2660` `return ["what", "is", "this", "known", "for", "?"]`.
- **Auditor (`:3027-3039`):** re-checks exactly those constraints, plus a bonus the generator already pays for known words.
- **Result:** 99.2% "valid" while accepting *"What is now you know?"*, *"Who would office of the war of 1812?"*, *"Which requires studio album metal band?"*.
- **Fix:** disclose the frame, delete the fallback, and audit independently.

**M4 — FCS-3 closed-loop learning is mostly answer injection.**
- **Answer:** the teacher's answer is the full ground-truth clause (`:1306`). The probe writes it, keyed on the exact test cue (`:1322-1324`).
- **Role of the question:** what gets learned doesn't depend on the question's content; it is only gated on the auditor's boolean (`:1304`).
- **Label leak:** a ground-truth fallback exists for the role (`:1289-1291`).
- **S6:** "before vs after" compares no tokens against echoed tokens, so the gain is trivial. Turn 3 is still hallucinated: *"…number of amnesty international film festival."*
- **Fix:** the teacher should answer only the slot the question actually asks about, and learning should require parsing the mind's own question.

**M5 — The FCS-6 secondary comparators are strawmen.**
- **S12:** legacy halting never halts (180.0 = `t_max` on all 20 seeds).
- **S13:** the Abelian arms score *below chance* (0.094 and 0.056 vs 1/6). `perm0` contains transpositions (determinant −1 in each 2-plane), which SO(2) blocks cannot represent at all. The "learned" SO(64) operators are Procrustes fits to noisy ground truth (`:2153-2159`).
- **S14:** hop links are planted by the experimenter (page key = source article, value = destination article, `:2357-2360`). Destinations are chosen to be *least* similar to the source (`:2323-2326`), and the open-loop arm has no archive access.
- **Fix:**
  - **S12:** give the legacy rule a feasible threshold.
  - **S13:** add an O(2)/commuting control in a learned eigenbasis, plus reversed-order application of the same SO(64) operators.
  - **S14:** add direct latent chaining (`y_out → radar`) and links learned from the stream.

**M6 — The hygiene gates only match names.** The side-dict and source-peek gates are substring searches for `"page_roles_by_id"` and `"source_6g"` (`check_seed_disjointness.py:223-252`). A renamed equivalent would pass. **Fix:** use data-flow/taint analysis, or reclassify these as lint checks.

## Minors
- m1: `np.linalg.svd` in the body (`d440_body.py:2746`) selects top-r components, which is implicit ranking. The voice uses `.sort` (`d440_voice.py:1454, 1503, 2642`); the probes use `argmin`/`argmax` (`:749, 822, 2058, 2222`).
- m2: "Boundary-blind" is violated by `if t >= int(score_start) - 4` (`:1828`); it affects all arms equally. `UnigramCache_999` is never normalization-checked (7 arms, not "all 6"), and the check covers only 3 positions in a single episode (`:1870`).
- m3: All six primaries sit at the exact Wilcoxon floor for n = 20 (2/2²⁰ = 1.9e-6). S7 is +1.000 ± 0.000. Both are signatures of contrasts decided by construction.
- m4: The pickle tracer only sees Python `"call"` events (`:2383-2386`), so C-level `_pickle` calls would be missed.
- m5: The AlwaysAssert "before" speech uses the curious arm's recall (`:1283`). The random gate gets a fixed +0.15 for ASK (`:1362`). PTB is on its 6th look and S11 is weak (16/0/4).

## Lean 4 sketches
```lean
-- L1 (B5): halting monotone in threshold for a fixed trajectory
def haltPred (a1 c12 : ℕ → ℝ) (r c : ℝ) (k t : ℕ) : Prop :=
  ∀ j < k, r ≤ a1 (t - j) ∧ c ≤ c12 (t - j)
theorem haltPred_anti {a1 c12 : ℕ → ℝ} {r c c' : ℝ} {k t : ℕ}
    (hc : c ≤ c') (h : haltPred a1 c12 r c' k t) : haltPred a1 c12 r c k t :=
  fun j hj => ⟨(h j hj).1, hc.trans (h j hj).2⟩
-- then t_stop := Nat.find; Nat.find_mono ⇒ t_stop c ≤ t_stop c'

-- L2 (B1/B2): no lit oscillator ⇒ zero drives ⇒ base = μ < 0 ⇒ ABSTAIN
theorem gate_abstain_of_nlit_zero (μ : ℝ) (hμ : μ < 0) (θ : ℝ) (hθ : 0 < θ) :
    ∀ gS gR gO c12 p, gate μ θ 0 p c12 gS gR gO = Action.abstain := by sorry

-- L3 (B3): exact-key recall is capacity-, not sleep-, limited
theorem recall_exact_of_capacity {N M : ℕ} (hN : N ≤ M)
    (keys : Fin N → Key) (hinj : Function.Injective keys) :
    ∀ i, recall (store M keys vals) (keys i) = vals i := by sorry
```
Each sketch proves the effect follows from the setup alone. Rungs whose result follows from such a lemma should move to the "implementation sanity" category, and the confirmatory family should be re-registered with the remediated baselines (B1–B5) before another fresh look.
