"""Exact local frozen Qwen model, with independent scoring and strict generation."""
import hashlib
import importlib.metadata
import json
from pathlib import Path

from experiments.lm_core.substrate_hybrid.sh06.adapter import FrozenTransformer, verify_files
from . import protocol as P


class Model(FrozenTransformer):
    def __init__(self, directory):
        self.lock = json.loads(Path(__file__).with_name("model_lock.json").read_text())
        verify_files(directory, self.lock)
        for name, expected in self.lock["runtime"].items():
            if importlib.metadata.version(name) != expected:
                raise ValueError("runtime package drift: " + name)
        import torch
        from transformers import AutoTokenizer, AutoModelForCausalLM
        self.torch = torch
        torch.set_num_threads(4)
        torch.use_deterministic_algorithms(True)
        self.tokenizer = AutoTokenizer.from_pretrained(str(directory), local_files_only=True, trust_remote_code=False)
        self.model = AutoModelForCausalLM.from_pretrained(str(directory), local_files_only=True,
            trust_remote_code=False, use_safetensors=True, dtype=torch.float32, attn_implementation="eager")
        self.model.to("cpu").eval().requires_grad_(False)
        self.model.config.use_cache = False
        self.counts = dict(full=0, reference=0, greedy=0)
        self.before = self.parameter_digest()

    def parameter_digest(self):
        digest = hashlib.sha256()
        for name, value in sorted(self.model.state_dict().items()):
            if value.device.type != "cpu" or not value.is_contiguous():
                raise ValueError("frozen state must be contiguous CPU tensors")
            digest.update(name.encode() + b"\0")
            digest.update(str((value.dtype, tuple(value.shape))).encode() + b"\0")
            # A byte view and bounded slices, never a whole-model/tensor copy.
            data = memoryview(value.detach().numpy()).cast("B")
            for offset in range(0, len(data), 1024 * 1024):
                digest.update(data[offset:offset + 1024 * 1024])
        return digest.hexdigest()

    def forward(self, ids, category):
        P.token_ids(ids)
        self.counts[category] += 1
        return self.model(input_ids=self.torch.tensor([ids], dtype=self.torch.long), use_cache=False).logits[0]

    def inspect(self, context):
        before = dict(self.counts)
        text, ids = P.prepare(self.tokenizer, context, self.lock["chat_template"])
        suffix_ids = [self.tokenizer.encode(s, add_special_tokens=False) for s in P.SUFFIXES]
        joint = [self.tokenizer.encode(text + s, add_special_tokens=False) for s in P.SUFFIXES]
        if suffix_ids != list(P.SUFFIX_IDS) or joint != [ids + s for s in suffix_ids]:
            raise ValueError("single-token answer/joint encoding drift")
        with self.torch.inference_mode():
            scores = [float(self.forward(ids + suffix, "full")[-2].log_softmax(-1)[suffix[0]]) for suffix in suffix_ids]
            last = self.forward(ids, "reference")[-1]
            normalizer = self.torch.logsumexp(last, dim=0)
            reference = [float(last[s[0]] - normalizer) for s in suffix_ids]
            generated, top = [], []
            stop = "limit"
            for step in range(8):
                logits = self.forward(ids + generated, "greedy")[-1]
                if step == 0:
                    norm = self.torch.logsumexp(logits, dim=0)
                    top = [dict(id=int(t), logp=float(logits[t] - norm), text=self.tokenizer.decode([int(t)], skip_special_tokens=False))
                           for t in self.torch.topk(logits, 5).indices]
                token = int(self.torch.argmax(logits))
                generated.append(token)
                if token == P.EOS:
                    stop = "eos"
                    break
            raw_text = self.tokenizer.decode(generated, skip_special_tokens=False)
            answer_text = self.tokenizer.decode(generated[:-1] if stop == "eos" else generated, skip_special_tokens=False)
        generation = dict(ids=generated, text=raw_text, answer_text=answer_text,
                          action=P.parse_answer(answer_text), stop=stop, first_top5=top)
        return dict(context=context, prompt=text, prompt_ids=ids, suffix_ids=suffix_ids, joint_ids=joint,
                    scores=scores, reference=reference, margin=scores[1] - scores[0], action=scores[1] > scores[0],
                    generation=generation, forward_counts={k: self.counts[k] - before[k] for k in before})
