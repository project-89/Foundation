# D — Trajectory audit: what changed since the 2026-09-02 external review

Auditor stance: read-only, senior-PI review of the last ~6 weeks. Audit date 2026-09-22.
Foundation repo: `/Users/parzival/workspace/foundation-main` (a linked worktree of the canonical repo at
`.../coherence_lattice/foundation`), `main` = `d6ce82b5` (2026-09-22 09:48 -0700).
Parent corpus: `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/`
(monorepo `wayfaring`, `main` last commit `89263b8c8` 2026-08-27).
Reference points used throughout: `83606ae1` (Aug-12 state the prior review actually examined),
`9cc13220` (= `git rev-list -1 --before=2026-09-02T00:00 main`, main as of the review date), `HEAD`.

One correction to the prior review, from my own check: the prior review is dated Sep 2 but it
examined `83606ae1` (Aug 12). By Sep 2 the registry had already grown from 291 to 535 nodes.
Any "since the review" comparison has to use both baselines. Both are reported below.

---

## 1. Follow-up on the Sep-2 findings and recommendations

### 1a. Public and outward-facing claims: **not changed**

| Surface | Claim | Status now | Evidence |
|---|---|---|---|
| Live public site `https://lattice.project89.org/alpha/` | "α = 1/137.036 … drops out … with zero free parameters" | **Still live** | WebFetch of the live page on 2026-09-22 returned that sentence verbatim |
| Live `https://lattice.project89.org/alpha/sections/13-alpha-formula.html` | "first framework that reproduces the measured value to 29 ppm with zero fit parameters"; "The BKT formula has no free parameters"; "closes the gap to 1.5 parts per billion" | **Still live** | WebFetch, 2026-09-22 |
| Site source `papers/publication/coherence_lattice_alpha/explorable/alpha/index.html:8,14,24,57`; `explorable/index.html:21` | "zero free parameters" (meta description, og tags, body) | Unchanged. Last deploy commit `27a075cc4` 2026-08-19 (sitemap lastmod 2026-08-19) | `git log -3 -- explorable` |
| `papers/publication/coherence_lattice_alpha/README.md:35,83` | "1/α = 137.035999 (1.5 ppb from CODATA)" | Unchanged | grep |
| `research_registry/CURRENT_STATE.md:29` | "Audio deepfake detection — **SURPASSES OPEN-SOURCE SOTA**" | Unchanged. Last touched `f31ea99bc` 2026-08-14 | grep; `git log -- research_registry/CURRENT_STATE.md` |
| `research_registry/CURRENT_STATE.md:30` | "NS regularity program — **UNCONDITIONAL**" | Unchanged. Foundation's own ledger lists `PHY-NS-PACKET-DEPLETION` as **FRONTIER** (`generated/program_status.md`) | grep |
| `research_registry/CURRENT_STATE.md:3` | "Last Updated 2026-08-13", "LATEST HANDOFF: context/2026-04-19…" | Stale header, no superseded banner (`grep -iE "superseded\|stale\|non-authoritative"` finds only per-item notes) | sed |
| `experiments/audio_deepfake/packages/internal_docs/PROVISIONAL_PATENT_APPLICATION.md:377,414` | "state-of-the-art detection rates (3.33% equal error rate) … outperforming prior approaches by 44%" | Unchanged since 2026-03-03, **no retraction note** (`grep -iE "retract\|speaker-leak\|withdrawn"` returns nothing) | grep |
| `…/packages/living_lattice_audio/papers/preprint_living_lattice_audio.md:18,50,243,321` and `preprint_formatted.md:6,31,190,250` | 3.33% EER, "44% relative improvement over prior state-of-the-art" | Unchanged since 2026-03-02/03 | grep |
| `…/living_lattice_audio/docs/OVERVIEW.md:33`, `docs/RESULTS.md:29`, `internal_docs/CHECKLIST.md:107` | 3.33% EER | Unchanged | grep |
| `…/living_lattice_audio/README.md:23,245,270` | Retracts 3.33% ("speaker-leaked split … should not be quoted") | This retraction dates from 2026-07-08, before the review. It still has not reached the preprint, patent, OVERVIEW, RESULTS or CHECKLIST files in the same directory tree | grep; `ls -la` |
| `investor_package/*.md` (Dec 2025) | I found no 3.33% or α-ppb claim in this directory. It contains EEG→manifold "validated" claims (`04_Exhibit_B_Validation_Summary.md:24`, "[VALIDATED]") | Unchanged since 2025-12-01 | grep. The prior review's "investor package" 3.33% citation probably refers to the audio `packages/` tree, where I did find the claim |

