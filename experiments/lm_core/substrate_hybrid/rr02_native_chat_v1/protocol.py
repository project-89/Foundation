"""Native wrapper only; public user content and action suffixes are unchanged."""
from experiments.lm_core.substrate_hybrid.rr02_composition_v1.protocol import (
    INSTRUCTIONS, SUFFIXES, prompt as user_prompt, validate,
)

CHAT_TEMPLATE = "{% for message in messages %}{% if loop.first and messages[0]['role'] != 'system' %}{{ '<|im_start|>system\nYou are a helpful AI assistant named SmolLM, trained by Hugging Face<|im_end|>\n' }}{% endif %}{{'<|im_start|>' + message['role'] + '\n' + message['content'] + '<|im_end|>' + '\n'}}{% endfor %}{% if add_generation_prompt %}{{ '<|im_start|>assistant\n' }}{% endif %}"


def prompt(query):
    """Literal independent expectation, not a replacement chat renderer."""
    return ("<|im_start|>system\n"
            "You are a helpful AI assistant named SmolLM, trained by Hugging Face<|im_end|>\n"
            "<|im_start|>user\n" + user_prompt(query) + "<|im_end|>\n"
            "<|im_start|>assistant\n")


def prepare(tokenizer, query):
    validate(query)
    if tokenizer.chat_template != CHAT_TEMPLATE:
        raise ValueError("locked native chat template drift")
    messages = [{"role": "user", "content": user_prompt(query)}]
    rendered = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    if type(rendered) is not str or rendered != prompt(query):
        raise ValueError("native chat rendering differs from frozen wrapper")
    ids = tokenizer.encode(rendered, add_special_tokens=False)
    native_ids = tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True, return_dict=False)
    for values in (ids, native_ids):
        if (type(values) is not list or not values or len(values) >= 256 or
                any(type(x) is not int or not 0 <= x < 2**31 for x in values)):
            raise ValueError("invalid native prompt token inventory")
    if native_ids != ids:
        raise ValueError("native chat tokenization differs from rendered encoding")
    return rendered, ids
