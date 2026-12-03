# d452 (Stage S11-v3) R2 verdict: `APPROVE_WITH_SCOPING`, 0 Blockers / 0 Majors / 5 Minors

The addendum closes both R1 Blockers and all four Majors the right way under the lock: by withdrawing the claims and disclosing the problems, not by re-running anything. Every number and line reference I checked matches `results_d452.json` and the code. The five Minors are wording and precision problems. None of them reopens a claim.

## 1. Custody (live)

| Check | Result |
|---|---|
| `git diff c0feb29ab..HEAD` | Exactly 3 added files (`REPORT_ADDENDUM.md` and the two `reviews/*_r1_verbatim.md`), +384 lines. Nothing modified or deleted. |
| `--verify-lock` (run from `/tmp`, `-I -B`) | `verified: true`, **19/19**, `lock_sha256 337e2eef…7263`, `selection_sha256 82701de9…e0da` |
| Sealed outputs | `REPORT.md`, `results_d452.json`, `audit_extract.json` and `py_pyo_parity.json` are unchanged since `c0feb29ab` |
| Hygiene after the audit | `git status --short --ignored` is empty; 0 `__pycache__` |

## 2. How each R1 finding was closed

| R1 finding | Addendum | Status | What I checked live |
|---|---|---|---|
| **B1** LANGUAGE | §1.1 | **Closed** (withdrawn) | The template filler is hard-wired to register 0 at `d452_probes.py:1930-1938` and `:2005-2012`; Full reads `ctx_reg` at `:1900`. The SentenceGate curve is restated and the "~10,000x" remark (`REPORT.md:83`) is withdrawn. The binding comparator is `Ablate_EuclideanSense_Only` on **19/20** seeds. AFW2-swap Known accuracy is **0.000 on 20/20**. |
| **B2** ARCHIVE | §1.2 | **Closed** (withdrawn) | Only Day-1 is archived (`:1245-1250`). Day-1.5 weights are at `:1228-1231`. Binding comparator is `OnlineRLS` on **20/20**. BC minimum is 0.7292. |
| **M1** THOUGHT gate | §2.1 | **Closed** by disclosure (wording leftover in R2-m2) | `tick_role` drives `k_step` and the cost windows at `:495-532`, matching `PROTOCOL.md:8` as cited |
| **M2** N2 | §2.2 | **Closed** | Random centroids at `:731` (the comment at `:728` still says "exact D_4"). The `+π/2`-only action is at `:906`. `g_lock * ang` is at `:915-916`. NoRelax is the binding comparator on **16/20**. |
| **M3** gate tautologies | §3.2 | **Closed** (leftover in R2-m4) | The rewritten gate table matches my R1 §5 classification |
| **M4** secondaries | §3.1 | **Closed** (leftover in R2-m3) | S1 shares the arm pair with the primary's binding comparator on 14/20 seeds, S2 on 16/20 |
| **m1** causality on one seed | §4 | **Closed** | `run_d452.py:730` sets `idx == 0`. `causality_unit_checks` exists only in seed 45211's record. |
| **m2** byte accounting | §1.2 item 5 | **Closed** | `:1283-1284` double counts; `:1299` lists unused arrays |
| **m3** RK4 eigenvalues | §4 | **Closed** | `d452_body.py:1168` hard-codes `(2.0, 3.5, 3.5)` |
| **m4** purity label | §4 | **Closed** | 8 `argmax` calls in `d452_probes.py`; 35 `linalg` calls in `d452_vault.py` |
| **m5** setprofile seed | §4 | **Closed** | `d452_stats.py:518` traces seed 45201 |
| Neon m1–m5 | §1–§2, §4 | **Closed** | — |

All headline numbers match the sealed JSON: 0.9321 / 0.9359; 0.9477 / 0.3398 / 0.1336 / 0.0047; 0.9361 / 0.9938 / 0.8562 / 0.9583; 0.8625 / 0.8773 / 0.9250 / 0.4273 / 0.4930 / 0.5945; +0.4141; max |r| = 0.5350.

## 3. New R2 Minors (none block approval)

**R2-m1. Mismatched metrics and sample sizes.**
- **SPD sense:** "`0.8773` vs `0.5945` locked" compares sense accuracy with task success. The locked Euclidean sense accuracy is **0.6016**.
- **Z₂ polarity:** line 11 and the G4 row (line 73) compare polarity accuracy (0.9250) with task success (0.4273). The valid pairs are 0.9250 vs 0.4930, or 0.8625 vs 0.4273. Line 27 already gets this right.
- **Sample sizes:** Neon's n=5 figures (0.5000, 0.6031, Z₁₂ 0.9469, SG 0.706) sit next to n=20 figures with no n label.
- **Win/tie/loss counts:** line 56 counts "6W/14T/0L" from the table's side and "18W/1T/1L" from Main's side.