Commands:
```
grep -n -E "UNCONDITIONAL|SURPASSES|3\.33|zero free param|1\.5 ppb" research_registry/CURRENT_STATE.md
grep -rlI --exclude-dir={llama.cpp,foundation,node_modules,.git,...} -E "3\.33 ?%" .
grep -rlI --include='*.md' --include='*.html' ... -E "1\.5 ?ppb|zero free parameters" wayfaring/   → 147 files (list saved: alpha_claim_files.txt)
cd wayfaring && git log --all --since=2026-09-02 -- <explorable, CURRENT_STATE.md, investor_package, audio packages, papers/patents>   → 0 commits
```
The monorepo has **zero commits on any branch since 2026-09-02** touching the public site, CURRENT_STATE,
investor, patent or audio-package paths. The monorepo has only 22 commits on any branch since Sep 2, all
compression, h3 or EXP-LT-218 work (`git log --all --since=2026-09-02 -- 06_intelligence/coherence_lattice | wc -l`).

The program's own spine document has said the headline is false since 2026-05-30:
`docs/COHERENCE_FIRST_FOUNDATION.md:382-384` reads "α derivation's '… 137.036 from zero free parameters' is
**false as stated** … Correct headline: '137.036 from one imported critical value … + the forced lattice
skeleton.'" The certificate `certs/alpha_readout/alpha_cert.py:11-17` says the same. The public site was
redeployed on Aug 19, eleven weeks after that erratum, and still carries the false headline. This honesty
gradient has now lasted about four months.

### 1b. Other recommendations

| Recommendation | What happened | Evidence |
|---|---|---|
| Fix public surfaces first | **Not done.** See 1a | above |
| Freeze minting | **Partial.** Registry: 291 (Aug 12) → 535 (Sep 2) → 560 (Sep 9) → 560 (now). Nothing added after Sep 9. Minting moved off-registry instead: since Sep 2, 397 new `.lean` files landed under `experiments/`. 374 of them are per-invocation source snapshots (`phase51_infinite_volume/invocations/`, 74 dirs, 22 MB) holding ~21,600 duplicated theorem/lemma lines. About 184 unique theorem/lemma declarations sit in the 23 non-snapshot files (for example B14 "23 focused Lean statements" and B15 "18 conditional Lean statements") | `git show <rev>:generated/registry.yaml \| grep node_count`; `git log main --since=2026-09-02 --diff-filter=A --name-only -- 'experiments/*.lean'` |
| One status source | **Not done; more sources now exist.** See §4 | §4 |
| Finish one externally checkable result | **Attempted, not integrated.** The reviewer-run EXP-LT-218 K_bulk FSS (Sep 3) ended `KBULK-FSS-A-NOCONVERGE-L8` (INFORMATIVE_NEGATIVE). It lives only on `intake/fable-kbulk-fss-20260903` (Foundation) and `exp/kbulk-fss-20260903` (monorepo). Neither is merged: `git merge-base --is-ancestor 7aa92e77 main` → false, and `git grep -l "KBULK\|EXP-LT-218\|R_SELECTION_AUDIT" main` finds none of those artifacts | git |
| Bring in humans outside the agent lineage | **No evidence.** Since Aug 12, 4,742 of 4,763 main commits are authored by `Michael`. The other 21 carry agent role identities at `@example.invalid` / `@foundation.local`. Of 1,447 local branches, 1,393 are `codex/*`. Handoff actors are agents (e.g. `codex-sol`, provider `openai`). Every one of the 71 evidence records is `not_independently_validated`. The GitHub repo `project-89/Foundation` returns 404 publicly. Remote `main` is `2134b89d` (2026-08-28), so **2,016 local main commits have never been pushed** (`git ls-remote origin refs/heads/main`; `git rev-list --count origin/main..main`) | as listed |
| Cite standard literature | **Unchanged.** Files mentioning Mardia: 2 → 2 → 2. Drouffe, Aoki, Berner, "adaptive Kuramoto": 0 at all three revisions. "Nelson–Kosterlitz" rose 49 → 125 files. 74 of those 125 are duplicated invocation snapshots, so there was no real change | `git grep -l -iE "<term>" <rev> -- '*.md' '*.lean' '*.tex' \| wc -l` |
| Relabeling in theory bridges | Still present at the registry-title level. For example `generated/registry.yaml:2003` titles a standard fixed-K gradient-flow LaSalle result "**Ascent law UNCONDITIONAL** for the real Kuramoto system", while `registry.yaml:1775` says "the law canon Thm 7.1 only ASSUMED" and `docs/OPEN_DERIVATIONS.md:88` says "PROVEN-CONDITIONAL … unconditional version is a frontier". The title predates Aug 12 and has not been fixed | grep |

