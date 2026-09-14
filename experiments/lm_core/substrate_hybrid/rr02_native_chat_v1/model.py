"""Frozen-model composition port. No evaluator or learned-state access."""
from experiments.lm_core.substrate_hybrid.sh06.adapter import FrozenTransformer
from .protocol import SUFFIXES, prepare


class Composer(FrozenTransformer):
    def compose(self, query):
        text, ids = prepare(self.tokenizer, query)
        scores, suffixes = [], []
        # Identical arithmetic and suffixes to the failed plain-prompt instrument.
        # The only inference input change is the verified native chat wrapper.
        with self.torch.inference_mode():
            for action in SUFFIXES:
                suffix = self.tokenizer.encode(action, add_special_tokens=False)
                if not ids or not suffix or len(ids) + len(suffix) > 256:
                    raise ValueError("empty or oversized tokenization")
                tokens = self.torch.tensor([ids + suffix], dtype=self.torch.long)
                logits = self.model(input_ids=tokens, use_cache=False).logits[0]
                selected = logits[len(ids)-1:len(ids)+len(suffix)-1].log_softmax(-1)
                score = selected[self.torch.arange(len(suffix)), self.torch.tensor(suffix)].sum()
                if not self.torch.isfinite(score):
                    raise ValueError("nonfinite model score")
                scores.append(float(score))
                suffixes.append(suffix)
        return {"query": query, "prompt": text, "prompt_ids": ids,
                "suffix_ids": suffixes, "scores": scores, "action": scores[1] > scores[0]}
