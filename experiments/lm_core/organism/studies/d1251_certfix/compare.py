"""compare.py NEW STORED: every field of two certificate files except "seconds" (and "run" if only the folder differs)."""
import json, sys
a, b = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
keys = sorted(set(a) | set(b))
diff = [k for k in keys if k != "seconds" and a.get(k) != b.get(k)]
print(f"{len(keys) - 1} fields compared; differing: {diff if diff else 'none'}")
print("replay_identical", a.get("replay_identical"), "| bound holds", a.get("bound", {}).get("holds"), "| owner recalls", a.get("owner_recalls"),
      "| certified", a.get("share_certified"))
sys.exit(1 if diff else 0)
