# LMWORK-0052 control-plane invariant/cost design review

**Reviewer:** `fresh-lm-core-contract-referee`  
**Role / kind:** packet-assigned `referee` / `design`  
**Work item:** `LMWORK-0052`  
**Submission event:** `20260814T012514Z-LM-CORE-RIG-decision-f297e2844084`  
**Exact submitted tip reviewed:** `9406509abc677bb166a722af543be6b9568f039f`  
**Verdict:** **PASS**

## Review boundary

This is an independent, creditless design review. It evaluates the exact audit artifacts and their custody only. It does not implement an optimization, settle generated projections, authorize semantic weakening, run science, grant credit, or adjudicate the work.

The exact reviewed artifacts are:

| Artifact | SHA-256 | Bytes |
|---|---|---:|
| `experiments/lm_core/reconciliation/CONTROL_PLANE_INVARIANT_COST_AUDIT_2026-08-13.md` | `49e21ebcde96c6a1d820da3ab68c439577ced6b463ba5401932cf5f0cbc713dd` | 37,059 |
| `experiments/lm_core/reconciliation/control_plane_cost_baseline.json` | `f7314547cd09459f9a64c8b5119a4d3721ad226c397be896869821c5970d5bba` | 1,759,829 |

The submission event is content-addressed by `f297e284408444eaf27c27b0c06de8aa7d89aae90568157157daa78bd1c99759`. It binds authority commit `40b9e26fa2b48aa5594d340bb32ce5fc64133236`, claim `20260814T011609Z-LMWORK-0052-58ceb4a8`, context SHA-256 `651a69e60f038da2bec0c863076345f2f06938f2284c270a32a5d0ffdff97360`, and a creditless `submitted` transition. Exact tip `9406509` contains that event and the author's terminal handoff as descendants; the artifact bytes are unchanged from authority commit `40b9e26`.

## Independent checks

### Artifact and measurement binding

- Parsed the machine artifact as strict ordinary JSON and reconciled its human-facing counts.
- Verified all 62 source-inventory rows directly against Git commit `adaeebeeef58fd2c9f5e37005272a60e891ea2bc`: path, blob OID, byte count, and SHA-256 all match.
- Rehashed the external measurement evidence still present at the bound private paths. The harness JSON is `8a8f480cc456de2a1a49a59d68a4252ba95f1066be7d15023c60d9c6f7864b5e` / 1,384,075 bytes; raw NDJSON is `7c69c61d7b096d209ff52fced7ee738a35174c6b940f33bd3af0b7ed289d3b43` / 45,510,376 bytes; transcript is `1bcbbad01c3216615886c6fa2ebe8786a9e4db198d5d94d6c2cae86d04344481` / 1,888 bytes; transcript receipt is `ec6caa78e6ad8faae752077527a447618ca63b186a8b1b9969973a20ff4bc2b1` / 643 bytes.
- Compared the machine artifact's embedded `measurement.full_receipt` to the external harness JSON as parsed objects: exact equality.
- Reconciled the headline measurement: 191 tests, two failures, zero errors, one skip; 1,607.110787708 seconds wall; 72,188 subprocesses; 72,036 Git commands; 153 semantically classified `foundationctl` invocations; 114 observed strict-validator entries; 44 literal `check --strict` requests. The report correctly explains that direct executable count 149 and semantic classifier count 153 use different definitions.
- Verified that the two failures are both disclosed as the same stale `formal_declaration_map.json`, including individual test identities and timings. The report explicitly refuses to call this a green suite receipt.

The measurement is suitable as an exact diagnostic cost observation, not as a controlled performance benchmark. The author correctly leaves cold/warm state, run-to-run variance, semantic bytes scanned, cache hit/miss counts, short RSS peaks, and some instrumentation overhead/coverage as limitations or successor work. No speedup claim is derived from the single run.

### Invariant ledger

The 66 invariant IDs are unique. Every row carries the required predicate, primary concern, incident/adversary, producer and consumer enforcement, radius, structural cost signal, cheapest preserving mechanism, invalidation boundary, positive control, negative mutation corpus, and recommendation. Machine counts reconcile exactly:

| Dimension | Exact census |
|---|---|
| Recommendation | 26 keep; 37 change; 3 pending; **0 remove** |
| Primary concern | 45 scientific validity; 12 repository coordination; 9 multi-agent custody |
| Radius | 20 affected-item; 20 global full replay; 17 historical cohort; 3 live coordination; 4 gate-local; 2 external execution |
| Cost signal | 27 full-replay-high; 17 global-scan-medium; 10 affected-item-low; 6 live-local-low; 5 external-gate-high; 1 unmeasured |

The three pending families—claim shape, claim DAG, and WIP limits—remain enforced. Unmapped assertions are expressly pending rather than implicitly removable. The ledger maps all 38 named validator entry points, 16 schemas, both Foundation test files and 191 tests, and control-plane-facing portions of 287 Living Mind tests, while clearly disclaiming assertion-by-assertion or complete command-call-graph exhaustiveness. That is the correct ceiling for a static family-level audit.

The seven supplied historical wounds are mapped to concrete invariant families. Rows without supplied incident provenance name adversarial mutations instead of inventing history. This preserves the epistemic distinction between an observed failure and a plausible attack.

### No semantic weakening

The report never recommends removing a predicate. “Change” means preserve the invariant while narrowing ordinary radius, sharing immutable indexes, or moving complete replay to named forensic/scientific boundaries. Unknown dependency radii, mutable refs, malformed batches, ambiguous introductions, schema/policy changes, or snapshot drift expand fail-closed to full replay.

The design keeps exact object binding, append-only failures and supersessions, fresh independence, separate execution custody, clean-main fire, and explicit credit decisions. Successor work must bind old and new paths to the same bytes, retain real Git/process/lock/recovery tests, preserve positive and hostile controls, make generated outputs byte-identical, and run old/new shadow equivalence before retirement. The introducing slice may not delete the old path. This is subtraction of repeated machinery, not subtraction of epistemic law.

### Four gates and five objects

The proposed gates are coherent and correctly asymmetric:

1. ordinary engineering uses affected-scope validation but receives no scientific-fire or credit authority;
2. preregistration freezes protocol and requires fresh contract review;
3. scientific execution always consumes clean main, a sealed manifest, separate executor custody, and an immutable run receipt under complete replay;
4. promotion/credit always consumes independent result review and an explicit scoped decision under complete replay.

`WorkSpec → Candidate → Review → RunReceipt → Decision` is defined as a causal vocabulary, not a forced one-of-each pipeline. Reviews can target WorkSpecs, Candidates, or RunReceipts; ordinary engineering does not fabricate a RunReceipt; only a Decision changes accepted scope or credit. The five-object layer is deferred until exact compatibility round trips and custody preservation are demonstrated.

### Forward-only custody and projection disclosure

The audit preserves both the lawful original checkpoint/handoff lineage and its patch-equivalent cherry-pick lineage, then joins them with forward-only merges. The original event introduction at `7ba3570444f77968193f8d167c52fb4dc2fccc43` remains visible. No reset, rebase, deletion, or rewritten history is used to hide the scar.

I independently checked exact author tip `9406509`: strict validation passes at 30 claims, 19 packets, 993 events, 18 organs, and 320 Lean nodes; the formal declaration map is current. The terminal handoff leaves the four deterministic program/Living Mind views stale. At source authority commit `40b9e26`, strict validation passes at 991 events and the formal map is current, while only `generated/living_mind_inventory.json` is stale. These are disclosed lifecycle projections, not hidden scientific or validator changes. They require a later mechanical settlement outside this referee's authority and do not invalidate the exact design artifacts; this review does not settle them or call the submitted tip fully projection-current.

## Verdict

**PASS.** The exact LMWORK-0052 audit is honest about its non-green measured run, binds the available measurement receipts, inventories 66 invariant families without authorizing removal, preserves the custody braid, and offers a coherent four-gate/five-object design with fail-closed expansion and mandatory forensic/scientific replay. Its open gaps appropriately block semantic subtraction. Acceptance is creditless design acceptance only.

No theorem, proof, experiment, scientific evidence, independent-validation, integration, capability, packet, rung, promotion, or execution authority is granted. No implementation or generated settlement is reviewed here. A distinct adjudicator must consume the exact committed PASS event before closing `LMWORK-0052`.
