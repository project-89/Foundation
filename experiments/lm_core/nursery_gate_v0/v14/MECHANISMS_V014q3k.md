# Mechanism inventory: nursery dev candidate `V014q3k`

- **Class:** `learners_v014_dev.V014q3k` (`v09/learners_v014_dev.py:1348`), docstring "V014q3 + encoding-mode keys (D101)".
- **Body:** `w1/organism_w1.py` (imports `v05/organism.py` as `v05`), W1 world, learner built by `gate_v013.G11._V092_BUILD(GR.CAND, 'native', seed, 80)` (chain `gate_v09.build` -> `gate_v091.build` -> `gate_v092.build`), then the class is swapped in with `cls.__new__(cls); lr.__dict__.update(lr0.__dict__)` (`v09/gate_v013.py:build`, `v09/run_v014_dev.py:make_build`). `V014q3k.__init__` is therefore never called; every instance attribute comes from the v0.9.2 builder and every other constant is a class attribute.
- **Repo commit (read-only):** `1fecf6043` (foundation-v08 `git rev-parse --short HEAD`).
- **Date:** 2026-10-15.
- **Method:** static reading only. I printed the MRO, listed each class's own methods and which version is first in the MRO, built one learner (no episode, no settle) to read instance and class attribute values, and read every method on the live call chains plus the design records (`v09/ v10/ v11/ v12/ v13/ v14/ DESIGN.md`, `v09/DERIVATION_MAP.md`), the Decisions in `/Users/parzival/workspace/review_scratch/*_decision/`, `docs/LEAN_TO_ORGANISM_EDGES_2026-10-15.md`, `docs/LEAN_ORGANISM_CORRESPONDENCE_2026-10-15.md`, and `lean_correspondence/{README.md,expected_verdicts.json}`. **Nothing was run or measured.** Claims about behaviour ("is never called", "is bypassed", "is called 12 times") come from reading call chains; they are marked CODE-READ where they matter. Numbers in the evidence lines come from the cited records.
- **Scope limit of the Lean evidence:** the correspondence suite (`lean_correspondence/`) "does not cover the v0.14 dev learners, except D100" (`LEAN_ORGANISM_CORRESPONDENCE`, section 6). `PermutationTest.lean` and `GaugeRooting.lean` have no rows in `expected_verdicts.json`.
- **Not registered.** V014q3k exists only as dev evidence (dev seeds 101-104; `v09/artifacts/v014_dev/d113_q3k/`). Its bandit (R5) runs exist for seeds 101 and 102 only; the d113 log lists 12 jobs and the artifact directory has 10 files (no bandit 103/104).


> **Corrections and verification (2026-10-15, after writing):**
> - **R5 coverage.** The bandit (R5) runs for seeds 103 and 104 finished after this file was written. V014q3k passes
>   R5 on 4/4 seeds (flip at 8/9/9/8); see v14/DESIGN.md "D113 complete".
> - **Gate-call count, confirmed by execution.** On a trained learner the eviction gate runs 12.0 times per episode
>   (144 calls in 12 episodes), and `_note_recurrence` runs 9 times per episode.
> - **Consequences of the repeated gate calls.** The 256-entry recurrence window covers about 28 episodes, 13 % of its
>   entries are 0, the median interval is 5, and `stale_k` is 10. The design intent is about 2 × the true recurrence
>   interval, which is about 12 in a 12-cue rotation.
> - **Consolidation-key collision, confirmed by reading.** `V014r._release` keys consolidated memories by
>   `len(self.consol)` (line 163), which collides with a live key after any revocation.

## How to read the labels

- **Class** follows the project's substrate vision: SUBSTRATE (the oscillator physics itself), BROADCAST (a global or per-module scalar a physical system could carry), SCAFFOLD (digital bookkeeping, exact statistics, lists, least-squares, direct edits of coupling blocks), INERT (code that is in the live MRO but never changes behaviour in this class). Where a mechanism mixes classes I split it into two entries rather than give a hybrid label.
- **Evidence** uses VERIFIED (registered, or a clean one-factor ablation), SUPPORTED, NO_MEASURED_EFFECT, NEGATIVE, UNTESTED. `E01..E31` are the edge IDs of `LEAN_TO_ORGANISM_EDGES_2026-10-15.md`; `D<n>` are the dev probes of the DESIGN records; Decision IDs are the 8-hex ids (v0.10 `0d5d013a`, v0.11 `eb79f978`, v0.12 `49644a30`, v0.13 `1d8dcc19`, v0.9 `e0a2673d`, v0.9.1 `d1524249`, v0.9.2 `3673ac70`).
- **Lean verdicts** are the `expected_verdicts.json` verdicts (MATCH / PARTIAL / NOT_IMPLEMENTED / NOT_TESTABLE / MISMATCH); "G1 EvidenceGatedRevision 6 MATCH, 1 PARTIAL, 1 NOT_IMPL" means rows of that module. They certify the controller arithmetic or small toy physics, not the trained 64-unit organism (README "What these tests do NOT prove").

## 1. The live call chains (what actually runs)

These are the paths a reader must have in mind; the mechanism sections refer to them. `self.X` always resolves against the full MRO (section 2); `Class.X(self, ...)` is an explicit call and bypasses the MRO.

**`episode` (wake; one presentation).** Outermost first:
`_EncodeKeys.episode` (:747, stores the presentation) -> `V014n.episode` (:965, sets `_evict_gate_on`, pre-calls `_evict_gate`; if it returns register -1 the whole episode becomes `V014q3._noreg_episode`) -> `V014u.episode` (:473) -> `V014r.episode` (:138, stores `_codes`) -> `V013a.episode` (:28, own_raw bookkeeping) -> `V012c.episode` (:139, own_list/run_list) -> `V011a.episode` (:66, presentation-interval EMA) -> `V010z4.episode` (:1227, other-action success evidence) -> `V010z3.episode` (:1180, tried-action sets) -> `V010z2.episode` (:1151, merge at commit) -> `V010x.episode` (:987, identity-level surprise evidence; reached via `V010y`, which has none) -> `V010v.episode` (:862, reliable rewrite after a grant; reached via `V010w`, which has none) -> `V010u.episode` (:789) -> `V010t.episode` (:737, stale retirement; surprise branch dead) -> `V010s.episode` (:657, CUSUM bookkeeping) -> `V010j.episode` (:577, clear-output flag) -> `V010i.episode` (:527, identity bind) -> `V010f.episode` (:423) -> `V010e.episode` (:381) -> `V010d.episode` (:314) -> `V010c.episode` (:249, authority episode or continue) -> `V010b.episode` (:194, write-until-verified after a supersede) -> **`V010.episode` (:29), the core**. Everything after "core" runs again in reverse as post-processing.

**`address`.** `V014y.address` (:722) -> `V014g.address` (:619, adds authority to split targets) -> `V014a.address` (:76, split routing) -> `V010b.address` (:212, records `_last_w`) -> `TwoSystemV08.address` (`v08/learners_v08.py:44`, records `_last_match` and `_matches`) -> `TwoSystemEP.address`, which `learners_v014_dev.py:451-461` replaced by `_ep_address_gated`: if `_evict_gate_on` it calls `type(self)._evict_gate` (= `V014q._evict_gate` -> `V014n._evict_gate` :934) and returns its result if not None; otherwise the original nearest-key / free-register / LRU-recycle logic (`two_system/learners_2s.py:84-104`).
The core `address` is called once per episode. In addition, the chain "peeks" at the address through `L2.TwoSystemV092.address(self, ...)` (which resolves to `TwoSystemV08.address`, so it runs the gate but not the split routing) in 10 wrappers: V012c :145, V011a :69, V010z4 :1231, V010z3 :1184, V010t :741, V010s :661, V010j :581, V010e :383, V010d :318, V010c :253. Together with the pre-gate in `V014n.episode` the gate code can run about 12 times per episode (CODE-READ). Side effects of the gate (release, recurrence logging) therefore also repeat; see open questions 2 and 3.

**`sleep`.** Triggered by the harness, not the learner: `two_system/gate_2s.py:80-92` (`train`) calls `learner.sleep(org, world)` after every day of `DAY_PER_CUE = 16` presentations per cue (and the bandit suite calls it twice after a revision, `v09/gate_v011.py:suite_bandit`). Live chain: `V014t.sleep` (:372) -> `V014s.sleep` (:280, appends exemplars to `self.archive` for the call) -> `V013d.sleep` which resolves to `TwoSystemV092.sleep` (`v09/learners_v092.py:127`) -> `LV._sleep_v08` (`v08/learners_v08.py:265`, EP replay into T, acceptance), then `self._absorb()` (`V013d._absorb`), then body-drive replay and `T_rule` (`cgp_organ`). Then back in `V014t.sleep`: ridge least-squares refit of `org.T` with its own acceptance test.

**`respond` (read; the evaluation path).** `V014q3.respond` (:1317) -> `V010z.respond` (:1098, familiar-register read) -> `V010y.respond` (:1025, authority read, integrated over B settles) -> (`V010x`/`V010v`/`V010u`/`V010i`/`V010h` pass through) -> `V010d.respond` (:339) -> `V010b.respond` (:217) -> `V010.respond` (:148, hop) -> `L2.TwoSystemV092.respond` = `TwoSystemV091.respond` (`v09/learners_v091.py:192`, dense T for familiar, `T_rule` for novel, hidden units disconnected).

## 2. Full MRO (57 entries including `object`; 56 classes)

`*` marks the first definition in the MRO (the live one). A live definition is not necessarily called: where a live method is never reached, the mechanism section says INERT. Line numbers are the `class` statements.

| # | class | file:line | methods defined (`*` = live, i.e. first in MRO; unmarked = overridden) | class attributes (`*` = live) |
|---|---|---|---|---|
| 0 | V014q3k | v09/learners_v014_dev.py:1348 | - | - |
| 1 | _EncodeKeys | v09/learners_v014_dev.py:736 | episode*, crm_key* | - |
| 2 | V014q3 | v09/learners_v014_dev.py:1284 | _noreg_episode*, respond* | READ_MARGIN=0.05* |
| 3 | V014q2 | v09/learners_v014_dev.py:1190 | _consol_best*, _cons_decide*, _noreg_episode | - |
| 4 | V014q | v09/learners_v014_dev.py:1173 | _evict_gate* | - |
| 5 | V014p | v09/learners_v014_dev.py:1069 | _near_seen_update*, _contested*, _evict_gate, _noreg_episode | ALPHA_RECON=0.01*, NEAR_THETA=0.55* |
| 6 | V014o | v09/learners_v014_dev.py:1028 | _noreg_episode, _instrument* | - |
| 7 | V014n | v09/learners_v014_dev.py:901 | _consol_best, _evict_gate, episode, _neg_find*, _noreg_episode | K_RECON=2*, NEG_KEEP=64* |
| 8 | V014j | v09/learners_v014_dev.py:869 | _contested | - |
| 9 | V014i | v09/learners_v014_dev.py:824 | _contested, _try_release* | - |
| 10 | V014h | v09/learners_v014_dev.py:780 | _confirm_change* | K_REV=6*, ALPHA_EARLY=0.002*, ALPHA_LATE=0.044000000000000004* |
| 11 | V014y | v09/learners_v014_dev.py:716 | address*, _release* | - |
| 12 | V014u | v09/learners_v014_dev.py:464 | episode, address, _evict_gate | - |
| 13 | V014t | v09/learners_v014_dev.py:342 | _ls_items*, _ls_T*, sleep*, _try_release | LS_LAMBDA=1.0* |
| 14 | V014s | v09/learners_v014_dev.py:235 | _note_recurrence*, _stale_k*, address, sleep | STALE_FLOOR=8* |
| 15 | V014r | v09/learners_v014_dev.py:133 | episode, _organ_answers*, _consol_match*, _release, _try_release, address, _protected_set*, sleep | CONSOL_OK=7*, RELEASE_TRIES=4*, consol_replay=True* |
| 16 | V014g | v09/learners_v014_dev.py:606 | _confirm_change, address | - |
| 17 | V014c | v09/learners_v014_dev.py:111 | - | K_REV=6 |
| 18 | V014a | v09/learners_v014_dev.py:46 | _fails*, _confirm_change, address | K_REV=2, ALPHA_SPLIT=0.05* |
| 19 | V013d | v09/learners_v013_dev.py:149 | _absorb*, _id_unit* | - |
| 20 | V013a | v09/learners_v013_dev.py:25 | episode, _protected_set, slow_accuracy* | PROT_KEEP=8* |
| 21 | V012e | v09/learners_v012_dev.py:241 | _confirm_change | - |
| 22 | V012d | v09/learners_v012_dev.py:167 | _coarse_update*, _proto_update*, _id_unit, _absorb | - |
| 23 | V012c | v09/learners_v012_dev.py:107 | _z*, _confirm_change, episode | OWN_KEEP=32* |
| 24 | V012b | v09/learners_v012_dev.py:47 | _centroid_tail*, _confirm_change, episode | - |
| 25 | V012a | v09/learners_v012_dev.py:32 | engage* | - |
| 26 | V011d | v09/learners_v011_dev.py:168 | engage | - |
| 27 | V011c | v09/learners_v011_dev.py:116 | _run_eps* | - |
| 28 | V011b | v09/learners_v011_dev.py:81 | _retire_prototypes*, _retire_stale* | - |
| 29 | V011a | v09/learners_v011_dev.py:18 | _tau*, _decay_cus*, _floor_eps*, _run_eps, _id_eps*, _evidence_match_floor*, episode | K_MIN=2* |
| 30 | V010z4 | v09/learners_v010_dev.py:1202 | _run_eps, _id_eps, episode | - |
| 31 | V010z3 | v09/learners_v010_dev.py:1168 | _eliminated*, episode | - |
| 32 | V010z2 | v09/learners_v010_dev.py:1133 | _theta_merge*, episode | - |
| 33 | V010z | v09/learners_v010_dev.py:1060 | _free_register*, episode, respond | MERGE_AT_COMMIT=True*, FAMILIAR_READ=True* |
| 34 | V010y | v09/learners_v010_dev.py:1018 | respond | - |
| 35 | V010x | v09/learners_v010_dev.py:965 | _surprise_source*, _id_eps, _best_identity*, episode | - |
| 36 | V010w | v09/learners_v010_dev.py:896 | _surprise_source, _reliable_rewrite*, _authority_episode* | RETIRE_COMMITTED=False* |
| 37 | V010v | v09/learners_v010_dev.py:802 | _all_say*, _evidence*, _reliable_rewrite, episode, respond | REWRITE_BUDGET=8*, RETIRE_COMMITTED=True |
| 38 | V010u | v09/learners_v010_dev.py:777 | _proto_of*, _register_stimulus*, episode | - |
| 39 | V010t | v09/learners_v010_dev.py:714 | _surprise_source, _retire_stale, episode, _surprise_grant* | - |
| 40 | V010s | v09/learners_v010_dev.py:643 | _proto_of, episode, _confirm_change, _evidence_match_floor, _decay_cus, _floor_eps, _run_eps, _reopen_decision* | ALPHA=0.01* |
| 41 | V010j | v09/learners_v010_dev.py:562 | _clear_outputs*, write*, episode | - |
| 42 | V010i | v09/learners_v010_dev.py:521 | episode, respond | - |
| 43 | V010h | v09/learners_v010_dev.py:461 | _id_update*, _proto_update, _id_unit, _proto_of, _register_stimulus, _retire_prototypes | - |
| 44 | V010f | v09/learners_v010_dev.py:408 | _register_stimulus, episode | - |
| 45 | V010e | v09/learners_v010_dev.py:349 | _proto_of, _coarse_proto_of*, _register_stimulus, episode, _register_says* | CONFIRM=1000000000* |
| 46 | V010d | v09/learners_v010_dev.py:305 | episode, respond | - |
| 47 | V010c | v09/learners_v010_dev.py:240 | episode, _authority_episode | CONFIRM=2 |
| 48 | V010b | v09/learners_v010_dev.py:180 | _register_says, episode, address, respond | SUPERSEDE_BUDGET=8* |
| 49 | V010 | v09/learners_v010_dev.py:23 | episode, _eliminated, _reopen_decision, _retire_prototypes, respond | hop_enabled=True*, supersede_enabled=True*, fam_register_read=True* |
| 50 | TwoSystemV092 | v09/learners_v092.py:75 | _init_v092*, _proto_update, episode, _absorb, sleep | - |
| 51 | TwoSystemV091 | v09/learners_v091.py:137 | _init_v091*, _absorb, sleep, respond, _gated_settle* | - |
| 52 | TwoSystemV09 | v09/gate_v09.py:30 | respond | - |
| 53 | TwoSystemV08 | v08/learners_v08.py:30 | __init__*, address, key_match*, _proto_write*, _instrument, addressing_summary*, episode, respond, sleep | - |
| 54 | TwoSystemEP | two_system/learners_2s.py:47 | __init__, write, _cue_cos*, address, engage, episode, _archive*, observe*, respond, slow_accuracy, sleep, state* | name='EP-two-system'* |
| 55 | RewardSegEP | w1/learners_w1.py:50 | __init__, _regs*, _winner*, key_match, crm_key, search*, depress*, write, episode, observe, respond, state | name='EP-reward-segregated', native=True* |