**R2-m2. The W24-1 scope sentence leaves out the `tick_role` caveat.**
- In every arm, `tick_role` selects the operator `seq[k_step]` and the cost window. Main's gate never opens during rollout (`rollout_gate_opens = 0.0`); it only latches `h_outer`/`x_in` at onset.
- The headline (line 8) and the §2.1 scope should read roughly "onset-latched … with oracle (`tick_role`)-scheduled rollout steps".
- The withdrawal should also cover "ZERO clocks" in `PROTOCOL.md:8` and the docstring at `d452_probes.py:447`, not just "ZERO oracle boundary flags".

**R2-m3. The statement about remaining statistical credit is too broad.**
- Line 12 says Holm/BH "remain valid (conservative) for the retained empirical contrasts". The retained claims actually rest on a post-hoc argument: the pre-registered max comparator is at least as strong as each retained comparator on every seed.
- That argument does hold on 20/20 seeds. Minimum margins: W24-1 vs Abelian +0.167, W24-2 vs Abelian +0.531, W24-3 vs ShuffledArchive +0.590, W24-4 vs Euclidean +0.141.
- Every BH secondary maps to a withdrawn or by-design clause: S1 is vsFixedTick, S2 is StrictMin, S3 has no Day-1 copy, and S4 only shows a snapshot is present (wiring). So the 4/4 BH result adds **no independent credit**, and the addendum should say so.

**R2-m4. Some sealed-report phrases are not withdrawn by line.**
- Line 3 supersedes only the "headline organ-promotion claims and §4 gate table". These `REPORT.md` phrases are still live:
  - `:84` "Live Cross-Organ Archive Necessity"
  - §6 "live archive-necessary … `W_sleep` coupling"
  - §6 "zero hand-set comparator logits" (the template filler is hand-set to register 0)
  - §3/§6 "Causally Necessary … FoldCoreArchive"
  - `:100` "Zero … Tautologies" (withdrawn only by implication)
- Line 37 lists "preserving live Haar vault fidelity" under *What Strictly Survives*. The vault passes data through unchanged, so this should be restated as a correctness check that earns no credit.

**R2-m5. The path forward is not recorded.**
- The addendum should state that lifting any of these scope limits needs a new pre-registered stage on new fresh seeds (R1 path to approval, items 1–5):
  - a noisy-cue regime where a threshold misfires but the latch does not;
  - π/8 and π/16 tables (oracle and learned) plus a root-reset arm in the max-comparator set;
  - archiving by a non-oracle rule, with a matched-byte plain-snapshot comparator;
  - `ctx_reg` given to every baseline;
  - the by-design gate clauses moved into `unit_checks`.

All five Minors can be closed with one more additive erratum without touching any locked file.

## 4. Per-rung verdicts

| Rung | R2 verdict | Credit retained |
|---|---|---|
| **W24-1 THOUGHT** | **APPROVE_WITH_SCOPING** (needs the R2-m2 qualifier) | Onset-gated rollout of learned non-commuting `D₄ ⊂ SO(32)` operators on variable-length streams. AD/CB 0.9359 vs ≤ 0.743. No credit for bistability over a threshold or for the fixed-tick contrast. |
| **W24-2 N2** | **APPROVE_WITH_SCOPING (narrow)** | Learned non-Abelian `so(3)^16 ⊂ SO(48)` steering at sub-π/2 resolution, with certified RK4 carrier restoration. 0.9477 vs 0.3398. No credit for the size of the "continuous" advantage or for StrictMin being necessary. |
| **W24-3 ARCHIVE** | **ARCHIVE WITHDRAWN** (0 organ credit); scoped sub-mechanism accepted | Offline C3 replay of an oracle-selected, protocol-retained Day-1 snapshot. AB 0.9938, AC 0.9583. |
| **W24-4 LANGUAGE** | **LANGUAGE WITHDRAWN** (0 organ credit); sub-mechanisms accepted | SPD sense, Z₂ polarity, live `W_sleep` wiring, closed leaks, and `p_base`/DFA causality on 20/20 seeds within the 3-register slot scope |
| **Integrated four-organ promotion** | **WITHDRAWN** | My R1 REJECT is resolved by the withdrawal, not reversed |

**Final R2 verdict: `APPROVE_WITH_SCOPING`, 0 Blockers / 0 Majors / 5 Minors.** That is 2/4 rungs with scoped organ credit (THOUGHT, N2) and 2/4 with sub-mechanism credit only (ARCHIVE and LANGUAGE at 0 organ credit).

I could only check that the two archived R1 reviews are consistent in content with the findings. I could not byte-compare them against the original transcripts. Everything ran read-only.
