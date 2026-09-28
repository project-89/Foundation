export const meta = {
  name: 'prior-art-sweep',
  description: 'Repo-wide prior-art sweep for one experiment: what proves, disproves, clarifies, limits, duplicates or forbids it',
  whenToUse: 'Before freezing any preregistration (and in review): find prior results, available mechanisms, duplicates and negative constraints across Foundation and the parent repo',
  phases: [
    { title: 'Sweep', detail: 'four searchers, each a different modality (Lean, Foundation docs/ledger, experiments/all-ref, parent repo)' },
    { title: 'Verify', detail: 'one verifier per sweep re-opens every high-impact item' },
    { title: 'Synthesize', detail: 'PRIOR_ART.md with coverage and a completeness critique' },
  ],
}

// Prior-art sweep (RESEARCH_AGENT_GUIDE.md step 1b). Run it before freezing a preregistration, and optionally in review.
// args: { experiment_paths: [paths relative to the Foundation root], question: "one paragraph", topics: ["..."],
//         post_registration: bool, foundation: abs path (default below), parent: abs path to the parent research repo }
// Returns { markdown (the PRIOR_ART.md text), counts, scopes }. Write markdown to PRIOR_ART.md beside the manifest.
// Cost: 4 searchers + up to 4 verifiers + 1 synthesizer, all Sonnet.
const A = args || {}
const FOUNDATION = A.foundation || '/Users/parzival/workspace/foundation-main'
const PARENT = A.parent || '/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice'
const EXP = (A.experiment_paths || []).join(', ')
const Q = A.question || ''
const TOPICS = (A.topics || []).join('; ')
const POST = A.post_registration ? 'NOTE: this sweep runs AFTER registration; it cannot change the frozen design, only inform interpretation and review.' : ''

const ITEM = {
  type: 'object',
  properties: {
    path: { type: 'string' },
    locator: { type: 'string', description: 'line range, Lean declaration name, section, commit or ref' },
    date: { type: 'string' },
    finding: { type: 'string', description: 'what it establishes, 1-3 sentences, exact' },
    status: { type: 'string', enum: ['lean_proven', 'measured_adjudicated', 'measured_unadjudicated', 'hypothesis_open', 'negative_result', 'design_only', 'intake_inert', 'code_only'] },
    relation: { type: 'string', enum: ['proves', 'disproves', 'clarifies', 'limits', 'mechanism', 'duplicate', 'forbids', 'instrument'] },
    bearing: { type: 'string', description: 'exactly how it bears on THIS experiment question' },
    impact: { type: 'string', enum: ['high', 'medium', 'low'] },
  },
  required: ['path', 'locator', 'finding', 'status', 'relation', 'bearing', 'impact'],
}
const SWEEP = {
  type: 'object',
  properties: {
    items: { type: 'array', items: ITEM },
    scope: { type: 'string', description: 'exact directories, refs, date range and search terms actually covered; what was NOT covered' },
  },
  required: ['items', 'scope'],
}
const VERDICT = {
  type: 'object',
  properties: {
    checked: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          path: { type: 'string' }, locator: { type: 'string' },
          verdict: { type: 'string', enum: ['confirmed', 'narrowed', 'refuted'] },
          correction: { type: 'string' },
        },
        required: ['path', 'locator', 'verdict', 'correction'],
      },
    },
  },
  required: ['checked'],
}

const common = `You are one searcher in a PRIOR-ART SWEEP for a Foundation research experiment. Read-only: never modify, commit, or checkout anything.
EXPERIMENT: ${Q}
Experiment files (read these first): ${EXP} (paths relative to ${FOUNDATION}).
Key topics: ${TOPICS}
${POST}
Your job: find what the program ALREADY knows that bears on this experiment — results that prove, disprove, clarify or limit its question; mechanisms it should use; prior preregistrations, intake items or hypotheses that duplicate or nearly duplicate it; and negative results or Lean no-go theorems that forbid parts of its design. Search with NO date limit. Prefer primary sources (Lean declarations, adjudicated Decisions, verdict logs) over narrative. Cite exact paths and locators. Do not pad: 5-20 items, each with a precise bearing on THIS experiment. Report your exact scope and what you did not cover (no silent caps).`

