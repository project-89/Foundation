# Round 2 (R2) Verification Verdict (`Neon xhigh`) — Stage S10-B4 (`d450`, `HEAD = faf17f1cd`)

- **R2 VERDICT:** **`APPROVE_WITH_SCOPING`**
- **Counts:** **`0 Blockers / 0 Majors / 2 Minors`** (`0B / 0M / 2m`)
- **Read-Only Audit Hygiene:** Verified `git status --short --ignored` clean and `0` `__pycache__` / `.pyc` files after R2 inspection.

---

## 1. Custody, Diff & Cryptographic Lock Verification — **PASS**
- **`git diff b014ad034..HEAD --stat`** touches **ONLY** 3 additive review/documentation files (`289` insertions, `0` deletions, `0` modifications to any locked code, dev artifact, or fresh JSON receipt):
  - `REPORT_ADDENDUM.md` (`99` lines)
  - `reviews/d450_neon_r1_verbatim.md` (`98` lines — verified byte-for-byte verbatim copy of my R1 audit)
  - `reviews/d450_opus55_r1_verbatim.md` (`92` lines — verbatim Opus 5.5 R1 audit)
- **`run_d450.py --verify-lock`:** `verified: true`, **`12/12` intact**, `selection_sha256_verified: true`, unchanged `lock_sha256 = af7f99cedd2d27c16356c2e2ea6c9e91fd483c5496f84627dd168b13af58ee0a`.

---

## 2. Line-by-Line Closure Audit (`Neon B1, M1, m1–m4` & `results_d450.json`)

| R1 Finding | Closure in `REPORT_ADDENDUM.md` | Status |
|---|---|---|
| **`B1`** (`CTH-2` & `CTH-4` truncated `BeatTaggedTorus` period grid `P<=12`) | `§1` (`L18, L20`), `§2.1` (`L28, L30`), `§2.2` (`L35–36`), `§4` (`L81, L86`): withdraws **100% of confirmatory credit (`0` credit)** for `CTH-2` (`Primary`, `S2`, Gate 2) AND `CTH-4 Primary` & Gate 7; reproduces exact live numbers (`||[R1,R2]||_F=6.755e-15`, dev `0.7267 vs 0.2750`, fresh `0.8294` / `S2=0.8389`, ridge `0.9889`, random-phase `phi_0` drop `0.9889 -> 0.6367`, `CTH-4` `0.9000 / 0.9306` shrinking margin to `+0.037`). | **CLOSED** |
| **`M1`** (`CTH-1` bistable write-protect latch `(1-occ)` never exercised in episodes) | `§1` (`L17`), `§3.1` (`L46–54`), `§4` (`L80`): retitles `CTH-1` honestly as a **content-detected 2-tick temporal-persistence resonance gate** (`0.9992`, `S1 L=32 = 0.9996` vs fair `CommitTickEMA` `0.6072` / `S1=+0.4829`), explicitly withdraws benchmark credit for `(1 - occ)` (`0` benchmark credit -> deterministic unit check only), cites `0/19,611` census & `0.9978–0.9983` non-latched ties, and reclassifies `vs LiteralT0Mask` as a constructional sanity check. | **CLOSED** |
| **`m1`** (`CTH-4` partial `e_outer`/`top3` leakage beyond `(top1, top2)`) | `§2.2` (`L40`) & `§5` (`L99`): disclosed verbatim with exact live numbers (`e_outer=0.9056/0.3585/0.6309`, `top3=0.0199/0.1920/0.1051`, `0.5556 / 0.7611`) alongside full withdrawal of `CTH-4 Primary` / Gate 7. | **CLOSED** |
| **`m2`** (`CTH-3` `Cold` vs `Crit` initial `theta_0` vs dynamical `Crit`-vs-`Hot`) | `§1` (`L19`), `§3.2` (`L62–63`), `§5` (`L97`): explicitly discloses harness-planted starting states, `t=0` `Cold` phase coherence readability, and isolates **Critical-vs-Hot (`0.667 -> ~1.0` purity; `Hot R_probe=0.035, nov=1.385` under shared `theta_0`)** as the genuinely dynamical NO-REWIND probe emergence. Also confirmed directly from `results_d450.json`: `CTH-3` strictly falsifiable `vs BestStatic_81pt` is `+0.724375` (`min=+0.700000`, `20/0/0`) and `M64 vs PerSeed_OracleStatic` is `+0.577917` (`min=+0.500000`, `20/0/0`). | **CLOSED** |
| **`m3`** (`CTH-2` zero-bias `AdditiveSlotWM` ceiling) | `§2.1` (`L31`) & `§5` (`L94`): disclosed accurately (`0.2414` vs `0.5056` ridge ceiling) alongside full `CTH-2` withdrawal. | **CLOSED** |
| **`m4`** (`CTH-4` `Abelian` zero-noise twin co-ignition & `13/20` best comparator) | `§2.2` (`L38`) & `§5` (`L99`): disclosed accurately (verified `13/20` seeds in `results_d450.json` and `seed 45013` late-phase `nov_p > 1.0` collisions) alongside full `CTH-4 Primary` / Gate 7 withdrawal. | **CLOSED** |
| **`§4` Gate Table (`G1–G8`) & `CTH-4 S4`** | Every clause of `G1–G8` is cleanly partitioned into falsifiable empirical residue vs constructional/algebraic sanity check vs withdrawn (`G2`, `G7` -> `0` credit). All retained `CTH-1`, `CTH-3`, and `CTH-4 S4 / G6 / G8` numbers (`+0.8792`, `0.00` vs `10.55` collisions, `11.6` vs `20.3` imprints, `0.9995` mature cosine, `util=0.9431, d1=1.0000, d2=0.9417`, `Stateless >= Static` in `20/20` seeds) cross-checked exact against `results_d450.json`. | **PASS** |

