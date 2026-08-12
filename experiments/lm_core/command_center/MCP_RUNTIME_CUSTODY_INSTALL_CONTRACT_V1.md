# MCP runtime custody and installation contract v1

**Status:** design only. This document installs nothing, imports no optional
package, resolves no dependency, launches no MCP process, runs no Docker image,
executes no registered command, and grants no scientific or lifecycle credit.

**Work item:** `LMWORK-0034` under packet `LM-CORE-RIG`

**Authority:** Foundation commit
`f2b94abe776b29b30e39a79a16f549637ca6bdef`, tree
`84b107c6deaf358d48ac513753da5613df89c1d0`

**Author session:** `20260812T041853Z-claude-fable-d75de1ce`

**Claim receipt:** `20260812T041926Z-LMWORK-0034-39c40a22`

This contract freezes the custody law for one isolated Python 3.12 runtime used
only by the Foundation Living Mind stdio MCP broker. It does not authorize the
installation. A separate registered installer, a distinct custodian/attestor,
and fresh reviews must later instantiate every identity required below.

## 1. Authority ceiling and preserved boundary

The runtime is control-plane transport, not a scientific runtime. It may launch
the existing eleven-tool MCP server, whose surface remains exactly:

```text
foundation_status          experiment_context
work_claim                 intake_record
source_read                source_search
patch_apply                registered_run
formal_candidate_seal      formal_candidate_check
work_release
```

`registered_run` continues to seal a request only. It does not execute the
request. The reviewed trusted-executor v1.7 boundary, launcher self-binding,
claim revalidation, request sealing, creditlessness, and non-promotion rules may
only be strengthened. They may not be replaced by this runtime.

The committed inputs at the authority commit are:

| object | Git-relative path | SHA-256 |
| --- | --- | --- |
| root requirement | `experiments/lm_core/command_center/requirements-mcp.txt` | `3693b5f6a19bd5614ff0df62511540e1bff034423854b40c13521f2e36c1d3b0` |
| hashed lock | `experiments/lm_core/command_center/requirements-mcp.lock` | `83fbbd2f2a06324b8677088d39ef3b8f3a47714a4ce4ffb857e2eb4755cb9a7f` |
| current broker | `experiments/lm_core/command_center/mcp_server.py` | `6e3d71038dee3396b0c7c0f075db2f18b8963bd266e16ff0f60cb4e48303fc3d` |
| current MCP launcher | `experiments/lm_core/command_center/trusted_launcher.py` | `006dc4d1f9513dfa7c99d81e45d2e5277b2bbce816c783416f685e96e068e133` |
| current Claude launcher | `experiments/lm_core/command_center/trusted_claude_launcher.py` | `b6bdf79bfc107b3881191b7951aac3060df6ea1cc49d89c9fef5781c5bbc052e` |

These digests identify reviewed source bytes. They do not claim the current
launchers already implement this contract, and they do not authorize execution.

## 2. Non-authoritative observations

A prior host audit observed an available executable reporting CPython `3.12.10`
with SHA-256
`62d77ce55bdcef80c23cf388998cff228600b6849d7aa1de7b9fda68f0b8efec`.
It also observed locally cached wheel archives compatible in name with parts of
the committed lock. Those are observations only:

- their paths, timestamps, owners, names, and cache membership are not custody;
- the executable digest is not the approved executable identity;
- no wheel is approved merely because its hash appears in the lock;
- no cache may be searched, resolved from, or used directly by an installer;
- the same bytes may later be accepted only after independent hashing,
  provenance review, exact-manifest inclusion, and custody transfer.

This contract deliberately does not copy the observed digest into an allowlist.
An identical future digest would still need an independently reviewed receipt.

## 3. Roles and immutable objects

Four roles are distinct for the first installation generation:

1. **contract reviewer** attacks these exact design bytes;
2. **input custodian** freezes the Python and wheel input closure;
3. **installer** executes only the frozen transaction;
4. **attestor** independently recomputes the result and signs its manifest.