**One refinement of the prior review's α finding.** Running `certs/alpha_readout/alpha_cert.py` gives
1/R₀(2/π)⁴ = **118.32**, which is 13.7% off. The skeleton alone does not give 29 ppm. The 29 ppm figure
(137.032) needs the extra dressing (π/4)^−(1/√e + α/2π). My sensitivity check: exponent n = 0.5 → 133.51,
0.6 → 136.78, 1/√e → 136.99, 0.65 → 138.44, 0.7 → 140.12. So d(1/α)/dn ≈ 33, and 29 ppm pins n to about
1.2×10⁻⁴. The "29 ppm" therefore rests on four inputs: the 2/π import, z = 4, the π/4 base and the 1/√e
exponent. The prior review counted only the first two. The cert itself (`alpha_cert.py:11-17`) is honest
about the imported and selected inputs, but it does not say how the exponent was chosen.

---

## 2. Activity metrics (Foundation `main`)

### Commits
```
git rev-list --count --since=<d> main ; --first-parent ; --merges
```
| Window | All commits | First-parent | Merges | Calendar days | Commits/day |
|---|---|---|---|---|---|
| Aug 1 → now | 5,475 | 3,360 | 246 | — | — |
| Aug 12 → now | 4,763 | 2,867 | 202 | 41.4 | **115** |
| Aug 12 → Sep 1 (difference) | 3,082 | — | — | 21 | **147** |
| Sep 2 → now | 1,681 | 1,507 | 24 | 20.4 | **82** (16 active days, so ~105 per active day) |
| August (Aug 1–31) | 3,682 | | | 31 | 119 |

Per-day counts since Aug 12 (`git log main --since=2026-08-12 --format=%cd --date=short | sort | uniq -c`):
peaks were 521 (Aug 19), 358 (Aug 26), 247 (Sep 12) and 241 (Sep 15). There were no commits Sep 10–11 or Sep 16–18.

### Where commits land (non-merge; script `scratchpad/review/paths.py`)
| Touches… | Since Aug 12 (n=4,561) | Since Sep 2 (n=1,657) |
|---|---|---|
| `program/events/` | 35.1% | 40.7% |
| `experiments/` | 33.7% | 34.9% |
| `program/{living_mind,imports,recovery,packets,backlog,claims,schema,…}` | 28.4% | 25.2% |
| `generated/` | 16.6% | 9.4% |
| `Foundation/*.lean` | **3.9%** (180) | **1.7%** (28) |
| `certs/` | **0%** | **0%**. The last cert commit is `290b8043` on 2026-07-11 |
| `docs/` + root md | 3.2% | 5.1% |
| Exclusive: only `program/` + `generated/` | **61.6%** | **60.6%** |
| Exclusive: touches any of Lean / certs / experiments | 36.4% | 35.8% |

The "experiments" share overstates science. Since Sep 2, the experiment paths touched break down as
`lm_core/formalization` 747 file-touches (mostly invocation snapshots), `substrate_hybrid` 575,
`reconciliation` 399 (custody receipts), `research_manifests` 88, `results` 30.

