"""coverage.py: which parent-corpus files bear on alpha / BKT / vortex-knot / CLR, and which of them the eight
reports of 2026-11-12 cite. Read-only. Counts by folder; writes the uncited relevant files to uncited.txt."""
import os, re, glob, collections
CL = "/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice"
RD = "/Users/parzival/workspace/foundation-lean-integrate2/experiments/lm_core/organism/studies/d1250_readings"
reports = "\n".join(open(p, errors="ignore").read() for p in sorted(glob.glob(RD + "/alpha_*.md") + glob.glob(RD + "/vortex_*.md")))
TERMS = {
 "alpha": re.compile(r"fine.structure|1/137|137\.0|\balpha_?(em|fs)\b|1/\\?alpha|α\s*=|1/α", re.I),
 "bkt": re.compile(r"\bBKT\b|Kosterlitz|2/\\?pi\b|2/π", re.I),
 "vortex": re.compile(r"vortex|vortices|skyrmion|hedgehog|\bknot|winding number", re.I),
 "clr": re.compile(r"\bCLR\b"),
}
FOLDERS = ["journal", "papers/current/lattice_theory", "papers/current/alpha", "papers/opus_45", "explorable",
           "experiments/lattice_theory/scripts", "experiments/lattice_theory/out", "research_registry", "docs"]
rows, uncited, relevant = [], [], []
for f in FOLDERS:
    base = os.path.join(CL, f)
    if not os.path.isdir(base):
        rows.append((f, "absent")); continue
    n = rel = cited = 0
    by = collections.Counter(); byc = collections.Counter()
    for dp, dn, fn in os.walk(base):
        dn[:] = [d for d in dn if d not in ("node_modules", ".git", "__pycache__", ".next", "dist")]
        for name in fn:
            if not name.endswith((".md", ".py", ".tex", ".json", ".yaml", ".yml", ".txt", ".rs")): continue
            p = os.path.join(dp, name); n += 1
            try:
                if os.path.getsize(p) > 3_000_000: continue
                t = open(p, errors="ignore").read()
            except OSError: continue
            hit = [k for k, r in TERMS.items() if len(r.findall(t)) >= (3 if k != "clr" else 5)]
            core = [k for k in hit if k != "clr"]
            if not core: continue
            rel += 1
            stem = os.path.splitext(name)[0]
            c = (stem in reports) or (name in reports)
            cited += c
            for k in hit: by[k] += 1; byc[k] += c
            relevant.append((f, os.path.relpath(p, CL), ",".join(hit), len(t), int(c)))
            if not c: uncited.append((f, os.path.relpath(p, CL), ",".join(hit), len(t)))
    rows.append((f, n, rel, cited, dict(by), dict(byc)))
for r in rows: print(r)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "uncited.txt"), "w").write(
    "\n".join("\t".join(map(str, u)) for u in sorted(uncited)) + "\n")
print("uncited relevant files:", len(uncited))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "relevant.txt"), "w").write(
    "\n".join("\t".join(map(str, u)) for u in sorted(relevant)) + "\n")
