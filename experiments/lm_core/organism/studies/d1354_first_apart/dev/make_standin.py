"""development only: stand-ins for the reader of 11.354, made from 11.352's stored runs (no dynamics)."""
import json, os, sys
R52 = "/Users/parzival/workspace/foundation-runs/d1352/runs"
OUT = sys.argv[1]
KT_FROM = sys.argv[2] if len(sys.argv) > 2 else "B107_t2"
def make(new, old, t, add, look):
    j = json.load(open(f"{R52}/{old}.json")); lw = json.load(open(f"{R52}/{old}.json.law.json"))
    j["extra"] = dict({k: v for k, v in j["extra"].items() if k not in ("measure_first", "keep_recall")}, **add)
    j.pop("noise_tag", None)
    if t: j["noise_tag"] = t
    lw["noise_tag"] = t
    if look:
        snaps = [{"sequences": c["sequences"], "items": c["sequences"] * 33, "in_use": c["in_use"], "stats": c["stats"]} for c in lw["checkpoints"][:-1]]
        json.dump({"asked": [384, 768, 1536, 2560], "items": 135168, "snaps": snaps}, open(f"{OUT}/{new}.json.snaps.json", "w"))
        lw["checkpoints"] = lw["checkpoints"][-1:]
    json.dump(j, open(f"{OUT}/{new}.json", "w")); json.dump(lw, open(f"{OUT}/{new}.json.law.json", "w"))
    for e in (".pm.json", ".final.pkl", ".json.trace.npz"):
        dst = f"{OUT}/{new}{e}"
        if os.path.lexists(dst): os.remove(dst)
        os.symlink(f"{R52}/{old}{e}", dst)
make("KT107_t2", KT_FROM, 2, {"keep_recall": True}, False)
make("B107_t3", "B107_t0", 3, {}, True); make("B107_t4", "B107_t1", 4, {}, True)
src = ["F107_t0", "F107_t1", "F107_t2", "B107_t0", "B107_t1", "B107_t2"]
for t in range(6):
    make(f"FK107_t{t}", src[t], t, {"measure_first": True, "keep_recall": True}, True)
    make(f"PK107_t{t}", src[5 - t], t, {"measure_first": "peek", "keep_recall": True}, True)
print("stand-ins written to", OUT)