The installer cannot be the attestor. The author cannot self-review the
contract. Later software review of launcher/dispatcher changes is also distinct
from installation custody review. Fresh context is procedural separation, not
independent scientific validation.

The custody protocol has four immutable JSON objects, all encoded as RFC 8785
canonical JSON in UTF-8 with no insignificant trailing bytes:

```text
RuntimeInputManifest      # exact bootstrap + exact wheel closure
InstallAuthorization     # exact installer, input manifest, transaction, key anchor
RuntimeManifest          # exact installed distribution + file closure
RuntimeAttestation       # independent recomputation and detached signature
```

Every schema has `schema_version = 1`, a type-specific domain string, and a
lowercase 64-hex SHA-256. No pathname, environment value, current directory,
inode, mtime, cache key, or author statement substitutes for an object digest.

The input and authorization objects have exact top-level shapes:

```text
RuntimeInputManifest = {
  schema, authority_commit, authority_tree,
  contract_git_blob, contract_sha256,
  root_requirement_git_blob, root_requirement_sha256,
  lock_git_blob, lock_sha256,
  target_platform, python, wheels, evaluated_dependency_edges
}

InstallAuthorization = {
  schema, input_manifest_sha256,
  installer = {filename, byte_count, sha256, implementation_kind},
  installer_argv, installer_environment_allowlist,
  transaction_policy_sha256, rejection_policy_sha256,
  custody_uid, custody_gid,
  attestation_key_id, attestation_public_key,
  attestation_public_key_sha256,
  contract_review_receipt, input_review_receipt
}
```

No extra key is permitted. The two object digests use domain-separated SHA-256
over their JCS bodies. Review receipts must bind the complete object digest and
an exact committed descendant; a review of a template or partially populated
object cannot authorize installation.

## 4. Canonical trust root

The only root is derived from the repository's Git common directory. A trusted,
digest-bound Git executable runs exactly:

```text
git rev-parse --path-format=absolute --git-common-dir
```

The result must be one existing absolute canonical directory. Every component
from its filesystem root through the common directory must be opened without
following symlinks and rechecked by descriptor. `G` denotes that directory.
The custody root is exactly:

```text
T = G / "foundation-mcp-runtime-custody-v1"
```

No environment variable, CLI flag, config file, worktree path, home directory,
cache directory, or caller may select another root. The fixed layout is:

```text
T/inputs/sha256/<input_manifest_sha256>/
T/authorizations/sha256/<authorization_sha256>.json
T/transactions/sha256/<authorization_sha256>.journal
T/transactions/sha256/<authorization_sha256>.staging/
T/locks/sha256/<authorization_sha256>.lock
T/runtimes/sha256/<runtime_manifest_sha256>/
T/manifests/sha256/<runtime_manifest_sha256>.json
T/attestations/sha256/<runtime_manifest_sha256>.json
T/signatures/sha256/<runtime_manifest_sha256>.ed25519
T/quarantine/sha256/<authorization_sha256>.<failure_code>/
```

The content-addressed runtime root is therefore derived, not supplied:

```text
R = T / "runtimes/sha256" / runtime_manifest_sha256
```

`T` and mutable namespace parents are custody-owner-owned mode `0700` with no
ACL or extended attribute. Published input/runtime generation directories are
`0555`; published manifest, authorization, attestation, and signature files are
regular single-link files mode `0444`. Journals and locks are regular
single-link files mode `0600`. No group/other write bit is legal anywhere in
the custody tree.

`RuntimeManifest` excludes its own digest, signature, absolute publication path,
and filesystem timestamps. Its digest is:

```text
SHA256("FOUNDATION/MCP-RUNTIME-MANIFEST/V1\0" || JCS(manifest_body))
```

The manifest and attestation are sidecars outside `R`; this avoids a self-hash
cycle. A runtime directory without all three valid sidecars is untrusted.

## 5. Exact Python 3.12 identity and bootstrap trust

The only permitted interpreter target is:

