"""Independent finite-census ruler. Fractions, never confidence intervals."""
from fractions import Fraction
import itertools

from . import protocol as P
from .model_records import fields, finite


def require(value, message):
    if not value:
        raise ValueError(message)


def boolean(value, nullable=False):
    require(type(value) is bool or (nullable and value is None), "non-Boolean action/fact")


def integer(value, minimum=0):
    require(type(value) is int and value >= minimum, "invalid integer")
    return value


def ratio(numerator, denominator):
    integer(numerator)
    integer(denominator, 1)
    require(numerator <= denominator, "ratio above one")
    return dict(correct=numerator, denominator=denominator)


def accuracy(rows, key="action"):
    require(bool(rows), "empty scoring denominator")
    return ratio(sum(type(r["truth"]) is bool and r[key] is r["truth"] for r in rows), len(rows))


def fraction(result):
    return Fraction(result["correct"], result["denominator"])


def contrast(left, right):
    result = fraction(left) - fraction(right)
    return dict(numerator=result.numerator, denominator=result.denominator)


def validate_decisions(composition, trajectories):
    expected_comp = set(itertools.product(range(4), range(2), P.ALL_ARMS, P.BOUNDARIES, P.OPERATIONS))
    expected_path = set(itertools.product(range(4), range(2), P.ALL_ARMS, (4, 13), range(4)))
    indexes = []
    names = "world replicate arm boundary operation order facts read_ids model_id action forced_action truth state step"
    for rows, expected, is_path in ((composition, expected_comp, False), (trajectories, expected_path, True)):
        require(type(rows) is list and len(rows) == len(expected), "incomplete/extra decision census")
        index = {}
        for row in rows:
            fields(row, names)
            for name in ("world", "replicate", "boundary", "order"):
                integer(row[name])
            require(type(row["arm"]) is str and row["order"] == row["replicate"], "arm/order drift")
            key = tuple(row[k] for k in ("world", "replicate", "arm", "boundary", "step" if is_path else "operation"))
            require(key in expected and key not in index, "missing/duplicate/foreign decision identity")
            index[key] = row
            require(type(row["facts"]) is list and len(row["facts"]) == 2, "fact census")
            for fact in row["facts"]:
                boolean(fact, True)
            for name in ("action", "forced_action", "truth"):
                boolean(row[name], True)
            require(type(row["read_ids"]) is list and len(row["read_ids"]) == 2, "read link census")
            for read_id in row["read_ids"]:
                integer(read_id, 1)
            if row["model_id"] is not None:
                integer(row["model_id"], 1)
            if not is_path:
                require(row["state"] is None and row["step"] is None, "composition state contamination")
            else:
                integer(row["step"])
                if row["state"] is not None:
                    integer(row["state"])
            dead = is_path and row["state"] is None
            if dead:
                require(all(row[n] is None for n in ("operation", "action", "forced_action", "truth", "model_id")), "nonempty stopped tail")
            else:
                require(row["operation"] in P.OPERATIONS, "unknown operation")
                require(row["truth"] is P.truth(P.current(row["world"], row["arm"], row["boundary"]), row["operation"]), "evaluator truth drift")
                if row["arm"] == "symbolic_bypass":
                    require(row["model_id"] is None and row["action"] is P.symbolic(row["facts"], row["operation"])
                            and row["forced_action"] is row["action"], "symbolic bypass drift")
                else:
                    require(row["model_id"] is not None, "missing actual inference")
        require(set(index) == expected, "decision identity census")
        indexes.append(index)
    for world, replicate, arm, boundary in itertools.product(range(4), range(2), P.ALL_ARMS, (4, 13)):
        state = replicate
        for step in range(4):
            row = indexes[1][world, replicate, arm, boundary, step]
            require(row["state"] == state, "trajectory did not follow its actual action")
            if state is not None:
                require(row["operation"] == P.operation_at(state, step), "reached instruction drift")
                state = None if row["action"] is None else int(row["action"])
    return indexes


