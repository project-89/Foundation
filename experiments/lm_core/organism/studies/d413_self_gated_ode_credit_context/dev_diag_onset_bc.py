"""Quick waveform diagnostic on dev seed 101 to calibrate onset pulse and bc latch."""
import os, sys, time
sys.dont_write_bytecode = True
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ[k] = "1"
import numpy as np
from seq_organism_v2_5 import SeqConfigV25, SeqOrganismV25, make_cues_and_actions
from dev_proto_d413 import test_sg1_seed

for strength, ema_tau, charge, decay in [
    (18.0, 0.30, 18.0, 4.5),
    (22.0, 0.30, 20.0, 4.5),
    (25.0, 0.35, 22.0, 4.0),
    (16.0, 0.35, 18.0, 3.8),
]:
    # Temporarily patch defaults by creating a helper test on seeds 101, 103, 105
    t0 = time.time()
    res = []
    for s in (101, 102, 103, 104, 105):
        cfg = SeqConfigV25(
            refrac_mode=6, onset_mode=1, wc_mode=0, bc_mode=0,
            onset_strength=strength, onset_ema_tau=ema_tau,
            onset_edge_thresh=0.45, onset_charge=charge, onset_decay=decay, onset_inh_thresh=0.15,
            precue_gap_suppressed=False, rerace_gap_suppressed=False,
            freeroll_suppressed=False, allow_rerace_match_retry=False,
        )
        cues2, actions2 = make_cues_and_actions(s, n_cues=4, n_actions=4, width=cfg.width)
        org2 = SeqOrganismV25(actions2, seed=s, cfg=cfg)
        for _ in range(16):
            org2.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=26.0)
            for idx in range(4):
                org2.present_cue(
                    cues2[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                    target_action=idx, run_ep=True, continuous_clock=True,
                )
        cl_p = org2.clone()
        cl_p.cfg = SeqConfigV25(
            accept_bar=cfg.accept_bar, onset_mode=1, refrac_mode=0, wc_mode=0, bc_mode=0,
            onset_strength=strength, onset_ema_tau=ema_tau,
            onset_edge_thresh=0.45, onset_charge=charge, onset_decay=decay, onset_inh_thresh=0.15,
        )
        prng, ppm = np.random.default_rng(s + 80000), np.random.default_rng(s + 180000)
        homes = [
            cl_p.present_cue(
                cues2[i], learn_keys=False, learn_seq=False, learn_ctx=False,
                run_ep=False, continuous_clock=False, rng=prng, pm_rng=ppm,
            )["winner"]
            for i in range(4)
        ]
        cl_e = org2.clone()
        erng, pmr = np.random.default_rng(s + 85000), np.random.default_rng(s + 185000)
        from dev_proto_d413 import score_t2_horizon, MOUTH_COH_THRESH
        j12 = []
        for _ in range(10):
            o = cl_e.free_roll(
                cues2[0], cue_steps=180, roll_steps=1600, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
                clear_state=False, continuous_clock=True, rng=erng, pm_rng=pmr,
            )
            j12.append(score_t2_horizon(o, homes, [0, 1, 2, 3], 601)["joint_exact"])
        res.append((len(set(homes)) == 4, float(np.mean(j12)), org2.carving_stats["max_onset_pulse_during_ep"],
                    org2.carving_stats["max_onset_pulse_during_race"]))
    print(
        f"str={strength} tau={ema_tau} chg={charge} dec={decay} ({time.time()-t0:.1f}s) | "
        f"dist={sum(r[0] for r in res)}/5 mean_J12={np.mean([r[1] for r in res]):.3f} "
        f"per_seed={[round(r[1],2) for r in res]} max_oEP={max(r[2] for r in res):.1e} max_oRace={max(r[3] for r in res):.1f}",
        flush=True,
    )
