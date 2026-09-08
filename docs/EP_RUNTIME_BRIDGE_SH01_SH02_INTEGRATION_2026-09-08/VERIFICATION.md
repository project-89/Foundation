# Owner-side integration verification

This is release-preparation evidence, not an independent referee verdict.
The registration wrapper and umbrella were committed as `07f443c8` before
the integrated compiler invocation. Neither audited proof owner changed.

The isolated `.lake` was created with APFS copy-on-write from canonical main,
not a full byte copy or a hard-linked writable cache. The initial all-file
comparison detected `packages/plausible/.git/index` changing while an overlapping
official dependency check refreshed Git metadata. That comparison failed and
is not counted as successful. Only dependency Git-index metadata was restored
from the unchanged source cache; the full comparison was then run sequentially.
It passed for 151976 regular files, 4013 directories and 3 symlinks, with every
regular inode distinct and all bytes/symlink targets equal. Its canonical
manifest SHA-256 was
`76974983d0019d49012913a3d52c4e9390a9d87872739603b9fb7a6602f6d543`.

The official offline cache check passed for 8113 Mathlib artifacts, reporting
8492 targets up to date, under cache key
`foundation-lean-v1-df08ccf6cac815b98a3b46808ae606bbac69569ab23d803a8f8f155756a5d7c9`.
No Mathlib source rebuild or cache acquisition was run.

`lake --no-cache build Foundation` completed successfully (8712 jobs).
Existing modules replayed their historical linter warnings; the new successor
owner and registration wrapper compiled successfully. The per-owner authoring
receipts and their exact-source joint audit remain the immutable evidence
described in the two RESULT files. No closed authoring driver was restarted.

`lake env lean --run Tools/GenViews.lean` passed: 539 registered nodes, every
proven node within the axiom allowlist, no `sorry`, and no cross-rung leaks.
This is exactly two nodes above canonical main's 537. The generator emitted
its existing `String.trim` deprecation warning. The registry was generated
from the compiled environment, not patched by hand.

Final currentness/readiness and the independent gate must be reported from
their actual outputs, not inferred from these compiler/registry results.
