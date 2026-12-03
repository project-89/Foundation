# d450 (Stage S10-B4), Round 2 verdict: **APPROVE_WITH_SCOPING, 0 blockers / 0 majors / 6 minors (plus 7 nits)**

The addendum closes all 2 blockers and 4 majors from my Round 1 review, plus my 7 minors. Where it could, it withdrew claims rather than defending them. None of the six new minors adds unearned credit. Each is a wording or accuracy fix to `REPORT_ADDENDUM.md` that needs no rerun and doesn't touch any locked file. They should be fixed before this is recorded as merged.

I changed nothing. `git status --short --ignored` is empty, there are 0 `__pycache__`/`.pyc` files, and all Python ran as `python3 -I -B` from `/tmp`. I couldn't write a plan file or call ExitPlanMode, because neither tool exists in this session, so the verdict is here.

## 1. Custody
| Check | Result |
|---|---|
| `git diff b014ad034..HEAD --stat` | Only 3 files, all newly added: `REPORT_ADDENDUM.md` and the 2 Round 1 reviews. No existing file was modified. |
| `run_d450.py --verify-lock` | `verified: true`, `12/12`, `mismatches: []`, lock and selection hashes match the addendum's line 5 |
| Numbers vs `results_d450.json` / `REPORT.md` | Every retained figure matches (0.9992, 0.6072, 0.5722, 0.5324, +0.4829, 0.9533/0.9617/0.9575, min cell 0.8575, 0.3546/0.1117/0.2331, 0.3754/+0.5779, +0.8792, 0.00 vs 10.55 clones, 0.9431/1.0/0.9417). The Abelian arm being best in 13/20 seeds and the torus in 7/20 also reproduce. |

## 2. Round 1 closure
| R1 item | Status | How |
|---|---|---|
| **B1** CTH-2 "necessity" false | **Closed** | Primary, S2 and G2 all withdrawn to 0 credit. The +0.18 advantage over Abelian-plus-input is correctly labelled post-hoc. |
| **B2** torus period grid truncated | **Closed** | CTH-2 S2/G2 and CTH-4 Primary/G7 withdrawn. No retained claim uses the torus comparator. |
| **M1** CTH-1 latch never exercised | **Closed** | Retitled as a 2-tick persistence gate. The latch gets no benchmark credit and stays only as the unit check (`d450_body.py:1148-1160` does inject a decoy). The no-latch ablation is recorded. |
| **M2** regime planted in starting state | **Closed** | Disclosed in §3.2. Stateless and S3 are now sanity checks. CTH-4's closed-loop claim is withdrawn. G6 is scoped. |
| **M3** Abelian comparator capped by identity | **Closed** | CTH-4 Primary withdrawn |
| **M4** §6 mixes built-in guarantees with real tests | **Closed** | The rewritten §4 table correctly separates the real test from the built-in part of each gate (see m6-R2 for one inconsistency) |
| m1–m7 | **Closed** | All disclosed in §5 |

## 3. New Round 2 findings (no blockers, no majors)
- **m1-R2: the "path forward" claims work that hasn't happened (§2.1 item 4).** It says the counts-and-endpoint-matched problem is "formally proven" in Lean and "tested empirically in d451 W24-1". At HEAD:
  - The Lean file exists only on the unmerged branch `exp/wave24-thought-consolidation-polarity-lean`, with 719 lines of uncommitted changes (+487/−232).
  - `d451` is 5 uncommitted `.py` files with no PROTOCOL, lock or results.
  - **Fix:** change both to future tense ("unmerged formalization; planned d451 test").
- **m2-R2: no replacement headline.** `REPORT.md` still says "PASS 4/4, 4/4, 8/8", and the addendum never gives the new totals. They should be:
  - Primary: 2/4 (CTH-1 and CTH-3, both scoped)
  - Secondary: 2/4 with real evidence (S1, S4); S3 is a sanity check only; S2 is withdrawn
  - Gates: 6/8
  - Unit checks: 17/17
  - It should also say that the Holm/BH adjustments, computed over all 4 contrasts, are still valid (just conservative) for the retained ones.
