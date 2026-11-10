"""11.225 part P: THE ACCEPTANCE TEST ON NOISY PRESENTATIONS (passive: no dynamics is run, nothing is written to the
run's folder). A learning search with familiarity="race" accepts its first race's winner only if that winner's key
matches the PRESENTED cue (noisy, a third of the sensory units hidden) at its acceptance bar or above. The horizon
addendum of 11.215 checked the keys on clean, fully visible cues. This reads the same keys on noisy presentations.

For one trained organism (RUN.final.pkl) and its training trace (RUN.json.trace.npz, "pres" = trial, position, cue,
home, 1):
- every (home, cue) pair that took a presentation in the last stretch (sequences from LAST_FROM on) gets N noisy
  presentations of the cue from a new stated stream, default_rng([seed, 1225, 0]) (cues in increasing order);
- its FAIL SHARE is the share of them whose key match (keys.key_match's formula) is below the home's bar
  (filing.acceptance_bar, at the saved state);
- THE PREDICTED SHARE of searches that accept nothing, if the first race is always won by the home that the trace
  records for the presentation: the fail shares averaged over the last stretch's presentations.
- THE MEASURED SHARE: the run's own counters over the same stretch (RUN.json.law.json).
usage: noisy_keys.py RUN_DIR NAME SNAPSHOT_STUDIES OUT_JSON [N_PER_CUE] [LAST_FROM_P]"""
import collections
import json
import os
import pickle
import sys

import numpy as np


def main():
    run_dir, name, studies, out = sys.argv[1:5]
    n_per = int(sys.argv[5]) if len(sys.argv) > 5 else 2000
    last_p = int(sys.argv[6]) if len(sys.argv) > 6 else 384
    sys.path[:0] = [os.path.join(studies, "d1213_law")]
    import run_probe as rp
    hw = rp.hw
    r = json.load(open(f"{run_dir}/{name}.json"))
    seed, K, depth = int(r["seed"]), int(r["K"]), int(r["depth"])
    combos = K * 2
    world, _ = hw.make_history_world(seed, K, depth, 2, width=64)
    ev = pickle.load(open(f"{run_dir}/{name}.final.pkl", "rb"))
    body, filing = ev.body, ev.filing
    W = body.width
    p = np.asarray(np.load(f"{run_dir}/{name}.json.trace.npz", allow_pickle=True)["pres"])
    last = p[p[:, 0] >= combos * last_p]
    role_of = lambda pos: "context" if pos == 0 else ("target" if pos == depth else "filler")
    n_pair = collections.Counter((int(h), int(q)) for q, h in zip(last[:, 2], last[:, 3]))
    n_role = collections.Counter((int(h), int(q), role_of(int(pos))) for pos, q, h in zip(last[:, 1], last[:, 2],
                                                                                          last[:, 3]))
    rng = np.random.default_rng([seed, 1225, 0])
    codes = np.asarray(world.cue_codes)
    all_pats = np.exp(1j * codes)                                            # (cues, W), clean and fully visible
    pair = {}
    for q in sorted({q for _, q in n_pair}):
        noisy, mask = world.present(q, rng, n_per)
        pats = np.where(mask, np.exp(1j * noisy), 0.0)                       # (n_per, W)
        pn = np.linalg.norm(pats, axis=1)
        clean = np.exp(1j * codes[q])
        for h in sorted({h for h, qq in n_pair if qq == q}):
            keys_h = body.C[np.ix_(body.register_units(h), np.arange(W))]
            kn = np.linalg.norm(keys_h, axis=1)
            m = (np.abs(pats @ keys_h.T) / (kn[None, :] * pn[:, None] + 1e-12)).mean(axis=1)
            m_clean = float(np.mean(np.abs(keys_h @ clean) / (kn * np.linalg.norm(clean) + 1e-12)))
            bar = float(filing.acceptance_bar(h))
            every = np.abs(keys_h @ all_pats.T) / (kn[:, None] * np.sqrt(W) + 1e-12)   # (units, cues), clean
            pair[(h, q)] = {"home": h, "cue": q, "n": n_pair[(h, q)], "bar": bar, "mature": bool(filing.is_mature(h)),
                            "clean": m_clean, "noisy_mean": float(m.mean()), "noisy_sd": float(m.std()),
                            "fail": float(np.mean(m < bar)), "fail_clean": float(m_clean < bar),
                            "clean_every_cue": [round(float(x), 4) for x in every.mean(axis=0)]}
    tot = sum(v["n"] for v in pair.values())
    res = {"name": name, "seed": seed, "K": K, "fillers": [int(x) for x in r["fillers"]], "n_per_cue": n_per, "last_from_P": last_p, "presentations": int(tot),
           "predicted": sum(v["n"] * v["fail"] for v in pair.values()) / tot,
           "predicted_clean": sum(v["n"] * v["fail_clean"] for v in pair.values()) / tot, "roles": {}}
    for role in ("context", "filler", "target"):
        rows = [(n, pair[(h, q)]) for (h, q, ro), n in n_role.items() if ro == role]
        nr = sum(n for n, _ in rows)
        res["roles"][role] = {
            "presentations": int(nr), "pairs": len(rows),
            "predicted": sum(n * v["fail"] for n, v in rows) / max(nr, 1),
            "share_of_predicted_failures": sum(n * v["fail"] for n, v in rows) / max(res["predicted"] * tot, 1e-12),
            "clean_weighted_mean": sum(n * v["clean"] for n, v in rows) / max(nr, 1),
            "noisy_weighted_mean": sum(n * v["noisy_mean"] for n, v in rows) / max(nr, 1),
            "noisy_sd_mean": float(np.mean([v["noisy_sd"] for _, v in rows])) if rows else None,
            "mature_weighted": sum(n * v["mature"] for n, v in rows) / max(nr, 1)}
    cks = {int(c["P"]): c["stats"] for c in json.load(open(f"{run_dir}/{name}.json.law.json"))["checkpoints"]}
    top = max(cks)
    res["measured"] = ((cks[top]["no_accept"] - cks[last_p]["no_accept"])
                       / (cks[top]["searches"] - cks[last_p]["searches"]))
    res["measured_stretch"] = [last_p, top]
    res["pairs"] = sorted(pair.values(), key=lambda v: -v["n"] * v["fail"])
    json.dump(res, open(out, "w"), indent=1)
    print(f"{name}: wrote {out} ({len(pair)} home-cue pairs, {tot} presentations)")


if __name__ == "__main__":
    main()
