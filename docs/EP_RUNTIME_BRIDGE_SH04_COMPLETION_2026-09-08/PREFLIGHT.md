# Authoring preflight

The first begin invocation after contract commit5930c5e5 exited1 before
creating attempt/begin.json: its newly created local .check.lock was untracked,
so the driver's clean-tree gate refused. The predecessor's per-directory
.gitignore had not been carried into the new artifact directory. Added the
same local lock/build-output exclusion; no frozen contract, driver, auditor,
proof target, budget, source or cache was changed. No Lean call or attempt
clock had started. The refusal remains documented here.
