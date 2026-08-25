# Nursery EP readiness source software Review

Verdict: **PASS**

Work: `lmw2-43a143551c8536777f0ad1d064dcd8f5`  
WorkSpec: `c40359e945f88f38ef45f50dd3f802cff9860a79099b9f947ff4ed88ded3740c`  
Candidate: `5b9e6941a2315fc1803e2d58be7c9b6e57c1fedb6e445cb6b06ed032c77619d7`  
Producer closed tip/tree: `dd8ba31263caabfa2a4150d5dbbab469a4894e4c` / `62b512dc9d36bc43e9352d706af4e73e2bdfe882`

## Scope and method

This is an independent static software Review of the fail-closed scientific-readiness repair. It grants no scientific or empirical credit. The Review inspected the exact Candidate lineage, the registered command, the focused operational receipt, the changed source and tests, and the generated control projection. It did not execute the Nursery scientific mode, mint a seed, create a lease, or create a result corpus.

The registered qualification command passed with exit code 0 in 77.194527 seconds. Its sealed stdout reports 68 control tests, two transaction tests, two custody-selector checks, a direct publisher adapter, and `experiment_execution=false` / `scientific_credit=false`. The operational receipt SHA-256 is `4c21b3ff1efce4ef725ace66e98f03eeed8f560d5886c71eab14d35d776cf3a0`; its mode is `engineering_execution`, its worktree status is empty, and its lifecycle error list is empty.

The producer delta from registered authority `def73e8bb23efd639e8b6a7c2aa81896aecc6a01` to closed tip contains exactly three records: the focused operational receipt, the Candidate object, and the producer handoff event. No scientific result, lease, seed, RNG state, or corpus path is introduced.

## Adversarial attacks

### Readiness receipt spends the experiment

Resisted. `candidate_readiness` receipts are excluded from the prior-execution and executed-command censuses. The focused test proves a readiness run can publish its Candidate and a later scientific run of the same registered command remains dispatchable. A later ordinary receipt does enter the one-shot census.

### Builder accidentally executes science

Resisted. Governed Nursery mode queries Foundation's active Work projection before importing NumPy, creating an output directory, loading the seed claim, or constructing RNG state. It selects exactly one active WorkSpec with protocol `NURSERY_EP_ASSOCIATIVE_COMMIT_V1_GOVERNED` and requires actor `foundation-ci`. Builder custody returns exit 2 with `READINESS-REFUSAL`.

### Executor publishes a Candidate

Resisted. Scientific execution without `--no-seal-candidate` remains rejected. The new `--readiness-candidate` mode is restricted to scientific Candidate-producing runs and uses builder custody. Normal scientific execution retains executor custody and seals no Candidate.

### Readiness evidence laundered as a result receipt

Resisted. New operational receipts bind `execution_mode`. The scientific publisher requires `scientific_execution` and rejects `candidate_readiness`. Missing mode is tolerated only for the exact historical EP-V4 protocol family, preserving its already-sealed receipt without weakening new protocols.

### Retry override through readiness mode

Resisted. Scientific `--allow-new-attempt` remains forbidden. The readiness receipt is a separately typed pre-execution artifact rather than a retry waiver. Malformed and partial non-readiness attempts still block replay.

### Ambient argv or unregistered Work substitution

Resisted. The runner does not infer custody from its own argv. It resolves each active Work row to the immutable registered WorkSpec and matches the exact protocol ID. Zero or multiple matching active Works fail closed.

### Hidden science inside qualification

Resisted. The source command runs only the source contract, 68 control tests, and two transaction tests. Its result asserts `experiment_execution=false`, uses no scientific output paths, and the Candidate execution field is null.

### Bulk corpus smuggling

Resisted. The repair does not alter the compact Nursery preregistration ceilings: at most 64 output files and 50,000,000 output bytes. The expected governed corpus remains approximately 36 files / 729 KB, not the prior EP-V4 189,000-file warehouse accident.

## Residual limitations

The readiness mechanism is protocol-specific: the Nursery runner performs the final fail-closed actor check. Other scientific protocols do not inherit that check automatically. The historical EP-V4 missing-mode exception is narrow but remains legacy debt. Neither limitation invalidates this Work's rung-0 source claim.

## Conclusion

PASS with no punches. The exact source bytes implement an honest pre-science Candidate boundary, preserve the one scientific execution, and prevent readiness receipts from being published as results. Credit is limited to the registered source-contract claim. No result, hypothesis support, Nursery capability, Living Mind capability, general continual-learning, or scientific credit is granted.
