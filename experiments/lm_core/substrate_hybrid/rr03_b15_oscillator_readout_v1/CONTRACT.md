# B15 prospective phase-reader contract

2026-09-22, before implementation, fixture execution, proof search or compilation.
User explicitly requests testing genuine phase retrieval of digitally learned
associations without supplying an answer to the oscillator. Architecture
unassigned; LMHYP-0043 instrument only. Base main57374df3. Dependency B14 toy
Decision6cf2d41b922c1f4abe40a5ea122472ee6f67ddfe6a0c27a25926ea17d575f721.

## Object, input firewall and fixed mapping

Use byte-identical complete graph.rs, fields.rs, kuramoto.rs from WAYFARING
89263b8c as identified in TARGET_ASSESSMENT. Minimal extracted-module Rust
harness, not fullcrate, parallelEP, CLR or production-engine qualification.
Import receipts and exact source hashes precede any build. Direct dependencies
rand=0.8.5, rand_distr=0.4.3, serde=1.0.228, serde_json=1.0.150; derive-enabled
serde. Offline lockfile generated before registration; all resolved source
checksums and rustc/cargo1.90.0 identities sealed. No download/install/network.

Each JSON-lines reader request contains only `weights` (3x16 strict signed
integers, each within +/-32*2^24), `signs` (16 strict integers +/-1), `mode`
(evolved/frozen/severed) and `steps` (exactly1 or512). Deny unknown/duplicate
fields, wrong types/shapes, trailing data, oversize line>16KiB. No key, label,
expected answer, reference score, target phase, query outcome or arbitrary seed
crosses this process boundary. Expected answers exist only in the evaluator.
Line errors return typed rejection and process continues; no silent coercion.

Use36nodes: positive rail i0..15, negative rail16+i, anchor32, outputs33..35.
For each output in bit order, add once each of32rail edges in node order,
then its anchor edge; from_edges supplies reciprocal incidences. Verify99
undirected198directededges and assign by actual CSR endpoints. For coordinate
w=int/2^24, Kpositive=max(w,0)/512, Knegative=max(-w,0)/512; perform integer
to f32 conversion then division by exact power of two2^33. Set k_slow0,
k_fastencoded, k_succempty,k_min0,k_max10. Verify no clipping/reciprocity loss.
AnchorK1. Positive cue phase is f32 FRAC_PI_2 for sign+1, f32(3*FRAC_PI_2)
for sign-1; negative rail swaps these. Anchor0, all outputinitialtheta0.

Exactly512 single-substep calls for ordinary read (1 only fixed one-step
fixtures):dtf32(1/16),omega0,noise_d0,per_node_noiseNone,driveNone,
drive_scale0. Before AND after each call reset all33clamps to their frozen
values. Never reset outputs. Fixed StdRng seed0 per request, with all underlying
RngCore draws counted; zero noise still samples Normal for every node/step.
No convergence-based earlyexit, plateau test, answer-conditioned computation,
atan(dot) initialization, digitaldot read or fallback. Couplings frozen perquery.
Frozen control performs zero solvercalls but same validated graph/encoding;
severed control zeros ONLY learned rail edges, retaining anchors and allsteps.

Output final phases as exact f32 bits; decoder promotes finalf32 to f64,
subtracts promoted f32TAU when angle>promoted f32PI, requires finite
signedangle within[-1,1] radians, then score=128*tan(angle) in f64.
Nonfinite/outofbranch fails; decode each bit strictly score>0.5=>1,
score<-0.5=>0,elseunknown; all3bits needed. Errorgate failures are evaluator
failures, never reader feedback. Trace output at steps0,1,2,4,8,16,32,64,128,
256,512 (availableprefix for1step), clamp/graph/config identifiers, perrequest
countedRNGdraws and explicit costs. No saved desired labels inside graph/metadata.

## Numerical ruler and qualification census

Evaluator computes exact rational z_b=sum_i weights_bi*sign_i/(4*2^24)
from request, never sends it to reader. Convert reported f64 score to exact
rational via as_integer_ratio and require absoluteerror<=1/64 for every
evolved512step score. Independent firststep real reference:
theta=(1/16)*z/128; compare circular finalphase error<=2^-19 radians.
This validates a finite fixture census, not a global f32 library theorem.
For512step fixtures additionally require decoded decisions match the exact
reference whenever all exact bit scores have distance>1/64 from both thresholds.
No accuracy requirement at an ambiguous threshold; error remains required.

