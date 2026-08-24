# EP V4 engineering-authority envelope successor: software review

## Verdict

PASS, with no punches.

This verdict is deliberately narrow. Candidate
`257ea5dd0358968ecc95412f134bbda59e01234d240a1f757e4f0dd183ad98f9`
installs one credit-false, static engineering envelope and its focused receipt.
It does not authorize EP V4 execution, disclose the committed nonce, instantiate
a frozen scientific seed, create a lease, create output, or establish a
scientific result. I did not rerun the static checker, synthetic tests, Lean, CI,
or any scientific command. The review binds immutable objects, sealed streams,
source-inspected guards, and Git topology only.

## Reviewed lineage

- Work: `lmw2-0f9b67746e1296d9ec92ad40888387c7`.
- WorkSpec:
  `fdeb2d2c823710c1c8c4d1a9cd635f751d08038259af5d98569dfee9d91fa910`.
  Its content-addressed object digest recomputes exactly.
- Candidate parent: clean canonical commit
  `889c36816f99651546e9e0802efea512dd2ddb53`, tree
  `619f484d35d53cc838b6943617cca426027f9865`.
- Candidate commit/tree:
  `dfa386bca82a3a2d94b3573781c2ab8795afa86f` /
  `7783bcbaf39bd008dfc035b4fd7ce53b32aaa6e8`.
- Candidate publication:
  `9c907038a767c65ea802b17dac10eaff7bbc5896`.
- Closed producer tip/tree:
  `9a30b8e54f92f906a54a0606ca2de35535f70850` /
  `4bbfb85c500f443118a3621de448ee8e6bca016a`.
- Producer custody was actor `codex-retention-builder-v1-4`, session
  `20260821T122932Z-codex-retention-builder-v1-4-38528cc6`. It closed
  `complete` before this distinct software-reviewer session began.

The commit chain is linear: clean parent -> Candidate commit -> Candidate-object
publication -> producer handoff. The Candidate object digest recomputes exactly.
The Candidate commit changes exactly the following two added regular files, in
the same order as `changed_paths` and `content_inventory`:

1. Focused receipt
   `experiments/lm_core/reconciliation/v2_receipts/lmw2-0f9b67746e1296d9ec92ad40888387c7/MINT_EP_V4_ENGINEERING_AUTHORITY_ENVELOPE_SUCCESSOR_EXACT.operational.json`:
   10,234 bytes, SHA-256
   `09d29acba201f650a198509c73823f3e56c206a97683297ae17dd49e610c290d`,
   blob `72a4fa4e60f8bdfaad837924615a112738b07a3c`, mode `100644`.
2. Engineering envelope
   `experiments/lm_core/two_slot_delay_covariance_v4/engineering_authority_envelope.json`:
   6,662 bytes, SHA-256
   `76eecef4a70979c0c26066e03b6d22ce12a890bbbcd5afe3a11c50c11d6cbac9`,
   blob `8542daf5eacb030a79832b479d8bb228c7be4f84`, mode `100644`.

No lease, results, source, preregistration, seed-manifest, runner, or governance
authority file enters the Candidate inventory. Across all Candidate inventories
at the reviewed tip, the envelope path/hash/byte triple occurs exactly once: in
this Candidate.

## Envelope integrity and noncircularity

The raw envelope file hash and byte count above recompute. Removing only its
`envelope_sha256` field and applying the implementation's JCS canonicalization
recomputes the embedded self-seal exactly:
`a3d1d8df6f48619c4f0e1e642fcc9685c664263e90b7d2274a72d281f65f2c8f`.
Its top-level key set is exact; there are no extension fields.

The fail-closed state is explicit:

- `engineering_authority_only = true`;
- `execution_authorized = false`;
- `scientific_seed_use_authorized = false`;
- `credit = false`;
- `one_shot = true`.

The envelope contains none of this Work's Work ID, WorkSpec digest, Candidate
digest, a Review digest, a Decision digest/path, a scientific Work ID, or a
scientific WorkSpec digest. Thus it does not point at an authority that can only
exist after itself. Its only launch secret material is the 64-hex
`launch_nonce_sha256` commitment; no nonce preimage or lease ID is present.
`lease_nonce_hex_bytes = 32` is policy metadata, not a nonce.

The envelope independently binds the exact freeze, preregistration, 28,824-row
seed manifest, requirements lock, exact runtime wrapper, and nine implementation
file hashes. Each tracked byte hash recomputes. The seed manifest has exactly
28,824 rows and the declared unit IDs are exactly 1000 through 1023; this review
did not instantiate any row as RNG state.

## Source-authority closure

All three required source authorities are content-addressed, have disposition
`complete`, have the exact declared Work/WorkSpec binding, and have integration
commits ancestral to the clean Candidate parent:

- corrected noncircular source successor Decision
  `79648b1b939475adf0eda4afde890a17408f33ff1c78bfffe3a52aa2cf0240fc`;
- exact-runtime runner custody Decision
  `a78f7deac0a989c1ade45da5b63dc61f810d0933633f31499fd4db7f78cbf592`;
- Lane A two-module formal Decision
  `0d5c924097595946d741a070aad26fce3bc297094178a4be7dfbda5a57ed94de`.

The affected closure check for the source successor is PASS at `complete`, with
clean merge state, no blockers, and no next action; it transitively binds the
runner and formal Decisions. I also recomputed all three Decision and WorkSpec
object digests and checked their integration ancestry directly.

## Sealed checker evidence

The exact command argv hashes to
`c5ebedc663401ff67775a6da6d78fabbcd81aa643c55b0cc3669d8306bd0a2aa`
and is byte-identical between WorkSpec and runtime receipt. The external runtime
receipt self-digest recomputes as
`59086c3c1918489027a963d227b08df036b0bb1cb6fce9e530850ddba984021c`.
It binds the clean authority commit/tree, expected and actual environment
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`,
exit zero, no signal, credit false, clean lifecycle, and the exact Candidate seal.

Stdout is complete and untruncated: 1,096 bytes, SHA-256
`a7bd97f424893c6662819f1da872aed2d2dc580150921572ba6d6ef3b9b08c44`.
Stderr is empty and untruncated. The sealed terminal record says PASS, binds the
6,662-byte envelope and both of its hashes, reports 28,824 manifest rows, and
reports 36 hostile mutants rejected. Source inspection confirms the frozen
census is 35 ordinary mutations plus the adjacent-self-seal mutation, hence
36/36; the checker was not rerun. The same terminal record states:

- `scientific_seed_instantiated = false`;
- `execution_performed = false`;
- `lease_created = false`;
- `result_created = false`;
- `credit = false`.

## Failure scars and corrected command

The envelope preserves the earlier exact-runtime source scar:
Candidate `e436057d94aa1243d28db4035bbb775830d4d5c83923263c0e905c0b40f9e16a`,
raw Candidate-file hash
`9ad715e14144efb8c2aef03a80c3c0407a9747b59947c2abef7a376c4b7ae854`,
focused receipt
`b5316b8e11c9a5ee2b1c7b541fbaee31bfa0b5dbb45be6438be36e5b97a68549`,
and closed tip `2f6247e4b5ccadc3d298b1bbc3692d69360bfab3`. It explicitly remains
credit-false after ambient Python 3.14 lacked NumPy and eight of fourteen
synthetic tests failed.

The successor WorkSpec also preserves the first engineering-envelope attempt:
Work `lmw2-ebf4810b9b93fab70beea91c4750b0fc`, WorkSpec
`a80cdc190b720518fb1a575c3586a936c6964c3e2ac583cca1621aa61ff2f97b`,
red Candidate `9fb3806b86b51a92df142fe29938a8469b21def77707ff81cb11a7a96b26c207`,
focused receipt
`3ed5c055984a2e6bfc234011fd665c9a92668ab5b35dc7cb6383060669244487`,
and broker/runtime receipt self-digest
`2ba63f416a8b546e3100767544ac57287bdd940fdf90f977429df88f4a8a2f31`.
That attempt remains failed, exit 1, zero stdout, stderr SHA-256
`67a8343c54d8793964c4b7f4cbaf3b86b05513a78db23ed1dcf0b92dc1b3ac3d`,
with the exact error `common.V4Error: decision path must be absolute` and closed
tip `d4f2916ec8a1b1e1f424a05e5a65ca5a4eab54ad`.

A pre-registration audit also caught that plain `git diff --name-only` omits a
new untracked envelope. The corrected exact command addresses both defects: it
resolves every Decision path with `resolve(strict=True)` before governance
validation, and it requires the complete NUL-delimited
`git status --porcelain=v1 -z --untracked-files=all` output to equal exactly one
`?? <envelope-path>` record before publication. It also requires the target to
be absent, creates it with `O_EXCL`, seals it, and checks both lease/output roots
remain absent or empty. No retry or failure is erased.

## Claim ceiling

This PASS can support only the WorkSpec's single Rung-0 engineering claim:

> A credit-false static engineering envelope for at most one later governed V4
> scientific WorkSpec; this envelope alone authorizes no execution or scientific
> seed use.

It does not grant a scientific WorkSpec, a live lease, actor authentication,
execution authorization, a RunReceipt, a result, an empirical finding, EP
refinement, convergence, protected-rank growth, device or physical refinement,
Nursery/Living Mind capability, integration, safety, or architecture-rung
credit. Those gates remain outside this Candidate.
