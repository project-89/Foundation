# Brief: credit assignment in an oscillator organism (the long-run cascade, and the echo)

## The organism (only what the questions need)
A physical learner built from coupled oscillators. Memory slots ("homes") are small groups of oscillators. Each slot
has a KEY (it recognizes a cue's input pattern) and ANSWER couplings to a shared "mouth" (4 actions). Each slot also
drives a bank of 6 "bells" (damped oscillators at log-spaced decay rates, e-folds 2 to 486 presentations): whenever a
slot is active ("lit") it strikes its bells, so the bank holds a decaying record of which slots were active when.

A presentation: a cue arrives; at its onset the bells are READ (each bell's amplitude above its slow average, in units
of its thermal spread; only bells above a 3-sigma barrier count; one divisive pool per rate band; a global norm). Each
slot's ROW (learned weights from bells to that slot's gain; delta rule on reward, step 0.5) gives a gain. Slots whose
keys accept the cue race (a physical winner-take-all); the winner's answer is read on the mouth. Reward is ONE SCALAR
(right/wrong), broadcast.

Per-slot slow variables and failure rules (all present in the current organism):
- confidence c: on a reward c <- 0.7c + 0.3; on a failure c <- (1 - 0.3h)c (h a "home" factor from the row's match).
- surprise s: on a failure s <- 0.8s + c (leaks in time); when s >= 1.2 the slot's evidence gate OPENS: its answer is
  wiped (a changed rule), c = s = 0 (or, if its failures look like a different situation, the cue is filed anew on a
  new slot: a "split").
- protection: a failure cuts the produced action out of the slot's answer couplings by 0.5, but only while c < 0.4.
- avoidance ("inhibition of return", built so a revising slot tries untried actions): every failure stores an
  anti-Hebbian mouth coupling against the produced action for that slot; it is switched on during that slot's recall
  only while c < 0.4; a reward clears it.
- failures reach every slot lit at the outcome (not only the winner).
- sibling search: a confident slot that fails where its row has not proven the context hands the trial to a sibling.

## The world
Trials of 17 presentations: a context cue (8 classes, random), the same 15 "filler" cues in a fixed order, then a
target cue (2, random). The target's correct action depends on the context class (mod 4) and the target cue, so the
context must be remembered 16 presentations back (through the bells). Eight "owner" homes end up answering the eight
(class pair, target) combinations. With a good reading the organism reaches 0.76-0.88 at a quarter of the training.

## What we found
1. Long training oscillates (accuracy 0.81-0.93 with dips to 0.53-0.66, recurring). Errors: mostly a wrong owner of
   the same target cue winning (a ROUTING error, the rows misread the context), plus "the right home won but answered
   wrong", plus a few stray homes born from splits. The owners never change, and between dips the rows separate the
   classes well (the right owner's row beats the best wrong one by 0.6-1.0 on average; behind on 2-14% of onsets).
2. The CASCADE: after a home's win is "stolen" (it answered another class's trial, wrongly), its next own-class answer
   is wrong 10.7-27% of the time, against 3-4% after a right own-class answer; after a wrong own-class answer, 40-48%
   wrong again. Own-class wrong answers surge exactly in the dips.
3. A "place judge" was tried: each slot keeps a slow prototype of the readings at its own successes; a failure is
   charged to the slot only as far as the reading is its own usual place, and spared when it sits in another answerer's
   usual place (a reading that is nobody's place charges as usual, so real rule changes still revise). Offline the
   prototype separates wrong winners (cosine 0.13-0.28) from owners' own trials (0.46-0.48). Online it fired 127 times
   but did NOT break the cascade (ratio 3.4 -> 2.9), and the dip got deeper.
4. Reading the code afterwards: the hub is the confidence c. Two or three stolen failures take a mature slot under 0.4;
   then (a) its stored avoidance of its own right answer switches on, (b) its answer starts being cut, (c) lit
   bystanders (e.g. the right owner, lit as the race's runner-up) also lose confidence. Diagnostics now running: the
   avoidance off; the outcome sent to the winner only.
5. Candidate fix: confidence on several clocks (slower units at rates 0.1, 0.03 with the same law; protection and the
   avoidance switch read the most mature unit; an opened gate resets them), like Fusi's cascade synapse.
6. The ECHO: at the next trial's target, the previous trial's target home (struck 17 back, one more than the context)
   holds 27% of the pooled reading. Trials whose previous trial had the same class are answered better (+0.05 to
   +0.17); the extra errors after a different-class trial are routing errors (wrong homes win), not damaged answers.

## Questions (answer from first principles; the core idea is that intelligence is a physical force acting through
## oscillation, and that only departures from equilibrium may act)
1. Is the diagnosis right? What else could produce "a stolen win makes a home fail its own class 3-6 times as often,
   and failures persist at 40-48%"?
2. What is the right PHYSICAL rule for routing a scalar reward's credit among couplings (the place/row vs the answer),
   so a routing error does not damage an innocent answer, while a genuinely changed rule is still revised fast?
3. Evaluate confidence on several clocks. What does it break (revision speed; tasks where a rule changes)? Better?
4. The echo: a physical mechanism that keeps the previous target's strike from biasing the next decision, without
   discarding information in worlds where the previous outcome matters.
5. What are we not seeing?
Be concrete (equations or rules where you can); 600-1,200 words.
