"""Local-only frozen-transformer scoring adapter; no automatic download/run.

First integration candidate is an explicit memory-message port. It is NOT an
internal hidden-layer oscillator injection or evidence that a transformer helps.
The memory-bypassed and transformer-bypassed controls remain essential.
"""
import hashlib
import importlib.metadata
import json
from pathlib import Path

LOCK_PATH = Path(__file__).with_name("model_lock.json")
ACTION_TEXT = (" LEFT", " RIGHT")


def prompt(cue_name, prediction):
    if cue_name not in ("amber", "violet"):
        raise ValueError("undeclared public cue")
    if prediction is not None and type(prediction) is not bool:
        raise ValueError("invalid memory prediction")
    memory_text = "unavailable" if prediction is None else ACTION_TEXT[int(prediction)].strip()
    return (f"At the {cue_name} junction, choose LEFT or RIGHT.\n"
            f"The external memory suggests: {memory_text}.\n"
            "Use the memory suggestion if available. Answer with one direction.\n"
            "Answer:")


def verify_files(directory, lock):
    directory = Path(directory)
    if directory.is_symlink() or not directory.is_dir():
        raise ValueError("model directory must be a real local directory")
    if {p.name for p in directory.iterdir()} != set(lock["files"]):
        raise ValueError("model directory differs from the closed file inventory")
    for name, record in lock["files"].items():
        path = directory / name
        if path.is_symlink() or not path.is_file() or path.stat().st_size != record["size"]:
            raise ValueError(f"invalid model file: {name}")
        digest = hashlib.sha256() if "sha256" in record else hashlib.sha1()
        if "sha256" not in record:
            digest.update(f'blob {record["size"]}\0'.encode())
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        if digest.hexdigest() != record.get("sha256", record.get("git_blob_sha1")):
            raise ValueError(f"model hash mismatch: {name}")


class FrozenTransformer:
    def __init__(self, directory):
        self.lock = json.loads(LOCK_PATH.read_text())
        verify_files(directory, self.lock)
        for name in ("torch", "transformers", "safetensors"):
            if importlib.metadata.version(name) != self.lock["runtime"][name]:
                raise ValueError(f"runtime version differs: {name}")
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer
        self.torch = torch
        torch.set_num_threads(1)
        torch.use_deterministic_algorithms(True)
        self.tokenizer = AutoTokenizer.from_pretrained(
            str(directory), local_files_only=True, trust_remote_code=False)
        self.model = AutoModelForCausalLM.from_pretrained(
            str(directory), local_files_only=True, trust_remote_code=False,
            use_safetensors=True, dtype=torch.float32, attn_implementation="eager")
        self.model.to("cpu").eval().requires_grad_(False)
        self.model.config.use_cache = False
        self.before = self.parameter_digest()

    def parameter_digest(self):
        digest = hashlib.sha256()
        for name, value in sorted(self.model.state_dict().items()):
            digest.update(name.encode() + b"\0")
            digest.update(str((value.dtype, tuple(value.shape))).encode() + b"\0")
            digest.update(value.detach().cpu().contiguous().numpy().tobytes())
        return digest.hexdigest()

    def assert_frozen(self):
        if self.model.training or any(p.requires_grad for p in self.model.parameters()):
            raise RuntimeError("transformer entered training mode")
        if self.parameter_digest() != self.before:
            raise RuntimeError("transformer parameters or buffers changed")

    def decide(self, cue_name, prediction):
        """Two full continuation likelihoods; no learned readout or KV retention.

        Tokenization is deliberately concatenation of independently encoded
        prompt and action. It does not assume the actions are single tokens.
        No truth, task index, episode id, training history or target map is input.
        """
        self.assert_frozen()
        scores = self._scores(cue_name, prediction)
        self.assert_frozen()
        # Fixed tie rule, neither answer-dependent tuning nor output patching.
        return scores[1] > scores[0], scores

    def decide_batch(self, queries):
        """Sequential real inference, with frozen-state checks around one batch.

        This amortizes parameter hashing only. Every item still executes both
        original full continuations; no prompt, score or KV cache is retained.
        No padded/batched tensor arithmetic changes the original score rule.
        """
        if type(queries) is not list or not 1 <= len(queries) <= 64:
            raise ValueError("invalid query batch")
        for query in queries:
            if type(query) is not dict or set(query) != {"cue", "prediction"}:
                raise ValueError("noncanonical model query")
            prompt(query["cue"], query["prediction"])
        self.assert_frozen()
        results = []
        for query in queries:
            scores = self._scores(query["cue"], query["prediction"])
            results.append({"action": scores[1] > scores[0], "scores": list(scores)})
        self.assert_frozen()
        return results

    def _scores(self, cue_name, prediction):
        text = prompt(cue_name, prediction)
        ids = self.tokenizer.encode(text, add_special_tokens=False)
        scores = []
        with self.torch.inference_mode():
            for action in ACTION_TEXT:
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
        return tuple(scores)
