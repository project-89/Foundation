"""
Dev prototype & calibration for Stage 1B (d413_self_gated_ode_credit_context)
STRICTLY on dev seeds [101, 102, 103, 104, 105] — NEVER touches fresh seeds 361-380.
"""

from __future__ import annotations

import os
import sys
import time

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["ORGANISM_SPARSE"] = "0"
os.environ["ORGANISM_NOISE_THREAD"] = "0"

import numpy as np

from seq_organism_v2_5 import (
    DT,
    SeqConfigV25,
    SeqOrganismV25,
    _require,
    extract_dwell_aligned_mouth,
    extract_lit_sequence_with_spans,
    extract_spoken_action_sequence,
    make_cues_and_actions,
)

MOUTH_COH_THRESH = 0.68
POST_GATE_BRANCH_WINDOW_SAMPLES = 225  # 4.5 tu at power_every=2


def count_cyclic_prefix_hops(seq: list[int], cycle: list[int]) -> int:
    n = 0
    L = len(cycle)
    for k, val in enumerate(seq):
        if val == cycle[k % L]:
            n += 1
        else:
            break
    return max(0, n - 1)


def score_t2_horizon(out: dict, target_homes: list[int], target_actions: list[int], max_samples: int) -> dict:
    ms_clamped = min(max_samples, len(out["power_traj"]))
    p = out["power_traj"][:ms_clamped]
    ma = out["mouth_actions"][:ms_clamped]
    ms = out["mouth_scores"][:ms_clamped]
    rseq, _, rspans = extract_lit_sequence_with_spans(p, min_dwell_samples=3, dt_per_sample=0.02)
    mseq, _ = extract_spoken_action_sequence(
        ma, ms, coherence_thresh=MOUTH_COH_THRESH, min_dwell_samples=4, dt_per_sample=0.02
    )
    dm, _ = extract_dwell_aligned_mouth(ma, ms, rspans)
    return {
        "joint_exact": (rseq == target_homes and mseq == target_actions and dm == target_actions),
        "reg_exact": (rseq == target_homes),
    }


def score_branch_post_gate(
    out: dict,
    mA: int,
    tgt_reg: int,
    other_reg: int,
    tgt_act: int,
    other_act: int,
    post_gate_samples: int = POST_GATE_BRANCH_WINDOW_SAMPLES,
) -> dict:
    fgs = out["first_gate_open_sample"]
    max_s = (fgs + post_gate_samples) if fgs >= 0 else min(len(out["power_traj"]), post_gate_samples)
    ms_clamped = min(max_s, len(out["power_traj"]))
    p = out["power_traj"][:ms_clamped]
    ma = out["mouth_actions"][:ms_clamped]
    ms = out["mouth_scores"][:ms_clamped]

    rseq, _, rspans = extract_lit_sequence_with_spans(p, min_dwell_samples=3, dt_per_sample=0.02)
    mseq, _ = extract_spoken_action_sequence(
        ma, ms, coherence_thresh=MOUTH_COH_THRESH, min_dwell_samples=4, dt_per_sample=0.02
    )
    dm, _ = extract_dwell_aligned_mouth(ma, ms, rspans)

    reg_exact = (rseq == [mA, tgt_reg])
    mouth_exact = (mseq == [2, tgt_act])
    dwell_exact = (dm == [2, tgt_act])
    joint_exact = reg_exact and mouth_exact and dwell_exact

    # Observable spoken branch action (environment reads ONLY spoken mouth output!)
    spoken_branch = -1
    if len(mseq) >= 2 and mseq[0] == 2 and mseq[1] in (tgt_act, other_act):
        spoken_branch = mseq[1]
    elif len(mseq) >= 1 and mseq[-1] in (tgt_act, other_act):
        spoken_branch = mseq[-1]

    exited_to_bc = (len(rseq) >= 2 and rseq[0] == mA and rseq[1] in (tgt_reg, other_reg))
    correct_first_exit = (
        exited_to_bc and rseq[1] == tgt_reg and len(dm) >= 2 and dm[0] == 2 and dm[1] == tgt_act
    )
    return {
        "joint_exact": bool(joint_exact),
        "exited_to_bc": bool(exited_to_bc),
        "correct_first_exit": bool(correct_first_exit),
        "spoken_branch": int(spoken_branch),
    }


