"""registry_map.py: a mechanical map of the theorem registry. Read-only. For every entry: id, title, label, status,
whether its primary document and its verification artifacts exist, how many notes it carries and whether a note
changes its standing. Writes registry_map.tsv and prints counts."""
import os, re, sys, collections
import yaml
CL = "/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice"
OUT = os.path.dirname(os.path.abspath(__file__))
d = yaml.safe_load(open(os.path.join(CL, "research_registry", "theorem_registry.yaml")))
E = d["entries"]
print("entries:", len(E), "| last_updated:", d.get("last_updated"))
keys = collections.Counter(k for e in E for k in e)
print("fields:", dict(keys.most_common()))
print("claim_label:", dict(collections.Counter(str(e.get("claim_label")) for e in E)))
print("status:", dict(collections.Counter(str(e.get("status")) for e in E)))
WORDS = re.compile(r"REFUTED|RETRACT|WRONG|SUPERSEDED|DOWNGRAD|HONEST-STATUS|NOT (?:YET )?DERIVED|EMPIRICAL|CONJECTURE|NEGATIVE|NO-GO|FAILS?\b|ERRAT", re.I)
TOPIC = {
 "electron": re.compile(r"electron|lepton|muon|tau\b|fermion|dirac|spin|g-factor|g factor|g-2|schwinger|anomalous|charge|mass\b|koide|compton|zeeman|magnetic moment", re.I),
 "photon_em": re.compile(r"photon|maxwell|gauge|electromagnet|coulomb|QED|U\(1\)|ward|vacuum polar", re.I),
 "alpha": re.compile(r"alpha|fine.structure|137", re.I),
 "vortex": re.compile(r"vortex|vortic|skyrm|winding|topolog|BKT|kosterlitz", re.I),
 "gravity": re.compile(r"gravit|metric|einstein|newton|curvature|spacetime", re.I),
 "clr": re.compile(r"\bCLR\b|coupling.learning|plasticity|hebb", re.I),
}
def exists(p):
    p = str(p).split(" ")[0].split("#")[0].split(":")[0] if not os.path.exists(os.path.join(CL, str(p))) else str(p)
    return os.path.exists(os.path.join(CL, p))
rows, topic_n = [], collections.Counter()
miss_doc = miss_art = flagged = 0
for e in E:
    notes = e.get("notes") or []
    notes = notes if isinstance(notes, list) else [notes]
    text = " ".join(str(n) for n in notes)
    flags = sorted(set(m.upper() for m in WORDS.findall(text)))
    arts = e.get("verification_artifacts") or []
    arts = arts if isinstance(arts, list) else [arts]
    doc = e.get("primary_doc") or ""
    doc_ok = exists(doc) if doc else False
    art_ok = sum(exists(a) for a in arts)
    blob = (str(e.get("title")) + " " + text)
    topics = [k for k, r in TOPIC.items() if r.search(str(e.get("title")))]
    for k in topics: topic_n[k] += 1
    miss_doc += (not doc_ok); miss_art += (len(arts) > 0 and art_ok < len(arts)); flagged += bool(flags)
    rows.append((e.get("id"), e.get("claim_label"), e.get("status"), int(doc_ok), f"{art_ok}/{len(arts)}", len(notes), len(text),
                 ",".join(flags), ",".join(topics), str(e.get("title"))[:110], doc))
open(os.path.join(OUT, "registry_map.tsv"), "w").write(
    "id\tlabel\tstatus\tdoc_exists\tartifacts_found\tnotes\tnote_chars\tflags\ttopics\ttitle\tprimary_doc\n"
    + "\n".join("\t".join(map(str, r)) for r in rows) + "\n")
print("primary document missing:", miss_doc, "| entries with a missing artifact:", miss_art, "| entries whose notes carry a standing-changing word:", flagged)
print("by topic (title only):", dict(topic_n))
ids = [r[0] for r in rows]
print("first ids:", ids[:6], "... last ids:", ids[-6:])
print("total note text:", sum(r[6] for r in rows), "chars")
