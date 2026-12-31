# CB-012A Multi-Model Adversarial Review Record

- **Experiment ID:** `CB-012A` (Matched Zero-Drive Resolution of Living-Lattice Dipole Surfing Symmetry)
- **Pre-Run Locked Commit:** `c13abf0bf17e5cc961784c27255c2ad8e0b05f29`
- **Confirmatory Receipt Commit:** `979a64016c21eed957533f306416c7c9319647d5`
- **Pre-Run Bundle SHA-256:** `58c7e2051e80bdaaf0c4da4418adfe692fb9feeda3e9b2078e2b8b8e80b4b0c5`
- **Summary SHA-256:** `f25bb1e9fb82448d457f5395107138c4a271e2aa14da8ae7281a45dfc545448b`

## 1. Pre-Run Audits (Before Lock `c13abf0bf`)

| Round | Referee | Verdict | Counts | Key Disposition |
|---|---|---|---|---|
| **Pre-Run R1** | `gpt-6.3-astra [xhigh]` | `HOLD-FOR-FIXES` | `0 P0 · 2 P1 · 3 P2` | Flagged `G5` signed-rank location scope (`P1.1`) and per-block stdout outcome peeking (`P1.2`); verified physics, Philox key separation (`192` conf / `12` reh), Holm orderings, and rehearsal reconstruction. |
| **Pre-Run R1** | `claude-opus-5-5 [xhigh]` | `GO-WITH-REVISIONS` | `0 P0 · 0 P1 · 9 P2` | Verified physics parity, namespace disjointness, and exact mirror symmetry in law ($y \to -y, q_2 \to -q_2$); recommended splitting `G5` into `G5a` (CRN correlation) and `G5b` (squared-residual location) so `INTRINSIC_ASYMMETRY` is reachable (`M = 7`). |
| **Pre-Run R2** | `gpt-6.3-astra [xhigh]` | **`GO`** | **`0 P0 · 0 P1 · 1 P2`** | Verified all R1 fixes (`M = 7` Holm family, all `512` Boolean verdict combinations, silent confirmatory stdout, full canonical audit, refreshed rehearsal `REHEARSAL_PASS` / `G0=True`). Closed pre-run review cleanly. |

## 2. Post-Run Audits (After Confirmatory Archive `979a64016`)

| Round | Referee | Verdict | Counts | Independent Verification & Bit-Exact Physics Replay |
|---|---|---|---|---|
| **Post-Run R1** | `claude-opus-5-5 [xhigh]` | **`PASS-WITH-NOTES`** | **`0 P0 · 0 P1 · 5 P2`** | Independently recomputed all `7/7` raw & Holm $p$-values (dynamic-programming exact Wilcoxon), all `14/14` `G0_global` checks, `34/34` `.sha256` sidecars, and `16/32` retained `CB-011` companion. Independently replayed Stage 99 and `block_01` from locked source: **bit-for-bit identical** on every scientific field (excluding `wall_seconds`). |
| **Post-Run R1** | `gpt-6.3-astra [xhigh]` | **`PASS-WITH-NOTES`** | **`0 P0 · 0 P1 · 4 P2`** | Independently reconstructed `704/704` per-block observables, all `7/7` Holm tests via integer subset counts, `34/34` confirmatory + `4/4` rehearsal sidecars, and `2,314/2,314` preserved prior bridge files. Independently recompiled engines from locked Git source and replayed Stage 99 + `block_01`: **bit-exact** on every scientific field (`block_01` excluding timing SHA-256 `ed00cc82539e11d1c940eb253708453fa1554b57c4c5457aded3c05371128c98` matched identically). |

## 3. Post-Run Reporting Polish Applied
All non-blocking `P2` wording notes from both post-run referees were applied directly to `result-012a.md` without modifying any locked preregistration, driver, or receipt file:
1. Updated headline and opening prose to state **symmetry within ±1.6% (95% CI on mean $s_b$)** and **all 32/32 blocks inside the ±15% margin** (explicitly noting mean $|s_b| = 3.48\%$ and $\max |s_b| = 10.20\%$, avoiding any claim of exact equality or 0.1% per-block precision).
2. Identified the `65.6×` reduction explicitly as sample MSE (`8.10×` RMSE; `61.3×` variance), labeled `2.36×` living/feed-forward as a descriptive comparator outside the `M = 7` family, noted Fisher-$z$ tail approximation (`< 1e-10`; 99.9% lower CI on $r_+ \approx 0.88$), clarified `394.4 s` as confirmatory block-phase runtime (after `6.45 s` deterministic stage), and archived this `review-012a.md` provenance log.
