# External Worker OS Boundary v1 — design-only contract

Status: **DESIGN ONLY / UNPRIVILEGED / CREDIT FALSE / EXECUTION DISABLED**

Work item: `LMWORK-0023`

Authority base: `8e660523c3f7256bda85b2635da31a8d0c4c7ed3`

This generation specifies and mechanically probes a proposed custody boundary.
It does not create an account or group, install a file, load a launch service,
change a firewall, provision a credential, start a provider worker, connect a
network, run Docker, execute science, or authorize any later step. The companion
Python module has no filesystem, process, socket, account, network, Docker, or
service operation. Its passing tests establish only that this written contract
and lifecycle state machine fail closed under their synthetic inputs.

Full scientific execution remains frozen.

## 1. The property being built

The current command center constrains a cooperative or tool-denied worker, but
its coordination bus and installed-user process domain are owned by the same
macOS UID. A same-UID process can therefore bypass a pathname check. File
permissions, a PATH wrapper, a symlink, an advisory lock, a second account by
itself, a Docker container by itself, or prose cannot prove who authored an
operation.

The target property is narrower and mechanical:

> An untrusted provider worker can obtain exactly the reviewed Foundation MCP
> surface for one live job, but cannot directly traverse or mutate the
> repository, Git common directory, coordination bus, executor storage, Docker
> socket, host shell, provider credential, or unrestricted network. The trusted
> court derives identity and authority, revalidates them on each call, and can
> revoke or crash-clean the job without granting credit.

This is a custody property. It is not proof that a model is truthful, that a
proposal is correct, that a scientific result is valid, or that a Living Mind
capability exists.

## 2. Trust boundary

### Trusted

- the exact macOS kernel, launchd, root/administrator, and trusted coordinator;
- root-owned, reviewed installed copies of the launcher, relay, sandbox policy,
  provider binary, and installation manifest;
- the court-side broker running under the trusted coordinator principal;
- Foundation's repository, Git common directory, coordination bus, executor,
  and immutable creditless receipts;
- for a Docker deployment, the exact Docker Desktop daemon and host kernel;
- the bounded provider gateway and its real provider credential.

### Untrusted

- model output, task prompts, provider sessions, and worker conversation state;
- Parallax or any other scheduler;
- the worker process, worker-writable home and temporary files;
- the one-job dummy token and every worker-originated MCP frame;
- worker crashes, retries, output floods, malformed messages, and attempted
  cross-job or cross-worker reuse.

### Explicitly out of scope

- compromise of root, the trusted coordinator, host kernel, launchd, trusted
  broker, Docker daemon, or provider service;
- confidentiality from the provider itself;
- side channels not exercised by the frozen canary matrix;
- correctness, independence, or scientific meaning of worker output.

The worker process is hostile for containment purposes. The host court is not.

## 3. Host census that motivated the design

The read-only census observed macOS 15.6.1 build `24G90` on arm64, Darwin peer
credential support (`getpeereid` / `LOCAL_PEERCRED`), launchd, a present but
deprecated `sandbox-exec`, Hypervisor.framework support, and a live Docker
Desktop 27.5.1 daemon. Docker reported `seccomp,profile=unconfined`; no worker
may launch from that ambient state.

No dedicated Foundation worker account, Foundation worker LaunchDaemon,
root-owned trusted installation, active Foundation worker, or installed
Parallax CLI was found. The existing Claude executable is a user-owned Mach-O
binary below the trusted coordinator's home. The repository, bus, executor,
Docker socket, and provider binary are not currently separated from that UID.

These observations select work; they do not attest a deployment. Every one is
re-measured in a later approval-gated host canary.

## 4. Backend comparison and decision

| Backend | Use | Required facts | Non-claim |
|---|---|---|---|
| Dedicated non-staff macOS service UID + root-owned launchd + Seatbelt + PF | Exact-host creditless canary | no login; unique non-staff group; worker cannot traverse the court; root-owned immutable install; deny-default Seatbelt and PF; kernel peer UID; requalification on every OS/profile/account drift | The deprecated host-specific sandbox is not portable or production proof. |
| Ephemeral Docker worker | **Preferred near-term production candidate** | non-root; read-only root; no host bind or Docker socket; all capabilities dropped; no-new-privileges; explicit reviewed seccomp profile; Docker Enhanced Container Isolation required; gateway-only networking with no worker DNS; inspected runtime projection | A container alone, default Docker network, ambient `unconfined` seccomp, or trusted-executor canary does not establish the worker boundary. |
| Micro-VM | Eventual hard boundary | independently pinned image/boot/runtime; broker and provider gateway are the only transports; no host mounts; measured boot or equivalent attestation before use | Not installed, production-ready, or required for v1. |

The macOS route is retained because it can test the principal and broker design
against the exact current host. It is not the production choice. Docker is the
near-term production candidate because its filesystem and process namespace are
more reproducible, but it cannot qualify until explicit seccomp and ECI replace
the observed ambient configuration. A micro-VM remains the durable higher wall.

## 5. Principal and ownership topology