```text
implementation       = CPython
version              = 3.12.10 exactly
major_minor          = 3.12
cache_tag            = cpython-312
ABI                   = cp312
operating_system     = Darwin
machine              = arm64
pointer_width        = 64
runtime_executable   = R/bin/python3.12
site_packages        = R/lib/python3.12/site-packages
```

`R/bin/python3.12` must be one regular, executable, non-symlink, single-link
file. `R/bin/python` and `R/bin/python3`, if present at all, must be independent
regular files with separately listed bytes; symlink aliases are forbidden.

The future `RuntimeInputManifest.python` record must contain one concrete:

```text
{
  distribution_filename,
  byte_count,
  sha256,
  media_type,
  source_provenance,
  upstream_signature_scheme,
  upstream_signature_key_id,
  upstream_signature_sha256,
  expected_executable_relative_path,
  expected_executable_byte_count,
  expected_executable_sha256,
  expected_build_id,
  expected_macho_architectures,
  expected_macho_load_commands_sha256,
  expected_version_probe
}
```

No installation authorization is valid until every field has one exact value
and the input custodian's fresh review accepts it. The Python distribution must
already reside under the exact content-addressed `T/inputs` directory as a
regular non-symlink file. The installer must not use the ambient interpreter,
system Python, Homebrew prefix, user site, `PYTHONPATH`, or another venv as
target authority. Its own bootstrap executable or binary is independently
listed and hashed in `InstallAuthorization`; it cannot become part of `R`
unless it also appears in the complete runtime file inventory.

The final isolated probe must establish all tuple values above plus:

```text
sys.executable == R/bin/python3.12
sys.prefix == R
sys.base_prefix == R
site.ENABLE_USER_SITE is false
no sys.path entry escapes R except exact reviewed Apple system-library paths
```

The exact external system-library allowlist and Mach-O dependency edges are in
the manifest. An unresolved, relative, writable, Homebrew, user, cache, or
worktree-native library edge is fatal.

## 6. Exact wheel and distribution closure

The lock was compiled for Python 3.12 on `aarch64-apple-darwin`. Under the fixed
environment above, the expected installed distribution set is exactly these 28
normalized names and versions:

```text
annotated-types==0.8.0       anyio==4.14.2
attrs==26.1.0                 cffi==2.1.1
click==8.4.2                  cryptography==50.0.0
h11==0.16.0                   httpcore2==2.9.1
httpx2==2.9.1                 idna==3.18
jsonschema==4.26.0            jsonschema-specifications==2025.9.1
mcp==2.0.0                    mcp-types==2.0.0
opentelemetry-api==1.44.0     pycparser==3.0
pydantic==2.13.4              pydantic-core==2.46.4
pyjwt==2.13.0                 python-multipart==0.0.32
referencing==0.37.0           rpds-py==2026.6.3
sse-starlette==3.4.8          starlette==1.6.0
truststore==0.10.4            typing-extensions==4.16.0
typing-inspection==0.4.2      uvicorn==0.52.1
```

The input custodian chooses no package version and performs no install. It must
freeze exactly one compatible wheel for each row in a sorted `wheels` array.
Each `WheelRecord` contains:

```text
filename, byte_count, sha256,
normalized_distribution, version, build_tag,
python_tags, abi_tags, platform_tags,
WHEEL_sha256, METADATA_sha256, RECORD_sha256,
requires_python, provides_extra,
requires_dist_original, evaluated_dependency_edges,
native_members, native_dependency_edges
```

The selected archive SHA-256 must occur under that exact distribution/version
in the committed lock. Filename, embedded `.dist-info` name, WHEEL tags, and
METADATA name/version must agree. Each tag must be compatible with the frozen
CPython/Darwin/arm64 tuple. Source archives, editable installs, VCS inputs,
local project directories, unhashed URLs, and dynamically built wheels are
forbidden.

`evaluated_dependency_edges` records every `Requires-Dist` edge after marker
evaluation under the frozen environment. The sorted graph must be set-equal to
the metadata graph, must close inside the 28 rows, and must be reachable from
the sole root `mcp==2.0.0`. `mcp-types==2.0.0` is a required installed
distribution and transitive edge, not an extra root invented by the installer.
No dependency resolver may run during installation.

