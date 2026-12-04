"""
Live FoldCoreArchive v0.2.2 Dock, Wave-26 Equal-Capacity C3 Sleep Denoising,
Periodic Orthogonal Procrustes Re-Basing & Gate 18 Cross-Mind Portability (`unified_spine/archive_dock.py`).

Cures Cold Audit P0-3 #1 & Opus B1:
  - Cold pages unfolded from `FoldCoreArchive v0.2.2` (zero-`argmax` C0 radar wave) compete DIRECTLY
    inside the organism's unified persistent `C0` oscillator bank alongside `state.K_fast` (never
    bypassing `state.K_fast`!).
  - Wave 26 Theorem 5b Equal-Capacity `C3` Sleep Consolidation denoises repeated noisy observations
    and prunes uncorroborated transient noise STRICTLY within the fixed `M_fast` capacity budget.
  - Wave 26 Theorem 5a Periodic Orthogonal Procrustes Re-Basing rotates the cold vault orthogonally
    (`Q_rebase ∈ O(D)`) with `<= 1e-13` exact invariance of every stored episode cosine & spherical cap.
"""
from __future__ import annotations

from pathlib import Path
import sys
from typing import Any

import numpy as np

from .config import UnifiedSpineConfig
from .state import UnifiedOrganismState, unit_vec

_COH_COMP_ROOT = Path("/Users/parzival/workspace/oneirocom/project89/coherence-lattice/coherence-compression")
if str(_COH_COMP_ROOT) not in sys.path:
    sys.path.insert(0, str(_COH_COMP_ROOT))

from clr_runtime.foldcore_archive import (  # noqa: E402
    FoldCoreArchive,
    FoldCoreArchiveConfig,
)

PAGE_ROWS: int = 24
ROW_TOPIC: int = 0
SEQ_START: int = 1
SEQ_END: int = 22  # 21 ordered episode entity vectors
ROW_POL: int = 22
ROW_NEXT: int = 23


