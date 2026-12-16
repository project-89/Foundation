"""Replay fixed LP100 candidates, score without reference coordinates, then compare."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations, product
import json
from pathlib import Path
import platform
import subprocess
from tempfile import TemporaryDirectory

import numpy as np
import scipy

from centered_contact import ARMS, FACTORS, ROOT, lp100, ref, require, score

DOC = ROOT / "docs/audits/centered-contact"
PANELS = {"blind": {"1vii": 36, "1crn": 46, "1pgb": 56},
          "kink": {"1le1": 12, "1l2y": 20, "1fsd": 28, "1vii": 36}}
GENERATORS = ("multi", "base", "frozen_hi")
SEEDS = {"blind": range(20000, 20008), "kink": range(9000, 9012)}
SCHEMA = "centered-contact-v1"
digest, git = lp100.digest, lp100.git


def encode(obj):
    return (json.dumps(obj, allow_nan=False, sort_keys=True, separators=(",", ":"))+"\n").encode()


def source_manifest():
    inputs = lp100.check_inputs()
    require(digest(lp100.RECEIPT.read_bytes()) ==
            "6ad35ff461c9ec13b7b55a0521302a189f9895d192ac799c863de45fc8e46237", "LP100 receipt")
    require(digest(FACTORS.read_bytes()) ==
            "070adb72b410e7263fd62a9b30aa28003ca1f4481d3859a3066191fffc24c8eb", "LP096 receipt")
    prior = json.loads(lp100.RECEIPT.read_bytes())
    require(inputs == prior["provenance"]["inputs"], "LP100 source changes")
    files = [DOC/"protocol.md", lp100.RECEIPT, FACTORS,
             ROOT/"Foundation/Rung3_Biology/LivingPeptideCliffordRotorsAndKineticAnnealing.lean",
             *(ROOT/"Tools"/f for f in ("CenteredContact.lean", "ContactResolution.lean",
                                        "centered_contact.py", "contact_panel.py",
                                        "test_centered_contact.py"))]
    return {**inputs, **{str(f.relative_to(ROOT)): digest(f.read_bytes()) for f in files}}


def jobs():
    return [(kind, pid, arm, seed) for kind in PANELS
            for pid, arm, seed in product(PANELS[kind], GENERATORS, SEEDS[kind])]


def replay(job):
    kind, pid, arm, seed = job
    chain = ref.load_pdb_chain(pid)
    aa = chain["aa"]
    require(len(aa) == PANELS[kind][pid], "target length")
    if kind == "blind":
        x, info = lp100.blind(aa, arm, seed)
    else:
        x, info = lp100.kink(chain, arm, seed)
    scores, side = score(aa, x)
    # Freeze every score before assessing the result against the reference.
    metrics = lp100.score(x, chain)
    return dict(kind=kind, target=pid, generator=arm, seed=seed, scores=scores, side=side,
                torsion_sha256=digest(x.tobytes()), torsions=x.tolist(),
                initial=info.get("initial_rmsd"), **metrics)


def check_rows(rows, prior):
    require(len(rows) == len(jobs()), "panel size")
    for r, (kind, pid, arm, seed) in zip(rows, jobs(), strict=True):
        require((r["kind"], r["target"], r["generator"], r["seed"]) ==
                (kind, pid, arm, seed) and set(r["scores"]) == set(ARMS), "split or arm")
        past = next(t for t in prior[kind][pid][arm] if t["seed"] == seed)
        x = np.array(r["torsions"], dtype=np.float64)
        require(x.shape == (3, PANELS[kind][pid]) and
                digest(x.tobytes()) == r["torsion_sha256"] == past["torsion_sha256"], "path parity")
        for field in ("rmsd_ang", "gdt_ts", "E_rescore_living"):
            require(r[field] == past[field], f"LP100 {field} parity")
        require(r["initial"] == past.get("initial_rmsd"), "initial geometry")
        require(abs(r["scores"]["bead"]-r["E_rescore_living"]) < 1e-8, "bead parity")
    encode(rows)


def rank(rows, key):
    """Concordance credits a tied score with half a win. Exclude tied RMSDs."""
    correct2 = count = 0
    for a, b in combinations(rows, 2):
        delta = a["rmsd_ang"] - b["rmsd_ang"]
        if delta == 0:
            continue
        count += 1
        diff = key(a)-key(b)
        correct2 += 1 if diff == 0 else 2*int(diff*delta > 0)
    selected = min(rows, key=lambda r: (key(r), GENERATORS.index(r["generator"]), r["seed"]))
    return dict(pairs=count, correct_twice=correct2, agreement=correct2/(2*count),
                pick=[selected["generator"], selected["seed"]], rmsd=selected["rmsd_ang"],
                gdt=selected["gdt_ts"])


def panel(rows):
    def by_arm(arm):
        return rank(rows, lambda r: r["scores"][arm])
    result = {a: by_arm(a) for a in ARMS}
    approx = rank(rows, lambda r: r["scores"]["bead"]+(r["side"]["iso16"]-r["side"]["bead"]))
    activations = [r["side"]["masked"] for r in rows]
    return dict(arms=result, iso16=approx,
                iso_max_delta=max(abs(r["side"]["iso32"]-r["side"]["iso16"]) for r in rows),
                masked=sum(activations), edges=sum(r["side"]["edges"] for r in rows),
                mean_release=float(np.mean([r["scores"]["shared"]-r["scores"]["split"] for r in rows])),
                oracle=min(r["rmsd_ang"] for r in rows), initial=rows[0]["initial"],
                within={g: {a: rank([r for r in rows if r["generator"] == g],
                                   lambda r: r["scores"][a]) for a in ("bead", "split")}
                        for g in GENERATORS})


def summarize(rows):
    tables = {k: {p: panel([r for r in rows if r["kind"] == k and r["target"] == p])
                  for p in PANELS[k]} for k in PANELS}
    blind = [x["arms"] for x in tables["blind"].values()]
    def wins(a, b):
        return all(t[a]["correct_twice"] > t[b]["correct_twice"] for t in blind)
    iso_stable = all(
        (t["arms"]["split"]["correct_twice"] > t["arms"]["isotropic"]["correct_twice"]) ==
        (t["arms"]["split"]["correct_twice"] > t["iso16"]["correct_twice"])
        for t in tables["blind"].values())
    gates = dict(
        blind_ranking=(wins("split", "bead") and wins("split", "isotropic")) if iso_stable else None,
        blind_selection=all(t["split"]["rmsd"] < t["bead"]["rmsd"] and
                            t["split"]["gdt"] > t["bead"]["gdt"] for t in blind),
        independent=wins("split", "shared"),
        weights=wins("split", "unit") and wins("split", "frozen_atoms"),
        direction=wins("split", "split_range") and wins("bead", "bead_range"),
        coupling=all(wins("split", a) for a in ("base", "frozen_hi", "split_hi")),
        kink=all(t["arms"]["split"]["rmsd"] < min(t["initial"]-.5, t["arms"]["bead"]["rmsd"])
                 for t in tables["kink"].values()))
    return {"panels": tables, "gates": gates, "isotropic_comparison_stable": iso_stable}


def run(folder, workers):
    require(not git("status", "--porcelain", "--untracked-files=all"), "run at clean lock")
    commit = git("rev-parse", "HEAD")
    manifest = source_manifest()
    previous = json.loads(lp100.RECEIPT.read_bytes())
    with TemporaryDirectory(prefix="centered-kernel-") as tmp:
        kernel = lp100.compile_benchmark(Path(tmp))
        require(kernel == previous["provenance"]["kernel_sha256"], "compiled source")
        with ProcessPoolExecutor(workers, initializer=lp100.init_worker,
                                 initargs=(Path(tmp),)) as pool:
            rows = []
            for n, row in enumerate(pool.map(replay, jobs()), 1):
                rows.append(row)
                if n % 12 == 0:
                    print(n, row["kind"], row["target"], flush=True)
    check_rows(rows, previous["rows"])
    require(git("rev-parse", "HEAD") == commit and not git("status", "--porcelain"),
            "source changed during evaluation")
    rec = dict(schema=SCHEMA, source_commit=commit, inputs=manifest,
               pre_run_bundle_sha256=digest(encode(manifest)), kernel_sha256=kernel,
               versions=dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__),
               rows=rows, summary=summarize(rows))
    folder.mkdir(parents=True, exist_ok=False)
    path = folder/"panel.json"
    path.write_bytes(encode(rec))
    path.with_suffix(".json.sha256").write_text(sidecar(path))
    return path


def sidecar(path):
    return f"{digest(path.read_bytes())}  {path.name}\n"


def verify(path):
    require(path.with_suffix(".json.sha256").read_text() == sidecar(path), "receipt digest")
    rec = json.loads(path.read_bytes())
    manifest = source_manifest()
    require(rec["schema"] == SCHEMA and manifest == rec["inputs"] and
            digest(encode(manifest)) == rec["pre_run_bundle_sha256"], "input digest")
    for f, h in manifest.items():
        require(digest(subprocess.check_output(
            ["git", "show", rec["source_commit"]+":"+f], cwd=ROOT)) == h, f)
    previous = json.loads(lp100.RECEIPT.read_bytes())
    require(rec["kernel_sha256"] == previous["provenance"]["kernel_sha256"], "kernel drift")
    check_rows(rec["rows"], previous["rows"])
    require(summarize(rec["rows"]) == rec["summary"], "summary")
    print(sidecar(path).strip())
    print(rec["summary"]["gates"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--out", type=Path)
    mode.add_argument("--verify", type=Path)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    verify(args.verify or run(args.out, args.workers))
