"""Recompute EXP-LP-100 outcomes from raw trials without running the sampler."""

import json

import numpy as np

PRIMARY = ("1le1", "1l2y", "1fsd", "1vii", "1crn", "1pgb")
BLIND = PRIMARY + ("2gb1",)  # Alternate reference for 1pgb, excluded from target counts.
LONG = PRIMARY[3:]
KINK = PRIMARY[:4]
BLIND_ARMS = ("multi", "legacy", "single", "base", "base_legacy", "frozen_hi", "frozen_dm", "shuffled")
KINK_ARMS = ("multi", "legacy", "base", "frozen_hi", "frozen_dm", "shuffled", "frozen_legacy")
DECOY_ARMS = ("living", "base", "frozen_hi", "frozen_dm", "shuffled")
BLIND_SEEDS = range(20000, 20008)
KINK_SEEDS = range(9000, 9012)


def _check_panel(panel, targets, arms):
    if set(panel) != set(targets) or any(set(a) != set(arms) for a in panel.values()):
        raise ValueError(f"Expected targets {targets} with arms {arms}")


def _trials(raw, seeds, extra):
    ordered = sorted(raw, key=lambda r: r["seed"])
    if [r["seed"] for r in ordered] != list(seeds):
        raise ValueError(f"Expected one trial per seed in {seeds}")
    required = {"E_final", "E_rescore_living", "rmsd_ang", "gdt_ts", "lyap_violations", extra}
    if not all(required <= r.keys() for r in ordered):
        raise ValueError(f"Missing trial data, expected {sorted(required)}")
    return ordered


def _median(trials, key):
    return float(np.median([r[key] for r in trials]))


def _blind(raw):
    trials = _trials(raw, BLIND_SEEDS, "pooled_annealed")
    selected = min(trials, key=lambda r: (r["E_final"], r["seed"]))
    return {
        "best_energy": min(r["E_rescore_living"] for r in trials),
        "median_energy": _median(trials, "E_rescore_living"),
        "best_rmsd": min(r["rmsd_ang"] for r in trials),
        "median_rmsd": _median(trials, "rmsd_ang"),
        "best_gdt": max(r["gdt_ts"] for r in trials),
        "selected_rmsd": selected["rmsd_ang"],
        "selected_gdt": selected["gdt_ts"],
        "selected_seed": selected["seed"],
        "mean_pooled_annealed": float(np.mean([r["pooled_annealed"] for r in trials])),
        "total_violations": sum(r["lyap_violations"] for r in trials),
    }


def _kink(panel):
    trials = {arm: _trials(panel[arm], KINK_SEEDS, "initial_rmsd") for arm in KINK_ARMS}
    wins = {
        arm: sum(a["rmsd_ang"] < b["rmsd_ang"] for a, b in zip(trials["multi"], control))
        for arm, control in trials.items() if arm != "multi"
    }
    arms = {
        arm: {
            "median_rmsd": _median(t, "rmsd_ang"),
            "median_energy": _median(t, "E_rescore_living"),
            "median_gdt": _median(t, "gdt_ts"),
            "n_improved_0p5": sum(r["rmsd_ang"] < r["initial_rmsd"] - 0.5 for r in t),
        }
        for arm, t in trials.items()
    }
    return {"wins": wins, "arms": arms}


def _decoy(arm, raw):
    scores = np.asarray(raw, dtype=float)
    if scores.shape != (8 if arm == "shuffled" else 1, 33):
        raise ValueError(f"Invalid {arm} decoy panel shape {scores.shape}")
    native, decoys = scores[:, 0], scores[:, 1:]
    # Same population SD and denominator floor as LP099.
    z = (native - decoys.mean(axis=1)) / np.maximum(1e-9, decoys.std(axis=1))
    ranks = 1 + (decoys < native[:, None]).sum(axis=1)
    return {"z_scores": z.tolist(), "ranks": ranks.tolist(), "mean_z": float(z.mean())}


def summarize(rows):
    """Return all summaries and the fixed verdicts. Smaller RMSD and energy are better."""
    json.dumps(rows, allow_nan=False)
    _check_panel(rows["blind"], BLIND, BLIND_ARMS)
    _check_panel(rows["kink"], KINK, KINK_ARMS)
    _check_panel(rows["decoy"], PRIMARY, DECOY_ARMS)
    blind = {p: {a: _blind(rows["blind"][p][a]) for a in BLIND_ARMS} for p in BLIND}
    kink = {p: _kink(rows["kink"][p]) for p in KINK}
    decoy = {p: {a: _decoy(a, rows["decoy"][p][a]) for a in DECOY_ARMS} for p in PRIMARY}

    def g08(control):
        return (
            all(
                blind[p]["multi"]["mean_pooled_annealed"] > 0.95
                and blind[p]["multi"]["best_energy"] < blind[p][control]["best_energy"]
                and blind[p]["multi"]["total_violations"] == 0
                for p in PRIMARY
            )
            and blind["1le1"]["multi"]["best_rmsd"] < 3.8
            and blind["1le1"]["multi"]["best_gdt"] > 0.50
            and blind["1l2y"]["multi"]["best_rmsd"] < 4.5
            and blind["1l2y"]["multi"]["selected_rmsd"] < 4.8
        )

    gates = {
        "G08_legacy_base": g08("base_legacy"),
        "G08_matched_base": g08("base"),
        "long_best_energy": all(
            blind[p]["multi"]["best_energy"] < blind[p][a]["best_energy"]
            for p in LONG for a in ("legacy", "base")
        ),
        "long_selected_geometry": all(
            blind[p]["multi"]["selected_rmsd"] < blind[p]["legacy"]["selected_rmsd"]
            and blind[p]["multi"]["selected_gdt"] > blind[p]["legacy"]["selected_gdt"]
            for p in LONG
        ),
        "kink_escape": all(
            k["wins"]["legacy"] > 6 and k["wins"]["frozen_hi"] > 6
            and k["arms"]["multi"]["n_improved_0p5"] >= 7
            for k in kink.values()
        ),
        "decoy_discrimination": all(
            d["living"]["ranks"] == [1]
            and d["living"]["mean_z"] < min(-3.0, d["base"]["mean_z"], d["shuffled"]["mean_z"])
            for d in decoy.values()
        ),
        "zero_polish_violations": all(
            r["lyap_violations"] == 0
            for task in ("blind", "kink") for panel in rows[task].values()
            for trials in panel.values() for r in trials
        ),
    }
    summary = {"blind": blind, "kink": kink, "decoy": decoy, "gates": gates}
    json.dumps(summary, allow_nan=False)
    return summary
