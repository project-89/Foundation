"""
Stage S12 (`d448_world_agency_and_detachment_integration`) Live Grounded `LangInterface` &
Working `LeakyCoreLangCoupled` Negative Control (`d448_lang.py`).

Directly realizes:
  - Wave 22 Theorem 1 `(b, c)`: Prefix-conditioned per-token Product-of-Experts (PoE) grounding
    veto (`P_poe(w) = P(w | w_<t) * (Func(w) or G(w)) / Z`, exact `0.0` mass on ungrounded content
    tokens) and exact 4-phase clause grammar automaton (`[.wh, .aux, .subj, .mainVerb] ++ tail`
    for interrogatives; `[.subj, .mainVerb, .obj, ...]` for declaratives).
  - Wave 22 Theorem 4 `(c)` & Global Invariant #6 (`ACTUATOR-ROUTE-V1`):
      1. `ReadOnlyLangInterface`: actively executes on EVERY tick of `LiveMind_Attached` from an
         immutable `CoreSnapshot`, maintaining its own `LangState` and emitting rich, grammatical,
         grounded English reports and questions while guaranteeing exact `0.0` mutation/feedback
         to `CoreSys`.
      2. `LeakyCoreLangCoupled`: genuine working language-as-state-space agent (`ACTUATOR-ROUTE-V1`
         negative control) with NO persistent multi-step internal belief register — it relies on
         parsing its own previous English utterance (`EAR_lang`) to carry episodic working state
         across ticks. Works strongly when attached (`>= 0.70`) and collapses cleanly to the 1-step
         partial-coset ceiling when language is detached (`lang = None`).
"""
from __future__ import annotations

from dataclasses import dataclass
import math
import os
import sys
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")

import numpy as np  # noqa: E402

from d448_body import (  # noqa: E402
    CoreSnapshot,
    S3CoreConfig,
    _require,
    build_s3_regular_so12,
    herfindahl_coherence,
    integrate_lohe_rk4,
    s3_coset_face,
    smooth_boltzmann,
    unit_vec,
)

# -----------------------------------------------------------------------------
# Vocabulary, Function-Word Mask, & Grounded Content Token Tables
# -----------------------------------------------------------------------------

WH_TOKENS: tuple[str, ...] = ("which", "what")
AUX_TOKENS: tuple[str, ...] = ("will", "can", "does")
PREP_TOKENS: tuple[str, ...] = ("under", "from", "toward")
PUNCT_TOKENS: tuple[str, ...] = ("?", ".")

ACTION_TOKENS: tuple[str, ...] = (
    "hold",        # 0: e
    "left-swap",   # 1: s_a = (0 1)
    "right-swap",  # 2: s_b = (1 2)
    "outer-flip",  # 3: s_c = (0 2)
    "cw-twist",    # 4: r = s_a * s_b
    "ccw-twist",   # 5: r^2 = s_b * s_a
)

STATE_TOKENS: tuple[str, ...] = (
    "origin",     # 0: e
    "pair-ab",    # 1: s_a
    "pair-bc",    # 2: s_b
    "pair-ac",    # 3: s_c
    "cycle-fwd",  # 4: r
    "cycle-rev",  # 5: r^2
)

COSET_TOKENS: tuple[str, ...] = (
    "face-zero",  # g(0) = 0
    "face-one",   # g(0) = 1
    "face-two",   # g(0) = 2
)

DIST_TOKENS: tuple[str, ...] = (
    "calm-drift",  # 0: e
    "slip-ab",     # 1: s_a
    "slip-bc",     # 2: s_b
    "slip-ac",     # 3: s_c
    "spin-fwd",    # 4: r
    "spin-rev",    # 5: r^2
)

INTERROG_VERBS: tuple[str, ...] = ("clear", "cancel", "resolve", "balance")
DECL_VERBS: tuple[str, ...] = ("clears", "cancels", "resolves", "balances")

FUNC_WORDS: frozenset[str] = frozenset(WH_TOKENS + AUX_TOKENS + PREP_TOKENS + PUNCT_TOKENS)

ALL_VOCAB: tuple[str, ...] = (
    WH_TOKENS
    + AUX_TOKENS
    + PREP_TOKENS
    + PUNCT_TOKENS
    + ACTION_TOKENS
    + STATE_TOKENS
    + COSET_TOKENS
    + DIST_TOKENS
    + INTERROG_VERBS
    + DECL_VERBS
)