Every archive is copied into `T/inputs/sha256/<input_manifest_sha256>/wheels/`
before authorization. The directory contains exactly the 28 listed regular
files plus its immutable input manifest. A cache pathname never appears in an
authorization or manifest.

## 7. Complete installed-file closure

The manifest body has exactly these top-level fields; unknown or missing fields
are fatal:

```text
{
  schema = "foundation.mcp-runtime-manifest.v1",
  authority = {commit, tree, symbolic_branch = "main"},
  contract = {git_blob, sha256},
  requirements = {
    root_requirement_git_blob, root_requirement_sha256,
    lock_git_blob, lock_sha256
  },
  input_manifest_sha256,
  install_authorization_sha256,
  target_platform,
  python,
  wheels,
  evaluated_dependency_edges,
  distributions,
  files,
  external_system_library_edges,
  probe_specification,
  rejection_policy_sha256
}
```

`python` and `wheels` reproduce the accepted input identities plus observed
installed identities. `distributions` is sorted by normalized name and binds
name, version, metadata digests, top-level import names, and owned paths.
`external_system_library_edges` is the complete native load-command closure
that lawfully leaves `R`. `probe_specification` freezes probe argv, environment,
expected values, and module/distribution inventory; actual outputs belong in
the attestation, not beneath `R`.

`RuntimeManifest.files` is a bytewise-relative-path-sorted inventory of every
object beneath `R`. Each entry contains:

```text
relative_path, object_type, byte_count, sha256, mode,
origin_kind, origin_identity, wheel_record_path,
dist_info_owner, macho_metadata_if_any
```

Allowed object types are `directory` and `regular_file` only. Directories have
no content SHA-256; regular files do. Every regular file has exactly one origin:
the frozen Python distribution, one frozen wheel RECORD member, or a normalized
wheel RECORD whose exact final bytes were frozen in the authorization.
Installer-generated probe metadata beneath `R` is forbidden. Console-script
wrapper generation is forbidden; the broker is invoked by its reviewed source
path.

The inventory must cover the interpreter, standard library, dynamic libraries,
headers or configuration included by the Python distribution, site-packages,
all `.dist-info` trees, and native extension modules. Distribution ownership is
set-equal to the 28-row distribution inventory. A file with no owner, an owner
with no file, duplicate ownership, duplicate normalized path, case-fold
collision, Unicode-normalization collision, absolute path, `..`, NUL, or
archive escape is fatal.

The runtime walker rejects:

- symlinks, hard links (`st_nlink != 1` for regular files), sockets, devices,
  FIFOs, sparse external extents, mount crossings, and alternate data forks;
- setuid, setgid, sticky, group-writable, or other-writable runtime objects;
- ACL entries and extended attributes not explicitly frozen as empty;
- a file, directory, `.pth` action, import hook, namespace injection, or native
  dependency absent from the manifest;
- a missing or changed byte, mode, owner, group, type, or dependency edge;
- `__pycache__`, newly written `.pyc`, logs, temp files, lock files, or import-
  generated state beneath `R`.

Final directories are custody-owner-owned mode `0555`. Non-executable regular
files are `0444`; executable and native loadable files are exactly `0555`.
The expected custody UID/GID are frozen in `InstallAuthorization` and checked by
descriptor, but are not part of the content digest so the same reviewed bytes
can be separately attested on another explicitly authorized host.

## 8. Offline installation transaction

The future installer CLI accepts exactly one lowercase 64-hex
`authorization_sha256`. It derives every path from `G` and rejects all root,
input, output, cache, Python, wheel, manifest, and cleanup path arguments or
ambient overrides.

Before mutation it verifies:

1. a fresh contract-review receipt accepts this contract blob;
2. the content-addressed, review-bound `RuntimeInputManifest` and
   `InstallAuthorization` match their paths and the exact authority descendant;
3. the installer executable/source, argv, environment allowlist, custody UID,
   attestation public key, input manifest, expected target tuple, and expected
   transaction state machine are exact authorization fields;
