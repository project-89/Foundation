"""The experiments registry: the program's own record, read in place (nothing is copied or rewritten).

Sources: every version's DESIGN.md (v03 ... v15), each heading a registry entry with its text; the canon documents the
program works from (the Gate, the W1 preregistration, the biology note); and the artifact folders and logs under
v09/artifacts, linked to an entry by the d-numbers its text names (d258 -> d258_selfmoving/...).
"""

from __future__ import annotations

import os
import re

from . import NG

VERSIONS = ("v15", "v14", "v13", "v12", "v11", "v10", "v09", "v08", "v05", "v04", "v03")
DOCS = {
    "gate": ("GATE_SCOPED_v0.md", "The Gate (scoped v0): the rungs R1-R6 and their criteria"),
    "prereg-w1": ("w1/PREREG_W1.md", "W1 preregistration: worlds, draws and frozen criteria"),
    "biology": ("v15/OSCILLATORY_BIOLOGY.md", "Oscillatory biology: what the brain does with rhythms, mapped to the organism"),
    "readme": ("README.md", "nursery_gate_v0 README"),
}
ART_ROOTS = (os.path.join(NG, "v09", "artifacts", "v014_dev"), os.path.join(NG, "v09", "artifacts", "dev"))
HEAD = re.compile(r"^(#{2,3})\s+(.*)$")
NUM = re.compile(r"^((?:\d+\.)*\d+)\.?\s+(.*)$")
DNUM = re.compile(r"\bd(\d{2,3})[a-z]?\b")
_cache: dict = {}


def _design_path(ver):
    for name in ("DESIGN.md", "DESIGN_CHECKPOINT.md"):
        p = os.path.join(NG, ver, name)
        if os.path.exists(p):
            return p
    return None


def _parse(ver, path):
    mtime = os.path.getmtime(path)
    hit = _cache.get(path)
    if hit and hit[0] == mtime:
        return hit[1]
    lines = open(path, encoding="utf-8").read().split("\n")
    heads = [(i, len(m.group(1)), m.group(2).strip()) for i, line in enumerate(lines) if (m := HEAD.match(line))]
    out, parent = [], None
    for j, (i, level, title) in enumerate(heads):
        end = heads[j + 1][0] if j + 1 < len(heads) else len(lines)
        body = "\n".join(lines[i + 1:end]).strip("\n")
        m = NUM.match(title)
        num, name = (m.group(1), m.group(2)) if m else (None, title)
        ds = sorted({int(x) for x in DNUM.findall(title + "\n" + body)})
        title_ds = sorted({int(x) for x in DNUM.findall(title)})
        eid = f"{ver}:{num or j}"
        e = {"id": eid, "version": ver, "level": level, "num": num, "title": name, "line": i + 1, "lines": end - i,
             "d": title_ds, "d_all": ds, "parent": parent if level == 3 else None,
             "scripts": sorted(set(re.findall(r"([a-z_0-9]+)\.py", title))),
             "words": len(body.split()), "derived": bool(re.search(r"deriv", title, re.I)),
             "preregistered": bool(re.search(r"committed before|prereg|declared before", title + body[:600], re.I)),
             "date": (re.search(r"20\d\d-\d\d-\d\d", title + "\n" + body[:800]) or [None])[0]}
        e["_body"] = body
        if level == 2:
            parent = eid
        out.append(e)
    _cache[path] = (mtime, out)
    return out


def _artifacts():
    found = {}
    for root in ART_ROOTS:
        if not os.path.isdir(root):
            continue
        for name in os.listdir(root):
            m = re.match(r"(?:probe_)?d(\d{2,3})", name)
            if m:
                found.setdefault(int(m.group(1)), []).append(os.path.join(root, name))
    return found


def listing():
    out = []
    for ver in VERSIONS:
        p = _design_path(ver)
        if p:
            for e in _parse(ver, p):
                out.append({k: v for k, v in e.items() if not k.startswith("_")})
    docs = [{"id": f"doc:{k}", "version": "canon", "title": t, "path": p} for k, (p, t) in DOCS.items()
            if os.path.exists(os.path.join(NG, p))]
    return {"entries": out, "docs": docs}


def _files(paths, limit=60):
    out = []
    for p in paths:
        if os.path.isdir(p):
            for dp, _, fs in os.walk(p):
                for f in sorted(fs):
                    fp = os.path.join(dp, f)
                    out.append({"path": os.path.relpath(fp, NG), "size": os.path.getsize(fp)})
                    if len(out) >= limit:
                        return out
        elif os.path.exists(p):
            out.append({"path": os.path.relpath(p, NG), "size": os.path.getsize(p)})
    return out


def entry(eid: str):
    if eid.startswith("doc:"):
        rel, title = DOCS[eid[4:]]
        return {"id": eid, "title": title, "body": open(os.path.join(NG, rel), encoding="utf-8").read(), "path": rel,
                "artifacts": []}
    ver = eid.split(":")[0]
    for e in _parse(ver, _design_path(ver)):
        if e["id"] == eid:
            arts = _artifacts()
            paths = [p for d in e["d"] for p in arts.get(d, [])]
            for root in ART_ROOTS:                  # artifacts named after the script the title names
                if not os.path.isdir(root):
                    continue
                for dname in os.listdir(root):
                    dp = os.path.join(root, dname)
                    if os.path.isdir(dp) and any(f.startswith(tuple(e["scripts"])) for f in os.listdir(dp)) and e["scripts"]:
                        paths.append(dp)
            if not paths:
                paths = [p for d in e["d_all"][:3] for p in arts.get(d, [])]
            files = _files(list(dict.fromkeys(paths)))
            return {**{k: v for k, v in e.items() if not k.startswith("_")}, "body": e["_body"], "artifacts": files,
                    "path": os.path.relpath(_design_path(ver), NG)}
    raise KeyError(eid)


def read_artifact(rel: str, limit: int = 400_000) -> str:
    p = os.path.realpath(os.path.join(NG, rel))
    if not p.startswith(os.path.realpath(NG) + os.sep) or not os.path.isfile(p):
        raise FileNotFoundError(rel)
    if not p.endswith((".json", ".log", ".md", ".txt", ".out", ".jsonl", ".csv", ".py")):
        raise PermissionError(rel)
    with open(p, encoding="utf-8", errors="replace") as f:
        return f.read(limit)
