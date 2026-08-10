# RETENTION PREREG — v1.5 CAUSAL REPAIR (2026-08-09)

This is a versioned amendment to v1.4. It preserves every predecessor byte and
changes only the four causal-closure defects found by the fresh read-only
contract review, plus the exact random-draw and process rules needed to make
those repairs executable. It changes no seed, cohort, arm, threshold, outcome
token, write budget, delay, reader equation, or scientific ceiling.

The reviewed v1.4 object is Foundation commit
`92f24840c4b87d629575da5ac398723c257e6da8`, blob
`f5c5789474249a7da6624d859d92dba64413cf47`, SHA-256
`f5fdf7c5ea627d4ffefbee98a53ffb80481c27b1175ab90cfbcc28ea611c0dab`,
16,060 bytes. No runner, fixture, pilot, or scoring-seed execution existed when
this amendment was written. v1.4 and this amendment jointly govern the run;
where any older version conflicts, the later explicit clause governs.

## 1. Unscaled proposals and lawful common-dose construction

v1.4 incorrectly made each RETENTION `delta K` proposal depend only on its bank
and mask even though the common scale `a` depends on `K0`, `U`, and `Uw`.
Replace that graph as follows.

RETENTION emits two **unscaled normalized proposals**, named `U` and `Uw`:

1. `U` is computed from the correct bank and the target-independent mask by the
   v1.4 Hebbian equation and Frobenius normalization.
2. `Uw` is computed independently from the wrong bank and the same mask.
3. Each proposal write is parented on exactly its corresponding bank read, the
   mask read, and the component-registry read defined in section 3 below.

BODY then reads exact `K0`, `U`, and `Uw`, recomputes the v1.4 functions
`c(U)`, `c(Uw)`, `a_max`, and `a`, and writes both `K = K0 + a*U` and
`Kw = K0 + a*Uw`. **Each** carrier write is parented on exactly those three
reads. All v1.4 numerical aborts are evaluated by BODY on both completed
carriers.

The single shared `a` is fixed before any trial and carries no trial or class
identity. It makes the two geometric writes equal-dose; it does not make the
wrong bank statistically independent of the dose-selection procedure, and no
such stronger claim is allowed.

## 2. Full-vector reader outputs; WORLD owns masking

Every reader output object contains a `prediction` field that is exactly one
finite `float64` vector of length 24. R-FUNCTIONAL also contains exactly
`converged: bool` and `applied_steps: int`; the latter is in `1..5000`, and
`converged` is false exactly when the 5000-step cap is reached without the
v1.4 update test firing. R-DIRECT and theta contain the same two fields fixed
to `true` and `0`. R-FUNCTIONAL and R-DIRECT place the supplied cue phases in
the eight cue coordinates and their predictions in the other sixteen
coordinates. The theta control places the complete final 24-coordinate BODY
phase unchanged in `prediction`.

No reader receives or applies the terminal unseen-site mask. At C5, WORLD reads
the full reader output, the sealed correct bank, the current class entry, and
the current unseen mask; WORLD alone restricts to the sixteen unseen
coordinates and applies the unchanged v1.4 evaluator. Thus the theta reader is
lawfully parented only on the final BODY phase and the component registry.

## 3. Component identity exists before it is read

Before either proposal is constructed, RETENTION writes and seals one C2
`component_registry` object. It contains exactly:

- the writer executable identity and strict stdin/stdout schema identity;
- the R-FUNCTIONAL, R-DIRECT, and theta-reader executable identities;
- the exact interpreter and NumPy identities;
- the v1.4/v1.5 protocol identities; and
- the fixed decoder constants from v1.4.

It contains no seed, bank, mask, cue, class, truth, coupling, phase, score, or
trial result. Its write is parentless and its value is regenerated from the
committed implementation manifest. Every proposal and reader output has one
exact `component_registry` read parent. A missing, changed, late, or
unregenerable registry is `RUN_INVALID`.

## 4. One-shot writer and stateless reader boundary

The expiring C2 bank grant is implemented as a component boundary, not as a
promise that a long-lived Python object forgets.

- Correct and wrong proposal construction use two fresh invocations of a
  writer-only executable. Each invocation receives on canonical JSON stdin
  exactly one bank, the 55-pair mask, and frozen dimensions; emits exactly one
  normalized proposal; and exits before any reader process exists.
- Every arm/trial reader is a **fresh process invocation**. It receives exactly
  the coupling and cue permitted by v1.4, or the full theta vector for the
  theta control, plus public decoder constants. It receives no seed, bank,
  class, truth, unseen mask, schedule, BODY trace, RNG descriptor, prior trial,
  score, or evaluator state. It emits one strict reader-output object as
  defined in section 2 and exits.