---

## 3. Two Trivial Non-Blocking Minors (No Re-Run or Revision Required)
1. **`m_r2_1` (`REPORT_ADDENDUM.md:49-50`):** `TrueEMA: 0.5722 (L=32: 0.4850)` and `SubspacePow8: 0.5324 (L=32: 0.3971)` quote the independent `S1` `L=32` column (`acc_L32_indep_s1`) rather than the primary `acc_L32` (`0.4938` and `0.3942`); labeling them `(S1 L=32: ...)` matches line 48.
2. **`m_r2_2` (`REPORT_ADDENDUM.md:62`):** Quotes `CTH-3` initial incoherent coherence as `R ~ 0.17` (which is `CTH-4`'s `M=32` value); for `CTH-3` at `M=64`, initial incoherent `R_0` is `~0.11` (`0.108–0.112` live; `~0.055` at `M=256`).

---

## 4. Final Scoped Approval Scope
`d450` is **APPROVED WITH SCOPING (`0B / 0M / 2m`)** strictly under `REPORT_ADDENDUM.md`:
- **Retained Scoped Credit:** `CTH-1` (2-tick temporal-persistence resonance gate vs fair `CommitTickEMA`/`TrueEMA`/`SubspacePow8`, `0` benchmark credit for `(1-occ)` write-protection), `CTH-3` (strict NO-REWIND endogenous homeostat `M=64 -> M=256` vs verified continuous static ceiling, with planted starting states, `theta_0` vs dynamical `Critical-vs-Hot` emergence, and `Stateless` sanity check explicitly disclosed), and `CTH-4 S4 / G6 / G8` (thermally-nucleated over-imprinting clone protection `+0.8792` `20/0/0` and `0`-branch `_run_cth4_arm`, scoped to per-trial harness-planted starting states).
- **Withdrawn (`0` Confirmatory Credit):** `CTH-2` (`Primary`, `S2`, Gate 2) and `CTH-4` (`Primary`, Gate 7).
