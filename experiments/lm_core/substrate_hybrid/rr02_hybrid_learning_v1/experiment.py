"""Frozen coordinator: holds evaluator truth; workers receive closed ports only."""
from experiments.lm_core.substrate_hybrid.reliable_readout_v1 import mechanism as M
from . import protocol as P, model_records


class Experiment:
    def __init__(self, engine, append, *, domain):
        if domain not in {P.DOMAIN, P.FIXTURE_DOMAIN}:
            raise ValueError("domain not frozen")
        self.engine, self.append, self.domain = engine, append, domain
        self.read_serial = self.model_serial = 0

    def all_lineages(self):
        for world in range(4):
            for replicate in range(2):
                self.lineage(world, replicate)
                print(f"RR02 complete lineage {2 * world + replicate + 1}/8", flush=True)

    def lineage(self, world, replicate):
        prefix = dict(world=world, replicate=replicate)
        tapes, bindings = {}, {}
        for purpose, count, size in (("training", 11, M.R.TRAIN_BYTES), ("facts", 2, M.TAPE_BYTES),
                ("persistence", 1, M.TAPE_BYTES), ("detection", 1, M.TAPE_BYTES),
                ("path", 8, M.TAPE_BYTES), ("scramble", 1, 1)):
            for ordinal in range(count):
                key = (purpose, ordinal)
                tapes[key], bindings[key] = P.tape(world, replicate, purpose, ordinal, size, domain=self.domain)
                self.append("inputs", dict(prefix, purpose=purpose, ordinal=ordinal, **bindings[key]))
        byte = tapes["scramble", 0][0]
        surrogate = (bool(byte & 1), bool(byte & 2))
        states, retired, persisted, protected = {}, {}, {}, {}
        durations = {arm: 0.0 for arm in P.ARMS}

        def event(arm, operation, *, binding=None, **message):
            request = dict(kind=operation, **message)
            public = dict(request)
            if binding is not None:
                request["words"] = tapes[binding].hex()
                public["words_binding"] = bindings[binding]
            response = self.engine.memory(arm, request)
            durations[arm] += response["seconds"]
            states[arm] = response["snapshot"]
            self.append("events", dict(prefix, arm=arm, request=public, response=response))
            return response

        def start(arm, checkpoint=None):
            value = self.engine.start(arm, checkpoint)
            states[arm] = value["snapshot"]
            self.append("events", dict(prefix, arm=arm, request=dict(kind="start", checkpoint=checkpoint), response=value))
            return value

        def finish(arm):
            value = self.engine.finish_memory(arm)
            self.append("events", dict(prefix, arm=arm, request=dict(kind="finish"), response=value))

        def observed(arm, cell, changed):
            facts = surrogate if arm == "scramble" else P.WORLDS[world]
            return not facts[0] if changed and cell == 0 and arm != "unchanged_world_twin" else facts[cell]

        def pair(arm, boundary, purpose, step=0):
            facts, reads = [], []
            for cell in range(2):
                ordinal = cell if purpose == "facts" else 2 * step + cell
                value = event(arm, "read", sample=P.CENTERS[cell] + P.OFFSETS[replicate], binding=(purpose, ordinal))
                self.read_serial += 1
                raw = dict(prefix, read_id=self.read_serial, arm=arm, boundary=boundary,
                           purpose=purpose, step=step, cell=cell, response=value)
                self.append("readouts", raw)
                reads.append(self.read_serial)
                facts.append(value["readout"]["decision"])
            if arm == "oracle_facts":
                facts = list(P.current(world, arm, boundary))
            return facts, reads

        def decision(arm, boundary, facts, reads, operation, *, state=None, step=None):
            actual_truth = P.truth(P.current(world, arm, boundary), operation)
            model_id = None
            if arm == "symbolic_bypass":
                action = forced = P.symbolic(facts, operation)
            else:
                model = self.engine.model(P.query(facts, operation, replicate))
                self.model_serial += 1
                model_id = self.model_serial
                self.append("models", dict(prefix, model_id=model_id, arm=arm, boundary=boundary,
                    operation=operation, step=step, state=state, **model))
                action, forced = model_records.primary(model["row"]), model["row"]["action"]
            row = dict(prefix, arm=arm, boundary=boundary, operation=operation, order=replicate,
                facts=facts, read_ids=reads, model_id=model_id, action=action, forced_action=forced,
                truth=actual_truth, state=state, step=step)
            self.append("composition" if step is None else "trajectories", row)
            return action

        def evaluate(boundary):
            for arm in P.ARMS:
                facts, reads = pair(arm, boundary, "facts")
                for operation in P.OPERATIONS:
                    decision(arm, boundary, facts, reads, operation)
                    if arm == "treatment":
                        decision("symbolic_bypass", boundary, facts, reads, operation)
            if boundary == 0:
                return
            for arm in P.ARMS:
                # Immutable per-step facts, no feedback; shared bypass uses these
                # even if the model's different reached path terminates early.
                steps = [pair(arm, boundary, "path", step) for step in range(4)]
                for path_arm in ((arm, "symbolic_bypass") if arm == "treatment" else (arm,)):
                    state = replicate
                    for step, (facts, reads) in enumerate(steps):
                        if state is None:
                            self.append("trajectories", dict(prefix, arm=path_arm, boundary=boundary,
                                operation=None, order=replicate, facts=facts, read_ids=reads, model_id=None,
                                action=None, forced_action=None, truth=None, state=None, step=step))
                            continue
                        action = decision(path_arm, boundary, facts, reads, P.operation_at(state, step), state=state, step=step)
                        state = None if action is None else int(action)

        for arm in P.ARMS:
            start(arm)
        evaluate(0)
        for ordinal, cell in enumerate((0, 0, 1)):
            for arm in P.ARMS:
                event(arm, "acquire", sample=P.CENTERS[cell], observed=observed(arm, cell, False), binding=("training", ordinal))
            if ordinal == 1:
                for arm in P.ARMS:
                    before = event(arm, "read", sample=P.CENTERS[0] + P.OFFSETS[replicate], binding=("persistence", 0))
                    checkpoint = event(arm, "checkpoint")
                    retired[arm] = checkpoint["snapshot"]
                    finish(arm)
                    restored = start(arm, checkpoint["checkpoint"])
                    after = event(arm, "read", sample=P.CENTERS[0] + P.OFFSETS[replicate], binding=("persistence", 0))
                    persisted[arm] = dict(checkpoint=checkpoint["checkpoint"], before=before["readout"],
                        after=after["readout"], original_memory=retired[arm]["memory"], restored_memory=restored["snapshot"]["memory"])
        for arm in P.ARMS:
            after_b = event(arm, "read", sample=P.CENTERS[0] + P.OFFSETS[replicate], binding=("persistence", 0))
            persisted[arm]["after_b"] = after_b["readout"]
            persisted[arm]["after_b_memory"] = after_b["snapshot"]["memory"]
            protected[arm] = states[arm]["memory"][1]
        evaluate(4)
        retained = {arm: True for arm in P.ARMS}
        for arm in P.ARMS:
            event(arm, "query", sample=P.CENTERS[0], binding=("detection", 0))
            event(arm, "observe", observed=observed(arm, 0, True))
            retained[arm] &= states[arm]["memory"][1] == protected[arm]
        for ordinal in range(3, 11):
            for arm in P.ARMS:
                event(arm, "advance", binding=("training", ordinal))
                retained[arm] &= states[arm]["memory"][1] == protected[arm]
        evaluate(13)
        for arm in P.ARMS:
            event(arm, "close")
            final = states[arm]
            costs = {key: retired[arm][key] + final[key] for key in
                     ("observations", "proposals", "admitted", "changes", "endpoint_samples", "saturations")}
            costs["training_endpoint_samples"] = 2 * M.R.TRIALS * costs["proposals"]
            costs["worker_message_seconds"] = durations[arm]
            if arm == "attention":
                costs.update({key: retired[arm][key] + final[key] for key in ("attention_calls", "dot_products")})
            self.append("lineages", dict(prefix, arm=arm, costs=costs, persistence=persisted[arm],
                protected_B_exact=retained[arm], final_snapshot=final, permission=final["permission"],
                checkpoint_bytes=len(bytes.fromhex(persisted[arm]["checkpoint"]))))
            finish(arm)
