#!/bin/bash
# 11.334 driver (development look, kernel only). Started once, by hand, from a snapshot under foundation-runs/d1334/code.
# Order: (1) checks now: 11.329's kernel binary by its checksum, the lists against make_on.py, the four final states
# of 11.329 copied; (2) waits for a FILE trigger, the organism test's log (d1331/run_1331.log) showing "done rc" for
# its first four runs, so that the machine stays at eight workers; (3) the four lists side by side through 11.319's
# runner. The reader is not run here. A second start is refused (marker file).
R=/Users/parzival/workspace/foundation-runs; E=$R/d1334; PREV=$R/d1329; LOG=$R/d1331/run_1331.log
O=$E/code/experiments/lm_core/organism; ST=$O/studies; S=$ST/d1334_edge192_on
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
SUM=89f3df4103297c47440588cb70a9eb351e1efeacf6b694cb7a7265e5e1ab0215
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMBA_NUM_THREADS=1
say() { echo "$(date '+%F %T') $*"; }
[ -e $E/started ] && { say "11.334: a driver was already started here; this one leaves"; exit 1; }
mkdir -p $E/lists_check $E/parents $E/out; date '+%F %T' > $E/started
say "11.334 checks"
[ "$(shasum -a 256 $PREV/bin/lattice_kernel | cut -d' ' -f1)" = "$SUM" ] || { say "11.334: stops (the kernel binary is not 11.329's)"; exit 1; }
( cd $S && nice -n 10 $PY -B make_on.py lists $E/lists_check > $E/make_lists.log 2>&1 ) || { say "11.334: stops (make_on.py lists)"; exit 1; }
for k in 1 2 3 4; do cmp -s $S/jobs_N_$k.txt $E/lists_check/jobs_N_$k.txt || { say "11.334: stops (jobs_N_$k.txt is not what make_on.py writes)"; exit 1; }; done
( cd $S && nice -n 10 $PY -B make_on.py parents $E/parents $PREV/out > $E/make_parents.log 2>&1 ) || { say "11.334: stops (parents)"; exit 1; }
[ -s $ST/d1319_kernel_qual/run_list_fast.sh ] && [ -s $O/fast_lattice/fast_hebb.py ] || { say "11.334: stops (the runner or the wrapper is missing)"; exit 1; }
say "11.334 checks hold; waiting for the first four organism runs of 11.331 to end"
until [ "$(grep -cE '(RE|RP)64_230[12] done rc' $LOG)" -ge 4 ] || grep -qE '11\.331 done$' $LOG; do sleep 60; done
say "11.334 starts its four runs"
KP=""
for k in 1 2 3 4; do $ST/d1319_kernel_qual/run_list_fast.sh $S/jobs_N_$k.txt $E/out $E/parents $PREV/bin/lattice_kernel > $E/list_N_$k.log 2>&1 & KP="$KP $!"; done
wait $KP
grep -h FAILED $E/list_N_*.log > $E/failed_runs.txt 2>/dev/null
say "11.334 done: $(ls $E/out/N_*.json 2>/dev/null | wc -l | tr -d ' ') of 4 outputs, $(wc -l < $E/failed_runs.txt | tr -d ' ') failed"
