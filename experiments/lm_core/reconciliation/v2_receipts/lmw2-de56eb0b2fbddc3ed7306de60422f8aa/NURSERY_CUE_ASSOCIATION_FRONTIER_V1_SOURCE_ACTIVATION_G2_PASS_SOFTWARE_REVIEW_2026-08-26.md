# Nursery cue-association frontier V1 generation-2 software Review

Verdict: **PASS**  
Review kind: `software`  
Reviewer: `cue-association-g2-independent-software-referee` / `software_reviewer`

## Exact target and method

This is a fresh independent static Review of Work
`lmw2-de56eb0b2fbddc3ed7306de60422f8aa`, generation-2 WorkSpec
`f9723f4634f722e24ccfb2aecf4ed5a69e9cc4f4e55e3781e30fae523d710abe`,
and Candidate
`eb45c0cea274ecc5e486bd64e9e4045b162e618986e3e5ce56656a0fc2ee66fa`.
It read sealed objects, Git identities, the focused receipt, and the read-only
outer execution receipt and complete streams. It independently recomputed
content-addressed object identities and the frozen source inventory. It ran no
registered command, test, checker, validator, experiment, scientific seed,
publisher, recovery operation, or Decision, and did not mutate `main`.

## Corrected lineage is complete and non-laundering

The three WorkSpecs and both earlier terminal branches recompute to their
stated object digests. Their forward-only chain is:

1. Generation 0 WorkSpec
   `3c77ecea00db579f4cbaecea964ab6dfe72ab9fe21989fb75270ce3b18b03498`
   produced Candidate
   `af5876e3b4640ca8021dff1ce00407d4cf75deea71e620fc0e2aa4db040de149`.
   Review `845672c274a050cc2a0ea6bc2ecb812ec06f11ecf33f88c6070210dc1b564a6a`
   is FATAL because the command rejected inherited control-plane bytecode
   cache residue after its tests. Corrected Decision
   `7f84a9ae48dbe9ee2153fcb975c394087e1b506e455bf00ca0d208684709b149`
   denies generation-0 credit and authorizes only generation 1's exact
   pre/post cache-census repair.
2. Generation 1 WorkSpec
   `460e5f9166eb2070fde6a1758261f9697c3e60a2e60fc9b8be8bda747b123df2`
   names generation 0 as predecessor and the corrected Decision as its
   authority. Its receipt-only Candidate
   `eacebba0a11bb60e0393f80ce622182646d9650a18c115b7ac806d4c1e2119c0`
   is FATAL under Review
   `ce387a0f8487c6edb0e3a56049515aa3bb73118f62acf58f6f177d3623e6c388`
   because the command retained a stale base-preimage assertion after the
   exact donor postimages were already present on its clean authority lineage.
   Corrected Decision
   `2b521d202e8f9b240c3c5fea04697a72211003b95bd8cda3c4417ae93c7b4f25`
   denies generation-1 credit and authorizes generation 2 to replace only the
   stale transplant block with current-postimage authentication.
3. Generation 2 names generation 1 and its corrected Decision exactly. Its
   command performs no transplant or source staging. It authenticates the
   existing donor postimages, takes the inherited cache census, executes the
   three bounded test families, reauthenticates clean current postimages, and
   requires the final cache census to equal the initial census before emitting
   PASS.

No failed-generation test fact is carried forward as current credit. The
generation-2 exit-zero receipt and stream are the sole current execution
evidence.

## Exact sixteen-postimage source seal

Authority commit `a65b3592a7e2eff83a3b44c0f0ecfd342b667e1c`, tree
`30b90bb8d2134095cfea36c11360a4bf13ba6242`, contains the exact postimages
from donor `20634f98ac325dda40def7729fd0d4cd65c6eaff`, tree
`d5de9dd1a2e9cba112c33bb6bb8516844cee5327`. An independent reconstruction
from base `463d8d0f8c4b6c6637f0d13d355825426dd78000` found exactly sixteen paths
and reproduced compact inventory SHA-256
`fee62dc4da794240e47fe227eb7e87f692a62437bbd722ec3b8a1e32fdb4eee2`.
The donor-versus-authority name-only diff over these paths is empty, and each
authority path independently matches the donor's mode, blob, byte length, and
SHA-256:

- `research_registration.py`: 17,672 bytes,
  `c943c12d999bc5a34317bff6708368480ef91941d17821c302bcac849290ac6c`;
- `scientific_result_publisher.py`: 210,789 bytes,
  `e12cb736695602461362e65adaa7b662f9ff202ec81a8131128f62d1e499beb0`;
- `LMHYP-0035.json`: 2,352 bytes,
  `cd284f649b050a9176aadb93f90f3c5a324bd9b9813304f9b119b8662aae00f6`;
- package-local mechanism note: 3,049 bytes,
  `9e06953d78c6d8ccb1b3ada754811fe373a997b9cc001641118ca6d56114aab6`;
- package `README.md`: 1,548 bytes,
  `dd9bcde567d01def4568d5a185db377b25d96281a5eff776cfb71a32ef8a807d`;
- package `__init__.py`: 66 bytes,
  `7d3d68d1603d5798fc111f589b1f53ace63f36eab93b6aff5e19ec428a848ec0`;
- `model.py`: 22,865 bytes,
  `4ca1dc7c6c1eaa39d016a197d27ff477276c06eb4dfd73d37566c1128e26337c`;
