// What every panel shows, from first principles: the learning layer behind each "i" button.
// Sources: v05/organism.py (the body), v15/DESIGN.md (the experiments), v15/OSCILLATORY_BIOLOGY.md (the biology), the
// Lean canon (Foundation/Rung0_Substrate), v03/canon_metrics.py and thesis_capital/quotient_capital.py (the meters).

export const EX = {
  organism: { title: "The organism", html: `
<p>Sixty-four <strong>Stuart–Landau oscillators</strong>, each a complex number <span class="math">w = a e<sup>iθ</sup></span>: an amplitude and a phase. They live on one continuous noisy trajectory that is never reset.</p>
<ul>
<li><strong style="color:var(--P)">P, the senses</strong>: 16 supercritical units (μ = 1, g = −1), always oscillating. The world <em>clamps</em> them with the cue's phases.</li>
<li><strong style="color:var(--H)">H, the memory</strong>: 32 bistable units (μ = −0.2, g = s = 1), grouped in 16 <em>registers</em> of two. A register is quiet or engaged.</li>
<li><strong style="color:var(--L)">L, the mouth</strong>: 16 supercritical units whose phase pattern is read as one of four actions.</li>
</ul>
<p>Everything the organism remembers lives in the Hermitian couplings <span class="math">C</span>. <strong>Keys</strong> (P–H) decide which register a cue engages. <strong>Answers</strong> (H–L) decide what an engaged register makes the mouth say. P and L are never coupled directly.</p>
<span class="eq">dw<sub>k</sub>/dt = (μ<sub>k</sub> + g<sub>k</sub>|w<sub>k</sub>|² − s<sub>k</sub>|w<sub>k</sub>|⁴) w<sub>k</sub> + Σ<sub>j</sub> C<sub>kj</sub> w<sub>j</sub> − 2λ (Σ<sub>m′≠m</sub> A<sub>m′</sub>) w<sub>k</sub> + u<sub>k</sub> + √(2T) ξ<sub>k</sub></span>
<p>This is a gradient flow on an energy, so its stationary law is Gibbs and equilibrium propagation is a legal learning rule (<code>v05/organism.py</code>). Parameters: T = 0.05, dt = 0.01, λ = 4 (derived in 11.20).</p>` },

  loom: { title: "Reading the loom", html: `
<p>The organism is drawn as three columns. Information flows left to right: <strong style="color:var(--P)">senses</strong> (16 units), then <strong style="color:var(--H)">memory registers</strong> (16 registers of 2 units, numbered on their left), then <strong style="color:var(--L)">mouth</strong> (16 units).</p>
<p><strong>A unit's place in its column means nothing.</strong> Nothing inside a column is coupled: there are no neighbours. Every sense unit couples to every register (the keys), every register to every mouth unit (the answers), and the two units of a register to each other. That is all the wiring there is; the columns are only a way to draw it.</p>
<ul>
<li><strong>Hue is phase.</strong> The colour wheel is perceptually even (OKLCH). By default phases are shown relative to the senses' mean phase (<em>gauge-fixed</em>, see below), so the picture does not drift as the whole organism rotates.</li>
<li><strong>Size and glow are amplitude.</strong> A quiet register is a faint point. An engaged one is a bright pair.</li>
<li><strong>The dot on each rim</strong> is the unit's phase, like the hand of a clock.</li>
<li><strong>Threads are couplings</strong> C<sub>kj</sub>. Brightness is |C| times the activity at both ends. A thread reddens when its bond's alignment is below the CLR survival line (4/r* ≈ 0.578).</li>
<li><strong>Pulses running along a thread</strong> are the torque the bond exerts: |C| a<sub>k</sub> a<sub>j</sub> sin(θ<sub>j</sub> − θ<sub>k</sub> + arg C<sub>kj</sub>). A satisfied bond is still; tension flows.</li>
<li><strong>Spikes on the senses</strong> are the world's clamp (the cue): coloured by the cue's phase, absent on the masked sites. <strong>Gold spikes on the mouth</strong> are the teaching nudge during learning windows.</li>
</ul>
<p>Drag to orbit, scroll to zoom, hover a unit for its numbers, click a register to follow it.</p>` },

  gauge: { title: "Gauge: why phases are shown relative", html: `
<p>The energy depends only on phase <em>differences</em>, so rotating every phase by the same angle changes nothing physical (a U(1) symmetry). MOUTH is built the same way, comparing codes up to a global rotation.</p>
<p>Left alone, the global phase wanders by diffusion, which makes a raw picture spin. Gauge-fixing subtracts the senses' mean phase ψ = arg Σ<sub>P</sub> w, so what you see is the organism's internal phase structure. This is the frame <code>living_substrate.features</code> uses. Turn it off to see raw phases.</p>` },

  phases: { title: "The protocol phases", html: `
<p>One presentation is a stretch of the same trajectory, in this order (the colours of the timeline):</p>
<ul>
<li><strong style="color:#46506c">Gap</strong>: 100 free steps. The clamp is off and the organism drifts on its own.</li>
<li><strong style="color:#ffb547">Race</strong>: the cue is clamped (strength 6, on 11 of 16 sites). Every register is excitable, and inhibition lets the most strongly driven one win. In encoding mode (FE arms) recall feedback is off: L–H is scaled to 0 while the input picks the register.</li>
<li><strong style="color:#3fe0c5">Recall</strong>: the same clamp with the full couplings, so the engaged register drives the mouth. MOUTH reads the answer at the end.</li>
<li><strong style="color:#ff7ad9">Beat</strong> (self-moving arms, 11.41–11.43): the re-entrant drive feeds the mouth's own pattern back onto the senses.</li>
<li><strong style="color:#ffd36b">Learn ±</strong>: two windows with the clamp on and the mouth nudged toward (+ν), then away from (−ν), the rewarded code. The difference of their pair moments is the EP write.</li>
<li><strong style="color:#6f7bff">Rest</strong>: long free stretches. Kill-and-restart rebuilds the organism with a fresh state: its couplings are its memory, its trajectory is not.</li>
</ul>` },

  race: { title: "The race", html: `
<p>While a cue is clamped, every register's drive is its key's match to the senses: h<sub>r</sub> = |C[H<sub>r</sub>, P] w<sub>P</sub>|. Registers are bistable. The inhibition between modules (λ = 4) means the power in one register lowers every other register's growth rate. So the most strongly driven register switches on and silences the rest: a driven winner-take-all.</p>
<p>An incumbent (the register already engaged) has an advantage. A rival must be driven about <strong>1.33–1.35×</strong> harder to displace it (mean field and measurement, 11.35). That margin is why a revised cue keeps going home to its old register. Adaptation (11.41) lowers it toward 1.04.</p>
<p>The chart shows every register's amplitude through the episode, with the winner highlighted. Phase colours mark gap, race and recall.</p>` },

  mouth: { title: "MOUTH: how the answer is read", html: `
<p>The four actions are Fourier phase codes on the mouth: code<sub>v</sub>[j] = base[j] + v·q(j)·π/2 (q is the quarter of site j). MOUTH scores each code by the agreement</p>
<span class="eq">m<sub>v</sub> = | (1/16) Σ<sub>j</sub> e<sup>i(θ<sub>L,j</sub> − code<sub>v,j</sub>)</sup> |</span>
<p>and answers argmax<sub>v</sub> m<sub>v</sub>. The score ignores any global rotation of L. A decided mouth has one bar near 1. A confused one has four similar bars near 1/4 (chance for random phases is about 1/√16).</p>` },

  energy: { title: "Energy H", html: `
<p>The organism is a gradient system, and H is the energy its noisy flow descends (without the drive terms):</p>
<span class="eq">H = Σ<sub>k</sub> [−(μ/2)a² − (g/4)a⁴ + (s/6)a⁶] − Σ<sub>k&lt;j</sub> |C<sub>kj</sub>| a<sub>k</sub> a<sub>j</sub> cos(θ<sub>k</sub> − θ<sub>j</sub> − arg C<sub>kj</sub>) + λ Σ<sub>m&lt;m′</sub> A<sub>m</sub>A<sub>m′</sub></span>
<p>The three parts are each unit's own potential (oscillation and bistability), the bonds (satisfied bonds lower H), and the inhibition between registers. A clamp tilts the landscape. A settled read is a minimum. Learning reshapes the landscape so the right minimum belongs to each cue.</p>` },

  coherence: { title: "Coherence", html: `
<p>Phase synchrony of a group of units: <span class="math">R = |(1/n) Σ e<sup>iθ<sub>k</sub></sup>|</span>, 1 when all phases agree and about 1/√n when they are random. This is the Kuramoto order parameter, and the quantity <code>minimal_scaffold.measure_coherence</code> averages.</p>
<p>Under a clamp the senses follow the cue's phases, which are spread across the circle, so P's coherence is low on purpose.</p>
<p>The mouth's coherence depends on which code it holds, because the codes' base phases are random. In the re-lived seed-191 life its median rises from 0.17 on undecided reads to 0.34 on decided ones, but it is not a decision measure: MOUTH's agreement is.</p>
<p>In the field sound mode, each module's loudness is exactly its amplitude-weighted order parameter.</p>` },

  senses: { title: "The senses follow the cue", html: `
<p>How closely the sensory units hold the presented pattern: the agreement</p>
<span class="eq">A = | mean over the clamped sites of e<sup>i(θ<sub>P,j</sub> − cue<sub>j</sub>)</sup> |</span>
<p>It ignores any global rotation, as MOUTH does. Under the clamp (strength 6) it sits near 1, and the noise and the couplings from engaged registers pull it down a little. Between presentations the clamp is off, and the senses keep the last pattern only as a slowly diffusing phase memory: a neutral phase forgets as e<sup>−Dt</sup> with D = T/a² (MemoryKernel.lean, 11.14). That lingering pattern is one of the two carriers of incumbency (11.35).</p>` },

  keymatch: { title: "Key match", html: `
<p>How well a presentation fits a register's key, the W1 rule (<code>_W1Address.key_match</code>):</p>
<span class="eq">match<sub>r</sub>(u) = mean over the register's units of |K u| / (‖K‖ ‖u‖),   K = C[H<sub>r</sub>, P],  u = mask · e<sup>i·cue</sup></span>
<p>A young key matches its own cue at about 0.49. A key with 16 presentations matches at about 0.70, and other cues at about 0.21–0.50. The calibrated vigilance is 0.401 (11.19), and a mature register accepts only matches ≥ 0.583 (maturity vigilance, 11.24). The evidence gate's median bar comes from the same calibration.</p>` },

  clr: { title: "The CLR survival line", html: `
<p>The Coherence Learning Rule's bulk channel moves each bond's coupling K by</p>
<span class="eq">K̇ = η [ c · R₀(K) − 2K / r ]</span>
<p>where c is the bond's mean alignment cos Δφ, R₀ = I₁/I₀ is the Bessel ratio, and 1/r is the coupling cost. It is a gradient flow on the von Mises potential (<code>CLR.lean</code>, proven).</p>
<p><strong>A bond keeps a coupling exactly when its mean alignment exceeds 4/r</strong> (<code>CLRBondCollapse.lean</code>, proven via R₀(K) &lt; K/2). At r* = 6.92 the line is 0.578. In the organism, alignment is c<sub>kj</sub> = cos(θ<sub>k</sub> − θ<sub>j</sub> − arg C<sub>kj</sub>). The lab shows the share of strong bonds above the line, and reddens threads below it.</p>
<p>Scope (DESIGN 10.11): the line <em>detects</em> a register holding two stimuli (18–31% of its bonds fall below it). It does not separate them.</p>` },

  canon: { title: "The canon's coherence meters", html: `
<p>From <code>v03/canon_metrics.py</code> and <code>thesis_capital/quotient_capital.py</code>, evaluated on the read state:</p>
<ul>
<li><strong>I_phase</strong> (phase alignment): |Σ σ(a) e<sup>iθ</sup>| / Σ σ(a), with σ(a) = a²/(a²+0.1²).</li>
<li><strong>N_active</strong> = Σ σ(a). <strong>K̄</strong> = Σ K σσ / N_active².</li>
<li><strong>B_fb</strong>: the spectral gap 1 − |λ₂| of the random walk D⁻¹K.</li>
<li><strong>NPD</strong>: nested phase depth, the depth of coherence-gated clusters within clusters (τ_PLM = 0.3032 = R₀(K_BKT); <code>NestedDepth.lean</code>).</li>
<li><strong>ρ</strong> = N_active · K̄ · B_fb · (1 + 0.1·NPD), and the canon's product <strong>C = I_phase · ρ</strong> (retired as the capital of record on 2026-11-11; the product rule is proven; β = 0.1 is a postulate).</li>
</ul>
<p><strong>Honest note.</strong> At birth the organism's coupling graph P–H–L is <em>bipartite</em>: the random walk has an eigenvalue −1, and B_fb, ρ and C are exactly 0. Learning writes bonds inside each register, which close odd cycles, so after learning B_fb is small but nonzero (about 0.003 in a trained life), and ρ and C stay near 0. This is the known QC-1 blind spot. Meter v2 found that Q_C does not track learning in this organism. The meters are shown as the canon computes them. The informative ones here are I_phase, NPD, the CLR share, the effective rank and I_E (energy alignment).</p>` },

  spectrum: { title: "Eigenvalues of C", html: `
<p>C is Hermitian, so its 64 eigenvalues are real. Each eigenvector is a collective mode of the coupling energy: a pattern of amplitudes and phases that the bonds reward (positive eigenvalue) or penalize (negative).</p>
<p>The coupling graph is nearly bipartite (P–H–L), so the spectrum is nearly symmetric about zero, and modes come in ± pairs. Learning writes structure into C. In a trained life (the re-lived d256 seed 191), the outermost pairs grow away from the bulk of the grown, untrained keys as registers are tuned. The tuning spectrogram shows that history.</p>` },

  jacobian: { title: "The relaxation spectrum", html: `
<p>Linearize the deterministic drift around the state at the playhead: δẋ = J δx in real coordinates (128 dimensions, <code>check_memory_kernel.spectrum</code>). Each eigenvalue λ of J is a mode, and <strong>its rate −Re λ</strong> is how fast it decays. A gradient flow has a nearly real spectrum, so the lab draws the rates as a staircase: every mode sorted from slowest to fastest, on a symmetric log axis, coloured by where it lives.</p>
<ul>
<li>Rate ≈ 0: a neutral mode. Without a clamp, the global phase rotation is one (the U(1) symmetry); a clamp breaks that symmetry and removes it. Other slow modes are near-critical directions, which carry memory longest but also noise.</li>
<li>A negative rate is an unstable direction: the state is not at a fixed point but on its way somewhere, as in a race or under noise.</li>
<li>Colours: where the mode lives, <span style="color:var(--P)">P</span>, <span style="color:var(--H)">H</span> or <span style="color:var(--L)">L</span>; <span style="color:var(--bad)">red</span> is unstable.</li>
</ul>
<p>The derived memory kernel (<code>MemoryKernel.lean</code>, 11.14) says a neutral phase forgets as e<sup>−Dt</sup> with D = T/a². Passive working memory in a Hermitian medium is capped (thermal floor and 1/t information ceiling, d236).</p>` },

  ep: { title: "Learning: equilibrium propagation", html: `
<p>The organism learns by comparing two nearby equilibria of its own dynamics. With the cue clamped, it runs two windows: the mouth gently nudged toward the rewarded code (+ν), then away from it (−ν). The coupling change is the difference of the pair moments it lived through:</p>
<span class="eq">ΔC<sub>kj</sub> = η · ( ⟨w<sub>k</sub> w̄<sub>j</sub>⟩<sub>+ν</sub> − ⟨w<sub>k</sub> w̄<sub>j</sub>⟩<sub>−ν</sub> ) / 2ν,   restricted to the engaged register's bonds</span>
<p>For a gradient system at equilibrium, this contrast is the gradient of the loss. That is EP's theorem, and it holds here because C is Hermitian and the stationary law is Gibbs. It is exact only near equilibrium (DESIGN 11.15), so writes run in <em>learning windows</em>. Under the Gate's bandit protocol only success writes, toward the action taken. A failure depresses the register's answer bonds.</p>` },

  piano: { title: "The living piano", html: `
<p>Michael's picture, confirmed in the organism: <em>long-term memory lives in the couplings, the tuning of the strings, and stays latent until a cue plays it</em> (Hebb 1949; engram reactivation, Josselyn & Frankland 2018; OSCILLATORY_BIOLOGY.md).</p>
<ul>
<li>Each <strong>register is a string</strong>. Its tuning is its key (which cue plays it) and its answer (what it says).</li>
<li><strong>Playing a key</strong> presents the pattern the register's key couplings answer best: the phases of the top singular vector of C[H<sub>r</sub>, P].</li>
<li><strong>Tuning</strong> is learning. EP writes, depressions, key updates, merges and evictions are the history of how each string was tuned.</li>
<li>Rhythms decide when strings are tuned (learning windows), which strings (routing), and when they are only played (recall).</li>
</ul>` },

  gate: { title: "The evidence gate", html: `
<p>A consolidated memory should not be rewritten by one wrong outcome (EvidenceGatedRevision.lean; 11.32). When a mature register reads wrong on a cue that looks like its own (key match ≥ its age's median), a reset-CUSUM accumulates evidence:</p>
<span class="eq">S ← S + min(log(1/ε), log(1/α)/2),  revise when S ≥ log(1/α) = 4.6  (α = 0.01)</span>
<p>Here ε is the register's own failure rate, and any success resets S. A cue that does not look like the register's own is a <em>collision</em>. It is refiled elsewhere and nothing is overwritten. Biology: a memory is reconsolidated only after repeated prediction errors about its own cue.</p>` },

  selfmoving: { title: "The self-moving organism", html: `
<p>Continuous thinking needs a settled state to move on by itself (11.40–11.43):</p>
<ul>
<li><strong>Adaptation</strong> (κ, τ<sub>a</sub>): every hidden unit tires, μ → μ − κa, with τ<sub>a</sub> ȧ = |w|² − a. It acts only past a fold. The derived κ* = 0.65 brings the incumbency margin from 1.35 to about 1.04.</li>
<li><strong>The re-entrant beat</strong>: the mouth's own pattern drives the senses.
  <ul>
  <li><em>Released</em> (11.41): it chains, but it disturbs finished answers.</li>
  <li><em>Kept</em> (11.42): the relay is added to the clamp. It chains only above the clamp, where reads fall again.</li>
  <li><em>Cancelled</em> (11.43): the motor vocabulary is projected out, so a committed answer re-enters nothing and a predicted state re-enters almost whole. This is the reafference principle (von Holst & Mittelstaedt 1950).</li>
  </ul></li>
</ul>` },

  kymo: { title: "The piano roll (kymograph)", html: `
<p>Every unit's state over time. Columns are time and rows are units: the senses at the top, the 16 registers' 32 units in the middle, the mouth at the bottom. Hue is phase (gauge-fixed) and brightness is amplitude.</p>
<p>What to look for:</p>
<ul>
<li>The cue's colours appearing on P at clamp onset.</li>
<li>One register lighting up in the race.</li>
<li>The mouth's rows settling into the stripes of a code.</li>
<li>Gold learning windows where the mouth's pattern is pushed toward the rewarded code.</li>
</ul>` },

  observables: { title: "Observables", html: `<p>Fast observables come from every frame in the browser: energy, coherence, the race and MOUTH. Slow ones come from the canon's Python meters on each episode's read state, as the probe stores them: I_phase, NPD, the CLR share and the effective rank. Click any card for its definition.</p>` },
  reward: { title: "Reward rate", html: `<p>The share of rewarded training episodes over a moving window of the last 24. Under the Gate's bandit protocol, reward is the only teacher. There are no answer labels, so a cue's rule is learned only from which actions get rewarded.</p>` },
  carved: { title: "Registers carved", html: `<p>How many of the 16 registers hold a memory, meaning their key has been written (<em>carved</em>) by an accepted presentation. A young register has fewer than 8 key updates and a mature one at least 8 (N_MATURE). Duplicates of one cue are merged by co-recognition (11.31). Stale young registers are freed when room is needed (V014s eviction).</p>` },
  fatigue: { title: "Adaptation (fatigue)", html: `<p>With adaptation on, each hidden unit's slow variable a<sub>i</sub> tracks its power with time constant τ<sub>a</sub>, and its excitability falls by κ·a<sub>i</sub>. An engaged register tires and a quiet one recovers. The EP learning windows freeze it, so writes stay exact.</p>` },
};

export function ex(key) { return EX[key] || { title: key, html: "<p>No explanation yet.</p>" }; }
