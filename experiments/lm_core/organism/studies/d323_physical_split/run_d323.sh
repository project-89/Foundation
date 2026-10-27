#!/bin/bash
# d323 (DESIGN 11.103): calibration of the physical split's first pieces; development seeds, no claim.
# (0) equivalence checks against c17eccbaf (results/eq/old_c17eccbaf_105_24.json: seed 105, 24 per combination);
# (1) the context world for P1 and P2 on 105-112; (2) the Gate's life and controls for P1 and P2 on 101-104.
# At most 8 processes at once.
cd "$(dirname "$0")"
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
W=../d318_context/context_world.py
E='"context_learning": "eligibility", "context_depression": 0.5'
mkdir -p results/world results/gate results/eq
echo "$(date '+%F %T') d323 starting"
# name | seed | per combination | extra
todo=("default|105|24|{$E}" "lit|105|24|{$E, \"evidence_address\": \"lit\"}")
for s in 105 106 107 108 109 110 111 112; do
  todo+=("P1|$s|192|{$E, \"evidence_address\": \"lit\", \"split_recency\": \"unit\"}")
  todo+=("P2|$s|192|{$E, \"evidence_address\": \"lit\", \"split_recency\": \"unit\", \"split_records\": false}")
done
for j in "${todo[@]}"; do
  IFS='|' read -r name s per js <<< "$j"
  while [ "$(jobs -r | wc -l)" -ge 8 ]; do sleep 5; done
  if [ "$per" = 24 ]; then out=results/eq/${name}_${s}_24; else out=results/world/${name}_$s; fi
  $PY $W $s 5.0 $out.json -0.3 $per 2.0 "$js" > $out.log 2>&1 &
done
wait
echo "$(date '+%F %T') context world done"
$PY - <<'PY'
import json
old = json.load(open("results/eq/old_c17eccbaf_105_24.json"))
for name in ("default", "lit"):
    new = json.load(open(f"results/eq/{name}_105_24.json"))
    extra = {k: new.pop(k, None) for k in ("time_per_trial", "filing_stats")}
    a = {k: v for k, v in old.items() if k not in ("seconds", "extra")}
    b = {k: v for k, v in new.items() if k not in ("seconds", "extra")}
    print(f"equivalence {name}: {'IDENTICAL' if a == b else 'DIFFERENT ' + str([k for k in a if a[k] != b.get(k)])} {extra}")
PY
$PY ../d320_eligibility/score.py results/world P1 P2
CORE='"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": true, "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace", "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional", "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0, "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0, "bank": 384, "bank_source": "slots"'
CTX="\"context_weight\": 5.0, \"context_split_bar\": -0.3, \"context_consistency\": 2.0, $E, \"evidence_address\": \"lit\", \"split_recency\": \"unit\""
CJ="{\"P1\": {$CORE, $CTX}, \"P2\": {$CORE, $CTX, \"split_records\": false}}"
echo "$CJ" > results/gate.config.json
$PY ../../run_experiments.py --config-json "$CJ" --configs P1,P2 --parts life,controls --seeds 101,102,103,104 --workers 8 --out results/gate
for c in P1 P2; do echo "== $c"; $PY ../../run_experiments.py --config-json "$CJ" --score --configs $c --seeds 101,102,103,104 --out results/gate; done
$PY - <<'PY'
import json, glob
for c in ("P1", "P2"):
    for f in sorted(glob.glob(f"results/gate/{c}_R64_W64_life_*.json")):
        a = json.load(open(f))["routing"]["address"]
        print(c, f[-8:-5], {k: v for k, v in a.items() if "split" in k or k.startswith("outcome") or k == "phys_gate_opened"})
PY
echo "$(date '+%F %T') d323 finished"
