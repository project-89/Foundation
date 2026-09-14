"""Actual scoring/reference/generation paths; no truth or evaluator import."""
from experiments.lm_core.substrate_hybrid.sh06.adapter import FrozenTransformer
from . import protocol as P


class DiagnosticModel(FrozenTransformer):
    def __init__(self, directory):
        super().__init__(directory)
        self.counts = dict(full=0, reference=0, greedy=0)
        if type(self.tokenizer.eos_token_id) is not int:
            raise ValueError("single EOS ID required")

    def forward(self, ids, category):
        P.token_ids(ids)
        self.counts[category] += 1
        tokens = self.torch.tensor([ids], dtype=self.torch.long)
        return self.model(input_ids=tokens, use_cache=False).logits[0]

    def continuation(self, text, ids, suffix_text, expected_ids):
        suffix = self.tokenizer.encode(suffix_text, add_special_tokens=False)
        if suffix != expected_ids:
            raise ValueError("frozen suffix inventory mismatch")
        joint = self.tokenizer.encode(text + suffix_text, add_special_tokens=False)
        P.token_ids(joint)
        logits = self.forward(ids + suffix, "full")
        selected = logits[len(ids)-1:len(ids)+len(suffix)-1].log_softmax(-1)
        values = selected[self.torch.arange(len(suffix)), self.torch.tensor(suffix)]
        full_logps = values.tolist()
        total = float(values.sum())  # Keep the original float32 full-sequence sum.
        references = []
        for position, token in enumerate(suffix):
            last = self.forward(ids + suffix[:position], "reference")[-1]
            references.append(float(last[token] - self.torch.logsumexp(last, dim=0)))
        return dict(text=suffix_text, ids=suffix, joint_ids=joint,
                    full_logps=full_logps, reference_logps=references,
                    total=total, mean=total / len(suffix))

    def greedy(self, ids):
        generated, top = [], []
        stop = "limit"
        for step in range(8):
            logits = self.forward(ids + generated, "greedy")[-1]
            if step == 0:
                normalizer = self.torch.logsumexp(logits, dim=0)
                top = [dict(id=int(token), logp=float(logits[token] - normalizer),
                            text=self.tokenizer.decode([int(token)], skip_special_tokens=False))
                       for token in self.torch.topk(logits, 5).indices]
            token = int(self.torch.argmax(logits))
            generated.append(token)
            if token == self.tokenizer.eos_token_id:
                stop = "eos"
                break
        text = self.tokenizer.decode(generated, skip_special_tokens=False)
        return dict(ids=generated, text=text, action=P.parse_answer(text), stop=stop, first_top5=top)

    def inspect(self, context):
        before = dict(self.counts)
        text, ids = P.prepare(self.tokenizer, context)
        scores = []
        with self.torch.inference_mode():
            for name, suffix_texts in P.ENCODINGS.items():
                suffixes = [self.continuation(text, ids, suffix, expected)
                            for suffix, expected in zip(suffix_texts, P.SUFFIX_IDS[name], strict=True)]
                scores.append(dict(encoding=name, suffixes=suffixes,
                                   margin_total=suffixes[1]["total"] - suffixes[0]["total"],
                                   margin_mean=suffixes[1]["mean"] - suffixes[0]["mean"],
                                   action_total=suffixes[1]["total"] > suffixes[0]["total"],
                                   action_mean=suffixes[1]["mean"] > suffixes[0]["mean"]))
            generation = self.greedy(ids)
        return dict(context=context, prompt=text, prompt_ids=ids, scores=scores, generation=generation,
                    forward_counts={key: self.counts[key] - before[key] for key in self.counts})
