"""Verify native rows, then reuse immutable plain-prompt semantic machinery.

Only the copied prompt field is normalized after exact wrapper verification.
The original rows, native token IDs, scores, actions and old module globals are
never changed. This bridge is not a new ruler or a rescore of historical data.
"""
from experiments.lm_core.substrate_hybrid.rr02_composition_v1 import evaluator as old
from experiments.lm_core.substrate_hybrid.rr02_composition_v1.evaluator import (
    queries, identity, truth, complete, metric, rulers,
)
from .protocol import prompt, user_prompt


def semantic_rows(rows):
    if type(rows) is not list or len(rows) != 72:
        raise ValueError("incomplete or extra model census")
    normalized = []
    for row in rows:
        if type(row) is not dict or set(row) != {
                "query", "prompt", "prompt_ids", "suffix_ids", "scores", "action"}:
            raise ValueError("invalid native model result fields")
        if row["prompt"] != prompt(row["query"]):
            raise ValueError("native prompt drift")
        normalized.append(dict(row, prompt=user_prompt(row["query"])))
    return old.validate_results(normalized)


def validate_results(rows):
    semantic_rows(rows)
    return rows


def summarize(rows):
    return old.summarize(semantic_rows(rows))
