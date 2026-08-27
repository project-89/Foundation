# RESEARCHCTL exact-publication bootstrap G0 software review — FATAL

Date: 2026-08-27  
Reviewer: `fresh-lm-core-software-referee`  
Reviewer role: `software_reviewer` / packet role `built_rig_referee`  
Reviewer session: `20260827T161418Z-fresh-lm-core-software-referee-3060d5ff`  
Work: `lmw2-c3495e6849d01624a3915e3097c03092`  
WorkSpec: `416d8a07c104882c7e36ffb75cb9e6dc0cab62d4f5f6e154da036d88addb95e4`  
Candidate: `cbffa960eb7257121fa87c9ecf84bdaaa89c370fe1237e454a880843f1f9d319`  
Candidate publication: `77c94e8e505c00ed8c5503c54cd3704f79fd697c`  
Closed producer tip/tree: `1d7db0afb9e491d423a4e80746b93292d74b94b2` / `34bcc52ce316d2feb2ac38fbf9cfa8daf34d6c9e`  
Verdict: **FATAL**

## Scope and independence

This is one fresh, FATAL-capable, read-only software audit of the exact sealed
Candidate. The reviewer is distinct from author
`codex-retention-sensitivity-v12-author`, producer
`codex-retention-builder-v1-4`, producer session
`20260827T160814Z-codex-retention-builder-v1-4-675a3678`, executor, and future
decision maker. I did not run or retry the focused suite, invoke a checker,
publish or recover a scientific result, touch the preserved V1.2 run, or mutate
canonical `main`. The only repository write in review custody before publication
of the Review object is this report.

A review that finds nothing is a failed review. Here the failure is
load-bearing: the Work froze six passing focused tests as the qualification
condition, but its only operational receipt records exit 1 and one failed test.
The source looks mechanically sound under static inspection; that does not turn
a red frozen command green.

## Authenticated target and lineage

The WorkSpec file is 13,405 bytes with file SHA-256
`ba3c3821126f09cf4adc920fc106302ea361942fe8f60842517822bd28fd6812`.
Its recomputed object digest is the named WorkSpec digest. The Candidate file is
3,790 bytes with file SHA-256
`d56593452e6ce1f01ebb688a611d9c85fd37fa2918d7da78e77379a1bddfc286`;
removing only `object_sha256` and applying Foundation stable JSON recomputes
`cbffa960eb7257121fa87c9ecf84bdaaa89c370fe1237e454a880843f1f9d319`.

The sealed line is linear and sole-parent:

- registration authority `25e22efb5bbb3eafd9329afef0e1c3d577ef6db6` /
  `ae0e51b5d2e13c0be4959a9dad7e3065afec070f`;
- registered/settled main parent `b8d46108006f510615c8ccbb414282f9cecea563` /
  `306f41ded9f99c16e5c9225303848e561410297b`;
- Candidate commit `eedd13383315cd690670044cc39d761d837cc055` /
  `45e63e6f246d38be5eb33fbc7fa767224723e79b`;
- Candidate publication `77c94e8e505c00ed8c5503c54cd3704f79fd697c` /
  `166102f4a5c5059183683e70fa4b871a0fdf86e0`;
- failed producer closure `1d7db0afb9e491d423a4e80746b93292d74b94b2` /
  `34bcc52ce316d2feb2ac38fbf9cfa8daf34d6c9e`.

The Candidate commit changes exactly three paths: the focused receipt,
`experiments/lm_core/tests/test_research_runtime.py`, and `researchctl`. The
publication commit adds only the Candidate object, and the closure commit adds
only the failed handoff event. At the closed tip the Work object directory has
exactly one WorkSpec and one Candidate, with no Review, RunReceipt, or Decision.

The two donor postimages are byte-identical at donor
`ffa1077e8c7819dfe5fc89bf2d6c97c9d5d1f2a0` and Candidate commit:

| path | mode | Git blob | bytes | SHA-256 |
|---|---:|---|---:|---|
| `researchctl` | `100755` | `fe43ee52e2b6ce8e07ca21fc2ff9cc44ed3749d1` | 3,761 | `108401c338784679f26f0de0b02230584178bce0af36a5a38437d962a210bf6b` |
| `experiments/lm_core/tests/test_research_runtime.py` | `100644` | `8741cebb562e1242368a67979cf0f3c0c3de2ff7` | 48,441 | `d34dce7794561eaea65f6c68abe504eec8bde2319287d102edc2ee9d48be290b` |

## Authenticated failed receipt

