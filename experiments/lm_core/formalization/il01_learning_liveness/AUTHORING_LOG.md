# IL-01 single source-authoring attempt

Status: stopped, incomplete verification. The final source builds, but the
unchanged frozen audit cannot elaborate its rooted `Lean.MetaM` alias. No
all-owned axiom PASS, canonical run, Candidate, formal acceptance or credit.

## Authority and resources

- Work: `lmw2-c8b415d9a39bacbb4b9d8f4bc9bc60db`.
- WorkSpec: `fc2fd64ca442697739951315456122940c4ab4eb7ad29f8d97d116cab7e4d315`.
- Registration/base main: `9454a17ad376eec26dae21ff1379053660d7a4e5`.
- Builder: `codex-retention-builder-v1-4`; native session
  `20260905T092235Z-codex-retention-builder-v1-4-7eb0058a`.
- Authoring worktree: `/private/tmp/foundation-il01-authoring.JYvSE1/worktree`.
- Inherited Foundation tree: `960c426324c2e8c8c9bcbf074d962ac88ef1a4f6`.
- Native resource preflight PASS digest:
  `d5a82711481e262259455262789d0ad03b783e887bfefbd7f7b22e9439a9f635`.

The protected Phase51 `.lake` was copied once with `cp -cR` into this new
worktree. The existing cache-clone verifier checked 152,136 regular files,
4,013 directories and three symlinks: byte/type/size/target equality and distinct
regular-file inodes. Its canonical manifest was
`2a3c01ca5b010edf2fa3c2afdd57ed8d7ec30080e122815135a88c578a772a34`.
The destination's official no-build/no-cache offline verification passed for
8,113 Mathlib artifacts and cache key
`foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9`.
These were pre-begin resource checks, not IL-01 proof calls. No dependency was
downloaded and the protected source cache was not warmed or rebuilt.

## Immutable budget and sole source

The frozen runner's one real `begin` preceded the first owner edit:

- Start: `2026-09-05T09:32:46.833650+00:00`.
- Original wall deadline: `2026-09-05T11:32:46.833634+00:00`.
- Budget: 7,200 seconds or 72 individual build/audit calls, whichever first.
- Begin SHA-256: `70dd4cee1e8e68f5ac426e10935706d0a8c85c67a85268c1d3c69927dcd42071`.
- Final charged calls: nine. No reset, extension or exhaustion claim.
- Last call ended: `2026-09-05T09:52:50.483827+00:00`, approximately
  20 minutes 3.650 seconds after begin. Work stopped for the immutable verifier
  defect while budget remained; remaining time does not authorize another attempt.

The only proof owner is
`Foundation/Rung0_Substrate/SquareChainLearningLiveness.lean` (967 lines),
final SHA-256 `251e5199bf947c43a736c4479ba35fc89832bd9d3c8c0357a1f153854b64428e`.
Root alone applied source edits and ran the frozen runner. Three message-only
authoring helpers drafted physical progress/controls, forcing-word and marked
probability lemmas. They ran no compiler or writer session and are not the
independent reviewer. No source, instrument or input HEAD was changed during
a compiler/audit call. Every call finished with a sealed terminal record;
there are no unfinished charged calls.

## Complete call history

| Call | Mode | Exit | Outcome |
|---|---|---|---|
| 001 | build | 0 | Exact process/readout/word/event definitions. |
| 002 | build | 0 | Trial timing, designated marks, silence and active-event helpers. |
| 003 | build | 1 | Two let-zeta elaboration errors in trial-region proofs. |
| 004 | build | 1 | Selection-case, finite-product membership/injectivity and phase-cancellation elaboration errors. |
| 005 | build | 0 | Groups 1, 2, 3, 4 and 6, including complete actual-clock replay. |
| 006 | build | 0 | All six mathematical theorem groups. First combined-check child. |
| 007 | audit | 1 | Frozen audit rooted alias fails; also reports owner readout definitional mismatch. |
| 008 | build | 0 | Only subsequent source correction: explicit `Reached n state := match n with ...`. |
| 009 | audit | 1 | Frozen audit rooted alias and cascading metavariables remain; no further literal-contract diagnostic. |

Calls 006/007 and 008/009 were the frozen runner's two combined `check`
operations, each charged as two individual calls. All nine retain original
argv, input HEAD, start/deadline, inherited/instrument hashes, owner snapshot,
raw log, running record, terminal record and SHA-256 seal. `running.json` is
historical launch evidence; the adjacent sealed `record.json` is terminal.
Nothing was erased or relabelled. The final two calls share the same owner
hash and input HEAD `9454a17ad376eec26dae21ff1379053660d7a4e5`.

