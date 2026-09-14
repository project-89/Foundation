"""One within-run same-input memory replay; saved model records, no inference."""
import json

from experiments.lm_core.substrate_hybrid.sh06 import wire
from experiments.lm_core.substrate_hybrid.rr02_qwen_qualification_v1 import evaluator as E, protocol as Q
from . import protocol as P, metrics, model_records
from .experiment import Experiment
from .memory import Memory


def exact(left, right, reason):
    metrics.require(wire.stable(left) == wire.stable(right), reason)


def load_lines(path):
    records = []
    with path.open("rb") as stream:
        for line in stream:
            # Large enough for bounded saved metadata; innovations are hashes.
            value = wire.decode(line, 2 * 1024**2)
            exact(wire.stable(value).decode(), line.decode(), "noncanonical saved JSONL")
            records.append(value)
    return records


def closed_worker(record, maximum):
    metrics.require(record["closed"] is True and type(record["exit_code"]) is int
                    and record["exit_code"] == 0, "worker not cleanly closed")
    metrics.integer(record["pid"], 1)
    metrics.integer(record["requests"])
    metrics.require(metrics.integer(record["peak_observed_rss_bytes"]) <= maximum, "worker RSS budget")
    q = record["quiescence"]
    model_records.fields(q, "pgid leader_returncode empty_censuses separation_seconds term_sent kill_sent invariant")
    metrics.require(type(q["pgid"]) is int and q["pgid"] == record["pid"] and
        type(q["leader_returncode"]) is int and q["leader_returncode"] == 0 and
        metrics.integer(q["empty_censuses"]) >= 2 and model_records.finite(q["separation_seconds"]) >= .1 and
        q["term_sent"] is False and q["kill_sent"] is False and
        q["invariant"] == "reaped leader plus two separated complete empty group censuses", "uncertified group quiescence")
    model_records.fields(record["stream_bytes"], "stdout stderr")
    metrics.require(all(metrics.integer(n) <= 16 * 1024**2 for n in record["stream_bytes"].values()), "worker stream budget")


class Replay:
    def __init__(self, records, check_budget):
        self.records, self.check_budget = records, check_budget
        self.positions = {name: 0 for name in records}
        self.memories, self.active, self.requests = {}, {}, {}
        self.finished, self.last_pid = [], {}
        self.serial = self.model_serial = 0

    def peek(self, name):
        self.check_budget()
        position = self.positions[name]
        metrics.require(position < len(self.records[name]), "missing saved " + name)
        return self.records[name][position]

    def append(self, name, value):
        exact(value, self.peek(name), "deterministic saved " + name + " replay mismatch")
        self.positions[name] += 1

    def start(self, arm, checkpoint=None):
        metrics.require(arm not in self.memories, "duplicate replay start")
        event = self.peek("events")
        exact(event["request"], dict(kind="start", checkpoint=checkpoint), "restart input drift")
        memory = Memory(arm, None if checkpoint is None else bytes.fromhex(checkpoint))
        response = event["response"]
        model_records.fields(response, "kind snapshot pid segment")
        self.serial += 1
        exact(dict(kind=response["kind"], snapshot=response["snapshot"], segment=response["segment"]),
              dict(kind="ready", snapshot=memory.snapshot(), segment=self.serial), "restored/current memory drift")
        metrics.integer(response["pid"], 1)
        metrics.require(response["pid"] not in {v["pid"] for v in self.active.values()}, "simultaneous worker PID alias")
        if checkpoint is not None:
            metrics.require(response["pid"] != self.last_pid[arm], "restart did not use a fresh process")
        self.memories[arm], self.active[arm], self.requests[arm] = memory, response, 0
        return response

    def memory(self, arm, message):
        event = self.peek("events")
        metrics.require(event["arm"] == arm, "memory response attribution")
        actual = self.memories[arm].message(message)
        saved = event["response"]
        seconds = model_records.finite(saved["seconds"])
        metrics.require(seconds >= 0, "negative memory duration")
        exact(dict(actual, seconds=seconds), saved, "raw memory transition/readout replay drift")
        self.requests[arm] += 1
        return saved

    def finish_memory(self, arm):
        event = self.peek("events")
        exact(event["request"], dict(kind="finish"), "closure event missing")
        metrics.require(self.memories[arm].terminal, "nonterminal learner retired")
        record = event["response"]
        closed_worker(record, 256 * 1024**2)
        active = self.active[arm]
        metrics.require(record["arm"] == arm and record["segment"] == active["segment"] and
            record["pid"] == active["pid"] and record["requests"] == self.requests[arm], "worker attribution/count drift")
        self.finished.append(record)
        self.last_pid[arm] = record["pid"]
        del self.memories[arm], self.active[arm], self.requests[arm]
        return record

    def model(self, context):
        saved = self.peek("models")
        row = saved["row"]
        model_records.validate_row(row, context)
        self.model_serial += 1
        metrics.require(type(saved["model_id"]) is int and saved["model_id"] == self.model_serial and
            type(saved["call"]) is int and saved["call"] == 74 + self.model_serial and
            saved["kind"] == "inference", "actual scientific call count")
        metrics.require(model_records.finite(saved["seconds"]) >= 0, "negative model duration")
        return {key: saved[key] for key in ("kind", "row", "call", "seconds")}


