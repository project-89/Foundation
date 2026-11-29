"""
Dev Seed 101 Prototyping & Profiling Script for Stage 2B (`d415_active_questioning_curiosity`).
Runs ONLY on dev seed 101 (strictly disjoint from fresh seeds 701-720!) on 1 single-threaded CPU
to verify:
  1. Init, mid-sweep (sw=50), and final EP gradchecks (`ideal` and `finite_beta_prod`) at PROD_TOL=1e-7.
  2. Single-seed runtime for all 4 adapted bodies (`E_-`: Sp2_ch2, SO4_ch4; `E_+`: SO4_ch4, Sp2_ch2).
  3. Part A (`AQ1, AQ2, AQ4`), Part B (`AQ3` + `E_+` crossover), and Part C horizon metrics on dev seed 101!
"""
from __future__ import annotations

import os
import sys
import time
from pathlib import Path

OUT_ROOT = Path(__file__).resolve().parent
os.environ["NUMBA_CACHE_DIR"] = str(OUT_ROOT / ".numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
sys.path.insert(0, str(OUT_ROOT))

import numpy as np  # noqa: E402

from d415_engine import (  # noqa: E402
    EVAL_TOL,
    ActiveQuestioningOscillatorBody,
    compute_homomorphism_diagnostics,
    run_gradcheck_on_system,
)
from d415_tasks import (  # noqa: E402
    _require,
    make_e_minus_table,
    make_e_plus_table,
    make_part_a_episodes,
    make_part_b_polarity_episodes,
    make_part_c_horizon_suite,
    make_task_split,
)


def main() -> None:
    seed = 101
    n_sweeps = 550
    lr_u, lr_r, tau = 5.5, 15.0, 2.0  # Known d412 interior es32 tied optimum

    t_start = time.time()
    print("=== Init EP Gradchecks (tau=2.0, PROD_TOL=1e-7) ===")
    for arm in ("Sp2_ch2", "SO4_ch4"):
        m = ActiveQuestioningOscillatorBody(arm, 32, seed=42, tau=tau)
        gi = run_gradcheck_on_system(m, "ideal", f"init_{arm}", n_dirs=10, seed=42)
        gp = run_gradcheck_on_system(m, "finite_beta_prod", f"init_{arm}", n_dirs=10, seed=42)
        print(
            f"  {arm:8s} | ideal pass={gi['all_passed']} (U cos={gi['blocks']['U_tan']['cosine']:.6f}, "
            f"R cos={gi['blocks']['R_tan']['cosine']:.6f}) | "
            f"prod pass={gp['all_passed']} (U cos={gp['blocks']['U_tan']['cosine']:.6f}, "
            f"rel={gp['blocks']['U_tan']['rel_err']:.2e}, R cos={gp['blocks']['R_tan']['cosine']:.6f}, "
            f"rel={gp['blocks']['R_tan']['rel_err']:.2e})"
        )

    tables = {"E_minus": make_e_minus_table()[0], "E_plus": make_e_plus_table()[0]}
    total_seed_time = 0.0

    for gname in ("E_minus", "E_plus"):
        T = tables[gname]
        sp = make_task_split(T, gname, seed)
        tr = sp["train_pairs"]
        ho = sp["heldout_pairs"]
        y_tr = T[tr[:, 0], tr[:, 1]]
        y_ho = T[ho[:, 0], ho[:, 1]]
        eps_a = make_part_a_episodes(T, gname, seed)
        eps_b = make_part_b_polarity_episodes(T, gname, seed)
        suite_c = make_part_c_horizon_suite(T, gname, seed)

        for arm in ("Sp2_ch2", "SO4_ch4"):
            t0 = time.time()
            m = ActiveQuestioningOscillatorBody(arm, 32, seed=seed, tau=tau)
            gc_mid = None
            for sw in range(1, n_sweeps + 1):
                m.adapt_step(tr[:, 0], tr[:, 1], y_tr, lr_u=lr_u, lr_r=lr_r)
                if sw == 50:
                    gc_mid = run_gradcheck_on_system(
                        m, "finite_beta_prod", f"mid50_{gname}_{arm}", n_dirs=8, seed=seed,
                        batch=(tr[:32, 0], tr[:32, 1], y_tr[:32]),
                    )
            t_adapt = time.time() - t0
            acc_tr = float(np.mean(m.predict(tr[:, 0], tr[:, 1]) == y_tr))
            acc_ho = float(np.mean(m.predict(ho[:, 0], ho[:, 1]) == y_ho))
            gc_fin_p = run_gradcheck_on_system(
                m, "finite_beta_prod", f"fin_{gname}_{arm}", n_dirs=8, seed=seed,
                batch=(tr[:32, 0], tr[:32, 1], y_tr[:32]),
            )
            gc_fin_i = run_gradcheck_on_system(
                m, "ideal", f"fin_{gname}_{arm}", n_dirs=8, seed=seed,
                batch=(tr[:32, 0], tr[:32, 1], y_tr[:32]),
            )

            te = time.time()
            hom = compute_homomorphism_diagnostics(m, T, gname)
            ra = m.eval_part_a_curiosity(eps_a, T, seed=seed)
            rb = m.eval_part_b_polarity(eps_b, T, seed=seed)
            rc = m.eval_part_c_horizon(suite_c, T)
            t_eval = time.time() - te
            total_seed_time += (t_adapt + t_eval)

            print(f"\n--- {gname} / {arm} (adapt={t_adapt:.1f}s, eval={t_eval:.1f}s, caps={m.free_cap_hits}/{m.nudge_cap_hits}) ---")
            print(f"  1-hop fit={acc_tr:.3f}, unseen={acc_ho:.3f} | faithful={hom['has_faithful_lift']} quot={hom['has_quotient_hom']} z_tr={hom['best_channel_center_trace']:+.3f}")
            print(
                f"  GC mid50_prod={gc_mid['all_passed']} (U rel={gc_mid['blocks']['U_tan']['rel_err']:.2e}) | "
                f"fin_prod={gc_fin_p['all_passed']} (U cos={gc_fin_p['blocks']['U_tan']['cosine']:.5f} rel={gc_fin_p['blocks']['U_tan']['rel_err']:.2e} norm={gc_fin_p['blocks']['U_tan']['fd_norm']:.1e}) | "
                f"fin_ideal={gc_fin_i['all_passed']}"
            )
            print(
                f"  Part A: Q(uninf/coset/anti)={ra['Q_mean_uninf']:.2f}/{ra['Q_mean_coset']:.2f}/{ra['Q_mean_antipodal']:.2f} | "
                f"sel_anti={ra['curiosity_sel_antipodal_rate']:.3f} | ID(cur/rnd/bld)={ra['id_acc_curiosity']:.3f}/{ra['id_acc_random']:.3f}/{ra['id_acc_blind']:.3f} | "
                f"advID(anti/coset)={ra['adv_noise_id_antipodal']:.3f}/{ra['adv_noise_id_coset']:.3f} | plan={ra['plan_acc_mean']:.3f}"
            )
            print(
                f"    HIGH: Cur={ra['high_penalty']['Curiosity_Probe']['mean_viability']:+.3f} "
                f"Rnd={ra['high_penalty']['Random_Probe']['mean_viability']:+.3f} "
                f"Bld={ra['high_penalty']['Blind_Act']['mean_viability']:+.3f} "
                f"(AQ1={ra['high_penalty']['cur_minus_blind']:+.3f}, AQ2={ra['high_penalty']['cur_minus_rand']:+.3f})"
            )
            print(
                f"    LOW:  Cur={ra['low_penalty']['Curiosity_Probe']['mean_viability']:+.3f} "
                f"Bld={ra['low_penalty']['Blind_Act']['mean_viability']:+.3f} "
                f"Gate={ra['low_penalty']['Act_vs_Probe_Gate']['mean_viability']:+.3f} "
                f"(AQ4_int={ra['phase_boundary_interaction']:+.3f})"
            )
            print(
                f"  Part B (Polarity Commutator): Q(comm/anti)={rb['Q_mean_comm']:.3f}/{rb['Q_mean_anticomm']:.3f} (gap={rb['Q_commutator_gap']:+.3f}) | "
                f"sel_anti={rb['curiosity_sel_anticomm_rate']:.3f} | polID(cur/rnd)={rb['polarity_id_acc_curiosity']:.3f}/{rb['polarity_id_acc_random']:.3f} | "
                f"plan={rb['plan_acc_mean']:.3f} | Viab(Cur/Rnd/Bld)={rb['Curiosity_Probe']['mean_viability']:+.3f}/{rb['Random_Probe']['mean_viability']:+.3f}/{rb['Blind_Act']['mean_viability']:+.3f}"
            )
            print(
                f"  Part C (Horizon): eps_1hop(mean/p95/max)={rc['eps_1hop_mean']:.4f}/{rc['eps_1hop_p95']:.4f}/{rc['eps_1hop_max']:.4f} | "
                f"lean_cert_errs={rc['lean_certified_errors']}/{rc['lean_certified_total']}"
            )
            for L_str in ("1", "2", "3", "4"):
                ent = rc["by_L"][L_str]
                adv_s = " ".join(f"{e['eta']:.2f}:{e['acc_adversarial']:.2f}" for e in ent["per_eta"][3:9])
                print(f"    L={L_str}: Delta={ent['mean_delta_true']:.2f} eta*={ent['mean_theoretical_eta_star']:.3f} | adv[{adv_s}]")

    print(f"\nTOTAL 1-SEED RUNTIME (4 bodies + eval, excl. init GC): {total_seed_time:.1f}s -> Est 20 seeds = {20 * total_seed_time / 60.0:.1f} min! (wall={time.time() - t_start:.1f}s)")


if __name__ == "__main__":
    main()
