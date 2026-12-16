"""Descriptive only. Decompose the original score at saved blind endpoints."""
from itertools import combinations
import json
from pathlib import Path
from statistics import median
import sys
from tempfile import TemporaryDirectory

import numpy as np

from centered_contact import lp100, ref

MODES = ("multi", "base", "frozen_hi")
RULES = ("bead", "split", "frozen_hi", "split_hi", "base")


def tally(pairs, arm):
    wins = ties = n = 0
    for a, b in pairs:
        if a["rmsd_ang"] == b["rmsd_ang"]:
            continue
        n += 1
        if a["rmsd_ang"] > b["rmsd_ang"]:
            a, b = b, a
        wins += a["scores"][arm] < b["scores"][arm]
        ties += a["scores"][arm] == b["scores"][arm]
    return {"pairs": n, "wins": wins, "ties": ties, "agreement": (wins+.5*ties)/n}


def analyze(archive):
    report = {}
    for target in archive["summary"]["panels"]["blind"]:
        rows = [t for t in archive["rows"] if t["kind"] == "blind" and t["target"] == target]
        groups = {name: [r for r in rows if r["generator"] == name] for name in MODES}
        pairs = list(combinations(rows, 2))
        within, across = [[(a, b) for a, b in pairs if (a["generator"] == b["generator"]) == same]
                          for same in (True, False)]
        target_result = {}
        for arm in RULES:
            x, y = tally(within, arm), tally(across, arm)
            pooled = archive["summary"]["panels"]["blind"][target]["arms"][arm]
            assert x["pairs"]+y["pairs"] == pooled["pairs"]
            assert 2*(x["wins"]+y["wins"])+x["ties"]+y["ties"] == pooled["correct_twice"]
            target_result[arm] = dict(within=x, across=y,
                specific={name: tally(combinations(g, 2), arm) for name, g in groups.items()})
        target_result["median_rmsd"] = {name: median(r["rmsd_ang"] for r in g)
                                       for name, g in groups.items()}
        target_result["rank_flips"] = sum((a["scores"]["bead"]-b["scores"]["bead"])*
                                          (a["scores"]["split"]-b["scores"]["split"]) < 0
                                          for a, b in pairs)
        target_result["changed_threshold"] = sum(r["side"]["masked"] > 0 for r in rows)
        report[target] = target_result
    return report


def inspect(archive):
    result = analyze(archive)
    with TemporaryDirectory() as tmp:
        directory = Path(tmp)
        assert lp100.compile_benchmark(directory) == archive["kernel_sha256"]
        lp100.init_worker(directory)
        for pid, summary in result.items():
            chain = ref.load_pdb_chain(pid)
            rows = []
            for item in archive["rows"]:
                if item["kind"] != "blind" or item["target"] != pid:
                    continue
                torsions = np.array(item["torsions"])
                assert lp100.digest(torsions.tobytes()) == item["torsion_sha256"]
                state = ref.eval_state_py(lp100.lib, chain["aa"], ref.default_params(), *torsions, 1, .5)
                assert state["E_tot"] == item["E_rescore_living"]
                data = {k: v for k, v in state.items() if k.startswith("E_")}
                data["radius"] = float(ref.radius_of_gyration(state["pos"][:, 1]))
                rows.append(dict(generator=item["generator"], seed=item["seed"], components=data))
            summary["candidates"] = rows
            summary["reference_radius"] = float(chain["rg_nat"])
            summary["medians"] = {
                g: {k: median(r["components"][k] for r in rows if r["generator"] == g)
                    for k in rows[0]["components"]} for g in MODES}
    return result


if __name__ == "__main__":
    print(json.dumps(inspect(json.loads(Path(sys.argv[1]).read_bytes())),
                     allow_nan=False, sort_keys=True, indent=2))