## Exact failure and stop

The final audit's only diagnostics are the unknown
`_root_.Lean.MetaM` at retained combined-audit line 27 and a dependent
metavariable error at line 66. The actual installed declaration is
`Lean.Meta.MetaM`; `Lean.MetaM` is an export alias. Root-qualified exact
resolution does not resolve that alias. The independent source referee
separately reproduced this explanation by reading the installed resolver and
Meta source, without running a modified checker.

Read-only follow-up also found that audit line 28 roots the exported `Lean.getEnv`
alias rather than the underlying `Lean.MonadEnv.getEnv` declaration. This is a
static follow-on risk, not an additional diagnostic observed in invocation 009;
the earlier monad-type error blocks normal elaboration of the audit body.
A future repair must qualify the actual declarations and be tested separately,
not presume that changing the first reported name alone makes the audit pass.

No shim, capture, extra namespace declaration, custom elaborator, verifier
edit or substitute compiler command was attempted. The actual all-owned audit
never ran; its success markers are absent. Module compilation is not a
substitute for that missing audit. This is incomplete authoring verification,
not a mathematical refutation and not an accepted IL-01 result.

Source and all original evidence were frozen in commit
`734b77b9eb8ba08db0d82a61b5c091ebb75d628a`, tree
`117faa9597b0b929d445ff16620e191603c84686`. This commit follows the build/audit
input HEAD and preserves the checked owner bytes exactly; it is not a claim
that the checker originally ran at the later commit.

Native operational withdrawal was appended at `2026-09-05T09:54:32.549389Z`,
event digest `c478c4c7281374129f2cda45ca7501073759d3c5c018971158837bfb8777fe85`,
under common-Git
`foundation-coordination-v1/research-runtime-v1/work_state/lmw2-c8b415d9a39bacbb4b9d8f4bc9bc60db/20260905T095432549389Z-c478c4c728137412.json`.
The corresponding claimed v2 activity was stopped. Operational withdrawal is
a local append-only stop record, not a v2 Decision or a canonical result.
The immutable begin and original worktree remain preserved.

The contracted one independent source attack completed with FATAL for
acceptance at the exact source/evidence candidate. Report SHA-256:
`ba7fefc0a04b24318568fc815430577417d1183e3b9df56c2ce8b8569bf8a8d4`;
report commit `51028a4627a1247cefe4b6d8b787ab8d99bda107`; report path
`reviews/EXACT_SOURCE_REVIEW_2026-09-05.md`. The separate report-only referee
session `20260905T095557Z-fresh-lm-core-contract-referee-0b30c0bb` closed with
native event `20260905T100000Z-LM-CORE-RIG-handoff-b6e97e45b3a0`, preserved in
commit `01b9531c05a81b5a9130e9905dacd49031eadd61`. Root read the full report,
authenticated its bytes and exact two-file administrative continuation, and
fast-forwarded it by ancestry. No additional mathematical source defect was
found; no reviewer compiler call or corrected recheck occurred. The report
remained sealed when the later static `getEnv` follow-on was observed.

Review and the final native builder handoff are administrative closeout;
they do not restart proof work. A correction to
the frozen verifier requires separately authorized prospective work and exact-
source qualification. It cannot retroactively turn either failed audit green.

## Native builder handoff refusal

After the source and authoring documents were committed, root attempted the
native builder handoff with status `blocked`. It was rejected before creating
an event or closing the session: root had fast-forwarded the independently
authored report and referee handoff into the builder checkout before closing
the original narrow builder lease. Those two paths are outside that lease
when compared with its registration-tip base. The rejected paths were:

- `experiments/lm_core/formalization/il01_learning_liveness/reviews/EXACT_SOURCE_REVIEW_2026-09-05.md`
- `program/events/20260905T100000Z-LM-CORE-RIG-handoff-b6e97e45b3a0.json`

This is a coordinator closeout-order error, not another proof or verifier
failure. The report and native referee event remain committed and unchanged;
no history was reset, event removed, session JSON rewritten, lease broadened,
or permission guard bypassed. The authoring Work is operationally withdrawn
and its activity is stopped, but the builder session remains active pending
authorized custody recovery or its existing expiry at 17:22:35 UTC. There is
no successful builder handoff event. This outstanding custody condition must
not be described as completed closeout.
