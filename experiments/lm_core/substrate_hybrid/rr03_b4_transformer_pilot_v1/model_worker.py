"""Frozen semantic generation only; no corpus, learner, gold or result lookup."""
import argparse
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from experiments.lm_core.substrate_hybrid.sh06 import wire
from experiments.lm_core.substrate_hybrid.rr02_qwen_qualification_v1.model import Model as QualifiedModel
from experiments.lm_core.substrate_hybrid.rr03_b4_transformer_pilot_v1 import protocol as P
from experiments.lm_core.substrate_hybrid.rr03_b2_semantic_memory_v1 import schema as S


class SemanticModel(QualifiedModel):
    def inspect(self, context):
        prompt, ids = P.prepare(self.tokenizer, context, self.lock["chat_template"])
        generated = []
        stop = "limit"
        # The qualified superclass loader/digest is retained; its old binary
        # forced-answer scoring and 256-token forward interface are not used.
        with self.torch.inference_mode():
            for _ in range(P.MAX_NEW_TOKENS):
                current = ids + generated
                if len(current) >= P.MAX_TOTAL_TOKENS:
                    raise ValueError("total token boundary")
                output = self.model(input_ids=self.torch.tensor([current], dtype=self.torch.long),
                                    use_cache=False)
                logits = output.logits[0, -1]
                if not bool(self.torch.isfinite(logits).all()):
                    raise ValueError("nonfinite generation logits")
                token = int(self.torch.argmax(logits))
                self.counts["greedy"] += 1
                generated.append(token)
                del output, logits
                if token == P.EOS:
                    stop = "eos"
                    break
        text = self.tokenizer.decode(generated, skip_special_tokens=False)
        answer = self.tokenizer.decode(generated[:-1] if stop == "eos" else generated,
                                       skip_special_tokens=False)
        parsed, rejection = None, None
        if stop != "eos":
            rejection = "generation_limit"
        else:
            try:
                parsed = P.parse_answer(answer, context["now"], S.Schema.from_wire(context["schema"]))
            except (ValueError, TypeError, KeyError) as error:
                rejection = type(error).__name__ + ": " + str(error)
        return {"context": context, "prompt": prompt, "prompt_ids": ids,
                "generated_ids": generated, "text": text, "answer_text": answer,
                "parsed": parsed, "rejection": rejection, "stop": stop,
                "forwards": len(generated)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-dir", required=True)
    args = parser.parse_args()
    model = SemanticModel(Path(args.model_dir))
    calls = 0
    wire.send(sys.stdout.buffer, {"kind": "ready", "parameters": model.before,
        "model_id": model.lock["model_id"], "revision": model.lock["revision"]})
    while True:
        message = wire.receive(sys.stdin.buffer, 65536)
        if message.get("kind") == "close":
            wire.fields(message, {"kind"})
            model.assert_frozen()
            wire.send(sys.stdout.buffer, {"kind": "closed", "parameters": model.before,
                                        "calls": calls, "forwards": model.counts})
            return
        wire.fields(message, {"kind", "context"})
        if message["kind"] != "infer" or calls >= P.MODEL_CALLS:
            raise ValueError("model operation/call ceiling")
        started = time.monotonic()
        row = model.inspect(message["context"])
        calls += 1
        wire.send(sys.stdout.buffer, {"kind": "inference", "row": row, "call": calls,
                                    "seconds": time.monotonic() - started})


if __name__ == "__main__":
    main()