Notes on the MRO:
- `learners_v08.TwoSystemV08.respond` and `.sleep` are assigned after the class body (`v08/learners_v08.py` lines 218 and 338: `TwoSystemV08.respond = _respond_policy`, `TwoSystemV08.sleep = _sleep_v08`). They are the functions `_respond_policy` and `_sleep_v08`; `_sleep_v08` is live through `TwoSystemV092.sleep`, `_respond_policy` is never reached.
- `learners_v091.TwoSystemV091._gated_settle` is assigned after the class (`v09/learners_v091.py:222`, `= TwoSystemV091Heb._gated_settle`).
- Two module-level monkey patches change which function runs inside the chain: `learners_v011_dev.py:164-165` wraps `learners_v010_dev.langevin` and `learners_w1.langevin` (gated engagement); `learners_v012_dev.py:29` wraps `learners_2s.langevin` (gated writes); `learners_v014_dev.py:451-461` replaces `TwoSystemEP.address` (eviction gate). The raw `organism_w1.langevin` is used unwrapped by `learners_v08`, `learners_v091`, `learners_v092`, `learners_v013_dev` and `learners_v014_dev` (`_langevin`); I printed `_is_gated` for each module's binding (True for v010/w1/2s, None for the others).

## 3. Registry (69 entries)

Class counts are computed from this table.

