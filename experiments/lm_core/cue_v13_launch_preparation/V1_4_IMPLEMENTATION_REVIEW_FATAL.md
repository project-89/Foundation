# V1.4 initial independent implementation review — advisory FATAL

Coordinator transcription of `cue_v14_implementation_review`, not a canonical
Work Review or scientific launch authorization. Exact reviewed commit:
13004099ccc196265a16300538ecbe9aef4e17a4;
tree 81805fecf340aac24e3f7cee8741ab4069ff3f1b.

## F1: endpoint tolerance counterfeits learned specificity

Inherited endpoint validation accepts a scalar requested-output error within
1e-12 of the raw vector coordinate; comparator flooring operates at 1e-15.
The producer copies the vector coordinate directly, without recomputation.

Independent pure counterexample: learned and both null endpoints all have raw
output vectors [1e-13, 1.0]. Honest scalar errors 1e-13 tie and fail entry.
Changing only the learned scalar to zero passes inherited endpoint validation
and V1.4 transport validation, claims 0.99 advantage against both controls,
and passes the learned entry subgate. This is a validator-chain counterexample,
not proof of a complete governed PASS or corruption in historical results.

Required correction: successor-local finite, nonnegative, nonboolean numeric
scalar exactly equal to the raw requested-distance coordinate, with binding
restored on context exit and a focused regression. Preserve predecessors.

## Surviving attacks

- 289 independent Fraction-reference pairs agreed within float rounding.
- 125 comparator conjunction cases passed with production scorers mocked fatal.
- Actual runner.main CLI dispatch, with build-result and corpus writer mocked,
  bound V1.4 correctly, preserved learned tie failure, applied absolute oracle
  controls, propagated the terminal and restored shared bindings. No synthetic
  trajectory or corpus was produced.
- Static source check passed: 52 source paths, preregistration SHA-256
  78a1220679af65ef03af6289df40130373f0d0dadd01aab96c36083759731390.
- Required null calls, aggregation conjunctions, unchanged dynamics/oracle and
  textual fresh seed identity survived static inspection.

Exact candidate hashes retrieved by reviewer from git show, not later edits:

| File | SHA-256 |
|---|---|
| model.py | 22dd701799d63749f1e1fcbb97c65288c96d905fb387bcee865af70f27f900a4 |
| runner.py | 46fee217daed7b4ccfb197b8da544a5a0edb431885f5de480b9c33b98ec1a5ce |
| validate_results.py | b51553ff2fcc9a21b4e2000145c2ad8486b59217f37b56a44c178470627d88c0 |
| source_contract_check.py | 7b50bad1de39cac7287319771098519cd599e1dc33ed9942d0651df27635edbc |
| tests/test_comparator_successor.py | db5f50043e7d6becc2b76ba6b3a724187d6e7aeff96f8dfda032d9c73e823690 |

Reviewer ran two bounded inline pure probes and static source check, not the
developer ten-test suite. No files, governance, seeds, RNG, training, dynamics,
assays, scientific execution or publication were changed/run. One corrected
recheck remains; this FATAL is immutable.
