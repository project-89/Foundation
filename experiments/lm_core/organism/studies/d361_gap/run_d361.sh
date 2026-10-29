#!/bin/bash
# d361 (DESIGN 11.133): the gap, trace (development, no claim). The many-cues world (d352's sequence_world, K = 16,
# T = 6, 256 pairs per context for target 0, at most 12 blocks per new target), 64 registers, bank 384, replayed with
# a read-only probe (trace_seq.py). First FS4R on 105 (must reproduce d352's stored FS4R_105), then FS4RX and FS4RX_CBP
# on 105-108. Worker cap in $CAPF (default 1). Then read_seq.py on every trace and the replay check.
cd "$(dirname "$0")"
export ORGANISM_SPARSE=reduced
PY=/Users/parzival/.pyenv/versions/3.11.2/bin/python3
CAPF=${CAPF:-/Users/parzival/workspace/foundation-runs/cap-d361}
cap() { c=$(cat "$CAPF" 2>/dev/null); echo "${c:-1}"; }
busy() { jobs -rp | wc -l | tr -d ' '; }
BASE='"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit", "split_recency": "unit", "split_records": false, "split_inherit": false, "merge": false'
FS4R='"context_mode": "gain", "gain_split": "sibling", "gain_rule": "bar", "imprint": "recruited", "context_gain": 0.4, "context_leak": 0.7, "gain_dead": 0.4, "gain_up": 0.4, "fit_dead": 0.3, "failure_home": "gate", "row_rule": "delta", "gain_bar": 0.15, "gain_ramp": 0.15, "row_fail": "sure", "sibling_recency": true'
X='"recruit_exclude": "marked"'
CBP='"claim_bells": 0.15, "claim_center": "population"'
SIZE='"registers": 64, "bank": 384'
mkdir -p trace
echo "$(date '+%F %T') d361 starting"
run() {  # name seed extra
  while [ "$(busy)" -ge "$(cap)" ]; do sleep 10; done
  $PY trace_seq.py $2 "{$BASE, $3, $SIZE}" trace/$1_$2.json > trace/$1_$2.log 2>&1 &
  echo "$(date '+%F %T') started $1 $2"; sleep 2
}
run FS4R 105 "$FS4R"
for s in 105 106 107 108; do
  run FS4RX $s "$FS4R, $X"
  run FS4RX_CBP $s "$FS4R, $X, $CBP"
done
wait
echo "== replay check: FS4R 105 against d352's stored run"
$PY - <<'PY'
import json
a = json.load(open("trace/FS4R_105.json")); b = json.load(open("../d352_sequence/results/FS4R_105.json"))
same = all(a[k] == b[k] for k in ("target0_last_quarter", "final", "in_use")) and all(
    x["curve"] == y["curve"] and x["errors"] == y["errors"] for x, y in zip(a["targets"], b["targets"]))
print("REPLAY EQUAL" if same else "REPLAY DIFFERS", a["final"], b["final"])
PY
echo "== read_seq"
$PY read_seq.py trace/FS4R_105.json trace/FS4RX_10?.json trace/FS4RX_CBP_10?.json
echo "$(date '+%F %T') d361 finished"
