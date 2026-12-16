"""Recount every LP100 ranking with pair matrices, independent of the score driver."""
import json
from pathlib import Path
import sys

import numpy as np


def inspect(rows, summary):
    error = np.array([r["rmsd_ang"] for r in rows])
    eligible = error[:, None] < error[None, :]
    assert int(eligible.sum()) > 0
    counts = {}
    for key, observed in {**summary["arms"], "iso16": summary["iso16"]}.items():
        energy = np.array([r["scores"][key] if key != "iso16" else
                           r["scores"]["bead"]+(r["side"]["iso16"]-r["side"]["bead"])
                           for r in rows])
        ordered = energy[:, None] < energy[None, :]
        tied = energy[:, None] == energy[None, :]
        c = int((2*ordered+tied)[eligible].sum())
        counts[key] = c
        best = rows[int(np.argmin(energy))]
        assert observed["correct_twice"] == c and observed["pairs"] == eligible.sum()
        assert c/(2*int(eligible.sum())) == observed["agreement"]
        assert [best["generator"], best["seed"]] == observed["pick"]
        assert (observed["rmsd"], observed["gdt"]) == (best["rmsd_ang"], best["gdt_ts"])
    assert summary["oracle"] == np.min(error)
    assert summary["masked"] == sum(r["side"]["masked"] for r in rows)
    assert all(r["side"]["split"] <= r["side"]["shared"]+1e-9 for r in rows)
    return counts


def main(path):
    report = json.loads(Path(path).read_bytes())
    all_checks = []
    ranking = []
    num = 0
    for kind, panels in report["summary"]["panels"].items():
        for pid, summary in panels.items():
            rows = [r for r in report["rows"] if r["kind"] == kind and r["target"] == pid]
            assert len(rows) == (24 if kind == "blind" else 36)
            c = inspect(rows, summary)
            for name, arms in summary["within"].items():
                sub = [r for r in rows if r["generator"] == name]
                for a in ("bead", "split"):
                    by_error = sorted(sub, key=lambda r: r["rmsd_ang"])
                    e = [r["scores"][a] for r in by_error]
                    count = sum(2*int(e[i] < e[j])+int(e[i] == e[j]) for i in range(len(e))
                                for j in range(i+1, len(e))
                                if by_error[i]["rmsd_ang"] < by_error[j]["rmsd_ang"])
                    assert count == arms[a]["correct_twice"]
            num += len(c)
            old = summary["arms"]["bead"]
            new = summary["arms"]["split"]
            if kind == "blind":
                ranking.append(c["split"] > max(c["bead"], c["isotropic"]))
                stable = (c["split"] > c["isotropic"]) == (c["split"] > c["iso16"])
                all_checks.append(dict(stable=stable, independent=c["split"] > c["shared"],
                    blind_selection=(new["rmsd"] < old["rmsd"] and new["gdt"] > old["gdt"]),
                    direction=c["split"] > c["split_range"] and c["bead"] > c["bead_range"],
                    weights=c["split"] > max(c["unit"], c["frozen_atoms"]),
                    coupling=c["split"] > max(c["base"], c["frozen_hi"], c["split_hi"])))
            else:
                start = {r["initial"] for r in rows}
                assert start == {summary["initial"]}
                all_checks.append(dict(kink=new["rmsd"] < old["rmsd"] and
                                       new["rmsd"] < summary["initial"]-.5))
    results = {k: all(t.get(k, True) for t in all_checks) for k in set().union(*all_checks)}
    stable = results.pop("stable")
    assert stable == report["summary"]["isotropic_comparison_stable"]
    results["blind_ranking"] = all(ranking) if stable else None
    assert results == report["summary"]["gates"]
    print(f"Matched {num} pooled rankings and picks, all within-generator counts and {len(results)} gates.")


if __name__ == "__main__":
    main(sys.argv[1])
