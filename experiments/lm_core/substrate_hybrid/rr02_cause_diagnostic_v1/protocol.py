"""Frozen public diagnostic contexts; no evaluator or target computation."""
import itertools
import re

from experiments.lm_core.substrate_hybrid.rr02_composition_v1.protocol import (
    INSTRUCTIONS, prompt as original_prompt, validate as validate_query,
)
from experiments.lm_core.substrate_hybrid.rr02_native_chat_v1.protocol import CHAT_TEMPLATE

FORMATS = ("plain", "native")
WORDINGS = ("original", "explicit_rules")
ENCODINGS = {
    "upper_space": (" FALSE", " TRUE"),
    "title_space": (" False", " True"),
    "title_bare": ("False", "True"),
}
SUFFIX_IDS = {
    "upper_space": ([426, 3206, 6493], [16595, 16049]),
    "title_space": ([4178], [3635]),
    "title_bare": ([4245], [2787]),
}
RULES = ("Rules: both is TRUE only when both facts are TRUE. either is TRUE when at least one fact is TRUE. "
         "not_both is FALSE only when both facts are TRUE. neither is TRUE only when both facts are FALSE.\n")


def contexts():
    queries = [dict(amber=a, violet=b, operation=op, order=order)
               for a, b, op, order in itertools.product(
                   (False, True, None), (False, True, None), INSTRUCTIONS, (0, 1))
               if (a is None) == (b is None)]
    return ([dict(kind="composition", format=fmt, wording=wording, query=q)
             for fmt, wording, q in itertools.product(FORMATS, WORDINGS, queries)] +
            [dict(kind="copy", format=fmt, value=value)
             for fmt, value in itertools.product(FORMATS, (False, True))])


def validate(context):
    if type(context) is not dict or type(context.get("format")) is not str or context["format"] not in FORMATS:
        raise ValueError("invalid diagnostic context")
    if context.get("kind") == "composition":
        if set(context) != {"kind", "format", "wording", "query"}:
            raise ValueError("composition context fields")
        if type(context["wording"]) is not str or context["wording"] not in WORDINGS:
            raise ValueError("undeclared wording")
        q = validate_query(context["query"])
        if (q["amber"] is None) != (q["violet"] is None):
            raise ValueError("partial facts are outside diagnostic census")
    elif context.get("kind") == "copy":
        if set(context) != {"kind", "format", "value"} or type(context["value"]) is not bool:
            raise ValueError("copy context fields")
    else:
        raise ValueError("undeclared context kind")
    return context


def user_text(context):
    validate(context)
    if context["kind"] == "copy":
        return "Repeat exactly this word: " + ("TRUE" if context["value"] else "FALSE") + "\nAnswer:"
    prefix = RULES if context["wording"] == "explicit_rules" else ""
    return prefix + original_prompt(context["query"])


def native_text(text):
    return ("<|im_start|>system\nYou are a helpful AI assistant named SmolLM, trained by Hugging Face<|im_end|>\n"
            "<|im_start|>user\n" + text + "<|im_end|>\n<|im_start|>assistant\n")


def prompt(context):
    text = user_text(context)
    return native_text(text) if context["format"] == "native" else text


def token_ids(values):
    if (type(values) is not list or not values or len(values) > 256 or
            any(type(v) is not int or not 0 <= v < 2**31 for v in values)):
        raise ValueError("invalid token IDs")


def prepare(tokenizer, context):
    text = prompt(context)
    ids = tokenizer.encode(text, add_special_tokens=False)
    token_ids(ids)
    if len(ids) + 8 > 256:
        raise ValueError("generation token cap")
    if context["format"] == "native":
        if tokenizer.chat_template != CHAT_TEMPLATE:
            raise ValueError("template drift")
        messages = [{"role": "user", "content": user_text(context)}]
        rendered = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
        native_ids = tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True, return_dict=False)
        token_ids(native_ids)
        if rendered != text or native_ids != ids:
            raise ValueError("native renderer/token disagreement")
    return text, ids


def parse_answer(text):
    if type(text) is not str:
        raise ValueError("decoded text is not a string")
    match = re.match(r"^\s*(true|false)\b", text, re.IGNORECASE)
    return None if match is None else match.group(1).lower() == "true"
