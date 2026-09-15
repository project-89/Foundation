"""Fixed-denominator summaries from saved rows; no model or learner execution."""
from . import corpus as C
from .experiment import ARMS, expected_census


def invalid_summary(error, score_rows, model_rows):
    """Withhold metrics, not rows: failed validation never becomes a valid run."""
    return {"credit": False, "development_only": True, "valid_summary": False,
        "complete_census": False, "metrics_withheld": True, "summary_error": error,
        "expected_scores": 1364, "recorded_raw_score_rows": len(score_rows),
        "model": {"expected": 124, "recorded_raw_rows": len(model_rows),
                  "semantic_correct": None},
        "arms": {arm: {"expected_rows": 124, "queries": 32, "answerable_queries": 28,
            "unknown_queries": 4, "missions": 4, "planned_mission_slots": 48,
            "mission_successes": None, "answerable_accuracy": None,
            "reached_mission_slots": None, "unexecuted_mission_slots": None,
            "metrics_withheld": True} for arm in ARMS},
        "limitations": ["invalid rows preserved in raw streams; no repaired or deduplicated score",
                        "fixed denominators retained; reached/consumed work is not inferred as zero"]}


def summarize(score_rows, model_rows):
    expected = {r.identity: r for r in C.census()}
    scores = {}
    for row in score_rows:
        identity = row["identity"]
        if identity in scores or identity not in expected_census():
            raise ValueError("duplicate/extra score identity")
        arm, key = identity.split(":", 1)
        template = expected[key]
        if (row["arm"], row["lineage"], row["kind"], row["cohort"]) != (
                arm, template.lineage, template.kind, template.cohort):
            raise ValueError("score outer census mismatch")
        scores[identity] = row
    language = {}
    for row in model_rows:
        key = row["identity"]
        if key in language or key not in expected:
            raise ValueError("duplicate/extra model identity")
        language[key] = row
    arms = {}
    for arm in ARMS:
        result = {"expected_rows": 124, "recorded_rows": 0, "queries": 32,
                  "answerable_queries": 28, "unknown_queries": 4, "missions": 4,
                  "planned_mission_slots": 48, "mission_successes": 0,
                  "valid_mission_steps": 0, "reached_mission_slots": 0,
                  "answerable_correct": 0, "answerable_covered": 0,
                  "unknown_abstentions": 0, "missing_rows": 0, "language_errors": 0,
                  "stale_revision_answers": 0, "collateral_errors": 0,
                  "copy_followed_later_referent_move": 0,
                  "cohorts": {cohort: {"expected": 4, "correct": 0, "covered": 0}
                              for cohort in C.QUERY_COHORTS}}
        for key, template in expected.items():
            row = scores.get(f"{arm}:{key}")
            if row is None:
                result["missing_rows"] += 1
                continue
            result["recorded_rows"] += 1
            result["language_errors"] += row["status"] == "language_error"
            if template.kind == "query":
                executed = row["status"] == "executed"
                correct = executed and row.get("value") == template.answer
                covered = executed and row.get("value") is not None
                if row["correct"] != correct or row["covered"] != covered:
                    raise ValueError("query score mismatch")
                result["cohorts"][template.cohort]["correct"] += correct
                result["cohorts"][template.cohort]["covered"] += covered
                if template.cohort == "revise_person" and covered:
                    old = expected[template.lineage + "_q01"].answer
                    result["stale_revision_answers"] += row["value"] == old
                if template.cohort == "protected_item":
                    result["collateral_errors"] += not correct
                if template.cohort == "copy_after_referent_moves" and covered:
                    result["copy_followed_later_referent_move"] += row["value"] == "court"
                if template.answer is None:
                    result["unknown_abstentions"] += correct
                else:
                    result["answerable_correct"] += correct
                    result["answerable_covered"] += covered
            elif template.kind == "mission":
                if (row["planned_slots"] != 12 or not 0 <= row["valid_steps"] <= row["reached_slots"] <= 12
                        or row["unexecuted_slots"] != 12 - row["reached_slots"]):
                    raise ValueError("fixed mission denominator")
                result["mission_successes"] += bool(row["correct"])
                result["valid_mission_steps"] += row["valid_steps"]
                result["reached_mission_slots"] += row["reached_slots"]
        result["answerable_accuracy"] = result["answerable_correct"] / 28
        result["answerable_coverage"] = result["answerable_covered"] / 28
        result["mission_success_fraction"] = result["mission_successes"] / 4
        result["valid_mission_slot_fraction"] = result["valid_mission_steps"] / 48
        result["unexecuted_mission_slots"] = 48 - result["reached_mission_slots"]
        arms[arm] = result
    language_summary = {"expected": 124, "recorded": len(language), "semantic_correct": 0,
                        "rejected": 0, "explicit_abstentions": 0, "greedy_forwards": 0}
    for key, row in language.items():
        item = row["reply"]["row"]
        language_summary["semantic_correct"] += item["parsed"] == expected[key].expected
        language_summary["rejected"] += item["rejection"] is not None
        language_summary["explicit_abstentions"] += item["rejection"] is None and item["parsed"] is None
        language_summary["greedy_forwards"] += item["forwards"]
    return {"credit": False, "development_only": True, "valid_summary": True,
            "model": language_summary, "arms": arms,
            "complete_census": len(language) == 124 and set(scores) == set(expected_census()),
            "expected_scores": len(expected_census()), "recorded_scores": len(scores),
            "limitations": ["two tiny development assignment pairs; no scientific interval",
                "no parameter tuning or held-out scientific evaluation",
                "shared model calls charged once; independent memory/control execution",
                "cooperative isolation and sampled resources, not hostile OS containment",
                "batch parsing then chronological memory; no demonstrated real-time latency",
                "no general oscillator advantage, capacity or infinite-learning claim",
                "eight history slots can evict tick13 before the final tick16 historical query",
                "completed-operation cost totals exclude unknown failed-call consumed costs"]}
