#!/usr/bin/env python3
"""
Archived standalone freshness audit script (Opus 5.5 §1.2 Items 2 & 3 + S5).

Searches ALL 4 roots (foundation-runs, foundation-scratch, foundation-lean-integrate2,
foundation-organism) with ZERO run/study directory prunes (skipping only VCS/build/cache
dirs and binary extensions) for ALL proposed Part B seed blocks:
  - 2501-2516 (prior draft block; caught in DESIGN.md L36963)
  - 2601-2616 (Gate Cohort 2 2601-2608 + Gate reserve 2609-2616)
  - 2701-2708 (deferred Pacemaker 2x2 block)
  - 2801-2824 (Cohort 1 2801-2808 + extension 2809-2816 + replacement 2817-2824)

Performs:
  1. Exhaustive filename & content scan with 100%-accounting mutually exclusive category breakdown.
  2. Complete recursive JSON walk collecting every integer (scalars & list items) under any key
     whose name contains 'seed' (case-insensitive).
  3. Range/sequence sweep grep (`range(a, b)`, `seq a b`, `{a..b}`) across all .py/.sh/.md files.

Strictly READ-ONLY on all 4 roots; writes ONLY to mute_home_test/freshness_audit_v2.{json,log}.
"""
from __future__ import annotations

import collections
import datetime as dt
import hashlib
import json
import os
import re
import stat

os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/mute_home_test"
ROOTS = [
    "/Users/parzival/workspace/foundation-runs",
    "/Users/parzival/workspace/foundation-scratch",
    "/Users/parzival/workspace/foundation-lean-integrate2",
    "/Users/parzival/workspace/foundation-organism",
]
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".lake", ".numba_cache", "numba_cache"}
SKIP_EXTS = {
    ".pkl", ".npz", ".npy", ".nbc", ".nbi", ".png", ".pdf", ".jpg",
    ".tar", ".gz", ".zip", ".o", ".so", ".dylib", ".olean", ".ilean", ".pyc",
}

BLOCKS = {
    "2501-2516": set(range(2501, 2517)),
    "2601-2616": set(range(2601, 2617)),
    "2701-2708": set(range(2701, 2709)),
    "2801-2824": set(range(2801, 2825)),
}
ALL_TARGET_INTS = set().union(*BLOCKS.values())

RAW_RE = re.compile(r"(?<![0-9])(250[1-9]|251[0-6]|260[1-9]|261[0-6]|270[1-8]|280[1-9]|281[0-9]|282[0-4])(?![0-9])")
NONHEX_RE = re.compile(r"(?<![0-9a-fA-F])(250[1-9]|251[0-6]|260[1-9]|261[0-6]|270[1-8]|280[1-9]|281[0-9]|282[0-4])(?![0-9a-fA-F])")
FLOAT_DEC_RE = re.compile(r"\.(250[1-9]|251[0-6]|260[1-9]|261[0-6]|270[1-8]|280[1-9]|281[0-9]|282[0-4])(?![0-9])")
SCI_TARGET_RE = re.compile(r"(?<![0-9a-fA-F])2\.[5678][0-9]*[eE]\+?0?3(?![0-9a-fA-F])")
RANGE_RE = re.compile(r"range\(\s*(\d+)\s*,\s*(\d+)(?:\s*,\s*(\d+))?\s*\)|\{(\d+)\.\.(\d+)\}|seq\s+(\d+)\s+(\d+)")


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def block_of(n: int) -> str:
    for bname, bset in BLOCKS.items():
        if n in bset:
            return bname
    return "unknown"


def is_own_doc(path: str) -> bool:
    return (
        path.startswith(OUT_ROOT + "/")
        or "opus55_mute_home_partA_prereg" in path
        or "bundle_mute_home_partA_prereg" in path
    )


