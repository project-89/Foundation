"""Descriptive comparison after both fixed-panel runs. No new decisions."""
from collections import Counter
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]/"docs/audits/living-side-rotor"


def chosen(group):
    return group["trials"][group["selected"]]["phase"]


def changed(first, second):
    return sum(x != y for x, y in zip(chosen(first), chosen(second), strict=True))


def groups(data):
    for endpoint in data["candidates"]:
        yield "candidate", endpoint["relax"]["living"]
    for pid in sorted(data["observed"]):
        yield "measured", data["observed"][pid]["living"]
        yield "rebuilt", data["projected"][pid]["relax"]["living"]


def compare(first, later):
    counts = Counter()
    for (kind, before), (other, after) in zip(groups(first), groups(later), strict=True):
        assert kind == other
        counts["groups"] += 1
        counts["start_changed"] += before["selected"] != after["selected"]
        counts[kind+"_changed"] += changed(before, after) > 0
        counts["sites_changed"] += changed(before, after)
        counts["sites"] += len(chosen(before))
        for old, new in zip(before["trials"], after["trials"], strict=True):
            assert new["start"] == old["start"]
            assert new["trace"][:len(old["trace"])] == old["trace"]
            cutoff = len(old["moves"])
            assert new["moves"][:cutoff] == old["moves"]
            counts["trials"] += 1
            counts["settled"] += new["settled"]
            counts["extended"] += new["sweeps"] > cutoff
            counts["turns_after_cutoff"] += sum(new["moves"][cutoff:])
            counts["max_sweeps"] = max(counts["max_sweeps"], new["sweeps"])
    print(dict(counts))
    for stage, data in (("primary", first), ("continued", later)):
        for mode in ("living", "permanent", "repulsion"):
            changes = sum(changed(row[mode], data["projected"][pid]["relax"][mode])
                          for pid, row in data["observed"].items())
            print(stage, mode, "measured vs rebuilt changed sites", changes)


if __name__ == "__main__":
    compare(json.loads((ROOT/"predictions.json").read_bytes()),
            json.loads((ROOT/"continuation/predictions.json").read_bytes()))