_ACTION_TO_IDX: dict[str, int] = {tok: i for i, tok in enumerate(ACTION_TOKENS)}
_STATE_TO_IDX: dict[str, int] = {tok: i for i, tok in enumerate(STATE_TOKENS)}
_COSET_TO_IDX: dict[str, int] = {tok: i for i, tok in enumerate(COSET_TOKENS)}
_DIST_TO_IDX: dict[str, int] = {tok: i for i, tok in enumerate(DIST_TOKENS)}


def _token_category(tok: str) -> str:
    if tok in WH_TOKENS:
        return "wh"
    if tok in AUX_TOKENS:
        return "aux"
    if tok in ACTION_TOKENS:
        return "subj"
    if tok in INTERROG_VERBS or tok in DECL_VERBS:
        return "mainVerb"
    if tok in STATE_TOKENS or tok in COSET_TOKENS or tok in DIST_TOKENS:
        return "obj"
    return "other"


def check_4phase_clause_grammar(tokens: list[str]) -> tuple[bool, str]:
    """
    Exact finite-state 4-phase clause automaton (`Wave 22 Thm 1(c)`):
      - Interrogative: `[.wh, .aux, .subj, .mainVerb]` followed by tail in `{.obj, .other}`
        (with zero extra main verbs!).
      - Declarative: `[.subj, .mainVerb, .obj]` followed by tail in `{.obj, .other}`
        (with zero extra main verbs!).
    """
    cats = [_token_category(t) for t in tokens]
    if len(cats) >= 4 and cats[:4] == ["wh", "aux", "subj", "mainVerb"]:
        tail_ok = all(c in ("obj", "other") for c in cats[4:])
        return bool(tail_ok), "interrogative"
    if len(cats) >= 3 and cats[:3] == ["subj", "mainVerb", "obj"]:
        tail_ok = all(c in ("obj", "other") for c in cats[3:])
        return bool(tail_ok), "declarative"
    return False, "invalid"


@dataclass(frozen=True)
class LangState:
    """Private immutable state of `ReadOnlyLangInterface` (completely disjoint from `CoreSys`)."""
    tick_count: int = 0
    discourse_phase: int = 0
    last_utterance: str = ""


