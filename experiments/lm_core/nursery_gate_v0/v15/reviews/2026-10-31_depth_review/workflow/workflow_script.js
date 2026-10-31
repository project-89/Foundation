export const meta = {
  name: 'depth-mechanisms',
  description: 'Canon search, three first-principles designs, adversarial critiques and a ranked test plan for long-range memory in the oscillator organism',
  phases: [
    { title: 'Canon', detail: 'what the Lean canon, DESIGN and the parent repo already say about depth, reading, power-law and time cells' },
    { title: 'Design', detail: 'three lenses: physics of oscillation, temporal coding, learning' },
    { title: 'Critique', detail: 'adversarial review of each design against canon, code and data' },
    { title: 'Synthesis', detail: 'ranked mechanisms, test plan for tonight, roadmap' },
  ],
}

const SP = '/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/1b48d6b8-ccce-464b-a40a-52550c465764/scratchpad'
const REPO = '/Users/parzival/workspace/foundation-organism'
const CONTEXT = `
CONTEXT (read this first). You are helping a research program build an oscillator "organism" whose memory and
learning are physical. The project lead's first principle: "intelligence is a physical force which acts through
oscillation". His picture: power-law memory, a substrate that continually rings, context = what is still ringing,
learning shaped by what rings, sympathetic awakening (${REPO}/experiments/lm_core/nursery_gate_v0/v15/RESONANT_ORGANISM.md).

The self-contained brief of tonight's problem (READ IT FULLY): ${SP}/panel_depth/depth_brief.md
In short: sequences context -> D-1 shared fillers -> target; depth 8 works partly (0.69 with a learned write gate),
depth 16 and 32 learn nothing. A read-only trace at depth 16 with the gate shows the context IS in the bells (1/9 and
1/27 bands decode it at 0.74-0.79) but the reading the rows get (all 384 bells, amplitude minus slow mean, per-rate
weights fast-loud/slow-soft, normalized over the whole bank) carries it at only 0.44: 89% of its power is thermal
noise in the two fastest bands; a 3-band-spread squelch recovers 0.89 offline. The target home's row matches the
reading at +0.28 while another row matches at +1.1. Earlier trials' contexts still ring in the slow bells.

Where things are (worktree ${REPO}; READ-ONLY for you):
- organism: ${REPO}/experiments/lm_core/organism/organism.py — the bank (_grow_bank, BANK_RATES, BANK_CHANNEL), the
  reading (_gain_onset; the new, uncommitted option read_floor via _squelch), the rows (_gain_write, delta rule,
  row_rate 0.5), the write gate (_set_write_gate, _note_successor), recency_period, the sibling search (filing.py).
- dynamics: ${REPO}/experiments/lm_core/organism/dynamics.py (_steps: the lit-gated one-way channel, bell noise).
- DESIGN (the lab notebook): ${REPO}/experiments/lm_core/nursery_gate_v0/v15/DESIGN.md; the depth program is
  sections 11.139-11.149 (grep '^## 11.1'); also 11.76 (slow bank), 11.141 read_exponent (d372, failed), 11.142
  strike depression (d373), 11.143 row_center (d374), 11.144-11.148.
- Lean canon: ${REPO}/Foundation/Rung0_Substrate/ (BankReadingHorizon, TraceInformation, PowerLawTraceBank,
  PowerLawMemoryHorizon, MemoryKernel, LatchWindow, GatedWriteReading, OscillatorReach, RowAveraging, CueTimeWindow)
  and the rest of ${REPO}/Foundation.
- Parent repo (older corpus incl. July work on retention and power-law memory):
  /Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice
- Traces (numpy .npz, from studies/d378_long/probe_trace.py; analysis script studies/d378_long/analyze_trace.py):
  ${SP}/trace/tr_wg_d16.json.trace.npz (done), tr_x1_d16.json.trace.npz and tr_wg_d8.json.trace.npz (may appear
  while you work). The model panel's answers to the brief may appear in ${SP}/panel_depth/round1/*.md.

RULES: do NOT edit, commit or push anything in any repository; do not write into foundation-lean-check. Do NOT run
simulations, the organism, pytest, lake or lean: the machine's CPU is fully used by registered runs. Reading files,
grep, and light numpy on the saved .npz traces are fine. Your final answer is your deliverable.`

