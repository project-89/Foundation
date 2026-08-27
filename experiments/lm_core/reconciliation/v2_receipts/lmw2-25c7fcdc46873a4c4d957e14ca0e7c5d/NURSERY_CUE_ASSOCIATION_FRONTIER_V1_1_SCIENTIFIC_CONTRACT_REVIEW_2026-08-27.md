# Nursery Cue-Association Frontier V1.1 scientific readiness contract Review

Verdict: **PASS**

Review kind: `contract`  
Work: `lmw2-25c7fcdc46873a4c4d957e14ca0e7c5d`  
WorkSpec: `f3d9c0f43bec62ddf83207656c680374e92b0a80cf3a8e31fb8062e0f82dea04`  
Candidate: `045e96410146831534fdb8b16b4bba72b5dc0660b82577525b2d7f4d6ab37e9d`  
Candidate commit/tree: `f7ecf99a4ea84f4d927c614247d185593e84b28b` / `963d9e5771860039f67a78baddefb0ab769e91da`  
Closed lineage tip/tree: `cd209497d6970201f505486f584e31eb521b21cd` / `394bcc6f6429ec5e8292476dfecb9a446040823f`

## Scope and method

This was a static custody and contract review only. I inspected the immutable WorkSpec, Candidate, readiness receipt, seven named dependency Decisions, V1.1 design/preregistration, runner custody boundary, registered command, and direct publisher adapter. I did not run tests, checkers, dynamics, scientific seeds, publication, recovery, or a Decision.

## Findings

1. **Dependencies are closed.** All seven exact WorkSpec dependencies exist at the reviewed lineage and have `disposition=complete`: the settled V2 result, publisher source, publisher activation, V1 source activation, P2 rule localization, CRM repair activation, and V1.1 source qualification/protected activation Decisions. The WorkSpec binds their exact Work IDs, WorkSpec digests, and Decision digests.

2. **The scientific command is singular and exact.** The WorkSpec and manifest bind one argv/cwd/environment identity: `RUN_NURSERY_CUE_ASSOCIATION_FRONTIER_V1_1_SCIENTIFIC`, governed mode, exact V1.1 output root, and exact V1.1 lease path. No alternate scientific command is authorized.

3. **Custody refusal is the correct readiness result.** The Candidate adds only the focused readiness receipt `150c57c6009303cdab5baa7897547cc8c76333544e61c0f4e9c4c18a5ad17bb0`. It records exit 2, empty stdout, and exact 87-byte stderr `INVALID_ASSAY: governed scientific execution requires packet-assigned executor custody\n` with SHA-256 `1de403327fc8db433d02807f7d52bf749701e74aa8e541f3c8efa63f94ae6bd7`. The result and lease paths are absent. Thus the producer did not launder readiness into science, convert seeds, claim a lease, or create result evidence.

4. **Executor separation is explicit.** The WorkSpec requires a separate executor and immutable RunReceipt. The author and producer identities differ from the packet-assigned executor role; the later scientific run must be performed by that executor and reviewed independently. This Review grants no executor, result-reviewer, Decision, or integration authority.

5. **Lease precedes seed conversion.** Governed runner order is custody validation, path and environment validation, absence check, lease claim creation, then `scientific_seed_values(executor_custody=True)`. The model rejects conversion without executor custody. The four seed tokens and their commitments remain textual before this boundary.

6. **Time and corpus envelopes are finite.** The preregistration fixes a 480-second internal alarm and an outer timeout no greater than 600 seconds. The governed corpus is exactly `result.json`, `EXPERIMENT_JOURNAL.md`, `output-manifest.json`, and `COMPLETE.json`, with an aggregate ceiling of 5,000,000 bytes. Output-path census, sealed artifacts, and byte ceiling are enforced before successful completion.

7. **The publisher route is direct and identity-bound.** The V1.1 protocol ID has its own direct adapter, exact package/base-package origins, exact schemas, exact output and lease paths, executable-source authentication, validator recomputation, and required completed Decision dependencies. Ordinary result publication must use that direct adapter. The frozen protocol forbids retry; this readiness Candidate authorizes neither recovery nor publication.

8. **The scientific ceiling is narrow.** At most, a later governed four-seed finite simulation may test the activated completion-gated running-mean association across P2-P5 under the frozen arms, gates, thresholds, and terminal order. There is no Lean construction, certified basin, asymptotic recall, learned-write, arbitrary-learning, capacity, generic NPD, topology, growth, biology, Nursery, Living Mind, architecture, safety, rung, or capability credit.

## Attack disposition

- Dependency substitution: resisted by seven exact COMPLETE Decision bindings.
- Producer self-execution: resisted by packet-executor custody refusal before lease and seed conversion.
- Command/environment/path substitution: resisted by one registered argv/cwd/environment and exact output/lease roots.
- Timeout/corpus broadening: resisted by 480/600-second and exact-four-file/5,000,000-byte bounds.
- Result or lease fabrication during readiness: resisted; both are absent and the receipt binds exit/stderr/stdout exactly.
- Publisher/validator substitution: resisted by the direct V1.1 adapter and authority-exact module authentication.
- Retry/recovery smuggling: resisted at this boundary; the frozen assay forbids retry and this Candidate carries no recovery authority.

## Conclusion

The Candidate demonstrates the intended negative readiness boundary without touching scientific state. No P0 defect or scientific-claim invalidity is present in the reviewed contract. **PASS** means the contract may proceed to independent preregistration and software Reviews and, only after those gates, one packet-assigned executor invocation. It is not a scientific result and grants no scientific credit.