def test_sg1_seed(seed: int, onset_mode: int) -> dict:
    cfg = SeqConfigV25(
        refrac_mode=6,
        onset_mode=onset_mode,
        wc_mode=0,
        bc_mode=0,
        precue_gap_suppressed=False,
        rerace_gap_suppressed=False,
        freeroll_suppressed=False,
        allow_rerace_match_retry=False,
    )
    cues2, actions2 = make_cues_and_actions(seed, n_cues=4, n_actions=4, width=cfg.width)
    org2 = SeqOrganismV25(actions2, seed=seed, cfg=cfg)
    for _ in range(16):
        org2.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=26.0)
        for idx in range(4):
            org2.present_cue(
                cues2[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                target_action=idx, run_ep=True, continuous_clock=True,
            )

    cl_a, cl_f = org2.clone(), org2.clone()
    reg3 = int(np.argmax(cl_a.register_powers()))
    mask = np.ones(cfg.width, dtype=bool)
    ga, _, _, oa = cl_a.ep_measure(
        cues2[3], mask, actions2[3], reg3,
        refrac_freeze_override=False, onset_freeze_override=False, wc_freeze_override=False,
        rng=np.random.default_rng(seed + 77000), pm_rng=np.random.default_rng(seed + 177000),
    )
    gf, _, _, of = cl_f.ep_measure(
        cues2[3], mask, actions2[3], reg3,
        refrac_freeze_override=True, onset_freeze_override=True, wc_freeze_override=True,
        rng=np.random.default_rng(seed + 77000), pm_rng=np.random.default_rng(seed + 177000),
    )
    ep_rel = float(np.linalg.norm(ga - gf) / (np.linalg.norm(gf) + 1e-12))

    cl_p = org2.clone()
    cl_p.cfg = SeqConfigV25(accept_bar=cfg.accept_bar, onset_mode=onset_mode, refrac_mode=0, wc_mode=0, bc_mode=0)
    prng, ppm = np.random.default_rng(seed + 80000), np.random.default_rng(seed + 180000)
    homes = [
        cl_p.present_cue(
            cues2[i], learn_keys=False, learn_seq=False, learn_ctx=False,
            run_ep=False, continuous_clock=False, rng=prng, pm_rng=ppm,
        )["winner"]
        for i in range(4)
    ]
    d_to_a = float(np.linalg.norm(org2.W_seq_c[homes[0], :, homes[3], :]))

    cl_e = org2.clone()
    erng, pmr = np.random.default_rng(seed + 85000), np.random.default_rng(seed + 185000)
    j12 = []
    for _ in range(10):
        o = cl_e.free_roll(
            cues2[0], cue_steps=180, roll_steps=1600, seq_scale=cfg.seq_scale, ctx_gain=0.0,
            mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
            clear_state=False, continuous_clock=True, rng=erng, pm_rng=pmr,
        )
        j12.append(score_t2_horizon(o, homes, [0, 1, 2, 3], 601)["joint_exact"])

    # T4 80-tu check when onset_mode == 1
    t4_ll = 0.0
    t4_hops = 0.0
    if onset_mode == 1:
        cues4, actions4 = make_cues_and_actions(seed + 700, n_cues=3, n_actions=3, width=cfg.width)
        org4 = SeqOrganismV25(actions4, seed=seed, cfg=cfg)
        for ep in range(18):
            org4.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=26.0)
            st = ep % 3
            for idx in [(st + k) % 3 for k in range(4)]:
                org4.present_cue(
                    cues4[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                    target_action=idx, run_ep=True, continuous_clock=True,
                )
        cl_p4 = org4.clone()
        cl_p4.cfg = SeqConfigV25(accept_bar=cfg.accept_bar, onset_mode=onset_mode, refrac_mode=0, wc_mode=0, bc_mode=0)
        prng4, ppm4 = np.random.default_rng(seed + 98000), np.random.default_rng(seed + 198000)
        homes4 = [
            cl_p4.present_cue(
                cues4[i], learn_keys=False, learn_seq=False, learn_ctx=False,
                run_ep=False, continuous_clock=False, rng=prng4, pm_rng=ppm4,
            )["winner"]
            for i in range(3)
        ]
        cl_e4 = org4.clone()
        erng4, pmr4 = np.random.default_rng(seed + 99500), np.random.default_rng(seed + 199500)
        lls, rhs = [], []
        for _ in range(3):
            ol = cl_e4.free_roll(
                cues4[0], cue_steps=180, roll_steps=8000, seq_scale=cfg.seq_scale, ctx_gain=0.0,
                mouth_from_hidden_scale=cfg.mouth_free_gain, mouth_coherence_thresh=MOUTH_COH_THRESH,
                clear_state=False, continuous_clock=True, rng=erng4, pm_rng=pmr4,
            )
            lls.append(ol["last_lit_tu"])
            rhs.append(count_cyclic_prefix_hops(ol["sequence"], homes4))
        t4_ll = float(np.mean(lls))
        t4_hops = float(np.mean(rhs))

    return {
        "distinct": len(set(homes)) == 4,
        "j12": float(np.mean(j12)),
        "d_to_a": d_to_a,
        "ext8": org2.total_ext_minus8_steps(),
        "retries": org2.carving_stats["rerace_match_retry_count"],
        "max_r_ep": org2.carving_stats["max_refrac_inh_during_ep"],
        "max_o_ep": org2.carving_stats["max_onset_pulse_during_ep"],
        "max_o_race": org2.carving_stats["max_onset_pulse_during_race"],
        "ep_rel": ep_rel,
        "t4_ll": t4_ll,
        "t4_hops": t4_hops,
    }


def test_sg23_seed(seed: int) -> dict:
    # Phase 1: Shared zero-(-8)-gap familiarization (NO context rule taught; W_ctx == 0.0)
    cfg_base = SeqConfigV25(
        refrac_mode=6,
        onset_mode=1,
        wc_mode=1,
        bc_mode=1,
        elig_mode=1,
        precue_gap_suppressed=False,
        rerace_gap_suppressed=False,
        freeroll_suppressed=False,
        allow_rerace_match_retry=False,
        ctx_baseline=0.0,
        ctx_min=0.45,
        ctx_max=1.55,
    )
    # 7 cues/actions: 0=P, 1=Q, 2=A, 3=B, 4=C, 5=X1, 6=X2
    cues, actions = make_cues_and_actions(seed + 500, n_cues=7, n_actions=7, width=cfg_base.width)
    base_org = SeqOrganismV25(actions, seed=seed, cfg=cfg_base)
    ord_rng = np.random.default_rng(seed + 90500)

    # Familiarize single cues P(0), Q(1), X1(5), X2(6) (4 episodes each)
    for _ in range(4):
        for c_idx in (0, 1, 5, 6):
            base_org.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=0.0)
            base_org.present_cue(
                cues[c_idx], learn_keys=True, learn_seq=False, learn_ctx=False,
                target_action=c_idx, run_ep=True, continuous_clock=True,
            )

    # Train symmetric branching transitions A->B and A->C (14 alternating blocks, learn_ctx=False!)
    for _ in range(14):
        pairs = [(2, 3), (2, 4)]
        if ord_rng.random() < 0.5:
            pairs = pairs[::-1]
        for pair in pairs:
            base_org.run_iti_continuous(iti_tu=55.0, suppressed=False, wait_encode_window=True, seq_scale=26.0)
            for idx in pair:
                base_org.present_cue(
                    cues[idx], learn_keys=True, learn_seq=True, learn_ctx=False,
                    target_action=idx, run_ep=True, continuous_clock=True,
                )

    _require(float(np.max(np.abs(base_org.W_ctx))) == 0.0, "W_ctx must be identically 0.0 after Phase 1!")

    # Probe homes
    cl_p = base_org.clone()
    cl_p.cfg = SeqConfigV25(accept_bar=cfg_base.accept_bar, onset_mode=1, refrac_mode=0, wc_mode=0, bc_mode=0)
    prng, ppm = np.random.default_rng(seed + 91000), np.random.default_rng(seed + 191000)
    homes = [
        cl_p.present_cue(
            cues[i], learn_keys=False, learn_seq=False, learn_ctx=False,
            run_ep=False, continuous_clock=False, rng=prng, pm_rng=ppm,
        )["winner"]
        for i in range(7)
    ]
    mP, mQ, mA, mB, mC, mX1, mX2 = homes

    # Generate balanced deterministic episode schedule (24 episodes = 12 P + 12 Q)
    ep_rng = np.random.default_rng(seed + 92000)
    ep_contexts = [0, 1] * 12
    ep_rng.shuffle(ep_contexts)
    # Deterministic permuted contexts for ShuffledOutcome (same multiset of 12 P and 12 Q)
    shuf_contexts = list(ep_contexts)
    ep_rng.shuffle(shuf_contexts)
    # Deterministic post-branch distractors from {3=B, 4=C} (independent of trial context!)
    post_dists = [int(ep_rng.choice([3, 4])) for _ in range(len(ep_contexts))]

    def _run_delayed_training(elig_mode: int, shuffled: bool = False) -> tuple[SeqOrganismV25, dict]:
        org = base_org.clone()
        cfg = SeqConfigV25(
            refrac_mode=6,
            onset_mode=1,
            wc_mode=1,
            bc_mode=1,
            elig_mode=elig_mode,
            elig_tau=35.0,
            elig_kappa=1.0,
            elig_ungated_kappa=1.0 / 35.0,
            elig_lr=1.80,
            elig_w_decay=0.01,
            precue_gap_suppressed=False,
            rerace_gap_suppressed=False,
            freeroll_suppressed=False,
            allow_rerace_match_retry=False,
            ctx_baseline=0.0,
            ctx_min=0.45,
            ctx_max=1.55,
        )
        org.cfg = cfg
        trng = np.random.default_rng(seed + 93000)
        tpm = np.random.default_rng(seed + 193000)
        upd_norms, g_self_rolls, g_self_dists, out_fast_pows = [], [], [], []
        for ep_i, ci in enumerate(ep_contexts):
            tgt_reg, other_reg = (mB, mC) if ci == 0 else (mC, mB)
            tgt_act, other_act = (3, 4) if ci == 0 else (4, 3)
            o = org.delayed_context_branch_episode(
                cues[ci], cues[2],
                distractor_cues=[cues[5], cues[6]],
                pre_distractor_tu=1.5,
                post_distractor_tu=25.0,
                between_distractors_tu=2.0,
                roll_steps=900,
                post_branch_distractor=cues[post_dists[ep_i]],
                post_branch_pre_dist_tu=1.5,
                post_branch_delay_tu=40.0,
                elig_active=True,
                ablate_wc_mid_delay=False,
                rng=trng,
                pm_rng=tpm,
            )
            sc = score_branch_post_gate(o, mA, tgt_reg, other_reg, tgt_act, other_act)
            spoken = sc["spoken_branch"]
            if not shuffled:
                if spoken == tgt_act:
                    rew = +1.0
                elif spoken == other_act:
                    rew = -1.0
                else:
                    rew = 0.0
            else:
                sh_tgt = 3 if shuf_contexts[ep_i] == 0 else 4
                sh_oth = 4 if shuf_contexts[ep_i] == 0 else 3
                if spoken == sh_tgt:
                    rew = +1.0
                elif spoken == sh_oth:
                    rew = -1.0
                else:
                    rew = 0.0
            un = org.apply_delayed_reward_local(rew)
            upd_norms.append(un)
            g_self_rolls.append(o["roll_g_self_int"])
            g_self_dists.append(o["post_dist_g_self_int"])
            out_fast_pows.append(o["max_fast_power_at_outcome"])
        return org, {
            "mean_upd_norm": float(np.mean(upd_norms)),
            "mean_g_self_roll": float(np.mean(g_self_rolls)),
            "mean_g_self_dist": float(np.mean(g_self_dists)),
            "mean_fast_pow_at_out": float(np.mean(out_fast_pows)),
        }

    def _eval_heldout(org: SeqOrganismV25, ablate: bool = False) -> dict:
        cl = org.clone()
        erng = np.random.default_rng(seed + 95000)
        epm = np.random.default_rng(seed + 195000)
        joints, exits, corr_exits, dist_ok = [], [], [], []
        for _ in range(5):
            for ci, tgt_reg, other_reg, tgt_act, other_act in [(0, mB, mC, 3, 4), (1, mC, mB, 4, 3)]:
                o = cl.delayed_context_branch_episode(
                    cues[ci], cues[2],
                    distractor_cues=[cues[5], cues[6]],
                    pre_distractor_tu=1.5,
                    post_distractor_tu=25.0,
                    between_distractors_tu=2.0,
                    roll_steps=900,
                    post_branch_distractor=None,
                    post_branch_delay_tu=0.0,
                    elig_active=False,
                    ablate_wc_mid_delay=ablate,
                    rng=erng,
                    pm_rng=epm,
                )
                sc = score_branch_post_gate(o, mA, tgt_reg, other_reg, tgt_act, other_act)
                joints.append(sc["joint_exact"])
                exits.append(sc["exited_to_bc"])
                if sc["exited_to_bc"]:
                    corr_exits.append(sc["correct_first_exit"])
                dist_ok.append(o["distractor_winners"] == [mX1, mX2])
        return {
            "joint": float(np.mean(joints)),
            "exit": float(np.mean(exits)),
            "age": float(np.mean(corr_exits)) if corr_exits else 0.0,
            "dist_cap": float(np.mean(dist_ok)),
        }

    base_ev = _eval_heldout(base_org, ablate=False)
    org_sg, tr_sg = _run_delayed_training(elig_mode=1, shuffled=False)
    org_no, tr_no = _run_delayed_training(elig_mode=0, shuffled=False)
    org_sh, tr_sh = _run_delayed_training(elig_mode=1, shuffled=True)
    org_ug, tr_ug = _run_delayed_training(elig_mode=2, shuffled=False)

    ev_sg = _eval_heldout(org_sg, ablate=False)
    ev_sg_abl = _eval_heldout(org_sg, ablate=True)
    ev_no = _eval_heldout(org_no, ablate=False)
    ev_sh = _eval_heldout(org_sh, ablate=False)
    ev_ug = _eval_heldout(org_ug, ablate=False)

    return {
        "distinct": len(set(homes)) == 7,
        "ext8": base_org.total_ext_minus8_steps() + org_sg.total_ext_minus8_steps(),
        "max_o_ep": base_org.carving_stats["max_onset_pulse_during_ep"],
        "max_r_ep": base_org.carving_stats["max_refrac_inh_during_ep"],
        "base": base_ev,
        "sg": ev_sg, "tr_sg": tr_sg,
        "sg_abl": ev_sg_abl,
        "no": ev_no, "tr_no": tr_no,
        "sh": ev_sh, "tr_sh": tr_sh,
        "ug": ev_ug, "tr_ug": tr_ug,
        "W_ctx_sep": float(
            (org_sg.W_ctx[mB, mP] - org_sg.W_ctx[mC, mP])
            + (org_sg.W_ctx[mC, mQ] - org_sg.W_ctx[mB, mQ])
        ) * 0.5,
    }


