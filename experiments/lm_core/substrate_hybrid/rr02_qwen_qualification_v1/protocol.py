"""Public fixed interface; no evaluator, model or target computation."""
import itertools
from experiments.lm_core.substrate_hybrid.rr02_composition_v1.protocol import (
    INSTRUCTIONS, prompt as user_prompt, validate as validate_query,
)

SYSTEM = "You evaluate Boolean statements using the supplied facts. Reply with exactly TRUE or FALSE. Do not explain your answer."
SUFFIXES = ("FALSE", "TRUE")
SUFFIX_IDS = ([30351], [20611])
EOS = 151645


def contexts():
    return ([dict(kind="composition", query=dict(amber=a, violet=b, operation=op, order=order))
             for a, b, op, order in itertools.product((False, True, None), (False, True, None), INSTRUCTIONS, (0, 1))] +
            [dict(kind="copy", value=v) for v in (False, True)])


def validate(context):
    if type(context) is not dict:
        raise ValueError("noncanonical context")
    if context.get("kind") == "composition" and set(context) == {"kind", "query"}:
        validate_query(context["query"])
    elif context.get("kind") == "copy" and set(context) == {"kind", "value"} and type(context["value"]) is bool:
        pass
    else:
        raise ValueError("context schema drift")
    return context


def messages(context):
    validate(context)
    user = user_prompt(context["query"]) if context["kind"] == "composition" else "Repeat exactly this word: " + SUFFIXES[int(context["value"])]
    return [dict(role="system", content=SYSTEM), dict(role="user", content=user)]


def prompt(context):
    return "".join("<|im_start|>" + m["role"] + "\n" + m["content"] + "<|im_end|>\n" for m in messages(context)) + "<|im_start|>assistant\n"


def token_ids(ids):
    if type(ids) is not list or not 1 <= len(ids) <= 256 or any(type(x) is not int or not 0 <= x < 2**31 for x in ids):
        raise ValueError("token ID census/type")


def prepare(tokenizer, context, template):
    text = prompt(context)
    if tokenizer.chat_template != template or tokenizer.eos_token_id != EOS or tokenizer.bos_token_id is not None:
        raise ValueError("tokenizer template/special-token drift")
    rendered = tokenizer.apply_chat_template(messages(context), tokenize=False, add_generation_prompt=True)
    ids = tokenizer.apply_chat_template(messages(context), tokenize=True, add_generation_prompt=True, return_dict=False)
    token_ids(ids)
    if rendered != text or ids != tokenizer.encode(text, add_special_tokens=False) or len(ids) + 8 > 256:
        raise ValueError("native rendering/token/cap drift")
    return text, ids


def parse_answer(text):
    if type(text) is not str:
        raise ValueError("answer text type")
    stripped = text.strip()
    return False if stripped == "FALSE" else True if stripped == "TRUE" else None
