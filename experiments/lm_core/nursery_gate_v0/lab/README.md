# Living Substrate Lab

An observatory, instrument and notebook for the nursery organism. It shows the whole system:
- the 64 oscillators in 3D, and their phases and amplitudes;
- the race and the mouth;
- the couplings and their spectra;
- the canon's observables (CLR, NPD, the meters);
- the registers as a living piano.

You can hear it, play with a live organism, record and replay every life, compare runs, read the program's record, and
learn the physics from first principles.

```
python3 lab/server.py            # from experiments/lm_core/nursery_gate_v0; then open http://localhost:8890
python3 lab/server.py --no-live  # without the live organism (runs, replays, experiments and Learn only)
```

The server listens on localhost only and sends nothing anywhere. The page loads its fonts from Google Fonts and falls
back to system fonts offline. three.js 0.180 is vendored in `web/vendor/three` (MIT).

## What it is made of

**The organism is the experiments' organism.** The lab imports the code the tests run (`v15`, `w1`, `world1`) and keeps
no copy of the physics. What you see is what the tests measure.

**The probe** (`engine/probe.py`) records a life without changing it.
- **Substrate.** It swaps the substrate's class for a subclass whose `run()` also records the states the probe wants.
  Recording only copies states. The Euler steps and the noise draws are the substrate's own.
- **Scaffold.** Its methods (present, routing, after_trial, the writes) are wrapped at the class level, so organisms
  still pickle, restart and deep-copy as before.
- **Protocol functions.** The ones the experiments use (`test_minimal_scaffold.make/evaluate/observe/episode`,
  `gate_life.teach_one/delay/restart`, `World1.present/revise`) are wrapped to report episodes, true cues, rests and
  restarts. So any experiment function runs under the probe as it is.
- **Proof.** `python -m engine.selftest` (from `lab/`) checks bit-identity: the same life unprobed, probed, and probed
  in paced pieces ends in the same couplings, state, records and fatigue. It covers the living substrate and the
  self-moving one.

**The store** (`engine/store.py`, `lab/runs/`, git-ignored). Each run is a directory: `manifest.json`, then one `t<k>/`
per organism the run followed. Each track holds:
- `organism.json`: body, physics, world, coupling index;
- `frames.bin`: 264-byte records of the clock, phase, mode and all 64 complex states as float16;
- `segments.jsonl`: every substrate call, with its clamp, nudge and excitability offsets;
- `events.jsonl`: reads, routing, writes and episodes, with their observables;
- `couplings.bin` and `couplings.jsonl`: a complex64 snapshot of C at every change, with its eigenvalues.

**Recording** (`engine/record.py`) runs an experiment's protocol in its own process:
```
python -m engine.record --protocol gate-life --seed 191          # the Gate's life of one seed (gate_life.part_life)
python -m engine.record --target gate_life:part_chain --args '[191, "lv-resC-cal-L4-MV583-FEMSG", "bandit", 96]'
```
The Runs view starts these for you. The lab runs at most 2 at a time (`LAB_MAX_JOBS`); the machine-wide cap is 8 dev
workers.

**The live organism** (`engine/session.py`) is one process and one continuous trajectory. It is paced in wall-clock
time and steered from the browser. It keeps living between commands while anyone is watching. It streams every
recorded state over `/ws/live` and records its life as a `live` run.

**Observables** (`engine/observables.py`) are computed with the canon's own code where it exists:
- MOUTH, coherence, energy, key match;
- bond alignment against the CLR line 4/r*;
- the quotient-capital panel (I_phase, NPD, B_fb, ρ, C, Q_C, I_E);
- the Laplacian's effective rank and NPD_spec, the spectrum of C, and the Jacobian relaxation spectrum.

The browser recomputes the fast ones per frame with the same definitions (`web/js/physics.js`).

## The views

- **Observatory.** The loom: senses, memory registers and mouth in 3D, drawn as three columns (a unit's place in its
  column means nothing: nothing inside a layer is coupled). It opens in a simple view: the loom, a plain-language
  caption of what is happening now, a scoreboard, and big buttons (teach once, ask me, practice, test). A guided tour
  (top bar) points at each part. "Show all instruments" adds the timeline of protocol phases, the piano roll of all 64
  units, the race, MOUTH, the episode, the observables, and every control (look, teach, ask me, train, evaluate, rest,
  restart, revise, kick, physics and mechanisms, folded into sections). Replay: a transport through any stored run.
- **Piano.** Every register as a string: its tuning (the key and answer patterns), who plays it, how it was tuned.
  Pressing a key plays it on the live organism.
- **Physics.** The coupling matrix and its spectrum, the tuning spectrogram, the relaxation spectrum at a moment, the
  phasor constellation, bond alignment against the CLR line, the canon's meters, and the parts of the energy.
- **Runs.** Every recorded life. Record a protocol, compare learning curves, open one to replay it.
- **Experiments.** Every version's DESIGN sections, the canon documents and their artifacts, read in place. Entries
  about the Gate's life can be re-lived.
- **Learn.** Chapters from one oscillator to the Gate, with live widgets, and the glossary of every instrument.

**Sound** (the speaker button). The worklet voices the state in two mappings.
- **Piano:** the registers are strings on a pentatonic scale, the mouth's actions are bells, and the senses are a pad.
- **Field (physical):** each module's order parameter rides one carrier, so you hear synchrony.

Events have their own sounds: reward, failure, EP write and restart.