const SEARCHERS = [
  { key: 'lean', prompt: `${common}
MODALITY: Lean kernel. Search ${FOUNDATION}/Foundation/**/*.lean (declaration names, docstrings, module headers; grep widely with synonyms). Also check generated/registry (node status) where relevant. Report theorems and explicit no-go results, with declaration names.` },
  { key: 'ledger', prompt: `${common}
MODALITY: Foundation documents and ledger. Search ${FOUNDATION}/docs/*.md (all preregs, verdicts, reviews, audits), ${FOUNDATION}/experiments/lm_core/intake/, ${FOUNDATION}/experiments/lm_core/protocols/, ${FOUNDATION}/experiments/lm_core/hypotheses/*.json, ${FOUNDATION}/experiments/lm_core/reconciliation/v2_receipts/*/ (Reviews and Decisions), ${FOUNDATION}/program/ (claims, architecture), and ${FOUNDATION}/docs/reviews/. Report prior preregistrations and adjudicated outcomes.` },
  { key: 'experiments', prompt: `${common}
MODALITY: experiment code, results and the off-main heap. Search ${FOUNDATION}/experiments/** (code, result JSON, logs, READMEs; not only lm_core), the all-ref discovery audit ${FOUNDATION}/experiments/lm_core/audit/ (FOUNDATION_LIVING_MIND_ALL_REF_AUDIT_2026-08-06.md and manifest.json), and git history across ALL refs: run \`git -C ${FOUNDATION} log --all --oneline --grep=<term> -i\` and \`git -C ${FOUNDATION} branch -a --list '*<term>*'\` for the key topics. Report implemented rigs and their measured outcomes, including off-main work.` },
  { key: 'parent', prompt: `${common}
MODALITY: the parent research repo ${PARENT} (skip foundation/, node_modules, .venv, target, .lake, .git, wt-* worktrees): docs/, papers/current/, journal/, experiments/, coherence_lattice/, lattice_engine/src/, coherence-lattice-compression/docs/. Report theory results, measured experiments and design lessons, flagging where the substrate differs from this experiment's.` },
]

phase('Sweep')
const verified = await pipeline(
  SEARCHERS,
  s => agent(s.prompt, { label: `sweep:${s.key}`, phase: 'Sweep', schema: SWEEP, model: 'sonnet' }),
  (res, s) => {
    if (!res) return null
    const hi = res.items.filter(i => i.impact === 'high' || ['proves', 'disproves', 'duplicate', 'forbids'].includes(i.relation))
    if (!hi.length) return { key: s.key, res, checked: [] }
    return agent(`You are a skeptical VERIFIER for a prior-art sweep. Read-only. For EACH item below, open the cited source at the cited locator and decide: confirmed (it says what the item claims and bears on the experiment as stated), narrowed (true but weaker/narrower than claimed; say exactly how), or refuted (the source does not support it, or it does not bear on the experiment). Default to narrowed or refuted when uncertain.
EXPERIMENT: ${Q}
Experiment files: ${EXP} (relative to ${FOUNDATION}).
ITEMS:
${JSON.stringify(hi, null, 1)}`, { label: `verify:${s.key}`, phase: 'Verify', schema: VERDICT, model: 'sonnet' })
      .then(v => ({ key: s.key, res, checked: v ? v.checked : [] }))
  },
)

const sweeps = verified.filter(Boolean)
const dropped = SEARCHERS.length - sweeps.length
if (dropped) log(`${dropped} searcher(s) returned nothing; coverage is incomplete`)
const all = sweeps.flatMap(s => s.res.items.map(i => {
  const c = s.checked.find(x => x.path === i.path && x.locator === i.locator)
  return { ...i, modality: s.key, verification: c ? c.verdict : 'not_verified', correction: c ? c.correction : '' }
}))
const kept = all.filter(i => i.verification !== 'refuted')
log(`${all.length} items found; ${all.length - kept.length} refuted by verifiers; ${kept.length} kept`)

phase('Synthesize')
const doc = await agent(`Write PRIOR_ART.md for a Foundation experiment from the VERIFIED sweep below. Read-only (return the markdown as your final answer; do not write files).
EXPERIMENT: ${Q}
Experiment files: ${EXP} (relative to ${FOUNDATION}); read them so the consequences are concrete.
${POST}
Structure (use these exact headings):
1. Verdict first: 3-6 bullets — does prior work already answer, contradict, or reshape this experiment? Name any duplicate.
2. Scope searched: per modality, exactly what was covered and NOT covered (from the scope strings); name refuted items count.
3. Results that prove / disprove / clarify / limit the question (typed, with path:locator and status; mark narrowed items with their correction).
4. Mechanisms available (use, or explicitly decline with a reason).
5. Duplicates and near-duplicates (prior preregs, intake, hypotheses) and how this experiment differs.
6. Do-not-do constraints (Lean no-go results, refuted designs, negative results).
7. Consequences for this experiment's design or interpretation.
8. Completeness critique: what a further search should still check (modality not run, claim unverified, source unread).
Be exact and concise; no padding; cite path:locator for every claim.
SCOPES: ${JSON.stringify(sweeps.map(s => ({ modality: s.key, scope: s.res.scope })), null, 1)}
ITEMS (verified; 'narrowed' items carry corrections): ${JSON.stringify(kept, null, 1)}`, { label: 'synthesize', phase: 'Synthesize', model: 'sonnet' })

return { markdown: doc, counts: { found: all.length, kept: kept.length, refuted: all.length - kept.length }, scopes: sweeps.map(s => ({ modality: s.key, scope: s.res.scope })) }