Freeze16 valid banks. Let S=2^24, all three bitrows identical except case15;
unmentioned coordinates zero. Cases:
0 allzero;1 w0=4S;2 w0=-4S;3 all16weights32S;
4 all16weights-32S;5 alternating32S,-32S;
6 allweights32S with alternatingsigns;7 w0=2S;
8 w0=-2S;9 w0=2S+4;10 w0=2S-4;
11 w0=-2S+4;12 w0=-2S-4;
13 allweights1;14 alternating(32S),(1-32S);
15 bitrowb has weight atindexb=(b+1)*4S and all otherszero.
Signs are all+1 except case6. For every case run512steps in each of3modes
(48requests); separately run1step evolved for all16 (16requests). Exact
total64validrequests. For frozen/severed all finalscores exactlyzero and no
false nonzero decodedlabel; require strict positiveevolved-v-null error gap
on cases1,2,3,4,15. No selected subset replaces anyfailed evolvedfixture.

Eight invalidrequests: wrongweightrowcount; wrongcolumncount; weightBOUND+1;
zero sign;15signs;steps2;unknownmode;extra field`expected`. Allmustreject.
Four ruler checks are evaluator-only: accept exacterror0 and1/64 boundary,
reject1/64+1/S, rejectnonfinite. These are not oscillatorqueries.
Full qualification:72readerrequests,4rulerchecks; preserve allrows, failures,
raw streams, buildmetadata and corpusSHA. No B14performancequeries here.

## Costs, recovery and resource envelope

Count each solvercall, all36nodeupdates,198edge-sine evaluations,
36Normalsamples,72f32phase remainders,33clamp assignments twicepercall;
actual RNG corecalls separately. Also graph/encoding96logicalweights,
198directedweights, allstatearrays/CSRindices, request/responsebytes,
decoder3tancalls and tracevolume. Declare units not CPUinstructions. Record
serialized graph/coupling/phase/config and originalinteger weights plus request
and RNGpolicy to expose temporary duplication; no byte-efficiency claim.
Fresh process per bounded batch; later toy repeat savedrequests in a second
process to establish deterministic recovery without labelhistory replay.

Engineering native900s/internal780s including exactlyone offline releasebuild,
2GiB cooperativeRSS,free5GiB,stdout/stderr16MiB each,newartifacts64MiB,
temporary buildtree512MiB. CARGO_TARGET_DIR inside owned RUN_TMP, jobs1,
incrementaloff, no wholecrate. Preserve buildfailure and anypartialfixturedata;
no automaticretry,precisionchange,smaller census,tuning or kernelpatch.
One source/software Review plus atmostone adjudicatedcorrection/recheck.

## Formal and learned-state stages

After qualification acceptance, separately register focused Lean: nonnegative
dual-rail decomposition, trigonometric drift identity, principal equilibrium
identity/stability conditions, and threshold-error composition. Explicit
premises for finite-step/f32 error; no universal numericalaccuracy claim.
Allowedaxioms only, no registry/NodeMeta edit; freeze ownedinventory before
one compiler run. Formal limits900saggregate,24GiBRSS,5GiBfree,noMathlibbuild.

Then a separate frozen toy reads all128 saved projected B14 checkpoints and
all1936 corresponding chronological queryrecords, without rerunning B14learning
or selecting successfulcheckpoints. This is intentionally a saved-learned-state
retrieval test, NOT a new online learning run. Retain the original128attempts,
32acquisitions96revisions chronology,912current112unknown488window424expired
querydenominators; metadataabstains only as B14 dictates. No labels enterreader.
Evolved/frozen/severedphase arms eachreceive allknowncurrent/windowbankqueries;
otherqueries remain explicitunknown outcomes in full denominator. Unchanged
B14digital, exact andKV savedresults are labelled inheritedcomparators, not
new equalcompute execution. No runtimelearnerororacle accesses those controls.

The complete toy manifest will freeze exact corpus hashes, decisions, full
census/resources and recoveryrequests after qualification/formal acceptance,
before any learned-state phase execution. Positivephase-mediatedretrieval needs
all1400answerablecurrent/window correct, allnumericalerrors<=1/64, all1936
queries accounted, unchangedmetadata outcomes, and strict ablation failure on
nonzerolearnedscores. Everyexpiredtruth remains inreportedtotals; KV424expired
and smallerbytecount remain adverse facts. Allarmszerooutcomeselectionbudget.
Native1800s/internal1680s,2GiBRSS,5GiBfree,16MiBstreams,128MiBnewartifacts,
512MiBbuildcap. No prediction of success, no heldout/independentvalidation claim.

Independent savedresults Review, distinctDecision, exactintegration and scoped
synthesis follow each execution. No target answerlaundering, deviceclaim,
oscillator-nativeplasticity,EP,CLR,transformer,scientificcredit,architecture/rung,
hypothesisstate,infinitelearningorbroader milestonepromotion. Initial target
notes remain advisory; this fullcontract needs its own bounded design review.