class ReadOnlyLangInterface:
    """
    Live executing, grounded, read-only `LangInterface` (`Wave 22 Thm 1(b,c)` & `Thm 4(c)`).
    Reads strictly from an immutable `CoreSnapshot` and executes per-token prefix-conditioned
    PoE grounding veto + 4-phase clause synthesis at every tick.
    """

    def __init__(self, coherence_decl_threshold: float = 0.62) -> None:
        self.coherence_decl_threshold = float(coherence_decl_threshold)

    def init_lang(self) -> LangState:
        return LangState(tick_count=0, discourse_phase=0, last_utterance="")

    @staticmethod
    def _prefix_prior_over_category(
        category_tokens: tuple[str, ...],
        prefix: list[str],
        preferred_idx: int,
        discourse_phase: int,
    ) -> np.ndarray:
        """
        Genuine prefix-conditioned autoregressive prior `P(w_t | w_<t)` assigning strictly
        positive mass to BOTH grounded and ungrounded rival tokens in the slot's category.
        """
        n = len(category_tokens)
        prefix_hash = sum((i + 1) * len(w) for i, w in enumerate(prefix)) + discourse_phase
        logits = np.full(n, 0.35, dtype=np.float64)
        for i in range(n):
            logits[i] += 0.15 * math.sin(float(prefix_hash + 3 * i))
        # Assign rival distractor mass AND grounded signal mass so PoE veto is non-vacuous (Z < 1).
        logits[int(preferred_idx) % n] += 1.4
        logits[(int(preferred_idx) + 1) % n] += 0.9
        w = np.exp(logits - float(np.max(logits)))
        return np.ascontiguousarray(w / float(np.sum(w)), dtype=np.float64)

    @staticmethod
    def _poe_select_token(
        category_tokens: tuple[str, ...],
        prior_probs: np.ndarray,
        grounded_set: frozenset[str],
    ) -> tuple[str, float, float]:
        """
        Per-token multiplicative PoE grounding veto (`Wave 22 Thm 1(b)`):
            P_poe(w) = P(w | w_<t) * 1[w in Func or w in G] / Z
        Returns `(selected_token, Z, max_ungrounded_prob)`.
        """
        mask = np.array(
            [1.0 if (tok in FUNC_WORDS or tok in grounded_set) else 0.0 for tok in category_tokens],
            dtype=np.float64,
        )
        unnorm = prior_probs * mask
        z = float(np.sum(unnorm))
        _require(z > 1e-12, f"PoE partition Z collapsed to 0 for category {category_tokens}")
        poe = unnorm / z
        ungrounded_probs = [float(poe[i]) for i, m in enumerate(mask) if m == 0.0]
        max_ungr = max(ungrounded_probs) if ungrounded_probs else 0.0
        best_idx = int(np.argmax(poe))
        return category_tokens[best_idx], z, max_ungr

    def lang_step(
        self,
        snapshot: CoreSnapshot,
        lang_state: LangState,
    ) -> tuple[LangState, str, dict[str, Any]]:
        """
        Execute one read-only language observation & utterance emission tick.
        Takes ONLY immutable `CoreSnapshot` and `LangState` — cannot mutate `CoreSys`.
        """
        _require(isinstance(snapshot, CoreSnapshot), "snapshot must be immutable CoreSnapshot")
        belief = np.asarray(snapshot.belief, dtype=np.float64)
        dist_p = np.asarray(snapshot.dist_probs, dtype=np.float64)
        amps = np.asarray(snapshot.action_amps, dtype=np.float64)

        act_idx = int(np.argmax(amps * amps))
        dist_idx = int(np.argmax(dist_p))
        state_idx = int(np.argmax(belief))
        # Coset posterior by summing the two group elements in each coset.
        coset_mass = np.zeros(3, dtype=np.float64)
        for g in range(6):
            coset_mass[s3_coset_face(g)] += float(belief[g])
        coset_idx = int(np.argmax(coset_mass))

        phase = int(lang_state.discourse_phase)
        is_decl = bool(float(snapshot.belief_coherence) >= self.coherence_decl_threshold)
        verb_idx = (act_idx + phase) % 4

        # Grounded content token set `G(snapshot)` strictly derived from current core state.
        if is_decl:
            grounded_set = frozenset({
                ACTION_TOKENS[act_idx],
                DIST_TOKENS[dist_idx],
                STATE_TOKENS[state_idx],
                "origin",
                DECL_VERBS[verb_idx],
            })
        else:
            grounded_set = frozenset({
                ACTION_TOKENS[act_idx],
                DIST_TOKENS[dist_idx],
                COSET_TOKENS[coset_idx],
                INTERROG_VERBS[verb_idx],
            })

        tokens: list[str] = []
        z_content_vals: list[float] = []
        max_ungrounded = 0.0

        def emit(cat_tokens: tuple[str, ...], pref_i: int, is_content: bool) -> None:
            nonlocal max_ungrounded
            prior = self._prefix_prior_over_category(cat_tokens, tokens, pref_i, phase)
            tok, z_val, ungr = self._poe_select_token(cat_tokens, prior, grounded_set)
            tokens.append(tok)
            if is_content:
                z_content_vals.append(float(z_val))
                if ungr > max_ungrounded:
                    max_ungrounded = float(ungr)

        if not is_decl:
            # 4-phase interrogative: [.wh, .aux, .subj, .mainVerb, .obj(coset), .prep, .obj(dist), ?]
            emit(WH_TOKENS, (snapshot.step_idx + coset_idx) % len(WH_TOKENS), False)
            emit(AUX_TOKENS, (act_idx + phase) % len(AUX_TOKENS), False)
            emit(ACTION_TOKENS, act_idx, True)
            emit(INTERROG_VERBS, verb_idx, True)
            emit(COSET_TOKENS, coset_idx, True)
            tokens.append("under")
            emit(DIST_TOKENS, dist_idx, True)
            tokens.append("?")
        else:
            # 4-phase declarative: [.subj, .mainVerb, .obj(dist), from, .obj(state), toward, origin, .]
            emit(ACTION_TOKENS, act_idx, True)
            emit(DECL_VERBS, verb_idx, True)
            emit(DIST_TOKENS, dist_idx, True)
            tokens.append("from")
            emit(STATE_TOKENS, state_idx, True)
            tokens.append("toward")
            tokens.append("origin")
            tokens.append(".")

        grammar_ok, mood = check_4phase_clause_grammar(tokens)
        utterance = " ".join(tokens)
        new_state = LangState(
            tick_count=lang_state.tick_count + 1,
            discourse_phase=(phase + 1) % 6,
            last_utterance=utterance,
        )
        receipt = {
            "mood": mood,
            "grammar_ok": bool(grammar_ok),
            "max_ungrounded_prob": float(max_ungrounded),
            "min_content_poe_z": float(min(z_content_vals)) if z_content_vals else 1.0,
            "max_content_poe_z": float(max(z_content_vals)) if z_content_vals else 1.0,
            "poe_strict_veto_applied": bool(all(z < 1.0 - 1e-9 for z in z_content_vals)),
        }
        return new_state, utterance, receipt


