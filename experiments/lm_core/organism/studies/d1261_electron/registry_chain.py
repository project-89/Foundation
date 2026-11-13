"""registry_chain.py: dates and dependencies for the theorem registry (read-only; git log only), and the electron
tranche: every entry whose title bears on the electron or on its coupling to light, plus everything they depend on."""
import os, re, subprocess, collections, yaml
CL = "/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice"
WAY = "/Users/parzival/workspace/oneirocom/project89/wayfaring"
OUT = os.path.dirname(os.path.abspath(__file__))
E = yaml.safe_load(open(os.path.join(CL, "research_registry", "theorem_registry.yaml")))["entries"]
by = {e["id"]: e for e in E}
EL = re.compile(r"electron|lepton|muon|tau\b|fermion|dirac|spin|g-factor|g factor|g-2|schwinger|anomalous|charge|mass\b|koide|compton|zeeman|magnetic moment", re.I)
EM = re.compile(r"photon|maxwell|gauge|electromagnet|coulomb|QED|U\(1\)|ward|vacuum polar", re.I)
def deps(e):
    d = (e.get("depends_on") or []) + (e.get("dependencies") or [])
    out = []
    for x in d if isinstance(d, list) else [d]:
        out += re.findall(r"LT-\d+[a-z]?", str(x))
    return [x for x in out if x in by]
def first_date(doc):
    if not doc: return ""
    rel = os.path.join("06_intelligence/coherence_lattice", str(doc).split(" ")[0])
    r = subprocess.run(["git", "-C", WAY, "log", "--diff-filter=A", "--follow", "--format=%ad", "--date=short", "--", rel],
                       capture_output=True, text=True)
    lines = [x for x in r.stdout.splitlines() if x.strip()]
    return lines[-1] if lines else ""
core = [e["id"] for e in E if EL.search(str(e.get("title"))) or EM.search(str(e.get("title")))]
closure, stack = set(core), list(core)
while stack:
    for d in deps(by[stack.pop()]):
        if d not in closure:
            closure.add(d); stack.append(d)
order = [e["id"] for e in E if e["id"] in closure]
rows = []
for i in order:
    e = by[i]
    doc = e.get("primary_doc") or ""
    p = os.path.join(CL, str(doc).split(" ")[0])
    size = os.path.getsize(p) if os.path.isfile(p) else (-1 if not os.path.exists(p) else 0)
    rows.append((i, e.get("claim_label"), first_date(doc), "core" if i in core else "dependency", size, ",".join(deps(e)), str(e.get("title"))[:100], doc))
open(os.path.join(OUT, "electron_tranche.tsv"), "w").write("id\tlabel\tfirst_commit\tkind\tdoc_bytes\tdepends_on\ttitle\tprimary_doc\n" + "\n".join("\t".join(map(str, r)) for r in rows) + "\n")
print("electron or light-coupling by title:", len(core), "| with everything they depend on:", len(closure), "of", len(E))
print("labels in the tranche:", dict(collections.Counter(str(by[i].get('claim_label')) for i in order)))
dates = sorted(r[2] for r in rows if r[2])
print("first commits of their documents:", dates[0] if dates else None, "to", dates[-1] if dates else None, "| by month:", dict(sorted(collections.Counter(d[:7] for d in dates).items())))
print("documents: total %.2f MB; missing %d; shared files %d" % (sum(max(r[4], 0) for r in rows) / 1e6, sum(r[4] == -1 for r in rows), len(rows) - len(set(r[7] for r in rows))))
print("first ten:", ", ".join(order[:10]), "... last ten:", ", ".join(order[-10:]))
