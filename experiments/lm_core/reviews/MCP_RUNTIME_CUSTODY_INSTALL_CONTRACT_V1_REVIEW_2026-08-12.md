# MCP runtime custody and installation contract v1 — fresh hostile review

**Verdict:** `FATAL` · **Review kind:** `built_rig` (static custody/install-contract review only)

**Exact review object:**

- Work: `LMWORK-0034`
- Submitted HEAD/tree: `fb441a798d2f537b37bde7ed9eb8cafbef8d3ec5` / `1036907eaeb0a5fbf4760ddb6a8f23a230e7a549`
- Source commit/tree: `9a997fafb914bcf3b8b4d0b957e1cebcc29b9982` / `4e0876404fca50cc444d3febf7136e917013ea5d`
- Authority commit/tree: `f2b94abe776b29b30e39a79a16f549637ca6bdef` / `84b107c6deaf358d48ac513753da5613df89c1d0`
- Contract blob/SHA-256: `eb4c6a529c046a450592bab442105d93e41e3c3a` / `46f28bf24c2b12235698af9cd0a151b229dd2663bc0c88f5af89e626053f0e57` (30,098 bytes; 631 lines)
- Submission event: `20260812T042734Z-LM-CORE-RIG-decision-ac04f7f5488e`
- Session: `20260812T043612Z-fresh-lm-core-software-referee-483ded05`

## 1. Scope, custody, and independence

This was a fresh, FATAL-capable static attack on the exact submitted contract,
its registered work law, the five named predecessor command-center objects, the
current launchers/server, the mandatory integration test, and `ci/check.sh`.
The referee did not author the contract, claim the work, inspect or trust a
cache, install or extract anything, import an optional package, create a venv,
use a network, launch MCP or Docker, execute science, adjudicate, or grant
evidence, integration, capability, promotion, or credit.

The source commit is the single parent of the submission source lineage and
adds only this contract. Its submission descendant adds only the creditless
submission decision, author handoff, and `ready -> submitted` registry edit.
The worktree was clean at the submitted HEAD before review mutation.

The five predecessor SHA-256 identities at contract lines 41–49 recompute
exactly at authority, source, and submission; their Git blobs are unchanged.
The contract handoff identity (blob, digest, bytes, lines, source commit, and
tree) also recomputes exactly. `foundationctl check --strict` passed at the
submission: 30 claims, 19 packets, 738 events, 18 organs, 283 Lean nodes.

## 2. Attacks that the design survives

- The named installed distribution set is exactly the 28 package/version rows
  in the committed lock; the observed host Python and cache are expressly
  denied authority (lines 54–70, 251–305).
- The intended walker rejects symlinks, hard links, non-regular objects, mount
  crossings, path/case/Unicode collisions, ACLs/xattrs, extra or missing files,
  writable objects, native-edge drift, `.pth` injection, caches, and generated
  state (lines 343–384).
- The intended transaction denies resolution, download, build hooks, entry-point
  generation, cache search, and ambient target selection; it checks both MCP
  distribution versions and requires imports to leave a byte-identical tree
  (lines 386–448).
- Staging and final runtime publication are kept on the derived custody tree;
  the design orders file/directory fsyncs, an atomic runtime rename, final-path
  rewalk, and attestation-last visibility (lines 409–440).
- A published runtime is never repaired in place, and incomplete pre-attestation
  roots are denied consumption (lines 476–507).
- The future launcher/dispatcher is required to bind the actually executing
  bytes, not a repository template, and CI is required to exercise all eleven
  stdio tools without the current environment skip (lines 509–565).

These are valuable bones. They do not close the failures below.
## 3. Fatal findings

### F1 — the “frozen” input and authorization are still selection templates

Contract lines 56–70 explicitly decline to approve the only observed Python
digest. Lines 206–235 name future Python fields but supply no distribution
filename, bytes, digest, provenance, signature identity, executable digest,
build ID, Mach-O identity, or probe. Lines 274–305 fix 28 versions but delegate
the one wheel filename, byte count, digest, tags, embedded metadata, native
members, and every evaluated edge. Lines 111–120 likewise leave the installer,
argv, environment, policy digests, UID/GID, key, and receipts uninstantiated.
Lines 567–576 expressly move all concrete choices to a successor.

