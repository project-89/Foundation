# Round 2 (R2) Independent Verification — Stage S11-v3 (`d452_opus_proof_thought_n2_archive_language`)

**R2 VERDICT:** **`APPROVE_WITH_SCOPING`** — **`0` Blockers / `0` Majors / `1` Minor (editorial metric-pairing typo)**
**Worktree / HEAD:** `/Users/parzival/workspace/oneirocom/project89/wt-d452-opus-proof-tnal` @ `38404059a` (`git status --short --ignored` clean, `0` `__pycache__`/`.pyc` files).

---

## 1. Custody & Lock Verification (`c0feb29ab..38404059a`)

- **`git diff --name-status c0feb29ab..HEAD`:** Strictly 3 added files only (`384 insertions`, `0` modifications to code, locks, or JSON receipts):
  - `A  .../REPORT_ADDENDUM.md` (`85` lines)
  - `A  .../reviews/d452_neon_r1_verbatim.md` (`106` lines — verified intact verbatim archive of our R1 audit)
  - `A  .../reviews/d452_opus55_r1_verbatim.md` (`193` lines)
- **`run_d452.py --verify-lock` (run via `python3 -I -B` from `/tmp`):** **`19/19` `verified: true`**, `mismatches: []`, `lock_sha256 = 337e2eefd886503a9b1102c1100cdc63bd1d7fb51342d62d79109c86ddf37263`, `selection_sha256 = 82701de908ac49ae040f67f15b215a526d2730fb6c7ef23938fc2351725fe0da` (`selection_sha256_verified: true`).

---

## 2. Line-by-Line Audit of `REPORT_ADDENDUM.md` Against `results_d452.json`, Code, & R1 Findings

- **All 5 Neon R1 Minors (`m1–m5`) Fully & Accurately Incorporated:**
  - `m1` (`d452_body.py` unused dead branch `use_general_exp=True` + `best_sc` loop at `:331-371`, ablation toggle `commit_inner` at `:514,521`, `banned_verb_step_d440` at `:1012-1018`) -> `REPORT_ADDENDUM.md:83` (also verified `8` `argmax` calls in `d452_probes.py` and `35` `np.linalg.*` calls in `d452_vault.py`).
  - `m2` (`W24-1` stateless `coh > 0.55` threshold parity with `ResonantOnsetGate`, `tick_role` rollout schedule, `e_basis` subspace separability) -> `REPORT_ADDENDUM.md:46-50,85`.
  - `m3` (`W24-2` weak `SymbolicTable16`, fine `Z_M` lattice resolution `Z_12 = 0.9469` / `π/8 = 0.9523`, oracle Cartan/order-blind bounds) -> `REPORT_ADDENDUM.md:54-57,85`.
  - `m4` (`W24-3` tight `Day-2 B->C = 0.8562`, `min = 0.7292`, anti-forgetting RLS `ff = 1.01 -> J <= 0.729`) -> `REPORT_ADDENDUM.md:35,37,85`.
  - `m5` (`W24-4` `ctx_reg`-aware template filler tie `0.8625 == 0.8625` / `1,280/1,280`, `p_base` scoped to register selection) -> `REPORT_ADDENDUM.md:6,11,20-22,73,85`.
- **All Opus `B1, B2, M1–M4, m1–m5` Substantively & Faithfully Adopted:**
  - Integrated four-organ promotion cleanly withdrawn (`ARCHIVE` #12 organ attribution & `LANGUAGE` #16 organ promotion withdrawn to `0` organ-promotion credit; `REPORT_ADDENDUM.md:6,20-37`).
  - Binding-comparator counts independently verified against `results_d452.json["per_seed"]`: `W24-1` FixedTick binding `14/20` (13 unique), `W24-2` NoRelax binding `16/20` (14 unique), `W24-4` EuclideanSense binding `19/20` (18 unique) — exact match with `REPORT_ADDENDUM.md:24,64`.
  - §3–§4 transparently reclassify `S1–S4` as independent-split replication checks and rewrite `G1–G5` separating strictly falsifiable empirical residues from withdrawn/constructional/handicapped clauses.

---

## 3. Single Non-Blocking Editorial Minor Caught (`0B / 0M / 1m`)

- **Minor `m_ed1` (non-blocking metric-pairing shorthand in summary bullets/table):**
  - `REPORT_ADDENDUM.md:11` & `:73` write `Z_2 signed quaternion polarity (0.9250 vs 0.4273)` and `SPD Mahalanobis sense disambiguation (0.8773 vs <= 0.622)`. In `results_d452.json`, `0.9250` is `Full`'s **polarity accuracy** (`0.8625` task) while `0.4273` is `Ablate_PolarityBlind_Only`'s **task success** (its polarity accuracy is `0.4930`); similarly `0.8773` is `Full`'s **sense accuracy** (`0.8625` task) while `<= 0.622` is diagonal whitening's **task success** (locked diagonal sense accuracy is `0.6016`, task `0.5945`).
  - Because §1.1 (`REPORT_ADDENDUM.md:26-27`) already prints the complete apples-to-apples metric pairs accurately (`0.9250` polarity / `0.8625` task vs `0.4930` polarity / `0.4273` task; `0.8773` sense / `0.8625` task vs `0.5945` locked / `<= 0.622`), and the gaps are large under either metric (`+0.4320` polarity / `+0.4352` task; `+0.2757` sense / `+0.2680` task), this is strictly a cosmetic editorial minor (`0B / 0M / 1m`), not a blocker or major.

---

## 4. Final R2 Adjudication

- **R2 VERDICT:** **`APPROVE_WITH_SCOPING`** (`0` Blockers / `0` Majors / `1` Editorial Minor).
- **Approved Scoped Custody:** Retains scoped `W24-1` (`THOUGHT` #14) & narrow-scoped `W24-2` (`N2` #10), plus sub-mechanism-scoped `W24-3` (offline `C3` sleep replay of a protocol-retained Day-1 snapshot) and `W24-4` (SPD sense + `Z_2` polarity + live `W_sleep` wiring), with `ARCHIVE` #12 organ attribution and `LANGUAGE` #16 organ promotion honestly withdrawn to `0` organ-promotion credit and `19/19` pre-fresh cryptographic lock completely intact.