### Commit-subject classification
Process regex: `custody|^Close|close |[Pp]ublish|[Rr]egist|settle|^Integrate|Decision|Adjudicat|^research: candidate|^Deny|authoriz|integration|^review\(|handoff|lease|generated:|reconcil|reservation|successor|authority|receipt|program:`
- 200 most recent non-merge subjects (Sep 20 15:28 → Sep 22), narrower regex: **171/200 (85.5%) process**.
  The other 29 are mostly "Freeze …", "Clarify …", "Preserve …" and "Synthesize …". About 12 of them introduce
  new experiment or proof source, and the rest are prereg or accounting edits. List in `subjects200_nonprocess.txt`.
- All non-merge since Aug 12: 3,758 / 4,561 = **82.4% process**. Since Sep 2: 1,366 / 1,657 = **82.4%**.
- First-word tally since Sep 2: `research:` 449, `Close` 294, `Publish` 100, `review:` 81, `Record` 58, `decision:` 46,
  `Adjudicate` 46, `Freeze` 44, `custody:` 41 …
- One experiment costs about 50–60 commits: B13 54, B14 57, B15 59, B16 33 (all B16 commits are from Sep 22).
- The HEAD commit is titled "Preserve integrated failed B16 attempt without success promotion". It changes one file,
  a handoff JSON.

### Branches, worktrees, events
| Metric | Prior review | Now | Command |
|---|---|---|---|
| Branches | 1,165 | **1,449** (`git branch -a`). Local 1,447; 1,393 `codex/*`; 351 unmerged into main; 307 with tip ≥ Sep 2 | `git branch -a \| wc -l`; `git for-each-ref` |
| Worktrees | 276 | **495** (166 prunable; 126 under `/private/tmp`) | `git worktree list \| wc -l`; `grep -c prunable` |
| Event files | 821 (Aug 12 `program_status`) | **2,455** files (`program_status` says 2,451) | `ls program/events \| wc -l` |
| Events by kind (all time) | 72% handoff | handoff 1,955 (**79.6%**), decision 212, referee 117, artifact 103, transition 68 | JSON `kind` field |
| Events since Aug 12 | | 1,796: handoff 1,617 (90.0%), decision 128, referee 48, artifact 3 | |
| Events since Sep 2 | | 701: **handoff 697 (99.4%)**, artifact 3, decision 1. Of these, LM-CORE-RIG 636, FND-LEAN-MIND-BRIDGES 44, OPS-PHASE51 31, OPS-INTAKE 12 | |

Decisions and reviews have moved out of `program/events/` into `program/living_mind/work_objects/` (280 `lmw2-*`
dirs, 1,137 files) and `experiments/lm_core/reconciliation/v2_receipts/`. The event stream is now effectively a
handoff log.

---

## 3. Science output since Sep 2

### Items that changed a scientific label
1. **+25 kernel registry nodes (Sep 3–9), all Rung 0.** SH-01…SH-05 finite toy-learner bounds, plus two capstones
   (`squareChain_phase51_capstone`, `twoSquare_phase50_capstone`). Examples: "one bounded sampled update improves
   fresh expected error with probability ≥ 31/32" (`sh01_learning_probability`); "…≥ 15/16" (SH-02); "≥ 7/8"
   (SH-04b); `reference_storage_census` ("3379533 bits", an arithmetic count); `wire_current_memory` (encode/decode
   round-trip). One is a formal negative that the program presents honestly: `lookup_strictly_beats_final_sampled`
   ("the matched observed-label lookup has strictly lower final error than the sampled learner"). All are
   finite-instance statements about hand-specified two-cell or eight-site learners. None touches physics, α, BKT or NS.
   `generated/living_mind_status.md` lists them `claim_orphaned / not_applicable_no_work_relation`, and none changed
   a claim or rung.
2. **RR02 V2 (Sep 14), "finite scientific Decision":** "acquired two facts … revised one fact while preserving the
   other"; "Strong-memory and transformer-performance advantage were not demonstrated: every corresponding contrast
   is zero" (`experiments/lm_core/reconciliation/v2_receipts/lmw2-ad9a…/RR02_V2_SCIENTIFIC_DECISION_2026-09-14.md`).