phase('Canon')
const canon = await agent(`${CONTEXT}

YOUR TASK: a canon search before anyone invents anything. Search the Lean canon, DESIGN.md (all sections, not only
11.139+), RESONANT_ORGANISM.md, the organism code comments and the parent repo for prior work on each topic below.
For each: what exists (file:line or DESIGN section, theorem names, experiment ids and their OUTCOMES), and what it
implies for tonight's depth problem. Topics:
1. the reading: normalization, per-rate read weights, read_exponent (d372), row_center (d374), BankReadingHorizon's
   share law, anything on thresholds, squelch, noise floors, divisive or per-band normalization;
2. power-law memory: PowerLawTraceBank, PowerLawMemoryHorizon, TraceInformation's 1/t bound and its listed escapes,
   any Laplace / inverse-Laplace / time-cell / scale-invariance material, the "Laplace-bank unification" note;
3. cascades, delay lines, traveling waves, gamma memory, bells driving bells, chains of oscillators;
4. what makes earlier trials interfere (slow bells holding older contexts) and any reset/segmentation/quench idea;
5. row learning: RowAveraging, the share, fixed vs averaging steps, why averaging failed (11.146);
6. the write gate / expectation suppression; the Gate's R5 revision mechanics with context (sibling search,
   split_recency, recency_period, d346's recency guard), for the gate's seed-106 revision failure;
7. physical constraints: Hermitian couplings, equilibrium propagation, non-normal amplification (excluded?), what
   "broadcast" vs "scaffold" means for closure;
8. scaling: OscillatorReach, scale/REPORT.md (millions of oscillators).
Be exhaustive but compact: cite precisely, quote theorem statements briefly, give outcomes as numbers.`,
  { label: 'canon search', phase: 'Canon', model: 'sonnet' })

const LENSES = [
  { key: 'physics', prompt: `LENS: the physics of oscillation and energy. Start from "intelligence is a physical force which
acts through oscillation". Think in energy, free energy, thermal equilibrium, resonance, coherence (phase), impedance
matching, energy flow between coupled oscillators, and what a Hermitian (energy-based) system can and cannot do.
Questions: what is the physically right "reading" of the bells by the slots (a force, so: what energy can do work on
a slot)? How should thermal noise, earlier contexts and the current context enter? Can phase coherence (struck bells
keep the strike's phase; noise does not) give a better detector than amplitude? How does energy-conserving coupling
between bells change memory (and the 1/t bound)?` },
  { key: 'temporal', prompt: `LENS: temporal coding and scale-free memory. Think Laplace-transform memory and its inverse
(time cells, Shankar & Howard), gamma memory / cascaded leaky integrators (de Vries & Principe), traveling waves in
graded resonator chains (the cochlea, in time), log-spaced clocks, power-law forgetting from mixtures of exponentials.
Questions: how could the organism's bells be arranged or coupled (e.g. a bell driven by another bell, differences of
adjacent bells) so that "what happened about D presentations ago" becomes a sharp, separable signal at every D, with
earlier trials' contexts moved out of the way? What is the Hermitian-compatible version? What would it predict for
the depth-16 trace (which bands/units carry the context, the share, decoding)? How does it scale to D = 64-1000 and
to millions of oscillators while staying power-law?` },
  { key: 'learning', prompt: `LENS: learning and credit assignment. The rows are linear readouts of a normalized bank
reading, written by a fixed-step delta rule on reward/failure, inside a filing system that recruits context-specific
siblings. Questions: given a sparse, depth-dependent signal (the context at D back sits in a few slow bells; the
target home's row matches +0.28 while another matches +1.1), how should rows learn, physically and locally (three-
factor Hebbian with eligibility, normalization per band, adaptive steps that restart on reassignment, competition
between rows)? What explains the +1.1 rows and the multi-lit outcomes with the gate? ALSO: give your best hypothesis
for the gate's seed-106 revision failure (the 10 revision trials show the new answer learned, yet the frozen test
answers the old rule; more practice does not help; excluding self-succession does not fix it), with the trace or
check that would decide it from existing data or a cheap probe.` },
]

