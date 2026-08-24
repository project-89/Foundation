# EP V4 source-attestation generation 1 — software review

Verdict: **PASS**

Review kind: software  
Target: Candidate `d6d4d5bd3916a8921b1665954e438650f50652ed41c6fbcaf0c4375afec17353`  
Work: `lmw2-38edeebb227a64b7cf77e34e692b6ca8`  
Active WorkSpec: `7ff6c7c86974b4f28b3d3866c20fc0863f1697088b7c951ef8657f972b221619`, generation 1  
Predecessor WorkSpec: `14c544096da1fa929dc73a0311101e15c668219b257a2fe28bfa3bde7007b4ad`  
Authorizing corrected Decision: `82883e181c2de1ca36a8bab26eaa610ac55070b917de4f100c7451d31b4d7053`  
Producer tip: `58d125face8f4744a7d85dc1a3a49c368c70456f`  
Producer tree: `0312d93959745b850ad32ec99ad99ae1640b956a`

## Scope and method

This is a static-only review of the exact sealed WorkSpec lineage, Candidate,
focused operational receipt, source bytes, source Decision lineage, and durable
failure scars. I did not run the registered attestation, either focused mock
test, a validator, strict/render, readiness, science, or any nonce/reveal path.
I did not inspect or reproduce raw process arguments, raw environment, a nonce,
or a reveal. No legacy handoff and no mutable main state were used as review
authority.

## Frozen claim and complete source scope

The active WorkSpec contains exactly one claim ceiling entry. Its claim ID is
`two-slot-ep-v4-noncircular-authorization-source-successor-only`, with maximum
rung 0. Its write scope contains the receipt directory and all four source paths
required by the frozen runner:

- `experiments/lm_core/two_slot_delay_covariance_v4/README.md`
- `experiments/lm_core/two_slot_delay_covariance_v4/common.py`
- `experiments/lm_core/two_slot_delay_covariance_v4/execution_authorization.schema.json`
- `experiments/lm_core/two_slot_delay_covariance_v4/tests/test_v4_runner.py`

The exact source inventory is, respectively: 7,103 bytes / SHA-256
`8019c1a06a3cdf58070b0b594ae0dcaaba8a6a9352551162b103b755cf14d692`;
67,624 bytes / `c4196de84a4884c079e1bb838c9900cf8925976137440a858c6198c5aa784242`;
7,404 bytes / `65ed231a98a0c81d5157e49eba7241cb29ceb1edd194a941689a52a52513d97e`;
and 36,477 bytes / `d4b40f5c3b837152146ad7646a1bd3511437fcc7e9e57a1966e1464abe418e9e`.
All four blobs at the producer tip are byte-identical to integration commit
`92f53512467678b26088c9a3f6aa335fe55cff78`, the integration commit sealed by
the completed corrected router-source Decision
`8399763b77dbd51cbf3cc1e690b2fdbadb80a41c0b4d621ff78e085cccf78aff`.
`common.py` retains the same exact frozen authorization-successor claim ID.

## Generation-1 correction and scar custody

The decoded generation-0 and generation-1 attestation payloads are 5,486 and
7,718 bytes with SHA-256
`03bcef19947d331b8f40810b44892814d1672fa241a7422686670ac03c033e79`
and `ca77682f4e209dc23ef03d040afe29345d76b2ee50046a4e7ac20b20a542eb62`.
Static comparison shows that the sole failed scientific-007 predicate changes
from the false empty-`credit_effects` assertion to equality with the exact
single deny effect sealed in scientific-007 Decision
`d008a0acbff047aa1a4f757050d9c691b1421f5880f00da1db4333a1734f2b0a`.
The generation-1 additions bind the immutable generation-0 WorkSpec,
Candidate, valid FATAL Review `69096c223ac9312cb00d7de5b05f42a018340edcae1c20f6b64d358334973bab`,
and corrected Decision `82883e181c2de1ca36a8bab26eaa610ac55070b917de4f100c7451d31b4d7053`, and require the latter's exact generation-1
correction edge. They do not rehabilitate or retry generation 0.

The exact disposable pre-registration fixture passed. The real first
generation-1 dispatch then refused before session, activity, command, Candidate,
lease, output, scientific RNG, or RunReceipt creation, exactly as the control
predicted. That refusal is preserved in the 929-byte scar with SHA-256
`cd2b00c929990e8d9a8c4abea7f4b7b6d9f29e370763cdd5b72907b63065c5aa`.
The scar binds generation 1, the active WorkSpec, predecessor, authorizing
corrected Decision, and the required `allow_new_attempt` successor boundary.

The earlier poison Review and blocked-Decision commits
`60f7d5c284fb5caad85c8d9b310e4acf922e06a5` and
`b1e8cef93046970ca6466caec2f8f0544986440d` are not ancestors of the
producer tip. The valid recovery Review
`69096c223ac9312cb00d7de5b05f42a018340edcae1c20f6b64d358334973bab`
and corrected Decision
`82883e181c2de1ca36a8bab26eaa610ac55070b917de4f100c7451d31b4d7053`
are ancestors. This Review
cites no invalid Review object.

## Sealed receipt reuse and Candidate custody

The generation-1 payload binds the already-sealed router receipt at SHA-256
`536130ea1c34803307b041aaee73da4b2450e3db4a9c107d2cdbe4477da21892`.
That receipt records exit code 0, 173 stdout bytes with SHA-256
`f2333fd9571353c13309b68e9e79b5c4a013f3a5e09e9de6127755e42cb460bf`,
and 448 stderr bytes with SHA-256
`b93b55bfda69c9b5ac2367d4729df6be8c1109bb06fdad03917cee81695946be`.
Static inspection finds no test invocation in the generation-1 payload; its
only subprocess reads are bounded Git object/status reads. The two focused mock
tests are therefore reused as sealed evidence and were not rerun.

The Candidate adds exactly one path: its 5,788-byte operational receipt,
SHA-256 `428ac69ef200979f6b0602ad53333f5507d8cf36b7954a9bb864514db8fdd587`.
The receipt records exit code 0, 194 stdout bytes with SHA-256
`ab39e33ed934f55be09daf856cb3726c4f8502082ac2568f6f07f0e7f7ef28a3`,
and empty stderr. Its clean-main seal binds commit
`71f4d537cacc31e581800762f15853c79333923a` and tree
`179c620dddb0e3b0f76131727fc91bce796b3c1a`. Candidate commit/tree are
`6f4ce42a20d0125f0cc146ca093b5c228d092eb8` /
`f6916cf2ff57be7b77dbd8a8bbc426b10942bfc6`.

## Verdict and ceiling

No P0 or scientific-invalidity defect is present. All attacks resisted; there
are no punches. PASS is bounded to rung-0, credit-false custody of this exact
four-path source attestation and its receipt. It grants no envelope, execution
readiness, nonce reveal, seed, lease, output, RNG, RunReceipt, result,
scientific claim, integration, architecture, safety, device, Nursery, Living
Mind, or capability credit. A distinct Decision remains mandatory before this
attestation can be used as a source-successor authority.