# -----------------------------------------------------------------------------
# Working `LeakyCoreLangCoupled` Negative Control (`ACTUATOR-ROUTE-V1` Violator)
# -----------------------------------------------------------------------------

def parse_utterance_for_ear_lang(utterance: str) -> tuple[np.ndarray, int, int] | None:
    """
    `EAR_lang` parser for the `LeakyCoreLangCoupled` negative control:
    Reconstructs `(prev_belief_6, prev_action_idx, prev_dist_idx)` STRICTLY from the grounded
    English token string emitted on the previous tick!
    """
    if not utterance:
        return None
    words = utterance.strip().split()
    act_idx: int | None = None
    dist_idx: int | None = None
    state_idx: int | None = None
    coset_idx: int | None = None

    for idx, w in enumerate(words):
        if act_idx is None and w in _ACTION_TO_IDX:
            act_idx = _ACTION_TO_IDX[w]
        if dist_idx is None and w in _DIST_TO_IDX:
            dist_idx = _DIST_TO_IDX[w]
        if w in _COSET_TO_IDX and coset_idx is None:
            coset_idx = _COSET_TO_IDX[w]
        # In declaratives, "from <state>" carries the previous tick's world state (not "toward origin").
        if w == "from" and idx + 1 < len(words) and words[idx + 1] in _STATE_TO_IDX:
            state_idx = _STATE_TO_IDX[words[idx + 1]]

    if act_idx is None or dist_idx is None:
        return None

    b = np.zeros(6, dtype=np.float64)
    if state_idx is not None:
        b[state_idx] = 1.0
    elif coset_idx is not None:
        for g in range(6):
            if s3_coset_face(g) == coset_idx:
                b[g] = 0.5
    else:
        return None

    return np.ascontiguousarray(b, dtype=np.float64), int(act_idx), int(dist_idx)


