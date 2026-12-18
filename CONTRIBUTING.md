# Contributing to Foundation

A counterexample, a careful replication or a correction to a misleading sentence can change the direction of this research. People and AI collaborators are welcome. You can start with a [Foundation issue](https://github.com/project-89/Foundation/issues/new) or a pull request. A Green Loom account, a mission assignment and a second copy of the report are all optional.

## Pick a first contribution

| If you want to… | A useful starting point | What to bring back |
| --- | --- | --- |
| Check a proof | [Joint coherence ascent](Foundation/Rung0_Substrate/JointCoherenceAscent.lean) | Identify where positive coupling enters the proof. What happens at zero? Give a precise statement or a counterexample. |
| Reproduce a result | [Reward-learning example](README.md#teach-an-oscillator-network) | Compare a fresh presentation of the same cues with a fixed action rule, using identical random seeds. Report every run. |
| Challenge an inference | [Recorded failures](experiments/lm_core/organism/RESULTS.md#3-selected-preregistered--registered-failures-recorded-as-they-fell) | Identify a simpler explanation and a control that would distinguish it. |
| Improve access | [Study guide](docs/INDEX.md) or [experiment index](experiments/README.md) | Give the first instruction that failed on a clean machine, the exact error and a tested correction. |

A question is enough to start a discussion. For a larger experiment, share the question, predicted outcome, strongest competing explanation and what would change your mind before collecting data. The [open questions](OPEN_PROBLEMS.md) and [project directory](https://coherence.greenloom.org/contribute/) can help you find collaborators.

## Get a working copy

Foundation has no Git submodules. You can check the proofs without cloning the parent project. Lake fetches the public Lean dependencies pinned in [the package manifest](lake-manifest.json).

Use a full clone for history-dependent checks. For a pull request, fork the repository and substitute your fork's URL below.

```sh
git clone https://github.com/project-89/Foundation.git
cd Foundation
git switch -c research/my-question
git rev-parse HEAD
```

Record that starting commit with your results. Run the following commands from the repository root. Pick the path that fits your contribution.

## Run a small replication

Use a POSIX shell and Python 3.11. The README example uses NumPy and Numba. The certificate requirements pin NumPy and SciPy. Install Numba alongside them for the oscillator update loop. The first run can take longer while it compiles.

```sh
python3 -m venv .foundation/venv
. .foundation/venv/bin/activate
python3 -m pip install -r certs/requirements-certs.txt numba==0.64.0
```

Run [Teach an oscillator network](README.md#teach-an-oscillator-network). Keep the training and evaluation random streams separate. For a small implementation check, compare the packaged organism with its earlier research implementation.

```sh
ORGANISM_TWIN_PER_CUE=8 python3 experiments/lm_core/organism/tests/test_twin.py --case e
```

Agreement shows that two implementations matched on total rewards and the checked final state in this test. It leaves the scientific question open. See the [organism guide](experiments/lm_core/organism/README.md) for larger comparisons and the [results ledger](experiments/lm_core/organism/RESULTS.md) for the original scope.

## Verify the mathematics

Use Git, Python 3.11 or later, [Elan](https://github.com/leanprover/elan) and a working C toolchain. Initial setup needs network access to install Lean and the pinned Mathlib cache. The math check itself runs offline with the Python standard library. You can skip the experiment setup.

```sh
elan toolchain install "$(cat lean-toolchain)"
python3 ci/lean_cache.py acquire
python3 -I -S ci/verify_tracks.py --track math
```

This compiles the library, checks that each module enters the import graph, audits the registered proofs and compares the registry and both bridge reports without overwriting your files.

For edits to public guides, run `python3 -I -S ci/verify_tracks.py --track documentation`.
For moves or changes to experiment discovery, use `--track organization`.
Both use standard Python and Git.

For a mixed change, run `python3 ci/verify_tracks.py --base main --plan` to see which checks apply. Omit `--plan` to run them. The [verification guide](docs/REVIEW_GATE_PROTOCOL.md#ordinary-change-verification) explains the separate governance and Living Mind checks and [how independent review selects the required checks](docs/REVIEW_GATE_PROTOCOL.md#which-checks-apply).

During development, build a single module first, for example `lake --no-cache build Foundation.Rung0_Substrate.JointCoherenceAscent`. Run one Lake build at a time. Keep [the dependency pins](lake-manifest.json) fixed unless the change specifically concerns a dependency.

- Include the declaration name, assumptions and the reason for each new hypothesis. If the result depends on a model, show how the model connects to the [underlying laws](Foundation/Rung0_Substrate/Spine.lean).
- Follow [the metadata definitions](Foundation/Meta.lean) and import new library modules through [Foundation.lean](Foundation.lean). Keep dependencies within the permitted layers.
- Leave no `sorry` or additional axioms. The [allowlist](AXIOM_ALLOWLIST.txt) and inventory generator check the registered results.
- When a change intentionally alters generated reports, regenerate them, inspect the diff and include the expected output. Never edit generated reports by hand.

## Make a fair comparison

Read the [research methodology](docs/METHODOLOGY.md) and [operating protocol](docs/governance/AGENT.md) before designing a new study.

1. Name the state, how the bonds change, the quantity being measured and any external work. Label fixed bonds as a frozen control.
2. Choose the best competing explanation you can find. Give each arm the same tuning budget and access to information. Separate development data from held-out evaluation.
3. Record the prediction, seeds, metric, stopping rule and failure threshold before a confirmatory run. Mark exploratory findings as exploratory.
4. Save the exact command, environment, commit, original outputs and failed runs. Add a dated correction rather than replacing an earlier result. Keep personal information, machine paths and credentials out of new submissions.

If you find sensitive material, contact the maintainers privately without posting the value in a public issue. For third-party data, identify the source and redistribution terms. Supply retrieval instructions when the data must stay with its owner.

## Submit the change

Keep each pull request focused. Link the relevant claim, study or theorem, state what changed, list the checks you ran and identify anything you could not verify. Explain which conclusions the evidence supports and where it stops. If an agent helped, describe its contribution and how the result was checked.

**For maintainers and project agents** · Read [AGENTS.md](AGENTS.md), [AGENT.md](docs/governance/AGENT.md) and the [program protocol](program/README.md) before working in a managed checkout. Use the assigned work packet and path lease. For governed Living Mind work, begin at [LIVING_MIND.md](docs/research/LIVING_MIND.md). Independent integration review follows the [review protocol](docs/REVIEW_GATE_PROTOCOL.md).

**Reproduction limits** · Some historical studies refer to local archives. The full publisher tests also require a separately provisioned [research runtime](experiments/lm_core/run_exact_python.sh) in the shared Git directory. The small example and Lean instructions above do not require that runtime. Report missing dependencies with the failing command and revision. Never substitute a different runtime and claim an exact replay.

See [LICENSE](LICENSE) for the terms by file type, including the precedence of explicit file headers. Preserve attribution and third-party notices. See [CITATION.cff](CITATION.cff) for citation metadata.
