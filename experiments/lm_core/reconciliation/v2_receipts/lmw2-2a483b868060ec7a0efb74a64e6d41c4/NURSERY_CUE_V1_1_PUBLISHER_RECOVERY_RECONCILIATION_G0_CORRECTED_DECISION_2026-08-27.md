# Nursery Cue V1.1 publisher recovery reconciliation G0 corrected Decision

## Disposition

**CORRECTED.** Generation 0 is denied in full. This Decision grants no source
qualification, protected activation, activation, recovery authority or process
entry, publication authority, recovery action, scientific authority, or credit.

The authenticated causal closure is WorkSpec
`24d5002d9c86d17ee40d93a6b8c6e64987de9806908510caef845327e11756d0`,
receipt-only Candidate
`b2c7aa740adba0ca0b9a75b02efa6ccb5954972a2cfc75653a3336f180032840`,
and sole FATAL software Review
`b881e85914093a22cd94efb7c7cd03b554a4aa1b8fba05bc11bf96acda76b3b2`.
The closure validator returns PASS with stage `decision_pending`, clean merge
state, and `publish_decision` as the next action. The sole P0 punch is
`ABSOLUTE_ZERO_CACHE_REJECTS_INHERITED_CONTROL_PLANE_BASELINE`.

## Terminal failure finding

The Candidate changes only its 14,642-byte focused operational receipt, blob
`3f1f0b48eeaa348f72ccc61b61e61ac94053f946`, SHA-256
`88ccece40333a3853658f1db18d2d36b9e20b3e74e05d18cf0c078ecce0bc923`.
That receipt binds command
`QUALIFY_ACTIVATE_V1_1_PUBLISHER_RECOVERY_RECONCILIATION_V1`, exit 1,
empty stdout, and 228-byte stderr SHA-256
`137630b2fc67a5328a9f36c686b73cbb1f3c343301bb1f1762862adc51af01ac`.
The immutable runtime receipt has file SHA-256
`297e78a690e8b6d266a6685d63237e18ed87355e5a8aa46fc43d4d2ba089d95b`
and record identity
`053f2c8b131958e4d623f2ecb6428fd6aca33052a880c440232f17512c7a6a9b`.

The sealed stderr records 37 publisher tests and `OK`; control flow then
authenticates the 10-test V1.1 source contract, recovery-wrapper shape, exact
source identities, unchanged HEAD/tree, and clean Git state. The final command
nevertheless fails because its absolute-zero cache assertion rejects inherited
`command_center/__pycache__` residue tagged for CPython 3.14. Intermediate
47-test success cannot be laundered into a passing registered command, source
qualification, activation, or recovery authority.

## Sole authorized correction

Authorize generation 1 only. It may replace only the terminal absolute
cache-absence predicate with an exact pre/post cache census across the same
three roots. Before its unchanged tests, it must identify every matching entry
by relative path, entry kind, byte length, and SHA-256. The admissible baseline
may contain only inherited entries beneath
`experiments/lm_core/command_center/__pycache__` whose files are tagged
`cpython-314`. Entries beneath the test or V1.1 package roots, CPython 3.12
entries, other interpreter tags, symlinks, and other cache shapes remain fatal.

After all 47 tests and final source/Git checks, the census must be byte-for-byte
identical. Any new, removed, changed, retagged, relocated, or differently typed
entry is fatal. Generation 1 must use a generation-1-suffixed command ID and its
own generation-and-WorkSpec-bound focused receipt path. The G0 receipt remains
immutable. Generation 1 must produce a new WorkSpec, receipt-only Candidate,
independent software Review, and terminal Decision.

## Frozen repair and recovery seals

The correction preserves unchanged:

- donor `5732282ffee0cb5791f0318bd08da9b3c8aa95e7` / tree
  `c83494a4a69860a28ace17d893bf47596f938ab7` and the exact publisher/test
  postimages, including blobs `1f28436290be404829f5860595fe0184307f7f9e`
  and `4466314e0d42d812985d71476165dae96737b117`;