def main() -> None:
    seeds = [101, 102, 103, 104, 105]
    print("=== DEV PROTOTYPE d413 (seeds 101-105) ===", flush=True)
    for s in seeds:
        t0 = time.time()
        r_off = test_sg1_seed(s, onset_mode=0)
        r_on = test_sg1_seed(s, onset_mode=1)
        t1 = time.time()
        r_23 = test_sg23_seed(s)
        t2 = time.time()
        print(
            f"[seed {s}] SG1({t1-t0:.1f}s): OFF J12={r_off['j12']:.2f} (dist={r_off['distinct']}) | "
            f"ON J12={r_on['j12']:.2f} DA={r_on['d_to_a']:.3f} ext8={r_on['ext8']} ret={r_on['retries']} "
            f"rEP={r_on['max_r_ep']:.1e} oEP={r_on['max_o_ep']:.1e} epErr={r_on['ep_rel']:.1e} "
            f"T4={r_on['t4_ll']:.1f}tu/{r_on['t4_hops']:.1f}h\n"
            f"         SG23({t2-t1:.1f}s): dist={r_23['distinct']} ext8={r_23['ext8']} "
            f"oEP={r_23['max_o_ep']:.1e} base={r_23['base']['joint']:.2f}(ex={r_23['base']['exit']:.2f}) | "
            f"SG={r_23['sg']['joint']:.2f}(age={r_23['sg']['age']:.2f},dcap={r_23['sg']['dist_cap']:.2f},Wsep={r_23['W_ctx_sep']:.2f}) "
            f"Abl={r_23['sg_abl']['joint']:.2f}(age={r_23['sg_abl']['age']:.2f}) "
            f"NoE={r_23['no']['joint']:.2f} Shuf={r_23['sh']['joint']:.2f} Ung={r_23['ug']['joint']:.2f}\n"
            f"         diag: gSelf(roll/dist)={r_23['tr_sg']['mean_g_self_roll']:.2f}/{r_23['tr_sg']['mean_g_self_dist']:.2f} "
            f"fastPow@out={r_23['tr_sg']['mean_fast_pow_at_out']:.3f} "
            f"upd(SG/NoE/Shuf/Ung)={r_23['tr_sg']['mean_upd_norm']:.3f}/{r_23['tr_no']['mean_upd_norm']:.3f}/"
            f"{r_23['tr_sh']['mean_upd_norm']:.3f}/{r_23['tr_ug']['mean_upd_norm']:.3f}",
            flush=True,
        )


if __name__ == "__main__":
    main()