def walk_json_seed_ints(obj, hits: list, key_path: str = "", under_seed_key: bool = False):
    """Recursively collect every integer (including list items) under any key containing 'seed'."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            ks = str(k)
            is_sk = under_seed_key or ("seed" in ks.lower())
            walk_json_seed_ints(v, hits, f"{key_path}.{ks}" if key_path else ks, is_sk)
    elif isinstance(obj, list):
        for idx, v in enumerate(obj):
            if under_seed_key and isinstance(v, int) and not isinstance(v, bool) and v in ALL_TARGET_INTS:
                hits.append({"key_path": f"{key_path}[{idx}]", "value": int(v), "block": block_of(int(v))})
            elif isinstance(v, (dict, list)):
                walk_json_seed_ints(v, hits, f"{key_path}[{idx}]", under_seed_key)
    elif under_seed_key and isinstance(obj, int) and not isinstance(obj, bool) and obj in ALL_TARGET_INTS:
        hits.append({"key_path": key_path, "value": int(obj), "block": block_of(int(obj))})


def classify_content_hit(path: str, txt: str) -> str:
    """Mutually exclusive exhaustive classification for every raw content hit."""
    if is_own_doc(path):
        return "own_partA_or_opus_doc"
    if not NONHEX_RE.search(txt):
        return "hex_hash_only"
    # Check if every non-hex occurrence is preceded by '.' (float decimal)
    nonhex_spans = [m for m in NONHEX_RE.finditer(txt)]
    if all(m.start() > 0 and txt[m.start() - 1] == "." for m in nonhex_spans):
        return "float_decimal_only"
    if path.endswith("DESIGN.md") or "research_2026-11-21/law/review.md" in path:
        return "design_md_or_law_review_unregistered_draft"
    if path.endswith(".json"):
        return "json_non_seed_numeric_or_hex"
    if "/reconciliation/" in path or "/proof/" in path or "/work_objects/" in path or "/events/" in path:
        return "historical_program_receipt_or_hash"
    return "other_external_text_numeric"


def main():
    t0 = dt.datetime.now(tz=dt.timezone.utc)
    files_scanned = 0
    json_files_parsed = 0
    json_parse_errors = 0

    name_cat_counts = collections.Counter()
    nonhex_external_name_hits = []
    content_cat_counts = collections.Counter()
    content_block_counts = {b: collections.Counter() for b in BLOCKS}
    other_external_samples = []
    design_draft_hits = []
    recursive_json_seed_hits = []
    range_sweep_hits = []

    for root in ROOTS:
        print(f"  Scanning root: {root} (files_scanned so far={files_scanned})...", flush=True)
        for dp, dns, fns in os.walk(root):
            dns[:] = sorted(d for d in dns if d not in SKIP_DIRS)
            bdp = os.path.basename(dp)
            if RAW_RE.search(bdp):
                if is_own_doc(dp):
                    name_cat_counts["own_doc_dir"] += 1
                elif not NONHEX_RE.search(bdp):
                    name_cat_counts["hex_hash_dir"] += 1
                else:
                    name_cat_counts["external_nonhex_dir"] += 1
                    nonhex_external_name_hits.append({"kind": "dir", "path": dp, "matches": sorted(set(NONHEX_RE.findall(bdp)))})

            for fn in sorted(fns):
                full = os.path.join(dp, fn)
                if RAW_RE.search(fn):
                    if is_own_doc(full):
                        name_cat_counts["own_doc_file"] += 1
                    elif not NONHEX_RE.search(fn):
                        name_cat_counts["hex_hash_file"] += 1
                    else:
                        name_cat_counts["external_nonhex_file"] += 1
                        nonhex_external_name_hits.append({"kind": "file", "path": full, "matches": sorted(set(NONHEX_RE.findall(fn)))})

                ext = os.path.splitext(fn)[1].lower()
                if ext in SKIP_EXTS:
                    continue
                try:
                    st = os.stat(full)
                    if not stat.S_ISREG(st.st_mode) or st.st_size > 20 * 1024 * 1024:
                        continue
                    data = open(full, "rb").read()
                    if b"\x00" in data[:4096]:
                        continue
                    txt = data.decode("utf-8", errors="ignore")
                except OSError:
                    continue
                files_scanned += 1
                if files_scanned % 10000 == 0:
                    print(f"    ... scanned {files_scanned} text files (parsed {json_files_parsed} candidate JSONs)", flush=True)

                # 1. Raw content hit classification
                ms = sorted(set(RAW_RE.findall(txt)))
                if ms:
                    cat = classify_content_hit(full, txt)
                    content_cat_counts[cat] += 1
                    hit_blocks = {block_of(int(x)) for x in ms}
                    for b in hit_blocks:
                        content_block_counts[b][cat] += 1
                    if cat == "design_md_or_law_review_unregistered_draft":
                        lines_found = []
                        for lno, ln in enumerate(txt.splitlines(), 1):
                            if NONHEX_RE.search(ln) and not (
                                all(m.start() > 0 and ln[m.start() - 1] == "." for m in NONHEX_RE.finditer(ln))
                            ):
                                lines_found.append({"line": lno, "matches": sorted(set(NONHEX_RE.findall(ln))), "text": ln.strip()[:140]})
                        design_draft_hits.append({"path": full, "lines": lines_found[:10]})
                    elif cat == "other_external_text_numeric" and len(other_external_samples) < 40:
                        for lno, ln in enumerate(txt.splitlines(), 1):
                            if NONHEX_RE.search(ln):
                                other_external_samples.append({"path": full, "line": lno, "matches": sorted(set(NONHEX_RE.findall(ln))), "text": ln.strip()[:140]})
                                break

                # 2. Complete recursive JSON integer walk under any key containing 'seed'
                # Exact fast guard: any JSON int in 2501..2824 must appear either as raw digits (ms)
                # or scientific notation matching SCI_TARGET_RE.
                if ext == ".json" and not is_own_doc(full):
                    if ms or SCI_TARGET_RE.search(txt):
                        if ("seed" in txt) or ("SEED" in txt) or ("Seed" in txt) or ("seed" in txt.lower()):
                            try:
                                obj = json.loads(txt)
                                json_files_parsed += 1
                                jhits = []
                                walk_json_seed_ints(obj, jhits)
                                if jhits:
                                    recursive_json_seed_hits.append({"path": full, "hits": jhits[:20], "n_hits": len(jhits)})
                            except Exception:
                                json_parse_errors += 1

                # 3. range() / {a..b} / seq sweep grep across .py / .sh / .md
                if ext in (".py", ".sh", ".md") and not is_own_doc(full):
                    if ("range(" in txt) or (".." in txt) or ("seq " in txt):
                        for lno, ln in enumerate(txt.splitlines(), 1):
                            for m in RANGE_RE.finditer(ln):
                                if m.group(1) is not None:
                                    a, b = int(m.group(1)), int(m.group(2))
                                    step = int(m.group(3)) if m.group(3) else 1
                                    if step <= 0 or b - a > 100000:
                                        continue
                                    rng_vals = set(range(a, b, step))
                                elif m.group(4) is not None:
                                    a, b = int(m.group(4)), int(m.group(5))
                                    if b - a > 100000:
                                        continue
                                    rng_vals = set(range(a, b + 1))
                                else:
                                    a, b = int(m.group(6)), int(m.group(7))
                                    if b - a > 100000:
                                        continue
                                    rng_vals = set(range(a, b + 1))
                                ov = rng_vals & ALL_TARGET_INTS
                                if ov:
                                    range_sweep_hits.append({
                                        "path": full,
                                        "line": lno,
                                        "expr": m.group(0),
                                        "overlap_blocks": sorted({block_of(x) for x in ov}),
                                        "n_overlap": len(ov),
                                        "text": ln.strip()[:140],
                                    })

    # Check exact accounting: sum(cat_counts) == total
    total_name_hits = sum(name_cat_counts.values())
    total_content_hits = sum(content_cat_counts.values())

    # Deduplicate design_draft_hits by basename (multiple run-* snapshots copy DESIGN.md)
    design_unique_lines = {}
    for h in design_draft_hits:
        key = os.path.basename(h["path"])
        if key not in design_unique_lines:
            design_unique_lines[key] = {"example_path": h["path"], "lines": h["lines"]}

    out = {
        "generated_utc": t0.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "elapsed_seconds": round((dt.datetime.now(tz=dt.timezone.utc) - t0).total_seconds(), 2),
        "roots": ROOTS,
        "blocks_searched": {k: [min(v), max(v)] for k, v in BLOCKS.items()},
        "skipped_dirs": sorted(SKIP_DIRS),
        "skipped_exts": sorted(SKIP_EXTS),
        "text_files_scanned": files_scanned,
        "json_files_with_seed_key_parsed": json_files_parsed,
        "json_parse_errors": json_parse_errors,
        "name_hits_total": total_name_hits,
        "name_hits_by_category": dict(name_cat_counts),
        "nonhex_external_name_hits": nonhex_external_name_hits,
        "content_hits_total": total_content_hits,
        "content_hits_by_category": dict(content_cat_counts),
        "content_hits_by_block_and_category": {b: dict(c) for b, c in content_block_counts.items()},
        "recursive_json_seed_hits_count": len(recursive_json_seed_hits),
        "recursive_json_seed_hits": recursive_json_seed_hits,
        "range_sweep_hits_count": len(range_sweep_hits),
        "range_sweep_hits": range_sweep_hits,
        "design_draft_unique_hits": design_unique_lines,
        "other_external_samples": other_external_samples,
    }

    jpath = os.path.join(OUT_ROOT, "freshness_audit_v2.json")
    with open(jpath, "w") as f:
        json.dump(out, f, indent=2)

    lpath = os.path.join(OUT_ROOT, "freshness_audit_v2.log")
    with open(lpath, "w") as f:
        f.write(f"# Freshness Audit v2 (Opus 5.5 §1.2 Items 2-3 & S5) — {out['generated_utc']}\n")
        f.write(f"Blocks: {out['blocks_searched']}\n")
        f.write(f"Text files scanned: {files_scanned}, JSON w/ seed parsed: {json_files_parsed} (errors: {json_parse_errors})\n")
        f.write(f"Name hits total: {total_name_hits} -> {dict(name_cat_counts)}\n")
        f.write(f"Content hits total: {total_content_hits} -> {dict(content_cat_counts)}\n")
        f.write(f"Recursive JSON seed integer hits: {len(recursive_json_seed_hits)}\n")
        for h in recursive_json_seed_hits:
            f.write(f"  JSON_SEED: {h}\n")
        f.write(f"Range/seq sweep hits: {len(range_sweep_hits)}\n")
        for h in range_sweep_hits:
            f.write(f"  RANGE: {h}\n")
        f.write(f"Design/review draft hits (unique basenames): {len(design_unique_lines)}\n")
        for k, v in design_unique_lines.items():
            f.write(f"  DRAFT {k}: {v}\n")

    print(
        f"DONE freshness_audit_v2 in {out['elapsed_seconds']}s: "
        f"scanned={files_scanned}, json_parsed={json_files_parsed}, "
        f"nonhex_ext_names={len(nonhex_external_name_hits)}, "
        f"recursive_json_seed_hits={len(recursive_json_seed_hits)}, "
        f"range_sweep_hits={len(range_sweep_hits)}\n"
        f"  json_sha={sha256_file(jpath)}\n"
        f"  log_sha={sha256_file(lpath)}",
        flush=True,
    )


if __name__ == "__main__":
    main()