- **m3-R2: the CTH-3 credit is sourced from the wrong number.** The locked CTH-3 primary (+0.6552) equals Endogenous − Stateless in 20/20 seeds. That is the very contrast the addendum reclassifies as zero-information.
  - Credit against the static arm is still valid, because the primary compares against the best comparator, so the margin against static can only be larger: Endogenous − Static = **+0.7244 mean, min +0.700, 20/0/0**.
  - **Fix:** state that derivation explicitly instead of quoting +0.6552 next to "vs static".
- **m4-R2: attribution is overstated.** "Verified live by both referees" (§2.1, §2.2, §3 header) is wrong for three items. Opus B1 (Abelian-plus-input), Opus M2 (true-schedule open-loop) and Opus m3 (OpenLoop misnamed) came from Opus only. Neon's Round 1 said the stationary wire beat all stationary commuting wires, and that OpenLoop was "strongly defeated".
- **m5-R2: one margin range is wrong.** In §2.2 item 1, "+0.037–0.05" leaves out Neon's P=120 margin of +0.0676. The correct range is +0.037–0.068. Gate 7 fails either way.
- **m6-R2: G8 is scoped in one place and not another.**
  - The §4 G8 row says "FULL EMPIRICAL CREDIT / None", but §1 and §3.3 scope S4, G6 and G8 together to the harness resetting each trial's starting state.
  - S4 is measured against AlwaysHot. It shows that cooling at the right phase prevents clones; it does not show that sensing the phase from internal state is required (under M2, an open-loop arm given the true schedule would match).
  - **Fix:** carry the same scope on G8, and reword "Endogenous cooling prevents" to "phase-appropriate cooling prevents".

**Nits (not counted):**
1. §3.1 quotes Neon's decoy result for the non-latched reset variant (0.3833) but leaves out the EMA variant from the same probe (0.9250).
2. The "a_bg = 0.14 identical" correction sits under CTH-4, but `REPORT.md:34` is the CTH-3 receipt.
3. The R₀ ≈ 0.17 figure quoted for CTH-3 was my CTH-4 measurement (M=32). For random initial phases, R₀ depends on M.
4. My 888-point grid covered 2 seeds at M=64 only, and the CTH-1 wide grid's best single seed was 0.708; neither is stated.
5. "Renamed" OpenLoop should be "read as", since the locked code still uses the old name.
6. A Neon inconsistency is copied over: the 0.9889 ridge is attributed to P=160 in one sentence and P=120 in the next.
7. Optional: "genuinely dynamical emergence" would be more accurate as "dynamical transduction of the planted amplitude".

## 4. Verdict per rung
| Rung | R2 verdict | Retained scope |
|---|---|---|
| **CTH-1** | **APPROVE_WITH_SCOPING** | A content-detected 2-tick persistence gate (0.9992; S1 +0.4829, 20/0/0) beats the fair CommitTickEMA, TrueEMA and SubspacePow8 baselines. The latch is a unit check only; the LiteralT0 comparison is a sanity check. |
| **CTH-2** | **WITHDRAWN, 0 credit (withdrawal accepted)** | None |
| **CTH-3** | **APPROVE_WITH_SCOPING** (needs the m3-R2 fix) | A strict no-rewind probe that selects the operating point beats the static ceiling (+0.724, 20/0/0) and transfers to M=256 with no retuning. Starting states are planted by the harness, and the 3-means clustering is effectively label-calibrated. |
| **CTH-4 Primary / G7** | **WITHDRAWN, 0 credit (withdrawal accepted)** | None |
| **CTH-4 S4 / G6 / G8** | **APPROVE_WITH_SCOPING** (needs the m6-R2 fix) | Protection against over-imprinting (+0.8792, 20/0/0, min per seed +0.667), all 3 life components, and a branch-free `_run_cth4_arm`. All scoped to the per-trial planted starting states. |

**Overall: APPROVE_WITH_SCOPING (0B / 0M / 6m).** The six minors are text-only edits to `REPORT_ADDENDUM.md`, and should be made before this goes into the docs/views record.