const DESIGN_SCHEMA = {
  type: 'object',
  properties: {
    diagnosis: { type: 'string', description: 'your view of what limits depth, citing the trace numbers' },
    mechanisms: {
      type: 'array', maxItems: 4,
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' },
          principle: { type: 'string', description: 'the first-principles reason' },
          equations: { type: 'string', description: 'update rules / equations' },
          organism_option: { type: 'string', description: 'how to implement as an option in organism.py/dynamics.py (functions, defaults off = as built)' },
          predicted_signature: { type: 'string', description: 'what the depth-16 trace / decoding / accuracy should show if it works' },
          cheapest_test: { type: 'string' },
          classification: { type: 'string', description: 'physics, broadcast or scaffold, and why' },
          risks: { type: 'string', description: 'what it could break (Gate R1-R5, stage-2 K=32 worlds, depth 2-8)' },
        },
        required: ['name', 'principle', 'equations', 'organism_option', 'predicted_signature', 'cheapest_test', 'classification', 'risks'],
      },
    },
    r5_hypothesis: { type: 'string' },
    canon_conflicts: { type: 'string', description: 'anything in the canon your proposals must respect or that already tried them' },
  },
  required: ['diagnosis', 'mechanisms', 'r5_hypothesis', 'canon_conflicts'],
}

const CRIT_SCHEMA = {
  type: 'object',
  properties: {
    reviews: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' },
          survives: { type: 'boolean' },
          reasons: { type: 'string' },
          fixes: { type: 'string', description: 'what would make it sound, if anything' },
          priority: { type: 'integer', description: '1 (test tonight) to 5 (drop)' },
        },
        required: ['name', 'survives', 'reasons', 'fixes', 'priority'],
      },
    },
    missed: { type: 'string', description: 'important ideas or failure modes the designer missed' },
  },
  required: ['reviews', 'missed'],
}

const results = await pipeline(
  LENSES,
  (lens) => agent(`${CONTEXT}

THE CANON SEARCH (by a colleague; verify anything you rely on):
${canon}

${lens.prompt}

Reason from first principles first, then check against the code, the canon and the traces (you may run light numpy
on the .npz files to test a quantitative claim, e.g. the share or decodability of a transformed reading). Propose at
most 4 mechanisms, concrete enough to implement as an option tomorrow, each with its predicted signature and the
cheapest test.`, { label: `design:${lens.key}`, phase: 'Design', schema: DESIGN_SCHEMA }),
  (design, lens) => agent(`${CONTEXT}

THE CANON SEARCH:
${canon}

A colleague (lens: ${lens.key}) proposes the following. Your job is ADVERSARIAL: try to refute each mechanism.
Check: is it already tried in the canon/DESIGN (with what outcome)? Does it violate Hermitian couplings, equilibrium
propagation, the 1/t bound, the closure rule? Is the implementation sketch right given the actual code (read
organism.py/dynamics.py)? Would it break depth 2-8, the stage-2 K=32 world, or the Gate (R1-R5, revision)? Does the
trace data actually support the predicted improvement (you may run light numpy on the .npz traces)? Default to
survives=false when the case is weak. Then say what the designer missed.

PROPOSAL:
${JSON.stringify(design, null, 1)}`, { label: `critique:${lens.key}`, phase: 'Critique', schema: CRIT_SCHEMA })
    .then((crit) => ({ lens: lens.key, design, crit })),
)

phase('Synthesis')
const ok = results.filter(Boolean)
const synthesis = await agent(`${CONTEXT}

THE CANON SEARCH:
${canon}

THREE DESIGNS AND THEIR ADVERSARIAL CRITIQUES:
${JSON.stringify(ok, null, 1)}

Also read every model-panel answer present in ${SP}/panel_depth/round1/*.md (older models answering the same brief
without repo access; weigh their ideas on merit).

YOUR TASK: the synthesis for the project lead and the lab. Produce, in plain text:
1. THE DIAGNOSIS in a few sentences, from first principles (intelligence as a physical force acting through
   oscillation), and what the depth-16 trace already proves.
2. A RANKED LIST of at most 5 mechanisms that survive scrutiny, each: the principle, the rule, physics/broadcast/
   scaffold, the predicted signature, the cheapest test. Mark which can be tested TONIGHT with 1-2 CPU slots
   (development probes of 0.4-0.8 h each at seed 105, a quarter of the training, against known baselines: depth 16
   long world gate 0.294, X1 0.221; depth 8 gate 0.719 at seed 105) and in what order. The squelched reading
   (read_floor) is already built: say whether it is the right first test and what k to use.
3. The gate's seed-106 revision failure: the best hypothesis and the decisive check.
4. A ROADMAP from depth 16 to depth 1000 and to millions of oscillators, power-law in time.
5. False negatives / false positives worth revisiting.
Be concrete and honest about uncertainty; cite canon and trace numbers.`, { label: 'synthesis', phase: 'Synthesis' })

return { canon, designs: ok, synthesis }