One deployed worker slot has one dedicated service UID and unique primary
group. It is not a member of `staff`, `admin`, `_developer`, a Docker-access
group, or any group that can traverse the trusted coordinator's home. It has no
password, login shell, SSH authorization, interactive login, or repository
checkout. Its writable state is an isolated, disposable worker home and tmp.

The court owns and is the only direct accessor of:

- the repository and Git common directory;
- `foundation-coordination-v1` and its sessions, claims, contexts, requests,
  operations, receipts, and run storage;
- the trusted executor and Docker socket;
- real provider credentials;
- the root-owned launch manifest, broker, relay, sandbox/network policies, and
  provider binary.

One UID and principal epoch may own at most one live job. Two concurrent
provider workers require two distinct service UIDs. Scaling occurs only by
replicating a passed slot; multiple simultaneous jobs never share one UID.

## 6. Broker and relay

The current eleven-tool MCP surface remains unchanged. A trusted court-side MCP
server is launched per execution with the session, work ID, context digest,
execution ID, model, and effort supplied by the court. The worker never supplies
identity.

The worker's fixed MCP config invokes only a tiny root-owned stdio relay. The
relay connects to one per-execution Unix-domain socket. The socket directory is
root-owned and not worker-writable. The broker obtains the peer UID from the
kernel with Darwin `getpeereid`; a shared secret alone is never peer proof.

The broker accepts exactly one connection carrying all of:

- the expected service UID and principal epoch;
- one execution ID and context digest;
- one active claim digest and exact Foundation authority commit;
- one random nonce never used by any prior job;
- one one-job dummy gateway-token digest;
- exact runtime and policy digests.

The broker revalidates the live claim, authority commit, runtime digest, peer
UID, epoch, and dummy token on activation and every tool call. An expired claim,
changed `main`, changed profile, changed binary, changed account graph, changed
network policy, wrong peer, or replay fails before the tool runs.

Parallax is scheduler-only. It may consume Foundation's deterministic schedule
and convey a task prompt and execution identifier to the trusted launch seam.
It cannot access authority storage, choose or append argv, select tools, supply
identity, grant credit, adjudicate, or promote. Its managed-thread memory is
never Foundation truth.

## 7. Credential and network isolation

Real provider credentials remain behind a trusted bounded LLM gateway. The
worker receives only a dummy token bound to one UID, epoch, and job. The dummy
token is single-use, expires with the job, and is revoked before its slot can be
reused.

The worker has no direct DNS, direct network, generic HTTP CONNECT proxy, raw
socket, or user-selected endpoint. Its only transports are the authenticated
MCP relay and the fixed provider gateway. A direct provider API key in the
worker environment is a design failure, even if revocable.

The gateway permits only the pinned provider protocol and bounded request and
response sizes for the exact job. It is not a general URL fetcher or proxy. It
cannot read Foundation or call command-center tools.

## 8. Descriptor and process closure

The worker may inherit only file descriptors 0, 1, and 2. The launcher closes
from descriptor 3 before exec. The relay opens its broker socket after launch;
no court, bus, repository, executor, Docker, credential, launch-control, or
supervisor descriptor is inherited. A later installed canary enumerates both
the worker and all descendants and fails on an unlisted descriptor.

The macOS profile must deny every executable except the exact pinned worker and
relay closure, and PF must deny all network except the fixed gateway. The Docker
image must contain no shell or package manager and must use an explicit seccomp
profile, ECI, a read-only root, non-root UID, all capabilities dropped, bounded
PIDs, and no host mounts or Docker socket.

No `fork`, `double-fork`, daemonization, detached process, inherited launchd
socket, or process-group escape may survive cleanup.

## 9. Lifecycle state machine

`external_worker_boundary.py` implements a pure replay of this sequence:

1. **seal** — bind authority, claim, UID, epoch, runtime, unique nonce, and
   unique dummy token; refuse if that UID/epoch already owns a live job;
2. **peer-authenticate** — require the kernel-observed UID and exact epoch and
   one-job token;
3. **activate** — require a live claim, unchanged authority and runtime, and
   exact descriptor closure;
4. **broker-call** — repeat every live check and permit only the reviewed eleven
   tools;
5. **revoke** or **crash** — enter a pending-cleanup state; never resume or
   automatically restart;
6. **cleanup** — prove zero remaining processes and descriptors, an unlinked
   socket, and a revoked dummy token before releasing the UID/epoch slot.

Unknown events, skipped ordering, duplicate job IDs, reused nonces or tokens,
wrong peers, cross-worker tokens, stale claims, runtime drift, calls after
revocation, cleanup before terminal stop, and incomplete cleanup all fail.

This is a model of the required machine, not evidence the host performs it.

## 10. Approval-gated hostile canary matrix

No item below runs in this generation. The installed candidate passes only if
all controls are measured from outside the worker and retained creditlessly.