4. the network namespace or OS sandbox denies all outbound and inbound sockets,
   DNS, proxies, package indexes, and network filesystems;
5. all 29 input archives (one Python distribution and 28 wheels) pass full
   byte-count, digest, type, ownership, link-count, signature, metadata, tag,
   lock-membership, and graph checks before any extraction;
6. the final runtime root and every sidecar path are absent, or already form one
   fully valid idempotent result for the same authorization.

The transaction is exactly:

1. Acquire `T/locks/sha256/<authorization>.lock` as a custody-owner-owned,
   mode-`0600`, regular non-symlink, single-link file and hold the descriptor.
2. Create the journal atomically at state `PREPARED`, fsync it and its parent.
3. Create the exact absent staging directory with mode `0700`, using
   descriptor-relative no-follow operations.
4. Materialize the exact Python distribution and then the 28 wheels in
   bytewise filename order. Reject archive links, duplicate members, path
   escapes, build hooks, setup execution, dependency resolution, entry-point
   wrapper generation, and undeclared generated bytes.
5. Normalize permissions and ownership, then perform the complete file,
   distribution, metadata, dependency, native-link, and isolated version probes.
   Probes run with `-I -B`, `PYTHONDONTWRITEBYTECODE=1`, empty stdin, a fixed
   minimal environment, closed extra descriptors, no network, and no user site.
6. Require successful `import mcp` and `import mcp_types`; require
   `importlib.metadata.version("mcp") == "2.0.0"` and
   `importlib.metadata.version("mcp-types") == "2.0.0"`. Import any module
   needed by `mcp_server.py`'s eleven-tool construction and reject a path outside
   the staged root. Rewalk the tree and require no byte or inventory change.
7. Generate the canonical `RuntimeManifest` from observed staged bytes, compute
   its digest, require the derived final `R` to be absent, and set the journal to
   `STAGED`. Fsync every regular file bottom-up, then every directory bottom-up.
8. Atomically rename the staging directory to derived `R`, fsync
   `T/runtimes/sha256`, and set the journal to `RENAMED_UNATTESTED`.
9. Reopen `R` from the trusted parent, repeat the complete walker and probes at
   the final path, and compare the recomputed manifest byte-for-byte.
10. The distinct attestor independently repeats step 9, signs the manifest
    digest, and atomically publishes manifest, signature, then attestation.
    Each file and parent directory is fsynced; attestation is published last.
11. Reverify all sidecars and `R`, set the journal to `ATTESTED`, fsync, and
    emit one creditless install receipt naming every object digest.

Installation uses only exact archive members. If a future implementation uses
an installation library such as pip, that library and its complete dependency
closure must already be part of the frozen Python bootstrap, its exact version
and bytes must be authorized, and its argv must include the semantic equivalent
of `--no-index --no-deps --require-hashes --only-binary=:all:` over direct
content-addressed wheel paths. A resolver, download, build, or cache search is
always fatal regardless of flags.

## 9. Signature and attestation law

The manifest signature is Ed25519 over:

```text
"FOUNDATION/MCP-RUNTIME-ATTESTATION/V1\0" ||
hex_to_bytes(runtime_manifest_sha256)
```

The raw 32-byte Ed25519 public key, its SHA-256, key ID, custodian identity, and
allowed use are frozen in `InstallAuthorization` and later in the reviewed
launcher/dispatcher deployment manifest. The detached signature is exactly 64
bytes. The private key is unavailable to the installer and runtime processes.

`RuntimeAttestation` contains the runtime/input/authorization/manifest digests,
signature digest, exact host tuple, custody UID/GID, contract-review receipt,
input-review receipt, installer identity, attestor identity, all probe outputs,
complete rejection/control results, transaction journal digest, final walker
digest, and `scientific_credit=false`, `execution_authorized=false`,
`promotion=false`.

A signature proves only that the holder of the named key signed one digest. It
does not prove upstream package correctness, absence of malicious code, host
security, builder independence, OS-boundary strength, MCP behavior, scientific
validity, or capability. Those claims require their own reviews and tests.

