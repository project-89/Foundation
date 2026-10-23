#!/bin/sh
# 11.55 (DESIGN 11.55; dev check, no claim; expectations committed before this run): step 0, the unified organism.
# 1. Equivalence: FEMSGIWSR3off (the beat off) must equal FEMSGIWS bit for bit (R16 A12 ladder, width 16, seeds 101-102).
# 2. Only if identical: the Gate (every gate_life part, bandit, 96 per cue) on seeds 241-248 for FEMSGIWSR3 (U, the
#    unified organism) and FEMSGIWS (S, the screen without the beat); FEMSGR3 on these seeds is d264_gate_routed_beat/R3.
cd "$(dirname "$0")/../../../../v15" || exit 1
OUT=../v09/artifacts/v014_dev/d274_unified
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
export NURSERY_KERNEL=1
$PY scale_study.py --grid "IWS:k2,16,ladder,12;IWSR3off:k2,16,ladder,12" --seed-list 101,102 --workers 4 \
    --out $OUT/equiv > $OUT/equiv.log 2>&1
$PY - "$OUT/equiv" > $OUT/equiv.txt 2>&1 <<'PYEOF'
import glob, json, os, sys
d = sys.argv[1]
ok = True
for s in (101, 102):
    a = json.load(open(os.path.join(d, f"IWS-k2_R16_ladder12_{s}.json")))
    b = json.load(open(os.path.join(d, f"IWSR3off-k2_R16_ladder12_{s}.json")))
    skip = {"arm", "seconds", "train_seconds"}
    diff = [k for k in a if k not in skip and a[k] != b.get(k)]
    print(s, "IDENTICAL" if not diff else f"DIFFER in {diff}")
    ok = ok and not diff
print("EQUIVALENCE PASS" if ok else "EQUIVALENCE FAIL")
PYEOF
grep -q "EQUIVALENCE PASS" $OUT/equiv.txt || { echo stopped > $OUT/done.flag; exit 1; }
SEEDS=241,242,243,244,245,246,247,248
mkdir -p $OUT/U $OUT/S
$PY gate_life.py --seeds $SEEDS --teach bandit --variant lv-resC-cal-L4-MV583-FEMSGIWSR3 --workers 4 --out $OUT/U \
    > $OUT/U/run.log 2>&1 &
$PY gate_life.py --seeds $SEEDS --teach bandit --variant lv-resC-cal-L4-MV583-FEMSGIWS --workers 3 --out $OUT/S \
    > $OUT/S/run.log 2>&1 &
wait
for ARM in U S; do
  $PY gate_life.py --score --seeds $SEEDS --out $OUT/$ARM > $OUT/$ARM/score_241-248.txt 2>&1
done
echo done > $OUT/done.flag