- prior Work `lmw2-cb7eac5133e50807242103ad0d656df9` G0 FATAL Review
  `978611fc68816c794c07afd97ba5f2227d0298f26be1f9d5bbe1e4bbd5435a05`,
  corrected Decision
  `660d37c4606e12d4acc89cc0ab853634346ace4b061d4eeb128726d4fc2d84bc`,
  candidate-less G1 WorkSpec
  `de757cb454f95b12c48557fd3962334cb5c159cf44682fb77ab79ae81f3b73f6`,
  and its closed operational scar;
- preserved scientific Work `lmw2-25c7fcdc46873a4c4d957e14ca0e7c5d`,
  WorkSpec `f3d9c0f43bec62ddf83207656c680374e92b0a80cf3a8e31fb8062e0f82dea04`,
  Candidate `045e96410146831534fdb8b16b4bba72b5dc0660b82577525b2d7f4d6ab37e9d`,
  PASS Reviews `70fdf476e7eb1eb91c3eb00d377a832136a442f30df2ed18c22856c3011a74a6`,
  `8def1c89fc1f170a0cfe731b7fa364e9ec240e94168ea988b13cad19fa012925`,
  and `a070b30eab6288a2c86edf535dd8f420f50601a9b92d87ac9b375af4ce9b4bcc`,
  plus run `20260827T042215Z-ca0e7c5d-run-nursery-cue-associat-4b75fad8`;
- source commit/tree `607a8be21a2e7595bc7f3fd80ecbe920ad28e263` /
  `bbc0f31d873cec683678727bef6288959175b0b7`; runtime receipt file/record
  `60ba79ba96c27e5bf632494cfe43740b42af79a23090eccf478f0ff187410a24` /
  `e4bb5fd4abe356916721b54ac37d3a076a64e3e8e91ef68f11b6df28397d46f3`;
  fence file/record
  `85b0805933e07ec34cb42da78d121565ade48a8844c84bfcf2a7590df3c85357` /
  `735126f86fd00c17d4bc25601aae1b720847354663406d1456a0b82deab057f7`;
  and incident file/record
  `3689403e2760c9c0515e3f6f0c97949a8bcdbfc5d4177c38209c9167382f180c` /
  `1be77b6b9095cba3888779dd15ca9436d5bf491b21f9f256f5e8d8aa06a36da9`;
- COMPLETE, journal, manifest, result, lease, stdout, and stderr SHA-256
  `d00d1032df0e106133305eb1dd58924d444f0d52f6182fe580c580b5dfe98da1`,
  `f887325dc700c00af6102b002064b0552e9c0a588b02a192fc157346aaf89674`,
  `80a5c893dff1653bdd0b59a5b6d6dfec0767eff94e235e2e57386e74a2aa1b9c`,
  `7b71a40e48d3cade0025823f812c36ebe9f73b20f2a8b218dd13d2bbaf53f13d`,
  `c402a7faaf2a17dd8395f5ad11026b24d2347abc1ba05ff40edc09bba7d1dfcc`,
  `1388f3be00c488a26b008575700d7adecd9806dfb8134d36e2ed5e2661031c07`,
  and `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`;
- recovery actor `codex-nursery-v1-1-recovery-operator`, the exact WorkSpec
  recovery argv, 900-second timeout, one-entry consumption regardless of exit,
  all scope/scheduling/role/environment/wall/custody bounds, and every denial
  of retry, rerun, override, source rewrite, seed access, corpus or evidence
  replacement, publication, recovery, or claim escalation.

Nothing in this Decision consumes or grants a recovery entry. Integration
commit and tree are null. The supersession set is empty.

## Ceiling

The G0 claim is denied. Grant no scientific reinterpretation, empirical
finding, learned recall, capacity, generic NPD, biology, Nursery, Living Mind,
architecture, safety, integration, promotion, or capability credit. This
Decision authorizes repair of one cache-provenance predicate and nothing else.