The sole focused receipt is
`QUALIFY_RESEARCHCTL_EXACT_PUBLISH_BOOTSTRAP_V1.g0.416d8a07c104882c7e36ffb75cb9e6dc0cab62d4f5f6e154da036d88addb95e4.operational.json`.
It is a regular 2,159-byte Git blob
`508822cfbcb50b5a9c6971b0488e499d060d0248` with SHA-256
`e96b4343b91b4250122b2e3f12fa259f2b1377842b13649cda8ada4c9014660d`.
It binds the exact registered argv and environment digest
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`,
authority `b8d46108006f510615c8ccbb414282f9cecea563` /
`306f41ded9f99c16e5c9225303848e561410297b`, producer custody, `passed=false`,
and `exit_code=1`. Stdout is exactly empty. Stderr is exactly 1,052 bytes with
SHA-256 `0a921e54e196fa6901d143d57b352a8fae167f780c59275035ab6ac369f831c7`.

The authenticated stderr says `F.....`, `Ran 6 tests in 0.414s`, and
`FAILED (failures=1)`. The sole failing test is
`test_ambient_publication_reexecs_before_foundation_imports`; it expected the
hostile intercept's exit 29 but observed outer-process exit 0. Its captured
inner diagnostic is `ERROR: scientific run directory is unavailable`. The
qualification transaction then emits
`QUALIFICATION_FAILED: focused unittest module failed:` followed by the exact
focused test class. Thus five of six tests passed, but the frozen command did
not.

## Exact failure mechanism

The failed test executes `researchctl` through `runpy.run_path` and stores its
returned mapping in `entrypoint`. It then assigns a hostile replacement to
`entrypoint["_runtime_process_state"]` before calling
`entrypoint["main"](...)`.

Under the pinned CPython 3.12.11 standard library, `runpy.py` is 12,885 bytes
with SHA-256
`81e07da29bb2235111079bb64efea7d291639c5d2cf163e7af187d6a38cef389`.
Its `_run_module_code` executes in the temporary module dictionary and then,
at lines 100–102, returns `mod_globals.copy()`. Python functions created by the
execution retain the original module dictionary as `function.__globals__`.
Consequently, mutating the returned copy did not replace the global
`_runtime_process_state` resolved by `main` and
`_running_under_exact_research_python`.

The probe itself was already running under the exact isolated wrapper, so the
real runtime predicate succeeded. `main` therefore did not take the hostile
re-exec path. It loaded the Foundation command modules and dispatched the fake
`publish-result` request, which correctly rejected the nonexistent synthetic
run with return 2 and the captured diagnostic. Finally, the outer `-c` probe
called `entrypoint["main"](...)` without raising `SystemExit` from its returned
integer, so the outer process exited 0. That yields the exact observed
`0 != 29` failure without implicating production dispatch.

The returned mapping and `main.__globals__` distinction is the whole bug. The
test thought it had poisoned the runtime predicate; it had only painted a copy
of the map while the live function kept drinking from the original well.

## Static production-mechanics audit

The production `researchctl` postimage remains statically coherent:

1. Before any Foundation import it imports only standard-library `os`,
   `pathlib`, `subprocess`, and `sys`.
2. In isolated mode it inserts the entrypoint's checkout root into `sys.path`
   before the deferred Foundation import.
3. `main` identifies only `publish-result` and `recover-result` as exact-runtime
   commands, checks the runtime, and calls `_reexec_under_exact_research_python`
   before `_load_foundation_commands`.
4. The runtime predicate requires exact version `(3, 12, 11)`, exact flag values
   `isolated=no_user_site=dont_write_bytecode=1`, and the resolved executable at
   the shared Git-common-dir toolchain path.
5. The re-exec call is `os.execv(wrapper, [wrapper, absolute_entrypoint, *argv])`;
   the authenticated wrapper verifies executable SHA-256
   `7b83f8c544f5b359b881296bb1d91fc82a739cfa0376fac055d343bbdf438bd2`,
   verifies CPython 3.12.11 and NumPy 2.2.6, then execs `python -I -B` with those
   unchanged arguments.
6. Exact publication runtime proceeds to one deferred import and one dispatch;
   ordinary commands never consult the exact-runtime predicate and retain the
   old direct dispatch route.

Five focused tests, including isolated checkout import, unchanged-argv re-exec,
wrong-flag rejection, exact-runtime single dispatch, and ordinary-command
dispatch, passed in the sealed receipt. Static inspection finds no production
source defect. This is not a substitute for the frozen six-test qualification,
and it grants no activation or process entry.

## Fatal finding and disposition boundary

**P0 — frozen qualification failed.** The Work explicitly requires exactly six
focused tests to pass once under the common transaction. The only receipt says
five passed and one failed, with overall exit 1. Therefore this Candidate cannot
support a COMPLETE Decision, cannot activate either postimage, and cannot grant
the frozen one-shot V1.2 publication-process entry. No source, publication,
recovery, evidence, science, learning, memory, capability, promotion, or rung
credit is earned.

The correct next disposition for this generation is `blocked`, consuming this
FATAL Review. The failure and receipt remain immutable scars.

## Narrow successor recommendation

Open one separately registered successor bound to this WorkSpec, Candidate,
FATAL Review, and blocked Decision. Correct only the synthetic probe in
`experiments/lm_core/tests/test_research_runtime.py`: obtain the live namespace
from `entrypoint["main"].__globals__` and install the hostile
`_runtime_process_state` replacement there (and perform the intercept through
that namespace). Do not change the production `researchctl` postimage.

Because `researchctl` was never activated, the successor's canonical
transplant still needs exactly the same two destination paths plus its unique
focused receipt: the unchanged authenticated `researchctl` postimage and the
one corrected test postimage. Re-run exactly the same six-test class once under
the common qualification transaction, under a fresh Work identity and fresh
producer custody. Only a new PASS receipt, independent SOFTWARE Review, and
distinct COMPLETE Decision may activate those bytes and mint a newly frozen
single publication-process entry. Do not reuse or reinterpret this red receipt,
and do not invoke the scientific publisher while making the correction.

## Verdict

**FATAL.** The beast is small and precisely located in the synthetic test, but
the gate is still red. Preserve the scar; repair the one bad tooth; qualify the
unchanged production mechanism again under fresh authority.
