"""build_data.py: the data of the LT registry page. Sources: Foundation docs/LT_MAP.md (full index, triage of
2026-07-08), docs/REGISTER_TRIAGE_2026-07-08.md (sectors), the parent registry (titles, documents), the electron
tranche of 2026-11-13, and the LT ids cited in today's Lean sources. Read-only. Writes data.json."""
import json, os, re, subprocess, yaml
W2 = "/Users/parzival/workspace/foundation-lean-integrate2"
CL = "/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice"
HERE = os.path.dirname(os.path.abspath(__file__))
reg = {e["id"]: e for e in yaml.safe_load(open(f"{CL}/research_registry/theorem_registry.yaml"))["entries"]}
rows = []
for line in open(f"{W2}/docs/LT_MAP.md"):
    m = re.match(r"^\| (LT-\d+[a-z]?) \| (.*?) \| (.*?) \| (.*?) \| (.*) \|\s*$", line)
    if not m or m.group(3).strip() not in ("MIG", "KN", "DN", "SI", "ST", "HYP"):
        continue
    i, mig, tri, label, summ = [x.strip() for x in m.groups()]
    t = re.match(r"^\*\*(.*?)\*\*(?:\s*[—-]\s*(.*))?$", summ)
    title, note = (t.group(1), t.group(2) or "") if t else (summ, "")
    rows.append({"id": i, "mig": mig, "tri": tri, "label": label, "title": title, "note": note})
def num(i): return int(re.match(r"LT-(\d+)", i).group(1))
SECT = {"gravity": [38, 200], "mass and QED": [58] + list(range(69, 77)) + [94, 95, 98, 99] + list(range(102, 123)) + list(range(147, 181)) + [192, 199, 216, 218],
        "genesis": [193, 195, 196, 197, 198, 217, 219, 220], "mind": list(range(22, 34)) + [202], "fluids": [17, 37, 96, 204, 205, 206]}
core = {l.split("\t")[0] for l in open(os.path.join(HERE, "..", "electron_tranche.tsv")) if "\tcore\t" in l}
dep = {l.split("\t")[0] for l in open(os.path.join(HERE, "..", "electron_tranche.tsv")) if "\tdependency\t" in l}
r = subprocess.run(["grep", "-rhoE", r"LT-[0-9]+", f"{W2}/Foundation", "--include=*.lean"], capture_output=True, text=True)
lean = {int(x.split("-")[1]) for x in r.stdout.split()}
for x in rows:
    n = num(x["id"])
    x["sector"] = ""
    if x["tri"] == "SI":
        for k, v in SECT.items():
            if n in v: x["sector"] = k
        if x["id"] == "LT-203b": x["sector"] = "mind"
        if x["id"] == "LT-203a": x["sector"] = "fluids"
    x["electron"] = "core" if x["id"] in core else ("dep" if x["id"] in dep else "")
    x["lean"] = n in lean
    e = reg.get(x["id"], {})
    x["doc"] = str(e.get("primary_doc") or "")
    x["regtitle"] = str(e.get("title") or "")
json.dump(rows, open(os.path.join(HERE, "data.json"), "w"), ensure_ascii=False)
import collections
print(len(rows), "rows;", "tri", dict(collections.Counter(x["tri"] for x in rows)), "| mig", dict(collections.Counter(x["mig"] for x in rows)))
print("sector", dict(collections.Counter(x["sector"] for x in rows if x["tri"] == "SI")), "| electron", dict(collections.Counter(x["electron"] for x in rows)), "| cited in Lean", sum(x["lean"] for x in rows))
print("titles differing from the registry's:", sum(1 for x in rows if x["regtitle"] and x["regtitle"].strip() != x["title"].strip()), "| ids not in registry:", [x["id"] for x in rows if x["id"] not in reg][:8])
print("sample:", json.dumps(rows[0], ensure_ascii=False)[:300])
print("longest title", max(len(x["title"]) for x in rows), "| longest note", max(len(x["note"]) for x in rows))