- Writer and reader executables are distinct. The reader import allowlist
  excludes the writer, runner, evaluator, replay, and WORLD modules. No module
  global, cache, checkpoint, or process is reused across trials.
- The trusted coordinator mediates state reads, process invocation, and event
  append. It is instrumentation, not the mechanism under test. This boundary
  prevents writer-to-reader cache flow under the reviewed trusted-code model;
  it does not claim hostile-code or OS-level sandboxing.

The implementation manifest freezes absolute interpreter identity, executable
bytes, dependency bytes, canonical stdin/stdout encoding, sanitized
environment allowlist, argv, cwd policy, and empty-network/no-service intent.
Any extra input key, stdout key, nonempty unexpected stderr, nonzero exit,
stateful reuse, or identity mismatch is `RUN_INVALID`.

## 5. Exact random calls and draw order

The v1.4 keyed streams remain unchanged. The executable calls are now fixed:

```text
correct_bank = correct_rng.uniform(-np.pi, np.pi, size=(6, 24))
wrong_bank   = wrong_rng.uniform(-np.pi, np.pi, size=(6, 24))
mask_indices = mask_rng.choice(276, size=55, replace=False, shuffle=True)
for trial_index in range(120):
    cue[trial_index] = np.sort(
        cue_rng.choice(24, size=8, replace=False, shuffle=True)
    )
schedule = schedule_rng.permutation(
    np.repeat(np.arange(6, dtype=np.int64), 20)
)
```

The 276-pair universe is constructed lexicographically before `mask_indices`
is applied; the selected pair list is then sorted lexicographically for
storage. Arrays are materialized as C-contiguous `float64` except integer
indices/classes, which are `int64`. No other draw occurs on any stream.

## 6. Exact object and event closure

For each seed, WORLD writes separate sealed objects for the correct bank, wrong
bank, each of 120 cue projections, each of 120 unseen masks, and each of 120
class entries. A cue object contains only trial index, eight sorted indices,
and their eight target phases. It does not contain the class, unseen values, or
bank. RETENTION writes the mask, component registry, `U`, `Uw`, and the 600
reader outputs (five arms times 120 trials). BODY writes `K0`, `K`, `Kw`, the
initial phase, and the exact 200-step causal BODY trace. WORLD writes 600
terminal score objects.

The exact parent roles are:

- `U`: `bank`, `mask`, `component_registry`;
- `Uw`: `wrong_bank`, `mask`, `component_registry`;
- each of `K` and `Kw`: `base_coupling`, `correct_proposal`,
  `wrong_proposal`;
- each functional/direct output: `coupling`, `cue`, `component_registry`;
- each theta output: `final_phase`, `component_registry`;
- each terminal score: `reader_output`, `truth_bank`, `class_entry`,
  `unseen_mask`; and
- each BODY successor: unchanged v1.4 roles `previous_state`, `coupling`.

No aggregate schedule or cue object may be granted to a reader. Trial indices,
arm identities, output lengths, event counts, and process-invocation counts are
checked by the independent walker. Deletion, duplication, reordering,
cross-trial substitution, component reuse, or any extra parent is
`RUN_INVALID`.

## 7. Purity and precedence clarifications

Reader output must be a pure function of that invocation's strict input bytes
and component bytes. A duplicate invocation with identical input must be
byte-identical. Two different trials may not share mutable process state.

The v1.4 outcome precedence is unchanged. Nonconverged functional trials are
scored incorrect. The control/content-specificity gates intentionally precede
the `>= 7` nonconvergence token; nonconvergence precedes decoder split and the
primary retention verdict. This sentence resolves wording only and changes no
threshold.

## 8. Added mandatory attacks

In addition to every v1.4 forgery, the independent checks must reject:

1. a proposal scaled inside RETENTION or missing any one of its three parents;
2. `K` or `Kw` missing any one of the three BODY reads;
3. a theta output shortened using an unseen mask;
4. a reader receiving a bank, class, truth, unseen mask, seed, or prior output;
5. a component registry written after its first use or changed after seal;
6. writer/reader process reuse or a reader importing a forbidden module;
7. an aggregate cue/schedule grant to a reader; and
8. an RNG call, dtype, draw count, or draw order differing from section 5.

The unmodified synthetic control must pass. No scoring seed may be used by a
fixture or build test.

## 9. Stop line

This amendment must be committed alone. A separate ledger/work binding follows
it. A fresh diff review of v1.4 plus v1.5 is required before implementation.
No implementation byte, fixture, pilot, or scoring-seed execution is created
by this commit. All v1.4 outcome bars and its static-store-only ceiling remain
exactly unchanged.
