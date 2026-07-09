#!/usr/bin/env python3
"""PROBE (not committed, not a verdict): measure eigvec-recovery separability effect scale across the
three arms at BOTH smoke (L=8) and verdict (L=16) scale, alongside the cos-overlap deltas.  Decides
Option-A viability + direction + effect scale for honest margin setting.  Reuses the rig verbatim."""
import numpy as np
import growth_differentiation as G


def measure(L, nb, n_tr, n_hd, seed, ns):
    _, _, N = G.build_lattice(L)
    S_mask = G.clamp_mask(N)
    pairs, _lab, _sup = G.build_pair_bank(L, nb, n_tr, n_hd, S_mask)
    train_pairs = [p for p in pairs if p["split"] == "train"]
    gfix = G.base_graph(L, S_mask)
    sep_fixed = G.score_arm(gfix, pairs, None, seed, ns)           # cos-overlap (collision detector)
    gB, spawn_log, N_traj, gate = G.grow_collision_spawn(L, S_mask, train_pairs, seed, ns)
    n_add = len(gB["spawned"])
    gC = G.grow_uniform(L, S_mask, n_add, nb, seed, ns)
    # cos-overlap held deltas
    sepB = G.score_arm(gB, pairs, "held", seed, ns)
    sepC = G.score_arm(gC, pairs, "held", seed, ns)
    coll = G.assert_genuine_collision(pairs, sep_fixed)
    kept = set(coll["kept_gi"])
    cos_dHB = np.median([sepB[gi] - sep_fixed[gi] for gi in kept])
    cos_dHC = np.median([sepC[gi] - sep_fixed[gi] for gi in kept])
    # eigvec-recovery separability per arm
    def esep(graph, split):
        return {p["gi"]: G.eigvec_recovery_pair(graph, p) for p in pairs
                if (split is None or p["split"] == split)}
    ef_fix = esep(gfix, None)
    ef_B = esep(gB, "held"); ef_C = esep(gC, "held")
    ef_B_tr = esep(gB, "train")
    eig_dHB = np.nanmedian([ef_B[gi] - ef_fix[gi] for gi in kept if gi in ef_B])
    eig_dHC = np.nanmedian([ef_C[gi] - ef_fix[gi] for gi in kept if gi in ef_C])
    tr = [p["gi"] for p in pairs if p["split"] == "train"]
    eig_dTB = np.nanmedian([ef_B_tr[gi] - ef_fix[gi] for gi in tr if gi in ef_B_tr])
    # raw levels
    fix_lvl = np.nanmedian([ef_fix[gi] for gi in kept])
    B_lvl = np.nanmedian([ef_B[gi] for gi in kept if gi in ef_B])
    C_lvl = np.nanmedian([ef_C[gi] for gi in kept if gi in ef_C])
    spawned_blocks = sorted(set(s["block"] for s in spawn_log))
    return dict(L=L, nb=nb, n_spawn=n_add, spawned_blocks=spawned_blocks,
                cos_dHB=float(cos_dHB), cos_dHC=float(cos_dHC),
                eig_fix_lvl=float(fix_lvl), eig_B_lvl=float(B_lvl), eig_C_lvl=float(C_lvl),
                eig_dHB=float(eig_dHB), eig_dHC=float(eig_dHC),
                eig_dTB=float(eig_dTB), eig_gen_gap=float(eig_dTB - eig_dHB),
                n_kept=len(kept))


if __name__ == "__main__":
    print("=== SMOKE scale (L=8, nb=2) ===")
    for sd in G.SEEDS:
        r = measure(8, 2, 8, 8, sd, 500)
        print(f" seed{sd}: n_spawn={r['n_spawn']} blocks={r['spawned_blocks']}  "
              f"COS dHB={r['cos_dHB']:+.3f} dHC={r['cos_dHC']:+.3f} | "
              f"EIG fix={r['eig_fix_lvl']:.3f} B={r['eig_B_lvl']:.3f} C={r['eig_C_lvl']:.3f} "
              f"dHB={r['eig_dHB']:+.3f} dHC={r['eig_dHC']:+.3f} gap={r['eig_gen_gap']:+.3f}")
    print("=== VERDICT scale (L=16, nb=4) ===")
    for sd in G.SEEDS:
        r = measure(16, 4, 24, 24, sd, 700)
        print(f" seed{sd}: n_spawn={r['n_spawn']} blocks={r['spawned_blocks']}  "
              f"COS dHB={r['cos_dHB']:+.3f} dHC={r['cos_dHC']:+.3f} | "
              f"EIG fix={r['eig_fix_lvl']:.3f} B={r['eig_B_lvl']:.3f} C={r['eig_C_lvl']:.3f} "
              f"dHB={r['eig_dHB']:+.3f} dHC={r['eig_dHC']:+.3f} gap={r['eig_gen_gap']:+.3f}")