3. **RR03 B13 (Sep 20) and B14 (Sep 21):** a projected linear associative learner and its fixed-point version.
   A strong key-value baseline ties current recall and wins expired-history recall (1824/1824 vs 1400/1824) with less
   storage. "No overall memory advantage follows" (`substrate_hybrid/realizable_learning_milestone_v1/SYNTHESIS_2026-09-21.md`).
4. **RR03 B15 (Sep 22), "phase-mediated retrieval":** Kuramoto phases read out digitally learned associations
   (912/912, 488/488). The controls are "frozen output phases" and "severed couplings", and both give 0/912. These
   are degenerate controls: a reader that cannot evolve or receive signal fails by construction. There is no
   non-trivial null, such as random couplings of matched norm or a linear sign(w·x) reader. The KV baseline again
   answers more (all 424 expired queries) with less storage
   (`substrate_hybrid/rr03_b15_oscillator_readout_v1/RESULTS.md`).
5. **RR03 B16 (Sep 22): failed.** The driver crashed from a Python variable-shadowing bug ("stores the resource tuple
   at line95, overwrites its local name … at line150, then fails unpacking it at line205"). The attempt consumed 33
   commits of review, adjudication and custody, and a rerun now "requires new explicit authority"
   (`experiments/lm_core/reconciliation/v2_receipts/lmw2-a7252ca2…/TOY_DECISION.md`).
6. **EXP-LT-218 K_bulk FSS (Sep 3): INFORMATIVE_NEGATIVE.** This is the only physics-facing result in the window, and
   it is **not on either main branch** (see §1b).

### Items that did *not* change
- **Claims:** 31 at Sep 2 and 31 now (26 FRONTIER, 2 EMPIRICAL, 3 PROVEN). `git diff --stat 9cc13220 HEAD -- program/claims` is empty.
  The only claim change since Aug 12 is the addition of `PHY-ALPHA-CHAIN` (frontier, 2026-08-18).
- **Architecture rungs** (`program/architecture/living_mind.json`): 54 open, 0 closed, at `83606ae1`, `9cc13220` and HEAD.
  `generated/living_mind_status.md:640-697` lists every rung "open". Work frontier: 48/72 slots "needs_scoping"; one
  rung (`WIRE-1`) and one adapter (`HOMEOSTAT`) are `work_complete_no_slot_credit`.
- **Evidence records:** 71 at Sep 2 and 71 now. Demonstration: 18 development_demonstration, 28 source_reported,
  25 not_demonstrated. Independent validation: **0/71**. Integrated: **0/71**.
- **Certs:** none added or changed since Jul 11.
- **Formal-frontier true credit bits:** "0 (must remain zero)" (`living_mind_status.md:17`).

**Verdict for §3.** In 20 days and 1,681 commits, the substantive output is about 25 finite toy lemmas, two
toy-memory results in which a plain KV store matches or beats the treatment, one phase-readout demo with degenerate
controls, and one negative physics experiment that was never integrated. No claim, rung or cert moved. The internal
write-ups are admirably candid about all of this. The volume of apparatus around them is the problem.

---

## 4. Status sources and contradictions

Documents that describe themselves as status or authority (all opened):
1. `STATE.md:1` "compact live synthesis" (last reconciled 2026-07-17; last commit 2026-08-06)
2. `SCAFFOLD_STATUS.md:1` "Scaffold Status (honesty ledger)" (last updated 2026-06-20)
3. `LIVING_MIND.md:3` "sole human entry point for Living Mind work" (2026-08-15)
4. `AGENT.md` §6 "Kernel state + methodology verdict (verify against disk)" (2026-08-28)
5. `generated/program_status.md` (generated, 2026-09-22)
6. `generated/living_mind_status.md`, whose line 860 says rung status is "owned by `program/architecture/living_mind.json`" (2026-09-09)
7. `program/architecture/living_mind.json`
8. `experiments/lm_core/STATUS.md` ("IMPLEMENTATION-ONLY compatibility view"; 2026-08-06)
9. `docs/HANDOFF_JUDGMENT_2026-07-06.md` ("the distilled judgment", named in AGENT.md:20)
10. `docs/ITEM4_RIGOROUS_STATUS_2026-07-07.md`, `docs/TWO_OVER_PI_FINAL_STATUS_2026-07-07.md` (dated status docs)
11. `README.md:26` ("counts … in prose are non-authoritative")
12. Parent `research_registry/CURRENT_STATE.md` ("Current State (Working Snapshot)")
13. Parent root: `ROADMAP.md`, 11 `HANDOFF_*.md`, 17 `PARADIGM_HANDOFF_*.md`, 5 `SESSION_HANDOFF_*.md` (from `ls`)

That is at least **eight** live, in-repo documents asserting some form of status in Foundation, plus the parent
snapshot. The prior count was "several".

### Concrete contradictions
| # | Location | Says | Contradicted by |
|---|---|---|---|
| C1 | `AGENT.md:301` (§6, present tense, "verify against disk") | "**189 nodes**, `node_count: 189` … 188 proven + 1 assumed" | `generated/registry.yaml:5` `node_count: 560` (559 proven, 1 assumed); `generated/program_status.md:9` "Kernel proof nodes: 560". AGENT.md was edited on Aug 28, when the registry was already ≥ 535 |
| C2 | `AGENT.md:187` | "`K_BKT = 2/π` remains the only `kind: assumed` node in all 189" | same (560) |
| C3 | `STATE.md:16` | "189 Lean nodes" (labelled a historical snapshot at line 12) | registry 560 |
| C4 | `SCAFFOLD_STATUS.md:52,57` | registry "22 nodes, build-confirmed" | registry 560 |
| C5 | `docs/HANDOFF_JUDGMENT_2026-07-06.md:705` | "unchanged at 166 nodes" | registry 560 |
| C6 | `ARCHITECTURE.md:162-165,212` | `generated/dependency_graph.dot`, `rung_index.md`, `paper_map.md` "still auto-generated" | `ls generated/` shows only 5 files, none of them these |
| C7 | `SCAFFOLD_STATUS.md:51` | CI "not yet on GitHub Actions (no remote)" | `origin` = `git@github.com:project-89/Foundation.git`; `.github/workflows/foundation-ci.yml` exists; `AGENT.md:383` says "until a remote run exists" |
| C8 | `ARCHITECTURE.md:9` | points to the spine at parent `papers/current/lattice_theory/COHERENCE_FIRST_FOUNDATION.md` | That parent copy (485 lines) is diverged from `docs/COHERENCE_FIRST_FOUNDATION.md` (498 lines, 19 diff lines) and lacks the 2026-07-03 A_φ erratum. AGENT.md:226 names the docs/ copy. There are two spines |
| C9 | `generated/living_mind_status.md` organ map | organ `LEARNING` = "proven", 6 Lean decls; organ `BODY` = "proven" | `experiments/lm_core/STATUS.md` organ table: LEARNING `noop_scaffold / not_imported`; all LEARNING rungs "open" in the same file |
| C10 | parent `CURRENT_STATE.md:30` | NS "UNCONDITIONAL" | Foundation `PHY-NS-PACKET-DEPLETION` = FRONTIER (`program_status.md`) |
| C11 | parent `CURRENT_STATE.md:29` | audio "SURPASSES OPEN-SOURCE SOTA" | the same tree's `living_lattice_audio/README.md:270` retraction; no Foundation claim exists for audio |
| C12 | `registry.yaml:2003` title | "Ascent law UNCONDITIONAL" | `registry.yaml:1775` "canon Thm 7.1 only ASSUMED"; `docs/OPEN_DERIVATIONS.md:88` "PROVEN-CONDITIONAL" |
| C13 | Public site vs `COHERENCE_FIRST_FOUNDATION.md:382-384` | "zero free parameters" | spine: "false as stated" |

---

## 5. The spine: `docs/COHERENCE_FIRST_FOUNDATION.md`

- It is still the designated spine. `AGENT.md:226-227` says "**docs/COHERENCE_FIRST_FOUNDATION.md** — the
  axiomatic spine … If you read one theory file, this." `VISION.md:4` also points to it. The header still reads
  "Draft v0.1 — 2026-05-29" (line 3). Its last commit is `02b9ca3d` on 2026-07-03, so it has not been touched in
  11 weeks, including after the Sep-3 FSS result.

Statements that are internally contradicted or overtaken:
| Line | Statement | Contradicted by |
|---|---|---|
| 281 | "Plastic coupling **self-tunes to K_BKT=2/π**" (Rung 1 narrative) | Same file, line 167: "CLR self-tunes to exactly 2/π … — **REFUTED**"; line 375 "LT-214 … **REFUTED** (single-λ)"; `certs/clr_repulsion/repel_cert.py` (which I ran: "bulk Shannon CLR REPELS from K_BKT=2/pi") |
| 284 | "**Born here:** K_BKT=2/π … the entire root of α" | line 162 "K_BKT=2/π is an IMPORTED Kosterlitz marginality constant … NOT a CLR output"; line 329 "✗ imported" |
| 329, 342 | LT-214 self-tuning "is HYPOTHESIS" | lines 167, 375 say REFUTED. The file gives two different statuses for the same item |
| 200-206 | "Theorem L … *Status:* **PROVEN** … the one thing that was rigorous from day one" (and line 353 ledger "PROVEN") | `docs/OPEN_DERIVATIONS.md:88` "PROVEN-CONDITIONAL on A1–A10 + S1 + near-synchrony … The unconditional version is a frontier"; `docs/MIGRATION_PLAN.md:32` "frontier / proven-on-paper / Lean-gated"; `registry.yaml:1775` "the law canon Thm 7.1 only ASSUMED". Also, the spine's own A_a note (lines 90-99) says the amplitude law "provably collapses", which undercuts "energy descent given that A_a can pump energy" in Theorem L's premise |
| 222-224 | "Everything else in the program is either proven (L), an honest substrate axiom …" | See Theorem L above |
| 297, 334 | α "read out" as a derived value | lines 179-182 and 382-384 say "not zero free parameters". The formula also carries the 1/√e exponent, whose selection is never justified (see §1b sensitivity) |
| 357 | "Rung sectors EM, Dirac/α, strong, gravity — **EMPIRICALLY SUPPORTED** / partially derived (200 LT)" | `VISION.md:129-132`: the "entire grand-synthesis inventory (G …, Dirac sector, NS, confinement, the 167 theorems) is … **claims awaiting re-verification** — not established truth"; `program_status.md` has no EMPIRICAL physics claim |
| 404-419 | "The r* coincidence is **GENUINE PARTIAL SUPPORT (not back-solving)**"; "the two open experiments (FSS + λ-control) are the genuine remaining work" | Sep-3 EXP-LT-218 (unmerged) found "r* was selected by the target 16/π² on both documented routes (paper.tex:777-789)", 11 r-selection procedures spanning 4.18–6.92, and a FSS that did not converge. The spine was never updated, because the result never reached main |
| 7-9 | "the one **keystone conjecture** whose closure converts the whole program from 'selected' to 'derived'" | Consistent with line 222 "OPEN", but the Rung 1/2 narrative (lines 278-298) is written as if crystallization had happened ("Coordination crystallizes at z=4") |
| 9 | Companion "`grand_synthesis_physics_engine.md` (167-theorem inventory)" | VISION.md:131 demotes the same inventory to "claims awaiting re-verification" |

---

## 6. External checkability

- **What a stranger could run today with only numpy/scipy:** the 14 `certs/*` scripts (`requirements-certs.txt`:
  numpy 2.3.4, scipy 1.16.2). I ran four from a scratch directory, none of which writes files:
  `R0_value/r0_cert.py` (R₀(2/π) = 0.30320246), `bessel_ratios_cert.py`, `clr_repulsion/repel_cert.py`
  (bulk CLR repels from 2/π) and `noise_band_cert.py`. All print PASS. They are function evaluations and
  consistency checks on the program's own definitions. The most interesting to an outsider is the **negative**
  in `repel_cert.py`: 2/π is not a fixed point of the bulk CLR flow. That is a small, correct, self-contained
  fact, but not a publishable result.
- **With the Lean toolchain** (`leanprover/lean4:v4.31.0-rc1` + pinned mathlib): 560 kernel nodes, which I did not
  rebuild in this audit. The nodes with outside value are standard special-function lemmas (von Mises and Bessel:
  `turan`, `R0_strictMonoOn`, `In_recurrence`, and so on). Formalized in mathlib style, these could make a
  **mathlib contribution**, which is the most realistic externally legible deliverable. It would interest
  formalizers, not physicists.
- **ML researchers:** nothing is currently reproducible end-to-end from this repo. The lm_core results depend on
  pinned private runtimes and custody receipts, and in every audited case (RR02, B13, B14, B15) a KV or lookup
  baseline ties or wins.
- **The best candidate is off main.** The Sep-3 EXP-LT-218 rig (frozen prereg v4.1, bit-exact identity, frozen
  analyzer) is the most externally checkable artifact the program has produced. It is a clean negative that
  documents target-selection of r*. It sits unmerged on two branches.
- **Preprint / arXiv / external collaborator / outside review record:** none found. `git grep` for
  `arxiv.org/abs|arXiv:NNNN.|submitted to|zenodo` in Foundation main returns only **citations of others'** papers
  (e.g. `docs/EP_BOUNDS_2026-07-03.md`), none authored by the program. There is no external-review record on main
  (`git grep -il "honesty gradient|external review"` hits only July internal docs and raw import blobs).
  Foundation's GitHub is private (404) and 2,016 commits behind local. The only public artifacts are the site at
  `lattice.project89.org` (still overclaiming) and the audio preprint markdown, whose 3.33% figure is retracted
  elsewhere. I have not verified whether the audio preprint was ever posted.

---

## Ranked findings

1. **The honesty gradient is unchanged 20 days after the review, and about four months after the program's own
   spine called the headline false.** The live site still says "zero free parameters" and "1.5 parts per billion".
   The patent and preprint still say 3.33%/44% SOTA. CURRENT_STATE still says NS "UNCONDITIONAL" and audio
   "SURPASSES SOTA". There have been zero commits to any of these paths since Sep 2.
2. **Custody still dominates science output.** 82% of commit subjects are process. 99.4% of new events are handoffs.
   Lean-source commits fell to 1.7% and cert commits are 0%. One toy experiment costs 50–60 commits. Branches grew
   1,165 → 1,449 and worktrees 276 → 495 (166 prunable).
3. **No scientific state moved.** Claims 31 → 31, rungs 54 open → 54 open, evidence 71 → 71 (0 independently
   validated), certs unchanged since Jul 11. The 25 new nodes are finite toy-learner bounds. The LM results are
   honestly reported, and a plain KV baseline ties or beats them.
4. **The one externally checkable result (EXP-LT-218) was never integrated.** As a result, the spine still calls r*
   "genuine partial support (not back-solving)".
5. **Status sources multiplied and disagree:** node counts of 22, 166, 189 and 560 across SCAFFOLD_STATUS,
   HANDOFF_JUDGMENT, AGENT/STATE and the registry. ARCHITECTURE.md cites generated files that do not exist. There
   are two diverged spine copies.
6. **The spine (Draft v0.1, untouched since Jul 3) contradicts itself:** "self-tunes to 2/π" (line 281) vs REFUTED
   (167, 375); LT-214 labelled both HYPOTHESIS and REFUTED; "Theorem L PROVEN" vs PROVEN-CONDITIONAL elsewhere.
7. **Correction to the prior review:** the α 29 ppm figure also depends on a π/4 base and a 1/√e exponent tuned to
   about 1e-4. It is not just one constant plus one integer.
8. **No outside humans and nothing public.** There is no preprint, no collaborator and no pushed code since Aug 28.
   The Foundation repo is private.

Scratch files: `paths.py`, `subjects200.txt`, `subjects200_nonprocess.txt`, `alpha_claim_files.txt` in this directory.