That contradicts the registered handoff requirement to bind one exact Python
identity and every resolved wheel/edge, and triggers the stop at registry lines
3792–3795: exact runtime, wheel closure, transaction, cleanup, or recovery may
not remain a builder choice. The 28 names are a bill of materials, not 28
archive identities or a dependency graph. No reviewer can presently test tag
compatibility, `Requires-Dist` marker evaluation, RECORD transformations,
native edges, or complete offline closure.

### F2 — the four “exact” immutable objects have no exact shared grammar

Lines 86–126 require `schema_version`, a type-specific domain, a digest, exact
top-level shapes, and no extra key, but the displayed input/authorization
shapes omit `schema_version`, domain, and digest fields and instead contain an
undefined `schema`. Only `RuntimeManifest` receives an exact digest formula
(lines 175–180). `RuntimeAttestation` never receives a closed shape or digest
formula (lines 464–469). Review receipts are untyped; transaction and rejection
policy hashes name no canonical object, path, or bytes.

The nested records, sort/equality rules, full PEP 508 marker environment,
selected extras, macOS deployment target/tag order, normalized wheel output
mapping, probe-output encoding, and journal schema are also unfrozen. In
particular, line 355 says normalized final bytes were frozen in authorization,
but the exact authorization shape has no field that can carry them. Two honest
implementations can therefore produce different object digests and installed
trees while each claiming conformance.

### F3 — canonical-root discovery is caller-selectable and bootstraps in a circle

Lines 130–147 invoke `git rev-parse --git-common-dir` without an authenticated
starting repository descriptor or fixed `-C` directory. Git discovery consumes
ambient current directory and Git environment; starting in another clone or
repository yields another `G` and therefore another allegedly sole `T`. The
text forbids this influence but does not remove it.

Worse, the expected digest and path of the “trusted, digest-bound Git” executable
occur in none of the four immutable object schemas. Verification of the
authority descendant and review receipts then depends on the repository chosen
by that unanchored Git. Launcher lines 519–526 defer the expected Git/runtime
identities to an undefined trusted deployment manifest, whose schema, path,
issuer, signature, and bootstrap verifier are absent. The child objects under
`T` cannot authenticate the tool and repository used to discover their own
parent.

### F4 — the attestor signs the manifest, not the attestation

Lines 450–469 sign only
`domain || runtime_manifest_sha256`. The attestation body—which carries host,
UID/GID, installer and attestor identity, probe outputs, rejection controls,
journal digest, walker digest, and review receipts—is outside that signature
and outside the manifest. Its path is keyed only by manifest digest. An attacker
can retain a valid manifest/signature pair while replacing or replaying an
attestation body and its self-declared digest. There is no signed generation,
nonce, root/host binding, freshness/revocation rule, or ABA rule.

The role split is also not enforceable as written. `T` and its mutable parents
are one custody UID's `0700` directories and published objects are owned by that
same custody principal (lines 168–173, 380–384). A distinct OS principal cannot
traverse them; the same principal can chmod and replace its own `0444`/`0555`
objects. No installer, attestor, launcher, or runtime UID/capability/descriptor
handoff law resolves that fork. Procedural actor names do not make an
independent custody boundary.

### F5 — concurrency and recovery do not define one atomic transaction

Step 1 at lines 411–412 opens and holds a lock-file descriptor but specifies no
exclusive kernel locking primitive, nonblocking result, stale-lock law, or
crash release. A filename is not a mutex; two installers can hold descriptors
to the same inode and race the journal/stage.

Preflight step 6 (lines 406–407) requires checking `R` and every sidecar before
`runtime_manifest_sha256`—and therefore `R`—exists; the digest is first computed
at step 7 (lines 429–431). No exact journal schema maps authorization to that
later digest. The attestation records a journal digest, but the installer
changes the journal to `ATTESTED` after attestation publication, with no rule
stating which journal generation was attested.