def retention(row):
    p = row["persistence"]
    fields(p, "checkpoint before after original_memory restored_memory after_b after_b_memory")
    require(type(p["checkpoint"]) is str, "checkpoint type")
    checkpoint = bytes.fromhex(p["checkpoint"])
    require(checkpoint.hex() == p["checkpoint"], "checkpoint not canonical")
    expected_bytes = 1 if row["arm"] == "attention" else 0 if row["arm"] in {"context_only", "oracle_facts"} else 5
    require(len(checkpoint) == expected_bytes and type(row["checkpoint_bytes"]) is int
            and row["checkpoint_bytes"] == expected_bytes, "current checkpoint byte census")
    for name in ("original_memory", "restored_memory", "after_b_memory"):
        require(type(p[name]) is list and len(p[name]) == 2 and all(type(x) is int for x in p[name]), "coordinate types")
    for name in ("before", "after", "after_b"):
        fields(p[name], "decision positives samples mode")
        boolean(p[name]["decision"], True)
        integer(p[name]["samples"])
        if p[name]["positives"] is not None:
            integer(p[name]["positives"])
    boolean(row["protected_B_exact"])
    return dict(current_coordinates_exact=p["original_memory"] == p["restored_memory"],
                restart_read_exact=p["before"] == p["after"],
                A_after_B_coordinate_exact=p["restored_memory"][0] == p["after_b_memory"][0],
                A_after_B_read_exact=p["after"] == p["after_b"],
                B_through_revision_exact=row["protected_B_exact"])