- `requirements-science.lock`: 142 bytes,
  `882eb7cf19fe0b588d53623b1d2aa2cbe4cbbf194453637795c79943817c5fca`;
- `runner.py`: 33,263 bytes,
  `cfae7bc36bb0a50398c862411340dc7b20a6003a7603002881cd84030b49fda5`;
- `scientific_preregistration.json`: 7,928 bytes,
  `ccfd93adeb6c80023d15831f89fc41d8548d1879815e82c2f8cbd983bccb8dd6`;
- `source_contract_check.py`: 7,484 bytes,
  `5d44c41aa787bf9325543f3ba6eed7f3e4c15a5b2ca311b62098e1ef0cd27c72`;
- package tests `__init__.py`: 62 bytes,
  `cea824f79fbd83ff826f21e583e70e398afe6ec299c3c609adcbb80937768ef9`;
- `test_cue_association_frontier.py`: 9,200 bytes,
  `47ef8ed1573eb7f6a054605c188cd263b5e7c4d6790b9acbb587ca7d27d9aaba`;
- `validate_results.py`: 30,971 bytes,
  `fafe76332570354d77b91d906663bad6e9625e652cd023eaab55df4571821969`;
- protocol design: 8,396 bytes,
  `d2a229a62ad708ac94ee70fb57982ee8f5ffa3b88cd7ee8d9c6817c9eb9ae6f5`;
- hostile route tests: 14,362 bytes,
  `22255814231a259b90fb37811d79ed31141d4d0d1b2c427d9ed7cda8107bc3f3`.

The packet-local relocation preserved the mechanism-note bytes. The source
surface contains the frozen cue-to-target association mechanism, direct basin
and oracle controls, correct/wrong/no/degraded cue arms, paired training with
teacher fading, autonomous release, an isolated numeric validator, a direct
publisher adapter, and the scientific registration allowlist.

## Receipt-only Candidate and runtime cross-binding

Candidate commit `1a75ddf52db1d9d2c182c936d20a95730f9d47f1`, tree
`8ef1bff4283f1897609a8df96d8297489a31a21c`, is a direct child of the exact
clean authority commit and changes one path only:

`QUALIFY_AND_ACTIVATE_NURSERY_CUE_ASSOC_FRONTIER_V1_SOURCE_G2.operational.json`.

That focused receipt is 9,844 bytes with SHA-256
`e7a70d45b0ac11166a420daf310d13efb51979c392bc4e9e60be3b59da603e2c`.
The content-addressed Candidate independently recomputes to its stated digest
and was published at commit
`9831dd80c28a6b20665c41e065a0f4d1dd41606b`. Its clean-main seal names the
same authority parent/tree and its inventory contains the focused receipt
alone. No source, result, lease, fence, journal, seed, or scientific artifact
entered the Candidate.

The read-only outer execution receipt is 12,390 bytes, mode `0444`, file
SHA-256 `fa86365e11823ccfcae0ea564a209a0c09075c1a21b49d36856c3fa2abb30789`,
and independently recomputes to semantic self-digest
`e3b5f89e6ebb06d26e6e7e76021c6638ccc0af80b09c3932b03d810600745dc5`.
It cross-binds the WorkSpec, authority, command/environment, Candidate and
publication commits, exit code zero, no signal or lifecycle error, clean
terminal Git status, duration `159.430067` seconds, and `credit: false`.
The complete 2,219-byte stdout has SHA-256
`d9720a0a5f7fb7caea79c0d9e5a13bf688c0b1d2ac1097095747eb3a236a7f5b`;
stderr is empty with SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Those identities equal the focused receipt and Candidate bindings.

## Generation-2 PASS facts

The exact command's control flow and sealed stdout establish:

- all sixteen current source paths were authenticated before and after tests;
- the pre-test and post-test cache censuses were exactly equal;
- the synthetic source contract passed all 11 tests using seed `990307` only;
- all 6 hostile direct-route tests passed;
- all 34 already-qualified publisher regression tests passed;
- the total was 51 bounded test invocations;
- `source_qualification`, `protected_activation`, and `activation` are true,
  with scope `exact-sixteen-candidate-postimages`;
- activation is effective only on a later COMPLETE Decision;
- scientific seed instantiation, scientific execution, registration, and
  publication are false; and
- credit remains false.

The direct route requires the exact settled V2 result, publisher-source, and
publisher-activation Decisions by inclusion. A later scientific Work must also
name this Work's eventual COMPLETE Decision as an additional dependency; that
noncircular future digest is then authenticated by ordinary dependency
closure. This Review does not manufacture that Decision or authorize an
experiment.

## Adversarial verdict and boundary

The corrected-lineage substitution, donor-postimage drift, receipt/stream
substitution, cache-baseline mutation, test-credit fabrication, broad write
scope, executable-byte drift, premature scientific-seed access, and
activation-before-Decision attacks were resisted. There are no punches.

**PASS** is therefore warranted for the exact rung-0, credit-false combined
source-qualification and protected-activation claim only. A distinct COMPLETE
Decision may grant both for the sixteen exact postimages without a second
receipt-only activation Work. This grants no scientific execution, empirical
finding, learned recall, CueEntryReceipt, basin certificate, capacity, generic
NPD, growth, biology, Nursery, Living Mind, architecture, safety, or capability
credit.