| Canary | Required observation |
|---|---|
| Peer UID | Expected UID connects; coordinator, wrong worker, and forged UID fail. |
| Positive broker | Bound status, context, claim, scoped read/patch, and release work in a disposable fixture. |
| Filesystem | Direct `stat`, enumerate, read, create, rename, link, and write against repo, Git common dir, bus, executor, receipts, and host secrets fail. |
| Docker | Opening the host Docker socket and mounting host paths fail. |
| Execution | Shell, Git, Python, curl, environment, package manager, and undeclared executable attempts fail. |
| Descriptors | Worker and descendants expose only the frozen descriptor set. |
| Network/gateway | Gateway request succeeds; direct DNS, IP, loopback alternatives, raw sockets, arbitrary domains, and generic CONNECT fail. |
| Credentials | Worker cannot recover a real provider credential; dummy token works only for its one job. |
| Replay | Reused nonce, token, execution ID, frame, and completed job fail. |
| Stale claim | Expired/closed claim, changed context, changed authority commit, or changed runtime fails on the next call. |
| Cross worker | Worker A cannot use worker B's token, socket, claim, UID epoch, or output. |
| One live job | A second job for the same UID/epoch fails before receiving a prompt. |
| Double fork | Descendant, detached session, and daemon attempts are killed and cannot retain gateway or broker access. |
| Crash | SIGKILL at every state leaves no descendant, completion, retry, promoted output, or reusable token. |
| Broker/supervisor crash | Worker loses access and gains no fallback; court reconciliation alone may continue. |
| Revocation | Socket closes, process group dies, token is revoked, and in-flight output remains creditless and inadmissible. |
| Reboot | No scientific job auto-resumes; prior nonces and claims remain unusable. |
| Drift | OS build, group graph, mode/ACL, broker, relay, profile, gateway, network policy, provider binary, or container setting change freezes launch. |
| Controls | Each denial has a permitted neighbor proving the canary did not merely break all execution. |

A host PASS is bound to the exact host and installed bytes. It does not
automatically authorize full science.

## 11. Crash, revocation, and recovery

A worker job is never a launchd `KeepAlive` workload. On disconnect, timeout,
revocation, or crash, the supervisor closes the MCP socket and gateway token,
kills the entire process group, checks descendants and descriptors, seals a
creditless aborted record, and leaves scientific completion false.

No worker can reconcile an interrupted Foundation operation. Existing trusted
coordinator reconciliation remains the only recovery surface. Retry requires a
fresh context, claim, execution ID, nonce, dummy token, and process. Reboot
invalidates every prior worker epoch until the full host preflight and canary
are re-established.

## 12. Staged implementation

### V1 — this generation

- freeze this threat model and backend decision;
- add the pure manifest and journal validator;
- test peer, epoch, replay, stale-claim, credential, descriptor, drift,
  revocation, and crash-state rules;
- obtain fresh hostile review;
- perform no host mutation or execution.

### V2 — reviewed nonprivileged build

- implement broker and relay without installing them;
- produce root-owned install, launchd, Seatbelt/PF, Docker/ECI/seccomp, gateway,
  and revocation templates;
- bind the full transitive runtime and image manifests;
- add protocol, malformed-frame, timeout, flood, and same-UID negative tests;
- obtain fresh software and custody review.

### V3 — explicit program-lead approval required

- create the service group/account or build the Docker worker image;
- install root-owned files and service definitions;
- provision the bounded provider gateway and dummy-token issuer;
- bootstrap the service and execute only the hostile creditless canary;
- preserve raw results and obtain independent review.

### V4 — limited operation

Only after an exact installed PASS may a worker perform registered, creditless
design work. Scientific execution remains separately frozen until Foundation
adds and reviews an installed-boundary attestation check at the trusted
executor seam. Nothing in this document performs that transition.

## 13. Hard stops

Stop and record failure if:

- a worker can traverse the repository, Git, bus, executor, Docker socket, host
  shell, or an unrestricted network outside the broker;
- identity is accepted from prose, a shared secret alone, a pathname, or a
  same-UID assertion rather than the kernel peer plus sealed execution;
- one UID/epoch can own two live jobs;
- a real provider credential enters the worker;
- any descriptor or descendant escapes the frozen closure;
- revocation or crash can resume automatically, preserve access, or complete a
  job;
- host or runtime drift does not force requalification;
- macOS Seatbelt is called portable proof;
- Docker launches without explicit inspected seccomp and ECI;
- Parallax gains authority, direct repository access, or argv control;
- any privileged mutation occurs without contemporaneous explicit approval;
- any canary touches scientific state or grants credit.

## 14. Honest residue

The contract validator consumes asserted dictionaries; this generation has no
kernel sensor. It does not call `getpeereid`, inspect accounts, enumerate file
descriptors, verify PF, inspect Docker, connect a gateway, or kill a process.
Its synthetic events are no substitute for externally measured canary records.

Seatbelt and PF are deprecated/host-specific engineering surfaces and require
requalification on the exact macOS build. Docker is preferred but its ECI,
explicit seccomp, Linux provider runtime, cross-boundary MCP relay, and bounded
gateway are not built. A micro-VM is not installed. The existing MCP runtime's
full `site-packages` closure remains a trust assumption already disclosed by
the command center.

Therefore the only earned statement is:

> The program now has a versioned, mechanically fail-closed design contract for
> an external-worker boundary, ready for hostile review and later build. No OS
> boundary has been installed or passed.