| ID | Mechanism | Class | Evidence |
|---|---|---|---|
| B01 | Stuart-Landau local potential (supercritical P/L, subcritical hidden) | SUBSTRATE | SUPPORTED |
| B02 | Hermitian pair couplings with module mask | SUBSTRATE | VERIFIED (E22) |
| B03 | Between-register inhibition | SUBSTRATE | UNTESTED |
| B04 | Triadic binding organ T | SUBSTRATE | SUPPORTED (E23) |
| B05 | EAR cue clamp on P, x16 | SUBSTRATE | SUPPORTED (E20) |
| B06 | EP nudge on L | SUBSTRATE | SUPPORTED |
| B07 | Euler-Maruyama settle with thermal noise | SUBSTRATE | UNTESTED |
| B08 | Amplitude clip | SCAFFOLD | UNTESTED |
| B09 | Per-unit excitability offset mu_extra | BROADCAST | SUPPORTED |
| B10 | Gated engagement, wake and read settles | BROADCAST | SUPPORTED (D60) |
| B11 | Gated engagement, EP write settles | BROADCAST | NO_MEASURED_EFFECT |
| B12 | Organ switch (organ_off, T_rule swap) | BROADCAST | SUPPORTED |
| B13 | Mouth decode and scores | SCAFFOLD | SUPPORTED |
| B14 | Coupling projection (project, project_T) | SCAFFOLD | UNTESTED |
| L01 | EP pair-moment contrast write on the engaged register | SUBSTRATE | SUPPORTED |
| L02 | Failure depression of hidden-output bonds | BROADCAST | SUPPORTED (dev) |
| L03 | Register key carving crm_key | SCAFFOLD | SUPPORTED |
| L04 | Encoding-mode keys (organ-off key settle) | BROADCAST | NO_MEASURED_EFFECT |
| L05 | Clear outputs before supersede or grant | SCAFFOLD | SUPPORTED (dev) |
| L06 | EP triple-moment replay write to T (sleep) | SUBSTRATE | SUPPORTED |
| L07 | Row soft-threshold and T cap | SCAFFOLD | UNTESTED |
| L08 | Ridge least-squares T refit with acceptance | SCAFFOLD | NO_MEASURED_EFFECT |
| L09 | Rule organ T_rule (body drives + coherence-gated closed form) | SCAFFOLD | VERIFIED (organ level) |
| L10 | Write-until-verified and reliable-rewrite loops | SCAFFOLD | SUPPORTED |
| L11 | Consequence-clamp write (observe, R6 phase A') | SUBSTRATE | SUPPORTED |
| C01 | Key-match statistic and nearest-key addressing | SCAFFOLD | SUPPORTED |
| C02 | Register state and free-register allocation | SCAFFOLD | SUPPORTED |
| C03 | LRU recycle of an uncommitted register | SCAFFOLD | SUPPORTED (known thrash) |
| C04 | Novel/familiar arbitration at wake (tau_conf) | SCAFFOLD | SUPPORTED |
| C05 | Action selection and elimination of failed actions | SCAFFOLD | NO_MEASURED_EFFECT |
| C06 | Commit streak and write permission | SCAFFOLD | SUPPORTED |
| C07 | Archive (FIFO 128) | SCAFFOLD | SUPPORTED |
| C08 | Prototype tables and per-memory records | SCAFFOLD | SUPPORTED |
| C09 | Familiarity theta_fam over coherent prototypes | SCAFFOLD | NO_MEASURED_EFFECT (E11) |
| C10 | Evidence gate: leaky reset-CUSUM reopen | SCAFFOLD | VERIFIED (E01) |
| C11 | Other-action success evidence and surprise grant | SCAFFOLD | SUPPORTED (E02) |
| C12 | Identity-level surprise CUSUM | SCAFFOLD | SUPPORTED (dev) |
| C13 | Two-class permutation identity test, alpha-spent | SCAFFOLD | SUPPORTED (E30, dev) |
| C14 | Split memory and split routing | SCAFFOLD | SUPPORTED (dev) |
| C15 | Authority set and authority episode | SCAFFOLD | SUPPORTED (dev) |
| C16 | Supersede and revising mode | SCAFFOLD | SUPPORTED |
| C17 | Retirement of stale prototypes, duplicates, stale registers | SCAFFOLD | SUPPORTED (E09) |
| C18 | Merge at commit | SCAFFOLD | NEGATIVE (small) |
| C19 | Eviction gate: stale-first, release, refuse | SCAFFOLD | UNTESTED (this variant) |
| C20 | Release and consolidation into T | SCAFFOLD | SUPPORTED (dev, on V014u) |
| C21 | Contested-memory protection from release | SCAFFOLD | SUPPORTED (weak) |
| C22 | Slow-path (no-register) episode, negative prototypes | SCAFFOLD | NO_MEASURED_EFFECT |
| C23 | Consolidated-memory reconsolidation and revising re-entry | SCAFFOLD | UNTESTED |
| C24 | Recurrence-interval estimator | SCAFFOLD | UNTESTED |
| S01 | Sleep cadence (harness phase broadcast) | BROADCAST | UNTESTED |
| S02 | Replay set construction (archive + committed + consolidated) | SCAFFOLD | SUPPORTED (D88) |
| S03 | Sleep acceptance on the protected set | SCAFFOLD | NO_MEASURED_EFFECT (E12) |
| R01 | Base read: dense T / T_rule by familiarity, hidden disconnected | SCAFFOLD | SUPPORTED |
| R02 | Re-addressing hop (R6) | SCAFFOLD | VERIFIED (E29) |
| R03 | Authority read (B-settle integrated) | SCAFFOLD | SUPPORTED (dev) |
| R04 | Familiar-register read | SCAFFOLD | VERIFIED (v0.11 ablation) |
| R05 | Nearest-memory read across stores (D113) | SCAFFOLD | UNTESTED |
| I01 | Rule-guided wake (v0.9.2 item 4) | INERT | bypassed by V010.episode |
| I02 | Identity-bound authority read and V010b/V010d authority loops | INERT | authority blanked by callers |
| I03 | V010.respond family-register branch | INERT | flag cleared by V010b.respond |
| I04 | Count-based confirmation, identity-reopen override, theta_protect toggles | INERT | CONFIRM=1e9; stimulus None |
| I05 | Single-observation surprise supersede | INERT | _surprise_source returns None |
| I06 | Near-copy contest, K_RECON/ALPHA_RECON reconsolidation | INERT | overridden _noreg_episode; gate not V014p |
| I07 | Earlier identity tests (V012b/c/e, V014a/c/g, ALPHA_SPLIT) | INERT | V014h._confirm_change bypasses |
| I08 | v0.8-v0.9.1 read and replay options, literal keys | INERT | unreached |
| I09 | V010.episode w<0 branch | INERT | gate pre-empts |
| I10 | T-depression (rho_T=0) and wake vigilance search | INERT | off / only via observe |
| I11 | Bypassed overrides (address/sleep/merge/release/gate variants) | INERT | shadowed in MRO |
| I12 | Instrumentation and counters | INERT | decision-inert |

**Counts by class (computed from the registry; 69 entries):** SUBSTRATE 10, BROADCAST 7, SCAFFOLD 40, INERT 12.

| group | SUBSTRATE | BROADCAST | SCAFFOLD | INERT | total |
|---|---|---|---|---|---|
| B (Body) | 7 | 4 | 3 | 0 | 14 |
| L (Learning writes) | 3 | 2 | 6 | 0 | 11 |
| C (Controller, wake) | 0 | 0 | 24 | 0 | 24 |
| S (Controller, sleep) | 0 | 1 | 2 | 0 | 3 |
| R (Read path) | 0 | 0 | 5 | 0 | 5 |
| I (Inert) | 0 | 0 | 0 | 12 | 12 |

Reading the counts: the physics (energy terms, settle, and the three EP contrast writes L01, L06, L11) is 10 entries. The 7 BROADCAST entries are per-module or per-organ gate lines, a failure scalar, and the sleep clock. The 40 SCAFFOLD entries are the controller (24 of them in the wake controller C01-C24, 5 in the read path) plus guards, key carving, least-squares and closed-form steps. Mixed mechanisms were split rather than given a hybrid label: the EP replay write (L06, SUBSTRATE) is separate from its soft-threshold (L07, SCAFFOLD), the rule organ's drives (SUBSTRATE measurements) are inside L09 (SCAFFOLD because the combination step is a closed form), and the EP write L01 (SUBSTRATE) is separate from its permission logic (C06) and projection (B14).

## 4. Hand-set constants

"Derived" means the cited record gives a principle or theorem that produces the number and a check; "convention" means a chosen significance level or similar; "hand-set" means chosen or dev-tuned. `DM` = `v09/DERIVATION_MAP.md` status label (D derived, P proposed, T theory needed, C design choice, G guard). The DM tally on 2026-10-09 was 0 of about 35 derived (`DERIVATION_MAP.md:66-72`); later derivations are listed as such.

| Constant | Value | Where | Status |
|---|---|---|---|
| `dt` | 0.01 | `v05/organism.py:45` | hand-set, numerical (DM G-like) |
| `T` (temperature) | 0.05 | `v05/organism.py:46` | hand-set (DM T: edge law `BandEdge` needs K_eff) |
| `clamp_strength` | 6.0 x 16 = 96 | `v05:47`, `v09/gate_v09.py:26,66` | x16 found empirically (v09 C1-C4/D10/D13); Lean `ReciprocalBackAction` explains it post hoc (E20); the quantitative design rules failed (E21); DM P |
| `entry_cap` | 6.0 | `v05:48`, used in `project` | hand-set cap on \|C\| |
| `amp_max` | 6.0 | `v05:53` | guard; DM G; measured not binding in trained x16 organisms (max \|w_P\| 4.94, `v09/DESIGN.md:574-585`) |
| `query_steps` / `STEPS` | 800 / 856 | `v05:52`, `w1/learners_w1.py:47` | hand-set (DM P: EP_BOUNDS decay) |
| `ep_burn_in`, `ep_samples`, `ep_stride` | 600, 64, 4 | `v05:49-51` | hand-set (DM P) |
| `nu` (EP nudge) | 1.0 | learner kw | hand-set (DM P) |
| Body: `n_hidden`, `modules` | 32, 16 | `w1/gate_w1.py:54` | design choice (DM C) |
| Body: `mu_io`, `g` on P,L | 1.0, -1 | `v05` | hand-set (DM P) |
| Body: `mu_h`, `g_h`, `s6_h`, `lam` | -0.2, 1.0, 1.0, 1.0 | `gate_w1.py:54` | hand-set (DM T) |
| Body: `init_ph` | 0.3 | `gate_w1.py:54` | hand-set; also sets key row norm `4*init_ph = 1.2` in `crm_key` |
| `t_cap` | 0.5 | `gate_w1.py:56` | hand-set (DM T); the LS refit scales to it (see open question 8) |
| `eta` | 0.05 | `gate_w1.py:55` | hand-set (DM T) |
| `eta_T` | 0.004 | `two_system/gate_2s.py:40` (V07; overrides the 0.002 in `LEARNER`) | hand-set (DM T) |
| `kappa_T` | 0.04 | `gate_w1.py:55` | hand-set (DM T). Replaced by the derived rho* for the rule organ, still used for the dense replay write |
| `rho` (depression) | 0.5 | `gate_w1.py:55` | hand-set |
| `rho_T` | 0.0 | `gate_w1.py:55` | off (INERT I10) |
| `commit_streak` | 6 | `gate_w1.py:55` | hand-set (DM P: L1 law n* 8-16 at d=16) |
| `quench` | 4.0 | `learners_w1.py:54` default | hand-set (DM P) |
| `reps` (B) | 4 | `gate_w1.py:55` | hand-set; also the number of settles per action choice, verification and integrated read |
| `theta_new` | 0.5 | `gate_2s.py:40` | hand-set, calibrated on dev probes (L1 law check E09). The `TwoSystemV08` docstring says 0.60; the harness passes 0.5 (open question 10) |
| `theta_protect` | 0.70 | `gate_v09.py:27` | hand-set; effectively used only by V010d duplicate retirement (open question 11) |
| `tau_conf` | 0.85 | `gate_2s.py:40` | hand-set (DM T) |
| `n_arch`, `s_replay`, `held` | 128, 288, 128 | `gate_2s.py:40`, learner kw | hand-set (DM T); `CyclicLRUThrash` contains no replay-budget theorem (E15 correction) |
| `DAY_PER_CUE` | 16 | `gate_2s.py:39` | hand-set (DM T) |
| `THETA_STAR` | 0.3593 | `learners_v091.py:24` | derived from W1 constants (d=16, kappa=4, f=2/3) via the L1 law (E09); embeds W1 constants |
| `theta_join(n)` | 0.465 (n=1) ... 0.563 (n=32) | `learners_v010_dev.py:433` | derived (L1 law midpoint of `P95_OTHER` and S(n); Lean `PrototypeCentroidLaw.S_law_eq` proves S(n) in the equicorrelated model, E09); midpoint form has no Lean |
| `P95_OTHER` | 0.4327 | `learners_v010_dev.py:430` | derived (Rayleigh tail sqrt(ln20/d)); no Lean |
| `S_law`, `theta_merge` | formula | `:1128`, `:1143` | derived (L1 law, key-vs-key midpoint); no Lean for the midpoint |
| `ALPHA` (CUSUM) | 0.01 | `V010s :652` | convention (false-alarm rate); h = ln(1/alpha) = 4.605 (Lean `EvidenceGatedRevision`) |
| `K_MIN` | 2 | `V011a :27` | derived (`OrganismEvidenceGate.floor_forces_kmin`, post hoc); eps floor = alpha^(1/2) = 0.1 |
| `C_TAU` | 6.130 | `learners_v011_dev.py:11-15` | derived (Lean `EvidenceGatedScaling.leaky_eventually_opens`, E03); uses the EMA mean interval, not the maximum the theorem needs (`LEAN_ORGANISM_CORRESPONDENCE` section 3) |
| EMA of presentation interval | 0.8 / 0.2 | `V011a.episode :76` | hand-set |
| `K_REV` | 6 | `V014h :791` | hand-set (D102 simulation; k=7 for a young memory was too slow, D58) |
| `ALPHA_EARLY` | 0.002 | `V014h :792` | hand-set |
| `ALPHA_LATE` | 0.044 = 0.05 - 3 x 0.002 | `V014h :793` | derived from a hand-set family budget 0.05 by the union bound (`PermutationTest.organism_split_schedule_le`) |
| permutations | 199 | `two_class_p :28` | hand-set (the Lean header says 199; v0.13 Decision P3-3 says R1's null used 100) |
| `OWN_KEEP` | 32 | `V012c :115` | hand-set |
| `run_list` window | 8 | `V012c.episode :160` | hand-set |
| `PROT_KEEP` | 8 | `V013a :26` | hand-set (sampling budget); Hoeffding bound not applied (N5) |
| `CONSOL_OK`, `RELEASE_TRIES` | 7, 4 | `V014r :134-135` | hand-set |
| `STALE_FLOOR`, factor | 8, 2 x median | `V014s :245,254` | hand-set |
| `NEG_KEEP` | 64 | `V014n :918` | hand-set |
| `LS_LAMBDA` | 1.0 | `V014t :351` | hand-set ridge |
| `READ_MARGIN` | 0.05 | `V014q3 :1296` | hand-set, "derivation is owed" (docstring :1295) |
| `SUPERSEDE_BUDGET`, `REWRITE_BUDGET` | 8, 8 | `V010b :186`, `V010v :816` | hand-set |
| `S_T` | 0.1 | `learners_v091.py:25` | hand-set ("the magnitude trained organs reach") |
| `K_REPLAY`, `SILENCE` | 4, 16.0 | `learners_v092.py:26-27` | hand-set (K converged in D19) |
| `N_PROTO_MAX` | 32 | `learners_v091.py:129` | storage bound, hand-set |
| `rho_star(N)` | (1 + sqrt((N-1)^2+1)/N)/2 | `learners_v091.py:28` | derived (Lean `ConsistencyThreshold`, E06) |
| tail windows | `mem[-64:]`, `[-3:]` | V012d/V013d, V010v | hand-set |
| `_rec` cap | 256 | `V014s :250` | hand-set |
| Inert constants | `ALPHA_SPLIT` 0.05, `K_RECON` 2, `ALPHA_RECON` 0.01, `NEAR_THETA` 0.55, `CONFIRM` 1e9, `vigilance` 0.5, `max_resets` 8, `rho_T` 0, `proto_cap` 32, `use_proto` False, `read_policy` 'organ' | various | read by no live decision (section 7) |

## 5. Non-gradient interventions on the physics

"Gradient flow" means the Langevin drift of `H = sum V_k - 1/2 Re sum C conj(w) w + H_inh + H_T + H_drive` inside `langevin`. Anything else that changes `w`, `C`, `T` or `mu` is listed. "BETWEEN" means the parameter is fixed for the whole settle and changed only between settles; "DURING" means it acts inside the Euler loop.

| # | Intervention | Changes | Timing | Where |
|---|---|---|---|---|
| 1 | Amplitude clip: rescale `w` where `abs(w) > 6.0` | w | **DURING** (every Euler step; the only DURING intervention) | `v05/organism.py:148-151`, `organism_w1.py:113-116` |
| 2 | `mu_extra`: quench non-engaged registers (-4.0), quench all hidden units (-4.0), silence unobserved P units (-16.0) | mu (per unit) | BETWEEN (constant within a settle) | `learners_2s.py:106-111` (`engage`), `learners_v092.py:62`, many `q[hidden] -= quench` |
| 3 | Gated engagement: zero rows and columns of `C` of the non-engaged registers for the settle, restore afterwards | C (temporary copy) | BETWEEN (constant within a settle, restored in `finally`) | `learners_v011_dev.py:146-160`, write settles `learners_v012_dev.py:10-26` |
| 4 | Read gating: zero all hidden rows/cols of `C` and quench hidden units | C, mu | BETWEEN | `learners_v091.py:86-94` |
| 5 | Organ switch: `org.T = None` (or swapped for `T_rule`, or zeros) for a settle | T | BETWEEN | `learners_2s.py:36-44`, `learners_v091.py:211-218`, `learners_v092.py:50-72` |
| 6 | EP pair-moment write: `C += eta * contrast` on the engaged register's blocks, then `project` | C | BETWEEN | `learners_2s.py:62-76` |
| 7 | `project`: mask, Hermitian symmetrise, cap \|C\| at 6.0, zero diagonal | C | BETWEEN | `v05/organism.py:208-218` |
| 8 | Failure depression: `C_HL *= (1-rho) = 0.5` for the register's hidden-output blocks | C | BETWEEN | `w1/learners_w1.py:115-124` |
| 9 | `crm_key`: overwrite the register's hidden-P rows of `C` (and the Hermitian transpose) with a normalised running mean | C | BETWEEN | `learners_w1.py:83-96` |
| 10 | Zero the hidden-output blocks of a register: LRU recycle, release, free (merge), clear-outputs before a supersede | C | BETWEEN | `learners_2s.py:98-102`, `V014r._release :178-181`, `V010z._free_register :1082`, `V010j._clear_outputs :568` |
| 11 | Sleep replay write to `T`: `T += eta_T * dT`, row-wise soft-threshold by `kappa_T * mean abs`, cap at `t_cap` | T | BETWEEN (T fixed during each replay settle) | `v08/learners_v08.py:265-337`, `organism_w1.py:122` |
| 12 | Sleep acceptance rollback `org.T = T0` | T | BETWEEN | `learners_v08.py:332-334` (end of `_sleep_v08`), `V014t.sleep :386-387` |
| 13 | Ridge least-squares refit: `org.T` replaced wholesale, scaled so max \|T\| = 0.5 | T | BETWEEN (sleep) | `V014t._ls_T :364-370` |
| 14 | `T_rule` swapped into `org.T` for novel-cue reads and restored | T | BETWEEN | `learners_v091.py:208-218` |
| 15 | Body-drive measurement: hidden couplings cut, `org.T = zeros`, unobserved P silenced, then restored | C, T, mu | BETWEEN | `learners_v092.py:50-72` |
| 16 | Initial state for each settle: fresh random `init_state` (0.5 x complex Gaussian), or the free-phase final state for the nudged phases | w | initial condition, not an intervention in the flow | `v05/organism.py:221`, `learners_2s.py:66-69` |
| 17 | Common random numbers: the +nu and -nu nudged runs share a noise seed | noise | variance-reduction device in the digital integrator; no physical analogue | `learners_2s.py:65-69` |

Every change to `C`, `T` and `mu` other than the amplitude clip happens between settles.

## 6. Mechanisms

Card fields: **What/why**, **Where**, **When**, **State** (reads / writes), **Class** (with justification and physical counterpart), **Lean**, **Evidence**, **Constants**. Line numbers are in the file named in the nearest preceding path.

### 6.1 Body (physics and the switches that act on it)

#### B01 Stuart-Landau local potential (supercritical P and L, subcritical-bistable hidden) - SUBSTRATE
- **What/why:** every unit has `V(a) = -(mu/2)a^2 - (g/4)a^4 + (s/6)a^6`. P and L are supercritical (mu 1, g -1, s 0: always engaged, amplitude about 1). Hidden units are subcritical-bistable (mu -0.2, g +1, s +1: quiet unless driven), so a register that is not engaged can be quiet and is read and written weakly.
- **Where:** `v05/organism.py:116-123` (energy), `:102-113` (drift), `:89-99` (`mu_g_vectors`); in use through `organism_w1.fast_drift :66`, `langevin :85`.
- **When:** every settle.
- **State:** reads and writes `w`; parameters mu, g, s fixed per settle (mu shifted by B09).
- **Class:** SUBSTRATE, an energy term.
- **Lean:** StuartLandauReciprocalCLR 4 MATCH 1 PARTIAL (radial potential row), StuartLandauNoPotential 3 MATCH, StuartLandauEnergyRate 3 MATCH; Spine rows 0-1 MATCH, 2-3 PARTIAL, 4-5 NOT_IMPLEMENTED (`clr_eq_clrDrift`, `ampDrift_fixed_point`). Tests use small chains. E26 UNTESTED (factor two is the engine's convention).
- **Evidence:** SUPPORTED. The body of every registered run since v0.5; the subcritical window and the Landau form were never ablated (DM T).
- **Constants:** mu_io 1.0, g -1, mu_h -0.2, g_h 1.0, s6_h 1.0: hand-set (DM P/T).

#### B02 Hermitian pair couplings with module mask (couplings as memory) - SUBSTRATE
- **What/why:** complex Hermitian `C` in `H = -1/2 Re sum C_kj conj(w_k) w_j` holds all pairwise memory: sensory-hidden keys, hidden-output maps, intra-register bonds. Mask: no hidden-hidden bond across modules, no direct P-L bond (`direct_pl=False`); only P-H random projections (std 0.3) are non-zero at start.
- **Where:** `v05/organism.py:173-205` (`build_structure`), `:208-218` (`project`).
- **When:** every settle reads it; it changes only between settles (section 5).
- **State:** reads `C`; writers are L01, L02, L03, L05 and the zeroing events.
- **Class:** SUBSTRATE (the energy's coupling term).
- **Lean:** Cancellation 3 MATCH (energy sees only the Hermitian part); NonreciprocalFlow (no suite rows); E22.
- **Evidence:** VERIFIED. E22, registered v0.3 (lmw2-9ffaf12f): R2 5/5 in three Hermitian body families vs 2/5, 0/5, 3/5 for real K. Creditless at the claim ceiling; no later registered run ablates Hermitian C.
- **Constants:** init_ph 0.3, init_scale 0, entry_cap 6.0: hand-set.

#### B03 Between-register inhibition - SUBSTRATE
- **What/why:** `H_inh = lam sum_{m<m'} A_m A_m'`, `A_m = sum |w|^2` over module m; registers compete so one wins.
- **Where:** `v05/organism.py:116-123`; `organism_w1.fast_drift :66-74`.
- **When:** every settle. **State:** reads `w`.
- **Class:** SUBSTRATE (energy term).
- **Lean:** none found. DM: "inhibition lambda from winner-take-all stability" (T).
- **Evidence:** UNTESTED. `lam = 1.0` is never ablated in the records I read.
- **Constants:** lam 1.0, hand-set.

#### B04 Triadic binding organ T - SUBSTRATE
- **What/why:** `H_T = -Re sum_{i in L} sum_{j<k in P} T_ijk conj(w_i) w_j w_k`. At a locked optimum the output phase is the sum of two input phases, which no pairwise bond can do. T is the "dense organ" or slow store; `T_rule` (L09) is a second array of the same shape.
- **Where:** `organism_w1.py:56-63` (`triad_drift`), `:85-119`; shape (16, 120), scope "all".
- **When:** every settle unless switched off (B12). **State:** reads `w`, `org.T`; written by L06, L07, L08 and the rollbacks.
- **Class:** SUBSTRATE (energy term; T is a learned parameter).
- **Lean:** `GaugeRooting.no_substrate_bond_phasor_product` (no suite rows); E23.
- **Evidence:** SUPPORTED (E23). Registered W1: G1 held-out 0.839 with the organ vs 0.326 without, 5/5 seeds; the motivating G2 stayed at chance until the consistency organ. The frame choice is "declared, not derived" (`organism_w1.py:11-17`).
- **Constants:** t_cap 0.5, t_scope "all".

#### B05 EAR cue clamp on P, x16 - SUBSTRATE
- **What/why:** observed P sites are driven by `clamp * exp(i cue)`; unobserved sites are free. The x16 stiffness keeps T's back-action from pulling the sensory phases off the cue.
- **Where:** `organism_w1.py:100-102`; multiplier `gate_v09.py:26,66`.
- **When:** every cued settle. **State:** reads cue and mask.
- **Class:** SUBSTRATE (`H_drive`, a Zeeman term).
- **Lean:** Zeeman 1 MATCH 2 PARTIAL; SpineDrive 1 MATCH 1 PARTIAL; ReciprocalBackAction 3 MATCH 1 NOT_TESTABLE. E19 NO_MEASURED_EFFECT (clamp vs omega-tilt CHANNELS-EQUIVALENT); E20 SUPPORTED; E21 NEGATIVE for the quantitative rules.
- **Evidence:** SUPPORTED. D10: x16 vs x1 G2 0.24 to 0.50, A24 0.41 to 0.57; D11b x4 loses; D13 dissection. Registered v0.9 body effect confounded with sensory amplitude (Decision `e0a2673d`: "No reciprocity claim"). The x16 was found empirically; the Lean explains it afterwards.
- **Constants:** 96 (6 x 16).

#### B06 EP nudge on L - SUBSTRATE
- **What/why:** in write and replay settles a drive `(nu/16) exp(i target)` on L pulls the outputs toward (+nu) or away from (-nu) the taken action's code; the difference of the two runs' moments is the EP gradient estimate.
- **Where:** `organism_w1.py:103-104`.
- **When:** only in L01, L06, L11 and `body_drive`. **State:** reads the target code.
- **Class:** SUBSTRATE (`H_drive` on L).
- **Lean:** FiniteTempEP 6 MATCH 1 PARTIAL; SpineEP 1 MATCH 1 PARTIAL; NullBroadcast 2 MATCH; LangevinEstimatorRefinement 1 MATCH 2 PARTIAL 1 NOT_TESTABLE. Correspondence gap: the EP estimator under-reports the gradient by about 13 % (B = 4 sampling sd 14-17 %).
- **Evidence:** SUPPORTED as the learning rule of all registered runs; E25 NO_MEASURED_EFFECT for the sign convention and the finite-nudge bias; D15b: a direct Hebbian write (0.863) beat EP-gated (0.833) for the rule organ.
- **Constants:** nu 1.0 hand-set (DM P).

#### B07 Euler-Maruyama settle with thermal noise - SUBSTRATE
- **What/why:** overdamped Wirtinger gradient flow plus `sqrt(2 T dt)` complex noise; the stationary law is Gibbs, which keeps EP legal.
- **Where:** `organism_w1.py:85-119`, `v05/organism.py:126-154`.
- **When:** every settle: 800 steps (reads), 856 (wake and write; `STEPS`). **State:** writes `w`.
- **Class:** SUBSTRATE.
- **Lean:** Spine and StuartLandau rows above; a factor-2 slip turns Spine rows 0-3 to MISMATCH in the mutation probe. The Gibbs claim is checked numerically in `smoke_physics.py` (E26).
- **Evidence:** UNTESTED as a factor (T hand-set; D8: longer settles hurt G2 0.31 to 0.19).
- **Constants:** dt 0.01, T 0.05, steps 800/856.

#### B08 Amplitude clip - SCAFFOLD
- **What/why:** any unit with `abs(w) > 6` is rescaled to 6; a numerical guard documented as never binding.
- **Where:** `organism_w1.py:113-116`, `v05/organism.py:148-151`.
- **When:** every Euler step (DURING the settle). **State:** writes `w`.
- **Class:** SCAFFOLD (a hard wall outside the energy).
- **Lean:** none.
- **Evidence:** UNTESTED for this candidate. `v09/DESIGN.md:574-585` measured no unit at the guard for EP-trained organs at x16 (max |w_P| 4.94). The implant runs C2-C6, which set max |T| to the cap 0.5, did reach it (5.97) and "left the physics". L08 sets max |T| = 0.5; whether that reaches the guard is not measured in the records I read (open question 6).
- **Constants:** amp_max 6.0 (DM G).

#### B09 Per-unit excitability offset `mu_extra` (engage, quench, silence) - BROADCAST
- **What/why:** a vector added to mu for one settle. Engaging one register means quenching every other register by 4.0 (hidden mu -0.2 becomes -4.2); organ-only settles quench all hidden units; `body_drive` silences unobserved P sites by 16.
- **Where:** `two_system/learners_2s.py:106-111` (`engage`, overridden by `V012a.engage`), `v05/organism.py:132-133`, `organism_w1.py:91-92`.
- **When:** every wake, read, write and sleep settle. **State:** reads the addressed register id; writes a mu offset for the settle.
- **Class:** BROADCAST: one scalar per module, the kind of per-module excitability bias a neuromodulator could set.
- **Lean:** none for the quench itself.
- **Evidence:** SUPPORTED. Segregated registers with gating are E17 VERIFIED; quench alone leaked (D59d), hence B10.
- **Constants:** quench 4.0 (DM P), SILENCE 16.

#### B10 Gated engagement for wake and read settles - BROADCAST
- **What/why:** the engage field also names the units of every other register; the settle runs with their rows and columns of `C` zeroed (shunting inhibition). A quenched oscillator still relays drive linearly and a heavily rewritten register leaked its answer into the read of a similar cue (D59d).
- **Where:** `learners_v011_dev.py:141-180` (`GatedMu`, `_gated`, `V011d.engage`), installed on `learners_v010_dev.langevin` and `learners_w1.langevin` (:164-165).
- **When:** every engaged settle in `V010.episode`, `_register_says`, `_all_say`, authority and familiar reads. **State:** reads the engage field; writes a temporary copy of `org.C`, restored in `finally`.
- **Class:** BROADCAST as intended: one gate line per register. In code it is an exact zeroing of coupling rows and columns, an idealised infinite shunt (a coupling-block edit).
- **Lean:** none. EDGES section 7: RetentionPlasticity covers write sharing only; read gating was needed twice (v0.5, v0.11) with no theorem.
- **Evidence:** SUPPORTED. D60 dev, V011c to V011d (one change): R4 14/16 to 16/16, per-cue R5 10/16 to 16/16 on dev 101-116; the v0.11 Decision lists "gated writes" among tokens not credited. It does not apply to settles that use the raw `langevin`: the `_EncodeKeys` re-settle, `slow_accuracy`, `_organ_answers`, noreg episodes, sleep (open question 4).
- **Constants:** none.

#### B11 Gated engagement for EP write settles - BROADCAST
- **What/why:** the same disconnection during the free and nudged settles of an EP write (v0.11 Review P2-3).
- **Where:** `learners_v012_dev.py:10-40` (`_gated_writes`, `V012a.engage` sets `gate_writes`); installed on `learners_2s.langevin` (:29).
- **When:** every L01 write. **State:** as B10.
- **Class:** BROADCAST (as B10).
- **Lean:** none.
- **Evidence:** NO_MEASURED_EFFECT. v0.12 Decision `49644a30`: "Write gating, leak, r3i, maintenance-off: no effect". The registered `v013-no-write-gating` arm exists (`gate_v013.py`); I found no result for it.
- **Constants:** none.

#### B12 Organ switch (`organ_off`, `T_rule` swap) - BROADCAST
- **What/why:** a per-retrieval control line that removes T from a settle so a register alone answers (familiar cues, exploration, verification), and that swaps `T_rule` in for novel-cue reads.
- **Where:** `learners_2s.py:36-44`; swaps at `learners_v091.py:208-218`, `learners_v092.py:50-72`.
- **When:** most wake settles for familiar cues, all verifications, reads. **State:** temporarily sets `org.T`.
- **Class:** BROADCAST (one gate line for the organ; the learners_2s docstring calls it "a per-retrieval control line").
- **Lean:** none.
- **Evidence:** SUPPORTED. v0.7 arbitration design; registered v0.8 A-after-B 0.858 (segregated two-system) vs 0.251 (shared carrier) (E17).
- **Constants:** none.

#### B13 Mouth decode and mouth scores - SCAFFOLD
- **What/why:** `score_c = abs(mean_k exp(i(theta_Lk - code_ck)))`, global-phase invariant; the answer is the argmax over 4 codes. Wake takes the majority over B = 4 settles; the base read takes one settle; authority, familiar and q3 reads take the mean score over B = 4.
- **Where:** `v05/organism.py:157-161`, `learners_v08._mouth_scores :168`.
- **When:** every answer. **State:** reads `w_L`.
- **Class:** SCAFFOLD: digital argmax over stored codes (I/O, which the substrate vision allows).
- **Lean:** none.
- **Evidence:** SUPPORTED (I/O of all runs).
- **Constants:** none.

#### B14 Coupling projection (`project`, `project_T`) - SCAFFOLD
- **What/why:** after an EP write or key carve: mask, Hermitian symmetrise, cap |C| at 6.0, zero the diagonal. `project_T` caps |T| at 0.5.
- **Where:** `v05/organism.py:208-218`, `organism_w1.py:122-127`.
- **When:** after L01, L03, L06/L07/L08 (not after L02, L05 or the zeroing events). **State:** writes `C`, `T`.
- **Class:** SCAFFOLD: projection onto the legal set; the symmetrisation is what lets the energy see `C`.
- **Lean:** Cancellation 3 MATCH covers the Hermitian part.
- **Evidence:** UNTESTED (structural).
- **Constants:** entry_cap 6.0, t_cap 0.5.

### 6.2 Learning writes

#### L01 EP pair-moment contrast write on the engaged register - SUBSTRATE
- **What/why:** on a rewarded presentation of a register that is not yet committed, the register's bonds (hidden-P, hidden-L, hidden-hidden inside it) move by `eta * (M(+nu) - M(-nu)) / (2 nu)`, where `M = E[w conj(w)]` over 64 samples after 600 burn-in steps. The reward only decides whether a symmetric contrast is applied.
- **Where:** `learners_2s.py:62-76` (`TwoSystemEP.write`, reached through `V010j.write :572`).
- **When:** wake, streak 1-5 of an uncommitted register; also inside L10 loops and L11.
- **State:** reads `free`, cue, mask, target code, engage field; writes `C` (then B14).
- **Class:** SUBSTRATE for the update rule (EP: a local contrast of measured moments; ledger "S + B"). The moment arithmetic, seed sharing and projection are digital.
- **Lean:** FiniteTempEP, SpineEP, NullBroadcast rows (B06); ContinualAssociationControls rows 0, 1, 3 MATCH.
- **Evidence:** SUPPORTED. Learner of every registered run from v0.7; no registered ablation of EP against another write rule.
- **Constants:** eta 0.05, nu 1.0, B 4, 600/64/4: hand-set.

#### L02 Failure depression of hidden-output bonds - BROADCAST
- **What/why:** on a failure the register's hidden<->L blocks are multiplied by `1 - rho = 0.5`. An "away" nudge was rejected because the mouth is global-phase invariant and a sign-flipped contrast rotates the code instead of removing it.
- **Where:** `w1/learners_w1.py:115-124` (`depress`; the T branch is off).
- **When:** wake, failure of an uncommitted register, and at a reopen. **State:** writes `C_HL`, `C_LH`.
- **Class:** BROADCAST: a failure scalar gating a local multiplicative bond decay. Implemented as a block edit.
- **Lean:** RewardGatedSuccessorCredit row 0 MISMATCH by design (the Lean credit model has no failure branch; suggested Lean: a monotone contraction of |K_HL|); NullBroadcast 2 MATCH.
- **Evidence:** SUPPORTED, dev only. Dev pilot (seed 101, `w1/artifacts/dev_w1/README.md`, cited in `learners_w1.py:11-21`): the away nudge gave training success 0.02-0.20.
- **Constants:** rho 0.5.

#### L03 Register key carving `crm_key` - SCAFFOLD
- **What/why:** a register's key is a normalised running mean of the free-state moment `E[w_h conj(w_P)]`; each row is rescaled to norm `4 * init_ph = 1.2` and written to `C[units, P]` and its Hermitian conjugate. Keys are what C01 reads.
- **Where:** `learners_w1.py:83-96`, entered through `_EncodeKeys.crm_key :754`.
- **When:** wake, every presentation routed to a not-committed register (failures included); key inheritance (V010w) and reliable rewrite (V010v).
- **State:** reads `free`, `n_acc`; writes `C` rows, `n_acc`.
- **Class:** SCAFFOLD: a running mean with an explicit count and renormalisation, written by overwriting coupling rows. Physical counterpart: Hebbian P-H plasticity at rate `1/(n+1)` with norm homeostasis.
- **Lean:** none for the update. E13: orthogonalised keys were NEGATIVE, plain keys kept.
- **Evidence:** SUPPORTED.
- **Constants:** target norm 1.2, `n_acc` counter.

#### L04 Encoding-mode keys (D101) - BROADCAST
- **What/why:** if this episode's accepted settle had the organ proposing, the key is carved from a second settle with the organ off, because a confident T pulls the sensory phases off the cue so the key would store T's completion and never match the cue again.
- **Where:** `learners_v014_dev.py:736-765` (`_EncodeKeys`).
- **When:** wake, a novel presentation whose organ proposal was accepted (`proposed` rose during the episode).
- **State:** reads `proposed`; one extra settle through the raw `_langevin`, so quench only, no disconnection.
- **Class:** BROADCAST: the organ switch (B12) applied during encoding.
- **Lean:** ReciprocalBackAction explains the direction of the back-action.
- **Evidence:** NO_MEASURED_EFFECT on the mean. D101 A24 V014z vs V014y: mean 0.756 vs 0.743, worst seed 0.699 vs 0.577; the one-factor V014uk ran on seed 101 only (0.756 vs 0.768).
- **Constants:** none.

#### L05 Clear outputs before a supersede or grant - SCAFFOLD
- **What/why:** the register's hidden-output blocks are zeroed so the new answer replaces rather than blends with the old one (D35l: without it a forced register answered the new action on 33-54 % of noisy presentations).
- **Where:** `V010j._clear_outputs :568`, `V010j.write :572`, flag `_clear_next` set in `V010j.episode :577`; `V010t._surprise_grant :762` calls it directly.
- **When:** wake, first write of a supersede or grant. **State:** writes `C_HL`, `C_LH = 0`.
- **Class:** SCAFFOLD: a block zero. Physical counterpart: full depression.
- **Lean:** none.
- **Evidence:** SUPPORTED (dev, D35l).
- **Constants:** none.

#### L06 EP triple-moment replay write to T (sleep) - SUBSTRATE
- **What/why:** 288 replay episodes per sleep; each draws a bucket (one per register id, one per consolidated memory, one for no-register entries) uniformly and an entry from it, settles it with all hidden units quenched and the organ on, then applies `T += eta_T * (X(+nu) - X(-nu)) / (2 nu)` with `X = E[w_i conj(w_j) conj(w_k)]`.
- **Where:** `v08/learners_v08.py:265-337` (`_sleep_v08`, called from `TwoSystemV092.sleep :127`); entered through `V014s.sleep :280`.
- **When:** sleep.
- **State:** reads archive plus extras (committed registers' `own_raw`, consolidated exemplars); writes `org.T`, `sleep_log`, rng.
- **Class:** SUBSTRATE for the contrast (EP on T). Item selection is digital (S02).
- **Lean:** FiniteTempEP, SpineEP rows. The Lean certifies no write path for the slow organ (E26 note, `two_system/PRIOR_ART.md:46`).
- **Evidence:** SUPPORTED. v0.9 CONSOLIDATION_EFFICACY_G1 5/5 "relative only" (random replay is not an independent control); D88 committed-register replay A24 +0.048 mean. In this class an accepted L08 refit overwrites the result (open question 5).
- **Constants:** s_replay 288, eta_T 0.004, B 4.

#### L07 Row soft-threshold and T cap - SCAFFOLD
- **What/why:** after each replay update every row of T (one output unit) is soft-thresholded by `kappa_T * mean|T_row|`, an L1 proximal step (heterosynaptic depression), then capped at 0.5.
- **Where:** `learners_v08.py` inside `_sleep_v08`; `organism_w1.project_T :122`.
- **When:** each replay step. **State:** writes `org.T`.
- **Class:** SCAFFOLD: digital proximal step with a hand-set size. Physical counterpart: heterosynaptic depression.
- **Lean:** ConsistencyThreshold replaced this for the rule organ (E06); none for the dense replay.
- **Evidence:** UNTESTED here. In the rule organ the hand-set family is knife-edge (lambda 2 gives 0.625, 5 gives 0.292; E06).
- **Constants:** kappa_T 0.04, t_cap 0.5.

#### L08 Ridge least-squares T refit with acceptance - SCAFFOLD
- **What/why:** after the EP sleep, `T = (X^H X + lambda I)^-1 X^H Y` over all stored exemplars (archive, committed registers' recent presentations, consolidated exemplars), `X` the products of observed sensory phasor pairs (120 features), `Y` the target action phasor; then `T` is rescaled so max |T| = 0.5. Kept iff `slow_accuracy` does not fall (S03). Its docstring calls it "a DIGITAL consolidation scaffold (the EP replay's converged target)".
- **Where:** `V014t._ls_items :353`, `_ls_T :364`, `sleep :372-389`. `V014v._ls_T` is not in the MRO.
- **When:** sleep, after L06. **State:** reads archive, `own_raw`, `consol`; writes `org.T` (whole), `ls_log`.
- **Class:** SCAFFOLD: a linear solve; no local physical rule.
- **Lean:** none.
- **Evidence:** NO_MEASURED_EFFECT. D90 V014t vs V014s A24 mean 0.6325 vs 0.6313 (seeds 101-104). In D113 q3k capacity the refit was accepted 5/6, 5/6, 6/6, 4/6 times.
- **Constants:** LS_LAMBDA 1.0, scale to t_cap.

#### L09 Rule organ `T_rule` (body-drive replay plus coherence-gated closed form) - SCAFFOLD
- **What/why:** a second triad array, the generalizer. Each coarse prototype is replayed through the body K = 4 times (sensory clamped to its circular-mean phase on observed sites, unobserved P silenced, organ off, hidden units cut), the EP triple-moment contrast is the drive, and the coupling keeps the rectified margin of the reliability-weighted phase coherence above `rho*(N_eff)`.
- **Where:** `learners_v092.py:30-72` (`site_reliability`, `cgp_organ`, `body_drive`), `sleep :127-146`; `learners_v091.rho_star :28`. Held in `self.T_rule`; read only by `TwoSystemV091.respond`.
- **When:** sleep. **State:** reads `P_ph`, `P_cnt`, `P_act`, `C`, `T`; writes `T_rule`, `diag`.
- **Class:** SCAFFOLD for the closed form and the reliability weights. The drives are SUBSTRATE measurements (Decision `3673ac70` P2-4: "only the DRIVES are physical, the plasticity step is a digital closed form").
- **Lean:** ConsistencyThreshold 3 MATCH 1 PARTIAL; CoherenceGatedPlasticity 3 MATCH 1 NOT_IMPLEMENTED. E06 SUPPORTED; E07 NO_MEASURED_EFFECT; E08 NEGATIVE (noise-corrected threshold).
- **Evidence:** VERIFIED at organ level. Registered v0.9.1 (`d1524249`) RULE_ORGAN_EFFECT_G2 4/5 credited; v0.9.2 (`3673ac70`) 5/5, +0.41 credited. The threshold-versus-hand-set contrast was not isolated; the digital twin-rule matches within 0.007 per seed.
- **Constants:** S_T 0.1, K_REPLAY 4, SILENCE 16, rho* (derived), N_PROTO_MAX 32.

#### L10 Write-until-verified and reliable-rewrite loops - SCAFFOLD
- **What/why:** after a supersede, recall error or grant, the register is rewritten (L01, then key refresh) until its own settles decode the target: a majority of B settles on the cue and on the stimulus prototype's pattern (V010b/V010e), or unanimity on the cue and up to 3 remembered presentations of the same fine identity (V010v/V010w). Each loop has a budget.
- **Where:** `V010b.episode :194-210`, `V010e._register_says :395`, `V010v._all_say :819`, `_evidence :826`, `_reliable_rewrite :839`, `V010w._reliable_rewrite :919`, `V010w._authority_episode :927`.
- **When:** wake, after grant events. **State:** reads settle outputs; writes `C` (through L01, L03), counters.
- **Class:** SCAFFOLD: closed-loop control with a digital check and counters. Physical counterpart (ledger): plasticity held on until output lock strength crosses a bound.
- **Lean:** EvidenceGatedRevision row 7 MATCH (`unanimous_pass`, `unreliable_pass_le`); E04 SUPPORTED.
- **Evidence:** SUPPORTED. D42 R5 core 5/8 to 6/8; D45 8/8; no registered ablation.
- **Constants:** SUPERSEDE_BUDGET 8, REWRITE_BUDGET 8, B 4, 3 remembered presentations.

#### L11 Consequence-clamp write (`observe`, R6 phase A') - SUBSTRATE
- **What/why:** the revealed consequence pattern is clamped on L as the EP target, once, on the register chosen by the old quench-and-resettle search.
- **Where:** `TwoSystemEP.observe :185` -> `RewardSegEP.observe` (`learners_w1.py:186-198`, `search :98`), `crm_key`, `self.write`.
- **When:** only in the chain suite's phase A'. **State:** writes `C`.
- **Class:** SUBSTRATE for the write; the address search is SCAFFOLD (I10).
- **Lean:** none.
- **Evidence:** SUPPORTED. R6 chain 0.948-1.0 in v0.13 (credited, narrowed).
- **Constants:** vigilance 0.5, max_resets 8 (used only here).

### 6.3 Controller, wake

#### C01 Key-match statistic and nearest-key addressing - SCAFFOLD
- **What/why:** `key_match` is the mean over the register's two hidden units of `|K_k . u| / (|K_k| |u|)`, `K = C[units, P]`, `u` the observed unit phasors. The carved register with the largest match is the address if the match is at least `theta_new`: "familiar". Otherwise the presentation is novel.
- **Where:** `TwoSystemV08.key_match :54` -> `RewardSegEP.key_match :78-81` (`use_proto` False); `TwoSystemEP.address :84-104`.
- **When:** each episode (address, about 10 peeks, gate calls) and each read (loops over carved registers).
- **State:** reads `C`, `carved`; writes `_last_match`, `_matches`.
- **Class:** SCAFFOLD: a digital cosine over stored key rows plus argmax and threshold. Physical counterpart: SpineFamiliarity proves the (weighted) match statistic equals minus the minimal coupling energy of one free register oscillator coupled through its key (resonance or lock strength); "the organism computes the statistic digitally from the learned key". The code normalises by `|K|`, `|u|` and averages over the register's two units, which the Lean does not state.
- **Lean:** SpineFamiliarity rows 0-2 MATCH, row 3 NOT_IMPLEMENTED (spawn energy).
- **Evidence:** SUPPORTED. L1 law matches measurements within 0.01-0.06 (E09). Gram-law near-copy misroute at rho 0.8: key match 0.80 above `theta_new` (correspondence section 3).
- **Constants:** theta_new 0.5 hand-set.

#### C02 Register state and free-register allocation - SCAFFOLD
- **What/why:** arrays `carved`, `committed`, `streak`, `n_acc`, `last_use`; the 32 hidden units are split into 16 registers of two; a novel cue takes `free[0]`.
- **Where:** `learners_w1.py:64-72`; `learners_2s.py:84-104`; `V010z._free_register :1075`.
- **When:** every episode. **State:** reads and writes the arrays.
- **Class:** SCAFFOLD: discrete flags. Physical counterpart: basin depth (ledger: "commit = basin deepening").
- **Lean:** AddressedBank 1 PARTIAL.
- **Evidence:** SUPPORTED. E16: more registers made A12/A24 worse (0.707 to 0.469).
- **Constants:** 16 registers (DM C).

#### C03 LRU recycle of an uncommitted register - SCAFFOLD
- **What/why:** with no free register, no gate result and a stale uncommitted register, the least recently used uncommitted register is reset (carved False, streak 0, `n_acc` 0) and its output blocks zeroed.
- **Where:** `learners_2s.py:93-104`.
- **When:** wake, novel presentation, bank full. **State:** writes flags, `C_HL`, `C_LH`.
- **Class:** SCAFFOLD.
- **Lean:** CyclicLRUThrash 1 MATCH (LRU on a cyclic set larger than the bank gets zero hits).
- **Evidence:** SUPPORTED as a known thrash. D88 recycles 805-875 per A24 run; D113 q3k capacity recycles 297-518. E15 NO_MEASURED_EFFECT for blocking it.
- **Constants:** none.

#### C04 Novel/familiar arbitration at wake - SCAFFOLD
- **What/why:** a familiar cue is answered by its register with the organ off. A novel cue gets the slow organ's proposal (register engaged, T on); if the mean maximum code score is below `tau_conf` the settle is repeated with the organ off ("explore").
- **Where:** `V010.episode :56-69`.
- **When:** wake. **State:** writes `proposed`, `explored`.
- **Class:** SCAFFOLD: a threshold on a digital score; the switch itself is B12.
- **Lean:** none.
- **Evidence:** SUPPORTED. Dev probe 4 (`two_system/DESIGN.md:98,177`): organ confidence median 0.96 on trained cues, 0.72-0.74 on novel random cues. The registered v0.7 `v07-no-arbitration` arm: result not read.
- **Constants:** tau_conf 0.85 (DM T).

#### C05 Action selection and elimination of failed actions - SCAFFOLD
- **What/why:** majority of the B = 4 decoded settles, except that a register in `revising[w]` excludes actions that already failed for it, and a register in formation excludes actions that failed since its last success (`tried`), restarting when all four have failed.
- **Where:** `V010.episode :70-80`; `V010z3 :1176-1198`.
- **When:** wake. **State:** writes `tried`, `revising`, `eliminations`.
- **Class:** SCAFFOLD: sets of excluded actions.
- **Lean:** none (canon REVISION_2026-07-22).
- **Evidence:** NO_MEASURED_EFFECT for the formation elimination: v0.11 registered ablation, removing it gave retention +0.032 and B change at most 0.008, "not credited". The revising-mode elimination belongs to R5 (SUPPORTED).
- **Constants:** none.

#### C06 Commit streak and write permission - SCAFFOLD
- **What/why:** an uncommitted register commits after 6 consecutive rewards; a failure resets the streak and depresses (L02). Writes happen only on streak 1-5 (none on the committing success). A committed register's write gate is closed on success and reopens only through C10.
- **Where:** `V010.episode :84-106`.
- **When:** wake. **State:** writes `committed`, `streak`.
- **Class:** SCAFFOLD: a counter and flag logic. Physical counterpart: basin deepening.
- **Lean:** ContinualAssociationControls rows 0, 1, 3 MATCH (`matched_success_no_permission`, `mismatch_opens`, population bound), row 2 PARTIAL.
- **Evidence:** SUPPORTED.
- **Constants:** commit_streak 6 (DM P: L1 law gives 8-16).

#### C07 Archive (FIFO 128) - SCAFFOLD
- **What/why:** a list of `(cue, mask, action, register)` for rewarded presentations of uncommitted registers and of no-register answers; feeds replay, LS and the acceptance fallback. Committed-register successes are not archived.
- **Where:** `TwoSystemEP._archive :180`; appended in `V010.episode :51,92,99` and the noreg episode.
- **When:** wake. **State:** writes `archive`.
- **Class:** SCAFFOLD: a stored list of past presentations (ledger: "the register keys themselves + generative replay", blocked).
- **Lean:** none.
- **Evidence:** SUPPORTED. Distractor experience flushes it (D69; v0.12 Review P2-2); ARCHIVE_DISCONNECTED credited by construction.
- **Constants:** n_arch 128 (DM T).

#### C08 Prototype tables and per-memory records - SCAFFOLD
- **What/why:** coarse prototypes (join a same-action prototype at match >= THETA_STAR 0.359, at most 32, replace the oldest one-member prototype, else drop) with per-site phasor sums and counts feed familiarity and `T_rule`. A fine identity table (join at the size-aware `theta_join(n)`, unbounded) feeds `_best_identity` and `_evidence`. Per register: `own_list` (up to 32 unit presentations answered with the remembered action), `run_list` (up to 8 failing presentations with their clock), `own_raw` (up to 8 raw `(cue, mask, action)`), `mem_action`, `auth_action`.
- **Where:** `V012d._proto_update :207`, `_coarse_update :183`; `V010h._id_update :466`; `V012c.episode :139`; `V013a.episode :28`.
- **When:** wake: prototypes on every rewarded presentation, records on routed committed presentations. **State:** reads and writes these lists.
- **Class:** SCAFFOLD: stored lists and exact statistics. Physical counterpart: the register keys themselves (ledger, blocked on recall precision).
- **Lean:** PrototypeCentroidLaw 4 MATCH 4 PARTIAL (`S_law_eq` in the equicorrelated model); E09.
- **Evidence:** SUPPORTED. Prototype hygiene (confirmed-only, K_MIN) NO_MEASURED_EFFECT: v0.12 PROTO_HYGIENE +0.020 FAIL.
- **Constants:** THETA_STAR, N_PROTO_MAX 32, OWN_KEEP 32, PROT_KEEP 8, run window 8.

#### C09 Familiarity `theta_fam` over coherent prototypes - SCAFFOLD
- **What/why:** a presentation is familiar if its largest overlap with a coherent confirmed prototype is at least `theta_fam = (median member match + max cross-action prototype overlap) / 2`. Coherent means at least 2 members whose mean leave-one-out match reaches `theta_join(n)`.
- **Where:** `learners_v013_dev.py:119-146` (`_coherent`, `_coherent_units`), bound by `V013d._absorb :152`, `_id_unit :155`.
- **When:** recomputed at sleep and after retirements; read by every read and by `_best_identity`.
- **State:** writes `P_unit`, `theta_fam`.
- **Class:** SCAFFOLD. Physical counterpart (ledger): resonance of a clamped cue on stored keys; SpineFamiliarity gives the statistic.
- **Lean:** PrototypeCentroidLaw; OrganismStatisticalTests row 3 MATCH (`chance_pair_coheres_le`).
- **Evidence:** NO_MEASURED_EFFECT. E11: registered COHERENT_FAMILIARITY +0.013, 4/5, FAILED. The fixed-`theta_join` alternative was NEGATIVE (E10). In-sample bias: 70 % of fresh presentations of a 6-member prototype are called familiar (correspondence section 3).
- **Constants:** K_MIN 2, `theta_join(n)`.

#### C10 Evidence gate: leaky reset-CUSUM reopen - SCAFFOLD
- **What/why:** a committed register reopens only on sequential evidence. A routed presentation with match at least `max(theta_new, theta_join(n_acc))` that fails with the remembered action adds `ln(1/eps)` to `S_w`; a success resets `S_w` to 0. At `S_w >= ln(1/0.01) = 4.605` and a confirmed identity (C13) the register reopens. `eps = (fails + 1) / (trials + commit_streak + 2)`, frozen at the start of each run, floored at `alpha^(1/2) = 0.1` (so at least 2 failures); `S_w` decays between routed presentations with time constant `6.13 x EMA interval`.
- **Where:** `V010s._reopen_decision :695-707`, `episode :657`; `V011a :29-64`; the live frozen-eps estimator is `V011c._run_eps :125` (`V010z4._run_eps :1213` is shadowed and never runs).
- **When:** wake, each failure of a routed committed register; also from authority episodes (C15).
- **State:** reads and writes `cus`, `c_trials`, `c_fails`, `eps_run`, `iv`, `cus_t`.
- **Class:** SCAFFOLD: a per-memory digital integrator. Physical counterpart: a leaky integrator of mismatch; reopening as escape over a barrier `dE ~ kT ln(1/alpha)` (ledger hypothesis; `barrier_gate_correspondence` is NOT_IMPLEMENTED).
- **Lean:** EvidenceGatedRevision 6 MATCH 1 PARTIAL 1 NOT_IMPL; EvidenceGatedScaling 3 MATCH 2 PARTIAL; OrganismEvidenceGate 4 MATCH 4 PARTIAL. Gaps (correspondence section 3): eps-hat above 1/2 never reopens under regular spacing; per-memory alpha breaks the family-wise budget (about 4.4 false reopens per run for 16 memories x 1600 windows); tau uses the mean interval, the theorem needs the maximum; failures are bursty.
- **Evidence:** VERIFIED (E01). Registered alpha = 1 ablation: v0.10 G2 +0.119 and retention +0.175 (credited), v0.12 +0.171 (credited); v0.11 +0.054 and v0.13 +0.076 met, not credited; 17/20 paired seeds positive. Leak and floor (E03) and frozen eps (E02) SUPPORTED, not isolated.
- **Constants:** ALPHA 0.01 (convention), K_MIN 2, C_TAU 6.130 (derived), EMA 0.8/0.2.

#### C11 Other-action success evidence and surprise grant - SCAFFOLD
- **What/why:** a reward for an action other than the committed register's remembered one is decisive evidence (deterministic reward): it adds `ln(1/eps)` to `S_w` with the run's frozen eps. At threshold and a confirmed identity the register is superseded to the rewarded action at once: clear outputs (L05), verified rewrite (L10), authority, retirement (C17), identity bind.
- **Where:** `V010z4.episode :1227-1260`; `V010t._surprise_grant :757-774`.
- **When:** wake, a rewarded presentation of a committed register with `a != t`.
- **State:** writes `cus`, `eps_run`, authority, `mem_action`, archive, prototypes, `C`.
- **Class:** SCAFFOLD.
- **Lean:** OrganismEvidenceGate row 6 PARTIAL (`stable_no_other_reward`). Correspondence gap: this path uses the pre-v0.11 prior `(f + 1)/(t + 2)`, up to 3x weaker than a failure.
- **Evidence:** SUPPORTED. E02: seed 110 R5 new rule 0.0 to 0.958 (the only seed on this path); fix motivated by that seed.
- **Constants:** ALPHA 0.01.

#### C12 Identity-level surprise CUSUM - SCAFFOLD
- **What/why:** per fine identity X a statistic counts contradicting rewards; a reward for an action different from X's adds `ln(1/eps_X)`; at threshold the current uncommitted register gets the surprise grant, then reliable rewrite, identity update and bind.
- **Where:** `V010x.episode :987-1015`; eps from `V011a._id_eps :60`, which calls `V010z4._id_eps :1220` (frozen per run) and floors it.
- **When:** wake, rewarded presentations. **State:** writes `id_cus`, `id_tr`, `id_fail`, `id_done`.
- **Class:** SCAFFOLD.
- **Lean:** as C10.
- **Evidence:** SUPPORTED, dev. D44: G2 0.898 with 0 reopens, surprises, retirements in stable G2; retention 8/8.
- **Constants:** ALPHA 0.01, `len(I_mem) >= commit_streak`.

#### C13 Two-class permutation identity test with alpha-spent schedule - SCAFFOLD
- **What/why:** when C10 crosses its threshold, compare the memory's own recent presentations O (up to 32) with the failing presentations F: `D = (c_OO + c_FF)/2 - c_OF` on mean pairwise `|<u, v>|`, permutation p over 199 relabelings. If `p <= alpha_k` the failures are a different stimulus (protect, split, clear the run). Otherwise below `K_REV = 6` the reopen is deferred; at `k >= 6` one look at 0.044 decides split or revise. A memory with fewer than 3 own presentations is not tested (revise at once).
- **Where:** `learners_v014_dev.py:28-43` (`two_class_p`), `V014h._confirm_change :795-817`, `V014a._fails :50`.
- **When:** wake, only when `S_w` is at threshold. **State:** reads `own_list`, `run_list`, clock; rng seeded `[clock, w, 102]`; writes `splits`, `sep_checks`, authority, `cus`, `run_list`, `misroute_defers`.
- **Class:** SCAFFOLD: stored lists and a permutation test over them.
- **Lean:** `PermutationTest.perm_pvalue_le_alpha`, `alpha_spending_le`, `organism_split_schedule_le` (not in the suite). D100 MATCH in 15/15 cells (worst +1.33 SE; a strict-tie control exceeds alpha). OrganismStatisticalTests row 2 PARTIAL for the replaced one-sided test. CODE-READ: for mature memories the eps floor lets the first look happen at k = 2, so up to four early looks (k = 2..5, 4 x 0.002) plus 0.044 spend 0.052, while the Lean schedule counts three early looks (open question 7).
- **Evidence:** SUPPORTED, dev, not registered (E30). D85 power: PROTECT 0.91 / 0.98 at k = 4 / 8 (rho 0.8). D102 simulation: genuine revision by episode 8 0.896 to 0.974, any false split 0.096 to 0.026. R5: V014h 3/4, V014hk 3/4 (D103); V014q3k flips at episode 8 (seed 101) and 9 (seed 102), seeds 103-104 not run.
- **Constants:** K_REV 6, ALPHA_EARLY 0.002, ALPHA_LATE 0.044, n_perm 199.

#### C14 Split memory and split routing - SCAFFOLD
- **What/why:** on a "different stimulus" verdict the failing group's unit centroid is stored as a split of the memory. Later familiar presentations that match a split centroid better than the memory's own centroid are routed to a free register (`free[0]`, no quench or recycle). The memory and every split target get authority. Split centroids stay frozen (V014f adaptive splits are not in the MRO).
- **Where:** `V014h._confirm_change :806-813`, `V014a.address :76-104`, `V014g.address :619-624`.
- **When:** wake, in `address`. **State:** reads `own_list`, `splits`; writes `splits`, `split_reg`, `split_routes`, `_last_w`, authority.
- **Class:** SCAFFOLD.
- **Lean:** PrototypeCentroidLaw (pairwise statistics carry no in-sample bias) as rationale; PermutationTest.
- **Evidence:** SUPPORTED, dev. Similar cues (rho 0.8) A kept: V013d mean 0.01 to V014g 0.72 (E30). For V014q3k I computed from the d113 artifacts `(A_after_S - A_pre)/(A_after_A - A_pre)` = 0.682 / 0.504 / 0.529 / 0.437 (mean 0.538), supersedes 0 / 1 / 0 / 0, splits 3 / 6 / 5 / 3. D99y: the capacity loop (release) breaks separation.
- **Constants:** none beyond C13.

#### C15 Authority set and authority episode - SCAFFOLD
- **What/why:** registers that superseded, were granted, or are split memories or targets answer their own cues and handle failures through `_authority_episode`: a wrong action other than the remembered `t` is a recall error (reinforce `t` with verified writes, no reopen); a failure with `a == t` adds CUSUM evidence (C10) and may reopen.
- **Where:** `V010c.episode :249-273`, `V010w._authority_episode :927-961`, `V010b.episode :194-210`.
- **When:** wake. **State:** reads and writes `authority`, `auth_action`, `cus`, `revising`, `recall_fixes`.
- **Class:** SCAFFOLD.
- **Lean:** none.
- **Evidence:** SUPPORTED, dev (D35c/D35d; D91 contested-region authority).
- **Constants:** SUPERSEDE_BUDGET 8.

#### C16 Supersede and revising mode - SCAFFOLD
- **What/why:** a reopened register is marked revising with the failed action; while revising it excludes failed actions. Its first success commits the new action at once (streak set to 6), archives it, removes other-action archive entries of that register, retires coarse prototypes of other actions at identity level (C17), then runs the verified rewrite (L10).
- **Where:** `V010.episode :71-77, 89-97, 116-125`.
- **When:** wake. **State:** writes `revising`, `committed`, `streak`, `archive`, `superseded`.
- **Class:** SCAFFOLD.
- **Lean:** none (canon supersede).
- **Evidence:** SUPPORTED. R5 registered 5/5 in v0.10-v0.13 (credited, narrowed), not attributed to the gate or the Lean (the alpha = 1 arm also passes).
- **Constants:** commit_streak 6.

#### C17 Retirement of stale prototypes, duplicates and stale registers - SCAFFOLD
- **What/why:** `V011b._retire_prototypes :93` removes coarse prototypes with another action that match the cue at `theta_join(n)`; `V011b._retire_stale :105` frees carved registers holding the old action whose key matches the cue at `theta_new` and overlaps the superseding key at `theta_merge`; `V010d.episode :330-336` un-carves other registers whose key matches at `theta_protect` 0.70 (flags only: `C` and `n_acc` untouched); `V010v._reliable_rewrite :855-860` retires uncommitted duplicates (resets `n_acc`).
- **When:** wake, after a supersede or grant. **State:** lists, flags.
- **Class:** SCAFFOLD.
- **Lean:** none for the midpoints (E09).
- **Evidence:** SUPPORTED. V011a to V011b (one change, identity-level retirement): per-cue R5 1/5 to 3/5 on spent seeds. CODE-READ: V011b's `_retire_prototypes` replaced V010h's, which also retired the fine identity table and is not called, so old-action fine identities persist (open question 9).
- **Constants:** `theta_join`, `theta_merge`, `theta_protect` 0.70.

#### C18 Merge at commit ("one stimulus, one memory") - SCAFFOLD
- **What/why:** when a register newly commits (non-authority), every other committed non-authority register with the same remembered action whose key overlaps it at `theta_merge(n1, n2)` is freed (carved False, `C_HL` zeroed).
- **Where:** `V010z2.episode :1151-1164`, `_theta_merge :1143`, `V010z._free_register :1075`, `_key_overlap :1051`.
- **When:** wake, at a commit. **State:** writes flags, `C_HL`, `C_LH`, `merged`.
- **Class:** SCAFFOLD.
- **Lean:** none for the midpoint.
- **Evidence:** NEGATIVE (small). v0.11 registered ablation: removing merge gave retention +0.044 and B +0.002, driven by seed 61; E09: "merge slightly hurts retention and does not help B at registration". Built for R4 (D47-D48 dev).
- **Constants:** MERGE_AT_COMMIT True, `theta_merge`.

#### C19 Eviction gate: stale-first, then release, then refuse - SCAFFOLD
- **What/why:** with the bank full and a presentation that matches no carved register at `theta_new`: (1) it matches a consolidated memory at `theta_new`, so no register is allocated and T answers (C22); (2) a stale uncommitted register exists, so the base LRU recycle runs (C03); (3) else try a release (C20); (4) else refuse, no register, slow path (C22). Stale means idle for at least `max(8, 2 x median recurrence interval)`.
- **Where:** `V014n._evict_gate :934-963` (delegated by `V014q._evict_gate :1182`), installed by `_ep_address_gated :451-461`; pre-call in `V014n.episode :965-972`.
- **When:** wake, every address call. **State:** reads flags, `last_use`, `_rec`, `consol`; writes `refused_evict`, `consol_hits`, `_gate_reason`, `_gate_cons`, may release.
- **Class:** SCAFFOLD.
- **Lean:** CyclicLRUThrash (`lru_zero_hits`, `admit_hit_iff`; 1 MATCH).
- **Evidence:** UNTESTED for this variant. E31 (VERIFIED one-factor, V014u vs V014t, A24 0.743 vs 0.632) concerns the release-first gate. For the stale-first gate: D108 (V014nk capacity lost, blamed on K_RECON) and D113 A24 0.748 / 0.758 / 0.828 / 0.624 (mean 0.739 vs V014u 0.743), with no one-factor contrast.
- **Constants:** STALE_FLOOR 8, factor 2.

#### C20 Release and consolidation into T - SCAFFOLD
- **What/why:** `V014i._try_release` examines up to 4 least-recently-used committed, non-contested registers with at least 8 own exemplars and checks that the slow store (hidden quenched, organ on) answers at least 7 of 8 correctly. If so, `_release` stores the exemplars and centroid in `self.consol[k]`, frees the register (`C_HL` zeroed, per-register records popped) and drops its splits. Failed checks are cached per sleep epoch.
- **Where:** `V014i._try_release :838-862`, `V014y._release :725`, `V014r._release :161-182`, `_organ_answers :142`.
- **When:** wake, inside the gate. **State:** writes `consol`, flags, `C`, `release_refused`.
- **Class:** SCAFFOLD. Physical counterpart: basin transfer from fast to slow store.
- **Lean:** none.
- **Evidence:** SUPPORTED, dev. D99 `nomaint` fork on V014u: the maintenance-off control FAILS on 4/4 seeds (gaps 0.33-0.76); not rerun on V014q3k. D113 capacity: released 8-11. Defect candidate: `k = len(self.consol)` collides with surviving keys after a revocation (open question 1).
- **Constants:** CONSOL_OK 7, RELEASE_TRIES 4, PROT_KEEP 8.

#### C21 Contested-memory protection from release - SCAFFOLD
- **What/why:** a memory is never released if it has authority, has a split, is a split target, or has a committed conflicting near-copy (centroid overlap at least `theta_new` with a different remembered action).
- **Where:** `V014p._contested :1106` (unions `V014j._contested :878`, `V014i._contested :833`).
- **When:** wake, inside `_try_release`. **State:** reads authority, `splits`, `split_reg`, `own_list`, `mem_action`.
- **Class:** SCAFFOLD.
- **Lean:** none.
- **Evidence:** SUPPORTED, weakly. V014y kept 0.42 / 0.29 on seeds 101 / 102; V014jk 0.52 / 0.34 (D104-D110). The "recent near-copy arrival" term of V014p is dead (I06).
- **Constants:** theta_new 0.5.

#### C22 Slow-path (no-register) episode with negative prototypes - SCAFFOLD
- **What/why:** when the gate refuses a register (or the cue is consolidated-familiar) the cue is answered with all hidden units quenched and the organ on. A list of failure centroids (FIFO 64) with the actions that failed there excludes them from later answers (reset when all four failed). Rewarded answers are archived and enter the prototypes.
- **Where:** `V014q2._noreg_episode :1228-1277`, `V014q3._noreg_episode :1298`, `V014n._neg_find :974`.
- **When:** wake. **State:** writes `neg`, `archive`, prototypes, `consol` bookkeeping, `clock`.
- **Class:** SCAFFOLD.
- **Lean:** none.
- **Evidence:** NO_MEASURED_EFFECT. D97: V014w (slow-path elimination) did not fix V014v; V014x reproduced V014w exactly on distinct cues ("real but minor").
- **Constants:** NEG_KEEP 64.

#### C23 Consolidated-memory reconsolidation (revoke, near-copy record, revising re-entry) - SCAFFOLD
- **What/why:** per consolidated memory, collect failing presentations where T gave the memory's own action `t` (V014q2) and rewarded presentations with `a != t` (V014q3). From 3 collected, run the alpha-spent two-class test against the stored exemplars: "near" (p at most alpha_k) keeps the memory and records the near-copy centroid so such cues stop being consolidated-familiar; "changed" (k at least 6, p above 0.044) revokes the memory and queues its centroid and failed actions, and the next register allocated to a matching cue starts in revising mode.
- **Where:** `V014q2._cons_decide :1216`, `_noreg_episode :1228`; `V014q3._noreg_episode :1298`; `V014o._instrument :1050`.
- **When:** wake, noreg episodes. **State:** writes `consol[k]["fail_u"]`, `["nc"]`, `revoked`, `revising`, `reconsolidated`.
- **Class:** SCAFFOLD.
- **Lean:** PermutationTest as C13.
- **Evidence:** UNTESTED in isolation (D112/D113 described; q3k bandit 101 and 102 only).
- **Constants:** ALPHA_EARLY, ALPHA_LATE, K_REV.

#### C24 Recurrence-interval estimator (`_rec`, `_stale_k`) - SCAFFOLD
- **What/why:** the interval between a register's last use and its next matching presentation, appended inside the gate; stale threshold is twice its median.
- **Where:** `V014s._note_recurrence :247`, `_stale_k :252`.
- **When:** wake, inside the gate. **State:** writes `_rec` (cap 256).
- **Class:** SCAFFOLD.
- **Lean:** none.
- **Evidence:** UNTESTED. CODE-READ: the gate code runs about 12 times per episode (section 1), so one recurrence appends about 12 identical entries, `len(_rec) >= 8` holds after the first recurrence, and the 256-entry window covers about 21 episodes (open question 2).
- **Constants:** cap 256, floor 8, factor 2.

### 6.4 Controller, sleep

#### S01 Sleep cadence - BROADCAST
- **What/why:** the harness runs one sleep after every 16 presentations per cue of the training set; a broadcast wake/sleep phase.
- **Where:** `two_system/gate_2s.py:80-92`.
- **State:** none in the learner. **Class:** BROADCAST (ledger: "wake/sleep/replay phases: B").
- **Lean:** none. **Evidence:** UNTESTED (DM T; D9 replay throughput versus interference).
- **Constants:** DAY_PER_CUE 16.

#### S02 Replay set construction - SCAFFOLD
- **What/why:** during a sleep the archive is extended with every committed register's `own_raw` exemplars (action equal to the remembered action, tagged `reg = w`) and every consolidated memory's exemplars (`reg = -100 - k`) so each memory is one bucket; the archive is restored afterwards. `consol_replay` is True.
- **Where:** `V014s.sleep :280-300`.
- **When:** sleep. **State:** reads `own_raw`, `consol`; temporarily writes `archive`.
- **Class:** SCAFFOLD.
- **Lean:** none.
- **Evidence:** SUPPORTED. D88: committed-register replay alone raised A24 by +0.048 on average and rescued seed 102 (0.475 to 0.611; slow store 0.245 to 0.527). D99: maintenance-off must-fail control fails 4/4 (on V014u).
- **Constants:** PROT_KEEP 8.

#### S03 Sleep acceptance on the protected set (cold commit) - SCAFFOLD
- **What/why:** `slow_accuracy` is the slow store's accuracy (hidden quenched, organ on, 800 steps) on the committed registers' recent presentations (at most 8 each, with the remembered action) plus the consolidated exemplars; with none, on the archive. A sleep or LS refit is kept iff the accuracy does not fall (`commit_tol` 0).
- **Where:** `V013a.slow_accuracy :50-60`, `V014r._protected_set :215`; used by `_sleep_v08` and `V014t.sleep`.
- **When:** sleep. **State:** reads `own_raw`, `consol`; writes `sleep_validation`; rolls `org.T` back.
- **Class:** SCAFFOLD.
- **Lean:** OrganismStatisticalTests row 5 MATCH (`degrading_sleep_accept_le`), row 6 PARTIAL; ThermalEpochCapitalLegality 1 MATCH 1 PARTIAL 2 NOT_IMPL; RegularizedProtectedInnovation 1 PARTIAL.
- **Evidence:** NO_MEASURED_EFFECT. E12: registered COMMITTED_ACCEPTANCE +0.062, 3/5, FAILED; E14 NO_MEASURED_EFFECT. The protected set holds 27-35 presentations with 2 of 35 slots holding misrouted distractors (v0.13 Review).
- **Constants:** PROT_KEEP 8, commit_tol 0.

### 6.5 Read path

#### R01 Base read: familiar cues use dense T, novel cues use `T_rule`, hidden units disconnected - SCAFFOLD
- **What/why:** a presentation is familiar if its overlap with a prototype reaches `theta_fam`, or if `T_rule` holds no drive for it (abstain); familiar rows are settled with `org.T`, others with `T_rule`, all with every hidden unit disconnected and quenched, answer = argmax of the mouth score of one settle. So the read is carried by T alone: the P-L bond is masked and the hidden units are cut.
- **Where:** `TwoSystemV091.respond :192-220`, `_gated_settle` (`TwoSystemV091Heb :86`).
- **When:** read, and as `base_read` inside hop and the other reads. **State:** reads `P_unit`, `theta_fam`, `T_rule`, `org.T`.
- **Class:** SCAFFOLD (the familiarity routing is digital; the settle is B01-B07).
- **Lean:** SpineFamiliarity for the statistic.
- **Evidence:** SUPPORTED. v0.9.1 `d1524249` and v0.9.2 `3673ac70` (PRIMARY passed, narrowed); registered v0.9 READ contrast organ-only vs vote_fam +0.133 (a different pair).
- **Constants:** theta_fam, S_T.

#### R02 Re-addressing hop (R6) - SCAFFOLD
- **What/why:** for an unfamiliar cue (no prototype match) with a best-matching carved register `w`: settle 4 times with `w` engaged and the organ off, take the circular-mean output phase `p`; if `p`, presented as a full cue, is familiar to the prototype table, answer with the base read of `p`.
- **Where:** `V010.respond :167-173`.
- **When:** read. **State:** writes `hops`.
- **Class:** SCAFFOLD: digital re-presentation of the output as a cue. Physical counterpart: an output-to-input feedback loop (ledger "S-ish").
- **Lean:** BoundedSuccessorActuation 2 PARTIAL 2 NOT_IMPLEMENTED; the theorems cover a toy successor tape, not the organism's hop (E29).
- **Evidence:** VERIFIED. HOP_CAUSES_R6 5/5 in v0.11 and v0.12 (chain 0.78-1.0 vs no-hop 0.12-0.41), credited and narrowed ("hop learner-side digital"), v0.13 no-hop at most 0.323.
- **Constants:** 4 settles, `theta_fam`.

#### R03 Authority read - SCAFFOLD
- **What/why:** among committed registers, the best key match; if that register has authority and the match is at least `theta_new`, the register answers alone (organ off, engaged), integrated over B = 4 settles (mean mouth score), the same measurement as its verification.
- **Where:** `V010y.respond :1025-1048`.
- **When:** read. **State:** reads authority, `carved`, `committed`.
- **Class:** SCAFFOLD.
- **Lean:** EvidenceGatedRevision `unanimous_pass` (verification side).
- **Evidence:** SUPPORTED, dev. D45: R5 core 8/8 after integrating the read.
- **Constants:** theta_new, B 4.

#### R04 Familiar-register read - SCAFFOLD
- **What/why:** a presentation familiar to the prototype table whose best committed register (not an authority register) has a key match of at least `theta_join(n_acc)` is answered by that register alone, integrated over B settles ("the fast system answers its own stimuli").
- **Where:** `V010z.respond :1098-1120`.
- **When:** read. **State:** reads `P_unit`, `n_acc`.
- **Class:** SCAFFOLD.
- **Lean:** PrototypeCentroidLaw (threshold).
- **Evidence:** VERIFIED. v0.11 registered familiar-read ablation: B -0.151, gain kept -0.152, "credited, descriptive, only mechanism shown to matter" (Decision `eb79f978`).
- **Constants:** `theta_join`, B 4.

#### R05 Nearest-memory read across stores (D113) - SCAFFOLD
- **What/why:** if a cue's overlap with a consolidated centroid exceeds its overlap with every committed register's own-presentation centroid by more than `READ_MARGIN`, it is answered by the slow store alone (hidden units quenched, organ on), integrated over B settles.
- **Where:** `V014q3.respond :1317-1345`, `V014q2._consol_best :1206`.
- **When:** read. **State:** reads `consol`, `own_list`; writes `cons_reads`.
- **Class:** SCAFFOLD.
- **Lean:** none.
- **Evidence:** UNTESTED in isolation (no one-factor against V014q2; D113 is running dev).
- **Constants:** READ_MARGIN 0.05 hand-set, derivation owed.

### 6.6 INERT: present in the live MRO, never changes behaviour

Reasons come from reading call chains (CODE-READ), not from a run.

- **I01 Rule-guided wake (v0.9.2 item 4).** `TwoSystemV092.episode :98-115` would swap `org.T = T_rule` for cues it covers. `V010.episode` replaces it and never reads `T_rule`; `wake_rule` stays `[]`. `T_rule` acts only in reads (L09, R01).
- **I02 Identity-bound authority read.** `V010i.respond :540-559` needs `w in self.authority`; `V010y.respond` and `V010v.respond` blank `self.authority` before calling it, and `V010z`/`V014q3` call `V010y`. `id_bind_vec` is written (V010i :537, V010u :798, V010x :1014, V010z4 :1258) and never changes an answer. The matching authority loop in `V010b.respond :217-237` and the `theta_protect` swap in `V010d.respond :339` are inert for the same reason.
- **I03 Family-register branch of `V010.respond`.** `V010b.respond` sets `fam_register_read = False` before calling `V010.respond`; every path goes through it. R04 (V010z) provides the live version.
- **I04 Count-based confirmation and identity-reopen override.** `V010c.CONFIRM` is 10^9 (`V010e :357`), so `theta_protect = -1` never happens; `amb_fail` and `V010d.amb_last` are bookkeeping; `V010e`'s identity override needs `pid == rid` but `_register_stimulus` returns None (`V010u :786`). `V010s._reopen_decision` ignores `theta_protect`, so the `theta_protect` toggles in V010c/V010d/V010e do nothing. The attribute still matters in C17 (V010d).
- **I05 Single-observation surprise supersede.** `V010t.episode` branch (b) needs `proto_act is not None`; `_surprise_source` returns `(None, 0)` (`V010x :972`). Only `_surprise_grant` is used (C11, C12).
- **I06 Near-copy contest and K_RECON / ALPHA_RECON reconsolidation.** `V014p._near_seen_update :1088` is called only by `V014p._evict_gate`; the live gate is V014n's, so `near_seen` stays empty. `K_RECON`, `ALPHA_RECON`, `NEAR_THETA` are read only by the overridden `V014n/o/p._noreg_episode`. (`V014q2._noreg_episode` does not call super.)
- **I07 Earlier identity tests.** V012b's centroid test (`own_sum`, `run_sum`, `_centroid_tail`), V012c's and V012e's one-sided tests (`_z`, leave-one-out), V014a/V014c/V014g `_confirm_change`, `ALPHA_SPLIT`, K_REV 2/4 variants: all bypassed by `V014h._confirm_change`, which does not call super. So the registered v0.12/v0.13 identity test is not live in this class.
- **I08 v0.8-v0.9.1 read and replay options.** `_respond_policy` (vote, vote_fam, graded), `TwoSystemV09.respond` organ read, `TwoSystemV091Heb` policies, literal prototype keys (`use_proto` False, `proto_cap`), cluster/prototype replay (`replay_balance` default "register"), `renoise_kappa`, `n_min`, `commit_tol` default, `read_policy = 'organ'`.
- **I09 `w < 0` branch of `V010.episode` :45-53.** A -1 address arises only from the eviction gate, which `V014n.episode` catches first and sends to the noreg episode.
- **I10 T-depression and the wake vigilance search.** `rho_T = 0`; `RewardSegEP.search` (vigilance 0.5, max_resets 8) is reached only through `observe` (L11).
- **I11 Bypassed overrides.** `V014r/V014s/V014u.address` (V014y.address goes straight to V014g); `V014r.sleep` (V014s.sleep only calls it when `consol_replay` is off); `V010z.episode` merge with `theta_join` (V010z2.episode); `V014t._try_release` (V014i); `V014n._consol_best` (V014q2); `V014p._evict_gate`; `V014o._noreg_episode`; `V010z4._run_eps` (shadowed by `V011c._run_eps`); `V011a._run_eps`; `V012b` episode and `_confirm_change`.
- **I12 Instrumentation.** `_instrument` owner, `addr_log`, `match_log`, `fam_log`, counters, `sleep_log`. Decision-inert, except that `V014o._instrument` also converts a matching revoked stimulus into revising mode (C23).

## 7. Open questions, dead code, contradictions

Numbered for reference. Items marked CODE-READ were not run.

1. **Consolidated-memory key collision (CODE-READ).** `V014r._release :163` assigns `k = len(self.consol)`. `V014q2`/`V014q3` delete entries (`del cons[ck]`), so after one revocation `len(consol)` equals an existing key and the next release overwrites a live consolidated memory (its exemplars leave the protected set, LS and replay). Whether revocations occur in capacity runs is not visible in the artifacts I read.
2. **Gate multiplicity (CODE-READ).** The live chain peeks at the address in 10 wrappers plus the pre-gate and the real call. The D92 text says "three address peeks". `_note_recurrence` runs inside the gate, so it appends the same interval about 12 times per recurrence, which makes `len(_rec) >= 8` true almost immediately and shortens the median's window to about 21 episodes. The intended behaviour ("measured online, floor 8") is probably not what runs. `release_refused` also increments per call.
3. **Quench versus disconnect (CODE-READ).** Reads (`TwoSystemV091.respond`) disconnect all hidden units. Sleep acceptance (`slow_accuracy`), release tests (`_organ_answers`), noreg answers and the R05 read quench them only (raw `langevin`, plain `q`). D59d showed a quenched register still relays drive linearly and leaked a heavily rewritten register's answer into a read. So the "slow store alone" numbers used for acceptance and release may include register leakage; the effect is not measured.
4. **Encoding re-settle is not gated.** `_EncodeKeys.crm_key` calls `learners_v014_dev._langevin` (raw `organism_w1.langevin`) with a `GatedMu` field; the field's `gate_units` are ignored there, so the key is carved under quench only, while the settle that produced the answer was disconnected.
5. **EP sleep replay is overwritten when the LS refit is accepted.** `V014t.sleep` replaces `org.T` wholesale. The 288-episode EP replay (about 864 settles per sleep) only matters when the refit is rejected, or through the `before` baseline of the acceptance test. The refit was accepted 4-6 of 6 times in D113 capacity.
6. **LS scale equals the cap.** `_ls_T` rescales so max |T| = 0.5. v09 DESIGN :574-585 records that EP-trained organs reach max |T| 0.09-0.16 and that the C2-C6 implants with |T| at the cap drove sensory amplitude into the guard (5.97) and "left the physics". Whether the LS-T organism is in that regime is not measured in the records I read.
7. **Alpha accounting (CODE-READ).** The Lean schedule spends 3 x 0.002 + 0.044. The code can look at k = 2 (mature memories, eps floor 0.1), giving 4 x 0.002 + 0.044 = 0.052; `late` is `k >= 6`, so one late look. `n_perm` is 199 in code; the Lean file says 199 and the v0.13 Decision says 100 for R1's null.
8. **Young memories have no identity check.** `V014h._confirm_change` returns True when `len(own_list) < 3` (fewer than 3 post-commit successes), so a freshly committed memory reopens on the CUSUM alone.
9. **Fine identity table is not retired at supersede (CODE-READ).** `V011b._retire_prototypes` replaced `V010h._retire_prototypes` without calling it; `I_sum/I_act/I_mem` keep old-action identities. The fine table is also unbounded (`I_mem` stores every unit presentation).
10. **Docstring versus code.** `TwoSystemV08` says `theta_new` was calibrated to 0.60 (probe A2); the harness passes 0.5 (`gate_2s.py:40`). The v0.9.2 docstring lists "rule-guided wake" as item 4; it is bypassed (I01). The `learners_v014_dev.py` module docstring says revision needs the "v0.12e one-sided check", which `V014h` removed. `V014p`'s docstring describes a release-first gate; the live gate is V014n's stale-first. `READ_MARGIN` derivation is "owed".
11. **`theta_protect`, `alive`, `read_policy`.** `theta_protect` (0.70) acts only in V010d duplicate retirement; `alive` is read via `getattr` and never set anywhere (always all-alive); `read_policy` is set and never read.
12. **V010d duplicate retirement** un-carves registers without zeroing `C` or resetting `n_acc`; V010v's variant resets `n_acc`. A retired register's keys and counts persist until re-carved.
13. **Gating wrapper assumes `args[1]` is the organism.** The `_gated`, `_gated_writes` wrappers read `org = args[1]`; any caller passing `org` as a keyword would silently skip the disconnect.
14. **Evidence limits.** V014q3k is dev-only. D113 is incomplete (bandit seeds 103-104 missing); similar-cue retention 0.538 is below V014g's 0.72 (the capacity loop erodes separation, D99y); the R5 flips land at episodes 8-9 of 10. The Lean correspondence suite does not cover the v0.14 learners. `PermutationTest.lean` assumes exchangeability of own and failing presentations and names reward-selection of the own presentations as an uncovered caveat.
15. **Hop guard.** The hop engages the best-matching register of an unfamiliar cue whatever its match; the only guard is that the output pattern is familiar to the prototype table. `BoundedSuccessorActuation` covers a toy tape (E29).
16. **Purpose not established.** `V010x._best_identity` / `id_done` retirement of a surprise identity after one grant, and `V010z4`'s `other_success_grants` counter semantics: I read the code and the D44/D51 notes but did not establish a separate observable effect.

## 8. What I could not do

- Run anything. All behaviours are from code reading; the counts of gate calls and the dead-path claims should be confirmed with a single-process instrumented episode when CPU is available.
- Find results for the registered `v013-no-write-gating`, `no-hop`, `no-identity-check` arms beyond the Decision tables cited.
- Find any record of bandit seeds 103-104 for V014q3k.

