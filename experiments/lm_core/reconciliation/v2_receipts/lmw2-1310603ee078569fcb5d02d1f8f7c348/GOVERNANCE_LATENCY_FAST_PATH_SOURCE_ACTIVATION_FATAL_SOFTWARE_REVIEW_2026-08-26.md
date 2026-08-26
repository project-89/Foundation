# Governance Latency Fast Path Source Activation — Static Software Review

Date: 2026-08-26  
Work: `lmw2-1310603ee078569fcb5d02d1f8f7c348`  
WorkSpec: `dccb62b75af1b73036955f5e176f0816425e5e12fd1f3c27cf0af68fd290da16`  
Candidate: `777389797bc0201d3f74cf88460772f861cf2847cbf850c4051ac32c4b9a4ce7`  
Candidate commit/tree: `96a58f6ffcc4f61d5fd1b6d719fa5a670d7b612e` / `6fca108eb2098afb99806182d9ce5f847ffed7c3`  
Candidate publication commit/tree: `8979468ecc04118443e40588c2151d55791454f8` / `ee977959d1d7a3cc81803f59a8d0a2638915a59f`  
Review kind: software  
Verdict: **FATAL**

## Scope and method

This is one static terminal review. I did not run a test, checker, scientific
command, recovery command, or Decision. I did not mutate `main`, the preserved
execution, a publication fence, a lease, or any scientific artifact.

I authenticated the committed WorkSpec and Candidate against their
content-addressed names, inspected the exact command text and candidate Git
objects, and cross-bound them to the immutable executor record and complete
stderr stream. Read-only Git comparison confirms that the Candidate's five
source/test postimages equal donor commit
`1ed84e3b995f484c0ad91345e84453f90ca65375` byte-for-byte. That identity fact
does not qualify those postimages.

## Authenticated failure

The immutable operational executor receipt is run
`20260826T230106Z-f8f7c348-qualify-and-activate-gov-bec897da`. Its canonical
semantic SHA-256 is
`e0ca3057d77dc46a7a2d3295058f8c26a6a30d37493cfd636bebb0ec86880074`;
recomputing the stable body after removing `receipt_sha256` yields the same
digest. It binds:

- authority `8d9ab38e0372542936f3fa67166f919589fc8dde` / tree
  `e174789b4d1637d599fbeccafb2cdc04d19062fa`;
- this exact WorkSpec and Candidate, including publication commit
  `8979468ecc04118443e40588c2151d55791454f8`;
- exit code `1`, outcome `failed`, empty stdout SHA-256
  `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`;
- the complete 228-byte stderr stream, SHA-256
  `8cd41329549f7da61779d6cbd3e513db3bd49e23a5e7e3ddea5d55143fa0267c`.

The committed focused receipt SHA-256
`e0d5fe6284964a29ed890f0b2f69d4567c9b629fb10b5559c708bead4bfa1e1d`
independently records the same command, environment, exit, and stream
identities. The complete stderr says:

```text
----------------------------------------------------------------------
Ran 67 tests in 23.210s

OK
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "<string>", line 51, in <module>
AssertionError
```

Reassembling the registered command's Python chunks places this assertion at
line 51:

```python
assert not any(
    p.name == "__pycache__" or p.suffix == ".pyc"
    for root in [
        P("experiments/lm_core/command_center"),
        P("experiments/lm_core/tests"),
    ]
    for p in root.rglob("*")
)
```

This asserts absolute cache absence. It cannot distinguish cache entries
inherited from the outer command-center control plane from entries created by
the pinned candidate-side test process. The preserved worktree contains only
the ignored command-center `cpython-314` cache family at this boundary:

- `command_center/__pycache__/`
- `command_center/__pycache__/__init__.cpython-314.pyc`
- `command_center/__pycache__/work_slots.cpython-314.pyc`
- `command_center/__pycache__/work_objects.cpython-314.pyc`

The registered test child is authenticated CPython 3.12.11, requires isolated
and no-bytecode flags, and receives `PYTHONDONTWRITEBYTECODE=1`. It cannot be
the producer of `cpython-314` bytecode. The absolute-zero assertion therefore
rejects an ambient control-plane baseline after the 67 intended tests and the
post-test Git checks pass.

## Punch

**P0 — `ABSOLUTE_ZERO_CACHE_REJECTS_INHERITED_CONTROL_PLANE_BASELINE`.** The
registered command ends failed at line 51 despite the 67/67 PASS prefix. A
failed command cannot support either exact-byte source qualification or
protected activation. Treating the preceding `OK` as terminal success would
launder a partial execution across the WorkSpec's explicit command boundary.

Accordingly, all five donor postimages remain unqualified and inactive under
this Work. This Review grants no engineering qualification, protected
activation, scientific credit, empirical credit, or permission to execute or
recover anything.

## Exact correction boundary

The narrow repair is a command-only successor. Preserve the same donor, five
postimages, tests, dependencies, ceilings, and prohibitions. Replace only the
absolute cache-zero assertion with a pre/post cache census:

1. Before candidate-side mutation or test execution, enumerate every
   `__pycache__` directory and `.pyc` file below the same command-center and
   tests roots. Fail unless the inherited set is confined to the
   command-center `cpython-314` family. Record a sorted identity tuple for each
   entry, including relative path and kind, and for every file its mode, byte
   count, and SHA-256.
2. After the tests and existing Git checks, repeat the identical census and
   require exact equality with the pre-command census.
3. Reject any new, removed, renamed, relocated, or byte-changed cache entry.
   In particular, do not whitelist future caches merely because they are
   ignored by Git.

No donor source/test postimage needs correction, and none is qualified by this
diagnosis. The successor must earn qualification from its own terminal PASS.

## Attack manifest

| attack | outcome | evidence |
|---|---|---|
| Absolute cache-zero versus inherited control-plane baseline | exploited | exact line-51 command, preserved cache census, stderr SHA-256 |
| Candidate/receipt/stream substitution | resisted | content-addressed WorkSpec and Candidate, publication commit, immutable receipt and complete streams |
| Donor postimage drift | resisted | read-only Git blob equality for all five postimages |
| 67-test PASS prefix laundering | resisted | terminal exit `1` and `command_outcome: failed` remain controlling |

## Terminal disposition

**FATAL.** The exact Candidate is not qualified; protected activation is not
authorized. Proceed only through the bounded command-only successor above.
