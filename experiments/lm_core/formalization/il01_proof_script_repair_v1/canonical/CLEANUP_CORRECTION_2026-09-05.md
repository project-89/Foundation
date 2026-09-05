# Canonical driver cleanup correction before registration

2026-09-05 UTC. Independent integration preparation review identified an
ordinary custody gap in the new, never-executed canonical driver frozen at
8c1b3ac60b225728dacd106a4d724eb71a36e095 and closed at
1deecbf4079d70286de606583a43c7bb76f97e67: conditional cleanup skipped an
already-exited Lake leader's group, whose descendant might still hold the
raw log descriptor. Detached groups also fall outside the runtime driver's
group. This is not excused by the cooperative-host limitation.

Preserve those preparatory commits. No registration, canonical attempt,
readiness receipt or release fuse existed when the defect was found. This is
an owner-side pre-release correction of the new driver, not a rerun/patch of
an old proof check and not a reset of any source-review or execution budget.
The repaired owner, actual contract, strict auditor, successful local corpus
and source PASS remain byte-identical. No control-plane implementation changes.

The correction always kills the exact group started for a Lake call, even if
its leader has exited; reaps the leader; then checks that the group no longer
exists before hashing or sealing raw output. Failure to establish quiescence
raises an error instead of sealing that raw log as immutable. SIGTERM/SIGINT
already propagate through this finally cleanup. Normal success and failure
both traverse it. This is bounded local process-group custody, not protection
against a hostile descendant deliberately creating another session.

Before freezing updated driver/input/command hashes, run exactly one fake-only
cleanup_regression.py invocation. It must not call main(), Lean, Lake, cache
helpers, the runtime or any old script. It imports only the new helper and
exercises exactly three fresh synthetic process groups: exited-success leader
with a live writer, exited-failure leader with a live writer, and live leader
with a live writer (the timeout/interruption cleanup path). Each group gets
at most ten seconds to reach its expected state; cleanup has two five-second
bounds. Total check envelope90seconds, stdout small, fresh exclusive evidence
directory, no retry. Require the original parent-state distinction, confirmed
group disappearance and unchanged raw bytes after cleanup. Cleanup exceptions
preserve the failed test and prevent qualification preparation acceptance.

Commit this note, new helper and regression script before that one fake-only
invocation. Record its honest outcome, then freeze the corrected driver SHA
in inputs.json and its new input-seal SHA in manifest.json. Qualification still
has exactly two Lake calls,1100-second internal/1200-second runtime bounds,
fourteen input hashes, unchanged exact144theorem markers and a single attempt.
The same independent integration reviewer will inspect the corrected final
candidate before any full release fuse or registration. No budget expands.

## Completed fake-only check and corrected freeze

The prospective helper/note/test freeze is a6b8b362. Exactly one invocation
completed at20:11:44.574318 UTC with all three cases PASS, zero Lake calls and
zero qualification-body calls. Parent observations were0,7,None; cleanup
confirmed every group absent and returned leader codes0,7,-9 respectively.
All three raw logs stayed byte-identical after cleanup. Result SHA-256:
7fa07cd98e0e51819f5cc6889cb37b7c11a026a23ae3cda3851f35486d1056b9.

Corrected driver SHA-256:
dda38c68c6e812138fd4ed66f4754f881f6f8edffe3e28ea24301d30c6c5ac8c.
Corrected fourteen-input seal SHA-256:
866eb289635789321e3f4ca925fb2c9cce884145aa23927d5b9705e8b559935f.
The manifest binds that new seal explicitly. Its prior predicted Work ID was
never registered; only the final corrected manifest may be registered once.

Precision: the16MiB merged-log limit is a polled failure threshold, not a hard
disk-allocation cap. Fast output can overshoot before detection, but cannot
pass the post-exit size assertion. This nonblocking limit is explicit in the
corrected manifest; no adversarial quota or unbounded-output guarantee is made.

## Final-size acceptance-order correction

The same independent preparatory review found that the size assertion still
preceded group cleanup, so a late descendant could append between that stat
and termination. Add a normal-return assertion against the sealed step's
post-quiescence raw_bytes, after preserving its log/row and before the next
call. Error paths already fail. The existing three-case helper itself is
unchanged and its closed fake-only test is not rerun; this note does not
claim the complete qualification body was tested by those helper cases.

Final driver SHA-256:
de51dda5c4d99498bf3d2de69e5616b5ba5e61157b05d214ee80c85d1be162fd.
Final fourteen-input seal SHA-256:
229267bdde3819a0ce731553620688c8a26ce5f51438f82ae02213b8e45bbcd3.
The earlier8c1b/f8e539b3/df727527 preparation remains in ancestry, and none
of its predicted identities was registered or executed. No release fuse,
canonical attempt or mathematical repair budget has been consumed by this
pre-release acceptance-order correction. Source234537ab, accepted auditor,
literal contract, all local receipts and independent source PASS stay exact.
