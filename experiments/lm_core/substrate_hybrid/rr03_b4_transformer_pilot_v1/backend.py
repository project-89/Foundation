"""Bounded frozen-model transport. Model closes before any memory execution."""
import math
from pathlib import Path

from experiments.lm_core.substrate_hybrid.rr02_hybrid_learning_v1.backend import Worker
from experiments.lm_core.substrate_hybrid.rr03_b2_semantic_memory_v1 import schema as S
from . import protocol as P

PARAMETERS = "01efc526bb3e473631f2273e6e9173c8c145192a3d771c761009729a9e67fb8e"
MODEL_ID = "Qwen/Qwen3-4B-Instruct-2507"
REVISION = "cdbee75f17c01a7cc42f958dc650907174af0554"
SOURCE = "experiments/lm_core/substrate_hybrid/rr03_b4_transformer_pilot_v1/model_worker.py"


def seconds(value):
    if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
        raise ValueError("finite nonnegative elapsed time")
    return value


def validate_row(row, context):
    S.fields(row, ("context", "prompt", "prompt_ids", "generated_ids", "text", "answer_text",
                   "parsed", "rejection", "stop", "forwards"))
    prompt = "".join("<|im_start|>" + m["role"] + "\n" + m["content"] + "<|im_end|>\n"
                     for m in P.messages(context)) + "<|im_start|>assistant\n"
    if row["context"] != context or row["prompt"] != prompt:
        raise ValueError("model input identity")
    for key in ("prompt_ids", "generated_ids"):
        if (type(row[key]) is not list or not row[key]
                or any(type(x) is not int or not 0 <= x < 2**31 for x in row[key])):
            raise ValueError("token inventory")
    generated = row["generated_ids"]
    if (len(generated) > P.MAX_NEW_TOKENS
            or len(row["prompt_ids"]) + P.MAX_NEW_TOKENS > P.MAX_TOTAL_TOKENS
            or type(row["forwards"]) is not int or row["forwards"] != len(generated)
            or row["stop"] not in ("eos", "limit")
            or P.EOS in generated[:-1]
            or (row["stop"] == "eos") != (generated[-1] == P.EOS)
            or (row["stop"] == "limit" and len(generated) != P.MAX_NEW_TOKENS)):
        raise ValueError("generation stop/count mismatch")
    for key in ("text", "answer_text"):
        if type(row[key]) is not str or len(row[key].encode()) > 8192:
            raise ValueError("bounded generated text")
    parsed, rejection = None, None
    if row["stop"] != "eos":
        rejection = "generation_limit"
    else:
        try:
            parsed = P.parse_answer(row["answer_text"], context["now"],
                                    S.Schema.from_wire(context["schema"]))
        except (ValueError, TypeError, KeyError) as error:
            rejection = type(error).__name__ + ": " + str(error)
    if row["parsed"] != parsed or row["rejection"] != rejection:
        raise ValueError("parsed operation/rejection drift")


class ModelBackend:
    def __init__(self, root, scratch, budget, python, directory, emit_raw):
        self.calls = 0
        self.forwards = 0
        self.elapsed = 0.0
        self.emit_raw = emit_raw
        self.worker = Worker([str(python), "-I", "-B", str(Path(root) / SOURCE),
                              "--model-dir", str(directory)], budget=budget, cwd=root,
                             rss_limit=31 * 1024**3, stderr_path=Path(scratch) / "model.stderr",
                             message_seconds=900)
        self.emit_raw({"stage": "ready", "reply": self.worker.ready})
        if self.worker.ready != {"kind": "ready", "parameters": PARAMETERS,
                                 "model_id": MODEL_ID, "revision": REVISION}:
            raise ValueError("qualified model identity")

    def infer(self, context):
        if self.calls >= P.MODEL_CALLS:
            raise ValueError("fixed model census exhausted")
        reply = self.worker.exchange({"kind": "infer", "context": context})
        self.emit_raw({"stage": "inference", "expected_call": self.calls + 1,
                       "context": context, "reply": reply})
        S.fields(reply, ("kind", "row", "call", "seconds"))
        if (reply["kind"] != "inference" or type(reply["call"]) is not int
                or reply["call"] != self.calls + 1):
            raise ValueError("model call identity")
        validate_row(reply["row"], context)
        self.elapsed += seconds(reply["seconds"])
        self.calls += 1
        self.forwards += reply["row"]["forwards"]
        return reply

    def close(self):
        reply = self.worker.exchange({"kind": "close"})
        self.emit_raw({"stage": "close", "reply": reply})
        if reply != {"kind": "closed", "parameters": PARAMETERS, "calls": self.calls,
                     "forwards": {"full": 0, "reference": 0, "greedy": self.forwards}}:
            raise ValueError("frozen model terminal identity/count")
        self.worker.finish()
        return {"parameters_before": PARAMETERS, "parameters_after": reply["parameters"],
                "calls": self.calls, "forwards": self.forwards, "seconds": self.elapsed,
                "worker": self.worker.accounting()}