def validate(directory, account, *, domain, check_budget):
    names = ("inputs", "events", "readouts", "models", "composition", "trajectories", "lineages")
    records = {name: load_lines(directory / (name + ".jsonl")) for name in names}
    plants = load_lines(directory / "instrument_calls.jsonl")
    metrics.require(len(plants) == 74, "instrument call census")
    for call, (saved, context) in enumerate(zip(plants, Q.contexts(), strict=True), 1):
        model_records.fields(saved, "kind row call seconds")
        metrics.require(saved["kind"] == "inference" and type(saved["call"]) is int and saved["call"] == call
                        and model_records.finite(saved["seconds"]) >= 0, "instrument actual call identity")
        model_records.validate_row(saved["row"], context, enforce_reference=False)
    instrument = json.loads((directory / "instrument.json").read_text())
    exact(instrument, E.summarize([row["row"] for row in plants]), "instrument gate recomputation")
    all_models = plants + records["models"]
    metrics.require(len(all_models) <= P.MAX_CONTEXTS, "model context ceiling")
    model_records.counts(account["model_forwards"])
    forwards = {key: sum(row["row"]["forward_counts"][key] for row in all_models) for key in ("full", "reference", "greedy")}
    exact(account["model_forwards"], forwards, "total actual forward count")
    metrics.require(sum(forwards.values()) <= P.MAX_FORWARDS and type(account["model_calls"]) is int
                    and account["model_calls"] == len(all_models), "context/forward budget")
    exact(account["model_seconds"], sum(row["seconds"] for row in all_models), "model time accounting")
    metrics.require(account["parameters_before"] == account["parameters_after"] ==
        "01efc526bb3e473631f2273e6e9173c8c145192a3d771c761009729a9e67fb8e", "frozen parameter digest")
    closed_worker(account["model_worker"], 32 * 1024**3)
    metrics.require(account["model_worker"]["requests"] == len(all_models) + 1 and
        metrics.integer(account["peak_observed_total_rss"]) <= 32 * 1024**3, "actual request/RSS accounting")
    if instrument["status"] != "instrument_ready":
        metrics.require(not any(records.values()) and account["memory_workers"] == [], "scientific work after failed instrument")
        return dict(schema="rr02-findings-v1", credit=False, status="vehicle_infeasible",
                    scientific_lineages_executed=0, reason="fixed74-context instrument failed; no scientific scoring")
    findings = metrics.summarize(records["composition"], records["trajectories"], records["lineages"])
    replay = Replay(records, check_budget)
    Experiment(replay, replay.append, domain=domain).all_lineages()
    metrics.require(not replay.memories and replay.serial == 160, "worker/restart census")
    exact(replay.finished, account["memory_workers"], "actual memory segment accounting")
    exact(replay.positions, {name: len(rows) for name, rows in records.items()}, "extra unconsumed saved rows")
    findings["same_input_replay"] = dict(executed_once=True, new_model_inferences=0, rows=replay.positions,
        process_segments=160, limitation="same mechanism/coordinator implementation; independent finite ruler, not independent scientific replication")
    findings["read_abstentions"] = {arm: dict(abstentions=sum(r["response"]["readout"]["decision"] is None for r in records["readouts"] if r["arm"] == arm),
        denominator=sum(r["arm"] == arm for r in records["readouts"])) for arm in P.ARMS}
    return findings