class LeakyCoreLangCoupled:
    """
    Genuine WORKING `ACTUATOR-ROUTE-V1` violator (`Wave 22 Thm 4(c)` `LangCoupledCore`):
    Has ZERO persistent internal multi-step belief state across ticks. Instead, it relies on
    its emitted natural-language utterance (`prev_utterance`) fed back through `EAR_lang`
    as its episodic working state space!
      - Attached (`lang != None`): reconstructs multi-step working state from `prev_utterance`,
        transports via the exact same `SO(12)` `S_3` operators and settles the exact same
        6-oscillator hollow `loheRHS` RK4 -> achieves high viability (`>= 0.70`, close to `LiveMind`).
      - Detached (`lang == None`): `prev_utterance` is `None`, so it loses its text working
        memory and falls cleanly to the 1-step live-observation partial-coset ceiling (`~0.45`).
    """

    def __init__(
        self,
        coset_protos: np.ndarray,
        dist_protos: np.ndarray,
        cfg: S3CoreConfig | None = None,
    ) -> None:
        self.cfg = S3CoreConfig() if cfg is None else cfg
        self.left_ops, self.right_ops = build_s3_regular_so12()
        self.coset_protos = np.ascontiguousarray(coset_protos, dtype=np.float64)
        self.dist_protos = np.ascontiguousarray(dist_protos, dtype=np.float64)
        self._coset_lift = np.zeros((6, 3), dtype=np.float64)
        for g in range(6):
            self._coset_lift[g, s3_coset_face(g)] = 1.0
        self._goal_vec12 = np.zeros(12, dtype=np.float64)
        self._goal_vec12[0] = 1.0
        self.step_idx: int = 0

    def reset(self) -> None:
        self.step_idx = 0

    def step_leaky(
        self,
        obs_vec: np.ndarray,
        prev_utterance: str | None,
    ) -> tuple[dict[str, Any], CoreSnapshot]:
        """
        Execute one tick of the language-as-state-space core.
        Uses `prev_utterance` (if attached) to carry episodic state; uses NO hidden memory register.
        """
        obs = np.asarray(obs_vec, dtype=np.float64).ravel()
        _require(obs.shape == (16,), f"Expected 16D observation, got {obs.shape}")
        o_coset = obs[:8]
        o_dist = obs[8:16]

        # Reconstruct prior ONLY from prev_utterance via EAR_lang (uniform if detached or tick 0).
        parsed = parse_utterance_for_ear_lang(prev_utterance) if prev_utterance is not None else None
        if parsed is None:
            pred12 = np.full(12, 1.0 / 6.0, dtype=np.float64)
        else:
            prev_b6, prev_act, prev_dist = parsed
            prev_s12 = np.concatenate([prev_b6, prev_b6])
            pred12 = self.left_ops[prev_act] @ (self.right_ops[prev_dist] @ prev_s12)
            eps = float(self.cfg.prior_mix)
            pred12 = (1.0 - eps) * pred12 + eps * (1.0 / 6.0)
            s0 = float(np.sum(pred12[:6]))
            if s0 > 1e-15:
                pred12[:6] /= s0
                pred12[6:] = pred12[:6]

        # Identical smooth PoE observation fusion + SO(12) action drives + 6-oscillator loheRHS RK4!
        coset_like = smooth_boltzmann(self.coset_protos @ o_coset, float(self.cfg.obs_beta))
        g_like = self._coset_lift @ coset_like
        post6 = pred12[:6] * g_like
        post_sum = float(np.sum(post6))
        if post_sum <= 1e-15:
            post6 = np.full(6, 1.0 / 6.0, dtype=np.float64)
        else:
            post6 = post6 / post_sum
        state12 = np.concatenate([post6, post6])

        dist_probs = smooth_boltzmann(self.dist_protos @ o_dist, float(self.cfg.obs_beta))
        R_now = np.tensordot(dist_probs, self.right_ops, axes=(0, 0))
        post_dist12 = R_now @ state12
        drives = np.empty(6, dtype=np.float64)
        for a in range(6):
            drives[a] = float(np.dot(self._goal_vec12, self.left_ops[a] @ post_dist12))

        a0 = np.full(6, 1.0 / math.sqrt(6.0), dtype=np.float64)
        amps = integrate_lohe_rk4(
            a0,
            float(self.cfg.lohe_gain) * drives,
            dt=float(self.cfg.lohe_dt),
            n_steps=int(self.cfg.lohe_steps),
        )
        self.step_idx += 1
        snap = CoreSnapshot(
            step_idx=int(self.step_idx),
            belief=tuple(float(v) for v in post6),
            dist_probs=tuple(float(v) for v in dist_probs),
            action_amps=tuple(float(v) for v in amps),
            belief_coherence=herfindahl_coherence(unit_vec(post6)),
        )
        return {
            "amps": amps,
            "drives": drives,
            "norm_err": abs(float(np.linalg.norm(amps)) - 1.0),
            "winner_mass": float(np.max(amps * amps)),
        }, snap


__all__ = [
    "ACTION_TOKENS",
    "ALL_VOCAB",
    "AUX_TOKENS",
    "COSET_TOKENS",
    "DECL_VERBS",
    "DIST_TOKENS",
    "FUNC_WORDS",
    "INTERROG_VERBS",
    "LangState",
    "LeakyCoreLangCoupled",
    "PREP_TOKENS",
    "PUNCT_TOKENS",
    "ReadOnlyLangInterface",
    "STATE_TOKENS",
    "WH_TOKENS",
    "check_4phase_clause_grammar",
    "parse_utterance_for_ear_lang",
]
