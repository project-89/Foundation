# Nursery cue-association frontier V1 source-and-activation terminal software Review

Verdict: **FATAL**  
Review kind: `software`  
Reviewer: `cue-association-static-software-referee` / `software_reviewer`

## Exact target and method

This is an independent static Review of Work
`lmw2-de56eb0b2fbddc3ed7306de60422f8aa`, generation-0 WorkSpec
`3c77ecea00db579f4cbaecea964ab6dfe72ab9fe21989fb75270ce3b18b03498`,
and failed Candidate
`af5876e3b4640ca8021dff1ce00407d4cf75deea71e620fc0e2aa4db040de149`.
It read only sealed objects, exact Git identities, the committed focused
receipt, the immutable runtime receipt and streams, and the preserved failed
worktree's ignored-cache census. It ran no test, checker, science, publisher,
recovery, or Decision operation and did not mutate `main`.

## Candidate and donor authentication

The WorkSpec recomputes to its stated object digest. Candidate commit
`a72b4d413e40f3a8d72a01544b9a03a31467c435`, tree
`b16b7032b7cb9c732929236e763b260f13da525e`, has exact clean authority
parent `956613cea7eec9515ebe06af0fefea9cb2798492`, tree
`13fec9a7b88d2be1c0b1686f0434142b105a0f5a`. It changes exactly the 16
authorized donor paths plus the focused operational receipt.

An independent reconstruction of the base-to-donor inventory found exactly
16 paths and reproduced compact inventory SHA-256
`fee62dc4da794240e47fe227eb7e87f692a62437bbd722ec3b8a1e32fdb4eee2`.
Every Candidate source path is byte-, mode-, blob-, and path-identical to donor
`20634f98ac325dda40def7729fd0d4cd65c6eaff`, tree
`d5de9dd1a2e9cba112c33bb6bb8516844cee5327`; the Candidate-versus-donor
name-only diff over those paths is empty. This includes the package-local
mechanism note and the combined source-qualification/protected-activation
route sources.

The Candidate object recomputes to its stated digest. Its stable JSON is 9460
bytes, blob `6cd60dc40289056e2d3770756c96606ba3079feb`, file SHA-256
`9e323577209259a9028747985f019f85194f67a0b9387693d8ad2ec43bbcb1c4`,
and was published at commit
`48f9eefd99ddee7aedcb7101301b6750c881607d`, tree
`50838eba04df093c5e230d8879c9df3b88a40a00`. The closed run branch ends at
`b89e1e0b01bc28aa1bedae946aa5f96886895782`, tree
`4064a245a8b0346072776729abf8fbd6c25df15d`, with clean recorded Git status.

## Receipt and control-flow evidence

The committed focused receipt is 9352 bytes, blob
`2ad28ba92730afd93ccddb8c5f7ff786b0f5bf01`, SHA-256
`43f1ccf4532e28f39d9ac4b1dd725fb72eb3c6d3ad9d3d33a4fee2c7e1a60f36`.
It binds the exact command and environment, exit code `1`, failed outcome,
zero-byte stdout, and the complete 129-byte stderr stream.

The immutable runtime receipt recomputes to sealed digest
`5e8698e1fb9d2844d8ada6b9bbdc15659bf44fd446a0a7782478eed57bc74edd`.
Its full 11897-byte file has SHA-256
`22cf5eac74aec6417a81dceed860f86b64e20293a085c9022a9492c092d05703`.
It binds duration `166.568933` seconds, exit code `1`, no signal or timeout,
`credit: false`, clean activity/handoff cleanup, no lifecycle error, and the
exact Candidate and publication commits. Stdout is empty with SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Stderr has SHA-256
`36d3b9824a5f291a3068e7ec9d0cd6c77b88295b5f037f2df04b44506ca952de`
and says only:

```text
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "<string>", line 49, in <module>
AssertionError
```

The exact concatenated command establishes the preceding facts by ordinary
control flow. Line 44 completed the source-contract subprocess and required
its empty stderr, PASS status, all 11 synthetic-seed-990307 tests, and
`scientific_seed_instantiation is False`. Line 45 completed and validated all
6 hostile direct-route tests. Line 47 completed and validated all 34 publisher
tests. Line 48 then reauthenticated the exact staged donor inventory, empty
unstaged/untracked state, and clean staged diff. Reaching line 49 therefore
establishes all 51 bounded test invocations and the post-test Git checks passed.
It does not establish qualification or activation because the terminal command
never emitted its PASS record.

## Exact failed predicate and cache census

Line 49 is the sole failed predicate:

```python
assert not any(p.name == "__pycache__" or p.suffix == ".pyc"
               for root in [cue_package, command_center, tests]
               for p in root.rglob("*"))
```

The preserved failed worktree contains one matching directory and exactly
three matching files, all beneath `command_center/__pycache__`:

- `__init__.cpython-314.pyc`: 361 bytes, SHA-256
  `d9cde504fd005ffc5d6fdf858f90ae67bb47f4141b8a86b207bb98d9a8106b29`;
- `work_objects.cpython-314.pyc`: 216146 bytes, SHA-256
  `d462e6a3a62cb5d408091c69674b647d37b47463dbeeecf6d9f11d0a2a487197`;
- `work_slots.cpython-314.pyc`: 61778 bytes, SHA-256
  `2f987692f3908d091aa75f1a9ec380c271252febaf834ae9af2324ba4bdf6593`.

The directory and all three files have birth, modification, and change epoch
`1787774562` (`2026-08-26T20:02:42Z`). That is two seconds after the
control-plane run started and twenty seconds before the stdout/stderr capture
files were born for the candidate subprocess. All three files are ignored by
`experiments/lm_core/.gitignore`, untracked, outside the Candidate inventory,
and tagged for CPython 3.14. The sealed PATH resolves ambient `python3` to
CPython 3.14.0, while every candidate-side test child runs the authenticated
CPython 3.12.11 wrapper with `-I -B`, `PYTHONDONTWRITEBYTECODE=1`, and
`PYTHONNOUSERSITE=1`. The files are therefore pre-command control-plane cache
residue, not Candidate content or output from the pinned test runtime.

## P0 punch — `ABSOLUTE_ZERO_CACHE_REJECTS_CONTROL_PLANE_BASELINE`

The absolute-zero predicate confuses inherited ignored control-plane residue
with cache creation by the Candidate command. It fails after every intended
test and cleanliness assertion has passed, without testing whether the pinned
runtime created or changed anything. The exact donor postimages remain
**unqualified and inactive** because the sealed command exited nonzero.

No scientific seed, experiment, result, empirical finding, learned recall,
source qualification, protected activation, capability, safety, Nursery,
Living Mind, architecture-rung, or positive credit is granted.

## Narrow successor boundary

This generation-0 attempt is terminally FATAL. A separate generation-1
successor may replace **only** line 49's absolute-zero assumption with a
fail-closed exact cache census immediately before candidate-side pinned test
execution and an identical census after line 48. The census must bind relative
path, entry kind, file bytes and SHA-256, and reject every new, removed, or
changed `__pycache__`/`.pyc` entry across the same three roots.

The successor must preserve the exact 16 donor postimages and compact inventory,
the combined qualification-plus-protected-activation boundary, exact dependency
and authority identities, 11+6+34 test composition, synthetic seed 990307 only,
240-second internal wall, environment binding, clean staging checks, Candidate
scope, credit ceiling, and every no-science/no-publication prohibition. This
Review grants no successor authority and stops before Decision.