## 10. Crash recovery, rollback, and idempotency

The authorization digest is the transaction id and idempotency key. The journal
is append-by-atomic-replacement and may move only:

```text
PREPARED -> STAGED -> RENAMED_UNATTESTED -> ATTESTED
         \-> FAILED_CLEAN
STAGED   \-> FAILED_CLEAN
RENAMED_UNATTESTED -> QUARANTINED
```

Recovery always acquires the same lock and recomputes state from disk:

- before rename, a staging tree is deleted only after descriptor ancestry proves
  it is the exact transaction path; deletion is no-follow and parent-fsynced;
- after rename but before attestation, the root is never consumed. It is either
  fully reverified and the same transaction continues, or atomically renamed to
  the derived quarantine path and parent-fsynced;
- a manifest or signature without the final attestation is incomplete and
  cannot make the runtime visible;
- `ATTESTED` is returned idempotently only after complete revalidation;
- a different authorization targeting the same manifest may return the existing
  valid runtime only if its input, authorization-policy, and attestation linkage
  explicitly permit reuse; it never overwrites it;
- a valid published runtime is never repaired in place. Drift creates a failure
  and requires a new content identity and authorization.

Cleanup failure is terminal and remains journaled. A later operator may run only
the separately reviewed recovery action for the exact transaction. Broad globs,
recursive deletion from an unresolved path, best-effort cleanup, and silent
retry are forbidden.

## 11. Launcher and dispatcher consumption

The future LMWORK-0033 implementation must extend, not weaken, the current
launch chain. Before importing repository code or invoking `execve`, the trusted
MCP launcher and trusted dispatcher must each:

1. bind the actual executing launcher/dispatcher file, not a repository copy:
   absolute canonical path, regular non-symlink, single link, custody ownership,
   non-writable mode, open descriptor, SHA-256, byte count, and deployment-
   manifest membership;
2. derive `G`, `T`, the manifest sidecars, and `R` themselves;
3. accept only a reviewed runtime-manifest digest from the trusted deployment
   binding, never a Python path or runtime root from a caller;
4. verify the Ed25519 key anchor, signature, attestation, complete manifest,
   file tree, distribution graph, Python executable, and final isolated probes;
5. bind `mcp_server.py`, `foundationctl`, requirements lock, Git, ripgrep,
   dispatcher, executor, and client configuration to the same deployment
   manifest and recompute their bytes;
6. derive `FOUNDATION_MCP_PYTHON_SHA256` and every propagated runtime identity
   from the verified manifest. Environment values are comparisons, not truth;
7. eliminate `PYTHONPATH`, user site, ambient package paths, alternate Git roots,
   and caller-selected config before launching `R/bin/python3.12 -I`;
8. hold verified descriptors or recheck file identity and bytes immediately
   before the platform's exact execution primitive; any unverifiable TOCTOU
   window is a declared host-boundary blocker, not a warning.

The dispatcher's production CLI still accepts only one 64-hex request ID. It
derives request, raw, receipt, lock, coordination, and runtime roots from `G`.
It revalidates clean symbolic `main`, exact HEAD/tree/blobs, live unexpired
claim, sealed request, launcher/runtime/deployment identities, and executor v1.7
immediately before launch. Duplicate dispatch and crash recovery are
idempotent; no runtime receipt can be replayed as run authority.

The launcher must expose exactly the existing eleven tools and retain isolated
mode. Runtime installation grants no new tool, identity argument, shell,
filesystem authority, execution authority, theorem status, evidence, or credit.

## 12. CI provisioning boundary and LMWORK-0033 successor

Repository CI verifies and consumes; it does not provision. No local test,
`ci/check.sh`, developer convenience command, or LMWORK-0033 builder may install,
download, resolve, repair, or select this runtime. An external CI image or host
may provide the exact attested `T` tree only through a separately reviewed
custody/provisioning step that reproduces this contract and emits its receipt.

Once LMWORK-0033 makes the runtime mandatory:

- absence, wrong canonical root, invalid signature, incomplete manifest, tree
  drift, wrong Python patch, wrong wheel, or extra/missing file fails CI;
- `FOUNDATION_MCP_PYTHON` cannot make a test authoritative and cannot select an
  alternate interpreter; legacy conditional skip is removed;
- CI records the manifest, attestation, launcher, dispatcher, server, lock,
  Foundation commit/tree, and integration-result digests;
- CI exercises the real stdio process and all eleven tools, including the
  `registered_run` request-seal path, without executing the sealed request;
- the integration must be non-skipping and must retain every creditless and
  non-promoting assertion.

The only lawful successor sequence is:

1. fresh FATAL-capable review of this exact contract;
2. separate registered input-custody work freezing the concrete Python archive,
   executable digest, 28 wheel records, dependency graph, installer identity,
   attestation key anchor, and authorization;
3. fresh custody/software review of those exact bytes;
4. separate registered installation execution, with no MCP or science launch;
5. fresh attestation review of the resulting content-addressed runtime and
   install receipt;
6. only then, LMWORK-0033 implements the manifest checker, launcher/dispatcher
   self-binding, mandatory CI path, and receipt publication;
7. fresh software and custody review of LMWORK-0033 before any canary.

Until step 5 exists, LMWORK-0033 cannot honestly pass its mandatory eleven-tool
stdio integration. This work does not close LMWORK-0033 or LMWORK-0023.

## 13. Mandatory hostile cases

A fresh reviewer and later machine checker must reject at least:

1. the observed Python digest, a system Python, or a cache path treated as trust;
2. Python `3.12.x` accepted without exact `3.12.10` and executable identity;
3. an sdist, unlisted wheel, wrong wheel tag, unhashed archive, metadata/hash
   mismatch, missing dependency edge, extra package, or missing package;
4. wheel resolution, download, index contact, DNS/socket attempt, build hook,
   editable input, entry-point generation, or undeclared installer dependency;
5. an installed extra file, omitted file, changed mode, wrong owner, ACL/xattr,
   symlink, hard link, case collision, path traversal, mount crossing, or native
   dependency outside the allowlist;
6. a partial stage, stale journal, final root without attestation, signature
   without manifest, manifest replayed at another root, or valid root repaired in
   place;
7. caller-selected `FOUNDATION_MCP_PYTHON`, trust root, runtime root, config,
   request root, storage root, receipt root, or cleanup path;
8. launcher hashes the repository template while executing another copy, a
   symlinked launcher, or changed bytes after verification;
9. dispatcher/runtime/launcher/server/lock identities from different deployment
   manifests or authority commits;
10. import succeeds through ambient site-packages, `PYTHONPATH`, user site,
    Homebrew libraries, cache files, or worktree-native objects;
11. duplicate install or dispatch publishes different bytes, overwrites a valid
    result, loses cleanup state, or emits two receipts;
12. CI skips when the runtime is absent, provisions opportunistically, or runs
    fewer than the exact eleven stdio tools;
13. a runtime/install receipt is accepted as request execution, evidence,
    theorem status, integration, capability, promotion, or scientific credit;
14. the same actor authors, installs, attests, and reviews the generation;
15. any predecessor command-center, request-sealing, executor-v1.7, clean-main,
    claim, OS-boundary, or non-promotion requirement is weakened.

## 14. Hard stops

Stop before installation if any concrete Python executable digest, upstream
bootstrap provenance, wheel filename/hash/size/tag, dependency edge, installer
identity, signing key, host custody identity, transaction argv, or expected file
rule is not frozen by a fresh reviewed authorization. Stop after installation
if any probe, full-tree recomputation, signature, fsync, cleanup, or independent
attestation is incomplete. Stop before LMWORK-0033 integration if the exact
attested runtime is unavailable at the derived root.

No failure may be repaired by searching another cache, choosing another host
Python, loosening a file rule, skipping an import, changing the lock, permitting
an extra distribution, or running the broker to see whether it works. Such a
change requires a versioned successor contract and fresh review.