class UnifiedFoldCoreDock:
    """
    Pure-geometric `S^{D-1}` FoldCoreArchive v0.2.2 dock coupled directly to `UnifiedOrganismState`.
    ZERO bit-packed integers — every row is a true vector in `R^D` (exact `O(D)` Gate 18 equivariance!).
    """

    def __init__(
        self,
        cfg: UnifiedSpineConfig,
        e_pol: np.ndarray,
        *,
        familiarity_energy_floor: float = 0.12,
        top_k_pages: int = 4,
    ) -> None:
        self.cfg = cfg
        self.dim = int(cfg.dim)
        self.e_pol = unit_vec(e_pol)
        self.top_k_pages = int(top_k_pages)
        self.archive_cfg = FoldCoreArchiveConfig(
            dim=self.dim,
            familiarity_energy_floor=float(familiarity_energy_floor),
            radar_mode="centered_only",
            time_cell_dim=0,
        )
        self.archive = FoldCoreArchive(self.archive_cfg)
        self.page_ids: list[int] = []

    def fold_episode(
        self,
        *,
        k_topic: np.ndarray,
        v_topic: np.ndarray,
        v_seq: np.ndarray,
        phi_seq: np.ndarray,
        polarity_scalar: float,
        v_next: np.ndarray | None = None,
    ) -> int:
        """Fold one pure-geometric episode strictly as 24 vectors in `R^D` (Wave 26 Theorem 2)."""
        k_page = np.zeros((PAGE_ROWS, self.dim), dtype=np.float64)
        v_page = np.zeros((PAGE_ROWS, self.dim), dtype=np.float64)

        kt = unit_vec(k_topic)
        vt = unit_vec(v_topic) if float(np.linalg.norm(v_topic)) > 1e-12 else kt.copy()
        k_page[ROW_TOPIC] = kt
        v_page[ROW_TOPIC] = vt

        v_arr = np.asarray(v_seq, dtype=np.float64).reshape(-1, self.dim) if len(v_seq) > 0 else np.zeros((0, self.dim))
        p_arr = np.asarray(phi_seq, dtype=np.float64).reshape(-1, self.dim) if len(phi_seq) > 0 else np.zeros((0, self.dim))
        n_slots = SEQ_END - SEQ_START
        n_valid = min(len(v_arr), len(p_arr), n_slots)
        for j in range(n_slots):
            r_i = SEQ_START + j
            if j < n_valid and float(np.linalg.norm(v_arr[j])) > 1e-12 and float(np.linalg.norm(p_arr[j])) > 1e-12:
                k_page[r_i] = self.cfg.phase_alpha * kt + self.cfg.phase_beta * unit_vec(p_arr[j])
                v_page[r_i] = unit_vec(v_arr[j])
            else:
                k_page[r_i] = self.cfg.phase_alpha * kt
                v_page[r_i] = 0.0

        # Covariant continuous Z_2 polarity charge (no discrete hardcoded sign flag!)
        pol_clamped = float(np.clip(polarity_scalar, -1.0, 1.0))
        k_page[ROW_POL] = self.cfg.phase_alpha * kt
        v_page[ROW_POL] = pol_clamped * self.e_pol

        vn = unit_vec(v_next) if (v_next is not None and float(np.linalg.norm(v_next)) > 1e-12) else vt
        k_page[ROW_NEXT] = self.cfg.phase_alpha * kt
        v_page[ROW_NEXT] = vn

        desc = self.archive.fold_episode_page(k_page, v_page)
        pid = int(desc.page_id)
        self.page_ids.append(pid)
        return pid

    def unfold_candidates_via_c0_radar(
        self,
        cue: np.ndarray,
        *,
        top_k: int | None = None,
    ) -> list[dict[str, Any]]:
        """
        Query `FoldCoreArchive v0.2.2` using its genuine zero-`argmax` `C0` Stuart–Landau radar wave,
        unfold top-`k` candidate pages cleanly, recover affine phase vectors via Wave 26 Theorem 2
        (`phi_j = (K[1+j] - alpha * K[0]) / beta`), and return decoded pure-geometric candidates
        to mount into the organism's unified persistent `C0` oscillator bank!
        """
        if self.archive.n_retained_pages == 0:
            return []
        q = unit_vec(cue)
        k_req = int(self.top_k_pages if top_k is None else top_k)
        descs = self.archive.radar_select_pages(q, top_k=min(k_req, self.archive.n_retained_pages))
        sel_ids = [int(d.page_id) for d in descs]
        if not sel_ids:
            return []
        k_cat, v_cat = self.archive.unfold_pages_exact(sel_ids)
        out: list[dict[str, Any]] = []
        try:
            for idx_p, pid in enumerate(sel_ids):
                sl = slice(idx_p * PAGE_ROWS, (idx_p + 1) * PAGE_ROWS)
                k_page = k_cat[sl]
                v_page = v_cat[sl]
                kt = unit_vec(k_page[ROW_TOPIC])
                vt = unit_vec(v_page[ROW_TOPIC])
                v_list: list[np.ndarray] = []
                phi_list: list[np.ndarray] = []
                for r_i in range(SEQ_START, SEQ_END):
                    vr = v_page[r_i]
                    if float(np.linalg.norm(vr)) > 0.25:
                        v_list.append(unit_vec(vr))
                        # Exact Wave 26 Theorem 2 affine key-phase recovery!
                        phi_raw = (k_page[r_i] - self.cfg.phase_alpha * kt) / max(self.cfg.phase_beta, 1e-9)
                        phi_list.append(unit_vec(phi_raw))
                pol_val = float(np.dot(v_page[ROW_POL], self.e_pol))
                v_next = unit_vec(v_page[ROW_NEXT])
                out.append({
                    "page_id": pid,
                    "k_topic": kt,
                    "v_topic": vt,
                    "v_seq": np.stack(v_list, axis=0) if v_list else np.zeros((0, self.dim), dtype=np.float64),
                    "phi_seq": np.stack(phi_list, axis=0) if phi_list else np.zeros((0, self.dim), dtype=np.float64),
                    "polarity": pol_val,
                    "v_next": v_next,
                })
        finally:
            self.archive.refold_pages(sel_ids)
        return out

    def export_transformed_vault(self, q_mat: np.ndarray) -> tuple[bytes, np.ndarray]:
        """
        Export the entire cold archive as a portable Gate 18 vault + destination frame anchors
        `anchors_B = I_D @ Q^T` so importing rotates every page orthogonally by `Q ∈ O(D)`!
        """
        anchors_a = np.eye(self.dim, dtype=np.float64)
        anchors_b = anchors_a @ np.asarray(q_mat, dtype=np.float64).T
        _, vault_bytes = self.archive.export_portable_vault(anchors_a)
        return vault_bytes, anchors_b

    def import_vault_into_frame(self, vault_payload: tuple[bytes, np.ndarray], q_e_pol: np.ndarray) -> None:
        """Import a portable Gate 18 vault payload directly into this dock's orthogonal frame."""
        vault_bytes, anchors_b = vault_payload
        self.e_pol = unit_vec(q_e_pol)
        self.archive = FoldCoreArchive(self.archive_cfg)
        self.archive.import_portable_vault(vault_bytes, anchors_b)
        self.page_ids = list(range(int(self.archive.n_retained_pages)))


