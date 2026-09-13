"""Frozen-model composition port. No evaluator or learned-state access."""
from experiments.lm_core.substrate_hybrid.sh06.adapter import FrozenTransformer
from .protocol import SUFFIXES, prompt


class Composer(FrozenTransformer):
    def compose(self, query):
        text = prompt(query)
        ids = self.tokenizer.encode(text, add_special_tokens=False)
        scores, suffixes = [], []
        # Same full-continuation likelihood arithmetic as the inherited adapter;
        # only the frozen public composition prompt and TRUE/FALSE suffixes differ.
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