def summarize(composition, trajectories, lineages):
    comp, paths = validate_decisions(composition, trajectories)
    expected = set(itertools.product(range(4), range(2), P.ARMS))
    require(type(lineages) is list and len(lineages) == len(expected), "lineage census")
    by_lineage, retention_rows = {}, []
    for row in lineages:
        fields(row, "world replicate arm costs persistence protected_B_exact final_snapshot permission checkpoint_bytes")
        integer(row["world"]); integer(row["replicate"])
        key = (row["world"], row["replicate"], row["arm"])
        require(key in expected and key not in by_lineage, "duplicate/foreign lineage")
        by_lineage[key] = row
        boolean(row["permission"])
        require(row["permission"] is row["final_snapshot"]["permission"], "permission drift")
        for name, value in row["costs"].items():
            if name == "worker_message_seconds":
                require(finite(value) >= 0, "negative worker duration")
            else:
                integer(value)
        retention_rows.append(dict(world=row["world"], replicate=row["replicate"], arm=row["arm"], **retention(row)))
    require(set(by_lineage) == expected, "missing lineage")
    measurements, per_lineage, strata, oracle_paths = {}, [], [], []
    for arm in P.ALL_ARMS:
        selected = [r for r in composition if r["arm"] == arm]
        selected_paths = [r for r in trajectories if r["arm"] == arm]
        def boundary_rows(boundary):
            return [r for r in selected if r["boundary"] == boundary]
        exposed = [r for r in selected if r["boundary"] != 0]
        complete = {}
        for boundary in (4, 13):
            successes = 0
            for world, replicate in itertools.product(range(4), range(2)):
                rows = [paths[world, replicate, arm, boundary, step] for step in range(4)]
                success = all(type(r["truth"]) is bool and r["action"] is r["truth"] for r in rows)
                successes += success
                oracle, state = [], replicate
                for step in range(4):
                    operation = P.operation_at(state, step)
                    action = P.truth(P.current(world, arm, boundary), operation)
                    oracle.append(dict(step=step, state=state, operation=operation, action=action))
                    state = int(action)
                oracle_paths.append(dict(world=world, replicate=replicate, arm=arm, boundary=boundary,
                    oracle=oracle, actual_complete_correct=success,
                    actual_actions_match_oracle=all(r["action"] is o["action"] for r, o in zip(rows, oracle))))
            complete[str(boundary)] = ratio(successes, 8)
        old = boundary_rows(4)
        rescored = ratio(sum(r["action"] is P.truth(P.current(r["world"], arm, 13), r["operation"]) for r in old), 32)
        measurements[arm] = dict(composition={str(b): accuracy(boundary_rows(b)) for b in P.BOUNDARIES},
            forced_composition={str(b): accuracy(boundary_rows(b), "forced_action") for b in P.BOUNDARIES},
            exposed=accuracy(exposed), old_answers_on_final_truth=rescored,
            trajectory_steps={str(b): accuracy([r for r in selected_paths if r["boundary"] == b]) for b in (4, 13)},
            forced_on_primary_reached_steps={str(b): accuracy([r for r in selected_paths if r["boundary"] == b], "forced_action") for b in (4, 13)},
            complete_paths=complete, composition_missing_fact_rows=sum(None in r["facts"] for r in selected),
            composition_abstentions=sum(r["action"] is None for r in selected),
            trajectory_stopped_tails=sum(r["state"] is None for r in selected_paths),
            exposed_grounded_correct=ratio(sum(None not in r["facts"] and r["action"] is r["truth"] for r in exposed), 64))
        for boundary, operation, order in itertools.product(P.BOUNDARIES, P.OPERATIONS, range(2)):
            rows = [r for r in selected if (r["boundary"], r["operation"], r["order"]) == (boundary, operation, order)]
            strata.append(dict(arm=arm, boundary=boundary, operation=operation, order=order, **accuracy(rows)))
        for world, replicate in itertools.product(range(4), range(2)):
            per_lineage.append(dict(world=world, replicate=replicate, arm=arm,
                composition={str(b): accuracy([comp[world, replicate, arm, b, op] for op in P.OPERATIONS]) for b in P.BOUNDARIES},
                trajectory_steps={str(b): accuracy([paths[world, replicate, arm, b, s] for s in range(4)]) for b in (4, 13)}))
    treatment = measurements["treatment"]
    comparisons = {arm: contrast(treatment["exposed"], measurements[arm]["exposed"]) for arm in P.ALL_ARMS if arm != "treatment"}
    acquisition = contrast(treatment["composition"]["4"], treatment["composition"]["0"])
    revision = contrast(treatment["composition"]["13"], treatment["old_answers_on_final_truth"])
    def at_least(c, threshold):
        return Fraction(c["numerator"], c["denominator"]) >= threshold
    predicates = dict(acquisition_gain=at_least(acquisition, Fraction(1, 8)),
        revision_gain=at_least(revision, Fraction(1, 4)),
        retention=all(all(value for key, value in r.items() if key not in {"world", "replicate", "arm"}) for r in retention_rows if r["arm"] == "treatment"),
        acquired_reliability=fraction(treatment["composition"]["4"]) >= Fraction(31, 32),
        final_reliability=fraction(treatment["composition"]["13"]) >= Fraction(31, 32),
        final_complete_paths=fraction(treatment["complete_paths"]["13"]) >= Fraction(7, 8))
    predicates.update({"causal_vs_" + arm: at_least(comparisons[arm], Fraction(1, 8)) for arm in ("reset", "no_learning", "scramble")})
    strong = {arm: at_least(comparisons[arm], Fraction(1, 8)) for arm in ("lookup", "recurrent", "attention")}
    model_advantage = at_least(comparisons["symbolic_bypass"], Fraction(1, 8))
    return dict(schema="rr02-findings-v1", credit=False,
        status="finite_compositional_memory_learning_observed" if all(predicates.values()) else "finite_compositional_memory_learning_not_demonstrated",
        scientific_lineages_executed=8, primary_predicates=predicates, acquisition_contrast=acquisition,
        unconditional_revision_contrast=revision, exposed_contrasts=comparisons,
        strong_memory_advantage_predicates=strong, strong_memory_advantage=all(strong.values()),
        transformer_performance_advantage=model_advantage, measurements=measurements,
        retention=retention_rows, per_lineage=per_lineage, strata=strata, oracle_paths=oracle_paths,
        twin_false_permissions=ratio(sum(r["permission"] for r in lineages if r["arm"] == "unchanged_world_twin"), 8),
        treatment_missed_permissions=ratio(sum(not r["permission"] for r in lineages if r["arm"] == "treatment"), 8),
        costs_by_arm={arm: {key: sum(r["costs"][key] for r in lineages if r["arm"] == arm)
                           for key in next(r for r in lineages if r["arm"] == arm)["costs"]} for arm in P.ARMS},
        symbolic_bypass_cost=dict(shared_treatment_reads_charged_once=True,
            Boolean_queries=sum(r["state"] is not None for r in trajectories if r["arm"] == "symbolic_bypass") + 96),
        limitations=["complete fixed census, no IID probability or unseen-logic generalization",
            "strict greedy primary; forced secondary follows primary states",
            "oracle privileged; symbolic/ordinary memory may tie or beat treatment",
            "sampled process bounds and endpoint frozen digests are cooperative observations",
            "no transformer weight learning, physical oscillator conformance, infinite learning or capability credit"])