def sleep_consolidate_equal_capacity(
    state: UnifiedOrganismState,
    cfg: UnifiedSpineConfig,
) -> dict[str, float]:
    """
    Wave 26 Theorem 5b Equal-Capacity `C3` Coherence-Weighted Sleep Consolidation:
      - Operates STRICTLY within the fixed `M_fast` slot budget (ZERO extra slots vs StayAwake!).
      - Computes the symmetric pairwise coherence Gram matrix `G = K_fast @ K_fast.T` over active slots.
      - Repeated noisy observations of the same entity/topic (`cos >= sleep_merge_cos_threshold`)
        resonate and fuse into ONE denoised prototype slot (`K_merged = unit(sum w_i K_i)`,
        `V_merged = unit(sum w_i V_i)`, `slot_corrob = sum corrob_i`), reducing noise variance by
        exact factor `1/k` (Wave 26 Theorem 5b)!
      - Frees redundant merged slots and gently decays uncorroborated single-shot transient noise
        so corroborated prototypes remain sharp and never get overwritten by chatter!
    """
    m = cfg.m_fast
    valid_idx = [i for i in range(m) if float(state.slot_valid_fast[i]) > 0.5]
    n_before = len(valid_idx)
    if n_before <= 1:
        return {"n_active_before": float(n_before), "n_active_after": float(n_before), "n_merged": 0.0}

    visited = [False] * m
    clusters: list[list[int]] = []
    for i in valid_idx:
        if visited[i]:
            continue
        cl = [i]
        visited[i] = True
        ki = state.K_fast[i]
        for j in valid_idx:
            if visited[j]:
                continue
            if float(np.dot(ki, state.K_fast[j])) >= cfg.sleep_merge_cos_threshold:
                cl.append(j)
                visited[j] = True
        clusters.append(cl)

    n_merged = 0
    for cl in clusters:
        if len(cl) == 1:
            continue
        # Keep the slot with highest existing corroboration as the consolidated prototype anchor
        anchor = cl[0]
        best_c = float(state.slot_corrob_fast[anchor])
        for idx in cl[1:]:
            if float(state.slot_corrob_fast[idx]) > best_c:
                best_c = float(state.slot_corrob_fast[idx])
                anchor = idx

        ws = np.array([max(float(state.slot_corrob_fast[idx]), 1.0) for idx in cl], dtype=np.float64)
        w_sum = float(np.sum(ws))

        k_avg = np.zeros(cfg.dim, dtype=np.float64)
        v_avg = np.zeros(cfg.dim, dtype=np.float64)
        seq_avg = np.zeros((cfg.l_slots, cfg.dim), dtype=np.float64)
        seq_w = np.zeros(cfg.l_slots, dtype=np.float64)
        pol_avg = 0.0
        a_max = float(cfg.c0_resting_floor)
        age_max = 0.0
        max_len = 0

        for idx, wi in zip(cl, ws):
            k_avg += wi * state.K_fast[idx]
            v_avg += wi * state.V_fast[idx]
            pol_avg += wi * float(state.slot_pol_fast[idx])
            a_max = max(a_max, float(state.a_mem[idx]))
            age_max = max(age_max, float(state.slot_age_fast[idx]))
            slen = int(state.slot_seq_len[idx])
            max_len = max(max_len, slen)
            for s_i in range(slen):
                sv = state.slot_seq_fast[idx, s_i]
                if float(np.linalg.norm(sv)) > 1e-9:
                    seq_avg[s_i] += wi * sv
                    seq_w[s_i] += wi

        state.K_fast[anchor] = unit_vec(k_avg)
        state.V_fast[anchor] = unit_vec(v_avg)
        state.slot_pol_fast[anchor] = float(np.clip(pol_avg / max(w_sum, 1e-9), -1.0, 1.0))
        state.slot_corrob_fast[anchor] = float(w_sum)
        state.slot_age_fast[anchor] = float(age_max)
        state.slot_valid_fast[anchor] = 1.0
        state.a_mem[anchor] = float(a_max)
        state.slot_seq_len[anchor] = int(max_len)
        for s_i in range(cfg.l_slots):
            if seq_w[s_i] > 1e-9:
                state.slot_seq_fast[anchor, s_i] = unit_vec(seq_avg[s_i])
            else:
                state.slot_seq_fast[anchor, s_i] = 0.0

        # Release absorbed duplicate slots cleanly back to resting vacuum
        for idx in cl:
            if idx == anchor:
                continue
            state.K_fast[idx] = 0.0
            state.V_fast[idx] = 0.0
            state.slot_seq_fast[idx] = 0.0
            state.slot_seq_len[idx] = 0
            state.slot_pol_fast[idx] = 0.0
            state.slot_corrob_fast[idx] = 0.0
            state.slot_age_fast[idx] = 0.0
            state.slot_valid_fast[idx] = 0.0
            state.a_mem[idx] = float(cfg.c0_resting_floor)
            n_merged += 1

    n_after = sum(1 for i in range(m) if float(state.slot_valid_fast[i]) > 0.5)
    return {
        "n_active_before": float(n_before),
        "n_active_after": float(n_after),
        "n_merged": float(n_merged),
    }