The reuse branch is internally impossible: the manifest includes
`install_authorization_sha256` (line 322), so a different authorization changes
the manifest digest and `R`, while lines 498–500 claim it may target the same
manifest. The closed authorization shape has no reuse-permission field anyway.

Atomic rename is not specified as no-clobber for the runtime or sidecars;
ordinary rename may overwrite. Manifest, signature, and attestation are three
separate publications with no signed generation pointer. The install receipt
has no schema, canonical path, exclusive publication rule, or exactly-once
recovery law. Quarantine collision and a crash between any of those cuts remain
implementation choices, so duplicate/replay/partial-publication attacks are
listed but not mechanically decided.

### F6 — offline CI and the mandatory successor still have no trust-bearing path

Line 401 permits an unspecified “network namespace or OS sandbox” on Darwin,
while the actual policy bytes and verifier are absent. Hash flags do not deny
sockets, DNS, proxies, subprocesses, or network filesystems. The future builder
must choose the enforcement mechanism that this contract was required to
freeze.

Lines 548–552 prohibit repository CI from provisioning while requiring an
external image/host to provide `T`; however `T` is beneath the Git common-dir of
the particular checkout selected by the circular bootstrap above. No exact
pre-checkout anchor, post-checkout custody step, mount, deployment manifest, or
receipt-consumption protocol bridges that gap. In the submitted registry,
`LMWORK-0033` is already `ready` and does not depend on `LMWORK-0034` or any
registered custody/install/attestation item. The current integration still
accepts caller `FOUNDATION_MCP_PYTHON` and skips when absent. Prose sequence
lines 567–579 neither gates that work nor supplies the runtime, so this exact
contract does not yet unblock a mandatory eleven-tool stdio run.

## 4. Minimum versioned repair

Preserve v1 and issue a reviewed v1.1 descendant that:

1. binds concrete, committed `RuntimeInputManifest` and `InstallAuthorization`
   objects: exact Python archive/executable and all 28 wheel archives, metadata,
   tags, marker environment, dependency/native edges, output mapping, installer,
   policies, identities, argv/environment, and key anchor;
2. supplies closed JSON Schemas for every nested object, exact domain bytes and
   digest exclusion rules, policy/journal/receipt schemas, canonical ordering,
   and bytewise equality rules;
3. breaks root bootstrap with a separately authenticated deployment anchor that
   binds the Foundation common-dir descriptor, sanitized Git discovery
   environment, Git executable bytes, authority objects, and verifier before
   consulting any child under `T`;
4. signs a domain-separated digest of the complete attestation body, including
   manifest/authorization/input, root and host generation, probes, controls,
   journal generation, nonce, and walker; add replay, revocation, and ABA law;
5. freezes enforceable OS-principal/capability and descriptor handoffs so the
   installer cannot write attestor publications and the runtime cannot mutate
   custody, while the attestor can traverse only what it must read;
6. specifies an actual exclusive lock, closed journal transitions, known
   authorization-to-manifest mapping, no-clobber publication, signed visibility
   point, exact receipt, and crash outcome at every cut;
7. freezes the Darwin offline-enforcement mechanism and registers the custody,
   install, attestation, CI provisioning, and LMWORK-0033 dependency chain before
   making the non-skipping stdio gate mandatory.

## 5. Disposition

`FATAL` is required because this exact document is a strong threat catalogue
wrapped around uninstantiated inputs and unauthenticated bootstrap objects. A
later custodian or builder would still choose the bytes, graph, policy, root
anchor, lock semantics, attestation authenticity, and CI bridge that determine
whether the runtime is trusted. Those are the contract, not implementation
punches.

No v1.1, input manifest, authorization, installer, attestation, runtime,
launcher/dispatcher change, CI change, adjudication, or registry transition was
created by this referee. The verdict grants no installation or execution
authority and no scientific or lifecycle credit.
